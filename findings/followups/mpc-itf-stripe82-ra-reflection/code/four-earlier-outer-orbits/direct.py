from calibrate import *
import gzip
def group():
 hits=pd.read_csv('matched.csv')
 doc=Path('original.obs')
 if not doc.exists():
  rows=set([int(r.row+i) for r in hits.itertuples() for i in range(r.n)])
  with open(doc,'w') as f:
   for i,l in enumerate(gzip.open('itf.txt.gz','rt',encoding='ascii',errors='replace')):
    if i in rows:f.write(l)
    if i>max(rows):break
 arr=[]
 with open('restored.mpc','w') as out:
  for l in doc.read_text().splitlines():
   g=hits[hits.id==l[5:12].strip()].iloc[0]
   if g.site=='S82':
    rem=8640000-round(360000*int(l[32:34])+6000*int(l[35:37])+float(l[38:44])*100)
    h,rem=divmod(rem%8640000,360000);m,rem=divmod(rem,6000)
    l=l[:32]+f'{h:02d} {m:02d} {rem/100:05.2f} '+l[44:]
   assert len(l)==80,len(l)
   out.write(l+'\n')
   arr.append(dict(obj=' '.join(g['name'].split()[-2:]),id=g.id,**mpc([l]).iloc[0].to_dict()))
 raw=pd.DataFrame(arr)
 ret=[]
 for nm,d in raw.groupby('obj'):
  n=nm.replace(' ','')
  x=np.load(n+'.npz')['x']
  v=residuals(d,x)
  d=d.copy()
  d['east'],d['north']=v.T;d['dr']=norm(v)
  d['date']=Time(d.mjd,format='mjd').isot
  old=mpc(open(n+'.mpc'))
  print(nm,len(old),old.site.unique(),len(d),((old.mjd.max()-np.array([old.mjd.min(),d.mjd.min()]))/365.25).round(3),'resids',np.mean(v,0).round(3),np.sqrt(np.mean(d.dr**2)),max(d.dr))
  ret.append(d)
 pd.concat(ret).to_csv('offsets.csv',index=False)
if __name__=='__main__':group()
