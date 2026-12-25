"""Compact offline tables for the SDSS and CFHT tests."""
import pandas as pd,numpy as np, hashlib
from pathlib import Path
from astropy.time import Time
def make():
 d=pd.read_csv('exposures.csv')
 s=np.load('scores.npz')
 keep=d[d.used].sort_values(['obj','night','band'])
 stamps=[]
 for obj,q in keep.groupby('obj'):
  r=s['z'][q.index].reshape(-1,2,1024)
  # one row per object and night, control 0 is the target
  z=r.mean(1)
  p=Path(obj.replace(' ','')+'_night.csv')
  a=pd.DataFrame(z,columns=['v'+str(i) for i in range(1024)])
  a.insert(0,'night',np.int64(q.night.values[::2]));a.to_csv(p,index=False,float_format='%.5g')
  for night,img in zip(a.night,s['im'][q.index].reshape(-1,2,19,19).mean(1)):
   stamps.append([obj,night,*img.ravel()])
 pd.DataFrame(stamps,columns=['obj','night']+['p'+str(i) for i in range(361)]).to_csv('stamps.csv',index=False,float_format='%.5g')
 rows=[]
 for p in sorted(Path('sdss').glob('asTrans*.fit')):
  run=int(p.stem.split('-')[1]);rows.append([str(p),f'https://das.sdss.org/imaging/{run}/40/astrom/{p.name}',hashlib.sha256(p.read_bytes()).hexdigest()])
 pd.DataFrame(rows,columns=['file','url','sha256']).to_csv('transforms.csv',index=False)
 states=[]
 for name in Path('targets.txt').read_text().splitlines():
  n=name.replace(' ','');arr=np.load(n+'.npz')
  states.append([name,*arr['x'],np.sqrt(np.mean(arr['rs']**2))])
 pd.DataFrame(states,columns='object X Y Z dX dY dZ RMS'.split()).to_csv('states.csv',index=False)
if __name__=='__main__':make()
