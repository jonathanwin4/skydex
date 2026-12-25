"""Siding Spring light of 2005 to 2013: which strengths of the two beats can give what we see?   python3 tests.py [--write]   (numpy; about one minute)
Both periods are open in every fit: fast beat 0.3518 to 0.3528 d, slow beat 0.4685 to 0.4775 d, one overtone each.
Then stars with known beats are planted: same dates, random phases, and the star's own leftover scatter with its sign flipped night by night.
--write saves catalina_fits.csv and catalina_limits.csv."""
import csv, os, sys
import numpy as np
H = os.path.dirname(os.path.abspath(__file__)); rng = np.random.default_rng(1); N = 400; TODAY = .352267
R = np.array([[float(r[k]) for k in ('mjd_sun', 'mag', 'mag_err')] for r in csv.DictReader(open(os.path.join(H, 'catalina.csv')))]); year = 2000 + (R[:, 0] - 51544.5) / 365.25
wave = lambda t, f: np.array([g(2 * np.pi * k * f * t) for k in (1, 2) for g in (np.cos, np.sin)]).T
class Grid:
    def __init__(s, t, w):
        s.t, s.w = t, w; T = np.ptp(t); s.f1 = np.arange(1 / .3528, 1 / .3518, .12 / T); s.f0 = np.arange(1 / .4775, 1 / .4685, .12 / T)
        A = [wave(t, f) * w[:, None] for f in s.f1]; B = [wave(t, f) * w[:, None] for f in s.f0]
        s.M = np.array([[np.hstack([w[:, None], a, b]) for b in B] for a in A]).astype('f4'); s.Q = np.linalg.qr(s.M)[0]
    def best(s, m):
        y = (m * s.w).astype('f4'); c = (y @ y) - (np.einsum('ijkl,k->ijl', s.Q, y) ** 2).sum(2); i, j = np.unravel_index(c.argmin(), c.shape); q = np.linalg.lstsq(s.M[i, j].astype(float), m * s.w, rcond=None)[0]
        return s.f1[i], s.f0[j], 2 * np.hypot(q[1], q[2]), 2 * np.hypot(q[5], q[6]), c, m - s.M[i, j].astype(float) @ q / s.w
F, L = [], []
for a, b, truths in ((2005, 2008, (1.6, 1.8, 2, 2.2, 2.5, 3, 4)), (2008, 2011, (.7, .8, .9, 1, 1.25, 1.5, 1.8, 2, 2.2, 2.5)), (2011, 2014, (.05, .1, .2, .3, .5, .7, .8, .9, 1, 1.2, 1.5, 2))):
    k = (year >= a) & (year < b); t, m, w = R[k, 0] - 54500, R[k, 1], 1 / np.hypot(R[k, 2], .06); night = np.floor(R[k, 0]); u, ix = np.unique(night, return_inverse=True); G = Grid(t, w); f1, f0, A1, A0, c, r = G.best(m); r = r * np.sqrt(len(t) / (len(t) - 11)); obs = A0 / A1; tot = np.hypot(A0, A1)
    print(f'\n{a}-{b - 1}: {len(t)} points, {len(u)} nights; best fit {1 / f1:.5f} and {1 / f0:.5f} d, fast {A1:.2f}, slow {A0:.2f} mag, slow/fast {obs:.2f}, leftover scatter {r.std():.2f} mag')
    near = lambda lo, hi: c[:, (1 / G.f0 > lo) & (1 / G.f0 < hi)].min(); print('   chi-square: best %.0f; slow beat at 0.4716-0.4725 d %.0f, at 0.4738-0.4741 d %.0f, at 0.4742-0.4744 d %.0f' % (c.min(), near(.4716, .4725), near(.4738, .4741), near(.4742, .4744)))
    def plant(fast, slows, n=N):
        o = []
        for _ in range(n):
            y = r * rng.choice([-1, 1], len(u))[ix]
            for f, s, h in [(1 / TODAY, fast, .2)] + slows: p = 2 * np.pi * (f * t + rng.uniform()); y = y + s / 2 * (np.cos(p) + h * np.cos(2 * p + rng.uniform(0, 6.3)))
            z = G.best(y); o.append((z[2], z[3], 1 / z[1]))
        return np.array(o)
    for x in truths:
        fa = tot / np.hypot(1, x); o = plant(fa, [(f0, x * fa, .3)]); q = o[:, 1] / o[:, 0]; hi, lo = (q >= obs).mean(), (q <= obs).mean(); L.append((f'{a}-{b - 1}', x, '%.4f' % hi, '%.4f' % lo)); print(f'   true ratio {x:4.2f}: found {obs:.2f} or more in {100 * hi:5.1f} %, {obs:.2f} or less in {100 * lo:5.1f} %')
    o = plant(A1, [(f0, A0, .3)]); e1, e0 = o[:, 0].std(), o[:, 1].std(); print('   errors from planted copies of the best fit: fast %.2f, slow %.2f mag, slow period %.5f d' % (e1, e0, o[:, 2].std()))
    n = plant(.40, [(1 / .47206, .09, 0), (1 / .47396, .05, 0)]); q = n[:, 1] / n[:, 0]; print("   a star in today's state (fast 0.40, slow waves 0.09 and 0.05 mag) gives at most %.2f in %d trials, %.2f or more in %.1f %%" % (q.max(), N, obs, 100 * (q >= obs).mean()))
    z = plant(0, [(f0, A0, .3)])[:, 0]; print('   a star without any fast beat gives a fast beat of %.2f mag or more in %.0f %% of trials' % (A1, 100 * (z >= A1).mean()))
    F.append((f'{a}-{b - 1}', len(t), len(u), '%.7f' % (1 / f1), '%.7f' % (1 / f0), '%.3f' % A1, '%.3f' % e1, '%.3f' % A0, '%.3f' % e0, '%.3f' % obs, '%.4f' % (q >= obs).mean()))
if '--write' in sys.argv:
    for n, h, x in (('catalina_fits.csv', 'years points nights fast_period slow_period fast fast_err slow slow_err ratio todays_state_gives_this', F), ('catalina_limits.csv', 'years true_ratio found_this_or_more found_this_or_less', L)):
        with open(os.path.join(H, n), 'w', newline='') as g: q = csv.writer(g, lineterminator='\n'); q.writerow(h.split()); q.writerows(x)
