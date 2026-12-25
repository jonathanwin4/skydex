# is the 5.6 um source real and centred on the star? + how unusual is it among random spots and faded controls
import numpy as np,warnings;warnings.filterwarnings('ignore')
from astropy.io import fits
from astropy.wcs import WCS
from photutils.aperture import CircularAperture,CircularAnnulus,aperture_photometry,ApertureStats
RA,DE=169.589918,-32.850604;B=dict(np.load('hst/base_08.npz'));c=np.cos(np.radians(DE));P=np.c_[(B['ra']-RA)*c*3600,(B['dec']-DE)*3600];fi=B['fi'];h=fits.open('s2/cut/jw07881-o002_t003_miri_f560w.fits')[0];I=h.data.astype(float);I[I==0]=np.nan;w=WCS(h.header);ro=np.array([.162,.004]);rr=.207*.8/.111;k=h.header['PIXAR_SR']*1e12/.6
def ph(Q):
    xy=np.array(w.all_world2pix(RA+(Q[:,0]+ro[0])/3600/c,DE+(Q[:,1]+ro[1])/3600,0)).T;a=CircularAperture(xy,rr);return (np.array(aperture_photometry(I,a)['aperture_sum'])-ApertureStats(I,CircularAnnulus(xy,2*rr,3.5*rr)).median*a.area)*k
g=np.arange(-.6,.61,.1);G=np.array([(x,y) for y in g for x in g]);M=ph(G).reshape(13,13);i,j=np.unravel_index(np.nanargmax(np.where(np.hypot(*np.meshgrid(g,g))<.35,M,-9)),M.shape);print('peak within 0.35": offset E %.1f N %.1f flux %.2f'%(g[j],g[i],M[i,j]));print(np.round(M[::2,::2][::-1],2))
near=[(round(float(np.hypot(*P[q])),2),round(float(fi[q]),2)) for q in np.where(np.hypot(*P.T)<.7)[0]];print('2003 Hubble sources within 0.7" (dist,I flux)',near)
rng=np.random.default_rng(3);q=rng.uniform(-9,9,(1500,2));q=q[(np.hypot(*q.T)>.8)];v=ph(q);v=v[np.isfinite(v)];t=ph(np.zeros((1,2)))[0];print('chance: random spots within 9" with flux >= star: %.1f%% (n=%d); star %.2f'%(100*np.mean(v>=t),len(v),t))
