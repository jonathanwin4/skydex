import urllib.request,urllib.parse,json,re,sys,numpy as np
from matplotlib.path import Path
RA,DE=169.589918,-32.850604;col,inst=sys.argv[1:3]
flt=[dict(paramName='obs_collection',values=[col]),dict(paramName='instrument_name',values=inst.split(','))]
p=dict(service='Mast.Caom.Filtered.Position',format='json',pagesize=1500,page=1,timeout=40,params=dict(columns='obs_id,instrument_name,filters,t_min,t_exptime,proposal_id,dataURL,s_region,calib_level,provenance_name,dataRights,obs_collection',filters=flt,position=f'{RA}, {DE}, 0.03'))
for k in range(2):
    try:
        r=json.loads(urllib.request.urlopen(urllib.request.Request('https://mast.stsci.edu/api/v0/invoke',urllib.parse.urlencode({'request':json.dumps(p)}).encode(),{'User-Agent':'python'}),timeout=26).read());break
    except Exception as e: print(col,inst,'try',k,type(e).__name__);r=None
if r is None or 'data' not in r: print(col,inst,'FAILED',str(r)[:200]);sys.exit(1)
def inside(s):
    for part in re.split(r'(?=POLYGON)',s or ''):
        n=np.array([float(x) for x in re.findall(r'-?\d+\.?\d*(?:[eE][-+]?\d+)?',part.replace('J2000',''))]);n=n[:len(n)//2*2]
        if len(n)>=6 and Path(np.c_[(n[0::2]-RA)*.84,n[1::2]-DE]).contains_point((0,0)): return True
    return False
K=[x for x in r['data'] if inside(x['s_region'])];json.dump(K,open(f"s2/obs_{col}_{inst.split(',')[0].replace('/','-')}.json",'w'));print('==',col,inst,'near',len(r['data']),'covering',len(K))
for x in sorted(K,key=lambda x:x['t_min'] or 0)[:45]: print(x['obs_id'][:60],x['filters'],round(2000+((x['t_min'] or 51544)-51544.5)/365.25,2),x['t_exptime'],x['proposal_id'],x['provenance_name'],x['calib_level'],x['dataRights'])
