# forced photometry of the second star in the 1994-95 WFPC2 images, on the 2003 flux scale
import numpy as np,glob,warnings;warnings.filterwarnings('ignore')
from astropy.io import fits
from astropy.wcs import WCS
from photutils.aperture import CircularAperture,CircularAnnulus,aperture_photometry,ApertureStats
from photutils.detection import DAOStarFinder
from scipy.spatial import cKDTree
RA,DE=169.589918,-32.850604;B=dict(np.load('hst/base_08.npz'));c=np.cos(np.radians(DE))
P=np.c_[(B['ra']-RA)*c*3600,(B['dec']-DE)*3600];near=(abs(P)<34).all(1);P=P[near];fi,fv=B['fi'][near],B['fv'][near];it=np.hypot(*P.T).argmin();print('target in base',P[it],fi[it],fv[it],'stars',len(P))
rows=[];REG={}
for f in sorted(glob.glob('s2/cut/*wfpc2*.fits'),key=lambda f:(f.split('_')[2],'f555w' not in f)):
    band=f.split('_')[5];h=fits.open(f)[0];I=h.data.astype(float);I[I==0]=np.nan;w=WCS(h.header);px=abs(np.linalg.det(w.pixel_scale_matrix))**.5*3600;ref={'f814w':fi,'f555w':fv,'f439w':fv}[band]
    J=np.nan_to_num(I-np.nanmedian(I));sd=1.48*np.nanmedian(abs(I-np.nanmedian(I)));s=DAOStarFinder(fwhm=.16/px,threshold=5*sd)(J);q=np.c_[s['x_centroid'],s['y_centroid']]
    r,d=w.all_pix2world(q[:,0],q[:,1],0);S=np.c_[(r-RA)*c*3600,(d-DE)*3600];br=ref>np.percentile(ref,93);O=(S[:,None]-P[br][None]).reshape(-1,2);O=O[(abs(O)<1.5).all(1)]
    e=np.arange(-1.5,1.51,.06);H,xe,ye=np.histogram2d(O[:,0],O[:,1],bins=[e,e]);i,j=np.unravel_index(H.argmax(),H.shape);sh=np.array([xe[i]+.03,ye[j]+.03])
    T=cKDTree(P[br]);vis=f.split('_')[2];M0=REG.get(vis);M=None
    for tol in(.12,.08,.06):   # affine refine
        X=S-sh if M is None else np.c_[S,np.ones(len(S))]@M
        dd,k=T.query(X);g=dd<tol;M=np.linalg.lstsq(np.c_[S[g],np.ones(g.sum())],P[br][k[g]],rcond=None)[0]
    if band=='f555w': REG[vis]=M
    best=None
    for MM in [M]+([M0] if M0 is not None and band!='f555w' else []):
        X=np.c_[S,np.ones(len(S))]@MM;dd,k=T.query(X);g=dd<.06;rms=np.sqrt(np.mean(dd[g]**2)/2);inv=np.linalg.inv(MM[:2]);Q=(P-MM[2])@inv
        xy=np.c_[w.all_world2pix(RA+Q[:,0]/3600/c,DE+Q[:,1]/3600,0)];xy=xy if xy.shape[1]==2 else xy.T
        ap=CircularAperture(xy,.14/px);bg=ApertureStats(np.nan_to_num(I),CircularAnnulus(xy,.3/px,.55/px)).median;F=np.array(aperture_photometry(I,ap)['aperture_sum'])-bg*ap.area
        cal=np.isfinite(F)&(ref>(.6 if band!='f814w' else 1.5))&(ref<20);z=np.median(F[cal]/ref[cal]);F/=z
        sim=np.isfinite(F)&(abs(np.log(ref/ref[it]))<.25);dF=F[sim]-ref[sim];e1=1.48*np.median(abs(dF-np.median(dF)))
        if best is None or e1<best[0]: best=(e1,xy.copy(),F.copy(),z,rms,g.sum(),cal.sum(),sim.sum(),dF)
    e1,xy,F,z,rms,_n,_c,_s,dF=best;g=np.ones(_n);cal=np.ones(_c);sim=np.ones(_s)
    rows.append((band,h.header['MJD'],F[it],e1,ref[it],rms,g.sum(),cal.sum(),sim.sum(),np.median(dF)));np.savez(f's2/reg_{f.split("/")[-1][:-5]}.npz',px=xy[it],z=z)
print('band  MJD     flux  +-(scatter of similar stars)  2003   regrms nmatch ncal nsim offset')
for b in('f814w','f555w','f439w'):
    R=[r for r in rows if r[0]==b]
    for r in R: print('%s %.1f %6.3f +- %.3f   %.3f   %.3f %d %d %d %+.3f'%r)
    if R: v,e=np.array([r[2] for r in R]),np.array([r[3] for r in R]);W=1/e**2;print('  mean',round((v*W).sum()/W.sum(),3),'+-',round(W.sum()**-.5,3),'chi2/dof about mean %.1f/%d'%((((v-(v*W).sum()/W.sum())/e)**2).sum(),len(v)-1))
