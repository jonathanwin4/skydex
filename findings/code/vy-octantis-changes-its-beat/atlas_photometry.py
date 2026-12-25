"""Light of VY Octantis, of its neighbour 8.6 arcsec away and of up to eleven comparison stars in public ATLAS images -> atlas.csv.
Needs numpy, scipy, astropy, pandas.   usage: python3 atlas_photometry.py FOLDER_WITH_CUTOUTS gaia_dr3.tsv out.csv
  cutouts: https://catch-api.astro.umd.edu/fixed?ra=286.53803&dec=-75.71479&sources=atlas_rio_hurtado (and atlas_sutherland): field cutout_url
           with size=0.12deg, saved as SITE_MJDSTART_FILTER.fits (rio or sut); first and last image of every night, limiting magnitude 17 or fainter
  gaia:    VizieR I/355/gaiadr3, 4 arcmin around the star, G < 20, columns _r Source RA_ICRS DE_ICRS Gmag RPmag BPmag
In each image eight bright stars give the shape of a star (Moffat, elliptical) and the shift of the frame; then every star is fitted together
with its Gaia neighbours and the sky. Comparison stars on the same image set the brightness scale, separately for each site and filter."""
import csv, glob, logging, os, sys, warnings
import numpy as np, pandas as pd
warnings.filterwarnings('ignore'); logging.disable(50)
from astropy.io import fits
from astropy.wcs import WCS
from scipy.optimize import least_squares
RA, DEC = 286.53803608, -75.71479482; G = []
for l in open(sys.argv[2]):
    q = l.rstrip('\n').split('\t')
    try: G.append((float(q[2]), float(q[3]), float(q[4]), q[1]))
    except (ValueError, IndexError): pass
ra, de, mg = [np.array([g[k] for g in G]) for k in range(3)]; ID = [g[3] for g in G]; cd = np.cos(np.radians(DEC)); ME, NB = ID.index('6365825742440241024'), ID.index('6365825742440241920')
iso = [min([1e9] + [np.hypot((ra[i] - ra[j]) * cd, de[i] - de[j]) * 3600 for j in range(len(ra)) if j != i and mg[j] < mg[i] + 3]) for i in range(len(ra))]
COMP = [i for i in range(len(ra)) if i != ME and 12.7 < mg[i] < 15.75 and iso[i] > 16]; shape = lambda dx, dy, p: (1 + np.maximum(p[0] * dx * dx + p[1] * dy * dy + 2 * p[2] * dx * dy, 0)) ** -p[3]
def helio(t):
    n = np.asarray(t, float) - 51544.5; g = np.radians(357.528 + .9856003 * n); lam = np.radians(280.460 + .9856474 * n + 1.915 * np.sin(g) + .020 * np.sin(2 * g)); R = 1.00014 - .01671 * np.cos(g) - .00014 * np.cos(2 * g); e, a, d = np.radians([23.439, RA, DEC])
    return t - R * (np.cos(lam) * np.cos(d) * np.cos(a) + np.sin(lam) * np.cos(e) * np.cos(d) * np.sin(a) + np.sin(lam) * np.sin(e) * np.sin(d)) * 499.005 / 86400
def measure(f):
    h = fits.open(f)[0]; D = h.data.astype(float); n, m = D.shape; X, Y = WCS(h.header).all_world2pix(ra, de, 0); sky = np.median(D); rms = 1.4826 * np.median(abs(D - sky)); C = [i for i in COMP if 9 < X[i] < m - 9 and 9 < Y[i] < n - 9]; B = {}
    if not (8 < X[ME] < m - 8 and 8 < Y[ME] < n - 8) or len(C) < 4: return []
    for i in C + [ME]:
        cx, cy = int(round(X[i])), int(round(Y[i])); s = (slice(max(0, cy - 8), cy + 9), slice(max(0, cx - 8), cx + 9)); yy, xx = np.mgrid[s]; Z = D[s]; up = np.clip(Z - sky, 0, None)
        B[i] = xx, yy, Z, np.sqrt(rms ** 2 + up / 1.9 + (.01 * up) ** 2), [j for j in range(len(ra)) if j != i and abs(X[j] - X[i]) < 11 and abs(Y[j] - Y[i]) < 11 and mg[j] < min(19, mg[i] + 4)]
    def lin(i, p, full=False):
        xx, yy, Z, v, near = B[i]; A = np.array([shape(xx - X[j] - p[4], yy - Y[j] - p[5], p).ravel() for j in [i] + near] + [np.ones(Z.size)]).T / v.ravel()[:, None]; z = Z.ravel() / v.ravel(); c = np.linalg.lstsq(A, z, rcond=None)[0]; return (c, np.linalg.pinv(A.T @ A)) if full else z - A @ c
    use = [i for i in sorted(C, key=lambda i: mg[i])[:8] if B[i][2].max() < 50000]
    if len(use) < 3: return []
    p = least_squares(lambda p: np.clip(np.concatenate([lin(i, p) for i in use]), -8, 8), [.25, .25, 0, 3., 0, 0], bounds=([.01, .01, -1, 1.5, -1.6, -1.6], [3, 3, 1, 8, 1.6, 1.6]), max_nfev=30).x; det = p[0] * p[1] - p[2] ** 2
    if det <= 0: return []
    area = np.pi / (p[3] - 1) / np.sqrt(det); fw = 2 * np.sqrt((2 ** (1 / p[3]) - 1) / np.sqrt(det)) * 1.86; s, t, fl = os.path.basename(f)[:-5].split('_'); o = []
    for i in [ME] + C: c, V = lin(i, p, True); o.append(dict(img=os.path.basename(f), g=s + fl, site={'rio': 'Chile', 'sut': 'South Africa'}[s], f=fl, t=float(t) + 15 / 86400, fw=fw, star=i, F=c[0] * area, e=V[0, 0] ** .5 * area, pk=B[i][2].max(), nb=c[1 + B[i][4].index(NB)] * area if i == ME else 0))
    return o
d = pd.DataFrame([r for f in sorted(glob.glob(os.path.join(sys.argv[1], '*.fits'))) for r in measure(f)]); S = d[d.star == ME].set_index('img'); C = d[(d.star != ME) & (d.F > 0) & (d.pk < 45000)].assign(m=lambda x: -2.5 * np.log10(x.F)); O = []
for g, c in C.groupby('g'):
    P = c.pivot_table(index='img', columns='star', values='m'); P = P.loc[:, P.notna().mean() > .6]; M = P.median()
    for _ in range(12): z = P.sub(M).median(axis=1); M = P.sub(z, axis=0).median()
    r = P.sub(z, axis=0) - M; k = [x for x in P if 1.4826 * r[x].abs().median() < .05]; z = P[k].sub(M[k]).median(axis=1); r = P[k].sub(z, axis=0) - M[k]; s = S[S.g == g]; s = s[s.F > 0].copy(); s['n'] = P[k].notna().sum(axis=1).reindex(s.index); s['sd'] = (1.4826 * r.abs().median(axis=1)).reindex(s.index)
    s['m'] = -2.5 * np.log10(s.F) - z.reindex(s.index); s['mn'] = -2.5 * np.log10(s.nb.clip(lower=1)) - z.reindex(s.index); s['err'] = np.hypot(1.0857 * s.e / s.F, s.sd / np.sqrt(s.n)); s = s[(s.n >= 3) & (s.sd < .05) & (s.fw < 9)].copy(); s['m'] -= s.m.median(); s['mn'] -= s.mn.median(); O.append(s)
O = pd.concat(O); O['h'] = helio(O.t.values); O = O.sort_values('h')
with open(sys.argv[3], 'w', newline='') as q:
    w = csv.writer(q); w.writerow('site,mjd_sun,year,filter,mag,err,neighbour_mag,comparison_stars,fwhm_arcsec'.split(','))
    for r in O.itertuples(): w.writerow([r.site, '%.5f' % r.h, '%.2f' % (2000 + (r.h - 51544.5) / 365.25), r.f, '%.4f' % r.m, '%.4f' % r.err, '%.4f' % r.mn, int(r.n), '%.1f' % r.fw])
print(len(O), 'images')
