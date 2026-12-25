from pathlib import Path
import requests,concurrent.futures as cf, json,time
names=['2014 OL394','2010 PP81','2014 TK115','2010 VE253']
def run(key):
 name,kind=key
 try:
  file=Path(name.replace(' ','')+'.'+kind)
  if file.exists():return
  if kind=='mpc':
   r=requests.get('https://data.minorplanetcenter.net/api/get-obs',json={'desigs':[name],'output_format':['OBS80']},timeout=35)
   obs=r.json()[0]['OBS80'];obs='\n'.join(obs) if isinstance(obs,list) else obs
   obs='\n'.join(l.rstrip() for l in obs.splitlines() if len(l)>=80)
   print(name,kind,len(obs),obs[:81],flush=True)
   if len(obs)>80:file.write_text(obs+'\n')
  else:
   r=requests.get('https://ssd-api.jpl.nasa.gov/sbdb.api',params={'sstr':name,'full-prec':'true'},timeout=25)
   j=r.json()
   if 'orbit' in j:
    file.write_text(r.text);print(name,kind,j['orbit']['first_obs'],j['orbit']['last_obs'],flush=True)
   else:print(r.text[:100])
 except Exception as e:print(name,kind,e)
if __name__=='__main__':
 with cf.ThreadPoolExecutor(3) as ex:list(ex.map(run,[(n,k) for k in ['mpc','jpl'] for n in names]))
