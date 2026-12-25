# per frame: find chip holding the star, debias, register to the Hubble catalogue, resample to a common N-up grid
import subprocess,io,sys,numpy as np,warnings,os
warnings.filterwarnings('ignore')
from astropy.io import fits
from astropy.wcs import WCS
from astropy.wcs.utils import fit_wcs_from_points
from astropy.coordinates import SkyCoord
from astropy.stats import sigma_clipped_stats
from photutils.detection import DAOStarFinder
from scipy.ndimage import map_coordinates,median_filter,zoom
from scipy.spatial import cKDTree
R,D=169.553735,-32.828286;S=0.238/3600
c=np.load('hst/cat.npz')
f=sys.argv[1];n=os.path.basename(f)[4:23].replace(':','')
h=fits.open(io.BytesIO(subprocess.run(['gzip','-dc',f],capture_output=True).stdout));H0=h[0].header
def lay(e,sx=-1):
    w=WCS(naxis=2);w.wcs.ctype=['RA---TAN','DEC--TAN'];w.wcs.crval=[H0['RA'],H0['DEC']]
    w.wcs.crpix=[e.header['CRPIX1']-1+4120,e.header['CRPIX2']-1+4120];w.wcs.cd=[[-S,0],[0,S]];return w
best=[]
fl=np.load('wfi/flat_2000.npy' if '2000-' in f else 'wfi/flat_2008.npy') if len(sys.argv)>2 else None
for e in h[1:]:
    w=lay(e);x,y=w.all_world2pix(R,D,0)
    if not(-150<x<2300 and -150<y<4280): continue
    d=e.data.astype('f4');ny,nx=d.shape;b=np.median(d[:,nx-44:nx-4],axis=1);d=d-median_filter(b,51)[:,None];nanm=~np.isfinite(d);d[nanm]=0
    if fl is not None:
        if ('CHIP2.' if '2000-' in f else 'CHIP6.') not in e.name: continue
        g_=np.where((fl>.5)&(fl<1.6),fl,1);d=d/g_
    ok=np.zeros(d.shape,bool);ok[2:ny-32,50:nx-50]=True
    x0,x1=int(max(50,x-700)),int(min(nx-50,x+700));y0,y1=int(max(2,y-700)),int(min(ny-32,y+700))
    if x1-x0<200 or y1-y0<200: continue
    s=d[y0:y1,x0:x1];bg=zoom(median_filter(s[::4,::4],21),4,order=1);q=np.zeros_like(s);yy=min(bg.shape[0],s.shape[0]);xx=min(bg.shape[1],s.shape[1]);q[:yy,:xx]=s[:yy,:xx]-bg[:yy,:xx]
    sd=sigma_clipped_stats(q[::2,::2])[2];t=DAOStarFinder(fwhm=4.2,threshold=5*sd)(q);t.sort('flux',reverse=True);t=t[:500]
    kx='x_centroid' if 'x_centroid' in t.colnames else 'xcentroid';P=np.c_[t[kx]+x0,t[kx.replace('x','y',1)]+y0]
    i=np.argsort(-c['f'])[:900];G=np.c_[w.all_world2pix(c['ra'][i],c['dec'][i],0)]
    G=G.T if G.shape[0]==2 else G
    o=(P[:,None]-G[None]).reshape(-1,2);o=o[(abs(o)<260).all(1)];B=np.arange(-260,261,2.5)
    hh,xe,ye=np.histogram2d(o[:,0],o[:,1],bins=[B,B]);a,bb=np.unravel_index(hh.argmax(),hh.shape)
    best.append((hh.max(),hh.max()/np.median(hh),e,d,P,w,np.array([xe[a]+1.25,ye[bb]+1.25])))
best.sort(key=lambda z:-z[0])
for v,r,e,d,P,w,sh in best[:3]: print(n,e.name,'peak',v,'ratio %.1f'%r,sh)
v,r,e,d,P,w,sh=best[0]
sky=SkyCoord(c['ra'],c['dec'],unit='deg');i=np.argsort(-c['f'])[:3500];sky=sky[i]
g=np.array(w.all_world2pix(sky.ra.deg,sky.dec.deg,0)).T+sh
for tol in (4,2.5,1.5,1.2,1.2):
    dd,j=cKDTree(g).query(P);m=dd<tol;w=fit_wcs_from_points(P[m].T,sky[j[m]],projection='TAN');g=np.array(w.all_world2pix(sky.ra.deg,sky.dec.deg,0)).T
tx,ty=w.all_world2pix(R,D,0);ny,nx=d.shape
N=560;o=WCS(naxis=2);o.wcs.ctype=['RA---TAN','DEC--TAN'];o.wcs.crval=[R,D];o.wcs.crpix=[N/2+.5+.5,N/2+.5+.5];o.wcs.cd=[[-S,0],[0,S]]
yy,xx=np.mgrid[:N,:N];ra,de=o.all_pix2world(xx,yy,0);X,Y=w.all_world2pix(ra,de,0)
bad=(X<52)|(X>nx-52)|(Y<3)|(Y>ny-34);im=map_coordinates(d,[Y,X],order=3,mode='nearest').astype('f4');im[bad]=np.nan
hd=o.to_header();hd['EXPTIME']=H0['EXPTIME'];hd['CHIP']=e.name;hd['TX']=float(tx);hd['TY']=float(ty)
fits.writeto(f'wfi/r_{n}.fits',im,hd,overwrite=True)
print(n,e.name,'n',m.sum(),'rms" %.3f'%(0.238*np.sqrt(np.mean(dd[m]**2))),'target',float(tx),float(ty),'edge" %.0f'%(0.238*min(tx-50,nx-50-tx,ty,ny-32-ty)),'sky',np.nanmedian(im),'max near',np.nanmax(im[260:300,260:300]))
