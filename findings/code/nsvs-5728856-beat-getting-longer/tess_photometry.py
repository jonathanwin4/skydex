"""Measures the star and the steady Cepheid V402 Cygni on the TESS full-frame images (MAST TESScut), seven sectors, half-hour averages.
Usage: python3 tess_photometry.py [folder with the cutouts <name>_<sector>.fits]   (downloads about 270 MB if the folder is empty; needs numpy, astropy, requests)
Light inside a circle of 2 pixels (1.5 and 2.5 for the errors), minus the 10th percentile of the small image. Times: Sun-centred (TESScut corrects to the chip centre: good to about a minute)."""
import sys, os, io, zipfile, time, warnings, requests, numpy as np; warnings.filterwarnings('ignore')
from astropy.io import fits; from astropy.wcs import WCS
D = sys.argv[1] if len(sys.argv) > 1 else 'cutouts'; os.makedirs(D, exist_ok=True); H = {'User-Agent': 'archive-client/1.0'}
def cut(name, ra, de, s, n):
    f = f'{D}/{name}_{s}.fits'
    if not os.path.exists(f):
        r = requests.get('https://mast.stsci.edu/tesscut/api/v0.1/astrocut', params=dict(ra=ra, dec=de, y=n, x=n, units='px', sector=s), headers=H, timeout=300); z = zipfile.ZipFile(io.BytesIO(r.content)); open(f, 'wb').write(z.read(z.namelist()[0])); time.sleep(2)
    return fits.open(f)
for name, ra, de, n in (('star', 305.196211, 38.285191, 15), ('v402cyg', 302.2823, 37.1520, 9)):
    out = []
    for s in (14, 15, 41, 55, 75, 81, 82):
        h = cut(name, ra, de, s, n); d = h[1].data; x0, y0 = WCS(h[2].header).all_world2pix(ra, de, 0); k = (d['QUALITY'] == 0) & np.isfinite(d['TIME']) & (d['TIME'] > 0); t = d['TIME'][k].astype(float) + 57000; F = d['FLUX'][k].astype(float); F = F.reshape(len(F), -1); g = np.isfinite(F).all(1); t, F = t[g], F[g]
        b = np.unique(np.floor(t * 48), return_inverse=True)[1]; m = np.bincount(b); t = np.bincount(b, t) / m; F = np.array([np.bincount(b, q) / m for q in F.T]).T; yy, xx = np.mgrid[:n, :n]; r = np.hypot(xx - x0, yy - y0).ravel(); sky = np.percentile(F, 10, axis=1); L = [(F[:, r <= q] - sky[:, None]).sum(1) for q in (1.5, 2.0, 2.5)]
        M = [-2.5 * np.log10(v / np.median(v)) for v in L]; ok = np.isfinite(M).all(0); print(name, s, ok.sum(), [round(float(np.median(v))) for v in L], flush=True)
        out += ['%d,%.4f,%.5f,%.5f,%.5f' % (s, a, *c) if name == 'star' else '%d,%.4f,%.5f' % (s, a, c[1]) for a, c, q in zip(t, np.array(M).T, ok) if q]
    open('tess.csv' if name == 'star' else 'tess_v402cyg.csv', 'w').write(('sector,bjd,dmag_r15,dmag_r20,dmag_r25' if name == 'star' else 'sector,bjd,dmag_r20') + '\n' + '\n'.join(out) + '\n')
