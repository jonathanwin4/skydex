import urllib.request,urllib.parse,csv,io,concurrent.futures as cf,re
def tap(q): return list(csv.DictReader(io.StringIO(urllib.request.urlopen('https://archive.eso.org/tap_obs/sync?'+urllib.parse.urlencode(dict(REQUEST='doQuery',LANG='ADQL',FORMAT='csv',MAXREC='500',QUERY=q)),timeout=40).read().decode())))
r=tap("select dp_id,exposure,date_obs,dp_cat,dp_type,instrument,ra,dec,filter_path from dbo.raw where instrument like 'EMMI%' and date_obs>'2004-01-01' and date_obs<'2004-04-01' and filter_path like '%R#608%' and (dp_type like '%FLAT%' or dp_type like '%OBJECT%') order by date_obs")
s=[x for x in r if x['ra'] and abs(float(x['ra'])-169.55)<.2 and abs(float(x['dec'])+32.83)<.2]
fl=[x for x in r if 'FLAT' in x['dp_type'] and x['date_obs'][:7]=='2004-01' and x['date_obs'][8:10]>='24']
print(len(r),len(s),len(fl),[(x['dp_id'],x['dp_type'],x['exposure'][:5]) for x in s+fl[:6]])
def g(x):
    try:
        q=urllib.request.urlopen('https://dataportal.eso.org/dataPortal/file/'+x['dp_id'],timeout=50);b=q.read();n=re.search(r'filename="?([^";]+)',q.headers.get('Content-Disposition','')).group(1);open('emmi/'+n,'wb').write(b);return n,len(b)//1000000
    except Exception as e: return x['dp_id'],str(e)
with cf.ThreadPoolExecutor(4) as ex: print(list(ex.map(g,s+fl[:4])))
