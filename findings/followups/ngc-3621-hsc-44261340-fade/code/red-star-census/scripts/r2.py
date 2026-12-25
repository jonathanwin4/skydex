import sys;sys.path.insert(0,'code')
from scene import *
from stack_look import psf
import glob
FR=.52 # expected 2003 R-band flux, uJy (geometric V-I interpolation; red-giant colours give the same)
def model(lam):
    t=np.log(lam/.5361)/np.log(.8048/.5361);a=np.nan_to_num(fits.open('hst/cutv.fits')[0].data).astype(float);b=fits.open('hst/cut.fits')[0];w=WCS(b.header);b=np.nan_to_num(b.data).astype(float)
    x0,y0=w.all_world2pix(R,D,0);y,x=np.mgrid[:a.shape[0],:a.shape[1]];r=np.hypot(x-x0,y-y0)*.04
    rng=np.random.default_rng(0)
    for q in (a,b): m=(r>.2)&(r<.42)&(np.hypot(x-x0+(-.064/.04),y-y0-(.277/.04))*.04>.14);v=np.median(q[m]);q[r<.17]=v
    va,vb=gaussian_filter(a,1.2),gaussian_filter(b,1.2);lin=(1-t)*a+t*b;ok=(va>1e-3)&(vb>1e-3)
    rat=np.where(ok,(np.maximum(va,1e-9)**(1-t)*np.maximum(vb,1e-9)**t)/np.maximum((1-t)*va+t*vb,1e-9),1);return lin*np.clip(rat,.3,1),w
def stack(fs,sm=1):
    A=[];W=[]
    for f in fs:
        h=fits.open(f)[0];w=WCS(h.header);n=h.data.shape[0]//2;q=psf(h.data,w,hw=7);d=(h.data-np.nanmedian(h.data[n-100:n+100,n-100:n+100]))/q[3];sd=1.48*np.nanmedian(abs(d[n-60:n+60,n-60:n+60]-np.nanmedian(d[n-60:n+60,n-60:n+60])));A.append(d);W.append(1/(sd*q[0])**2);print(f,'fwhm" %.2f'%q[0],'sd %.3f'%sd)
    A=np.array(A);W=np.array(W)[:,None,None]*np.isfinite(A);return np.nansum(np.where(np.isfinite(A),A,0)*W,0)/np.where(W.sum(0)>0,W.sum(0),np.nan),w
M,wm=model(.652);O={}
for y,g in (('2000',[f for f in sorted(glob.glob('wfi/r_2000*')) if 'T052141' not in f]),('2004',sorted(glob.glob('emmi/r_*'))),('2008',sorted(glob.glob('wfi/r_2008*')))):
    I,w=stack(g);O[y]=(I,w);pre=.4;T,s=ground(M,wm,w,I.shape,pre);c=I.shape[0]//2;tx,ty=[float(v) for v in w.all_world2pix(R,D,0)]
    for rad,k in ((30,5),(20,4)) if y!='2004' else ((30,4),(20,3)):
        K,res,m,H=fit(I,T,1,None,s,rad,k,1.2);P=fftconvolve(star((41,41),20+tx-c,20+ty-c,s,pre),K[::-1,::-1]*0+K,mode='same')[8:33,8:33]
        amp,rr=measure(res,P,s,H,0,0);ctl=amp[(rr>2)&(rr<rad-3)];nr=amp[(rr>1.)&(rr<4)];md=np.median(ctl);sd=1.4826*np.median(abs(ctl-md));print(y,'rad',rad,'flux now %.2f uJy, frac of 2003 %.2f +- %.2f | far-control median %.2f; near(1-4") median %.2f sd %.2f | bias-corr frac %.2f'%(amp[H,H],amp[H,H]/FR,sd/FR,md/FR,np.median(nr)/FR,np.std(nr)/FR,(amp[H,H]-np.median(nr))/FR))
        np.savez(f'wfi/fit_{y}_{rad}.npz',res=res,P=P,s=s)
import pickle;pickle.dump({k:(v[0].astype('f4'),v[1].to_header_string()) for k,v in O.items()},open('wfi/stacks.pkl','wb'))
