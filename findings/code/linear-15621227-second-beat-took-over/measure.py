"""Measures the three beats of LINEAR 15621227 in every light curve of this folder (needs numpy).
python3 measure.py factors | seasons | steady | earlier | tests | sums | mirror      each part writes its own table(s)"""
import csv, os, sys
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); year = lambda t: 2000 + (np.asarray(t) - 51544.5) / 365.25; season = lambda t: np.floor(year(t) + .12).astype(int)
OLD, NEW, SMALL = 1 / .28278, 1 / .28807, 1 / .28706                       # beats per day
OPEN = .0020                                                                # every frequency is free within this distance (0.0002 days in period)
REF = 59700.                                                                # date for the phases, May 2022
GREEN = {'zg': 1., 'zr': 1.42, 'zi': 1.88, ' c': 1.20, ' o': 1.58}          # full height of a wave in each filter to green light (ZTF g), from "factors"
rng = np.random.default_rng(15)

def load(name, scale=True, star=None):
    R = [r for r in csv.DictReader(open(os.path.join(HERE, name + '.csv'))) if star is None or r['gaia_dr3'] == star]
    t, m, e = (np.array([float(r[k]) for r in R]) for k in ('time', 'mag', 'err')); b = np.array([r['series'] for r in R])
    for u in np.unique(b): m[b == u] -= np.median(m[b == u])
    k = (abs(m) < .6) & (e < .12); s = np.array([next((v for q, v in GREEN.items() if q in u), 1.) for u in b]) if scale else np.ones(len(b)); return t[k], (m * s)[k], (e * s)[k], b[k]
cut = lambda d, k: [x[k] for x in d]

class Fit:
    """three beats (the two strong ones with one overtone) and one zero point per series; frequencies open"""
    H = (2, 2, 1)
    def __init__(s, t, m, e, b, F=(OLD, NEW, SMALL), H=None, open_=OPEN):
        s.t, s.m, s.w = t, m, 1 / np.hypot(e, .03); s.t0 = t.mean(); s.x = t - s.t0; s.F0 = np.array(F); s.H = H or s.H[:len(F)]; s.dF = open_; u, i = np.unique(b, return_inverse=True); s.O = np.eye(len(u))[i]; s.k = len(u); s.night = np.unique(np.floor(t), return_inverse=True)[1]; s.nights = s.night.max() + 1; s.go(m)
    def cols(s, F): return np.hstack([s.O] + [np.stack([g(2 * np.pi * j * f * s.x) for j in range(1, h + 1) for g in (np.cos, np.sin)], 1) for f, h in zip(F, s.H)])
    def go(s, m, rounds=12):
        F = s.F0.copy(); W = s.w[:, None]
        for _ in range(rounds):                                             # Gauss-Newton: derivative of every beat with frequency as extra columns
            X = s.cols(F); c = np.linalg.lstsq(X * W, m * s.w, rcond=None)[0]; D = []; k = s.k
            for f, h in zip(F, s.H): D.append(sum(2 * np.pi * j * s.x * (-c[k + 2 * j - 2] * np.sin(2 * np.pi * j * f * s.x) + c[k + 2 * j - 1] * np.cos(2 * np.pi * j * f * s.x)) for j in range(1, h + 1))); k += 2 * h
            z = np.linalg.lstsq(np.hstack([X, np.stack(D, 1)]) * W, m * s.w, rcond=None)[0][-len(F):] if s.dF else np.zeros(len(F)); new = np.clip(F + z, s.F0 - s.dF, s.F0 + s.dF); done = abs(new - F).max() < 1e-7; F = new
            if done: break
        X = s.cols(F); c = np.linalg.lstsq(X * W, m * s.w, rcond=None)[0]; s.F, s.X, s.c, s.res = F, X, c, m - X @ c; k = s.k; A, P = [], []
        for f, h in zip(F, s.H): A.append(2 * np.hypot(c[k], c[k + 1])); P.append((np.arctan2(-c[k + 1], c[k]) / 2 / np.pi + f * (REF - s.t0)) % 1); k += 2 * h
        s.A, s.P = np.array(A), np.array(P); return s
    def noise(s): return s.res0 * np.sqrt(len(s.m) / (len(s.m) - s.X.shape[1] - len(s.F))) * rng.choice([-1, 1], s.nights)[s.night]      # leftovers with a random sign per night
    def errors(s, sims=200):
        """artificial stars with the fitted beats on the same dates"""
        s.res0 = s.res.copy(); mod = s.m - s.res; A, F = s.A, s.F; Z = [(lambda q: (q.A, q.F))(s.go(mod + s.noise())) for _ in range(sims)]; s.go(s.m); return np.std([z[0] for z in Z], 0), np.std([z[1] for z in Z], 0)

def fitted(d, **k):
    f = Fit(*d, **k); q = abs(f.res) < 4.5 * 1.4826 * np.median(abs(f.res)); return Fit(*cut(d, q), **k)

def factors():
    """how much smaller is the same wave in red light? one factor per season for all beats together; then cyan ATLAS light against green ZTF light"""
    O = []
    for name, ref, others in (('ztf', 'zg', ('zr', 'zi')), ('atlas', ' c', (' o',))):
        d = load(name, False); S = season(d[0]); fam = np.array([next(q for q in GREEN if q in u) for u in d[3]])
        for s in np.unique(S):
            for o in others:
                n = [((S == s) & (fam == q)).sum() for q in (ref, o)]
                if min(n) < 25: continue
                t, m, e, b = cut(d, (S == s) & ((fam == ref) | (fam == o))); r = np.array([o in u for u in b]); best = []
                G = np.arange(.35, 1.2, .01)
                for g in G: X = Fit(t, m, e, b, open_=0).cols((OLD, NEW, SMALL)); k = len(np.unique(b)); X[r, k:] *= g; w = 1 / np.hypot(e, .015); c = np.linalg.lstsq(X * w[:, None], m * w, rcond=None)[0]; best.append((((m - X @ c) * w) ** 2).sum())
                best = np.array(best); i = best.argmin(); O.append(dict(survey=name, season=s, light=o.strip() + ' / ' + ref.strip(), ratio=round(G[i], 2), images=sum(n)))
    A = {}
    for name in ('ztf', 'atlas'):
        d = load(name, False); S = season(d[0]); ref = 'zg' if name == 'ztf' else ' c'; s_ = np.array([next(v for q, v in GREEN.items() if q in u) for u in d[3]]) / GREEN[ref]; d = [d[0], d[1] * s_, d[2] * s_, d[3]]
        for s in range(2018, 2026): A[name, s] = fitted(cut(d, S == s)).A
    x = np.concatenate([A['atlas', s] for s in range(2018, 2026)]); y = np.concatenate([A['ztf', s] for s in range(2018, 2026)]); g = (x @ y) / (y @ y); O.append(dict(survey='atlas', season='2018-2025', light='c / zg', ratio=round(g, 3), images=len(x))); write('factors.csv', O)

def seasons():
    O = []
    for name in ('ztf', 'atlas'):
        d = load(name); S = season(d[0])
        for s in np.unique(S):
            if (S == s).sum() < 40: continue
            f = fitted(cut(d, S == s)); A, F = f.A, f.F; E, EF = f.errors(); mod = f.m - f.res; weak = int(A[1] < A[0]); mod0 = mod - f.X[:, f.k + 4 * weak:f.k + 4 * weak + 4] @ f.c[f.k + 4 * weak:f.k + 4 * weak + 4]; f.res0 = f.res.copy()
            N = [f.go(mod0 + f.noise()).A[weak] for _ in range(200)]; f.go(f.m)
            P = Fit(f.t, f.m, f.w ** -1, f.O.argmax(1).astype(str), open_=0).P                                                     # phases at the common periods
            T = np.ptp(f.t); G = np.arange(1., 5., .12 / T); o = []
            for g in G: X = np.hstack([f.O, np.c_[np.cos(2 * np.pi * g * f.x), np.sin(2 * np.pi * g * f.x)]]) * f.w[:, None]; c = np.linalg.lstsq(X, f.m * f.w, rcond=None)[0]; o.append(((f.m * f.w - X @ c) ** 2).sum())
            o = np.array(o); k = (G > 3.03) & (G < 4.)                                                    # 0.25 to 0.33 days; wide: 0.2 to 1 day, daily echoes included
            O.append(dict(survey=name, season=s, start=round(year(f.t.min()), 2), end=round(year(f.t.max()), 2), mean_year=round(year(f.t0), 2), images=len(f.t), nights=f.nights, old=round(A[0], 4), old_err=round(E[0], 4), new=round(A[1], 4), new_err=round(E[1], 4), small=round(A[2], 4), small_err=round(E[2], 4), chance95_of_weaker=round(np.percentile(N, 95), 4),
                          old_period=round(1 / F[0], 5), old_period_err=round(EF[0] / F[0] ** 2, 5), new_period=round(1 / F[1], 5), new_period_err=round(EF[1] / F[1] ** 2, 5), small_period=round(1 / F[2], 5), small_period_err=round(EF[2] / F[2] ** 2, 5), old_phase=round(P[0], 3), new_phase=round(P[1], 3), small_phase=round(P[2], 3), strongest_period=round(1 / G[k][int(np.argmin(o[k]))], 5), strongest_period_wide=round(1 / G[int(np.argmin(o))], 5), scatter_left=round(f.res.std(), 3))); print(O[-1], flush=True)
    write('seasons.csv', O)

def steady():
    O = []
    for star in ('4412776672680283008', '4412777016277259648'):
        d = load('atlas_steady_stars', True, star); S = season(d[0])
        for s in np.unique(S):
            if (S == s).sum() < 40: continue
            f = fitted(cut(d, S == s)); O.append(dict(gaia_dr3=star, season=s, images=len(f.t), at_old_period=round(f.A[0], 3), at_new_period=round(f.A[1], 3), at_small_period=round(f.A[2], 3)))
    write('steady_stars.csv', O)

def earlier():
    """LINEAR, Pan-STARRS and Gaia; Pan-STARRS factors from the template swings of J/AJ/153/204 (0.39, 0.28, 0.23, 0.19 in g, r, i, z), Gaia G from its own season in common with ATLAS"""
    O = []; K = {'g': 1., 'r': .39 / .28, 'i': .39 / .23, 'z': .39 / .19, 'y': .39 / .19}
    for name, a, b in (('linear', 2003, 2005.8), ('linear', 2006, 2008.6), ('linear', 2003, 2008.6), ('panstarrs', 2010, 2015), ('gaia_dr4', 2014.5, 2017.3), ('gaia_dr4', 2017.3, 2020.2)):
        t, m, e, s = load(name); k = (year(t) >= a) & (year(t) < b)
        if name == 'gaia_dr4': k &= s == 'g'; m = m * 1.28
        if name == 'panstarrs': g = np.array([K[u] for u in s]); m, e = m * g, e * g
        f = fitted([t[k], m[k], e[k], s[k]], H=(1, 1, 1), open_=.0006 if name != 'linear' else .0004); A, F = f.A, f.F; E, _ = f.errors(); T = np.ptp(f.t); G = np.arange(3.03, 4., .1 / T); o = []
        for g in G: X = np.hstack([f.O, np.c_[np.cos(2 * np.pi * g * f.x), np.sin(2 * np.pi * g * f.x)]]) * f.w[:, None]; c = np.linalg.lstsq(X, f.m * f.w, rcond=None)[0]; o.append(((f.m * f.w - X @ c) ** 2).sum())
        O.append(dict(survey=name, start=round(year(f.t.min()), 1), end=round(year(f.t.max()), 1), images=len(f.t), nights=f.nights, old=round(A[0], 4), old_err=round(E[0], 4), new=round(A[1], 4), new_err=round(E[1], 4), small=round(A[2], 4), small_err=round(E[2], 4), old_period=round(1 / F[0], 6), new_period=round(1 / F[1], 6), small_period=round(1 / F[2], 6), strongest_period=round(1 / G[int(np.argmin(o))], 5))); print(O[-1], flush=True)
    write('earlier.csv', O)

def tests(sims=200):
    """artificial stars on the real dates: (1) one beat alone, (2) three steady beats that never change. what does the fit report for the other beat?"""
    O = []
    for name in ('ztf', 'atlas', 'linear'):
        d = load(name); S = season(d[0]) if name != 'linear' else np.full(len(d[0]), 2006); few = dict(H=(1, 1, 1), open_=.0004) if name == 'linear' else {}
        for s in np.unique(S):
            if (S == s).sum() < 40: continue
            f = fitted(cut(d, S == s), **few); f.res0 = f.res.copy(); wave = lambda i, a: a / 2 * np.cos(2 * np.pi * ([OLD, NEW, SMALL][i] * f.x + rng.uniform())); r = {}
            for lab, amp in (('old alone', (.35, 0, .13)), ('new alone', (0, .35, .13)), ('steady', (.23, .05, .13))): r[lab] = np.array([f.go(sum(wave(i, a) for i, a in enumerate(amp) if a) + f.noise()).A for _ in range(sims)])
            O.append(dict(survey=name, season=s if name != 'linear' else '2003-2008', trials=sims, new_seen_when_only_old_planted_max=round(r['old alone'][:, 1].max(), 3), old_seen_when_only_new_planted_max=round(r['new alone'][:, 0].max(), 3), steady_old_min=round(r['steady'][:, 0].min(), 3), steady_new_max=round(r['steady'][:, 1].max(), 3), steady_new_leads=int((r['steady'][:, 1] > r['steady'][:, 0]).sum()))); print(O[-1], flush=True)
    write('tests.csv', O)

def sums(places=300):
    """further waves in linear light, where two separate stars in one pixel give no sum wave; every season has its own size of the three beats"""
    O = []; ask = {'old + new': OLD + NEW, 'twice old': 2 * OLD, 'twice new': 2 * NEW, 'old + small': OLD + SMALL, 'new + small': NEW + SMALL, 'old - (new - small)': OLD - NEW + SMALL, 'mirror of new about old': 2 * OLD - NEW, 'mirror of small about old': 2 * OLD - SMALL, 'mirror of old about new': 2 * NEW - OLD, 'mirror of small about new': 2 * NEW - SMALL}
    for name in ('ztf', 'atlas'):
        t, m, e, b = load(name, False); g = np.array([next(v for q, v in GREEN.items() if q in u) for u in b]); y = (1 - 10 ** (-.4 * m)) * 1.0857 * g; e = e * g; S = season(t)
        for a, z in ((2016, 2020), (2021, 2022), (2023, 2026)):
            k = np.isin(S, [s for s in range(a, z + 1) if (S == s).sum() >= 40]); T, Y, E, B, SS = t[k] - REF, y[k], e[k], np.char.add(b[k], S[k].astype(str)), S[k]; C = [(B[:, None] == np.unique(B)).astype(float)] + [np.c_[np.cos(2 * np.pi * f * T), np.sin(2 * np.pi * f * T)] * (SS == s)[:, None] for s in np.unique(SS) for f in (OLD, NEW, SMALL)]; w = 1 / np.hypot(E, .02); K = np.hstack(C)
            for _ in range(2): c = np.linalg.lstsq(K * w[:, None], Y * w, rcond=None)[0]; r = Y - K @ c; w = w * (abs(r) < 4.5 * 1.4826 * np.median(abs(r)))
            Q = np.linalg.qr(K * w[:, None])[0]; r = Y * w; r = r - Q @ (Q.T @ r)
            def at(f): X = np.c_[np.cos(2 * np.pi * f * T), np.sin(2 * np.pi * f * T)] * w[:, None]; X = X - Q @ (Q.T @ X); return 2 * np.hypot(*np.linalg.lstsq(X, r, rcond=None)[0])
            near = lambda f: max(at(f + x) for x in np.arange(-.0006, .00061, .0001)); ref = {}
            for lab, lo, hi in (('fast', 5.2, 8.8), ('slow', 2.2, 4.8)):
                ref[lab] = []
                while len(ref[lab]) < places:
                    f = rng.uniform(lo, hi)
                    if min(abs(f - (i * OLD + j * NEW + l * SMALL + q * 1.00274)) for i in range(-3, 4) for j in range(-3, 4) for l in range(-3, 4) for q in range(-5, 6) if abs(i) + abs(j) + abs(l) <= 3) > .008: ref[lab].append(near(f))
            for lab, f in ask.items(): v = near(f); R = ref['fast' if f > 5 else 'slow']; O.append(dict(survey=name, seasons=f'{a}-{z}', images=int((w > 0).sum()), wave=lab, beats_per_day=round(f, 4), height=round(v, 4), stronger_elsewhere=sum(x >= v for x in R), places=places, elsewhere95=round(np.percentile(R, 95), 4), elsewhere_max=round(max(R), 4)))
            print(name, a, z, [(o['wave'], o['height'], o['stronger_elsewhere']) for o in O[-len(ask):]], O[-1]['elsewhere_max'], flush=True)
    write('further_waves.csv', O)

def mirror(sims=200):
    """does the order of the two beats survive when the mirror waves (2 old - new, 2 new - old) join the fit? and with three more waves beside the small beat"""
    O = []
    for name in ('ztf', 'atlas', 'linear', 'panstarrs', 'gaia_dr4'):
        t, m, e, b = load(name)
        if name in ('ztf', 'atlas'): S = season(t); parts = [(s, S == s) for s in np.unique(S) if (S == s).sum() >= 40]; H = (2, 2, 1)
        else:
            y = year(t); H = (1, 1, 1); parts = {'linear': [('2003-2005', y < 2006), ('2006-2008', y >= 2006), ('2003-2008', y > 0)], 'panstarrs': [('2010-2014', y > 0)], 'gaia_dr4': [('2014-2017', (y < 2017.3) & (b == 'g')), ('2017-2020', (y >= 2017.3) & (b == 'g'))]}[name]; g = np.array([dict(g=1., r=.39 / .28, i=.39 / .23, z=.39 / .19, y=.39 / .19).get(u, 1.) if name == 'panstarrs' else 1.28 if name == 'gaia_dr4' else 1. for u in b]); m, e = m * g, e * g
        for s, k in parts:
            f = fitted(cut((t, m, e, b), k), H=H, open_=OPEN if name in ('ztf', 'atlas') else .0004 if name == 'linear' else .0006); d = (f.t, f.m, 1 / f.w, f.O.argmax(1).astype(str)); a, n, c = f.F; q = Fit(*d, F=(a, n, c, 2 * a - n, 2 * n - a), H=H + (1, 1), open_=0); z = Fit(*d, F=(a, n, c, 2 * a - n, 2 * n - a, a - n + c, 2 * n - c, 2 * a - c), H=H + (1,) * 5, open_=0); E, _ = q.errors(sims)
            O.append(dict(survey=name, season=s, old=round(f.A[0], 4), new=round(f.A[1], 4), old_with_mirrors=round(q.A[0], 4), old_err=round(E[0], 4), new_with_mirrors=round(q.A[1], 4), new_err=round(E[1], 4), mirror_above_old=round(q.A[3], 4), mirror_err=round(E[3], 4), mirror_below_new=round(q.A[4], 4), mirror_below_err=round(E[4], 4), old_with_five_waves=round(z.A[0], 4), new_with_five_waves=round(z.A[1], 4))); print(' '.join(f'{v}' for v in O[-1].values()), flush=True)
            if name not in ('ztf', 'atlas'): O[-1].update(faint_wave_below_new='', stronger_elsewhere='', places=''); continue
            more = (a - n + c, 2 * n - c, a + n); at = lambda u: Fit(*d, F=(a, n, c) + more + (u,), H=H + (1,) * 4, open_=0).A[-1]; v = at(2 * NEW - OLD); R = []           # the mirror place below the new beat against 300 others, side beats of the small one and sum wave taken out
            while len(R) < 300:
                u = rng.uniform(3.2, 3.8)
                if min(abs(u - (i * OLD + j * NEW + (1 - i - j) * SMALL)) for i in range(-3, 4) for j in range(-3, 4) if abs(i) + abs(j) + abs(1 - i - j) <= 5) > .006: R.append(at(u))
            O[-1].update(faint_wave_below_new=round(v, 4), stronger_elsewhere=int((np.array(R) >= v).sum()), places=300)
    write('mirror.csv', O)

def write(n, O):
    with open(os.path.join(HERE, n), 'w', newline='') as f: w = csv.DictWriter(f, list(O[0]), lineterminator='\n'); w.writeheader(); w.writerows(O)

if __name__ == '__main__': {'factors': factors, 'seasons': seasons, 'steady': steady, 'earlier': earlier, 'tests': tests, 'sums': sums, 'mirror': mirror}[sys.argv[1]]()
