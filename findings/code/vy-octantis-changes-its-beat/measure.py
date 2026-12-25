"""Strength of the two beats of VY Octantis in every light curve, with errors.  Needs numpy.   python3 measure.py  -> swings.csv
Each light curve is fitted at once with: a level for every field, filter or half-orbit, the fast beat (0.341871 d), the slow beat
(0.460715 d today; on the Harvard plates both periods are searched, 0.4604-0.4616 and 0.3415-0.3422 d), their overtones and, where the data are good enough, their mixed waves.
Swing = full height of a beat's main wave (twice its amplitude). Errors: whole nights (TESS: whole days) drawn anew 300 times."""
import csv, os
import numpy as np
H = os.path.dirname(os.path.abspath(__file__)); FAST, SLOW = 1 / .341871, 1 / .460715
FULL = [(1, 0), (0, 1), (2, 0), (3, 0), (0, 2), (0, 3), (1, 1), (1, -1), (2, 1), (1, 2), (2, -1), (2, 2)]
rd = lambda n: list(csv.DictReader(open(os.path.join(H, n))))
def base(t, g, half=False):
    if not half: return np.array([(g == x).astype(float) for x in np.unique(g)]).T
    cut = np.r_[0, np.where(np.diff(t) > .5)[0] + 1, len(t)]; X = []
    for a, b in zip(cut[:-1], cut[1:]):
        x = (t[a:b] - t[a:b].mean()) / max(np.ptp(t[a:b]) / 2, .01)
        for k in range(4 if np.ptp(t[a:b]) > 2 else 2): c = np.zeros(len(t)); c[a:b] = x ** k; X.append(c)
    return np.array(X).T
def fit(t, y, G, waves, ff=FAST, fs=SLOW, floor=.03):
    A = np.concatenate([G] + [np.c_[np.cos(2 * np.pi * (u * ff + v * fs) * (t - 57000)), np.sin(2 * np.pi * (u * ff + v * fs) * (t - 57000))] for u, v in waves], 1)
    w = np.ones(len(y), bool)
    for _ in range(4):
        p = np.linalg.lstsq(A[w], y[w], rcond=None)[0]; r = y - A @ p; s = 1.4826 * np.median(abs(r[w])); w = abs(r) < max(4 * s, floor)
    q = p[G.shape[1]:]; return {k: 2 * np.hypot(q[2 * i], q[2 * i + 1]) for i, k in enumerate(waves)}, r, s, q
OUT = []
def report(tel, light, t, y, g, waves, fs=SLOW, half=False, floor=.03, unit='mag', window=False, n=300):
    rng = np.random.default_rng(7); year = 2000 + (t.mean() - 51544.5) / 365.25; ff = FAST
    def one(ix):
        G = base(t[ix], g[ix], half); G = G[:, abs(G).sum(0) > 0]
        if not window: return fit(t[ix], y[ix], G, waves, ff, fs, floor)[0]
        c = lambda f, v: np.sum(np.minimum(abs(fit(t[ix], y[ix], G, waves, f, v, floor)[1]), .9) ** 2)     # best slow period, then best fast one
        v = min(VS, key=lambda v: c(ff, v)); f = min(VF, key=lambda f: c(f, v)); o = fit(t[ix], y[ix], G, waves, f, v, floor)[0]; PER.append((1 / v, 1 / f)); return o
    PER = []; step = .25 / np.ptp(t); VS, VF = np.arange(1 / .4616, 1 / .4604, step), np.arange(1 / .3422, 1 / .3415, step)
    a = one(np.arange(len(t))); N = np.floor(t); U = np.unique(N); where = {u: np.where(N == u)[0] for u in U}; B = []
    for _ in range(n if not window else 60):
        d = np.sort(rng.choice(U, len(U))) ; ix = np.concatenate([where[u] for u in d]); b = one(ix); B.append((b[0, 1], b[1, 0], b[0, 1] / b[1, 0]))
    B = np.array(B); e = B.std(0); row = dict(telescope=tel, light=light, year=round(year, 2), first=round(2000 + (t.min() - 51544.5) / 365.25, 1), last=round(2000 + (t.max() - 51544.5) / 365.25, 1), points=len(t), nights=len(U), slow=round(a[0, 1], 3), slow_err=round(e[0], 3), fast=round(a[1, 0], 3), fast_err=round(e[1], 3), fast_95=round(np.percentile(B[:, 1], 95), 3), ratio=round(a[0, 1] / a[1, 0], 3), ratio_err=round(e[2], 3), ratio_low95=round(np.percentile(B[:, 2], 5), 3), ratio_high95=round(np.percentile(B[:, 2], 95), 3), sum_wave=round(a.get((1, 1), 0), 3), difference_wave=round(a.get((1, -1), 0), 3), unit=unit, slow_period=round(PER[0][0], 5) if window else '')
    OUT.append(row); print(' '.join(f'{v}' for v in row.values()), flush=True); return a
if __name__ == '__main__':
    d = rd('harvard.csv'); t = np.array([float(r['mjd_sun']) for r in d]); yr = np.array([float(r['year']) for r in d]); s = np.array([r['series'] for r in d]); m = np.array([float(r['mag_corrected']) for r in d])
    HW = [(0, 1), (0, 2), (0, 3), (1, 0)]
    for a, b in ((1889, 1920), (1920, 1935), (1935, 1942.3), (1942.3, 1954.5), (1970, 1981), (1981, 1992)):
        k = (yr >= a) & (yr < b); report('Harvard plates', 'blue', t[k], m[k], s[k], HW if k.sum() > 40 else [(0, 1), (0, 2), (1, 0)], floor=.5, window=True)
    d = rd('asas3_catalina.csv'); t = np.array([float(r['mjd_sun']) for r in d]); m = np.array([float(r['mag']) for r in d]); g = np.array([r['telescope'] + r['field'] for r in d]); L = np.array([r['telescope'] for r in d]); W3 = [(1, 0), (0, 1), (2, 0)]
    for x in ('ASAS-3', 'Catalina'): report(x, 'visible', t[L == x], m[L == x], g[L == x], W3)
    report('ASAS-3 and Catalina', 'visible', t, m, g, W3)
    d = rd('gaia_dr3.csv'); t = np.array([float(r['mjd_sun']) for r in d]); m = np.array([float(r['G']) for r in d]); report('Gaia', 'G', t, m, np.zeros(len(t)), W3 + [(1, 1)])
    d = rd('atlas.csv'); t = np.array([float(r['mjd_sun']) for r in d]); m = np.array([float(r['mag']) for r in d]); g = np.array([r['site'] + r['filter'] for r in d]); f = np.array([r['filter'] for r in d]); yr = np.array([float(r['year']) for r in d]); AW = [(1, 0), (0, 1), (2, 0), (0, 2), (1, 1), (1, -1)]
    for y in range(2022, 2027): k = (yr >= y) & (yr < y + 1) & (f == 'o'); report('ATLAS', 'orange', t[k], m[k], g[k], AW)
    d = rd('tess.csv'); s = np.array([int(r['sector']) for r in d]); t = np.array([float(r['mjd_sun']) for r in d]); m = np.array([float(r['light_percent']) for r in d])
    for x in (13, 66, 67, 93, 94, 100, 101, 102, 103): k = s == x; report(f'TESS sector {x}', 'red', t[k], m[k], np.zeros(k.sum()), FULL, half=True, floor=1., unit='per cent')
    with open(os.path.join(H, 'swings.csv'), 'w', newline='') as fo: w = csv.DictWriter(fo, OUT[0].keys()); w.writeheader(); w.writerows(OUT)
    # growth per year of the ratio slow/fast since 2019: straight line, TESS sectors with 0.02 scatter between neighbouring sectors
    P = [(r['year'], r['ratio'], max(r['ratio_err'], .02)) for r in OUT if r['telescope'].startswith(('TESS', 'ATLAS'))]
    for lab, q in (('TESS', P[5:]), ('ATLAS', P[:5]), ('both', P)): x, y, e = np.array(q).T; c, V = np.polyfit(x - 2024, y, 1, w=1 / e, cov='unscaled'); print(lab, 'growth of the ratio per year %.3f +- %.3f' % (c[0], V[0, 0] ** .5), 'value 1 in year %.1f' % (2024 + (1 - c[1]) / c[0]))
