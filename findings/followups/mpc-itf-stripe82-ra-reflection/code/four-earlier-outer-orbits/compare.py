import sys, pathlib, numpy as np, pandas as pd
sys.path.insert(0,'lib')
from jplephem.spk import SPK
from scipy.spatial import cKDTree
from scipy.interpolate import CubicSpline
from astropy.time import Time
de=SPK.open('de440s.bsp')
au=149597870.7
mu=0.0002959122082855911
gm=mu*np.array([1,1/1047.348625,1/3497.9018,1/22902.98,1/19412.24,1/6023600.,1/408523.,1/328900.56,1/3098703.])
bodies=[10,5,6,7,8,1,2,3,4]
jd=2400000.5
epoch=61200.
speed=173.144632674240
def norm(x):return np.sqrt((x**2).sum(axis=-1))
def get(p,t):
 t=np.asarray(t)+jd
 if p==399:return (de[0,3].compute(t)+de[3,399].compute(t)).T/au
 return de[0,p].compute(t).T/au
def ecl(x):
 ob=84381.448*np.pi/648000.;c=np.cos(ob);s=np.sin(ob)
 return x@np.array([[1,0,0],[0,c,s],[0,-s,c]])
def initial(d):
 M,w,Om,i=np.deg2rad(d[['M','w','Om','inc']].to_numpy().T)
 a,e=d.a.values,d.e.values
 M=(M+np.pi)%(2*np.pi)-np.pi
 E=np.where(M>0,np.pi,-np.pi)
 for _ in range(20):E-=(E-e*np.sin(E)-M)/(1-e*np.cos(E))
 c,s=np.cos,np.sin
 P=ecl(np.array([c(w)*c(Om)-s(w)*s(Om)*c(i),c(w)*s(Om)+s(w)*c(Om)*c(i),s(w)*s(i)]).T)
 Q=ecl(np.array([-s(w)*c(Om)-c(w)*s(Om)*c(i),-s(w)*s(Om)+c(w)*c(Om)*c(i),c(w)*s(i)]).T)
 sun,v=de[0,10].compute_and_differentiate(jd+epoch)
 X=(a*(c(E)-e))[:,None]*P+(a*np.sqrt(1-e**2)*s(E))[:,None]*Q+sun/au
 V=np.sqrt(mu/a)[:,None]*(-s(E)[:,None]*P+(np.sqrt(1-e**2)*c(E))[:,None]*Q)/(1-e*c(E))[:,None]+v/au
 return X,V
def accel(x,j):
 out=0.
 for g,p in zip(gm,j):
  r=p-x
  out+=r*(g/np.sum(r*r,axis=-1)**1.5)[...,None]
 return out
def states(x,v,dt,n):
 grid=epoch+np.arange(n*2+1)*dt/2
 planets=np.stack([get(p,grid) for p in bodies],axis=1)
 yield x,v
 a=accel(x,planets[0])
 for k in range(1,n+1):
  b=accel(x+dt*v/2+a*dt**2/8,planets[k*2-1])
  c=accel(x+dt*v+b*dt**2/2,planets[k*2])
  x=x+v*dt+(a+2*b)*dt**2/6
  v=v+(a+4*b+c)*dt/6
  a=c
  yield x,v
def uv(ra,dec):
 a,d=np.deg2rad([ra,dec])
 return np.column_stack([np.cos(a)*np.cos(d),np.sin(a)*np.cos(d),np.sin(d)])
def screen():
 d=pd.read_csv('catalog.csv').query('epoch=="2026-06-09" and q>=12').reset_index(drop=True)
 assert (pd.Timestamp('2026-06-09')-pd.Timestamp('1858-11-17')).days==epoch
 x,v=initial(d)
 A=np.load('s82.npy')
 t=pd.DataFrame(A)
 t.id=t.id.str.decode("ascii");t.site=t.site.str.decode("ascii")
 t['idx']=np.arange(len(A))
 t=t[(t.mjd>47500)].sort_values("mjd").reset_index(drop=True)
 t['grp']=np.rint((t.mjd-epoch)/8).astype(int)
 print(len(d),len(t),t.grp.min(),t.grp.max(),flush=True)
 vec=uv(t.ra,t.dec); geoc=get(399,t.mjd.values+.0008);result=[]
 arc=206264.806
 for sign in [-1]:
  dt=sign*32
  S=states(x,v,dt,1+int(np.abs(t.grp).max()/4))
  for n,(xx,vv) in enumerate(S):
   for sub in range(4):
    grp=sign*(n*4+sub)
    if grp==0 and sign<0:continue
    j1,j2=np.searchsorted(t.grp,[grp,grp+1])
    if j2<=j1:continue
    j=np.arange(j1,j2)
    y=xx+vv*(sub*dt/4)-get(399,epoch+8*grp)
    q=norm(y); y/=q[:,None]
    tree=cKDTree(y)
    # 4-day parallax at 20 AU up to 735 arcsec plus 1800" orbit mismatch
    ij=tree.sparse_distance_matrix(cKDTree(vec[j]),2700/arc,output_type='ndarray')
    if len(ij)==0:continue
    ii=ij['i']; jj=j[ij['j']]
    tt=t.mjd.values[jj]+.0008-(epoch+n*dt)
    rel=xx[ii]-geoc[jj]
    dd=tt-norm(rel)/speed
    xp=xx[ii]+vv[ii]*dd[:,None]+accel(xx[ii],np.stack([get(p,epoch+n*dt) for p in bodies]))*dd[:,None]**2/2
    rho=xp-geoc[jj];R=norm(rho);rho/=R[:,None]
    sep=norm(rho-vec[jj])*arc
    keep=sep<600
    if not keep.any():continue
    a=t.iloc[jj[keep]].reset_index(drop=True);b=d.iloc[ii[keep]].reset_index(drop=True)
    m=pd.concat([a,b],axis=1);m['sep']=sep[keep];m['magpred']=b.H+5*np.log10(norm(xp[keep])*R[keep]);m['dist']=R[keep]
    alpha=np.deg2rad(a.ra.to_numpy())
    east=np.column_stack((-np.sin(alpha),np.cos(alpha),0*alpha));north=np.cross(vec[jj[keep]],east)
    delta=vec[jj[keep]]-rho[keep]
    m["east"]=(delta*east).sum(1)*arc
    m["north"]=(delta*north).sum(1)*arc
    result.append(m)
   if (n*4>t.grp.max() and sign>0) or (n*4>-t.grp.min() and sign<0):break
 r=pd.concat(result).sort_values('sep')
 r.to_csv('comparison.csv',index=False)
 print(len(r),r.iloc[:12][['name','sep','site','id','H','q']])
if __name__=='__main__':screen()
