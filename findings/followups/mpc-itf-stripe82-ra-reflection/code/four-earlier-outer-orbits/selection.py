from geometry import *
def parity(a):
 # local sidereal drift gives two choices for start phase for each detection. compare density of the scan at both.
 k=a[(a['site']==b'705')&(np.abs(a['dec'])<1.4)&(a['n']==2)&(a['mjd']>53550)&(a['mjd']<54500)].copy()
 t=k['mjd'];r=k['ra'];tt=(t%1)*360.985647
 pos=np.column_stack((tt-r,tt+r))%360+np.floor(t[:,None])*500
 b=np.sort(pos.ravel())
 density=np.searchsorted(b,pos+.12)-np.searchsorted(b,pos-.12)
 mir=density[:,1]>density[:,0]
 print('705 sign ratios',len(k),mir.sum(), np.percentile(density.max(axis=1),[1,10,50,90,99]))
 k['vx'][mir]*=-1;k['ra'][mir]=360-k['ra'][mir]
 k['site'][mir]=b'S82'
 good=(density.max(1)>2)&(density.max(1)>density.min(1)*1.5)
 print('705 sign reliable',good.sum(),mir[good].sum())
 return k[good]

if __name__=='__main__':
 a=np.load('tracks.npy',mmap_mode='r')
 p=parity(a);p=p[(p['span']>.015)&(p['mag']<24.6)]
 t=p['mjd'];R,V=obs(t,p['site']);u,x,y=basis(p['ra'],p['dec'])
 v=(x*p['vx'][:,None]+y*p['vy'][:,None])*24/sec
 diff=norm(v+(V-u*dot(V,u)[:,None])/45)*sec/24
 keep=diff*p['span']<.45+np.maximum(p['mag']-22,0)*.075
 print('SDSS tracklets entering comparison',keep.sum())
 np.save('s82.npy',p[keep])
