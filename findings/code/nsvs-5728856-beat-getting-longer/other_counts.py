"""Could the star have made one beat more or less than we count? Tries every beat length and growth, also a growth that itself changes, on the single plates since 1932 and the seven TESS sectors.
Usage: python3 other_counts.py   (needs numpy, pandas; reads harvard.csv, harvard_v402cyg.csv and beat_times.csv beside it, writes nothing, about 10 seconds)
Also prints how steadily V402 Cygni keeps its phase on the same plates."""
import os, numpy as np, pandas as pd
H = os.path.dirname(os.path.abspath(__file__)); Y = 86400 * 365.25; R0 = 59580.   # January 2022: beat P, growth D and change of growth K are given for this moment
rd = lambda n: pd.read_csv(os.path.join(H, n)); h = rd('harvard.csv'); h = h[(h.year >= 1932) & (h.groupby('series').year.transform('size') >= 8)]; b = rd('beat_times.csv'); T = b[b.source.str.startswith('TESS')].bjd.values
CUTS = [1932, 1934, 1936, 1938, 1940, 1942, 1943.5, 1945, 1946, 1948, 1950, 1952, 1954, 1956, 1960, 1963, 1966, 1970, 1973, 1976, 1981, 1985, 1990.5]; F = np.arange(1 / 2.5200, 1 / 2.5100, 2e-6)
def sine(d, ph):   # a level for every plate series and one sine wave: levels, swing, place of the brightest moment, its error
    X = np.c_[pd.get_dummies(d.series).values.astype(float), np.cos(2 * np.pi * ph), np.sin(2 * np.pi * ph)] / d.err.values[:, None]; c = np.linalg.lstsq(X, d.dmag.values / d.err.values, rcond=None)[0]; r = d.dmag.values / d.err.values - X @ c; A = np.hypot(c[-1], c[-2])
    return pd.get_dummies(d.series).values @ c[:-2], 2 * A, np.arctan2(-c[-1], -c[-2]) / 2 / np.pi, np.sqrt((r ** 2).mean() * 2 / (1 / d.err ** 2).sum()) / A / 2 / np.pi, (r ** 2).sum() / (len(d) - X.shape[1])
def beats(P, D, K, t):   # beats since R0 for a beat P + D u + K u^2 / 2, u = t - R0; second value: the pace at t
    u = t - R0; a, q = D / P, K / P; return u / P * (1 - a * u / 2 - q * u * u / 6 + a * a * u * u / 3 + a * q * u ** 3 / 4 + q * q * u ** 4 / 20), 1 / P / (1 + a * u + q * u * u / 2)
level, *_, red = sine(h, beats(2.516645, 3.18 / Y, 0., h.bjd.values)[0]); y = h.dmag.values - level; w = 1 / h.err.values ** 2 / red; t = h.bjd.values; W = w.sum(); G = []
for p, q in zip(CUTS, CUTS[1:]):
    m = ((h.year >= p) & (h.year < q)).values
    if m.any(): tm = np.average(t[m], weights=w[m]); G.append((tm, np.exp(2j * np.pi * np.outer(F, t[m] - tm)) @ (w[m] * y[m])))
def chi(P, D, K, f):     # f: errors of the plates f times larger; red light 0.02 +- 0.02 beats after blue; TESS errors 0.004 beats
    P, D, K = np.broadcast_arrays(P, D, K); Z = np.zeros(P.shape, complex)
    for tm, z in G: n, pace = beats(P, D, K, tm); Z += z[np.clip(np.round((pace - F[0]) / 2e-6).astype(int), 0, len(F) - 1)] * np.exp(2j * np.pi * (n % 1))
    X = np.stack([beats(P, D, K, q)[0] for q in T]); p0 = np.angle(np.exp(2j * np.pi * (X % 1)).mean(0)) / 2 / np.pi; r = (X - p0 + .5) % 1 - .5; r -= r.mean(0); best = np.full(P.shape, np.inf)
    for l in np.linspace(-.02, .06, 9): best = np.minimum(best, -np.clip(-(Z * np.exp(-2j * np.pi * (p0 - l))).real, 0, None) ** 2 / (W / 2) / f ** 2 + ((l - .02) / .02) ** 2)
    return best + (r ** 2).sum(0) / .004 ** 2
def search(name, P, D, K, f):
    x = np.concatenate([chi(p, D, K, f) for p in np.array_split(P, max(1, P.size // 40))]); P, D, K = np.broadcast_arrays(P, D, K); i = x.argmin(); n = np.round(beats(P, D, K, 42000.)[0] - beats(P.flat[i], D.flat[i], K.flat[i], 42000.)[0]).astype(int)
    o = sorted((x[n == k].min() - x.flat[i], int(k)) for k in set(n.flat) if k)[:3]; print('%-32s beat %.6f d, growth %.2f s a year; other counts are worse by %s' % (name, P.flat[i], D.flat[i] * Y, ', '.join('%.0f (%+d)' % v for v in o)))
for f in (1, 2):
    print('errors of the plates' + (' doubled' if f == 2 else ' as measured'))
    search('  steady growth', np.arange(2.5140, 2.5190, 4e-6)[:, None], np.arange(-6, 12, .02)[None] / Y, 0., f)
    search('  growth that changes steadily', np.arange(2.51655, 2.51674, 1e-5)[:, None, None], np.arange(-20, 26, .1)[None, :, None] / Y, np.arange(-50, 50, .25)[None, None] / Y / 36525, f)
v = rd('harvard_v402cyg.csv'); v = v[v.year >= 1932]; P = min(np.arange(4.3640, 4.3660, 2e-5), key=lambda p: sine(v, v.bjd.values / p)[4]); z = sine(v, v.bjd.values / P)[2]; O = []
for p, q in zip((1932, 1936, 1940, 1945, 1948, 1956, 1970, 1980), (1936, 1940, 1945, 1948, 1956, 1970, 1980, 1990.5)): d = v[(v.year >= p) & (v.year < q)]; s = sine(d, d.bjd.values / P); O.append(((s[2] - z + .5) % 1 - .5, s[3]))
O = np.array(O); print('V402 Cygni, steady beat %.5f d: phases of eight stretches of plates scatter by %.3f beats (errors %.3f), largest %.3f' % (P, np.sqrt((O[:, 0] ** 2).mean()), np.sqrt((O[:, 1] ** 2).mean()), abs(O[:, 0]).max()))
