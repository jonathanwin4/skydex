import numpy as np,glob,warnings;warnings.filterwarnings('ignore')
from astropy.io import fits
from astropy.wcs import WCS
from photutils.aperture import CircularAperture,CircularAnnulus,aperture_photometry,ApertureStats
RA,DE=169.589918,-32.850604;B=dict(np.load('hst/base_08.npz'));c=np.cos(np.radians(DE));P=np.c_[(B['ra']-RA)*c*3600,(B['dec']-DE)*3600];VI=2.5*np.log10(B['fi']/np.maximum(B['fv'],.02));L=dict(np.load('hst/late/f_xk_08.npz'));f=L['f']
ctl=(abs(P)<33).all(1)&(B['fi']>.6)&(B['fi']<1.1)&(VI>1.4)&(VI<2.3)&(abs(f/B['fi']-1)<.25)
off={'07881':(.162,.004),'12572':(-.008,-.066),'06678':(.0,-.075)};fw=dict(f560w=.207,f770w=.269,f1000w=.328,f1130w=.375,f1280w=.42,f1500w=.488,f1800w=.591,f2100w=.674,f2550w=.803);rng=np.random.default_rng(0)
print('band prog MJD | flux +- blank scatter (n) uJy | snr | edge" | control stars median (n)')
for fn in sorted(glob.glob('s2/cut/*miri*.fits'),key=lambda f:(f.split('/')[-1][:7],int(f.split('_f')[-1][:-6]))):
    b=fn.split('_')[-1][:-5];pr=fn.split('/')[-1][2:7];h=fits.open(fn)[0];I=h.data.astype(float);bad=~np.isfinite(I)|(I==0);w=WCS(h.header);rr=fw[b]*.8/.111;ro=np.array(off[pr])
    x,y=w.all_world2pix(RA+ro[0]/3600/c,DE+ro[1]/3600,0);iy,ix=np.where(bad);edge=np.hypot(ix-x,iy-y).min()*.111
    if edge<fw[b]*.8: print(b,pr,'aperture falls off the image, edge %.1f"'%edge);continue
    J=np.where(bad,np.nan,I);k=h.header['PIXAR_SR']*1e12/.60
    def ph(Q):
        xy=np.array(w.all_world2pix(RA+(Q[:,0]+ro[0])/3600/c,DE+(Q[:,1]+ro[1])/3600,0)).T;a=CircularAperture(xy,rr);return (np.array(aperture_photometry(J,a)['aperture_sum'])-ApertureStats(J,CircularAnnulus(xy,2*rr,3.5*rr)).median*a.area)*k
    v=ph(np.zeros((1,2)))[0];q=rng.uniform(-6,6,(400,2));q=q[np.hypot(*q.T)>1.5*fw[b]];z=ph(q);z=z[np.isfinite(z)];sd=1.48*np.median(abs(z-np.median(z)));cs=ph(P[ctl]);cs=cs[np.isfinite(cs)]
    print(b,pr,'%.0f | %.2f +- %.2f (%d) | %.1f | %.1f | %.2f (%d)'%(h.header['MJD'],v-np.median(z),sd,len(z),(v-np.median(z))/sd,edge,np.median(cs) if len(cs) else np.nan,len(cs)))
