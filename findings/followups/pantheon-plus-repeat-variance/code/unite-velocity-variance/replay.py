"""Offline checks and figure from the derived tables. For the raw rebuild, see README."""
from pathlib import Path
import pandas as pd, numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
root=Path(__file__).resolve().parent
def table(n): return pd.read_csv(root/'results'/(n+'.csv'))
pairs=table('pairs');rows=table('measurements')
C=np.loadtxt(root/'results/contrast_cov.csv',delimiter=',')
diff=[];sigma=[];z=[];blocks=[];qrow=[];edges=[]
for id,g in rows.groupby('event'):
 if g.zhd.nunique()!=1 or g.zhel.nunique()!=1:continue
 y=g.mu.to_numpy();v=g.sigma_vpec.to_numpy()
 n=len(g);p=pairs[pairs.event==id]
 assert len(p)*2==n*(n-1)
 avg=(g.variance.sum()+2*p.covariance.sum())/(n*n)
 qrow.append([g.zhd.iloc[0],avg,v.mean()**2])
 diff.extend(y[1:]-y[0]);z.extend(g.zhd.to_numpy()[1:])
 B=np.eye(n)[1:]-np.eye(n)[0];R=np.outer(v,v);np.fill_diagonal(R,0)
 blocks.append(B@R@B.T)
 V0=C[len(diff)-n+1:len(diff),len(diff)-n+1:len(diff)]
 T=np.diag(g.variance.to_numpy());T[np.triu_indices(n,1)]=p.covariance
 T=T+np.triu(T,1).T
 assert np.allclose(B@T@B.T,V0,atol=1e-10)
data=np.array(qrow)
z=np.array(z)
D=np.array(diff)
A=C.copy()
start=0
for B in blocks:
 end=start+len(B);A[start:end,start:end]+=B;start=end
def chis(M,ok):
 a=D[ok];L=np.linalg.cholesky(M[np.ix_(ok,ok)])
 v=np.linalg.solve(L,a)
 return v@v
bad=data[:,1]<data[:,2]
assert sum(bad)==32 and len(D)==144
assert np.isclose(chis(C,z>0),36.51611374) and np.isclose(chis(A,z>0),98.96499507)
assert np.isclose(chis(C,z>.01),34.4428462)
print(len(data),'groups,',sum(bad),'below printed shared variance')
for cut in [0,.01,.0233]:
 print('z >',cut,'df',sum(z>cut),'observed',round(chis(C,z>cut),4),'shared term test',round(chis(A,z>cut),4))
f=table('fits').iloc[0]
rest=f.chi2-chis(C,z>0)
print('Other combinations',rest,'on',2884-2-len(D),'dof')
m=table('nine')
assert (m.unite_margin240<0).sum()==6 and m.unite_margin240.count()==8
if __name__=='__main__':
 plt.rcParams.update({'font.size':11,'font.family':'DejaVu Sans','axes.spines.right':False,'axes.spines.top':False,'axes.labelcolor':'#253952','text.color':'#253952','xtick.color':'#253952','ytick.color':'#253952'})
 fig,(ax,bx)=plt.subplots(1,2,figsize=(10.8,4.4),gridspec_kw={'width_ratios':[1.03,1]})
 fig.subplots_adjust(bottom=.21,left=.084,right=.98,wspace=.32,top=.80)
 col='#136d73';badcol='#bd4b1a'
 ax.set_title('Variance of each event mean',loc='left',fontweight='bold',pad=14)
 ax.axhline(1,color='#7b8696',ls='--',lw=1.25)
 for sel,c,label in [(~bad,col,'Above shared term'),(bad,badcol,'Below shared term')]:
  ax.scatter(data[sel,0],data[sel,1]/data[sel,2],s=23,color=c,alpha=.78,lw=0,label=label)
 ax.set_xscale('log');ax.set_yscale('log');ax.set_xlabel('Hubble diagram redshift')
 ax.set_ylabel('Mean variance / velocity variance')
 ax.set_xticks([.002,.005,.01,.02,.05],['0.002','0.005','0.01','0.02','0.05'])
 ax.set_yticks([.5,1,2,5,10,20],['0.5','1','2','5','10','20'])
 ax.legend(loc='upper left',frameon=False,fontsize=9)
 bx.set_title('Scatter in the Unite fit',loc='left',fontweight='bold',pad=14)
 labs=['Repeats','Other modes','Full fit'];ratios=[chis(C,z>0)/144,rest/2738,f.chi2/2882]
 bx.bar([0,1,2],ratios,color=[badcol,col,'#537296'],width=.64)
 bx.axhline(1,color='#677382',ls='--',lw=1)
 bx.set_ylim(0,1.24);bx.set_xticks([0,1,2],labs)
 bx.set_ylabel('χ² per degree of freedom')
 for i,x in enumerate(ratios):bx.text(i,x+.057,f'{x:.3f}',ha='center',weight='bold')
 out=root.parents[1]/'assets'/root.name/'unite.png'
 if not out.parent.exists():out=root/'unite.png'
 fig.savefig(out,dpi=140,bbox_inches='tight',facecolor='white')
