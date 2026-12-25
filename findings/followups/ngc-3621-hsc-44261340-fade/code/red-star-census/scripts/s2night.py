# same night, 3.3 h apart: did the 2003 source move? (j8d708030 = 17:59 UT, j8d708nhq = 20:59, j8jbeznrq = 21:14)
import sys,urllib.request,numpy as np,warnings,os;warnings.filterwarnings('ignore')
from astropy.io import fits
from astropy.wcs import WCS
from photutils.centroids import centroid_com
from photutils.detection import DAOStarFinder
from scipy.spatial import cKDTree
n=sys.argv[1];RA,DE=169.589918,-32.850604;c=np.cos(np.radians(DE));p='s2/raw/'+n
r=urllib.request.urlopen('https://mast.stsci.edu/api/v0.1/Download/file?uri=mast:HST/product/'+n,timeout=40)
with open(p,'wb') as F:
    while (b:=r.read(1<<20)): F.write(b)
H=fits.open(p);B=dict(np.load('hst/base_08.npz'));P=np.c_[(B['ra']-RA)*c*3600,(B['dec']-DE)*3600];m=(abs(P)<20).all(1)&(B['fi']>.5);P=P[m];fi=B['fi'][m];it=np.hypot(*P.T).argmin()
for e in ([1] if '_drz' in n or '_drc' in n else [1,2]):
    w=WCS(H['SCI',e].header,H);xy=np.array(w.all_world2pix(B['ra'][m],B['dec'][m],0)).T;I=H['SCI',e].data
    if not(30<xy[it,0]<I.shape[1]-30 and 30<xy[it,1]<I.shape[0]-30): print(n,e,'off');continue
    x0,y0=(np.floor(xy[it]).astype(int)-500).clip(0);J=np.nan_to_num(I[y0:y0+1000,x0:x0+1000].astype(float));J-=np.median(J);sd=1.48*np.median(abs(J));s=DAOStarFinder(fwhm=2.2,threshold=4*sd)(J);S=np.c_[s['x_centroid']+x0,s['y_centroid']+y0];T=cKDTree(S)
    d=(S[:,None]-xy[None]).reshape(-1,2);d=d[(abs(d)<15).all(1)];g=np.arange(-15,15.1,.5);h,xe,ye=np.histogram2d(d[:,0],d[:,1],bins=[g,g]);i,j=np.unravel_index(h.argmax(),h.shape);sh=np.array([xe[i]+.25,ye[j]+.25])
    for _ in range(3): dd,k=T.query(xy+sh);q=dd<1;sh=sh+np.median(S[k[q]]-xy[q]-sh,0)
    dd,k=T.query(xy+sh);f=np.array(s['flux'])[k];o=(dd<1)&(abs(fi-fi[it])<.3);px=.05
    print(n,'MJD %.4f'%H[0].header['EXPSTART'],'t',H[0].header['EXPTIME'],'matched',q.sum(),'| star offset from expected %.3f" (similar stars median %.3f")'%(dd[it]*px,np.median(dd[o])*px),'| flux relative to 2003 catalogue scale %.2f'%(f[it]/fi[it]/np.median(f[o]/fi[o])))
H.close();os.remove(p)
