import sys;sys.path.insert(0,'code')
from scene import *
import pickle
from scipy.ndimage import map_coordinates
FR=.52;S=pickle.load(open('wfi/stacks.pkl','rb'));rng=np.random.default_rng(4)
def G(y): I,h=S[y];return I.astype(float),WCS(fits.Header.fromstring(h))
def regrid(I,w,wo,n):
    y,x=np.mgrid[:n,:n];ra,de=wo.all_pix2world(x,y,0);X,Y=w.all_world2pix(ra,de,0);sc=(np.mean(proj_plane_pixel_scales(wo))/np.mean(proj_plane_pixel_scales(w)))**2
    b=~np.isfinite(I);o=map_coordinates(np.where(b,0,I),[Y,X],order=3)*sc;o[map_coordinates(b.astype(float),[Y,X],order=1)>.01]=np.nan;return o
E,we=G('2004');n=300;c0=E.shape[0]//2;E=E[c0-150:c0+150,c0-150:c0+150];we=we.deepcopy();we.wcs.crpix-=c0-150
def psfof(I,s,fw): return None
def go(ref,rad,k,inj=None):
    I,w=G(ref);T=regrid(I,w,we,n);s=.332;H=int(rad/s);D_=E.copy();T0=np.nan_to_num(T)
    # kernel fitted from ref -> 2004; star profile in 2004 comes from the measured EMMI Moffat (0.80")
    y,x=np.mgrid[-12:13,-12:13]
    def moff(dx,dy,fw=.80,b=3.2): a=fw/s/2/np.sqrt(2**(1/b)-1);q=(1+((x-dx)**2+(y-dy)**2)/a**2)**-b;return q*(b-1)/np.pi/a**2
    P=moff(0,0)
    if inj:
        for (i,j,f) in inj: D_[150+j-12:150+j+13,150+i-12:150+i+13]+=f*P
    K,res,m,H=fit(D_,T0,1,None,s,rad,k,1.2);amp,rr=measure(res,P,s,H,0,0);return amp,rr,H,K,res
for ref in ('2008','2000'):
    for rad,k in ((30,4),(20,3)):
        amp,rr,H,K,res=go(ref,rad,k);ctl=amp[(rr>2)&(rr<rad-3)];nr=amp[(rr>1.)&(rr<4)];sd=1.4826*np.median(abs(ctl-np.median(ctl)))
        print(f'2004 minus {ref} r{rad}: diff {amp[H,H]:+.2f} uJy +- {sd:.2f} ({(amp[H,H]-np.median(ctl))/sd:.1f} sigma); near median {np.median(nr):+.2f} sd {np.std(nr):.2f}; controls above target: {(ctl>=amp[H,H]).sum()}/{ctl.size}; Ksum {K.sum():.2f}')
        if ref=='2008' and rad==30:
            q=amp.copy();q[rr>3]=-9;j,i=np.unravel_index(q.argmax(),q.shape);print('   peak offset from star (E,N arcsec): %.2f %.2f'%(-(i-H)*.332,(j-H)*.332))
got=[]
for t in range(5):
    p=[]
    while len(p)<8:
        a,b=rng.integers(-75,76,2)
        if 9<np.hypot(a,b)<78 and all(np.hypot(a-u,b-v)>16 for u,v,_ in p): p.append((int(a),int(b),.78))
    amp,rr,H,*_=go('2008',30,4,p);amp0=go('2008',30,4)[0] if t==0 else amp0;got+=[amp[H+b,H+a] for a,b,_ in p]
got=np.array(got);print('fake 0.78 uJy stars: recovered median %.2f sd %.2f  n %d'%(np.median(got),got.std(),len(got)))
# ordinary red stars: does a steady star with the same colour fake a 2004-2008 change?
def cat():
    a=np.nan_to_num(fits.open('hst/cutv.fits')[0].data);h=fits.open('hst/cut.fits')[0];b=np.nan_to_num(h.data);w=WCS(h.header);q=np.load('hst/cat.npz');X,Y=w.all_world2pix(q['ra'],q['dec'],0);o=[]
    for x,y,r,d in zip(X,Y,q['ra'],q['dec']):
        if np.hypot((r-R)*.8403,d-D)*3600>26: continue
        i,j=int(round(x)),int(round(y));u,v=np.mgrid[-14:15,-14:15];rr=np.hypot(u,v);z=[]
        for m in (a,b): s_=m[j-14:j+15,i-14:i+15];z.append((s_[rr<4]-np.median(s_[(rr>8)&(rr<13)])).sum()/.82)
        o.append((r,d,*z))
    return np.array(o)
C=cat();amp,rr,H,*_=go('2008',30,4);X,Y=we.all_world2pix(C[:,0],C[:,1],0);X-=150-H;Y-=150-H
VI=2.5*np.log10(C[:,3]/np.maximum(C[:,2],.02));sel=(VI>1.8)&(C[:,3]>.8)&(C[:,3]<4)&(np.hypot(X-H,Y-H)*.332>1.5);v=map_coordinates(amp,[Y[sel],X[sel]],order=1)
print('red control stars n',sel.sum(),'median F814W %.2f VI %.2f'%(np.median(C[sel,3]),np.median(VI[sel])),'2004-2008 diff median %.2f sd %.2f max %.2f'%(np.median(v),1.48*np.median(abs(v-np.median(v))),v.max()))
