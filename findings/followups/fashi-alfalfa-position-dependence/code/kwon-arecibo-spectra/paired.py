"""Matched spectral windows and completeness sensitivity. Input uses each pre-matched pair once."""
import pandas as pd,numpy as np
def run(d):
 rows=[]
 for scale,g in d.groupby('scale'):
  c=g.query('Q==0 and status=="ok"').set_index('pair')
  t=g.query('Q==-1 and status=="ok"').set_index('pair')
  x=c.join(t,lsuffix='_c',rsuffix='_t',how='inner')
  score=x[['score_c','score_t']].min(axis=1)
  good=x[['min_w_c','min_w_t']].min(axis=1)>=.8
  weak=x[['snr_c','snr_t']].max(axis=1)<8
  for label,m in [('complete',score>=-1e5),('wide5',(score>=5)&(x.side_complete_c==1)&(x.side_complete_t==1)),('both5',score>=5),('both7',score>=7),('both5_w80',(score>=5)&good),('weak',weak),('weak_both5',weak&(score>=5)),('weak_both5_w80',weak&(score>=5)&good),('sparse5',(x.score_sparse_c>=5)&(x.score_sparse_t>=5)),('similar5',(score>=5)&(np.abs(np.log(x.score_c/x.score_t))<=np.log(1.2)))]:
   v=x[m];gap=v.DR2_t-v.DR2_c;cells=(v.ra_c//15).astype(int)
   byregion=pd.DataFrame({'d':gap,'n':1}).groupby(cells).sum()
   rng=np.random.default_rng(7783)
   perm=rng.integers(0,len(byregion),size=(20000,len(byregion)))
   boots=byregion.d.values[perm].sum(axis=1)/byregion.n.values[perm].sum(axis=1)
   low,hi=np.quantile(boots,[.025,.975])
   rows.append(dict(scale=scale,test=label,n=len(v),candidate=v.DR2_c.sum(),control=v.DR2_t.sum(),candidate_only=(gap==-1).sum(),control_only=(gap==1).sum(),gap=gap.mean(),regions=len(byregion),low=low,high=hi,score_c=v.score_c.median(),score_t=v.score_t.median()))
 return pd.DataFrame(rows)
if __name__=='__main__':
 d=pd.read_csv('measurements.csv')
 g=run(d);print(g.query("scale==1.5 or test=='both5'").round(4).to_string(index=False))
 g.to_csv('paired.csv',index=False,float_format='%.9g')
 for s in [5,7]:
  x=d.query('Q==0 and scale==1.5 and status=="ok" and DR2==0');print(s,len(x),(x.score>=s).sum(),((x.score>=s)&(x.min_w>=.8)).sum())
 print(d.query('Q==0 and scale==1.5 and status=="ok" and DR2==0').rank_off.describe())
