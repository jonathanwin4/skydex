
import numpy as np, tarfile, io, os, re, math, warnings, pickle
warnings.filterwarnings('ignore')
os.environ.setdefault('OMP_NUM_THREADS','1')
from astropy.io import fits
from astropy.wcs import WCS
from scipy.ndimage import map_coordinates, spline_filter
from scipy.linalg import cho_factor, cho_solve
from astropy.table import Table
FULL=int(os.environ.get('SMP_FULL','98'))
def load(path, ra, dec, h=17):
    """all calibrated DECam single exposures of a Legacy Surveys DR10 tarball -> stamps in nanomaggies"""
    T=tarfile.open(path); mem={m.name:m for m in T.getmembers() if m.isfile()}
    rd=lambda n: io.BytesIO(T.extractfile(mem[n]).read())
    cc=[n for n in mem if 'survey-ccds' in n][0]; b=rd(cc); b=__import__('gzip').decompress(b.read()); t=fits.open(io.BytesIO(b))[1].data
    cols=[c.lower() for c in t.columns.names]; S=[]
    imgs={re.search(r'decam-(\d+)-(\w+)-sub_ooi',n).groups():n for n in mem if n.endswith('_ooi_.fits')}
    for r in t:
        k=(f"{int(r['expnum']):08d}",str(r['ccdname']).strip())
        if k not in imgs: continue
        n=imgs[k]; pf=[q for q in mem if q.endswith(f'decam-{k[0]}-{k[1]}-sub-psfimg.fits')]
        if not pf: continue
        try: hd=fits.open(rd(n))[1]; w=fits.open(rd(n.replace('_ooi_','_oow_')))[1].data.astype(float); dq=fits.open(rd(n.replace('_ooi_','_ood_')))[1].data; P=fits.open(rd(pf[0]))[0].data.astype(float)
        except Exception: continue
        W=WCS(hd.header); d=hd.data.astype(float)
        if min(d.shape)<FULL: continue   # cut off by a chip edge: these can be misplaced by several arcseconds
        cd=math.cos(math.radians(dec)); 
        # Legacy Surveys astrometric offsets: Gaia minus header position (arcsec)
        ro,do=float(r['ccdraoff']),float(r['ccddecoff'])
        x,y=[float(v) for v in W.all_world2pix(ra+ro/3600/cd,dec+do/3600,0)]
        x0,y0=int(round(x)),int(round(y))
        if x0-h<-h+4 or y0-h<-h+4 or x0+4>=d.shape[1] or y0+4>=d.shape[0]: continue
        # local jacobian: arcsec (east,north) -> pixels
        a=np.array(W.all_world2pix([ra,ra+1/3600/cd,ra],[dec,dec,dec+1/3600],0)); J=np.c_[a[:,1]-a[:,0],a[:,2]-a[:,0]]
        sc=10**((float(r['ccdzpt'])-22.5)/2.5)*float(r['exptime'])
        bad=(dq!=0)|(w<=0)
        sky=np.nanmedian(d[~bad]) if (~bad).sum()>200 else np.nan
        dd=(d-sky)/sc; ww=np.where(bad,0,w)*sc**2
        im=np.zeros((2*h+1,2*h+1)); iw=np.zeros_like(im); ya,yb,xa,xb=max(0,y0-h),min(d.shape[0],y0+h+1),max(0,x0-h),min(d.shape[1],x0+h+1)
        im[ya-y0+h:yb-y0+h,xa-x0+h:xb-x0+h]=dd[ya:yb,xa:xb]; iw[ya-y0+h:yb-y0+h,xa-x0+h:xb-x0+h]=ww[ya:yb,xa:xb]
        if iw[h-4:h+5,h-4:h+5].astype(bool).mean()<.6 or not np.isfinite(sky): continue
        # pixel noise actually seen in empty sky against the weight map
        z=(dd*np.sqrt(ww))[ww>0]; nf=1.4826*np.median(abs(z-np.median(z)))
        S.append(dict(exp=int(r['expnum']),ccd=k[1],f=str(r['filter']).strip(),mjd=float(r['mjd_obs']),et=float(r['exptime']),fwhm=float(r['fwhm'])*.262,prop=str(r['propid']),im=im,iw=iw/max(1,nf)**2,nf=nf,P=P/P.sum(),x=x-x0+h,y=y-y0+h,J=J,cut=int(r['ccd_cuts']) if 'ccd_cuts' in cols else 0,zps=sc))
    return S
def psf_at(Pf,dx,dy):
    c=Pf.shape[0]//2; return map_coordinates(Pf,[dy+c,dx+c],order=3,prefilter=False,mode='constant',cval=0)
GS=.27; GH=17
def design(s,e=0.,n=0.):
    """columns: static-sky grid (arcsec grid, east/north) then point source at offset (e,n) arcsec, then sky"""
    g=np.arange(-GH,GH+1)*GS; E,N=np.meshgrid(g,g); q=s['J']@np.array([E.ravel(),N.ravel()]); gx,gy=q[0]+s['x'],q[1]+s['y']
    h=s['im'].shape[0]; yy,xx=np.mgrid[0:h,0:h]; m=(s['iw']>0)&(np.hypot(xx-s['x'],yy-s['y'])<13); X,Y=xx[m],yy[m]
    Pf=s.setdefault('Pf',spline_filter(s['P'],order=3)); A=psf_at(Pf,X[:,None]-gx[None],Y[:,None]-gy[None])
    p=s['J']@np.array([e,n]); px,py=p[0]+s['x'],p[1]+s['y']; f=psf_at(Pf,X-px,Y-py); 
    fx=(psf_at(Pf,X-px-.05*s['J'][0,0],Y-py-.05*s['J'][1,0])-psf_at(Pf,X-px+.05*s['J'][0,0],Y-py+.05*s['J'][1,0]))/.1
    fy=(psf_at(Pf,X-px-.05*s['J'][0,1],Y-py-.05*s['J'][1,1])-psf_at(Pf,X-px+.05*s['J'][0,1],Y-py+.05*s['J'][1,1]))/.1
    return A,f,fx,fy,s['im'][m],s['iw'][m]
def blocks(S,e,n):
    B=[]
    for s in S:
        A,f,fx,fy,d,w=design(s,e,n); sw=np.sqrt(w); o=np.ones_like(f)
        # project out a free local sky level
        def pj(v): return (v-(w@v)/w.sum())*sw if v.ndim==1 else (v-(w@v)/w.sum())*sw[:,None]
        A_,f_,x_,y_,d_=pj(A),pj(f),pj(fx),pj(fy),pj(d); B.append(dict(AA=(A_.T@A_).astype('f4'),Af=A_.T@f_,Ad=A_.T@d_,ff=f_@f_,fd=f_@d_,dd=d_@d_,n=len(d),Ax=A_.T@x_,Ay=A_.T@y_,xx=x_@x_,yy=y_@y_,xy=x_@y_,xd=x_@d_,yd=y_@d_,fx=f_@x_,fy=f_@y_))
    return B
def solve(B,free,use=None,pr=None):
    """static sky + one free point-source flux for each index in free; other exposures hold no point source"""
    use=range(len(B)) if use is None else use; G=B[0]['AA'].shape[0]; free=[i for i in free if i in set(use)]; k=len(free)
    H=np.zeros((G+k,G+k)); b=np.zeros(G+k)
    for i in use: H[:G,:G]+=B[i]['AA']; b[:G]+=B[i]['Ad']
    H[:G,:G]+=np.eye(G)/pr**2
    for j,i in enumerate(free): H[:G,G+j]=B[i]['Af']; H[G+j,:G]=B[i]['Af']; H[G+j,G+j]=B[i]['ff']+1e-12; b[G+j]=B[i]['fd']
    c=cho_factor(H,lower=True); s=cho_solve(c,b); E=np.zeros((G+k,k)); E[G:,:]=np.eye(k); V=cho_solve(c,E)[G:] if k else np.zeros((0,0)); return s[:G],s[G:],V
def chi2(b,g,f): return b['dd']+g@(b['AA']@g)+f*f*b['ff']-2*g@b['Ad']-2*f*b['fd']+2*f*(g@b['Af'])
