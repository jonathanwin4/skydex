"""Joint limb-darkened fit of three TESS transits. Usage: transit_fit.py VARIANT STEPS [TIC]
Each transit has its own mid-time. Shared: k, b, stellar density, limb darkening. Per sector: target share of the light, jitter, GP amplitude, baseline."""
import sys,json,numpy as np,batman,emcee,celerite2,time
from celerite2 import terms
TIC='282901810' if '282901810' in sys.argv else '447960604'
EXP={6:1800.,8:1800.,33:600.,36:600.,87:200.,110:200.}; SS={k:{1800.:9,600.:5,200.:2}[v] for k,v in EXP.items()}
if TIC=='447960604': EV={8:1522.863,36:2286.058,110:4357.770}; P=109.035; RSTAR=.771227; A0=117; RHO=1.818; LD=[.41,.22,.1]; AP='1.0'
else: EV={6:1487.325,33:2207.894,87:3672.268}; P=23.244021; RSTAR=.871944; A0=37; RHO=1.262; LD=[.39,.23,.1]; AP='1.5'
RSUN_RJ=695700/71492.; REARTH=695700/6378.1
def getlc(s,kind,w):
    a=np.load(f'psf_{TIC}_{s}.npz'); share=a['share']
    if kind=='psf': T,q,f,sh=a['T'],a['q'],a['f'],1.0
    else:
        d=np.load(f'lc_{TIC}_{s}.npz'); T,q,f=d['T'],d['q'],d['f'+kind]; sh=float(share[['1.0','1.5','2.0'].index(kind)])
    m=(q==0)&np.isfinite(T)&np.isfinite(f)&(np.abs(T-EV[s])<w)
    if s==110: m&=T<EV[s]+.95      # scattered light rises after this
    t,f=T[m],f[m]; o=np.abs(t-EV[s])>.2; f=f/np.median(f[o])
    med=np.array([np.median(f[np.abs(t-x)<.12]) for x in t]); r=f-med; g=np.abs(r)<4.5*1.4826*np.median(np.abs(r)); return t[g],f[g],sh
def build(c):
    D={}
    for s in c['sectors']:
        t,f,sh=getlc(s,c['ap'],c['w']); p=batman.TransitParams(); p.t0=EV[s];p.per=P;p.rp=.11;p.a=A0;p.inc=89.9;p.ecc=0;p.w=90;p.u=[.38,.21];p.limb_dark='quadratic'
        D[s]=dict(t=t,f=f,sh=sh,p=p,m=batman.TransitModel(p,t,supersample_factor=SS[s],exp_time=EXP[s]/86400),X=np.column_stack([np.ones(len(t)),t-EV[s]]+([(t-EV[s])**2] if c['poly']==2 else [])),n=np.median(np.abs(np.diff(f)))*1.4826/2**.5)
    return D
def names(c):
    n=['k','b','lnrho','u1','u2']
    for s in c['sectors']: n+=[f'dt{s}',f'share{s}',f'lnj{s}']+([f'lnA{s}'] if c['gp'] else [])
    return n+(['lnL'] if c['gp'] else [])
def aR(rho): return 4.2066*(rho*P*P)**(1/3)   # rho in solar units, P in d
def lnp(x,c,D,N,ret=False):
    d=dict(zip(N,x)); k,b,u1,u2=d['k'],d['b'],d['u1'],d['u2']
    if not(.02<k<.3 and 0<=b<1+k and u1>=0 and u1+u2<1 and u1+2*u2>=0 and -3<d['lnrho']<4): return -np.inf
    rho=np.exp(d['lnrho']); a=aR(rho); lp=0.
    if c['rho'] is not None: lp-=.5*((d['lnrho']-np.log(c['rho'][0]))/c['rho'][1])**2
    if c['ld']: lp-=.5*((u1-c['ld'][0])/c['ld'][2])**2+.5*((u2-c['ld'][1])/c['ld'][2])**2
    if c['gp']:
        if not np.log(c['Lmin'])<d['lnL']<np.log(5): return -np.inf
    mod={}
    for s,q in D.items():
        dt,sh,lj=d[f'dt{s}'],d[f'share{s}'],d[f'lnj{s}']
        if abs(dt)>.12 or not .5<sh<1.3 or not -9<lj<-3: return -np.inf
        lp-=.5*((sh-q['sh'])/c['sherr'])**2
        p=q['p'];p.t0=EV[s]+dt;p.rp=k;p.a=a;p.inc=np.degrees(np.arccos(b/a));p.u=[u1,u2]
        tr=1+(q['m'].light_curve(p)-1)*sh; y=q['f']; X=q['X']*tr[:,None]; var=np.exp(2*lj)
        if c['gp']:
            lA=d[f'lnA{s}']
            if not -11<lA<-3.5: return -np.inf
            lp-=.5*((lA+7)/1.5)**2
            g=celerite2.GaussianProcess(terms.Matern32Term(sigma=np.exp(lA),rho=np.exp(d['lnL'])),mean=0.)
            try: g.compute(q['t'],diag=np.full(len(y),var),quiet=True)
            except Exception: return -np.inf
            iX=g.apply_inverse(X); A=X.T@iX; w=np.linalg.solve(A,iX.T@y); r=y-X@w; ll=g.log_likelihood(r)
        else:
            A=X.T@X/var; w=np.linalg.solve(A,X.T@y/var); r=y-X@w; ll=-.5*(r@r/var+len(y)*np.log(2*np.pi*var))
        lp+=ll-.5*np.linalg.slogdet(A)[1]; mod[s]=(tr,X@w,w)
        if ret and c['gp']: mod[s]=mod[s]+(g.predict(r),)
    return mod if ret else (lp if np.isfinite(lp) else -np.inf)
BASE=dict(sectors=list(EV),ap=AP,w=1.5,gp=True,Lmin=.15,poly=1,rho=[RHO,.10],ld=LD,sherr=.03)
VAR={'main':{},'r15':dict(ap='1.5'),'r20':dict(ap='2.0'),'psf':dict(ap='psf'),'nogp':dict(gp=False,poly=2),'w10':dict(w=1.0),'freerho':dict(rho=None),'freeld':dict(ld=None)}|{f's{s}':dict(sectors=[s]) for s in EV}
if __name__=='__main__':
    v=sys.argv[1]; ns=int(sys.argv[2]); c=BASE|VAR[v]; D=build(c); N=names(c); rng=np.random.default_rng(7); t0=time.time()
    x0=[]
    for n in N: x0.append({'k':.108,'b':.3,'lnrho':.6,'u1':.38,'u2':.21,'lnL':-.5}.get(n, 0. if n[:2]=='dt' else D[int(n[5:])]['sh'] if n[:5]=='share' else np.log(D[int(n[3:])]['n']) if n[:3]=='lnj' else -7.))
    sc=np.array([.003 if n=='k' else .1 if n=='b' else .05 if n in('lnrho','u1','u2') else .004 if n[:2]=='dt' else .02 if n[:5]=='share' else .1 for n in N])
    nw=max(40,2*len(N)+2); p0=np.array(x0)+sc*rng.normal(size=(nw,len(N))); p0[:,1]=np.abs(p0[:,1])
    mv=[(emcee.moves.DEMove(),.7),(emcee.moves.DESnookerMove(),.1),(emcee.moves.StretchMove(),.2)]
    S=emcee.EnsembleSampler(nw,len(N),lnp,args=(c,D,N),moves=mv); S.run_mcmc(p0,ns)
    ch=S.get_chain(); tau=emcee.autocorr.integrated_time(ch[ns//3:],quiet=True); f=S.get_chain(discard=ns//3,flat=True); lp=S.get_log_prob(discard=ns//3,flat=True)
    h=ch[ns//3:]; m=h.reshape(2,-1,nw,len(N)) if h.shape[0]%2==0 else h[:-1].reshape(2,-1,nw,len(N))
    np.savez_compressed(f'fit_{TIC}_{v}.npz',chain=f[::5],lp=lp[::5],names=N,cfg=json.dumps(c),best=f[lp.argmax()])
    i={n:j for j,n in enumerate(N)}; k,b=f[:,0],f[:,1]; a=aR(np.exp(f[:,2])); si=np.sqrt(1-(b/a)**2)
    q=lambda z:'%.5f +%.5f -%.5f'%(np.median(z),np.percentile(z,84.13)-np.median(z),np.median(z)-np.percentile(z,15.87))
    t14=P/np.pi*np.arcsin(np.sqrt(np.clip((1+k)**2-b*b,0,None))/a/si)*24
    print(f'{v}: {time.time()-t0:.0f}s accept {S.acceptance_fraction.mean():.2f} max tau {tau.max():.0f}, eff n {len(f)/tau.max():.0f}; halves k {np.median(m[0][...,0]):.5f} {np.median(m[1][...,0]):.5f}; maxlp {lp.max():.1f}')
    print('  k',q(k),'| b',q(b),'| T14 h',q(t14),'| rho',q(np.exp(f[:,2])),'| u1',q(f[:,3]),'| u2',q(f[:,4]))
    print('  Rp (RJ), R* fixed:',q(k*RSTAR*RSUN_RJ),' '.join(f'| Tc{s} {EV[s]+np.median(f[:,i["dt%d"%s]]):.4f}+-{f[:,i["dt%d"%s]].std():.4f}' for s in D))
