# 2003 base catalogue for one pointing: detect in F814W, aperture photometry (r=0.1") in F814W and F555W
import sys,urllib.request,os,numpy as np,warnings
warnings.filterwarnings('ignore')
from astropy.io import fits
from astropy.wcs import WCS
from photutils.detection import DAOStarFinder
from photutils.aperture import CircularAperture,CircularAnnulus,aperture_photometry,ApertureStats
from scipy.ndimage import median_filter,zoom
v,j=sys.argv[1:3]
def get(b):
    p=f'hst/_{v}_{b}.fits';urllib.request.urlretrieve(f'https://mast.stsci.edu/api/v0.1/Download/file?uri=mast:HST/product/hst_9492_{v}_acs_wfc_{b}_{j}_drc.fits',p)
    h=fits.open(p,memmap=False);H0,H=h[0].header,h[1].header;d=h['SCI'].data.astype('f4');wt=h['WHT'].data.astype('f4');os.remove(p)
    k=H.get('PHOTFLAM',H0.get('PHOTFLAM'))*H.get('PHOTPLAM',H0.get('PHOTPLAM'))**2/2.99792458e18*1e29;return np.where(wt>0,d,np.nan)*k,wt,WCS(H),k
I,wt,w,k=get('f814w');V,wv,wV,_=get('f555w')
x=np.nan_to_num(I);bg=zoom(median_filter(x[::4,::4],13),4,order=1);b=np.zeros_like(x);yy,xx=min(b.shape[0],bg.shape[0]),min(b.shape[1],bg.shape[1]);b[:yy,:xx]=bg[:yy,:xx];s=x-b
g=wt>.5*np.median(wt[wt>0]);sd=1.48*np.median(abs(s[g][::17]-np.median(s[g][::17])));t=DAOStarFinder(fwhm=2.3,threshold=7*sd)(s,mask=~g)
kx='x_centroid' if 'x_centroid' in t.colnames else 'xcentroid';P=np.c_[t[kx],t[kx.replace('x','y',1)]]
def ph(D,P): 
    a=CircularAperture(P,2.5);f=aperture_photometry(np.nan_to_num(D),a)['aperture_sum'];b=ApertureStats(np.nan_to_num(D),CircularAnnulus(P,6,10)).median;return np.array(f-b*a.area),np.array(b)
fi,bi=ph(I,P);fv,_=ph(V,P);ra,de=w.all_pix2world(P[:,0],P[:,1],0);np.savez(f'hst/base_{v}.npz',ra=ra,dec=de,x=P[:,0],y=P[:,1],fi=fi,fv=fv,bg=bi,sharp=np.array(t['sharpness']),round=np.array(t['roundness1']),peak=np.array(t['peak']))
fits.writeto(f'hst/base_{v}_i.fits',I.astype('f4'),w.to_header(),overwrite=True)
d=np.hypot((ra-169.553735)*.8403,de+32.828286)*3600;i=d.argmin();print(v,I.shape,'stars',len(P),'sd',sd,'nearest target %.3f" I %.2f V %.3f'%(d[i],fi[i],fv[i]))
