"""Fits the loud and the quiet beat together in every table of this folder (needs numpy).
python3 measure.py seasons | trio | steady | neighbours | gap      each part writes its own table"""
import csv, os, sys
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); year = lambda t: 2000 + (np.asarray(t) - 51544.5) / 365.25
LOUD, QUIET, THIRD = (1.9095, 1.9170), (1.9205, 1.9290), (1.8985, 1.9075)                      # search ranges, beats per day
LONG = (1.9226, 1.9285)                                                                        # quiet beat, spans of more than one season (keeps yearly echoes out)
SCALE = {'zr': 1.40, '_o': 1.50, '_c': 1.15, 'ps1_r': 1.40, 'ps1_i': 1.80, 'ps1_z': 1.90, 'ps1_y': 1.95, 'ptf_2': 1.40}   # swings to green light
FULL = [(1, 0, 0), (2, 0, 0), (3, 0, 0), (4, 0, 0), (0, 1, 0), (0, 2, 0), (1, 1, 0), (2, 1, 0), (0, 0, 1)]    # (loud, quiet, third) in every wave: beats, overtones, sums
FEW = [(1, 0, 0), (2, 0, 0), (0, 1, 0), (0, 0, 1)]; TWO = [(1, 0, 0), (2, 0, 0), (0, 1, 0)]
SEASONS = [('catalina', 2005, 2008.6), ('catalina', 2008.6, 2010.15), ('catalina', 2010.15, 2014), ('ptf', 2010, 2012), ('ps1', 2009, 2015), ('gaia_dr4', 2016.1, 2019.1)] + [('atlas', y + .15, y + 1.15) for y in range(2016, 2027)] + [('ztf', y + .15, y + 1.15) for y in (2018, 2019, 2020, 2021)] + [('ztf', 2022.15, 2024.15), ('ztf', 2024.15, 2025.15), ('ztf', 2025.15, 2026.15)]
rng = np.random.default_rng(11)

def load(name):
    R = [r for r in csv.DictReader(open(os.path.join(HERE, name + '.csv'))) if not r['series'].startswith('zi')]; t, m, e = (np.array([float(r[k]) for r in R]) for k in ('time', 'mag', 'err')); b = np.array([r['series'] for r in R])
    s = np.array([next((v for q, v in SCALE.items() if q in u), 1.) for u in b])
    for u in np.unique(b): m[b == u] -= np.median(m[b == u])
    k = (abs(m * s) < 1.6) & (e < .25); return t[k], (m * s)[k], (e * s)[k], b[k]
def cut(d, a, b): k = (year(d[0]) >= a) & (year(d[0]) < b); return [x[k] for x in d]

class Fit:
    def __init__(s, t, m, e, b):
        s.t0 = t.mean(); s.x = t - s.t0; s.m = m; s.w = 1 / np.hypot(e, .05); u, i = np.unique(b, return_inverse=True); s.O = np.eye(len(u))[i]; s.T = np.ptp(t); s.night = np.unique(np.floor(t), return_inverse=True)[1]; s.nights = s.night.max() + 1
    def cols(s, F, W): f = np.array(W, float)[:, :len(F)] @ np.array(F); p = 2 * np.pi * np.outer(s.x, f); X = np.empty((len(s.x), 2 * len(W))); X[:, ::2] = np.cos(p); X[:, 1::2] = np.sin(p); return np.hstack([s.O, X])
    def lin(s, X): c = np.linalg.lstsq(X * s.w[:, None], s.m * s.w, rcond=None)[0]; r = (s.m - X @ c) * s.w; return r @ r, c
    def chi(s, F, W): return s.lin(s.cols(F, W))[0]
    def scan(s, F, i, R, W, step=.12): G = np.arange(R[0], R[1] + 1e-9, step / s.T); v = [s.chi(F[:i] + [g] + F[i + 1:], W) for g in G]; j = int(np.argmin(v)); return G[j], v[j]
    def run(s, R, W):
        """all waves together, every period open within its range, every beat first once"""
        best = None
        for first in range(min(2, len(R))):
            F = [np.mean(r) for r in R]; last = 1e99
            for _ in range(6):
                for i in [first] + [j for j in range(len(R)) if j != first]: F[i], v = s.scan(F, i, R[i], W)
                if last - v < 1e-3 * v: break
                last = v
            if best is None or v < best[0]: best = v, list(F)
        s.F = s.polish(best[1], R, W); s.X = s.cols(s.F, W); s.chi2, s.c = s.lin(s.X); s.res = s.m - s.X @ s.c; s.W = W; return s
    def polish(s, F, R, W, n=4):
        F = np.array(F, float); V = np.array(W, float)[:, :len(F)]
        for _ in range(n):
            X = s.cols(F, W); c = s.lin(X)[1]; k = s.O.shape[1]; D = []
            for j in range(len(F)): D.append(sum(V[i, j] * 2 * np.pi * s.x * (-c[k + 2 * i] * X[:, k + 2 * i + 1] + c[k + 2 * i + 1] * X[:, k + 2 * i]) for i in range(len(W)) if V[i, j]))
            q = s.lin(np.hstack([X, np.array(D).T]))[1][-len(F):]; F = np.clip(F + np.clip(q, -.3 / s.T, .3 / s.T), [r[0] for r in R], [r[1] for r in R])
        return list(F)
    def swing(s, c, W, w): j = s.O.shape[1] + 2 * W.index(w); return 2 * np.hypot(c[j], c[j + 1])
    def pulse(s, c, W, i):
        """height of the whole pulse of beat i, overtones included"""
        u = np.linspace(0, 1, 200, endpoint=False); y = 0; k = s.O.shape[1]
        for j, w in enumerate(W):
            if w[i] and sum(w) == w[i]: y = y + c[k + 2 * j] * np.cos(2 * np.pi * w[i] * u) + c[k + 2 * j + 1] * np.sin(2 * np.pi * w[i] * u)
        return np.ptp(y)
    def flipped(s): return s.res * np.sqrt(len(s.m) / max(5, len(s.m) - s.X.shape[1] - 3)) * rng.choice([-1, 1], s.nights)[s.night]   # leftovers, sign drawn night by night

def fitted(d, a, b, R, W):
    q = cut(d, a, b); f = Fit(*q).run(R, W); k = abs(f.res) < 4.5 * 1.4826 * np.median(abs(f.res)); return Fit(*[x[k] for x in q]).run(R, W)
def blind(f, a=1.2, b=4.6):
    G = np.arange(a, b, .12 / f.T); v = [f.chi([g], [(1,)]) for g in G]; return 1 / G[int(np.argmin(v))]
def setup(name, n, days): q = LONG if days > 400 else QUIET; return ([LOUD, q, THIRD], FULL) if n >= 200 else ([LOUD, q, THIRD], FEW) if n >= 75 else ([LOUD, q], TWO)

def seasons(sims=200):
    O = []
    for name, a, b in SEASONS:
        d = load(name); q = cut(d, a, b); R, W = setup(name, len(q[0]), np.ptp(q[0])); f = fitted(d, a, b, R, W); A = [f.swing(f.c, W, w) for w in ((1, 0, 0), (0, 1, 0))]; third = f.swing(f.c, W, (0, 0, 1)) if len(R) == 3 else np.nan; mod = f.X @ f.c; m0 = f.m; S = []
        for _ in range(sims): f.m = mod + f.flipped(); F = f.polish(f.F, R, W, 3); c = f.lin(f.cols(F, W))[1]; S.append([f.swing(c, W, (1, 0, 0)), f.swing(c, W, (0, 1, 0)), f.swing(c, W, (0, 0, 1)) if len(R) == 3 else 0, 1 / F[0], 1 / F[1], f.pulse(c, W, 0 if A[0] > A[1] else 1)])
        E = np.sqrt(np.mean((np.array(S) - np.array(A + [third if len(R) == 3 else 0, 1 / f.F[0], 1 / f.F[1], f.pulse(f.c, W, 0 if A[0] > A[1] else 1)])) ** 2, 0)); N = []
        weak = 1 if A[0] > A[1] else 0; keep = [j for j, w in enumerate(W) if not w[weak]]; Wk = [W[j] for j in keep]; k = f.O.shape[1]; ck = f.lin(f.cols(f.F, Wk))[1]; mk = f.cols(f.F, Wk) @ ck     # a star without the weaker beat
        for _ in range(sims // 2): f.m = mk + f.flipped(); F = list(f.F); F[weak], _ = f.scan(F, weak, R[weak], [w for w in W if sum(w) == max(w)], .25); c = f.lin(f.cols(F, W))[1]; N.append(f.swing(c, W, (0, 1, 0) if weak else (1, 0, 0)))
        f.m = m0; O.append(dict(telescope=name, start=a, end=round(b, 2), mean_year=round(year(f.t0), 2), points=len(f.m), nights=f.nights, waves={9: 'full', 4: 'few', 3: 'two'}[len(W)], blind_period=round(blind(f), 5), loud_period=round(1 / f.F[0], 5), loud_period_err=round(E[3], 5), loud=round(A[0], 3), loud_err=round(E[0], 3), quiet_period=round(1 / f.F[1], 5), quiet_period_err=round(E[4], 5), quiet=round(A[1], 3), quiet_err=round(E[1], 3), third_period=round(1 / f.F[2], 5) if len(R) == 3 else '', third=round(third, 3) if len(R) == 3 else '', third_err=round(E[2], 3) if len(R) == 3 else '', chance95_of_weaker=round(np.percentile(N, 95), 3), pulse_height=round(f.pulse(f.c, W, 1 - weak), 3), pulse_height_err=round(E[5], 3))); print({k: v for k, v in O[-1].items() if k not in ('start', 'end', 'waves')}, flush=True)
    write('seasons.csv', O)

def trio(sims=200):
    """the three waves near two beats per day over longer spans, their distances, and the third one against 200 other places of the same search width"""
    O = []
    for names, a, b in (('catalina', 2005, 2008.6), ('atlas', 2016.15, 2019.15), ('atlas+ztf', 2018.15, 2019.15), ('atlas+ztf', 2019.15, 2020.15), ('atlas+ztf', 2020.15, 2021.15), ('atlas+ztf', 2021.15, 2022.15), ('atlas+ztf', 2022.15, 2023.15), ('atlas+ztf', 2023.15, 2024.15), ('atlas+ztf', 2024.15, 2025.15), ('atlas+ztf', 2025.15, 2026.15)):
        d = [np.concatenate(z) for z in zip(*map(load, names.split('+')))]; W = FULL if names != 'catalina' else FEW; R = [LOUD, LONG if b - a > 1.1 else QUIET, THIRD]; f = fitted(d, a, b, R, W); w1 = [(1, 0, 0), (0, 1, 0), (0, 0, 1)]; A = [f.swing(f.c, W, w) for w in w1]; mod = f.X @ f.c; m0 = f.m; S = []
        for _ in range(sims): f.m = mod + f.flipped(); F = f.polish(f.F, R, W, 3); c = f.lin(f.cols(F, W))[1]; S.append([f.swing(c, W, w) for w in w1] + F)
        E = np.sqrt(np.mean((np.array(S) - np.array(A + f.F)) ** 2, 0)); f.m = m0; keep = [w for w in W if not w[2]]; K = f.cols(f.F, keep); base, c = f.lin(K); r = f.m - K @ c; Q = np.linalg.qr(K * f.w[:, None])[0]; h = (THIRD[1] - THIRD[0]) / 2
        def best(u):
            o = 0; y = f.m * f.w; y = y - Q @ (Q.T @ y)
            for g in np.arange(u - h, u + h, .15 / f.T): B = np.stack([np.cos(2 * np.pi * g * f.x), np.sin(2 * np.pi * g * f.x)], 1) * f.w[:, None]; B = B - Q @ (Q.T @ B); c = np.linalg.lstsq(B, y, rcond=None)[0]; o = max(o, y @ y - ((y - B @ c) ** 2).sum())
            return o
        own = best(sum(THIRD) / 2); known = [i * f.F[0] + j * f.F[1] + z * 1.0027379 for i in range(-3, 4) for j in range(-3, 4) for z in range(-3, 4)]; ref = []
        while len(ref) < 200:
            u = rng.uniform(1.4, 5.6)
            if min(abs(u - k) for k in known if abs(k) < 7) > .012: ref.append(best(u))
        g = f.F; O.append(dict(telescopes=names, start=a, end=b, points=len(f.m), loud_freq=round(g[0], 5), loud_freq_err=round(E[3], 5), quiet_freq=round(g[1], 5), quiet_freq_err=round(E[4], 5), third_freq=round(g[2], 5), third_freq_err=round(E[5], 5), loud=round(A[0], 3), loud_err=round(E[0], 3), quiet=round(A[1], 3), quiet_err=round(E[1], 3), third=round(A[2], 3), third_err=round(E[2], 3), stronger_elsewhere=int(sum(x >= own for x in ref)), places=200, middle_of_outer_two=round((g[1] + g[2]) / 2, 5), middle_err=round(np.hypot(E[4], E[5]) / 2, 5), days_quiet_minus_loud=round(1 / (g[1] - g[0]), 1), days_from_middle=round(2 / (g[1] - g[2]), 1))); print(O[-1], flush=True)
    write('trio.csv', O)

def steady(sims=200):
    """artificial stars that do not change: a loud one on the dates of the quiet seasons and a quiet one on the dates of the loud seasons, with the leftovers of the real light. How often does the wrong beat lead?"""
    O = []; loud, quiet = (.90, .18, .06, .28), (.05, .42, .11, 0)
    for name, a, b in [s for s in SEASONS if s[0] in ('atlas', 'ztf', 'catalina', 'gaia_dr4', 'ps1', 'ptf') and s[1] != 2019.15]:
        d = load(name); q = cut(d, a, b); R, W = setup(name, len(q[0]), np.ptp(q[0])); f = fitted(d, a, b, R, W); real = f.swing(f.c, W, (1, 0, 0)) - f.swing(f.c, W, (0, 1, 0)); lead = real > 0; P = quiet if lead else loud; wrong = 0; D = []; z = lambda u, p: np.cos(2 * np.pi * (u * f.x + p)); level = f.O @ f.c[:f.O.shape[1]]
        for _ in range(sims):
            p = rng.uniform(0, 1, 3); u = rng.uniform(1.9126, 1.9137), rng.uniform(1.9238, 1.9246), rng.uniform(1.9025, 1.9040); f.m = level + f.flipped() + P[0] / 2 * z(u[0], p[0]) + P[3] / 2 * z(2 * u[0], 2 * p[0] + .08) + P[1] / 2 * z(u[1], p[1]) + P[2] / 2 * z(u[2], p[2]); F = [np.mean(r) for r in R]
            for i in ((0, 1) if P is loud else (1, 0)): F[i], _ = f.scan(F, i, R[i], TWO, .25)
            F[0], _ = f.scan(F, 0, R[0], TWO, .25); c = f.lin(f.cols(F, W))[1]; x, y = f.swing(c, W, (1, 0, 0)), f.swing(c, W, (0, 1, 0)); wrong += (x > y) == lead; D.append((x, y))
        D = np.array(D); O.append(dict(telescope=name, start=a, end=round(b, 2), star_is='loud' if lead else 'quiet', planted='quiet' if lead else 'loud', trials=sims, wrong_beat_leads=int(wrong), as_clearly_as_real=int(sum((x - y) * np.sign(real) >= abs(real) for x, y in D)), loud_found=round(np.median(D[:, 0]), 3), quiet_found=round(np.median(D[:, 1]), 3), strongest_false=round((D[:, 1] if P is loud else D[:, 0]).max(), 3))); print(O[-1], flush=True)
    write('steady.csv', O)

def neighbours():
    O = []
    for s in ('28', '26'):
        R = [r for r in csv.DictReader(open(os.path.join(HERE, 'atlas_neighbours.csv'))) if r['star'] == s]; t, m, e = (np.array([float(r[k]) for r in R]) for k in ('time', 'mag', 'err')); b = np.array([r['series'] for r in R])
        for u in np.unique(b): m[b == u] -= np.median(m[b == u])
        k = abs(m) < .4; d = t[k], m[k], e[k], b[k]
        for y in range(2016, 2027): f = fitted(d, y + .15, y + 1.15, [LOUD, QUIET], [(1, 0), (0, 1)]); O.append(dict(gaia_source={'28': '1744774423268259584', '26': '1744773568569805568'}[s], season=y, points=len(f.m), loud=round(f.swing(f.c, f.W, (1, 0)), 3), quiet=round(f.swing(f.c, f.W, (0, 1)), 3), scatter=round(1.4826 * np.median(abs(f.res)), 3)))
    write('neighbours_fit.csv', O); print(max(o['loud'] for o in O), max(o['quiet'] for o in O), O)

def gap(sims=300):
    """the gap from 2013 to early 2016: which beat fits better? Trials: the same dates with the other beat planted"""
    O = []
    for names, a, b in (('ps1', 2013.1, 2014.9), ('atlas', 2015.5, 2016.15), ('gaia_dr4+atlas', 2015.1, 2016.15)):
        d = [np.concatenate(z) for z in zip(*map(load, names.split('+')))]; f = Fit(*cut(d, a, b)); h = [(1,), (2,)]; g = lambda R: f.scan([np.mean(R)], 0, R, h, .1); none = f.lin(f.O)[0]; l, q = g((1.9126, 1.9138)), g((1.9236, 1.9246)); lead = l if l[1] < q[1] else q; X = f.cols([lead[0]], h); c = f.lin(X)[1]; res = f.m - X @ c; m0 = f.m; k = 0; other = q if lead is l else l; A = f.swing(c, h, (1,)); n = f.O.shape[1]
        for _ in range(sims):
            p = rng.uniform(); f.m = f.O @ c[:n] + A / 2 * np.cos(2 * np.pi * (other[0] * f.x + p)) + (.15 * A * np.cos(2 * np.pi * (2 * other[0] * f.x + 2 * p + .08))) + res * np.sqrt(len(res) / max(3, len(res) - X.shape[1])) * rng.choice([-1, 1], f.nights)[f.night]; x, y = g((1.9126, 1.9138))[1], g((1.9236, 1.9246))[1]; k += ((x - y) if lead is q else (y - x)) >= abs(l[1] - q[1])
        f.m = m0; O.append(dict(telescopes=names, start=a, end=b, points=len(f.m), nights=f.nights, chi2_no_wave=round(none, 1), chi2_loud=round(l[1], 1), chi2_quiet=round(q[1], 1), better='loud' if lead is l else 'quiet', swing=round(A, 2), by_chance=round(k / sims, 4))); print(O[-1], flush=True)
    write('gap.csv', O)

def write(n, O):
    with open(os.path.join(HERE, n), 'w', newline='') as f: w = csv.DictWriter(f, list(O[0])); w.writeheader(); w.writerows(O)

if __name__ == '__main__':
    for n in sys.argv[1:]: globals()[n]()
