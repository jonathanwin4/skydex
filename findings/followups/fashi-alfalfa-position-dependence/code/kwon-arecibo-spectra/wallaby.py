"""Independent WALLABY catalog coverage, ASKAP cube controls and ALFALFA comparisons."""
from pathlib import Path
from astropy.io import fits
from astropy.wcs import WCS
from astropy.coordinates import SkyCoord
from matplotlib.path import Path as Poly
import numpy as np,pandas as pd
def main():
 a=pd.read_csv('audit_sample.csv').query("Q in [0,-1]").copy()
 xy=SkyCoord(a.ra.values,a.dec.values,unit='deg')
 w=pd.concat([pd.read_csv('inputs/wdr1'),pd.read_csv('inputs/wdr2')],ignore_index=True)
 f=pd.read_csv('inputs/cubes')
 print('WALLABY catalog rows',len(w))
 wall=SkyCoord(w.ra.values,w.dec.values,unit='deg')
 vz=299792.458*(1420405751.79/w.freq.values-1)
 lmb=299792458/1420405751.79*(1+a.cz.values/299792.458)
 cent=np.stack([a.ra.values,a.dec.values],axis=1)
 cover=np.zeros(len(a),dtype=int)
 for row in f.itertuples():
  if row.filename not in ['NGC4808.fits','NGC4636_extragalactic.fits']:continue
  vertices=np.array(row.s_region.split()[2:],dtype=float).reshape(-1,2)
  cover+=Poly(vertices).contains_points(cent)&(lmb>row.em_min)&(lmb<row.em_max)
 info=[];raw=[];spectra=[]
 for i,r in enumerate(a.itertuples()):
  sep=xy[i].separation(wall).arcsec
  j=np.argmin(sep);good=(sep<=180)&(abs(vz-r.cz)<=100)
  if cover[i] or good.any():info.append(dict(agc=r.agc,Q=r.Q,fields=cover[i],closest=w.name[j],separation=sep[j],dv=vz[j]-r.cz,match=good.sum()))
  if not good.any():continue
  assert good.sum()==1 and good[j]
  stem='inputs/'+w.name[j].replace(' ','_')+'_NGC_4808_TR1_'
  x,h=fits.getdata(stem+'cube.fits',header=True)
  mask=fits.getdata(stem+'mask.fits')>0
  n=len(x);freq=h['CRVAL3']+h['CDELT3']*(1+np.arange(n)-h['CRPIX3'])
  vel=299792.458*(h['RESTFRQ']/freq-1)
  beam=np.pi*h['BMAJ']*h['BMIN']/(4*np.log(2)*abs(h['CDELT1']*h['CDELT2']))
  profile=np.nansum(np.where(mask,x,0),axis=(1,2))/beam
  released=fits.getdata(stem+"spec.fits",1)["Flux density"]
  assert np.allclose(profile,released,rtol=0.003,atol=.000005),np.max(abs(profile-released))
  integ=np.sum(profile*abs(np.gradient(vel)))
  cz=np.average(vel,weights=profile)
  W=WCS(h).celestial
  ypix,xpix=np.indices(x.shape[1:])
  flux=np.nansum(np.where(mask,x,0),axis=0)
  pos=W.pixel_to_world(np.average(xpix,weights=flux),np.average(ypix,weights=flux))
  opt=SkyCoord(r.RAdeg_OC,r.DECdeg_OC,unit='deg')
  near=xy[i].separation(pos).arcsec;sepopt=opt.separation(pos).arcsec
  raw.append(dict(agc=r.agc,name=w.name[j],ALFALFA_velocity=r.cz,cz_cube=cz,cube_flux=integ,ALFALFA_flux=r.flux,RA=pos.ra.deg,Dec=pos.dec.deg,offset_arcsec=near,opt_arcsec=sepopt,angular_beam=h['BMAJ']*3600))
  spectra.extend([dict(agc=r.agc,cz=v,flux_mJy=1000*t) for v,t in zip(vel,profile)])
 for out,name in [(info,'coverage'),(raw,'cube_controls'),(spectra,'cube_lines')]:
  tab=pd.DataFrame(out)
  tab.to_csv(name+'.csv',index=False,float_format='%.9g')
  if len(tab)<30: print(tab.round(3).to_string(index=False))
if __name__=='__main__':main()
