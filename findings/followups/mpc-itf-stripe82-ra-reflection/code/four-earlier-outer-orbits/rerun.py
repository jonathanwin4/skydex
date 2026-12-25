"""Recover exact inputs by digest, and repeat the measurements in a working copy."""
import os,sys,subprocess,hashlib,shutil,requests,concurrent.futures as cf
from pathlib import Path
import pandas as pd,numpy as np
os.chdir(Path(__file__).resolve().parent)
os.environ['OPENBLAS_NUM_THREADS']='1'
def fetch(triple):
 dest,url,digest=triple
 p=Path(dest)
 p.parent.mkdir(exist_ok=True,parents=True)
 if not p.exists():
  r=requests.get(url,timeout=100);r.raise_for_status()
  if hashlib.sha256(r.content).hexdigest()!=digest:raise ValueError('Snapshot changed for '+dest)
  p.write_bytes(r.content)
 assert hashlib.sha256(p.read_bytes()).hexdigest()==digest,dest
def run(name):subprocess.run([sys.executable,'-B',name+'.py'],check=True)
def audit():
 d=pd.read_csv('exposures.csv')
 files=[('de440s.bsp','https://ssd.jpl.nasa.gov/ftp/eph/planets/bsp/de440s.bsp','c1c7feeab882263fc493a9d5a5b2ddd71b54826cdf65d8d17a76126b260a49f2')]
 for manifest in ['transforms.csv','refmanifest.csv']:
  files.extend(pd.read_csv(manifest).itertuples(index=False,name=None))
 files.extend(('sdss/'+p.url.split('/')[-1],p.url,p.sha256) for p in d.itertuples())
 files.extend(('additional/'+p.object+'_'+p.image[:-3],p.url,p.sha256) for p in pd.read_csv('cfmanifest.csv').itertuples())
 with cf.ThreadPoolExecutor(3) as ex:list(ex.map(fetch,files))
 from calibrate import elements_for,names,coverage,fields
 states={n:elements_for(n) for n in names}
 c=pd.concat([coverage(x).assign(obj=nm) for nm,x in states.items()])
 c=c[c.run.isin([int(Path(k).stem.split('-')[1]) for k in pd.read_csv('transforms.csv').file])]
 fields(c,states)
 for name in ['direct','photo','assess','cfht','derived','cutouts','leverage','verify','figure']:run(name)
if __name__=='__main__':
 if '--search' in sys.argv:
  # Recreate the large search separately. The compressed MPC files are changing archives.
  for f,sha in [('itf.txt.gz','9d59fc8838de79b3d85a702977edcec8b4e903adde07c33e4732f498e4414c26'),('MPCORB.DAT.gz','e899c3afb4a84b4bfcc7d4da47f8eac5baf2bec8cd9b87eda4ee4b615b2cbbe9')]:
   assert hashlib.sha256(Path(f).read_bytes()).hexdigest()==sha,f
  subprocess.run(['g++','-O3','-std=c++17','parse.cpp','-o','parse'],check=True)
  subprocess.run(['bash','-o','pipefail','-c','gzip -dc itf.txt.gz | ./parse > tracks.bin'],check=True)
  run('parse');run('selection')
  keep=Path('MPCORB.csv').read_bytes()
  try:
   run('catalog');shutil.copyfile('MPCORB.csv','catalog.csv')
  finally:Path('MPCORB.csv').write_bytes(keep)
  run('screen');run('further')
  assert set(pd.read_csv('matched.csv').id).issubset(pd.read_csv('hits.csv').id)
 else:audit()
