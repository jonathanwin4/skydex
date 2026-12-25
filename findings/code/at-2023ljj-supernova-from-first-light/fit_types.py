"""Which type of supernova has this light curve? Usage: python3 fit_types.py WORKDIR   (needs numpy, astropy; first run downloads about 70 MB)
Public spectral templates (sncosmo library) are redshifted, dimmed by the dust of our Galaxy and turned into TESS and ATLAS light curves:
normal Type Ia (Hsiao et al. 2007), 1991T-like and 1991bg-like (Nugent), and 66 core-collapse supernovae (Vincenzi et al. 2019).
Only the shape counts: each band has its own free brightness, plus time shift, stretch 0.5 to 1.5, and 5 % added to every error.
Writes template_fits.csv and template_curves.csv next to the tables."""
import csv, gzip, os, re, sys, urllib.request
import numpy as np
from astropy.io import fits

W, D, Z = sys.argv[1], os.path.dirname(os.path.abspath(__file__)), .018596
LIB = 'https://sncosmo.github.io/data/models/'


def get(u):
    b = urllib.request.urlopen(urllib.request.Request(u, headers={'Accept-Encoding': 'gzip', 'User-Agent': 'light-curve-script/1.0'}), timeout=120).read(); return gzip.decompress(b) if b[:2] == b'\x1f\x8b' else b


def dust(l):                                                              # Cardelli et al. 1989, optical and near infrared, Rv = 3.1
    x = 1e4 / l; y = x - 1.82
    a = np.where(x < 1.1, .574 * x ** 1.61, 1 + .17699 * y - .50447 * y ** 2 - .02427 * y ** 3 + .72085 * y ** 4 + .01979 * y ** 5 - .77530 * y ** 6 + .32999 * y ** 7)
    b = np.where(x < 1.1, -.527 * x ** 1.61, 1.41338 * y + 2.28305 * y ** 2 + 1.07233 * y ** 3 - 5.38434 * y ** 4 - .62251 * y ** 5 + 5.30260 * y ** 6 - 2.09002 * y ** 7)
    return a * 3.1 + b


def templates():
    f = os.path.join(W, 'syn.npz')
    if not os.path.exists(f):
        band = [np.array(get('https://svo2.cab.inta-csic.es/theory/fps/getdata.php?format=ascii&id=' + n).decode().split(), float).reshape(-1, 2) for n in ('TESS/TESS.Red', 'Misc/Atlas.orange', 'Misc/Atlas.cyan')]; R = {}

        def add(n, ph, wl, F):
            wo = wl * (1 + Z); m = (wo > 3400) & (wo < 12000); e = np.ones_like(wo); e[m] = 10 ** (-.4 * .2198 * dust(wo[m]))
            R[n] = np.vstack([ph] + [(np.clip(F, 0, None) * e * np.interp(wo, q[:, 0], q[:, 1], left=0, right=0) * wo * np.gradient(wo)).sum(1) for q in band])

        def text(b): a = np.array(' '.join(l for l in b.decode().split('\n') if l[:1] != '#').split(), float).reshape(-1, 3); p, w = np.unique(a[:, 0]), np.unique(a[:, 1]); return p, w, a[:, 2].reshape(len(p), len(w))
        h = fits.HDUList.fromstring(get(LIB + 'hsiao/Hsiao_SED_V3.fits'))[0]; H = h.header; add('Ia Hsiao', H['CRVAL2'] + H['CDELT2'] * np.arange(h.data.shape[0]), H['CRVAL1'] + H['CDELT1'] * np.arange(h.data.shape[1]), h.data.astype(float))
        for n, u in (('Ia-91T Nugent', 'sn91t'), ('Ia-91bg Nugent', 'sn91bg')): add(n, *text(get(f'https://c3.lbl.gov/nugent/templates/{u}_flux.v1.1.dat.gz')))
        src = get('https://raw.githubusercontent.com/sncosmo/sncosmo/master/sncosmo/builtins.py').decode()
        for ty, u in re.findall(r"\('v19-\S+-corr', '1.0', '([^']+)', '(V19_\S+_HostExtCorr.SED)'\)", src): add(ty + ' ' + u.split('_')[1], *text(get(LIB + 'vincenzi/' + u)))
        np.savez(f, **R)
    z = np.load(f); return {k: z[k] for k in z.files}


def table(n): return list(csv.DictReader(open(os.path.join(D, n))))
def daily(n, col, t0, t1, keep=lambda r: True):
    v = np.array([[float(r['btjd']), float(r[col]), float(r['err_e_s'])] for r in table(n) if keep(r)]); return [v[(v[:, 0] >= a) & (v[:, 0] < a + 1)].mean(0) for a in np.arange(t0, t1) if ((v[:, 0] >= a) & (v[:, 0] < a + 1)).any()]


P = [('T', *x) for x in daily('tess_halfday.csv', 'flux_e_s', 3098, 3127)] + [('T7', *x) for x in daily('tess_sector67.csv', 'flux_joined_e_s', 3126, 3151, lambda r: float(r['sky_above_quiet_e_s_px']) < 30)]
P += [(r['filter'], float(r['mjd_utc']) - 56999.5, float(r['flux_uJy']), float(r['err_uJy'])) for r in table('atlas_nights.csv') if 60090 < float(r['mjd_utc']) < 60185 and float(r['err_uJy']) < 60]
B = np.array([p[0] for p in P]); T, F, E = np.array([p[1:] for p in P]).T


def fit(ph, Y, use):
    best = (1e99, 0, 0, None)
    for s in np.arange(.5, 1.501, .05):
        for t0 in np.arange(3114, 3132, .5):
            x = (T - t0) / (1 + Z) / s; c, co_ = 0, []
            for y, name in zip(Y, (('T', 'T7'), ('o',), ('c',))):
                q = np.isin(B, name) & use
                if not q.any(): continue
                m = np.interp(x[q], ph, y, left=0, right=np.nan); g = np.isfinite(m)
                if g.sum() < q.sum() * .7 or np.nanmax(m) <= 0: c = 1e99; break
                f = F[q][g]; w = 1 / np.hypot(E[q][g], .05 * f.clip(0)); s7 = (B[q][g] == 'T7').astype(float); A, b = m[g][:, None] * w[:, None], f * w
                if s7.any(): A = np.vstack([np.c_[A, s7 * w], [0, .2]]); b = np.append(b, 0)            # zero level of sector 67 free, 5 e-/s either way
                k = np.linalg.lstsq(A, b, rcond=None)[0]; c += ((b - A @ k) ** 2).sum() + 4 * (~g).sum(); co_.append(k)
            if c < best[0]: best = (c, t0, s, co_)
    return best


sets = [np.ones(len(T), bool), ~((B == 'T7') & (T > 3139)), T < 3137]; R = templates(); out = []; curves = None
for n, a in R.items():
    Y = a[1:] / np.nanmax(a[1:], 1)[:, None]; ph = a[0] - a[0][np.argmax(Y[0])]; r = [fit(ph, Y, u) for u in sets]; out.append([n] + [x for q in r for x in (f'{q[0]:.0f}', f'{q[1]:.1f}', f'{q[2]:.2f}')])
    if n == 'Ia Hsiao': curves = (ph, Y, r[0])
out.sort(key=lambda o: float(o[1]))
with open(os.path.join(D, 'template_fits.csv'), 'w') as o:
    w = csv.writer(o, lineterminator='\n'); w.writerow(['template'] + [f'{a}_{b}' for b in ('all_%d_points' % sets[0].sum(), 'without_level_part_%d_points' % sets[1].sum(), 'before_btjd_3137_%d_points' % sets[2].sum()) for a in ('chi2', 'peak_btjd', 'stretch')]); w.writerows(out)
ph, Y, (c, t0, s, k) = curves; t = np.arange(3098, 3190, 1.); m = [np.interp((t - t0) / (1 + Z) / s, ph, y, left=0) for y in Y]
with open(os.path.join(D, 'template_curves.csv'), 'w') as o:
    w = csv.writer(o, lineterminator='\n'); w.writerow(['btjd', 'normal_Ia_TESS_e_s', 'normal_Ia_ATLAS_o_uJy', 'normal_Ia_ATLAS_c_uJy']); w.writerows([[f'{a:.0f}', f'{m[0][i] * k[0][0]:.2f}', f'{m[1][i] * k[1][0]:.1f}', f'{m[2][i] * k[2][0]:.1f}'] for i, a in enumerate(t)])
print('sector 67 zero level moved by', np.round(k[0][1], 1)); [print(*o) for o in out[:8]]
