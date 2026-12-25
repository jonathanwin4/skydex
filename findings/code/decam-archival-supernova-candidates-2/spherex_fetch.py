"""Cut small SPHEREx image pieces from the public archive copy.
Reference copy: needs the working files named inside (a folder ./work) and is not run by analyze.py."""

import requests,io,os,re,sys,time,threading,numpy as np,pandas as pd,pickle,warnings
from astropy.io import fits
from astropy.wcs import WCS
from concurrent.futures import ThreadPoolExecutor
warnings.filterwarnings('ignore')
C='work/'; DT=pickle.load(open(C+'detector_tables.pkl','rb')); S3='https://nasa-irsa-spherex.s3.us-east-1.amazonaws.com/'; loc=threading.local(); OFF={}
def rng(k,a,b):
    er=None
    for i in range(6):
        try:
            if i or not hasattr(loc,'s'): loc.s=requests.Session()
            r=loc.s.get(S3+k,headers={'Range':f'bytes={a}-{b-1}'},timeout=15); assert r.status_code==206 and len(r.content)==b-a,(r.status_code,len(r.content)); return r.content,int(r.headers['Content-Range'].split('/')[1])
        except Exception as e: er=e; time.sleep(.2+i)
    raise er
def hend(b,s):   # byte after the header that starts at s
    i=s
    while True:
        c=b[i:i+2880]
        if len(c)<2880: return None
        if any(c[j:j+80].rstrip()==b'END' for j in range(0,2880,80)): return i+2880
        i+=2880

PAD=lambda n:(n+2879)//2880*2880
def hdr_at(k,s,n=14400):
    b,_=rng(k,s,s+n); q=hend(b,0)
    if q is None: b,_=rng(k,s,s+60480); q=hend(b,0)
    return b[:q],s+q
def dsize(h):
    g=lambda key:int(h.get(key,0)); n=abs(g('BITPIX'))//8*(g('PCOUNT')+int(np.prod([g(f'NAXIS{i+1}') for i in range(g('NAXIS'))]))); return PAD(n)
def cutrows(k,hb,off,y0,y1):   # rows y0..y1 of one image, plain or tile-compressed by row
    h=fits.Header.fromstring(hb.decode('ascii','replace'))
    if h['XTENSION'].strip()=='IMAGE':
        dt={-32:'>f4',32:'>i4',-64:'>f8'}[h['BITPIX']]; w=2040*abs(h['BITPIX'])//8; assert h.get('BSCALE',1)==1 and h.get('BZERO',0)==0
        return np.frombuffer(rng(k,off+y0*w,off+y1*w)[0],dt).reshape(y1-y0,2040),dsize(h)
    assert h['ZIMAGE'] and h.get('ZTILE2',1)==1 and h['NAXIS2']==2040,'tiles'
    n1=h['NAXIS1']; t,_=rng(k,off+y0*n1,off+y1*n1); fm=h['TFORM1'].strip(); d=np.frombuffer(t,'>i4' if 'P' in fm else '>i8').reshape(y1-y0,-1).copy() if h['TFIELDS']==1 else None; assert d is not None,'columns'
    heap=off+h.get('THEAP',n1*h['NAXIS2']); sz=1; lo=int(d[:,1].min()); hi=int((d[:,1]+d[:,0]*sz).max()); hp,_=rng(k,heap+lo,heap+hi); d[:,1]-=lo
    m=h.copy(); m['NAXIS2']=y1-y0; m['ZNAXIS2']=y1-y0; m['PCOUNT']=len(hp); m.remove('THEAP',ignore_missing=True)
    if 'ZDITHER0' in m: m['ZDITHER0']=(m['ZDITHER0']-1+y0)%10000+1
    data=d.tobytes()+hp; data+=b'\0'*(PAD(len(data))-len(data)); return ('Z',m.tostring().encode()+data),dsize(h)
PRI=fits.PrimaryHDU().header.tostring().encode()
def fetch(a):   # network only; decoding happens in the main thread
    u,ra,de,hw=a; k=u.split('?')[0].split('/ibe/data/spherex/')[1]
    try:
        b,tot=rng(k,0,60480); p=hend(b,0); e=hend(b,p); assert e,'long header'
        with LK:
            hd=fits.Header.fromstring(b[p:e].decode('ascii','replace')); w=WCS(hd); ox,oy=[float(v) for v in w.all_world2pix(ra,de,0)]
        x0,y0=int(round(ox))-hw,int(round(oy))-hw; x1,y1=min(2040,x0+2*hw+1),min(2040,y0+2*hw+1); x0,y0=max(0,x0),max(0,y0)
        if x1-x0<4 or y1-y0<4: return dict(uri=u,off=True)
        A=[]; hb,o=b[p:e],e
        for i in range(4):
            z,n=cutrows(k,hb,o,y0,y1); A.append(z)
            if i<3: hb,o=hdr_at(k,o+n)
        return dict(uri=u,A=A,hd=hd,ox=ox,oy=oy,box=(x0,x1,y0,y1))
    except Exception as ex: return dict(uri=u,err=repr(ex)[:150])
LK=threading.Lock()
def galaxy(po,tag,ra,de,uris,hw=9):
    R=[]
    for f in po.map(fetch,[(u,ra,de,hw) for u in uris]):
        if 'err' in f: R.append(f); continue
        if 'off' in f: continue
        x0,x1,y0,y1=f['box']; u=f['uri']; A=[]
        for z in f['A']:
            if isinstance(z,tuple): z=fits.open(io.BytesIO(PRI+z[1]))[1].data
            A.append(z[:,x0:x1])
        ox,oy=f['ox'],f['oy']; d=re.search(r'D(\d)_spx',u)[1]; t=DT[d]; j=int(np.argmin((t['xc']-ox)**2+(t['yc']-oy)**2)); hd=f['hd'].copy(); hd['CRPIX1']-=x0; hd['CRPIX2']-=y0; hd['NAXIS1']=x1-x0; hd['NAXIS2']=y1-y0
        R.append(dict(uri=u,det=d,j=j,hdr=hd.tostring(),img=A[0].astype('f4'),fl=A[1].astype('i4'),var=A[2].astype('f4'),zodi=A[3].astype('f4'),oxy=(ox,oy),x0=x0,y0=y0))
    return R
