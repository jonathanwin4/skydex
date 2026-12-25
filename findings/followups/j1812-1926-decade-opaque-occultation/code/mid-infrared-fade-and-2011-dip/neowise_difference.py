"""Difference photometry of NEOWISE single exposures at J1812-1926: visit coadds minus the mean of all visits, with control positions."""
import numpy as np,glob,sys,warnings,json;warnings.filterwarnings('ignore')
from astropy.io import fits
from astropy.wcs import WCS
from scipy import ndimage as ni
RA,DE=273.225194,-19.436696;N=26;ps=2.75;d_,zpn=sys.argv[1],None
Y,X=np.mgrid[-N:N+1,-N:N+1];ra=RA-X*ps/3600/np.cos(np.radians(DE));de=DE+Y*ps/3600;V={}
for f in sorted(glob.glob(d_+'/*.fits')):
    try:h=fits.open(f)[0]
    except Exception:continue
    d=h.data.astype(float);w=WCS(h.header);a,b=w.all_world2pix(ra,de,0)
    if a.min()<0 or b.min()<0 or a.max()>d.shape[1]-1 or b.max()>d.shape[0]-1: continue
    if np.isnan(d).mean()>.05: continue
    im=ni.map_coordinates(np.where(np.isnan(d),np.nanmedian(d),d),[b,a],order=3)*10**(-.4*(h.header['MAGZP']-22.5));V.setdefault(int(round((2000+(h.header['MJD_OBS']-51544.5)/365.25)*2)),[]).append(im)
G=np.exp(-(X**2+Y**2)/2/(6.1/2.355/ps)**2);G/=G.sum()
S={}
for v,l in V.items():
    if len(l)<4: continue
    l=np.array(l);S[v]=np.median(l-np.median(l,axis=(1,2))[:,None,None],0)
ks=sorted(S);R=np.mean([S[k] for k in ks],0)
# allow each visit gain, 1st-order shift, background against the reference
out=[];gy,gx=np.gradient(R);lap=ni.laplace(R);D={}
mask=np.hypot(X,Y)>4
for k in ks:
    A=np.array([R[mask],gx[mask],gy[mask],lap[mask],np.ones(mask.sum())]).T;y=S[k][mask];w=np.ones(len(y))
    for _ in range(8):
        c=np.linalg.lstsq(A*w[:,None],y*w,rcond=None)[0];r=y-A@c;s=1.4826*np.median(abs(r));w=1/np.sqrt(1+(r/2/s)**2)
    D[k]=(S[k]-(c[0]*R+c[1]*gx+c[2]*gy+c[3]*lap+c[4]))/c[0]
P=lambda cx,cy:np.exp(-((X-cx)**2+(Y-cy)**2)/2/(6.1/2.355/ps)**2)/(2*np.pi*(6.1/2.355/ps)**2)
def ph(I,cx=0,cy=0):
    m=np.hypot(X-cx,Y-cy)<4;A=np.array([P(cx,cy)[m],np.ones(m.sum())]).T;return np.linalg.lstsq(A,I[m],rcond=None)[0][0]
rs=np.random.default_rng(2);ctl=[c for c in rs.uniform(-19,19,(400,2)) if np.hypot(*c)>8]
sat=ph(R);print(d_,'visits',len(ks),'flux in blend at target (zp 22.5)',round(sat),'mag',round(22.5-2.5*np.log10(sat),2))
for k in ks:
    e=np.array([ph(D[k],*c) for c in ctl]);er=(np.percentile(e,84)-np.percentile(e,16))/2;out.append((k/2,len(V[k]),ph(D[k])-np.median(e),er));print(k/2,len(V[k]),'diff %.0f +- %.0f'%out[-1][2:])
np.save(d_+'_R.npy',R);np.save(d_+'_out.npy',np.array(out));np.save(d_+'_D.npy',np.array([D[k] for k in ks]))
