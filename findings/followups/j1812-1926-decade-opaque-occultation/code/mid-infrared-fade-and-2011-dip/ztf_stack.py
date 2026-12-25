"""Stack ZTF science cutouts by year and filter, then fit the star and its Pan-STARRS neighbours at fixed positions."""
import numpy as np,pandas as pd,glob,warnings,sys;warnings.filterwarnings('ignore')
from astropy.io import fits
from astropy.wcs import WCS
from scipy import ndimage as ni
from scipy.optimize import least_squares
RA,DE=273.225194,-19.436696;N=70;ps=1.01
p=pd.read_csv('dl/ps1f.csv');p=p[p.primaryDetection==1]
Y,X=np.mgrid[-N:N+1,-N:N+1];ra=RA-X*ps/3600/np.cos(np.radians(DE));de=DE+Y*ps/3600
sx=-(p.raStack-RA)*3600*np.cos(np.radians(DE))/ps+N;sy=(p.decStack-DE)*3600/ps+N;p['x'],p['y']=sx,sy
def build(f,y,sel=None):
    S=[];W=[]
    for n in sorted(glob.glob(f'cut/ztf_{y}*_{f}_*')):
        try: h=fits.open(n)[0]
        except Exception: continue
        d=h.data.astype(float);w=WCS(h.header);a,b=w.all_world2pix(ra,de,0)
        if a.min()<-3 or b.min()<-3 or a.max()>d.shape[1]+2 or b.max()>d.shape[0]+2: continue
        bg=np.nanmedian(d);im=ni.map_coordinates(np.nan_to_num(d,nan=bg),[b,a],order=3,mode='nearest')-bg;c=CAL[f];fl=np.array([im[int(y_)-3:int(y_)+4,int(x_)-3:int(x_)+4].sum()-49*np.median(im[int(y_)-6:int(y_)+7,int(x_)-6:int(x_)+7]) for x_,y_,_ in c]);z=np.median(np.array([k for *_,k in c])+2.5*np.log10(np.clip(fl,1e-3,None)));sc=1.4826*np.median(abs(np.array([k for *_,k in c])+2.5*np.log10(np.clip(fl,1e-3,None))-z))
        if sc>.25: continue
        im*=10**(-.4*(z-25));sg=1.4826*np.median(abs(im-np.median(im)));S.append(im);W.append(1/(sg*h.header.get('SEEING',2))**2)
    S=np.array(S);W=np.array(W);W/=W.sum();m=np.average(S,axis=0,weights=W);return S,W,m
def gal(dx,dy,q):  # Moffat
    s,b=q;return (b-1)/(np.pi*s*s)*(1+(dx*dx+dy*dy)/s/s)**-b
def cal(m,band):
    k={'zg':'gPSFMag','zr':'rPSFMag'}[band];c=p[(p[k].between(14.5,18.6))&p.x.between(12,2*N-12)&p.y.between(12,2*N-12)&((p.x-N)**2+(p.y-N)**2>100)]
    lst=[]
    for r in c.itertuples():
        o=p[(p.x-r.x).abs().lt(9)&(p.y-r.y).abs().lt(9)&(p[k].between(5,getattr(r,k)+2.5))]
        if len(o)==1: lst.append(r)
    return k,lst
CAL={}
def fitat(m,pts,c,q,R=5,sh=(0,0)):
    yy,xx=np.mgrid[int(c[1])-R:int(c[1])+R+1,int(c[0])-R:int(c[0])+R+1];A=np.array([gal(xx-x-sh[0],yy-y-sh[1],q).ravel() for x,y in pts]+[np.ones(xx.size)]).T;v=m[yy,xx].ravel();s,*_=np.linalg.lstsq(A,v,rcond=None);return s,((v-A@s)**2).mean()**.5
def measure(m,band,vb=True):
    k,L=cal(m,band);L=sorted(L,key=lambda r:getattr(r,k))[:14]
    def res(t):
        q=(abs(t[0])+.3,abs(t[1])+2.2);o=[]
        for r in L:
            s,_=fitat(m,[(r.x,r.y)],(r.x,r.y),q,5,(t[2],t[3]));yy,xx=np.mgrid[int(r.y)-5:int(r.y)+6,int(r.x)-5:int(r.x)+6];o.append(((m[yy,xx]-s[0]*gal(xx-r.x-t[2],yy-r.y-t[3],q)-s[1])/abs(s[0])).ravel())
        return np.concatenate(o)
    t=least_squares(res,[1.5,2,0,0],loss='soft_l1',f_scale=.003).x;q=(abs(t[0])+.3,abs(t[1])+2.2);sh=(t[2],t[3])
    z=np.array([getattr(r,k)+2.5*np.log10(max(fitat(m,[(r.x,r.y)],(r.x,r.y),q,5,sh)[0][0],1e-9)) for r in L]);zp=np.median(z)
    # target + neighbours brighter than 24 within 11 pix
    o=p[((p.x-N)**2+(p.y-N)**2).between(1,11**2)&(p[['gPSFMag','rPSFMag','iPSFMag']].replace(-999,99).min(axis=1)<21.5)];pts=[(N,N)]+list(zip(o.x,o.y));s,_=fitat(m,pts,(N,N),q,7,sh)
    def cr(u): return (lambda a:a[1])(fitat(m,[(N+u[0],N+u[1])]+pts[1:],(N,N),q,7,sh))
    from scipy.optimize import minimize
    u=minimize(cr,[0,0],method='Nelder-Mead',options=dict(initial_simplex=[[0,0],[.5,0],[0,.5]])).x*ps
    # field positions as noise
    rs=np.random.default_rng(3);e=[]
    br=p[p.iPSFMag.between(5,21)][['x','y']].values
    while len(e)<200:
        c=rs.uniform(15,2*N-15,2)
        if np.hypot(*(br-c).T).min()<2.7: continue
        n=[tuple(b) for b in br if np.hypot(*(b-c))<9];e.append(fitat(m,[tuple(c)]+n,c,q,6,sh)[0][0])
    er=(np.percentile(e,84)-np.percentile(e,16))/2;b0=np.median(e);F=s[0]-b0
    return dict(off_arcsec=np.round(u,2),flux=F,err=er,mag=zp-2.5*np.log10(F) if F>0 else 99,snr=F/er,lim3=zp-2.5*np.log10(3*er),zpstd=1.4826*np.median(abs(z-zp)),ncal=len(L),fwhm=2*q[0]*np.sqrt(2**(1/q[1])-1)*ps,sh=np.round(sh,2),nb=len(pts)-1,zp=zp,neigh=[round(zp-2.5*np.log10(max(v,1e-9)),2) for v in s[1:-1]][:3])
if __name__=='__main__':
    f=sys.argv[1];k,L=cal(None,f);CAL[f]=[(r.x,r.y,getattr(r,k)) for r in L if getattr(r,k)<17.5]
    for y in(2018,2019,2020):
        S,W,m=build(f,y);np.save(f'st_{f}_{y}.npy',m);r=measure(m,f);print(f,y,len(S),{k:(round(float(v),3) if np.isscalar(v) else v) for k,v in r.items()},flush=True)
