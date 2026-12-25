"""First light and the search for an early bump, from tess_halfday.csv and empty_places.csv (needs numpy; about a minute).
Two shapes of the rise, averaged: straight, flux = A (t - t0)^n from t0 on, and bent, flux = A x^(n (1 + b x)) with x = (t - t0) / (1 + z)
and b set by the day of the peak (the shape used in arXiv:2307.11815). Errors and their links between half days come from the 181 empty places. The exponent is weighted
with the values other Type Ia supernovae show in TESS, 1.93 +/- 0.57 (Fausnaugh et al. 2023, arXiv:2307.11815).
Averaged over ten ways to take off the background and two fit ranges. Writes bump_test.csv next to the tables."""
import csv, os
import numpy as np

D = os.path.dirname(os.path.abspath(__file__)); R = list(csv.DictReader(open(os.path.join(D, 'tess_halfday.csv'))))
T = np.array([float(r['btjd']) for r in R]); V = [np.array([float(r[k]) for r in R]) for k in ['flux_e_s'] + [f'flux_variant{i}' for i in range(1, 10)]]
E = np.array([[float(x) for x in r[1:]] for r in list(csv.reader(open(os.path.join(D, 'empty_places.csv'))))[1:]]).T; PEAK = 58.3
t0, ex, sub = np.arange(3100, 3110.51, .1), np.arange(.6, 5.01, .1), np.linspace(-.23, .23, 7)
M = np.array([[(np.clip(T[:, None] + sub - a, 0, None) ** b).mean(1) for b in ex] for a in t0]); usual = np.exp(-.5 * ((ex - 1.93) / .57) ** 2)
def bent(a, b): x = np.clip((T[:, None] + sub - a) / 1.0186, 1e-9, None); r = (3122.45 - a) / 1.0186; return np.where(x > 1e-8, x ** (b * np.clip(1 - x / (r * (1 + np.log(r))), .1, None)), 0).mean(1)
MB = np.array([[bent(a, b) for b in ex] for a in t0])


def inv(k):
    C = np.cov(E[:, k].T); C = .7 * C + .3 * np.diag(np.diag(C)); return np.linalg.inv(C + np.diag(np.full(k.sum(), .16)) + .09)


def fit(f, k, M=M):
    I = inv(k); m = M[:, :, k]; a = np.einsum('ijk,kl,l->ij', m, I, f[k]) / np.einsum('ijk,kl,ijl->ij', m, I, m); r = f[k] - a[..., None] * m
    return np.einsum('ijk,kl,ijl->ij', r, I, r), a


def pct(p, x, q=(.16, .5, .84)): return np.round(np.interp(q, np.cumsum(p) / p.sum(), x), 1)


PT, PN, PF = [], [], []
for f in V:
    for end, model in ((3113.6, M), (3115.1, M), (3113.6, MB), (3115.1, MB)):
        c, a = fit(f, T < end, model); L = np.exp(-.5 * (c - c.min())); W = L * usual; PT.append(W.sum(1) / W.sum()); PN.append(W.sum(0) / W.sum()); PF.append(L.sum(1) / L.sum())
for i, s in ((0, 'straight'), (2, 'bent')): print('  ' + s, pct(np.mean(PT[i::4] + PT[i + 1::4], 0), t0))
print('first light, BTJD (16, 50, 84 %)', pct(np.mean(PT, 0), t0), ' exponent', pct(np.mean(PN, 0), ex)); print('first light if any exponent from 0.6 to 5 is allowed', pct(np.mean(PF, 0), t0))

k = T < 3115.1; tk = T[k]; W = np.linalg.cholesky(inv(k)).T; rng = np.random.default_rng(3); c, a = fit(V[0], k)
B = np.array([M[i, j][k] for i in range(30, 100, 3) for j in range(4, 35, 2)]) @ W.T; B /= np.linalg.norm(B, axis=1)[:, None]
def bump(x, w): return np.exp(-4 * np.log(2) * ((tk[:, None] + sub - x) / w) ** 2).mean(1)
G = np.array([bump(x, w) for w in (.5, 1, 2, 3, 4) for x in np.arange(3105.5, 3111.1, .5)]) @ W.T; Go = G[None] - (B @ G.T)[:, :, None] * B[:, None, :]; Gn = np.linalg.norm(Go, axis=2)


def gain(y):
    y = y @ W.T; r0 = (y ** 2).sum(1)[:, None] - (y @ B.T) ** 2; b = r0.min(1); best = b.copy()
    for s in range(len(B)):
        h = np.clip((y - (y @ B[s])[:, None] * B[s]) @ (Go[s].T / np.where(Gn[s] > 1e-3, Gn[s], np.inf)), 0, None); best = np.minimum(best, (r0[:, s][:, None] - h ** 2).min(1))
    return b - best


i2 = np.argmin(abs(ex - 2)); b2 = c[:, i2].argmin(); ij = np.unravel_index(c.argmin(), c.shape); smooth = [a[b2, i2] * M[b2, i2][k], a[ij] * M[ij][k]]
def noise(n): return E[rng.integers(0, len(E), n)][:, k] * rng.choice([-1, 1], n)[:, None] + rng.normal(0, .4, (n, k.sum()))
null = gain(np.vstack([b + noise(400) for b in smooth])); real = gain(V[0][k][None])[0]; print(f'real data: a bump improves the fit by {real:.1f}; {100 * (null > real).mean():.0f} % of curves without a bump give more')
H = (2, 3, 4, 5, 6, 7, 8, 10, 12)
with open(os.path.join(D, 'bump_test.csv'), 'w') as o:
    w = csv.writer(o, lineterminator='\n'); w.writerow(['bump_length_days_fwhm'] + [f'found_if_{h}_percent_of_peak' for h in H])
    for q in (.5, 1, 2, 3, 4):
        row = []
        for h in H:
            x = rng.uniform(3106, 3110.5, 300); y = np.array([smooth[i % 2] for i in range(300)]) + noise(300) + np.array([bump(z, q) for z in x]) * h / 100 * PEAK; row.append((gain(y) > np.percentile(null, 95)).mean())
        w.writerow([q] + [f'{v:.2f}' for v in row]); print(q, 'd:', np.round(row, 2))
