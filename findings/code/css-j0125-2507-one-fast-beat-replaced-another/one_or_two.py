"""Four tests with the tables of this folder (needs numpy, a few seconds):   python3 one_or_two.py
1. Autumn 2019 to spring 2020, ZTF and ATLAS: two steady fast waves, or one whose strength and phase drift smoothly?
2. Does that ground fit, made without the weeks of TESS sector 17, predict the light TESS saw?
3. Waves at the sum of the slow and a fast frequency in TESS. TESS light is in linear units, so two separate stars in one pixel give none.
4. Late 2016, ATLAS and Gaia: is each fast beat (the other one in the fit) stronger than the strongest wave in other period ranges of the same width?"""
import csv, os
import numpy as np
H = os.path.dirname(os.path.abspath(__file__)); SCALE = {'zr': 1.48, '_o': 1.42}; year = lambda t: 2000 + (t - 51544.5) / 365.25; T0 = 58800; rng = np.random.default_rng(1)
def load(n):
    R = list(csv.DictReader(open(os.path.join(H, n + '.csv')))); t, m, e = (np.array([float(r[k]) for r in R]) for k in ('time', 'mag', 'err')); b = np.array([r['series'] for r in R]); s = np.array([next((v for q, v in SCALE.items() if q in u), 1.) for u in b])
    for u in set(b): m[b == u] -= np.median(m[b == u])
    k = (abs(m) < 1) & (e < .25); return t[k], (m * s)[k], 1 / np.hypot(e * s, .03)[k], b[k]
def wave(t, f, h=1): return np.stack([g(2 * np.pi * j * f * (t - T0)) for j in range(1, h + 1) for g in (np.cos, np.sin)], 1)
def solve(X, y, w): c = np.linalg.lstsq(X * w[:, None], y * w, rcond=None)[0]; return (((y - X @ c) * w) ** 2).sum(), c
def three(t, y, w, b):
    """slow beat with one overtone and two fast waves; all periods open"""
    O = np.stack([(b == u) * 1. for u in np.unique(b)], 1); F = [1 / .4581, 1 / .3343, 1 / .3403]; X = lambda F: np.hstack([O, wave(t, F[0], 2), wave(t, F[1]), wave(t, F[2])]); step = 2e-3
    for _ in range(9):
        for i in range(3): F[i] = min((solve(X(F[:i] + [f] + F[i + 1:]), y, w)[0], f) for f in F[i] + step * np.linspace(-1, 1, 21))[1]
        step /= 2
    return F, *solve(X(F), y, w), O
def ground(a, b, n=('ztf', 'atlas')): d = [np.concatenate(z) for z in zip(*map(load, n))]; k = (year(d[0]) >= a) & (year(d[0]) < b); return [x[k] for x in d]
def clip(t, y, w, b): F, x, c, O = three(t, y, w, b); r = abs(y - np.hstack([O, wave(t, F[0], 2), wave(t, F[1]), wave(t, F[2])]) @ c) * w; k = r < 4.5 * 1.4826 * np.median(r); return t[k], y[k], w[k], b[k]
def sector(s): R = [r for r in csv.DictReader(open(os.path.join(H, 'tess.csv'))) if r['sector'] == s]; return np.array([float(r['time']) for r in R]), np.array([float(r['flux']) for r in R])

print('1. ZTF and ATLAS, 2019.62 to 2020.25'); t, y, w, b = clip(*ground(2019.62, 2020.25)); F, x2, c, O = three(t, y, w, b); u = 2 * (t - t.min()) / np.ptp(t) - 1; B = np.hstack([O, wave(t, F[0], 2)])
print('   %d points, chi-square with two steady waves (%.4f and %.4f d, 6 free numbers): %.0f' % (len(t), 1 / F[1], 1 / F[2], x2))
for d in (0, 2, 4, 8): x, f = min((solve(np.hstack([B] + [wave(t, f) * u[:, None] ** j for j in range(d + 1)]), y, w)[0], f) for f in np.arange(2.92, 3.01, .0008)); print('   one wave, strength and phase as polynomials of degree %d (%2d free numbers): %.0f' % (d, 2 * d + 3, x))
print('2. Forecast for TESS, October 2019'); q, v = sector('17'); t, y, w, b = clip(*ground(2019.55, 2020.15)); k = (t < q.min() - 3) | (t > q.max() + 3); F, _, c, O = three(t[k], y[k], w[k], b[k]); n = O.shape[1] + 4; one = np.ones(len(q)); X = np.hstack([np.stack([one, q - q.mean()], 1), wave(q, F[0], 2), wave(q, F[1]), wave(q, F[2])]); a = solve(X, v, one)[1]; turn = lambda p: np.degrees(np.arctan2(-p[1], p[0])); off = [(turn(a[6 + i:8 + i]) - turn(-c[n + i:n + 2 + i]) + 180) % 360 - 180 for i in (0, 2)]
fast = v - X[:, :6] @ a[:6]; P = -np.hstack([wave(q, F[1]), wave(q, F[2])]); r = np.corrcoef(fast, P @ c[n:n + 4])[0, 1]; Z = []
for _ in range(4000): z = rng.uniform(0, 2 * np.pi, 2); g = [np.hypot(*c[n:n + 2]), np.hypot(*c[n + 2:n + 4])]; Z.append(np.corrcoef(fast, P @ [g[0] * np.cos(z[0]), g[0] * np.sin(z[0]), g[1] * np.cos(z[1]), g[1] * np.sin(z[1])])[0, 1])
print('   ground fit without the weeks of TESS (%d points): the two waves arrive in TESS %.0f and %.0f degrees off; correlation %.2f, reached by random phases in %.1f per cent of trials' % (k.sum(), *off, r, 100 * np.mean(np.array(Z) >= r)))
print('3. Sum waves in TESS, electrons per second (full height)')
for s, G in (('17', (.3343, .3403)), ('57', (.3399,)), ('84', (.3398,))):
    q, v = sector(s); one = np.ones(len(q)); X = np.hstack([np.stack([one, q - q.mean()], 1), wave(q, 1 / .4581, 2)] + [wave(q, 1 / p, 2) for p in G]); size = lambda f: 2 * np.hypot(*solve(np.hstack([X, wave(q, f)]), v, one)[1][-2:]); N = [size(f) for f in np.r_[np.arange(3.4, 4.2, .03), np.arange(4.5, 4.95, .03), np.arange(5.3, 5.7, .03)]]; L = [(size(f), f) for f in np.arange(3.3, 5.7, .01) if abs(f - 2 / .4581) > .08]
    print('   sector %s: ' % s + ', '.join('slow + %.4f d: %.2f' % (p, size(1 / .4581 + 1 / p)) for p in G) + '; at %d other places at most %.2f; strongest leftover from 3.3 to 5.7 per day at %.2f' % (len(N), max(N), max(L)[1]))
print('4. ATLAS and Gaia, 2016.5 to 2017.2'); t, y, w, b = clip(*ground(2016.5, 2017.2, ('atlas', 'gaia_dr4'))); O = np.stack([(b == u) * 1. for u in np.unique(b)], 1); W = {'old': (1 / .3354, 1 / .3333), 'new': (1 / .3413, 1 / .3390)}; G = lambda r: np.arange(r[0], r[1], .0006)
fs = min((solve(np.hstack([O, wave(t, f, 2)]), y, w)[0], f) for f in np.arange(1 / .4605, 1 / .4555, .0006))[1]; base = np.hstack([O, wave(t, fs, 2)]); _, fo, fn = min((solve(np.hstack([base, wave(t, a), wave(t, c)]), y, w)[0], a, c) for a in G(W['old'])[::2] for c in G(W['new'])[::2])
for n, other in (('old', fn), ('new', fo)):
    X = np.hstack([base, wave(t, other)]); x0 = solve(X, y, w)[0]; gain = lambda r: 1 - min(solve(np.hstack([X, wave(t, f)]), y, w)[0] for f in G(r)) / x0; g = gain(W[n]); half = (W[n][1] - W[n][0]) / 2; near = [fs, fo, fn, fo - 1, fn - 1, fo + 1, fn + 1]; E = [gain((c - half, c + half)) for c in np.arange(2.3, 3.8, .03) if min(abs(c - q) for q in near) > .08]
    print('   %s beat: explains %.0f per cent of the leftover light, as much in %d of %d other ranges (at most %.0f per cent)' % (n, 100 * g, sum(e >= g for e in E), len(E), 100 * max(E)))
