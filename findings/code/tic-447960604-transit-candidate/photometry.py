"""Aperture photometry from TESScut pixels. Usage: photometry.py TIC SECTOR (after fetch.sh)"""
import sys,zipfile,io,numpy as np
from astropy.io import fits
from astropy.wcs import WCS
STAR={'447960604':(136.071666,-42.974140),'282901810':(103.746539,-4.147602)}
def load(t,s):
    z=zipfile.ZipFile(f'cuts/{t}_s{s}.zip')
    n=[x for x in z.namelist() if x.endswith('.fits')]; h=fits.open(io.BytesIO(z.read(n[0])))
    d=h[1].data; ra,de=STAR[t]; x,y=[float(v) for v in WCS(h[2].header).all_world2pix(ra,de,0)]
    return dict(T=d['TIME'].astype(float),q=d['QUALITY'].astype(int),F=d['FLUX'].astype(float),E=d['FLUX_ERR'].astype(float),x=x,y=y,hdr=h[0].header,h1=h[1].header,w=h[2].header,names=n)
if __name__=='__main__':
    t,s=sys.argv[1],int(sys.argv[2]); L=load(t,s); F,T,q=L['F'],L['T'],L['q']
    yy,xx=np.mgrid[:F.shape[1],:F.shape[2]]; dist=np.hypot(xx-L['x'],yy-L['y'])
    med=np.nanmedian(F[q==0],0); far=dist>3.5; sel=far&(med<np.nanpercentile(med[far],50)); bg=np.nanmedian(F[:,sel],1)
    out={'T':T,'q':q,'bg':bg}
    for r in (1.0,1.5,2.0):
        ap=np.clip(r+.5-dist,0,1); out[f'f{r}']=np.nansum(F*ap,(1,2))-bg*ap.sum(); out[f'e{r}']=np.sqrt(np.nansum((L['E']*ap)**2,(1,2)))
    np.savez(f'lc_{t}_{s}.npz',x=L['x'],y=L['y'],med=med-np.nanmedian(bg[q==0]),**out)
    ok=(q==0)&np.isfinite(T); print(t,s,len(L['names']),'sector hdr',L['hdr'].get('SECTOR'),'cam',L['hdr'].get('CAMERA'),L['hdr'].get('CCD'),'px %.2f %.2f'%(L['x'],L['y']),'cad %.1f s'%(np.median(np.diff(T[ok]))*86400),ok.sum(),'T %.2f %.2f'%(T[ok][0],T[ok][-1]),'flux',[round(float(np.median(out[f'f{r}'][ok])),1) for r in (1.,1.5,2.)])
