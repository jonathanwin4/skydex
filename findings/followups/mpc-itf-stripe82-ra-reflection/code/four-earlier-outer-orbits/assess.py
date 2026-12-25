import pandas as pd,numpy as np
from pathlib import Path
import sys
from astropy.time import Time
from scipy.optimize import least_squares
def peak(im):
 y,x=np.mgrid[-9:10,-9:10]
 def f(p):
  dx,dy,r,amp,b=p
  return (im-amp*np.exp(-((x-dx)**2+(y-dy)**2)/(2*r*r))-b)[2:-2,2:-2].ravel()
 return least_squares(f,[0,0,2,1,0],bounds=([-4,-4,.8,0,-100],[4,4,4,100,100])).x
def assess(pilot=False):
 d=pd.read_csv('pilot.csv' if pilot else 'photos.csv')
 f=np.load('pilot.npz' if pilot else 'scores.npz')
 Z=f['z']; I=f['im']
 d['year']=[int(i[:4]) for i in Time(d.mjd.values,format='mjd').isot]
 d['night']=np.int64(d.mjd)
 d['used']=False
 if Path('itf-near.csv').exists():
  tb=pd.read_csv('itf-near.csv')
  for n in d.obj.unique():
   m=tb[tb.obj==n]
   d.loc[(d.obj==n)&d.night.isin(m.night),'held']=False
 rows=[];stacks={}
 for nm,g in d.groupby('obj'):
  hits=g[g.held];q=hits[hits.groupby('run').band.transform('size')==2]
  q=q.drop_duplicates(['night','band']).sort_values(['night','band'])
  d.loc[q.index,'used']=True
  for yr in [0]+sorted(q.year.unique().tolist()):
   z=q if yr==0 else q[q.year==yr]
   if len(z)==0:continue
   r=Z[z.index].reshape(-1,2,1024)
   img=np.median(I[z.index].reshape(-1,2,19,19).mean(1),0)
   h=peak(img);s=np.median(r.mean(1),axis=0)
   parts=np.median(r[:,:,0],axis=0)
   print(nm,yr,len(r),'i,r',parts.round(2),'pred',s[0].round(2),'maxctrl',s[1:].max().round(2),'higher',sum(s[1:]>=s[0]),'peakEN',h[[1,0]].round(2)*.396)
   rows.append([nm,yr,len(r),*parts,s[0],s[1:].max(),sum(s[1:]>=s[0]),*(h[[1,0]]*.396)])
   stacks[nm.replace(' ','')+str(yr)]=img
 if not pilot:
  d.to_csv('exposures.csv',index=False)
  pd.DataFrame(rows,columns='object year nights i r combined best_control exceeded east north'.split()).to_csv('result.csv',index=False)
  np.savez('stacks.npz',**stacks)
if __name__=='__main__':assess(len(sys.argv)>1)
