import numpy as np,pandas as pd
from scipy.spatial import cKDTree
from pathlib import Path
from compare import screen
def controls(x):
 xy=x[['east','north']].to_numpy()
 rng=np.random.default_rng(24705)
 rad=np.sqrt(rng.uniform(30**2,550**2,2000));p=rng.uniform(0,2*np.pi,len(rad))
 shifts=np.r_[[[0.,0.]],np.c_[rad*np.sin(p),rad*np.cos(p)]]
 idx=cKDTree(xy).query_ball_point(shifts,1.25)
 rows=[]
 for j,ix in enumerate(idx):
  z=x.iloc[ix]
  ct=z.groupby('name').mjd.nunique() if len(z) else pd.Series(dtype=float)
  rows.append([j,*shifts[j],len(ix),len(ct),(ct>=2).sum(), (ct>=3).sum()])
 d=pd.DataFrame(rows,columns='trial east north matches bodies repeat three'.split());d.to_csv('control.csv',index=False)
 print(d.iloc[0],d.iloc[1:].sum(),d.iloc[1:].max())
 h=x.iloc[idx[0]]
 h.to_csv('hits.csv',index=False)
 print(h.groupby('name').size().sort_values(ascending=False).head(14))
if __name__=='__main__':
 if not Path('comparison.csv').exists():screen()
 controls(pd.read_csv('comparison.csv'))
