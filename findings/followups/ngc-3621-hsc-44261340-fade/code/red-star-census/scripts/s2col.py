# 2003 colours (B,V,I) and Dec 2023 (g,r,I) limits from the drizzled cutouts, AB
import numpy as np,warnings;warnings.filterwarnings('ignore')
from astropy.io import fits
from astropy.wcs import WCS
from photutils.aperture import CircularAperture,CircularAnnulus,aperture_photometry,ApertureStats
RA,DE=169.589918,-32.850604;B=dict(np.load('hst/base_08.npz'));c=np.cos(np.radians(DE));P=np.c_[(B['ra']-RA)*c*3600,(B['dec']-DE)*3600];m=(abs(P)<33).all(1);P=P[m];fi,fv=B['fi'][m],B['fv'][m];it=np.hypot(*P.T).argmin();rng=np.random.default_rng(1);F={}
for o,ee in(('hst_9492_08_acs_wfc_f435w_j8d708',.77),('hst_9492_08_acs_wfc_f555w_j8d708',.78),('hst_9492_08_acs_wfc_f814w_j8d708',.72),('hst_17189_xl_acs_wfc_f475w_jez2xl',.77),('hst_17189_xl_acs_wfc_f606w_jez2xl',.78),('hst_17189_xl_acs_wfc_f814w_jez2xl',.72)):
    h=fits.open(f's2/cut/{o}.fits')[0];I=np.nan_to_num(h.data.astype(float));w=WCS(h.header);px=.05;k=h.header['PHOTFLAM']*h.header['PHOTPLAM']**2/2.998e18*1e29/ee
    def ph(Q):
        xy=np.array(w.all_world2pix(RA+Q[:,0]/3600/c,DE+Q[:,1]/3600,0)).T;a=CircularAperture(xy,.1/px);return (np.array(aperture_photometry(I,a)['aperture_sum'])-ApertureStats(I,CircularAnnulus(xy,.24/px,.4/px)).median*a.area)*k
    # register on steady bright stars
    best=min(((-np.nansum(ph(P[(fi>2)&(fi<30)]+[dx,dy])),dx,dy) for dx in np.arange(-.1,.11,.025) for dy in np.arange(-.1,.11,.025)));s=np.array(best[1:]);a=rng.uniform(0,6.28,300);r=rng.uniform(.4,2.5,300);bl=ph(np.c_[r*np.cos(a),r*np.sin(a)]+s);sd=1.48*np.median(abs(bl-np.median(bl)));f=ph(P+s);F[o.split('_')[1]+o.split('_')[5]]=f
    print(o[4:12],o.split('_')[5],'shift',s,'flux %.4f +- %.4f uJy (local blank-sky scatter)'%(f[it],sd),'AB %.2f'%(23.9-2.5*np.log10(max(f[it],2*sd))))
b,v,i=(F['9492'+x] for x in('f435w','f555w','f814w'));ok=(b>.05)&(v>.1)&(i>.5);BV=-2.5*np.log10(b/v);VI=-2.5*np.log10(v/i);g=ok&(abs(VI-VI[it])<.25)&(i<3);print('star AB: B-V %.2f V-I %.2f; Vega about B-V %.2f V-I %.2f'%(BV[it],VI[it],BV[it]+.10,VI[it]+.43),'| other stars at same V-I: n',g.sum(),'B-V 10/50/90',np.round(np.percentile(BV[g],[10,50,90]),2))
