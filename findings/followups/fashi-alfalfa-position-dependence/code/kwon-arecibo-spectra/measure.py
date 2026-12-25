"""Reproduce the prechosen ALFALFA fixed-width test from NED FITS tables."""
from pathlib import Path
import numpy as np, pandas as pd
from astropy.io import fits
from scipy.stats import median_abs_deviation

def measure(s,r,scale=1.5):
 v=s['VHELIO'].astype(float);w=s['WEIGHT'].astype(float);f=s['FLUX'].astype(float)
 good=np.isfinite(f)&np.isfinite(w)&(f!=-999)&(w>0)
 k=np.argmin(abs(v-r.cz)); dv=np.abs(np.gradient(v)); n=max(4,int(np.round(scale*r.width/dv[k])))
 # Center on the nearest mid point of a box of width n samples.
 c=np.convolve(v,np.ones(n)/n,'valid'); i=np.argmin(abs(c-r.cz))
 if abs(c[i]-r.cz)>dv[k]*.51:return dict(status='edge')
 if (abs(v[i:i+n])<300).any() or not good[i:i+n].all():return dict(status='masked')
 choose=(np.convolve(np.float64(good&(abs(v)>=300)),np.ones(n),'valid')==n)&(abs(c-r.cz)>np.maximum(n*dv[k],r.W20+0.5*n*dv[k]))
 sums=np.convolve(f*dv*.001,np.ones(n),'valid')
 off=sums[choose]
 if len(off)<100:return dict(status='short')
 med=np.median(off);sig=median_abs_deviation(off,scale='normal')
 sub=sums[choose&((np.arange(len(c))-i)%n==0)]
 wei=w[i:i+n];peak=f[i:i+n].max();side=((abs(v-r.cz)>max(r.W20,n*dv[k]))&(abs(v)>=300)&good)
 return dict(side_complete=int(min(abs(v[0]-r.cz),abs(v[-1]-r.cz))>=max(160,2*r.width) and (good&(w>=.8))[abs(v-r.cz)<=max(160,2*r.width)].all()),status='ok',n=n,integral=sums[i],score=(sums[i]-med)/sig,off_median=med,off_sigma=sig,N_off=len(off),score_sparse=(sums[i]-np.median(sub))/median_abs_deviation(sub,scale='normal') if len(sub)>=12 else np.nan,N_sparse=len(sub),min_w=wei.min(),mean_w=wei.mean(),p10_w=np.percentile(wei,10),rank_off=(off>=sums[i]).sum()/len(off),side_rms=median_abs_deviation(f[side],scale='normal'),peak=peak)

def measure_all():
 dataset=pd.read_csv('audit_sample.csv').query('Q in [0,-1]')
 rows=[]
 for r in dataset.itertuples():
  p=Path('spectra')/(str(r.agc)+'.fits.gz')
  if not p.exists():continue
  with fits.open(p) as t:
   h=t[1].header;s=t[1].data
   assert int(h['OBJECT'].split()[-1])==r.agc,h['OBJECT']
   for scale in [1.,1.5,2.]:
    rows.append(dict(agc=r.agc,Q=r.Q,pair=int(r.pair),DR2=int(np.isfinite(r.fid)),ra=r.ra,dec=r.dec,cz=r.cz,width=r.width,W20=r.W20,snr=r.snr,flux=r.flux,RMS=r.RMS,dRA=(h['HIRA']-r.ra)*np.cos(np.deg2rad(r.dec))*3600,dDec=(h['HIDEC']-r.dec)*3600,dV=h['V21SYS']-r.cz,scale=scale,**measure(s,r,scale)))
 return pd.DataFrame(rows)
if __name__=='__main__':
 d=measure_all()
 d.to_csv('measurements.csv',index=False,float_format='%.9g')
 print(d[['dRA','dDec','dV']].abs().max())
 print(d[d.scale==1.5].groupby(['Q','status','DR2']).size())
 for s,g in d.query("status=='ok'").groupby('scale'):
  print(s)
  print(g.groupby(['Q','DR2'])[['score','snr','RMS','peak','integral','min_w','mean_w','side_rms','score_sparse']].median().round(3).to_string())
  print('W<0.8',g.query('min_w<.8').groupby(['Q','DR2']).size())
  print('score>5',g.query('score>=5').groupby(['Q','DR2']).size())
 print(d.query("scale==1.5 and agc in [198513,208312,219134,219809,228065,311353,311323]")[["agc","snr","flux","integral","score","mean_w","min_w","DR2"]].to_string(index=False))
