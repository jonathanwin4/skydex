"""Fits the star's clock and its swing from harvard.csv, harvard_v402cyg.csv, tess.csv, tess_v402cyg.csv and gaia_values.csv.
Writes beat_times.csv, beat_lengths.csv and swings.csv (needs numpy, pandas; about a minute).
Clock: beats since T0 = (t-T0)/P0 - D (t-T0)^2 / (2 P0^2), T0 = JD 2448000.0 (April 1990), P0 = length of a beat at T0, D = its growth in days per day."""
import numpy as np, pandas as pd
T0 = 48000.; Y = 3.15576e7; yr = lambda t: 2000 + (np.asarray(t) - 51544.5) / 365.25; rng = np.random.default_rng(5)
CUTS = [1932, 1934, 1936, 1938, 1940, 1943, 1945, 1946, 1948, 1952, 1956, 1970, 1976, 1981, 1985, 1990]
LAG, ELAG = .02, .015      # red light peaks later than blue: Gaia DR4 has RP 0.017 beats after BP for this star, and plates are bluer than BP
ETESS = .004               # beats: scatter of the seven sectors about a smooth clock
beats = lambda t, P, D: (t - T0) / P - .5 * D * (t - T0) ** 2 / P ** 2
wrap = lambda x: (x + .5) % 1 - .5
def pl(d, ph):             # plates: a level for every plate series and one sine wave, weighted; swing, its error, place of the brightest moment, its error
    w = 1 / d.err.values; X = np.c_[pd.get_dummies(d.series).values.astype(float), np.cos(2 * np.pi * ph), np.sin(2 * np.pi * ph)]; c = np.linalg.lstsq(X * w[:, None], d.dmag.values * w, rcond=None)[0]; r = (d.dmag.values - X @ c) * w
    a, b = c[-2:]; A = np.hypot(a, b); q = (r ** 2).sum(); e = np.sqrt(2 / (w ** 2).sum()) * max(1, np.sqrt(q / (len(d) - X.shape[1]))); return 2 * A, 2 * e, np.arctan2(-b, -a) / 2 / np.pi, e / A / 2 / np.pi, q
def tess(d, P, col, nh):   # one sector: level and slope between gaps, nh overtones; swing of the main wave and its brightest moment
    t, y = d.bjd.values, d[col].values; cut = np.r_[0, np.where(np.diff(t) > .5)[0] + 1, len(t)]; B = []
    for a, b in zip(cut, cut[1:]):
        if b - a >= 30: q = np.zeros(len(t)); q[a:b] = 1; B += [q, q * (t - t[a:b].mean()) / 10]
    B = np.array(B).T; ok = B.any(1); t0 = t[ok].mean(); x = 2 * np.pi * (t - t0) / P; X = np.c_[B, np.array([h(j * x) for j in range(1, nh + 1) for h in (np.cos, np.sin)]).T]; k = ok
    for _ in range(6): c = np.linalg.lstsq(X[k], y[k], rcond=None)[0]; r = y - X @ c; k = ok & (abs(r) < 4 * 1.4826 * np.median(abs(r[k])))
    a, b = c[B.shape[1]:B.shape[1] + 2]; return 2 * np.hypot(a, b), t0 + P * (np.arctan2(-b, -a) / 2 / np.pi % 1)
def pick(d, a, b, n=6): d = d[(d.year >= a) & (d.year < b)]; return d.groupby('series').filter(lambda g: len(g) >= n)
h = pd.read_csv('harvard.csv'); v = pd.read_csv('harvard_v402cyg.csv'); s = pd.read_csv('tess.csv'); s2 = pd.read_csv('tess_v402cyg.csv'); g4 = pd.read_csv('gaia_values.csv', index_col=0); TT = []
for q in sorted(s.sector.unique()):
    d = s[s.sector == q]; a = [tess(d, 2.51664, c, 3) for c in ('dmag_r15', 'dmag_r20', 'dmag_r25')]; TT.append((q, a[1][1], np.mean([z[0] for z in a]), max(np.std([z[0] for z in a]), .0006), tess(s2[s2.sector == q], 4.3649, 'dmag_r20', 8)[0]))
TT = pd.DataFrame(TT, columns='sector bjd swing err v402'.split()); tt = TT.bjd.values
# 1. the clock: parabola through the beat times of 15 slices of plates and 7 sectors
def parab(x, y, e, isT, lag=True):
    X = np.array([np.ones(len(x)), x, x ** 2] + ([isT.astype(float)] if lag else [])).T / e[:, None]; z = y / e
    if lag: X = np.r_[X, [[0, 0, 0, 1 / ELAG]]]; z = np.r_[z, LAG / ELAG]
    C = np.linalg.inv(X.T @ X); c = C @ X.T @ z; return c, C, ((z - X @ c) ** 2).sum(), len(z) - X.shape[1]
P0, D = 2.5155, 1e-7
for _ in range(5):
    L = []
    for a, b in zip(CUTS, CUTS[1:]): d = pick(h, a, b); z = pl(d, beats(d.bjd.values, P0, D)); L.append(('Harvard %d-%d' % (a, b), d.bjd.mean(), len(d), z[2], np.hypot(z[3], .01), z[0], z[1]))
    L += [('TESS sector %d' % q, t, 0, beats(t, P0, D), ETESS, a, ea) for q, t, a, ea, _ in TT.values]
    T = pd.DataFrame(L, columns='source bjd plates late err swing swing_err'.split()); isT = T.source.str.startswith('TESS').values; e = T.err.values
    c0 = np.angle(np.sum(np.exp(2j * np.pi * T.late[~isT]) / e[~isT] ** 2)) / 2 / np.pi; late = wrap(T.late.values - c0); x = (T.bjd.values - T0) / 1e4; c, C, chi, dof = parab(x, late, e, isT); U = (P0, D, c0)
    P1 = 1 / (1 / P0 - c[1] / 1e4); D = 2 * P1 ** 2 * (D / 2 / P0 ** 2 + c[2] / 1e8); P0 = P1
P0, D, c0 = U; eP, eD = np.sqrt(C[1, 1]) / 1e4 * P0 ** 2, np.sqrt(C[2, 2]) / 1e8 * 2 * P0 ** 2; at = lambda t: P0 + D * (t - T0); t35, t22 = 27799.5, 59580.
print('clock: beat %.6f +- %.6f d in April 1990, growth %.3f +- %.3f s a year; chi2 %.1f for %d degrees of freedom; TESS %.3f beats after the plates' % (P0, eP, D * Y, eD * Y, chi, dof, c[3]))
print('beat in January 1935 %.5f d, in January 2022 %.5f d: %.0f s longer; behind a steady clock of 1935 by October 2024: %.1f d' % (at(t35), at(t22), (at(t22) - at(t35)) * 86400, .5 * D * (60600 - t35) ** 2 / at(t35)))
print('if an orbit faked it, the star would have to gain %.1f km/s every year' % (299792.458 * D / P0 * 365.25))
T['late'] = late; T['year'] = yr(T.bjd)
for f in ('dr4', 'dr3'): t = float(g4.loc['brightest moment in G (epoch_g)', 'gaia_' + f]); print('Gaia %s: brightest moment %.3f beats after the plates\' clock' % (f, wrap(beats(t, P0, D) - c0)))
T.round(dict(year=2, bjd=4, late=4, err=4, swing=4, swing_err=4))[['source', 'year', 'bjd', 'plates', 'late', 'err', 'swing', 'swing_err']].to_csv('beat_times.csv', index=False)
# 2. each telescope alone
cp, Cp, chp, dp = parab(x[~isT], late[~isT], e[~isT], isT[~isT], False); g = np.array([0, 1, 2 * (t22 - T0) / 1e4]) / 1e4 * P0 ** 2; Dp = D + 2 * cp[2] / 1e8 * P0 ** 2
print('plates alone: growth %.2f +- %.2f s a year, chi2 %.1f (%d); beat expected in January 2022: %.5f +- %.5f d' % (Dp * Y, 2 * np.sqrt(Cp[2, 2]) / 1e8 * P0 ** 2 * Y, chp, dp, at(t22) + g @ cp, np.sqrt(g @ Cp @ g)))
n = np.round((tt - tt[0]) / 2.51664); n -= n.mean(); B = []
for deg in (1, 2):
    p, V = np.polyfit(n, tt, deg, cov=True); r = tt - np.polyval(p, n); print('TESS alone, %s: beat %.6f +- %.6f d%s, scatter %.0f min' % (('steady', 'growing')[deg - 1], p[-2], V[-2, -2] ** .5, '' if deg == 1 else ', growth %.1f +- %.1f s a year' % (2 * p[0] / p[-2] * Y, 2 * V[0, 0] ** .5 / p[-2] * Y), 1440 * np.sqrt((r ** 2).sum() / (6 - deg)))); B.append((p[-2], V[-2, -2] ** .5))
def free(d):               # steady beat of one stretch of plates: smallest chi2, error where chi2 grows by 1
    P = np.arange(2.5085, 2.5195, 2e-5); q = np.array([pl(d, (d.bjd.values - T0) / p)[4] for p in P]); i = q.argmin(); u = P[q < q[i] + q[i] / len(d)]; u = u[abs(u - P[i]) < .0015]; return P[i], max((u.max() - u.min()) / 2, 2e-5)
O = []
for a, b in ((1932, 1943), (1943, 1956), (1956, 1990)): d = pick(h, a, b); p, ep = free(d); m = np.average(d.bjd, weights=1 / d.err ** 2); O.append(('Harvard plates %d-%d' % (a, b), yr(m), p, ep, at(m)))
O.append(('Gaia DR4, its table', yr(57975.378), 2.5164699, .0000254, at(57975.378))); O.append(('TESS 2019-2024', yr(tt.mean()), B[0][0], .00001, at(tt.mean()))); O = pd.DataFrame(O, columns='source year beat err clock'.split()); O.round(dict(year=1, beat=6, err=6, clock=6)).to_csv('beat_lengths.csv', index=False); print(O.round(5).to_string())
# 3. is the count of beats unique? every length and growth, from the single plates and the seven sectors
d = h[h.year >= 1932]; t, w = d.bjd.values - T0, 1 / d.err.values ** 2; m = d.dmag.values - np.average(d.dmag, weights=w); W = w.sum(); R = []; u = tt - T0
def drop(P, G):
    P = P[:, None]; ph = 2 * np.pi * (t / P - .5 * G * t * t / P ** 2); c, q = np.cos(ph), np.sin(ph); c -= ((c * w).sum(1) / W)[:, None]; q -= ((q * w).sum(1) / W)[:, None]; yc, ys = c @ (w * m), q @ (w * m); cc, ss, cs = (c * c) @ w, (q * q) @ w, (c * q) @ w; de = cc * ss - cs ** 2; a, b = (yc * ss - ys * cs) / de, (ys * cc - yc * cs) / de; return yc * a + ys * b, a, b
for G in np.arange(-1.0e-7, 3.0e-7, 1.0e-9):
    for Ps in np.array_split(np.arange(2.5138, 2.5172, 2.5e-6), 7):
        q, a, b = drop(Ps, G); P = Ps[:, None]; r = u / P - .5 * G * u * u / P ** 2 - (np.arctan2(-b, -a) / 2 / np.pi)[:, None]; off = np.angle(np.exp(2j * np.pi * r).mean(1)) / 2 / np.pi; R.append(np.c_[Ps, np.full(len(Ps), G), q, (wrap(r - off[:, None]) ** 2).sum(1) / ETESS ** 2, off, np.sqrt(2 / W) / np.hypot(a, b) / 2 / np.pi])
R = np.vstack(R); X2 = R[:, 2].max() - R[:, 2] + R[:, 3] + (R[:, 4] - LAG) ** 2 / (ELAG ** 2 + R[:, 5] ** 2); i = X2.argmin(); N = u.mean() / R[:, 0] - .5 * R[:, 1] * u.mean() ** 2 / R[:, 0] ** 2 + 15000 / R[:, 0] + .5 * R[:, 1] * 15000 ** 2 / R[:, 0] ** 2; q = np.round(N - N[i])
print('single plates and TESS: beat %.6f d, growth %.2f s a year; next best counts of beats, extra chi2:' % (R[i, 0], R[i, 1] * Y), sorted((int(X2[q == z].min() - X2[i]), int(z)) for z in set(q))[1:4], '; steady beat, extra chi2 %d' % (X2[abs(R[:, 1]) < 1e-12].min() - X2[i]))
k = np.arange(2.5105, 2.5205, 5e-6); print('plates alone: extra chi2 of the best steady beat %d' % (R[:, 2].max() - max(drop(z, 0.)[0].max() for z in np.array_split(k, 10))))
# 4. swing, on the clock; V402 Cygni on the same plate series, with its own steady beat
def era(d, ph, B=300): a = pl(d, ph); i = [rng.integers(0, len(d), len(d)) for _ in range(B)]; return a[0], np.std([pl(d.iloc[j], ph[j])[0] for j in i])
def own(d, P, r): f = np.arange(1 / P / (1 + r), 1 / P / (1 - r), .1 / np.ptp(d.bjd)); return f[np.argmax([pl(d, (d.bjd.values - T0) * z)[0] for z in f])]
O = []
for a, b, one in ((1889, 1905, 0), (1905, 1920, 0), (1920, 1932, 0), (1889, 1932, 0), (1932, 1943, 0), (1943, 1956, 0), (1956, 1970, 0), (1970, 1990, 0), (1956, 1990, 0), (1932, 1990, 0), (1899, 1932, 'ac'), (1932, 1953, 'ac')):
    d = pick(h, a, b); d = d[d.series == one] if one else d; z = era(d, beats(d.bjd.values, P0, D)); k = pick(v[v.series.isin(d.series.unique())], a, b); y = era(k, (k.bjd.values - T0) * own(k, 4.3649, .001)); O.append(('Harvard plates, blue light' + (', series ac alone' if one else ''), a, b, len(d), *z, len(k), *y))
O += [('TESS sector %d, red light' % q, round(float(yr(z)), 2), round(float(yr(z)), 2), 0, a, ea, 0, vv, .004) for q, z, a, ea, vv in TT.values]
O = pd.DataFrame(O, columns='source first last plates swing err v402cyg_plates v402cyg_swing v402cyg_err'.split()); O.round(4).to_csv('swings.csv', index=False); print(O.round(3).to_string())
print('TESS 2022-24 against 2019: %.3f; V402 Cyg %.3f' % (TT.swing[3:].mean() / TT.swing[:2].mean(), TT.v402[3:].mean() / TT.v402[:2].mean()))
# 5. before 1932: would a swing of 0.19 mag have been seen, whatever the beat? the same plates, shuffled, with a planted wave
d = h[h.year < 1932]; P = np.arange(2.508, 2.520, 6e-5)
def top(y): e = d.assign(dmag=y); return max(pl(e, (d.bjd.values - T0) / p)[0] for p in P)
z0 = top(d.dmag.values); a = [top(rng.permutation(d.dmag.values)) for _ in range(20)]; b = [top(rng.permutation(d.dmag.values) + .095 * np.cos(2 * np.pi * (d.bjd.values / 2.5134 + rng.random()))) for _ in range(20)]
print('plates before 1932: largest swing at any beat from 2.508 to 2.520 d %.3f mag; shuffled %.3f +- %.3f; with a planted 0.19: %.3f +- %.3f, never below %.3f' % (z0, np.mean(a), np.std(a), np.mean(b), np.std(b), min(b)))
