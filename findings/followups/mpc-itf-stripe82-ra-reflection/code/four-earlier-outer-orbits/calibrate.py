from trajectory import *
from compare import initial
from pathlib import Path
from concurrent.futures import ThreadPoolExecutor
from astropy.io import fits
import requests
from inverse import inverse,extract
import json
cache=Path('sdss');cache.mkdir(exist_ok=True)
names=Path('targets.txt').read_text().splitlines()
def proj(x,t):
 d=pd.DataFrame({'mjd':np.array(t),'site':'705'})
 t,r=setup(d)
 a,b=angles(direction(x,t,r))
 return (a+180)%360-180,b
def elements_for(nm):
 s=nm.replace(' ','')
 obj=pd.read_csv('MPCORB.csv')
 row=obj[obj.name.str.endswith(nm)]
 x,y=initial(row)
 init=np.r_[x[0],y[0]]
 d=mpc(open(s+'.mpc'))
 print(nm,'MPC input',len(d),d.mjd.min(),d.mjd.max(),flush=True)
 x,c=fit(d,init,sig=.3)
 rs=norm(residuals(d,x))
 print(nm,'training rms',np.sqrt(np.mean(rs**2)),rs.max(),'barycentric elements',elements(x),flush=True)
 np.savez(s+'.npz',x=x,c=c,rs=rs)
 return x
def coverage(x):
 d=pd.read_csv('stripe82_run_census.csv').query('rerun==40').drop_duplicates('run').copy()
 d=d[d.mjd.between(53500,54500)].copy()
 d['ra'],d['dec']=proj(x,d.mjd.values+.2)
 d=d[(d.ra>d.start-.1)&(d.ra<d.stop+.1)].copy()
 d['cam']=np.floor((d.dec+np.where(d.side=='N',1.06,1.27))/.4198).astype(int)+1
 d['col']=(d.dec+np.where(d.side=='N',1.06,1.27))%.4198/.00011
 return d[(d['col']<2110)&(d.cam>=1)&(d.cam<=6)]
def trans(n):
 out=cache/f'asTrans-{n:06d}.fit'
 if out.exists():return
 u=f'https://das.sdss.org/imaging/{n}/40/astrom/'+out.name
 try:
  r=requests.get(u,timeout=32);r.raise_for_status()
  assert r.content[:6]==b'SIMPLE'
  out.write_bytes(r.content)
 except Exception as e:print(out.name,str(e)[:70],flush=True)
def fields(covers,solutions):
 allobs=[]
 for run,g in covers.groupby('run'):
  fn=cache/f'asTrans-{run:06d}.fit'
  if not fn.exists():continue
  with fits.open(fn) as hd:
   for p in g.itertuples():
    cam=p.cam;row=hd[(cam-1)*5+1].data
    for s in row[np.abs((row['a']-p.ra+.075+180)%360-180)<.093]:
     x,y=inverse(s,p.ra,p.dec)
     for b in 'ri':
      q=extract(hd,run,cam,b,s['field'])
      mjd=q['mjd']+(y*.0264-27.-(32 if q['mjd']<53736 else 33))/86400.
      allobs.append([p.obj,run,cam,int(s['field']),b,mjd,{k:q[k] for k in ['a','b','c','d','e','f']+[f'd{i}{j}' for i in ['Row','Col'] for j in range(4)]}])
 a=pd.DataFrame(allobs,columns='obj run cam field band mjd q'.split())
 for nm,g in a.groupby('obj'):
  a.loc[g.index,'ra'],a.loc[g.index,'dec']=proj(solutions[nm],g.mjd.to_numpy())
 a['x'],a['y']=np.array([inverse(p.q,p.ra,p.dec) for p in a.itertuples()]).T
 a['edge']=np.minimum.reduce([a.x,2047-a.x,a.y,1488-a.y])
 a=a.sort_values('edge',ascending=False).drop_duplicates(['obj','run','band'])
 a=a[a.edge>=12].sort_values('mjd')
 a=a[a.groupby(['obj','run']).run.transform('size')==2].drop(columns=['q'])
 h=pd.read_csv('matched.csv')
 a['held']=[not any(abs(h[h.name.str.endswith(p.obj)].mjd-p.mjd)<.5) for p in a.itertuples()]
 print(a.groupby(['obj','held']).size())
 a.to_csv('fields.csv',index=False)
if __name__=='__main__':
 sols={nm:elements_for(nm) for nm in names}
 cov=pd.concat([coverage(x).assign(obj=nm) for nm,x in sols.items()])
 print(cov.groupby('obj').size(),flush=True)
 cov.to_csv('cover.csv',index=False)
 with ThreadPoolExecutor(4) as ex:list(ex.map(trans,cov.run.unique()))
 fields(cov,sols)
