import urllib.request,urllib.parse,csv,io,re,subprocess
from astropy.io import fits
def tap(q): return list(csv.DictReader(io.StringIO(urllib.request.urlopen('https://archive.eso.org/tap_obs/sync?'+urllib.parse.urlencode(dict(REQUEST='doQuery',LANG='ADQL',FORMAT='csv',MAXREC='500',QUERY=q)),timeout=40).read().decode())))
r=tap("select dp_id,exposure,date_obs,dp_type,ra,dec,filter_path from dbo.raw where instrument like 'EMMI%' and date_obs>'2004-01-28' and date_obs<'2004-01-29' and dp_cat='SCIENCE' and ra between 169.3 and 169.8")
print([(x['dp_id'],x['dp_type'],x['exposure'],x['filter_path']) for x in r])
for x in r:
    if 'R#608' in x['filter_path'] and float(x['exposure'])>100:
        b=urllib.request.urlopen('https://dataportal.eso.org/dataPortal/file/'+x['dp_id'],timeout=50).read();open('emmi/sci_'+x['date_obs'][:19].replace(':','')+'.fits.Z','wb').write(b)
import glob
for f in sorted(glob.glob('emmi/sci*'))[:1]+sorted(glob.glob('emmi/EMMI.2004-01-2*'))[:1]:
    h=fits.open(io.BytesIO(subprocess.run(['gzip','-dc',f],capture_output=True).stdout));H=h[0].header
    print(f,[(e.name,e.shape) for e in h],{k:H.get(k) for k in('RA','DEC','EXPTIME','HIERARCH ESO ADA POSANG','HIERARCH ESO DET WIN1 BINX','HIERARCH ESO INS PIXSCALE','HIERARCH ESO TEL AMBI FWHM START')})
    for e in h[1:]: print(e.name,{k:e.header.get(k) for k in('CRPIX1','CRPIX2','CRVAL1','CD1_1','CD1_2','CD2_1','CD2_2','CDELT1','CDELT2','HIERARCH ESO DET OUT1 PRSCX','HIERARCH ESO DET OUT1 OVSCX')})
