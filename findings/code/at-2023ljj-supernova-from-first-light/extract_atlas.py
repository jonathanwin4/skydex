"""ATLAS brightness of AT 2023ljj from the public images at the NASA PDS Small Bodies Node (Chile and South Africa, May to October 2023).
Usage: python3 extract_atlas.py WORKDIR     (needs numpy and astropy; small cutouts, about 110 MB in all)
ATLAS's own difference images (new image minus old sky) are summed within 3 pixels; the zero point comes from ATLAS-REFCAT2 stars in the
matching direct image (c = 0.49 g + 0.51 r, o = 0.55 r + 0.45 i). The four images of 18 June have no difference image in the archive: there the
mean brightness of galaxy and sky in the direct images of 1 May and 4 October (same telescope) is taken off. Writes atlas_exposures.csv and atlas_nights.csv."""
import csv, json, os, sys, time, urllib.request, warnings
from collections import defaultdict
import numpy as np
from astropy import log
from astropy.io import fits
from astropy.stats import sigma_clipped_stats as clip
from astropy.wcs import WCS

warnings.filterwarnings('ignore'); log.setLevel('ERROR')
RA, DEC, D = 302.81555, -80.95707, sys.argv[1]
def get(u): return urllib.request.urlopen(u, timeout=300).read()


def cut(url, name):
    f = os.path.join(D, name)
    if not os.path.exists(f): open(f, 'wb').write(get(url)); time.sleep(.2)
    return fits.open(f)[0]


A = [r for s in ('atlas_rio_hurtado', 'atlas_sutherland') for r in json.loads(get(f'https://catch-api.astro.umd.edu/fixed?ra={RA}&dec={DEC}&sources={s}&start_date=2023-05-01&stop_date=2023-10-15'))['data']]
q = 'https://vizier.cfa.harvard.edu/viz-bin/asu-tsv?-source=J/ApJ/867/105/refcat2&-c=302.81555%20-80.95707&-c.rm=6&-out.max=2000&-out=RA_ICRS,DE_ICRS,gmag,rmag,imag'
L = [l.split('\t') for l in get(q).decode().split('\n') if l.strip() and l[0] != '#'][3:]
ra, de, g, r, i = np.array([[float(x) if x.strip() else np.nan for x in l] for l in L]).T; REF = {'c': .49 * g + .51 * r, 'o': .55 * r + .45 * i}
x, y = ra * 3600 * np.cos(np.radians(DEC)), de * 3600
alone = np.array([not np.any((np.hypot(x - a, y - b) < 11) & (np.hypot(x - a, y - b) > .3) & (r < m + 3.5)) for a, b, m in zip(x, y, r)])


def ap(im, X, Y, rad=3.0):
    ny, nx = im.shape
    if not (13 < X < nx - 14 and 13 < Y < ny - 14): return np.nan, np.nan
    a, b = int(X) - 12, int(Y) - 12; s = im[b:b + 25, a:a + 25]; YY, XX = np.mgrid[b:b + 25, a:a + 25]; d = np.hypot(XX - X, YY - Y); w = np.clip(rad + .5 - d, 0, 1); an = (d > 7) & (d < 11); _, md, sd = clip(s[an], sigma=2.5)
    return ((s - md) * w).sum(), sd * np.sqrt((w ** 2).sum() * (1 + w.sum() / an.sum()))


def centre(im, X, Y, n=6):
    for _ in range(8):
        if not (np.isfinite(X + Y) and 8 < X < im.shape[1] - 8 and 8 < Y < im.shape[0] - 8): return np.nan, np.nan
        a, b = int(round(X)) - n, int(round(Y)) - n; s = im[b:b + 2 * n + 1, a:a + 2 * n + 1]; YY, XX = np.mgrid[b:b + 2 * n + 1, a:a + 2 * n + 1]; s = s - np.median(s)
        w = np.exp(-((XX - X) ** 2 + (YY - Y) ** 2) / 2 / 1.3 ** 2) * s; X, Y = X + 2 * ((w * XX).sum() / w.sum() - X), Y + 2 * ((w * YY).sum() / w.sum() - Y)
    return X, Y


out = []
for e in sorted(A, key=lambda e: e['mjd_start']):
    k = e['product_id'].rsplit(':', 1)[1][:-5]; b = k[-1]; h = cut(e['cutout_url'], k + '.fits'); im = h.data.astype(float); w = WCS(h.header); X, Y = w.all_world2pix(ra, de, 0); ok = alone & (REF[b] > 13) & (REF[b] < 16.8)
    d = np.nanmedian(np.array([np.subtract(centre(im, p, q), (p, q)) for p, q in zip(X[ok], Y[ok])]), 0)
    if not np.isfinite(d).all() or np.hypot(*d) > 2: d = np.zeros(2)
    F = np.array([ap(im, p + d[0], q + d[1])[0] for p, q in zip(X[ok], Y[ok])]); u = F > 0
    if u.sum() < 4: continue
    z = clip(REF[b][ok][u] + 2.5 * np.log10(F[u]), sigma=2.5)[1]; hz = h.header['MAGZPT'] + 2.5 * np.log10(h.header['EXPTIME']); c = 10 ** (-.4 * (z - 23.9)); sx, sy = w.all_world2pix(RA, DEC, 0) + d
    if z - hz < -.5: continue                                          # clouds
    row = [k, b, h.header['MJD-OBS'] + 15 / 86400]; f, s = ap(im, sx, sy); row_direct = (f * c, s * c)
    try: dm = cut(e['cutout_url'].replace(k + '.fits', k + '.diff'), k + '.diff.fits').data.astype(float)
    except Exception: out.append(row + ['direct', *row_direct]); continue
    f, s = ap(dm, sx, sy); em = np.array([ap(dm, sx + p, sy + q)[0] for p in range(-44, 45, 11) for q in range(-44, 45, 11) if np.hypot(p, q) > 9])
    out.append(row + ['difference', f * c, max(s, 1.4826 * np.nanmedian(abs(em - np.nanmedian(em)))) * c])
    if k[:8] in ('04a60065', '04a60221'): out.append(row + ['direct', *row_direct])
gal = np.mean([np.mean([o[4] for o in out if o[3] == 'direct' and o[0][:8] == n]) for n in ('04a60065', '04a60221')]); keep = []
for o in out:
    if o[3] == 'direct' and o[0][:8] == '04a60113': o[4] -= gal; keep.append(o)
    elif o[3] == 'difference' and o[5] < 120: keep.append(o)
with open(os.path.join(D, 'atlas_exposures.csv'), 'w') as fo:
    w = csv.writer(fo, lineterminator='\n'); w.writerow(['exposure', 'filter', 'mjd_utc_mid', 'image', 'flux_uJy', 'err_uJy']); w.writerows([[o[0], o[1], f'{o[2]:.5f}', o[3], f'{o[4]:.1f}', f'{o[5]:.1f}'] for o in keep])
N = defaultdict(list)
for o in keep: N[(o[0][:8], o[1], o[3])].append(o[2:3] + o[4:])
with open(os.path.join(D, 'atlas_nights.csv'), 'w') as fo:
    w = csv.writer(fo, lineterminator='\n'); w.writerow(['mjd_utc', 'filter', 'image', 'n', 'flux_uJy', 'err_uJy', 'mag_AB', 'mag_err'])
    for (k, b, how), v in sorted(N.items(), key=lambda t: t[1][0][0]):
        v = np.array(v); p = 1 / v[:, 2] ** 2; f = (p * v[:, 1]).sum() / p.sum(); s = max(p.sum() ** -.5, v[:, 1].std(ddof=1) / len(v) ** .5 if len(v) > 1 else 0)
        if how == 'direct': s = np.hypot(s, 15)                        # zero level of the galaxy
        w.writerow([f'{v[:, 0].mean():.3f}', b, how, len(v), f'{f:.1f}', f'{s:.1f}'] + ([f'{23.9 - 2.5 * np.log10(f):.2f}', f'{1.086 * s / f:.2f}'] if f > 3 * s else ['', '']))
print(len(keep), 'exposures; galaxy in the direct images', round(gal), 'uJy')
