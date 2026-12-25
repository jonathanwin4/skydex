"""Maximum-likelihood single-transit fits: (a) archive products, (b) injection-recovery in this star's own light curve."""
import sys,numpy as np; sys.path.insert(0,__file__.rsplit('/',1)[0] if '/' in __file__ else '.'); import transit_fit as F, batman, celerite2; from celerite2 import terms
from scipy.optimize import minimize; from astropy.io import fits
def mk(t,tc,exp,ss,k=.11,b=.24,rho=1.88):
    p=batman.TransitParams(); a=F.aR(rho); p.t0=tc;p.per=F.P;p.rp=k;p.a=a;p.inc=np.degrees(np.arccos(b/a));p.ecc=0;p.w=90;p.u=[.38,.21];p.limb_dark='quadratic'; return p,batman.TransitModel(p,t,supersample_factor=ss,exp_time=exp)
def one(t,f,tc,exp,ss):
    p,m=mk(t,tc,exp,ss); X=np.column_stack([np.ones(len(t)),t-tc]); n=np.median(np.abs(np.diff(f)))*1.05
    def nll(x,full=False):
        dt,k,lj,lA,lL=x
        if abs(dt)>.12 or not .01<k<.3 or not np.log(.15)<lL<np.log(5) or not -11<lA<-3.5: return 1e10
        p.t0=tc+dt;p.rp=k; tr=m.light_curve(p); Z=X*tr[:,None]; g=celerite2.GaussianProcess(terms.Matern32Term(sigma=np.exp(lA),rho=np.exp(lL)),mean=0.); g.compute(t,diag=np.full(len(t),np.exp(2*lj)))
        i=g.apply_inverse(Z); w=np.linalg.solve(Z.T@i,i.T@f); return -g.log_likelihood(f-Z@w)+.5*((lA+7)/1.5)**2
    best=None
    for d0 in(-.04,0,.04):
        r=minimize(nll,[d0,.108,np.log(n),-7,-.7],method='Nelder-Mead',options=dict(maxiter=900,xatol=1e-4,fatol=.02,initial_simplex=np.array([d0,.108,np.log(n),-7,-.7])+np.vstack([np.zeros(5),np.diag([.02,.01,.2,1,.5])])))
        if best is None or r.fun<best.fun: best=r
    return best.x[0],best.x[1]
def clean(t,f):
    med=np.array([np.median(f[np.abs(t-x)<.12]) for x in t]); r=f-med; g=np.abs(r)<4.5*1.4826*np.median(np.abs(r)); return t[g],f[g]
if sys.argv[1]=='prod':
    for s,name,c in((8,'qlp8','SAP_FLUX'),(36,'qlp36','SAP_FLUX'),(8,'tglc8','cal_psf_flux'),(8,'tglc8','cal_aper_flux'),(8,'tars8','FLUX'),(36,'tars36','FLUX'),(8,'el8','CORR_FLUX'),(8,'el8','PCA_FLUX')):
        d=fits.open('hlsp/'+name)[1].data; tn='time' if 'time' in d.columns.names else 'TIME'; t=d[tn].astype(float); f=d[c].astype(float); q=np.zeros(len(t),int)
        for z in('QUALITY','TESS_flags','TGLC_flags'):
            if z in d.columns.names: q|=d[z].astype(int)&~4096
        m=(q==0)&np.isfinite(t)&np.isfinite(f)&(np.abs(t-F.EV[s])<1.5); t,f=t[m],f[m]; f=f/np.median(f); t,f=clean(t,f); dt,k=one(t,f,F.EV[s],F.EXP[s]/86400,F.SS[s]); print(f'S{s} {name} {c}: Tc {F.EV[s]+dt:.4f} k (no dilution correction) {k:.4f}  n {len(t)}')
else:
    s=int(sys.argv[2]); d=np.load(f'lc_447960604_{s}.npz'); T,q,f=d['T'],d['q'],d['f1.0']; m=(q==0)&np.isfinite(T)&np.isfinite(f); T,f=T[m],f[m]; f=f/np.median(f); rng=np.random.default_rng(s); out=[]
    skip=[1522.863,1566.27,2286.058,3746.733,4357.77,4369.663]; tries=0
    while len(out)<int(sys.argv[3]) and tries<9999:
        tries+=1; tc=rng.uniform(T[0]+.6,T[-1]-.6); m=np.abs(T-tc)<1.5; t=T[m]; cad=F.EXP[s]/86400
        if min(abs(tc-z) for z in skip)<.75 or (np.abs(t-tc)<.16).sum()*cad<.28 or (t<tc-.2).sum()*cad<.4 or (t>tc+.2).sum()*cad<.4: continue
        y=f[m].copy()
        for z in skip: g=np.abs(t-z)>.25; t,y=t[g],y[g]
        p,mm=mk(t,tc,cad,F.SS[s]); y=y*mm.light_curve(p); y/=np.median(y); t,y=clean(t,y); a=tc+rng.normal(0,.003); dt,k=one(t,y,a,cad,F.SS[s]); out.append((a+dt-tc,k-.11,tc))
    o=np.array(out); mad=lambda x:1.4826*np.median(np.abs(x-np.median(x))); print(f'inject S{s}: n {len(o)}; dk median {np.median(o[:,1]):+.4f} mean {o[:,1].mean():+.4f} scatter {mad(o[:,1]):.4f} (std {o[:,1].std():.4f}); dt median {np.median(o[:,0])*1440:+.1f} min scatter {mad(o[:,0])*1440:.1f} (std {o[:,0].std()*1440:.1f}); |dt|>30 min {np.mean(np.abs(o[:,0])>30/1440):.3f}, >60 {np.mean(np.abs(o[:,0])>60/1440):.3f}')
    np.save(f'inj_{s}.npy',o)
