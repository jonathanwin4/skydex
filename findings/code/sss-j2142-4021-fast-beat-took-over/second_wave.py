"""Was the second slow wave there in 2005 to 2007?  Can a star with steady waves grow like this one in ATLAS?   python3 second_wave.py   (numpy, about a minute)
1. Siding Spring, 2005-2007: fast beat and one slow wave are fitted with open periods, then a second slow wave between 0.4712 and 0.4730 d is added. The same is done for 1,000 stars that have one slow wave only: same dates, the star's own leftover light, its sign flipped night by night.
2. ATLAS: 400 stars with steady waves of the average strength, same dates and leftover treated in the same way; swing of the 0.4740 d wave in 2017-2019 and in 2024-2026."""
import csv, itertools, os
import numpy as np
H = os.path.dirname(os.path.abspath(__file__)); rng = np.random.default_rng(1); F1, FA, FB = 1 / .352267, 1 / .47206, 1 / .47396
rd = lambda n: list(csv.DictReader(open(os.path.join(H, n)))); yr = lambda t: 2000 + (t - 51544.5) / 365.25; size = lambda c, i: 2 * np.hypot(c[i], c[i + 1])
W = lambda t, f, h: np.array([g(2 * np.pi * k * f * t) for k in range(1, h + 1) for g in (np.cos, np.sin)]).T
R = np.array([[float(r[k]) for k in ('mjd_sun', 'mag', 'mag_err')] for r in rd('catalina.csv')]); R = R[yr(R[:, 0]) < 2008]; t, m, w = R[:, 0] - 54000, R[:, 1], 1 / np.hypot(R[:, 2], .06); ix = np.unique(np.floor(R[:, 0]), return_inverse=True)[1]; T = np.ptp(t)
span = lambda lo, hi, s: np.arange(1 / hi, 1 / lo, s / T)
class Fit:
    def __init__(s, *waves):                       # waves: (frequencies, overtones); every combination is tried
        s.f = list(itertools.product(*[f for f, _ in waves])); s.h = [h for _, h in waves]; c = [[W(t, f, h) * w[:, None] for f in g] for g, h in waves]; s.Q = np.linalg.qr(np.array([np.hstack((w[:, None],) + x) for x in itertools.product(*c)], dtype='f4'))[0].transpose(0, 2, 1)
    def best(s, m):
        y = ((m - m.mean()) * w).astype('f4'); f = s.f[int(((s.Q @ y) ** 2).sum(1).argmax())]; X = np.hstack([np.ones((len(t), 1))] + [W(t, a, h) for a, h in zip(f, s.h)]); c = np.linalg.lstsq(X * w[:, None], m * w, rcond=None)[0]; r = m - X @ c; return f, c, r, ((r * w) ** 2).sum()
fast, one, two = span(.3518, .3528, .22), span(.4736, .4750, .22), span(.4712, .4730, .22); A = Fit((fast, 1), (one, 2)); B = Fit((fast, 1), (one, 2), (two, 1)); f, c, r, x = A.best(m); f3, _, _, _ = B.best(m)
near = lambda q, n=9: q + np.linspace(-.12, .12, n) / T; f3, c3, r3, x3 = Fit(*[(near(q), h) for q, h in zip(f3, (1, 2, 1))]).best(m)
print('1. one slow wave: %.4f d, %.2f mag, fast %.2f; chi-square %.0f, leftover %.3f mag' % (1 / f[1], size(c, 3), size(c, 1), x, r.std())); print('   two slow waves: %.4f d with %.2f mag and %.4f d with %.2f mag, fast %.2f; chi-square %.0f, leftover %.3f mag; cycle of the two %.0f days' % (1 / f3[1], size(c3, 3), 1 / f3[2], size(c3, 7), size(c3, 1), x3, r3.std(), 1 / (f3[2] - f3[1])))
gain = x - B.best(m)[3]; o = []
for _ in range(1000): q = m - r + r * np.sqrt(len(t) / (len(t) - 9)) * rng.choice([-1, 1], ix.max() + 1)[ix]; o.append(A.best(q)[3] - B.best(q)[3])
print('   chi-square falls by %.0f; in 1,000 stars with one slow wave by at most %.0f' % (gain, max(o)))
a = [r for r in rd('atlas.csv') if r['filter'] == 'o']; t, m, e = np.array([[float(r[k]) for k in ('mjd_sun', 'mag', 'mag_err')] for r in a]).T; s = np.array([r['site'] for r in a]); y = yr(t); ix = np.unique(np.array([f'{q}{np.floor(u + .4 * (q in ("Chile", "South Africa")))}' for q, u in zip(s, t)]), return_inverse=True)[1]; w = 1 / np.hypot(e, .03); u = t - 59500
X = np.hstack([np.array([(s == q).astype(float) for q in np.unique(s)]).T, W(u, F1, 2), W(u, FA, 1), W(u, FB, 1)])
def swings(m, k): k = k & np.isfinite(m); Y = X[k][:, X[k].any(0)]; c = np.linalg.lstsq(Y * w[k][:, None], m[k] * w[k], rcond=None)[0]; return 2 * np.hypot(c[-2], c[-1])
old, new = y < 2020, y >= 2024; c = np.linalg.lstsq(X * w[:, None], m * w, rcond=None)[0]; r = m - X @ c; q = []
for _ in range(400): z = X @ c + r * rng.choice([-1, 1], ix.max() + 1)[ix]; q.append((swings(z, old), swings(z, new)))
q = np.array(q); g = swings(m, old), swings(m, new); print('2. ATLAS, orange light, wave of 0.4740 d: %.3f mag in 2017-2019, %.3f in 2024-2026, growth %.3f; steady stars grow by at most %.3f in 400 trials' % (g[0], g[1], g[1] - g[0], (q[:, 1] - q[:, 0]).max()))
