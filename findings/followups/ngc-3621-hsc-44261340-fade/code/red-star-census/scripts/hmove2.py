import numpy as np,glob
from scipy.spatial import cKDTree
R,D=169.553735,-32.828286;z=np.load('hst/merged.npz');A,xy=z['A'],z['xy'];bn=A[:,10].astype(int)
a,b=xy[bn==8],xy[bn==7];dd=cKDTree(b).query(a,distance_upper_bound=.6);br=(A[bn==8,2]>1.5)
O=(b[A[bn==7,2]>1.5][None]-a[br][:,None]).reshape(-1,2) if br.sum()*(A[bn==7,2]>1.5).sum()<3e7 else None
O=O[(abs(O)<.5).all(1)];h,xe,ye=np.histogram2d(O[:,0],O[:,1],bins=np.arange(-.5,.51,.02));i,j=np.unravel_index(h.argmax(),h.shape);sh=np.array([xe[i]+.01,ye[j]+.01]);print('07-08 frame offset arcsec',sh,'peak',h.max(),'median',np.median(h))
# drop 07 duplicates using that offset
T8=cKDTree(a+sh);d7,_=T8.query(b);dup=np.zeros(len(A),bool);dup[np.where(bn==7)[0][d7<.05]]=True;keep=~dup;print('duplicates removed',dup.sum(),'unique',keep.sum())
fi,fv,l,e=A[:,2],A[:,3],A[:,4],A[:,5];VI=2.5*np.log10(np.maximum(fi,1e-3)/np.maximum(fv,.03));dm=-2.5*np.log10(np.maximum(l,e)/fi)
L={};TL={};TB={};ix={}
for B in (7,8):
    q=[]
    for f in glob.glob(f'hst/late/f_*_0{B}.npz'):
        if '_xh_' in f: continue
        u=dict(np.load(f));q.append(np.c_[(u['nra']-R)*.84028*3600,(u['nde']-D)*3600,u['n03'],u['n23'],u['nsh']])
    L[B]=np.concatenate(q);TL[B]=cKDTree(L[B][:,:2]);ix[B]=np.where(bn==B)[0];TB[B]=cKDTree(xy[ix[B]])
s,_=TB[8].query(L[8][L[8][:,3]>2,:2]);print('late-vs-2003 position residual, median "',np.median(s[s<.1]))
def mover(i,rmax=2.6,tol=.3):
    B=bn[i];M=L[B];best=None
    for j in TL[B].query_ball_point(xy[i],rmax):
        n23=M[j,3];r=np.hypot(*(M[j,:2]-xy[i]))
        if r<.03 or not (1-tol)*fi[i]<n23<(1+tol)*fi[i]: continue
        if r>.16 and M[j,2]>.35*n23: continue         # that spot already had light in 2003
        if r<=.16 and any(fi[ix[B][k]]>.4*n23 and ix[B][k]!=i for k in TB[B].query_ball_point(M[j,:2],.045)): continue
        if best is None or abs(n23-fi[i])<abs(best[1]-fi[i]): best=(r,n23,*(M[j,:2]-xy[i]))
    return best
rng=np.random.default_rng(0)
for lo,hi in ((.8,2),(2,4),(4,50)):
    c=np.where(keep&(fi>lo)&(fi<hi)&(abs(dm)<.15))[0];k=rng.choice(c,min(500,len(c)),replace=False);print(f'steady stars {lo}-{hi}: spurious mover {100*np.mean([mover(i) is not None for i in k]):.1f}%')
c=np.where(keep&(fi>.8)&(dm>1.0))[0];mv={i:mover(i) for i in c};S=np.array([i for i in c if mv[i] is None]);print('fade>1:',len(c),'moved',len(c)-len(S),'left',len(S),'| proper motions mas/yr quartiles',np.round(np.percentile([v[0]/20.9*1000 for v in mv.values() if v],[25,50,75])))
S=S[np.argsort(-dm[S])];np.savez('hst/surv.npz',S=S,dm=dm,VI=VI,keep=keep)
for i in S:
    n=[fi[k] for k in cKDTree(xy).query_ball_point(xy[i],.6) if k!=i] if len(S)<90 else [0];print(f'{i} {xy[i,0]:.1f} {xy[i,1]:.1f} I{fi[i]:.2f} V{fv[i]:.2f} late {l[i]:.3f}+-{e[i]:.3f} nv{int(A[i,6])} VI {VI[i]:.2f} sh {A[i,7]:.2f} dm {dm[i]:.2f} nb {max(n,default=0):.1f}')
