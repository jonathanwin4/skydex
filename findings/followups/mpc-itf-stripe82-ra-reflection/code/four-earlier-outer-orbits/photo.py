from pathlib import Path
import numpy as np, pandas as pd,os,requests,concurrent.futures as cf,io,hashlib,gzip
from pixels import phot,stamp_name
from astropy.io import fits
def download(r):
 name=stamp_name(r.run,r.band,r.cam,r.field)
 u=f'https://das.sdss.org/imaging/{r.run}/40/corr/{r.cam}/{name}'
 dest=Path('sdss')/name
 for it in range(5):
  try:
   if dest.exists():content=dest.read_bytes()
   else:
    req=requests.get(u,timeout=40);req.raise_for_status();content=req.content
   im=fits.getdata(io.BytesIO(gzip.decompress(content)))
   z,img=phot(im,r.x,r.y)
   if not dest.exists():dest.write_bytes(content)
   return r.Index,z,img,u,hashlib.sha256(content).hexdigest()
  except Exception as e:__import__("time").sleep(2+it);print(name,str(e)[:78],flush=True)
def run():
 d=pd.read_csv('fields.csv')
 d=d.sort_values(['held','obj','run','band'],ascending=[False,True,True,False]).reset_index(drop=True)
 with cf.ThreadPoolExecutor(2) as ex:
  rr=[r for r in ex.map(download,d.itertuples()) if r is not None]
 i,Z,I,url,digest=zip(*rr)
 d=d.loc[list(i)].copy()
 d['url']=url;d['sha256']=digest
 d['z']=np.array(Z)[:,0];d.to_csv('photos.csv',index=False)
 np.savez_compressed('scores.npz',z=np.array(Z),im=np.array(I))
 print(len(i),flush=True)
if __name__=='__main__':run()
