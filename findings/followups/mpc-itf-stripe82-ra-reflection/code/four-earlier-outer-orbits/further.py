from calibrate import *
from astropy.time import Time
def allitf():
 a=np.load('tracks.npy',mmap_mode='r')
 b=a[a['site']==b'705']
 rows=[]
 for nm in names:
  x=np.load(nm.replace(' ','')+'.npz')['x']
  for year in [2005,2006,2007]:
   d=int(Time(str(year)+'-08-01').mjd)
   G=b[(b['mjd']>=d)&(b['mjd']<d+152)]
   grid=np.arange(d,d+152.3,.1)
   ra,dec=proj(x,grid);u=np.interp(G['mjd'],grid,ra);v=np.interp(G['mjd'],grid,dec)
   diff=np.hypot((G['ra']-np.abs(u)+180)%360-180,G['dec']-v)*3600
   for i in np.where(diff<5.)[0]:
    rows.append([nm,G['id'][i].decode(),int(G['mjd'][i]),diff[i]])
 m=pd.DataFrame(rows,columns='obj id night sep'.split())
 m.to_csv('itf-near.csv',index=False)
 print('ignored potential duplicates',m[~m.id.isin(pd.read_csv('matched.csv').id)],flush=True)
if __name__=='__main__':allitf()
