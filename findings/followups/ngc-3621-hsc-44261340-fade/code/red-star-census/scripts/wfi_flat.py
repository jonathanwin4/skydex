import urllib.request,urllib.parse,csv,io,subprocess,sys,numpy as np,concurrent.futures as cf
from astropy.io import fits
def tap(q): return list(csv.DictReader(io.StringIO(urllib.request.urlopen('https://archive.eso.org/tap_obs/sync?'+urllib.parse.urlencode(dict(REQUEST='doQuery',LANG='ADQL',FORMAT='csv',MAXREC='500',QUERY=q)),timeout=40).read().decode())))
yr,a,b,chip=sys.argv[1:5]
r=tap(f"select dp_id,dp_type,exposure,date_obs,filter_path from dbo.raw where instrument='WFI' and date_obs>'{a}' and date_obs<'{b}' and filter_path like '%Rc%' and dp_type like '%FLAT%' order by date_obs")
print(yr,len(r),[(x['dp_id'][4:],x['dp_type'],x['exposure'][:5]) for x in r][:24])
sky=[x for x in r if 'SKY' in x['dp_type']] or r
def g(x):
    try:
        z=urllib.request.urlopen('https://dataportal.eso.org/dataPortal/file/'+x['dp_id'],timeout=70).read()
        raw=subprocess.run(['gzip','-dc'],input=z,capture_output=True).stdout;del z
        h=fits.open(io.BytesIO(raw));e=[e for e in h[1:] if chip+'.' in e.name][0]
        d=e.data.astype('f4');nx=d.shape[1];d-=np.median(d[:,nx-44:nx-4]);m=np.median(d[500:3500,300:1800]);print(x['dp_id'],m)
        return d/m if 3000<m<50000 else None
    except Exception as ex: print('ERR',x['dp_id'],ex)
with cf.ThreadPoolExecutor(2) as ex: F=[f for f in ex.map(g,sky[:4]) if f is not None]
F=np.median(F,0);np.save(f'wfi/flat_{yr}.npy',F.astype('f4'));print(yr,'ok',F.shape,np.std(F[1000:1100,1000:1100]))
