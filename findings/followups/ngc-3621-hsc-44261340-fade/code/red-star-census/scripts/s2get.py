import json,glob,sys,os,urllib.request,numpy as np,warnings,concurrent.futures as cf;warnings.filterwarnings('ignore')
from astropy.io import fits
from astropy.wcs import WCS
from astropy.nddata import Cutout2D
RA,DE=169.589918,-32.850604
O=[x for f in glob.glob('s2/obs_*.json') for x in json.load(open(f))];sel={}
g=sys.argv[1]
for x in O:
    o,f,u=x['obs_id'],x['filters'],x['dataURL'] or ''
    if 'skycell' in o or f=='detection' or not u.endswith('.fits'): continue
    if g=='wfpc2' and '_wfpc2_' in o and f in('F555W','F814W','F439W'): sel[o]=u
    if g=='miri' and '_miri_' in o: sel[o]=u
    if g=='acs' and o in('hst_9492_08_acs_wfc_f435w_j8d708','hst_9492_08_acs_wfc_f814w_j8d708','hst_9492_08_acs_wfc_f555w_j8d708','hst_17189_xl_acs_wfc_f606w_jez2xl','hst_17189_xl_acs_wfc_f475w_jez2xl','hst_17189_xl_acs_wfc_f814w_jez2xl'): sel[o]=u
def get(it):
    o,u=it;c=f's2/cut/{o}.fits'
    if os.path.exists(c): return o,'have'
    p=f's2/raw/{o}.fits'
    try:
        r=urllib.request.urlopen('https://mast.stsci.edu/api/v0.1/Download/file?uri='+u,timeout=40)
        with open(p,'wb') as F:
            while (b:=r.read(1<<20)): F.write(b)
        H=fits.open(p);h=H['SCI'].header;I=H['SCI'].data;w=WCS(h);px=abs(np.linalg.det(w.pixel_scale_matrix))**.5*3600
        t=Cutout2D(I,w.all_world2pix(RA,DE,0),int(70/px),wcs=w,mode='partial',fill_value=np.nan,copy=True);k=t.wcs.to_header()
        for q in('PHOTFLAM','PHOTPLAM','PIXAR_SR','EXPTIME'):
            v=h.get(q,H[0].header.get(q))
            if v is not None: k[q]=v
        k['MJD']=H[0].header.get('EXPSTART',h.get('MJD-BEG',H[0].header.get('MJD-BEG',0)));k['BU']=str(h.get('BUNIT'));fits.writeto(c,t.data.astype('f4'),k,overwrite=True);n=t.data.shape[0]//2;s=os.path.getsize(p)//10**6;H.close();os.remove(p)
        return o,s,'MB px %.3f'%px,'centre',np.isfinite(t.data[n-3:n+4,n-3:n+4]).all() and bool((t.data[n-3:n+4,n-3:n+4]!=0).any()),k['BU'],round(k['MJD'],1)
    except Exception as e: return o,'ERR',type(e).__name__,str(e)[:80]
if len(sys.argv)>2: sel={o:u for o,u in sel.items() if sys.argv[2] in o}
print(g,len(sel))
with cf.ThreadPoolExecutor(5) as ex:
    for r in ex.map(get,sel.items()): print(*r,flush=True)
