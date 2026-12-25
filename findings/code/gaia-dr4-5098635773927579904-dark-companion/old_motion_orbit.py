"""Sky path at earlier epochs predicted by the orbit, from Gaia data only.  python3 old_motion_orbit.py 5098635773927579904 2017.908"""
import sys,csv,numpy as np; import orbit
csv.field_size_limit(10**8); i=sys.argv[1]; rows=list(csv.DictReader(open('in/EPOCH_ASTROMETRY.csv'))); d=orbit.reduce_epochs(rows); ra0,de0=float(rows[0]['ra0']),float(rows[0]['dec0'])
w=1/d['s']; k=max(1,orbit.fit(d)['chi2']/(len(w)-12)); rng=np.random.default_rng(1)
T=np.array([1955.,1980,1985.75,2000,2012.93,2015.,2017.5,2019.5])-2017.5
def path(P,e,Tp,p):
    out=[]
    for ps in (np.pi/2,0): # sin=1 -> RA ; cos=1 -> Dec
        q=dict(t=T,psi=np.full(len(T),ps),f=np.zeros(len(T)),s=np.ones(len(T)),y=np.zeros(len(T))); A=np.hstack([orbit.base(q),orbit.orbit_cols(q,P,e,Tp)]); A[:,2]=0; out.append(A@p)
    return np.array(out)
R=[];TP=float(sys.argv[2])-2017.5
for P in np.geomspace(12,300,40):
    for e in np.linspace(.5,.985,60):
        for Tp in np.linspace(TP-.25,TP+.25,50):
            p,c=orbit.lsq(np.hstack([orbit.base(d),orbit.orbit_cols(d,P,e,Tp)]),d['y'],w); R.append((c/k,P,e,Tp,p))
c=np.array([r[0] for r in R]); print('min',c.min(),'n<9',(c<c.min()+9).sum())
W=np.exp(-(c-c.min())/2); J=rng.choice(len(R),400,p=W/W.sum()); X=np.array([path(*R[j][1:]) for j in J])
print('ra0,dec0',ra0,de0); 
for n,t in enumerate(T+2017.5): print(t,'RA %.1f+-%.1f Dec %.1f+-%.1f mas'%(X[:,0,n].mean(),X[:,0,n].std(),X[:,1,n].mean(),X[:,1,n].std()))
u=(X[:,:,5]-X[:,:,1])/35; print('orbit: mean PM 1980-2015',u.mean(0),u.std(0)); v=(X[:,:,3]-X[:,:,0])/45; print('orbit: mean PM 1955-2000',v.mean(0),v.std(0)); s=np.array([R[j][4][3:5] for j in J]); print('systemic',s.mean(0),s.std(0)); print('P',np.percentile([R[j][1] for j in J],[16,50,84]))
for q in (1,2,3):
    p,_=orbit.lsq(orbit.base(d,q),d['y'],w); print('order',q,'pm at 2017.5',p[3:5], 'acc' ,p[5:7])
