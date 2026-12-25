from trajectory import *
def work():
 o=pd.read_csv('offsets.csv')
 cf=pd.read_csv('megacam.csv').dropna(subset=['z']).copy()
 cf=cf[(cf.z>5)&(np.hypot(cf.east,cf.north)<.6)]
 cf['site']='568'
 cf['ra']=cf.ra_obs
 cf['dec']=cf.dec_obs
 cf['obj']=cf.object.str[:4]+' '+cf.object.str[4:]
 o=pd.concat([o,cf[o.columns.intersection(cf.columns)]],ignore_index=True)
 rows=[]
 for nm,s in o.groupby('obj'):
  n=nm.replace(' ','')
  old=mpc(open(n+'.mpc'))
  d=pd.concat([old,s],ignore_index=True)
  x=pd.read_csv('states.csv').set_index('object').loc[nm].values[:6].astype(float);a=elements(x)[0]
  u,e,b=basis(d.ra.to_numpy(),d.dec.to_numpy()); t,r=setup(d)
  def f(X):
   v=direction(X,t,r)-u
   return np.stack([dot(v,e),dot(v,b)],1).ravel()*sec
  err=f(x);scale=np.r_[np.ones(3),np.ones(3)/2400]
  h=1.e-6
  J=np.array([(f(x+y)-f(x-y))/(2*h) for y in np.diag(h*scale)]).T
  da=np.array([(elements(x+y)[0]-elements(x-y)[0])/(2*h) for y in np.diag(h*scale)])
  print(nm,len(s),(old.mjd.max()-s.mjd.min())/365.25)
  for sd in [0.3,0.6,1.0]:
   sig=np.where(np.arange(len(d))<len(old),.3,sd)
   sig*=np.sqrt(d.groupby(np.floor(d.mjd)).mjd.transform("count").to_numpy())
   p=sig.repeat(2)
   result=[]
   for length in (len(old),len(d)):
    M=(J/p[:,None])[:2*length]
    D=np.linalg.pinv(M)
    sigA=np.linalg.norm(da@D)
    delta=-D@(err/p)[:2*length]
    result.extend([a+da@delta,sigA])
   rows.append([nm,sd,*result,result[1]/result[3]])
   print(rows[-1],flush=True)
 pd.DataFrame(rows,columns='object new_sigma old_a old_error joint_a joint_error factor'.split()).to_csv('leverage.csv',index=False)
if __name__=='__main__':work()
