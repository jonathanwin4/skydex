"""Fits the slow beat and the two fast beats together in every table of this folder (needs numpy).
python3 measure.py swings | sums | limits | alias | tess      each part writes its own table"""
import csv, os, sys
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); year = lambda t: 2000 + (np.asarray(t) - 51544.5) / 365.25
SLOW, OLD, NEW = (1 / .4605, 1 / .4555), (1 / .3354, 1 / .3333), (1 / .3413, 1 / .3390)          # search ranges, beats per day
SCALE = {'zr': 1.48, '_o': 1.42}                                                                  # red and orange swings to green light
WINDOWS = [2017.45, 2018.2, 2018.65, 2019.2, 2019.62, 2019.82, 2020.25, 2020.65, 2021.25, 2022.25, 2023.25, 2024.25, 2025.25, 2026.25, 2027]
rng = np.random.default_rng(7)

def load(name):
    if '+' in name: return [np.concatenate(z) for z in zip(*map(load, name.split('+')))]
    R = list(csv.DictReader(open(os.path.join(HERE, name + '.csv')))); t = np.array([float(r['time']) for r in R]); m = np.array([float(r['mag']) for r in R]); e = np.array([float(r['err']) for r in R]); b = np.array([r['series'] for r in R])
    for u in np.unique(b): m[b == u] -= np.median(m[b == u])
    k = (abs(m) < (1.5 if name == 'catalina' else 1.0)) & (e < .25)
    s = np.array([next((v for q, v in SCALE.items() if q in u), 1.0) for u in b]); return t[k], (m * s)[k], (e * s)[k], b[k]

def cut(d, a, b): k = (year(d[0]) >= a) & (year(d[0]) < b); return [x[k] for x in d]
def wave(x, f, h=1): return np.stack([g(2 * np.pi * j * f * x) for j in range(1, h + 1) for g in (np.cos, np.sin)], 1)

class Fit:
    def __init__(s, t, m, e, b):
        s.t0 = t.mean(); s.x = t - s.t0; s.m = m; s.w = 1 / np.hypot(e, .05); u, i = np.unique(b, return_inverse=True); s.O = np.eye(len(u))[i]; s.T = max(np.ptp(t), 30); s.night = np.unique(np.floor(t), return_inverse=True)[1]; s.nights = s.night.max() + 1
    def lin(s, X): c = np.linalg.lstsq(X * s.w[:, None], s.m * s.w, rcond=None)[0]; r = (s.m - X @ c) * s.w; return r @ r, c
    def scan(s, K, R, h=1, step=.12):
        """chi2 of one more wave beside the columns K, over the range R"""
        Q = np.linalg.qr(K * s.w[:, None])[0]; r = s.m * s.w; r = r - Q @ (Q.T @ r); F = np.arange(R[0], R[1] + 1e-9, step / s.T); o = []
        for f in F: B = wave(s.x, f, h) * s.w[:, None]; B = B - Q @ (Q.T @ B); c = np.linalg.lstsq(B, r, rcond=None)[0]; o.append(((r - B @ c) ** 2).sum())
        i = int(np.argmin(o)); return F[i], o[i]
    def run(s, R, hs):
        """all waves together, every period open within its range, three starting orders"""
        n = len(R); best = None
        for first in range(n):
            F = [None] * n; last = 1e99; order = [first] + [j for j in range(n) if j != first]
            for _ in range(5):
                for i in order: F[i], r = s.scan(np.hstack([s.O] + [wave(s.x, F[j], hs[j]) for j in range(n) if j != i and F[j]]), R[i], hs[i])
                if last - r < 1e-3 * r: break
                last = r
            if best is None or r < best[0]: best = r, list(F)
        s.F = best[1]; s.X = np.hstack([s.O] + [wave(s.x, f, h) for f, h in zip(s.F, hs)]); s.chi, s.c = s.lin(s.X); s.res = s.m - s.X @ s.c; return s
    def swings(s, c, hs):
        o = []; k = s.O.shape[1]
        for h in hs: o.append(2 * np.hypot(c[k], c[k + 1])); k += 2 * h
        return np.array(o)
    def flipped(s): return s.res * np.sqrt(len(s.m) / max(3, len(s.m) - s.X.shape[1] - 5)) * rng.choice([-1, 1], s.nights)[s.night]   # leftovers, sign drawn night by night
    def extra(s, K, R): f, _ = s.scan(K, R, 1, .2); c = s.lin(np.hstack([K, wave(s.x, f)]))[1]; return 2 * np.hypot(c[-2], c[-1]), f

def fitted(d, a, b, R, hs):
    q = cut(d, a, b); f = Fit(*q).run(R, hs); k = abs(f.res) < 4.5 * 1.4826 * np.median(abs(f.res)); return Fit(*[x[k] for x in q]).run(R, hs)

def swings(sims=200):
    O = []
    for name in ('ztf', 'atlas'):
        d = load(name)
        for a, b in [(2018.2, 2019.2)] + list(zip(WINDOWS[:-1], WINDOWS[1:])):
            if len(cut(d, a, b)[0]) < 30: continue
            hs = [2, 1, 1]; f = fitted(d, a, b, [SLOW, OLD, NEW], hs); A = f.swings(f.c, hs); by = [np.where(f.night == i)[0] for i in range(f.nights)]; B = []
            for _ in range(sims): i = np.concatenate([by[j] for j in rng.integers(f.nights, size=f.nights)]); c = np.linalg.lstsq(f.X[i] * f.w[i, None], (f.m * f.w)[i], rcond=None)[0]; B.append(f.swings(c, hs))
            V = np.linalg.pinv((f.X * f.w[:, None]).T @ (f.X * f.w[:, None])) * f.chi / (len(f.m) - f.X.shape[1] - 3); k = f.O.shape[1]; form = [2 * np.sqrt((V[j, j] + V[j + 1, j + 1]) / 2) for j in (k, k + 4, k + 6)]; E = np.maximum(np.std(B, 0), form)
            lead = 1 if A[1] > A[2] else 2; keep = np.r_[0:k + 4, k + 2 + 2 * lead, k + 3 + 2 * lead]; K = f.X[:, keep]; mod = K @ f.c[keep]; m0 = f.m; N = []
            for _ in range(sims): f.m = mod + f.flipped(); N.append(f.extra(K, NEW if lead == 1 else OLD)[0])
            f.m = m0; eP = [np.sqrt(6) / np.pi / f.T * e / x / g ** 2 for e, x, g in zip(E, A, f.F)]
            O.append(dict(telescope=name, start=a, end=b, mean_year=round(year(f.t0), 2), points=len(f.m), nights=f.nights, slow_period=round(1 / f.F[0], 5), slow=round(A[0], 3), slow_err=round(E[0], 3), old_period=round(1 / f.F[1], 5), old_period_err=round(eP[1], 5), old=round(A[1], 3), old_err=round(E[1], 3), new_period=round(1 / f.F[2], 5), new_period_err=round(eP[2], 5), new=round(A[2], 3), new_err=round(E[2], 3), chance95_of_weaker=round(np.percentile(N, 95), 3))); print(O[-1], flush=True)
    write('swings.csv', O)

def sums():
    """waves at the sum of the slow and each fast beat, and neighbours of the beats 0.050 per day away, against 200 other places"""
    O = []; D = .0503; both = [(1 / .4600, 1 / .4565), (1 / .3347, 1 / .3338), (1 / .3410, 1 / .3398)]
    for name in ('ztf', 'atlas'):
        d = load(name)
        for lab, a, b, R in (('old beat rules', 2018.2, 2019.2, both[:2]), ('both', 2019.2, 2020.25, both), ('new beat rules', 2020.65, 2022.25, [both[0], both[2]]), ('new beat rules', 2023.25, 2026, [both[0], (1 / .3400, 1 / .3396)])):
            hs = [2] + [2 if len(R) == 2 else 1] * (len(R) - 1); f = fitted(d, a, b, R, hs); F = f.F; near = lambda u: f.extra(f.X, (u - .0015, u + .0015)); echo = [abs(x + n * y + z * 1.0027379) for x in F for y in F for n in (-1, 0, 1) for z in (-2, -1, 0, 1, 2)]; ref = []
            while len(ref) < 200:
                u = rng.uniform(1.6, 5.6)
                if min(abs(u - q) for q in echo) > .02: ref.append(near(u)[0])
            ask = [('slow + fast' + (' (old)' if g > 2.96 else ' (new)'), F[0] + g) for g in F[1:]] + [('slow + 0.050', F[0] + D), ('slow - 0.050', F[0] - D)] + ([('old + 0.050', F[1] + D)] if F[1] > 2.96 else []) + ([('new - 0.050', F[-1] - D)] if F[-1] < 2.96 else [])
            for n, u in ask: s, v = near(u); O.append(dict(telescope=name, start=a, end=b, state=lab, wave=n, expected=round(u, 4), found=round(v, 4), swing=round(s, 3), stronger_elsewhere=sum(x >= s for x in ref), places=200, elsewhere95=round(np.percentile(ref, 95), 3))); print(O[-1], flush=True)
    write('sums.csv', O)

def limits(sims=200):
    """how strong could a fast beat be and still look as weak as seen? planted with random phase and period, period open again in the fit"""
    J = [('ztf', a, b, 'old', [SLOW, NEW], [2, 1]) for a, b in zip(WINDOWS[8:12], WINDOWS[9:13])] + [('atlas', a, b, 'old', [SLOW, NEW], [2, 1]) for a, b in zip(WINDOWS[8:14], WINDOWS[9:])] + [('ztf', 2025.25, 2025.76, 'old', [SLOW, NEW], [2, 1]), ('atlas', 2025.25, 2025.76, 'old', [SLOW, NEW], [2, 1]), ('ztf', 2018.2, 2018.65, 'new', [SLOW, OLD], [2, 1]), ('atlas', 2017.45, 2018.2, 'new', [SLOW, OLD], [2, 1]), ('gaia_dr4+atlas', 2014.5, 2015.95, 'new', [SLOW, OLD], [2, 1]), ('gaia_dr4+atlas', 2014.5, 2015.95, 'old', [SLOW, NEW], [2, 1]), ('gaia_dr4+atlas', 2016.5, 2017.2, 'new', [SLOW, OLD], [2, 1]), ('gaia_dr4+atlas', 2016.5, 2017.2, 'old', [SLOW, NEW], [2, 1]), ('gaia_dr4', 2014.5, 2020.1, 'new', [SLOW, OLD], [2, 1]), ('gaia_dr4', 2014.5, 2020.1, 'old', [SLOW, NEW], [2, 1])] + [('catalina', a, b, w, [(1 / .4584, 1 / .4579)], [3]) for a, b in ((2005, 2014), (2005, 2008), (2008, 2010.6), (2010.6, 2014)) for w in ('old', 'new')]; O = []
    for name, a, b, w, R, hs in J:
        T = OLD if w == 'old' else NEW; f = Fit(*cut(load(name), a, b)).run(R, hs); K = f.X; f.c0 = f.c; mod = K @ f.c; seen, u = f.extra(K, T); c = f.lin(np.hstack([K, wave(f.x, u)]))[1]; f.res = f.m - np.hstack([K, wave(f.x, u)]) @ c; N = []
        for _ in range(sims): f.m = mod + f.flipped(); N.append(f.extra(K, T)[0])
        lim = None
        for A in (.03, .04, .05, .06, .07, .08, .09, .1, .12, .14, .16, .18, .2, .25, .3, .35, .4, .5):
            if A < seen * .8: continue
            k = 0
            for _ in range(sims): f.m = mod + f.flipped() + A / 2 * np.cos(2 * np.pi * (rng.uniform(*T) * f.x + rng.uniform())); k += f.extra(K, T)[0] <= seen
            if k <= .05 * sims: lim = A; break
        O.append(dict(telescope=name, start=a, end=b, fast_beat=w, points=len(f.m), nights=f.nights, slow=round(f.swings(f.c0, hs)[0], 3), seen=round(seen, 3), period=round(1 / u, 5), by_chance=np.mean(np.array(N) >= seen), chance95=round(np.percentile(N, 95), 3), limit95=lim)); print(O[-1], flush=True)
    write('limits.csv', O)

def alias(sims=200):
    """one fast beat planted on the real dates: how often does the fit prefer the other one?"""
    O = []
    for name in ('ztf', 'atlas'):
        d = load(name)
        for a, b, lead in ((2018.2, 2019.2, 'old'), (2020.65, 2021.25, 'new'), (2021.25, 2022.25, 'new')):
            f = Fit(*cut(d, a, b)).run([SLOW, OLD, NEW], [2, 1, 1]); A = f.swings(f.c, [2, 1, 1]); w = 0; m0 = f.m
            for _ in range(sims):
                f.m = A[0] / 2 * np.cos(2 * np.pi * (f.F[0] * f.x + rng.uniform())) + A[1 if lead == 'old' else 2] / 2 * np.cos(2 * np.pi * (rng.uniform(*(OLD if lead == 'old' else NEW)) * f.x + rng.uniform())) + f.flipped(); K = np.hstack([f.O, wave(f.x, f.F[0], 2)]); w += (f.scan(K, OLD, 1, .2)[1] < f.scan(K, NEW, 1, .2)[1]) != (lead == 'old')
            O.append(dict(telescope=name, start=a, end=b, planted=lead, trials=sims, other_beat_preferred=w)); print(O[-1], flush=True)
    write('alias.csv', O)

def tess(sims=300):
    """three waves in every TESS sector (electrons per second); chance = one more wave of the same search width elsewhere;
    single = how strong the weaker fast beat comes out when only the other one is planted (leftovers moved in half-day blocks)"""
    R = list(csv.DictReader(open(os.path.join(HERE, 'tess.csv')))); O = []
    for sec in ('17', '57', '84'):
        t = np.array([float(r['time']) for r in R if r['sector'] == sec]); y = np.array([float(r['flux']) for r in R if r['sector'] == sec]); f = Fit(t, y, np.full(len(t), 1e-9), np.array(['T'] * len(t))); f.T = np.ptp(t); near = [(1 / p - .35 / f.T, 1 / p + .35 / f.T) for p in (.4580, .33428, .3400)]
        f.run(near, [1, 1, 1]); A = f.swings(f.c, [1, 1, 1]); w = .35 / f.T; N = []; tot = f.lin(f.O)[0]; share = [1 - f.lin(np.hstack([f.O] + [wave(f.x, f.F[i]) for i in k]))[0] / tot for k in ((0, 1), (0, 2), (0, 1, 2))]
        while len(N) < 200:
            u = rng.uniform(1.4, 6)
            if min(abs(u - q) for q in list(f.F) + [f.F[0] + f.F[1], f.F[0] + f.F[2]]) > 1.5 / f.T: N.append(f.extra(f.X, (u - w, u + w))[0])
        lead = 1 if A[1] > A[2] else 2; keep = [0, 1, 2, 1 + 2 * lead, 2 + 2 * lead]; mod = f.X[:, keep] @ f.c[keep]; m0 = f.m; B = np.floor((t - t[0]) * 2).astype(int); G = [np.where(B == b)[0] for b in np.unique(B)]; Z = []
        for _ in range(sims): z = np.concatenate([f.res[G[i]] for i in rng.permutation(len(G))]); f.m = mod + z; Z.append(f.extra(f.X[:, keep], near[3 - lead])[0])
        f.m = m0; O.append(dict(sector=sec, mean_year=round(year(f.t0), 2), points=len(t), days=round(f.T, 1), slow_period=round(1 / f.F[0], 4), slow=round(A[0], 2), old_period=round(1 / f.F[1], 4), old=round(A[1], 2), new_period=round(1 / f.F[2], 4), new=round(A[2], 2), chance95=round(np.percentile(N, 95), 2), chance_max=round(max(N), 2), single_beat_max=round(max(Z), 2), share_slow_old=round(share[0], 3), share_slow_new=round(share[1], 3), share_all=round(share[2], 3))); print(O[-1], flush=True)
    write('tess_waves.csv', O)

def write(n, O):
    with open(os.path.join(HERE, n), 'w', newline='') as f: w = csv.DictWriter(f, list(O[0])); w.writeheader(); w.writerows(O)

if __name__ == '__main__': {'swings': swings, 'sums': sums, 'limits': limits, 'alias': alias, 'tess': tess}[sys.argv[1]]()
