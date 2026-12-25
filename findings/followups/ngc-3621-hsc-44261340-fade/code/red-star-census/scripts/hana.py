import numpy as np,glob,sys
from scipy.spatial import cKDTree
R,D=169.553735,-32.828286;rows=[];
use=sys.argv[1].split(',') if len(sys.argv)>1 else None
for bn in ('08','07'):
    B=dict(np.load(f'hst/base_{bn}.npz'));n=len(B['ra']);F=[];S=[];M=[]
    for f in sorted(glob.glob(f'hst/late/f_*_{bn}.npz')):
        v=f.split('f_')[1].split('_')[0]
        if use and v not in use: continue
        z=dict(np.load(f));F.append(np.where(z['ins'],z['f'],np.nan));S.append(float(z['sd']));M.append(float(z['mjd']))
    F=np.array(F);S=np.array(S);w=np.isfinite(F)/S[:,None]**2;late=np.nansum(np.where(np.isfinite(F),F,0)*w,0)/np.where(w.sum(0)>0,w.sum(0),np.nan);e=1/np.sqrt(np.where(w.sum(0)>0,w.sum(0),np.nan))*np.sqrt(19.6)*2.
    g=np.isfinite(late);rows.append(np.c_[B['ra'],B['dec'],B['fi'],B['fv'],late,e,np.isfinite(F).sum(0),B['sharp'],B['bg'],B['round'],np.full(n,int(bn)),np.nanmin(F,0),np.nanmax(F,0)][g])
A=np.concatenate(rows);xy=np.c_[(A[:,0]-R)*.84028*3600,(A[:,1]-D)*3600];pr=cKDTree(xy).query_pairs(.05);drop={max(p) for p in pr if A[p[0],10]!=A[p[1],10]};k=np.ones(len(A),bool);k[list(drop)]=False;A,xy=A[k],xy[k]
np.savez('hst/merged.npz',A=A,xy=xy);fi,fv,l,e=A[:,2],A[:,3],A[:,4],A[:,5];VI=2.5*np.log10(np.maximum(fi,1e-3)/np.maximum(fv,.03));t=np.hypot(*xy.T).argmin()
print('unique stars with later data',len(A),'| target: 2003 %.2f later %.3f+-%.3f nvis %d VI %.2f sharp %.2f'%(fi[t],l[t],e[t],A[t,6],VI[t],A[t,7]))
print('bin F814W_uJy  colour   N   fade>1mag  >1.5mag  >2mag  >3mag | rise>1mag | median, robust sd of dmag')
for lo,hi in ((.5,1),(1,2),(2,4),(4,12)):
    for c,(a,b) in (('red V-I>1.8',(1.8,9)),('mid 1-1.8',(1,1.8)),('blue <1',(-9,1))):
        m=(fi>lo)&(fi<=hi)&(VI>a)&(VI<=b);q=np.maximum(l[m],e[m])/fi[m];dm=-2.5*np.log10(q);print(f'{lo}-{hi} {c:12s} {m.sum():6d}  '+'  '.join(str((dm>x).sum()) for x in (1,1.5,2,3)),'|',(dm<-1).sum(),'| %.2f %.2f'%(np.median(dm),1.48*np.median(abs(dm-np.median(dm)))))
m=(fi>.8)&(np.maximum(l,e)/fi<10**(-.4*1.5));o=np.where(m)[0];o=o[np.argsort((np.maximum(l,e)/fi)[o])];print('candidates I>0.8uJy fading >1.5 mag:',len(o));print(' id   E"    N"   I03   V03  late  err  nv  VI  sharp round dmag')
for i in o[:45]: print(f'{i} {xy[i,0]:.1f} {xy[i,1]:.1f} {fi[i]:.2f} {fv[i]:.2f} {l[i]:.3f} {e[i]:.3f} {int(A[i,6])} {VI[i]:.2f} {A[i,7]:.2f} {A[i,9]:.2f} {-2.5*np.log10(max(l[i],e[i])/fi[i]):.2f}')
