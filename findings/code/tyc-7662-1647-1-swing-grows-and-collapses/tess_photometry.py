"""Measures the star and a steady neighbour of the same colour on the TESS full-frame images (MAST TESScut), ten sectors, half-hour averages -> tess.csv, tess_neighbour.csv
Usage: python3 tess_photometry.py [folder with the cutouts <name>_<sector>.fits]   (downloads about 280 MB if the folder is empty; needs numpy, astropy, requests)
Light inside circles of 1.5, 2 and 3 pixels, minus the 10th percentile of the small image. Images with strong scattered light are left out. Times: Sun-centred (TESScut corrects to the chip centre: good to about a minute)."""
import sys, os, io, zipfile, time, warnings, requests, numpy as np; warnings.filterwarnings('ignore')
from astropy.io import fits; from astropy.wcs import WCS
D = sys.argv[1] if len(sys.argv) > 1 else 'cutouts'; os.makedirs(D, exist_ok=True); H = {'User-Agent': 'archive-client/1.0'}
def cut(name, ra, de, s, n):
    f = f'{D}/{name}_{s}.fits'
    if not os.path.exists(f):
        r = requests.get('https://mast.stsci.edu/tesscut/api/v0.1/astrocut', params=dict(ra=ra, dec=de, y=n, x=n, units='px', sector=s), headers=H, timeout=400); z = zipfile.ZipFile(io.BytesIO(r.content)); open(f, 'wb').write(z.read(z.namelist()[0])); time.sleep(2)
    return fits.open(f)
for name, ra, de, n in (('star', 128.489047, -38.527783, 11), ('comp', 128.415482, -38.400933, 7)):
    out = []
    for s in (8, 34, 35, 61, 62, 88, 89, 109, 110, 111):
        h = cut(name, ra, de, s, n); d = h[1].data; x0, y0 = WCS(h[2].header).all_world2pix(ra, de, 0); k = (d['QUALITY'] == 0) & np.isfinite(d['TIME']) & (d['TIME'] > 0); t = d['TIME'][k].astype(float) + 56999.5; F = d['FLUX'][k].astype(float).reshape(k.sum(), -1); G = d['FLUX_BKG'][k].astype(float).reshape(k.sum(), -1).mean(1); g = np.isfinite(F).all(1); t, F, G = t[g], F[g], G[g]
        b = np.unique(np.floor(t * 48), return_inverse=True)[1]; m = np.bincount(b); t = np.bincount(b, t) / m; G = np.bincount(b, G) / m; F = np.array([np.bincount(b, q) / m for q in F.T]).T; yy, xx = np.mgrid[:n, :n]; r = np.hypot(xx - x0, yy - y0).ravel(); sky = np.percentile(F, 10, axis=1)
        M = np.array([-2.5 * np.log10(v / np.median(v)) for v in [(F[:, r <= q] - sky[:, None]).sum(1) for q in (1.5, 2., 3.)]]); ok = np.isfinite(M).all(0) & (G < np.median(G) + 6 * 1.4826 * np.median(abs(G - np.median(G))) + 60); print(name, s, ok.sum(), flush=True)
        out += ['%d,%.4f,%.5f,%.5f,%.5f' % (s, a, *c) if name == 'star' else '%d,%.4f,%.5f' % (s, a, c[1]) for a, c in zip(t[ok], M[:, ok].T)]
    open('tess.csv' if name == 'star' else 'tess_neighbour.csv', 'w').write(('sector,mjd_sun,dmag_r15,dmag_r20,dmag_r30' if name == 'star' else 'sector,mjd_sun,dmag_r20') + '\n' + '\n'.join(out) + '\n')
