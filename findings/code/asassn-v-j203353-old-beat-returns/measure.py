"""Makes swings.csv, strongest.csv, planted.csv, phases.csv, side_waves.csv, tess_waves.csv and (with the light of the ATLAS neighbours) neighbours.csv.
python3 measure.py [atlas_neighbours_light.csv]     numpy only, one core, a few minutes"""
import csv, os, sys
os.environ.setdefault('OPENBLAS_NUM_THREADS', '1'); os.environ.setdefault('VECLIB_MAXIMUM_THREADS', '1')
import numpy as np
H = os.path.dirname(os.path.abspath(__file__)); rng = np.random.default_rng(2033)
OLD, NEW, THIRD = .33296, .31939, .32718                                    # the three beats in days
RANGE = ((.3328, .3331), (.3193, .3195), (.3270, .3274))                    # every period is open within these limits
SCALE = {'zr': 1.41, 'zi': 1.82, '_c': 1.14, '_o': 1.50, 'V_': 1.36, 'G': 1.25, 'ps1_r': 1.41, 'ps1_i': 1.82, 'ps1_z': 1.97, 'ps1_y': 2.03}   # to green light, see README
SOFT = {'harvard': .12, 'gaia_dr4': .01}                                    # added to the errors in square, others .02 mag
FLOOR = .015                                                                # no error of a swing below this
year = lambda t: 2000 + (np.asarray(t) - 51544.5) / 365.25
scale = lambda s: next((v for k, v in SCALE.items() if s.startswith(k) or s.endswith(k)), 1.)

def load(name, path=None):
    R = list(csv.DictReader(open(path or os.path.join(H, name + '.csv')))); t, m, e = (np.array([float(r[k]) for r in R]) for k in ('time', 'mag', 'err')); s = np.array([r['series'] for r in R]); k = np.array([scale(x) for x in s])
    for u in np.unique(s): m[s == u] -= np.median(m[s == u])
    m, e = m * k, e * k; q = (abs(m) < 1) & (e < (.45 if 'harvard' in name else .2)); o = np.argsort(t[q], kind='stable'); return [x[q][o] for x in (t, m, 1 / (e ** 2 + SOFT.get(name, .02) ** 2), s)]
cut = lambda d, a, b: [x[(year(d[0]) >= a) & (year(d[0]) < b)] for x in d]

def fit(t, m, w, s, start=(OLD, NEW, THIRD), rounds=2):
    """all three beats together, one zero point per series; swings (full heights), periods, leftovers"""
    T = max(np.ptp(t), 20); S = np.unique(s); r = np.sqrt(w); Z = np.array([(s == x).astype(float) for x in S]).T * r[:, None]; y = m * r; a = 2 * np.pi * (t - t.mean()); wave = lambda f: np.c_[np.cos(a * f) * r, np.sin(a * f) * r]
    F = [1 / p for p in start]; V = [wave(f) for f in F]
    for _ in range(rounds):
        for j, (lo, hi) in enumerate(RANGE):
            Q = np.linalg.qr(np.c_[(Z,) + tuple(V[i] for i in range(3) if i != j)])[0]; yy = y - Q @ (Q.T @ y); g = np.linspace(1 / hi, 1 / lo, max(3, int(np.ceil((1 / lo - 1 / hi) * T / .12)) + 1))
            for _ in range(2):
                p = []
                for f in g: X = wave(f); X = X - Q @ (Q.T @ X); v = X.T @ yy; p.append(v @ np.linalg.solve(X.T @ X, v))
                f = g[int(np.argmax(p))]; d = g[1] - g[0] if len(g) > 1 else 0; g = np.unique(np.clip(f + d * np.array([-.66, -.33, 0, .33, .66]), 1 / hi, 1 / lo))
            F[j] = f; V[j] = wave(f)
    X = np.c_[(Z,) + tuple(V)]; c = np.linalg.lstsq(X, y, rcond=None)[0]; n = len(S); return np.array([2 * np.hypot(*c[n + 2 * i:n + 2 * i + 2]) for i in range(3)]), F, (y - X @ c) / r

def clean(d):
    t, m, w, s = d; u, n = np.unique(s, return_counts=True); k = np.isin(s, u[n >= 5])
    for _ in range(4):
        a, F, r = fit(t[k], m[k], w[k], s[k]); bad = abs(r) > 4.5 * 1.4826 * np.median(abs(r))
        if not bad.any(): break
        i = np.where(k)[0]; k[i[bad]] = False
    return [x[k] for x in d], a, F, r

def star(t, swings, F, r, night):
    """artificial star: given steady swings, random phases, leftovers of whole nights drawn at random"""
    N = np.unique(night); e = np.zeros(len(t)); ix = {x: np.where(night == x)[0] for x in N}
    for x in N: j = ix[rng.choice(N)]; e[ix[x]] = r[rng.choice(j, len(ix[x]))] * rng.choice([-1, 1])
    return e + sum(a / 2 * np.cos(2 * np.pi * f * (t - t.mean()) + rng.uniform(0, 2 * np.pi)) for a, f in zip(swings, F))

def season(d, n=300):
    (t, m, w, s), a, F, r = clean(d); night = np.floor(t).astype(int); O = np.array([fit(t, star(t, a, F, r, night), w, s)[0] for _ in range(n)])
    C = [np.percentile([fit(t, star(t, [0 if i == j else a[i] for i in range(3)], F, r, night), w, s)[0][j] for _ in range(n)], 95) for j in range(3)]
    return dict(points=len(t), nights=len(np.unique(night)), mean_year='%.2f' % year(t).mean(), **{f'{k}{q}': '%.*f' % (9 if q == '_period' else 4, v) for i, k in enumerate(('old', 'new', 'third')) for q, v in (('', a[i]), ('_err', max(FLOOR, O[:, i].std())), ('_chance95', C[i]), ('_period', 1 / F[i]))})

def blind(d, lo=.28, hi=.38):
    """one wave, one zero point per series: the period that explains most of the light changes"""
    t, m, w, s = d; u, n = np.unique(s, return_counts=True); k = np.isin(s, u[n >= 5]); t, m, w, s = t[k], m[k], w[k], s[k]; r = np.sqrt(w); Q = np.linalg.qr(np.array([(s == x).astype(float) for x in np.unique(s)]).T * r[:, None])[0]; y = m * r; y = y - Q @ (Q.T @ y); a = 2 * np.pi * (t - t.mean()); best = (0, 0)
    for f in np.arange(1 / hi, 1 / lo, .12 / max(np.ptp(t), 40)): X = np.c_[np.cos(a * f) * r, np.sin(a * f) * r]; X = X - Q @ (Q.T @ X); v = X.T @ y; best = max(best, (v @ np.linalg.solve(X.T @ X, v) / (y @ y), f))
    return 1 / best[1], best[0]
def write(name, R): c = csv.DictWriter(open(os.path.join(H, name), 'w', newline=''), list(R[0])); c.writeheader(); c.writerows(R); print(name, len(R), flush=True)

D = {n: load(n) for n in ('harvard', 'panstarrs', 'asassn', 'gaia_dr4', 'ztf', 'atlas')}; Y = [(2015.3, 2016.15)] + [(y + .15, y + 1.15) for y in range(2016, 2027)]
W = [('harvard', w) for w in ((1890, 1925), (1925, 1935), (1935, 1942), (1942, 1956), (1965, 1990))] + [('panstarrs', (2009, 2015))] + [('asassn', w) for w in ((2013.5, 2015.15), *Y[:3], (2018.15, 2019))] + [('gaia_dr4', w) for w in ((2014.5, 2016.1), (2016.1, 2019))] + [('ztf', w) for w in Y[3:11]] + [('atlas', w) for w in Y]
if __name__ == '__main__':
    lab = lambda n, w, r: dict(telescope=n, start='%g' % w[0], end='%g' % w[1], **r); A = [lab(n, (2015.15, 2016.15) if n == 'asassn' and w[0] == 2015.3 else w, season(cut(D[n], *((2015.15, 2016.15) if n == 'asassn' and w[0] == 2015.3 else w)))) for n, w in W]; write('swings.csv', A)
    x = {(r['telescope'], r['start']): r for r in A}; p = [(float(x['asassn', y][k]) / SCALE['V_'], float(x['atlas', y][k])) for y in ('2016.15', '2017.15', '2018.15') for k in ('old', 'new', 'third')]; print('ASAS-SN to ATLAS: factor %.2f' % (sum(a * b for a, b in p) / sum(a * a for a, b in p)))
    write('strongest.csv', [lab(n, w, dict(zip(('period', 'share_explained'), ('%.5f' % (q := blind(cut(D[n], *w)))[0], '%.2f' % q[1])))) for n, w in [('harvard', (1935, 1942)), ('harvard', (1942, 1956)), ('panstarrs', (2009, 2015)), ('asassn', (2013.5, 2016.15)), ('asassn', (2017.15, 2019)), ('gaia_dr4', (2014.5, 2016.1)), ('gaia_dr4', (2016.1, 2019))] + [('ztf', w) for w in Y[3:11]] + [('atlas', w) for w in Y]])
    # plates: brightness values dealt out anew among the dates
    d = cut(D['harvard'], 1935, 1942); b = blind(d)[1]; q = [blind([d[0], rng.permutation(d[1]), d[2], d[3]])[1] for _ in range(100)]; print('plates 1935-1942, dealt anew: best share %.2f against %.2f' % (max(q), b))
    # can the dates fake a change of the lead? steady stars with the mean swings of two seasons
    O = [dict(telescope='harvard, dealt anew', season_1='1935', season_2='1942', trials=100, seen='%.3f' % b, largest_by_chance='%.3f' % max(q), as_large=sum(v >= b for v in q))]
    for n, u, v in (('asassn', (2013.5, 2015.15), (2018.15, 2019)), ('atlas', Y[1], Y[3]), ('gaia_dr4', (2014.5, 2016.1), (2016.1, 2019)), ('ztf', Y[6], Y[10]), ('atlas', Y[6], Y[10]), ('atlas', Y[6], Y[11])):
        P = [clean(cut(D[n], *k)) for k in (u, v)]; mean = (P[0][1] + P[1][1]) / 2; lead = lambda a: a[0] - a[1]; seen = lead(P[1][1]) - lead(P[0][1]); G = [abs(np.subtract(*[lead(fit(d[0], star(d[0], mean, F, r, np.floor(d[0]).astype(int)), d[2], d[3])[0]) for d, a, F, r in P])) for _ in range(500)]
        O.append(dict(telescope=n, season_1='%g' % u[0], season_2='%g' % v[0], trials=500, seen='%.3f' % seen, largest_by_chance='%.3f' % max(G), as_large=int(sum(g >= abs(seen) for g in G))))
    write('planted.csv', O)
    # clock of the beats against steady periods, ZTF and ATLAS together, half a season at a time
    J = [np.concatenate(x) for x in zip(D['ztf'], D['atlas'])]; J = [x[np.argsort(J[0], kind='stable')] for x in J]; FIX = (1 / .33294, 1 / .31939, 1 / .32718); O = []; last = None; E = [2015.3, 2016.15, 2017.15, 2017.7] + [z for y in range(2018, 2027) for z in (y + .15, y + .6)] + [2027.15]
    def fixed(d, F, t0):
        t, m, w, s = d; S = np.unique(s); r = np.sqrt(w); X = np.array([(s == x).astype(float) for x in S] + [h(2 * np.pi * f * (t - t0)) for f in F for h in (np.cos, np.sin)]).T; k = np.ones(len(t), bool)
        for _ in range(4): c = np.linalg.lstsq(X[k] * r[k, None], m[k] * r[k], rcond=None)[0]; z = m - X @ c; k = abs(z) < 4.5 * 1.4826 * np.median(abs(z[k]))
        return c[len(S):], [x[k] for x in d], z[k]
    for a, b in zip(E[:-1], E[1:]):
        c, k, z = fixed(cut(J, a, b), FIX, 59000); p = [np.arctan2(c[2 * i + 1], c[2 * i]) / (2 * np.pi) for i in range(3)]; p = p if last is None else [q - round(q - l) for q, l in zip(p, last)]; last = p; O.append(dict(start='%g' % a, end='%g' % b, mean_year='%.2f' % year(k[0]).mean(), points=len(k[0]), old_swing='%.3f' % (2 * np.hypot(*c[:2])), old_phase='%.3f' % p[0], new_phase='%.3f' % p[1], third_phase='%.3f' % p[2]))
    write('phases.csv', O)
    # side waves at equal distances, and the strongest leftover wave, 2019 to 2023
    f, g, h = FIX; O = []; L = []
    for a, b in Y[4:9]: c, k, z = fixed(cut(J, a, b), FIX + (2 * g, 2 * h, g + h, 2 * f, f + g), 59000); L.append((k[0], z))
    t, z = (np.concatenate(x) for x in zip(*L)); amp = lambda q: 4 * abs(np.exp(-2j * np.pi * q * (t - 59000)) @ z) / len(t)
    for n, q in (('2 old - new', 2 * f - g), ('2 new - old', 2 * g - f), ('2 old - third', 2 * f - h), ('2 third - old', 2 * h - f), ('2 new - third', 2 * g - h), ('2 third - new', 2 * h - g)): O.append(dict(place=n, per_day='%.4f' % q, swing='%.4f' % max(amp(q + d) for d in np.arange(-.0012, .0012, .0001))))
    G = np.arange(1.2, 8, .0001); q = [amp(x) for x in G]; O.append(dict(place='strongest leftover, 1.2 to 8 per day', per_day='%.4f' % G[int(np.argmax(q))], swing='%.4f' % max(q))); write('side_waves.csv', O)
    # TESS: periods fixed; error of the ratio from leftovers shifted in time; sum waves against 45 other places
    T = list(csv.DictReader(open(os.path.join(H, 'tess.csv')))); O = []
    for sec in ('54', '81'):
        t, y = (np.array([float(r[k]) for r in T if r['sector'] == sec]) for k in ('time', 'flux')); F = [f, g, h, f + g, g + h, 2 * g, 2 * f, f + h, 2 * h]
        def tw(y, F): X = np.array([np.ones(len(t))] + [k(2 * np.pi * q * (t - t.mean())) for q in F for k in (np.cos, np.sin)]).T; c = np.linalg.lstsq(X, y, rcond=None)[0]; return np.array([2 * np.hypot(*c[1 + 2 * i:3 + 2 * i]) for i in range(len(F))]), X @ c
        a, M = tw(y, F); z = y - M; R = [tw(M + np.roll(z, rng.integers(48, len(t) - 48)), F)[0] for _ in range(300)]; e = max(tw(y, F + [q])[0][-1] for q in np.r_[np.arange(4.3, 5.7, .07), np.arange(6.5, 8.2, .07)])
        free = []                                                           # three waves with free periods, one after the other, then together
        for _ in range(3):
            u = np.arange(2.8, 3.4, .004); free.append(u[int(np.argmin([((y - tw(y, free + [q])[1]) ** 2).sum() for q in u]))])
            for step in (.004, .002, .001, .0005, .00025) * 2:
                for j in range(len(free)): free[j] = min((((y - tw(y, free[:j] + [q] + free[j + 1:])[1]) ** 2).sum(), q) for q in (free[j] - step, free[j], free[j] + step))[1]
        t0, t1 = (51544.5 + 365.25 * (year(q) - 2000) for q in (t.min() - 15, t.max() + 15)); d, ga, GF, gr = clean([x[(J[0] >= t0) & (J[0] < t1)] for x in J]); G = [fit(d[0], star(d[0], ga, GF, gr, np.floor(d[0]).astype(int)), d[2], d[3])[0] for _ in range(300)]
        O.append(dict(sector=sec, mean_year='%.2f' % year(t).mean(), points=len(t), old='%.2f' % a[0], new='%.2f' % a[1], third='%.2f' % a[2], ratio='%.3f' % (a[0] / a[1]), ratio_err='%.3f' % np.std([r[0] / r[1] for r in R]), old_plus_new='%.2f' % a[3], new_plus_third='%.2f' % a[4], elsewhere_max='%.2f' % e, free_periods=' '.join('%.5f' % (1 / q) for q in free), ground_points=len(d[0]), ground_ratio='%.3f' % (ga[0] / ga[1]), ground_err='%.3f' % np.std([q[0] / q[1] for q in G])))
    write('tess_waves.csv', O)
    if len(sys.argv) > 1:
        O = []; L = load('atlas', sys.argv[1]); K = load('harvard_neighbours')
        for n in ('n1', 'n2'):
            for w in Y[1:]: d = cut([x[np.char.startswith(L[3], n)] for x in L], *w); d, a, F, r = clean(d); O.append(dict(telescope='atlas', star=n, start='%g' % w[0], end='%g' % w[1], points=len(d[0]), old='%.3f' % a[0], new='%.3f' % a[1], share_at_old=''))
        for n in ('n1', 'n2', 'n3', 'n4', 'n5'): d, a, F, r = clean(cut([x[K[3] == n] for x in K], 1935, 1942)); O.append(dict(telescope='harvard', star=n, start='1935', end='1942', points=len(d[0]), old='%.3f' % a[0], new='%.3f' % a[1], share_at_old='%.2f' % blind(d, .3328, .3332)[1]))
        write('neighbours.csv', O)
