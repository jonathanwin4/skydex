import urllib.request,json,os,datetime,concurrent.futures as cf,collections
D='f2/raw';os.makedirs(D,exist_ok=True)
def q(d): 
    u=f'https://archive.gemini.edu/jsonsummary/canonical/ra=169.40-169.72/dec=-32.95--32.70/F2/OBJECT/imaging/filter=Ks/{d}'
    try: return json.loads(urllib.request.urlopen(u,timeout=40).read())
    except Exception as e: print('ERR',d,e); return []
R={}
with cf.ThreadPoolExecutor(3) as ex:
    for r in ex.map(q,['20240501-20241130','20241201-20250331','20250401-20250531','20250601-20250731','20250801-20260331']):
        for x in r: R[x['name']]=x
now=datetime.datetime.utcnow().strftime('%Y-%m-%d')
P=[x for x in R.values() if x['release']<=now and x['filter_name'].startswith('Ks')]
json.dump(P,open(D+'/../ks.json','w'))
c=collections.Counter((x['program_id'],x['ut_datetime'][:10],x['exposure_time'],x['raw_iq']) for x in P)
for k,v in sorted(c.items(),key=lambda t:t[0][1]): print(k,v)
print(len(R),len(P),sum(x['exposure_time'] for x in P),sum(x['file_size'] for x in P)/1e6,'MB')
def g(x):
    f=f"{D}/{x['filename']}"
    if os.path.exists(f): return 1
    try:
        b=urllib.request.urlopen('https://archive.gemini.edu/file/'+x['filename'],timeout=60).read(); open(f,'wb').write(b); return 1
    except Exception as e: return str(e)
with cf.ThreadPoolExecutor(6) as ex: print(collections.Counter(ex.map(g,P)))
