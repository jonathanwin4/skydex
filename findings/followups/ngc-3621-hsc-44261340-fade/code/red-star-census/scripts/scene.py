# Fit an image with the 2003 Hubble scene through a free (delta-basis) kernel, then measure what is left at the star.
# M contains the star at 2003 brightness, so frac = 1 + residual/star : 1 = as in 2003, 0 = gone.
import numpy as np,sys,warnings
warnings.filterwarnings('ignore')
from astropy.io import fits
from astropy.wcs import WCS
from astropy.wcs.utils import proj_plane_pixel_scales
from scipy.ndimage import map_coordinates,gaussian_filter
from scipy.signal import fftconvolve
R,D=169.553735,-32.828286
AB={'V':25.876,'I':23.164}
def hst(lam):
    t=np.clip(np.log(lam/.5361)/np.log(.8048/.5361),0,1);a=fits.open('hst/cutv.fits')[0];b=fits.open('hst/cut.fits')[0]
    m=(1-t)*np.nan_to_num(a.data)+t*np.nan_to_num(b.data);F=10**((23.9-((1-t)*AB['V']+t*AB['I']))/2.5);return m.astype(float),WCS(b.header),F
def ground(M,wm,w,shape,pre):
    s=float(np.mean(proj_plane_pixel_scales(w)))*3600;g=gaussian_filter(M,pre/2.355/.04)*(s/.04)**2
    y,x=np.mgrid[:shape[0],:shape[1]];ra,de=w.all_pix2world(x,y,0);X,Y=wm.all_world2pix(ra,de,0);return map_coordinates(g,[Y,X],order=1),s
def star(shape,xc,yc,s,pre):
    y,x=np.mgrid[:shape[0],:shape[1]];q=pre/2.355/s;g=np.exp(-((x-xc)**2+(y-yc)**2)/2/q**2);return g/(2*np.pi*q*q)
def fit(I,T,sg,r2,s,rad,k,hole,lamr=1e-3,it=4):
    h=k;n=I.shape[0];c=n//2;H=int(rad/s);sl=slice(c-H,c+H+1);y,x=np.mgrid[-H:H+1,-H:H+1]
    cols=[T[c-H+j:c+H+1+j,c-H+i:c+H+1+i].ravel() for j in range(-h,h+1) for i in range(-h,h+1)]
    A=np.c_[np.array(cols).T,np.ones(x.size),x.ravel()/H,y.ravel()/H,(x*x).ravel()/H**2,(y*y).ravel()/H**2,(x*y).ravel()/H**2]
    b=I[sl,sl].ravel();rr=np.hypot(x,y).ravel()*s;good=np.isfinite(b)&(rr<rad)&(rr>hole);W=good.copy()
    L=np.zeros(A.shape[1]);j,i=np.mgrid[-h:h+1,-h:h+1];L[:len(cols)]=(1+(np.hypot(i,j).ravel()/h)**2*3)
    for _ in range(it):
        Aw=A[W];N=Aw.T@Aw;tr=np.trace(N[:len(cols),:len(cols)])/len(cols);p=np.linalg.solve(N+np.diag(L*lamr*tr),Aw.T@b[W]);res=b-A@p;m=1.48*np.nanmedian(abs(res[W]));W=good&(abs(res)<4.5*m)
    return p[:len(cols)].reshape(2*h+1,2*h+1),(b-A@p).reshape(x.shape),m,H
def measure(res,P,s,H,rmin,rmax):
    # matched filter with local constant, at target and at every control position
    hw=P.shape[0]//2;one=np.ones_like(P);n=P.size;r=np.nan_to_num(res)
    q=P-P.mean();amp=fftconvolve(r,q[::-1,::-1],mode='same')/(q*q).sum()
    y,x=np.mgrid[-H:H+1,-H:H+1];rr=np.hypot(x,y)*s;return amp,rr
def run(I,w,lam,pre=.4,rad=30,k=5,hole=1.2,lamr=1e-3,verbose=1,label=''):
    M,wm,F=hst(lam);T,s=ground(M,wm,w,I.shape,pre);tx,ty=w.all_world2pix(R,D,0)
    K,res,m,H=fit(I,T,1,None,s,rad,k,hole,lamr);c=I.shape[0]//2
    u=star((41,41),20+float(tx)-c,20+float(ty)-c,s,pre);P=fftconvolve(u,K[::-1,::-1],mode='same')[8:33,8:33]
    amp,rr=measure(res,P,s,H,0,0);a0=amp[H,H]
    ctl=amp[(rr>2)&(rr<rad-3)];med=np.median(ctl);sd=1.4826*np.median(abs(ctl-med));near=amp[(rr>1.2)&(rr<4)]
    fr=1+a0/F;e=sd/F
    if verbose: print(f'{label:16s} K.sum={K.sum():.3g} star={F:.3f}uJy resid={a0:+.3f} frac={fr:+.2f} +- {e:.2f}  near-field median {1+np.median(near)/F:+.2f}-1 sd {np.std(near)/F:.2f}')
    return fr,e,K,res,amp,rr,F,P,H
