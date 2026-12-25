"""Read the two reductions and decompose their repeat differences."""
import os
from pathlib import Path
os.chdir(Path(__file__).resolve().parent)
from fetch import fetch
fetch()
from experiment import *
from scipy.optimize import minimize_scalar
from numpy.polynomial.legendre import leggauss
U=unite_cov()
# Rebuild the covariances a second way, using the reported precision to solve for averages
X=np.load('input/Unite_COSMO_covtot_inv_000.npz')
W=np.zeros_like(U)
a,b=np.triu_indices(len(U))
W[a,b]=W[b,a]=X['arr_1']
assert np.max(abs(W@U-np.eye(len(U))))<1.e-7

assert len(U)==len(u)==len(hd)==2884
for k in ('CID','IDSURVEY','MUERR','zHD','zHEL','MUERR_VPEC'): assert (u[k]==hd[k]).all()
assert abs(u.MU-hd.MU).max()<=5.001e-6
t=hd.MU.to_numpy();z=hd.zHD.to_numpy();h=hd.zHEL.to_numpy()
r=u.MUERR_VPEC.to_numpy()
v=5/np.log(10)*240/299792.458/z
gs=events(sky,u.PKMJD.to_numpy())
E=[g for g in gs if np.ptp(z[g])==0 and np.ptp(h[g])==0]
G=[w for w in gs if min(z[w])>.01]; Eg=[w for w in E if min(z[w])>.01]
p=cross(); rev={v:k for k,v in p.items()}
assert len(rev)==len(p)==1372
def meanmargin(g,x):
 return U[np.ix_(g,g)].mean()-x[g].mean()**2
def entry(g):
 B=U[np.ix_(g,g)];i=g[0]
 return dict(name=u.CID[i],N=len(g),rows=' '.join(map(str,g)),surveys=' '.join(map(str,u.IDSURVEY[g])),z=z[i],samez=bool(np.ptp(z[g])==np.ptp(h[g])==0),mean_var=B.mean(),vpec2=r[g].mean()**2,margin=meanmargin(g,r),m240=meanmargin(g,v),m200=meanmargin(g,v*200/240),eigen=la.eigvalsh(B-np.outer(r[g],r[g]))[0],samecid=u.CID[g].nunique()==1,max_separation_arcsec=np.linalg.norm(sky[g,None,:]-sky[g][None,:,:],axis=-1).max()*206264.806,peak_days=np.ptp(u.PKMJD.values[g]))
tab=pd.DataFrame([entry(g) for g in gs]);tab.to_csv(out/'events.csv',index=False)
eq=tab[tab.samez]
print('counts',len(gs),len(E),len(Eg),len(G),flush=True)
for sel in (eq,eq[eq.z>.01],eq[eq.samecid],eq[(eq.max_separation_arcsec<2)&(eq.peak_days<2)]):
 print('margin failures',len(sel),(sel[['margin','m240','m200','eigen']]<0).sum().tolist(),flush=True)
print('example',tab.head(1).to_string(index=False))
# Investigate previously inconsistent blocks, reproduce their parent selection
P=components(pairs());Ts=[ordered(key,'STATONLY') for key in ('meyers','lantesion')]
vel=5/np.log(10)*240/299792.458/d.zHD.to_numpy()
nine=[g for g in P if not cal[g[0]] and all(la.eigvalsh(T[np.ix_(g,g)]-np.outer(vel[g],vel[g]))[0]<0 for T in Ts)]
assert len(nine)==9
rows=[]
for g in nine:
 m=[rev[i] for i in g if i in rev]
 rows.append([d.CID[g[0]],len(g),len(m),' '.join(map(str,g)),' '.join(map(str,m)),Ts[-1][np.ix_(g,g)].mean()-vel[g].mean()**2,meanmargin(m,v) if len(m)>1 else np.nan,meanmargin(m,r) if len(m)>1 else np.nan])
n9=pd.DataFrame(rows,columns='name N matched original_rows unite_rows pantheon_margin240 unite_margin240 unite_margin_printed'.split())
n9.to_csv(out/'nine.csv',index=False);print(n9.to_string(index=False),flush=True)
common=[[i for i in g if i in p and not cal[p[i]] and d.zHD[p[i]]>.01] for g in G]
common=[g for g in common if len(g)>1]
pp=[[p[i] for i in g] for g in common]
full=[g for g in G if sum(i in p for i in g)<2]
pd.DataFrame([(j,i,p.get(i,-1),u.CID[i],u.IDSURVEY[i],z[i],h[i],t[i],r[i],U[i,i]) for j,g in enumerate(gs) for i in g],columns='event unite_row pantheon_row name survey zhd zhel mu sigma_vpec variance'.split()).to_csv(out/'measurements.csv',index=False)
# Statistical test on shared contrasts, independent of the contrast basis
rec=[]
def report(tag,group,mat=U,m=t):
 rec.append([tag,len(group),*q(mat,m,group)])
report('Unite above 0.01',G)
report('equal z above 0.01',Eg)
report('above 0.01 exclude known calibrators',[g for g in G if not any(i in p and cal[p[i]] for i in g)])
report('equal z first pair',[g[:2] for g in E])
report('equal z strict positions',[g for g in E if entry(g)['max_separation_arcsec']<2 and np.ptp(u.PKMJD.values[g])<2])
report('equal z same identifier',[g for g in E if u.CID[g].nunique()==1])
report('equal z reversed',[g[::-1] for g in E])
# Compact controls for calculating the main statistics offline
i,j=np.array([(i,g[0]) for g in E for i in g[1:]]).T
V=U[np.ix_(i,i)]+U[np.ix_(j,j)]-U[np.ix_(i,j)]-U[np.ix_(j,i)]
np.savetxt(out/'contrast_cov.csv',V,delimiter=',',fmt='%.12g')
ii=np.unique(np.r_[i,j]); rows=[]
for k,g in enumerate(gs):
 for a,b in combinations(g,2):rows.append((k,a,b,U[a,b]))
pd.DataFrame(rows,columns=['event','row_i','row_j','covariance']).to_csv(out/'pairs.csv',index=False)
# Negative controls for matching at fixed sky locations with shuffled dates
pairs0=cKDTree(sky).query_pairs(2*np.sin(np.radians(5/3600)/2),output_type='ndarray')
t0=u.PKMJD.values
ng=np.random.default_rng(46277)
null=np.array([np.sum(abs(np.diff(ng.permutation(t0)[pairs0],axis=1))<=5) for _ in range(10000)])
print('candidate pairs and observed vs max shuffled',len(pairs0),np.sum(abs(np.diff(t0[pairs0],axis=1))<=5),null.max())
assert abs(q(U,t,E)[1]-q(U,t,[g[::-1] for g in E])[1])<1e-8
report('equal z all',E)
report('equal z below 0.01',[g for g in E if z[g[0]]<=.01])
report('equal z above 0.0233',[g for g in E if z[g[0]]>.0233])
report('same surveys as Pantheon+',common)
for k in ('file','meyers','lantesion'):report('Pantheon+ '+k,pp,ordered(k),y)
if full:report('less than two survey matches',full)
def share(M,groups,r):
 B=M.copy()
 for g in groups:
  R=np.outer(r[g],r[g]);np.fill_diagonal(R,0.)
  B[np.ix_(g,g)]+=R
 return B
B=share(U,E,r)
report('test shared velocity all equal z',E,B)
report('test shared velocity equal z above 0.01',Eg,B)
V=pd.DataFrame(rec,columns='test groups df chi2 rms_magnitude rms_predicted'.split())
V.to_csv(out/'tests.csv',index=False);print(V.to_string(index=False),flush=True)
# Estimate flat LCDM with a free intercept, full covariance and all Unite rows
x,w=leggauss(48); zz=1+z[:,None]*(x+1)/2
def fit(C):
 L=la.cholesky(C,lower=True)
 def white(v):return la.solve_triangular(L,v,lower=True)
 unit=white(np.ones(len(z)))
 def f(om):
  mu=5*np.log10((1+h)*z*.5*((1+om*(zz**3-1))**(-.5)@w))
  a=white(t-mu);a-=unit*((unit@a)/(unit@unit))
  return a@a
 res=minimize_scalar(f,bounds=(.05,.7),method='bounded',options={'xatol':1.e-10})
 e=.0001
 sigma=(2*e*e/(f(res.x+e)+f(res.x-e)-2*res.fun))**.5
 return res.x,sigma,res.fun
outcome=pd.DataFrame([[tag,*fit(M),q(M,t,E)[1]] for tag,M in [('release',U),('test',B)]],columns='model omega_m conditional_sigma chi2 chi2_equal_z'.split())
outcome.to_csv(out/'fits.csv',index=False);print(outcome.to_string(index=False),flush=True)
