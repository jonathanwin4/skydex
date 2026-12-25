"""Light of VY Octantis in public TESS full-frame images (MAST TESScut) -> tess.csv.   Needs numpy, astropy.
usage: python3 tess_photometry.py out.csv 13 66 67 93 94 100 101 102 103       (about 20 MB of traffic per sector, nothing is kept)
Sum of all pixels within 3 pixels of the star; sky: median of the 14 faintest pixels farther out, image by image. Unit: per cent of the
star's average light, 373 electrons per second (TESS magnitude 14.01 from the Gaia colours). Neighbours add only a steady level."""
import csv, io, sys, urllib.request, warnings, zipfile
import numpy as np
from astropy.io import fits
from astropy.wcs import WCS
warnings.filterwarnings('ignore'); RA, DEC, STAR = 286.53803, -75.71479, 10 ** (-.4 * (14.01 - 20.44)); F1, F0 = 1 / .341871, 1 / .460715
WAVES = [(1, 0), (2, 0), (3, 0), (0, 1), (0, 2), (0, 3), (1, 1), (1, -1), (2, 1), (1, 2), (2, -1), (2, 2), (3, 1)]
def bins(t, v, w): u, i = np.unique(np.floor(t / w).astype(int), return_inverse=True); n = np.bincount(i); return np.bincount(i, t) / n, np.array([np.bincount(i, x) / n for x in v.T]).T
def clean(t, y):
    X = []; cut = np.r_[0, np.where(np.diff(t) > .5)[0] + 1, len(t)]
    for a, b in zip(cut[:-1], cut[1:]):
        x = (t[a:b] - t[a:b].mean()) / max(1e-3, np.ptp(t[a:b]) / 2)
        for k in range(4 if np.ptp(t[a:b]) > 2 else 2): c = np.zeros(len(t)); c[a:b] = x ** k; X.append(c)
    for u, v in WAVES: p = 2 * np.pi * (u * F1 + v * F0) * (t - 60500); X += [np.cos(p), np.sin(p)]
    X = np.array(X).T; w = np.isfinite(y)
    for _ in range(4): r = y - X @ np.linalg.lstsq(X[w], y[w], rcond=None)[0]; w = abs(r) < 5 * 1.4826 * np.median(abs(r[w] - np.median(r[w])))
    return w
O = []
for s in sys.argv[2:]:
    q = urllib.request.Request(f'https://mast.stsci.edu/tesscut/api/v0.1/astrocut?ra={RA}&dec={DEC}&y=9&x=9&units=px&sector={s}', headers={'User-Agent': 'tess-photometry/1.0'}); z = zipfile.ZipFile(io.BytesIO(urllib.request.urlopen(q, timeout=180).read())); h = fits.open(io.BytesIO(z.read(z.namelist()[0]))); d = h[1].data
    x, y = WCS(h[2].header).all_world2pix(RA, DEC, 0); k = (d['QUALITY'] == 0) & np.isfinite(d['TIME']); t, I = d['TIME'][k].astype(float), d['FLUX'][k].astype(float); k = np.isfinite(I).all((1, 2)); t, I = t[k], I[k]; c = np.median(np.diff(t)) * 86400
    t, P = bins(t, I.reshape(len(t), -1), (1 if c > 1000 else round(1200 / c)) * c / 86400); t = t + 56999.5; yy, xx = np.mgrid[:9, :9]; r = np.hypot(xx - x, yy - y).ravel(); far = np.where(r > 2.5)[0]; sky = np.median(P[:, far[np.argsort(np.median(P, 0)[far])[:14]]], 1)
    b = sky - np.median(sky); ok = b < max(30, 5 * 1.48 * np.median(abs(b))); t, f = bins(t[ok], (P - sky[:, None])[:, r < 3].sum(1)[ok][:, None], 1 / 48); f = 100 * f[:, 0] / STAR; w = clean(t, f); t, f = t[w], f[w]; O += [(s, '%.4f' % a, '%.2f' % (v - np.median(f))) for a, v in zip(t, f)]; print('sector', s, len(t), 'points')
with open(sys.argv[1], 'w', newline='') as g: w = csv.writer(g); w.writerow(['sector', 'mjd_sun', 'light_percent']); w.writerows(O)
