"""Regrid small Gaia-registered MegaCam images for display only."""
import pandas as pd, numpy as np
from astropy.io import fits
from scipy.ndimage import map_coordinates
from pathlib import Path
def make():
 d=pd.read_csv('megacam.csv')
 rows=[]
 for r in d.dropna(subset=['z']).itertuples():
  fn=Path('additional')/(r.object+'_'+r.image[:-3])
  with fits.open(fn) as h:
   m=h[int(r.HDU)].data
   Y,X=np.mgrid[-15:16,-15:16]
   p=map_coordinates(m.astype(float),[r.y+Y,r.x+X],order=1)
   outer=p[X*X+Y*Y>110]
   p=(p-np.nanmedian(outer))/(1.4826*np.nanmedian(abs(outer-np.nanmedian(outer))))
   rows.append([r.object,r.image,*p.ravel()])
 pd.DataFrame(rows,columns=['object','image']+['p'+str(j) for j in range(961)]).to_csv('cfimages.csv',float_format='%.5g',index=False)
if __name__=='__main__':make()
