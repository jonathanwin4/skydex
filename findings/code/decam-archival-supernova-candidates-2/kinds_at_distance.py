"""Odds of each supernova kind when the distance is fixed by the galaxy.
Reference copy: needs the working files named inside (a folder ./work) and is not run by analyze.py."""
import os,sys,time,pickle,numpy as np,pandas as pd,warnings; warnings.filterwarnings('ignore')
C='work/'; C2=C+'spx/'; import snfit
from tmpl import Z,PH,BANDS
from scipy.stats import chi2 as X2
F=snfit.F; TY=snfit.TY; fam=list(snfit.MB); KMW=snfit.KMW
RATE={'Ia':.20,'Ia-91bg':.03,'II':.50,'IIb':.08,'Ib':.06,'Ic':.06,'Ic-BL':.015,'IIn':.055}
GRP={'Ia':'Ia','Ia-91bg':'Ia','II':'II','IIb':'Ibc','Ib':'Ibc','Ic':'Ibc','Ic-BL':'Ibc','IIn':'IIn'}
def kinds(t,b,f,e,ebv,lo,hi,z,sz,te=.12):
    ib=np.array([BANDS.index(x) for x in b]); ext=np.array([10**(-.4*KMW[x]*ebv) for x in b]); T0=np.arange(lo-120,hi+25,2.)
    zp=((Z-z)/sz)**2; keep=np.where(zp<max(6.3,zp.min()+.1))[0]; dz=np.gradient(Z); L={k:[] for k in fam}; best={}
    for q in keep:
        ph=(t[None]-T0[:,None])/(1+Z[q]); x=(ph-PH[0])/2.; k=np.clip(np.floor(x).astype(int),0,len(PH)-2); w=np.clip(x-k,0,1); G=F[:,q]
        m=(G[:,ib[None],k]*(1-w)+G[:,ib[None],k+1]*w)*ext; m[:,ph<PH[0]]=0
        for ty in fam:
            i=np.where(TY==ty)[0]; mu,sg=snfit.MB[ty]; u=np.linspace(-3,3,19)
            for v_ in u:
                mm=m[i]*10**(-.4*(mu+v_*sg+19)); var=e**2+(te*mm)**2; c=((f-mm)**2/var).sum(2); ll=-.5*c-.5*np.log(var/e**2).sum(2)-.5*v_*v_-.5*zp[q]
                L[ty].append((ll.max(),np.log(np.exp(ll-ll.max()).mean())+ll.max()+np.log(dz[q])))
                a=np.unravel_index(ll.argmax(),ll.shape)
                if ty not in best or ll[a]>best[ty]['ll']: best[ty]=dict(ll=ll[a],chi2=c[a],z=Z[q],t0=T0[a[1]],MB=mu+v_*sg,ji=int(i[a[0]]),iz=int(q),tmpl=snfit.J[i[a[0]]][1])
    lev={ty:np.logaddexp.reduce([v[1] for v in L[ty]])+np.log(RATE[ty]) for ty in fam}; mx=max(lev.values()); p={ty:np.exp(v-mx) for ty,v in lev.items()}; s=sum(p.values()); g={}
    for ty in fam: g[GRP[ty]]=g.get(GRP[ty],0)+p[ty]/s
    c=min(b['chi2'] for b in best.values()); return dict(P=g,best=best,chi2=c,n=len(t),gof=float(X2.sf(c,max(1,len(t)-3))),fine={k:v/s for k,v in p.items()})

if __name__=='__main__':
    J={j[0]:j[1:] for j in pickle.load(open(C+'fit_in.pkl','rb'))}; q=pd.read_csv(sys.argv[1]); k_=int(sys.argv[2]); n_=int(sys.argv[3]); pre=sys.argv[4]
    for r in q.iloc[k_::n_].itertuples():
        fn=C2+f'{pre}_{r.tag}.pkl'
        if os.path.exists(fn): continue
        t0=time.time(); D,lo,hi=J[r.tag]; k=kinds(D.mjd.values.astype(float),list(D.f),D.flux.values.astype(float),D.e.values.astype(float),r.ebv,lo,hi,r.z,r.sz); pickle.dump(k,open(fn,'wb')); b=k['best']; bt=max(b,key=lambda t:b[t]['ll'])
        print(r.tag,'z',r.z,{a:round(v,3) for a,v in k['P'].items()},'gof',round(k['gof'],3),'n',k['n'],bt,b[bt]['tmpl'],round(b[bt]['MB'],1),round(time.time()-t0,1),flush=True)
    print('END',flush=True)
