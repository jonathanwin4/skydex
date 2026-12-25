"""Produce narrow, baseline-subtracted line excerpts at ten preselected or highlighted positions."""
from astropy.io import fits
import pandas as pd
import numpy as np

def build():
 rows=[]
 a=pd.read_csv('measurements.csv').query('scale==1.5').set_index('agc')
 for agc in [198513,208312,219134,219809,228065,311353,311323,749022,225319,224310]:
  r=a.loc[agc];s=fits.getdata('spectra/'+str(agc)+'.fits.gz')
  v=s['VHELIO']-r.cz;f=s['FLUX'];w=s['WEIGHT'];ns=abs(v)<max(2.25*r.width,160)
  for dv,flux,weight in zip(v[ns],f[ns],w[ns]):rows.append((agc,dv,flux,weight))
 pd.DataFrame(rows,columns=['agc','offset','flux_mJy','weight']).to_csv('profiles.csv',index=False,float_format='%.8g')
if __name__=='__main__':build()
