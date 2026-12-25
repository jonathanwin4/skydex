"""Replay from compact, unrounded input positions and rounded pixel statistics."""
from pathlib import Path
import os,sys,hashlib,json
import numpy as np,pandas as pd
from astropy.time import Time
os.chdir(Path(__file__).resolve().parent)
def day(line):
 return Time(line[15:25].replace(' ','-')).mjd+float(line[25:32].strip())
def verify():
 con=pd.read_csv('control.csv')
 assert tuple(con.iloc[0][['matches','bodies','repeat']])==(110,20,15)
 assert len(con)==2001 and con.iloc[1:].repeat.sum()==1 and con.iloc[1:].matches.sum()==90
 pairs=pd.read_csv('matched.csv')
 assert len(pairs)==18 and set(pairs.site)=={'S82'} and pairs.id.is_unique
 off=pd.read_csv('offsets.csv')
 assert set(off.id)==set(pairs.id) and len(off)==36
 original=Path('original.obs').read_text().splitlines()
 corrected=Path('restored.mpc').read_text().splitlines()
 def ra(l):return 15*(int(l[32:34])+int(l[35:37])/60+float(l[38:44])/3600)
 for x,y in zip(original,corrected,strict=True):
  assert len(x)==len(y)==80 and x[:32]+x[44:]==y[:32]+y[44:]
  assert abs(ra(x)+ra(y)-360)<1.e-9
  row=off[(off.id==x[5:12].strip())&(abs(off.mjd-day(x))<1.e-6)]
  assert len(row)==1 and abs(ra(y)-row.ra.iloc[0])<1.e-7
 d=pd.read_csv('exposures.csv');veto=pd.read_csv('itf-near.csv')
 assert len(d)==230 and d.url.is_unique
 h=pd.read_csv('result.csv')
 c=pd.read_csv('megacam.csv');m=pd.read_csv('megacontrols.csv')
 assert (len(c),c.image.nunique(),len(c.dropna(subset=['z'])),c.dropna(subset=['z']).image.nunique())==(29,24,20,16)
 lev=pd.read_csv('leverage.csv')
 rows=[]
 for nm in Path('targets.txt').read_text().splitlines():
  n=nm.replace(' ','')
  old=np.array([day(l) for l in Path(n+'.mpc').read_text().splitlines()])
  orbit=json.loads(Path(n+'.jpl').read_text())['orbit']
  first=Time(old.min(),format='mjd').isot[:10]
  assert first==orbit['first_obs'] and Time(old.max(),format='mjd').isot[:10]==orbit['last_obs']
  t=off[off.obj==nm]
  assert max(t.mjd)<min(old) and np.max(t.dr)<.59
  z=pd.read_csv(n+'_night.csv').set_index('night')
  f=d[(d.obj==nm)&d.used]
  assert set(f.night)==set(z.index) and not set(z.index)&set(veto[veto.obj==nm].night)
  assert all(f.groupby('night').band.nunique()==2)
  assert np.allclose(z.v0,f.groupby('night').z.mean(),rtol=.0001)
  for r in h[h.object==nm].itertuples():
   nights=f if r.year==0 else f[f.year==r.year]
   a=z.loc[nights.night.unique()].median(axis=0).values
   assert len(nights)==2*r.nights and int(sum(a[1:]>=a[0]))==r.exceeded
   assert np.allclose([a[0],a[1:].max()],[r.combined,r.best_control],rtol=.0001)
  a=z.median().values
  ok=len(z)>=5 and a[0]>max(a[1:]) and f.groupby('band').z.median().min()>0
  q=c[(c.object==n)&c.z.notna()]
  rank=maximum=rms=np.nan
  if len(q):
   scores=m[[n+'_'+im.split('.')[0] for im in q.image]]
   assert np.allclose(scores.iloc[0],q.z,atol=1.e-5)
   L=scores.median(axis=1).values
   assert np.isfinite(L).all()
   rank=L[0];maximum=max(L[1:])
   assert rank>maximum and q.ref.nunique()>=2 and q.z.min()>5
   dist=np.hypot(q.east,q.north)
   assert dist.max()<.6
   rms=np.sqrt(np.mean(dist**2))
  assert ok or len(q)>0
  j=lev[lev.object==nm]
  assert np.allclose(j.old_error/j.joint_error,j.factor)
  lo=min(t.mjd.min(),q.mjd.min()) if len(q) else t.mjd.min()
  rows.append([nm,first,Time(lo,format='mjd').isot[:10],len(old),len(t),np.sqrt(np.mean(t.dr**2)),len(z),a[0],a[1:].max(),bool(ok),len(q),q.ref.nunique(),rank,maximum,rms,np.ptp(old)/365.25,(old.max()-lo)/365.25,*j.factor])
 out=pd.DataFrame(rows,columns='name MPC_first earlier n_MPC ITF ITF_RMS SDSS_nights SDSS_score SDSS_max_control SDSS_pass CFHT_positions CFHT_nights CFHT_score CFHT_max_control CFHT_RMS arc_before arc_with_earlier gain_03 gain_06 gain_10'.split())
 if Path('summary.csv').exists():
  pd.testing.assert_frame_equal(out,pd.read_csv('summary.csv'),rtol=2.e-5,atol=2.e-5)
 else:out.to_csv('summary.csv',index=False,float_format='%.7g')
 print(out.round(3).to_string(index=False))
 print('All archived checks passed.')
if __name__=='__main__':
 verify()
 if '--plot' in sys.argv:
  from figure import build
  build('earlier.webp')
