"""Recomputes the numbers quoted in the entry from the tables in this folder (standard library only, about half a minute).
Each light curve is fitted at once with steady levels, both beats, their overtones and mixed waves (least squares)."""
import csv, math, os
H = os.path.dirname(os.path.abspath(__file__)); rd = lambda n: list(csv.DictReader(open(os.path.join(H, n)))); med = lambda x: sorted(x)[len(x) // 2]
FAST, SLOW = 1 / .341871, 1 / .460715
def solve(X, y):
    n = len(X[0]); M = [[0.] * (n + 1) for _ in range(n)]
    for r, v in zip(X, y):
        for i in range(n):
            a = r[i]
            if a:
                q = M[i]
                for j in range(i, n): q[j] += a * r[j]
                q[n] += a * v
    for i in range(n):
        for j in range(i): M[i][j] = M[j][i]
    for i in range(n):
        p = max(range(i, n), key=lambda k: abs(M[k][i])); M[i], M[p] = M[p], M[i]
        for k in range(i + 1, n):
            f = M[k][i] / M[i][i]
            if f:
                for j in range(i, n + 1): M[k][j] -= f * M[i][j]
    x = [0.] * n
    for i in range(n - 1, -1, -1): x[i] = (M[i][n] - sum(M[i][j] * x[j] for j in range(i + 1, n))) / M[i][i]
    return x
def levels(t, g, half):
    if not half: G = sorted(set(g)); return [[1. if a == b else 0. for b in G] for a in g]
    cut = [0] + [i for i in range(1, len(t)) if t[i] - t[i - 1] > .5] + [len(t)]; o = [[] for _ in t]
    for a, b in zip(cut, cut[1:]):
        c, h = (t[a] + t[b - 1]) / 2, max((t[b - 1] - t[a]) / 2, .01); d = 4 if 2 * h > 2 else 2
        for i in range(len(t)): o[i] += [((t[i] - c) / h) ** k if a <= i < b else 0. for k in range(d)]
    return o
def fit(t, y, g, waves, ff=FAST, fs=SLOW, floor=.03, half=False, rounds=4):
    B = levels(t, g, half); X = [b + [z for u, v in waves for p in [2 * math.pi * (u * ff + v * fs) * (s - 57000)] for z in (math.cos(p), math.sin(p))] for b, s in zip(B, t)]; keep = list(range(len(t)))
    for _ in range(rounds):
        x = solve([X[i] for i in keep], [y[i] for i in keep]); r = [v - sum(a * b for a, b in zip(q, x)) for q, v in zip(X, y)]; s = 1.4826 * med([abs(r[i]) for i in keep]); keep = [i for i in range(len(t)) if abs(r[i]) < max(4 * s, floor)]
    n = len(B[0]); return {w: 2 * math.hypot(x[n + 2 * i], x[n + 2 * i + 1]) for i, w in enumerate(waves)}, r, keep, x[n:]
def scan(t, y, lo, hi, step):
    m = sum(y) / len(y); y = [v - m for v in y]; s2 = sum(v * v for v in y); o = []; f = lo
    while f < hi: c = sum(v * math.cos(6.283185307 * f * s) for v, s in zip(y, t)); d = sum(v * math.sin(6.283185307 * f * s) for v, s in zip(y, t)); o.append((2 * (c * c + d * d) / len(y) / s2, f)); f += step
    return o
Q = {(r['telescope'], r['first']): r for r in rd('swings.csv')}; bad = 0
def show(lab, a, key):
    global bad; r = Q[key]; ok = abs(a[0, 1] - float(r['slow'])) < .02 * (100 if r['unit'] != 'mag' else 1) * (.02 if r['unit'] != 'mag' else 1) + .002 and abs(a[1, 0] - float(r['fast'])) < (.5 if r['unit'] != 'mag' else .012); bad += not ok
    print('%-34s slow %.3f +- %s  fast %.3f +- %s %s  slow/fast %.2f +- %s %s' % (lab, a[0, 1], r['slow_err'], a[1, 0], r['fast_err'], r['unit'], a[0, 1] / a[1, 0], r['ratio_err'], 'ok' if ok else 'DIFFERS FROM swings.csv'))
# Harvard, 1942 to 1951
d = [r for r in rd('harvard.csv') if 1942.3 <= float(r['year']) < 1954.5]; t = [float(r['mjd_sun']) for r in d]; g = [r['series'] for r in d]; m = [float(r['mag_corrected']) for r in d]; M = {x: med([v for v, k in zip(m, g) if k == x]) for x in set(g)}; y = [max(-1.2, min(1.2, v - M[k])) for v, k in zip(m, g)]
S = scan(t, y, 1.5, 3.6, .3 / (max(t) - min(t))); p, f = max(S); near = lambda x: max(q for q, h in S if abs(h - x) < .004)
print('Harvard 1942-1951: %d plates; strongest period of all %.5f d, share of the scatter %.2f; its one-day alias %.2f; at the fast beat %.2f' % (len(t), 1 / f, p, near(f + 1.0027), near(FAST)))
f = max(scan(t, y, f - .0002, f + .0002, 5e-6))[1]; W = [(0, 1), (0, 2), (0, 3), (1, 0)]; b = max((fit(t, m, g, W, x, f, .5, rounds=2)[0] for x in [1 / .3422 + k * 1.2e-4 for k in range(50)]), key=lambda a: a[1, 0]); a, r, k, x = fit(t, m, g, W, FAST, f, .5); r = Q['Harvard plates', '1942.5']
Y = [sum(x[2 * j] * math.cos(2 * math.pi * (j + 1) * z / 200) + x[2 * j + 1] * math.sin(2 * math.pi * (j + 1) * z / 200) for j in range(3)) for z in range(200)]
print('   slow beat: period %.5f d, wave %.2f +- %s mag, whole range %.2f mag; fast beat at most %.2f mag (95%%: %s); slow/fast above %s (95%%)' % (1 / f, a[0, 1], r['slow_err'], max(Y) - min(Y), b[1, 0], r['fast_95'], r['ratio_low95']))
# 2000 to 2017
W = [(1, 0), (0, 1), (2, 0)]; d = rd('asas3_catalina.csv'); show('ASAS-3 and Catalina 2000-2012', fit([float(r['mjd_sun']) for r in d], [float(r['mag']) for r in d], [r['telescope'] + r['field'] for r in d], W)[0], ('ASAS-3 and Catalina', '2000.9')); print('   slow/fast below %s (95%%) if the slow beat had its period of today; below 0.46 with its period left open, see limits.py' % Q['ASAS-3 and Catalina', '2000.9']['ratio_high95'])
for n in ('ASAS-3', 'Catalina'): e = [r for r in d if r['telescope'] == n]; y = [float(r['mag']) for r in e]; F = {k: med([float(r['mag']) for r in e if r['field'] == k]) for k in set(r['field'] for r in e)}; t = [float(r['mjd_sun']) for r in e]; y = [max(-.5, min(.5, v - F[r['field']])) for v, r in zip(y, e)]; p = 1 / max(scan(t, y, 1.6, 3.6, .3 / (max(t) - min(t))))[1]; print('   %s alone: strongest period %.5f d%s' % (n, p, ', the one-day alias of the fast beat' if abs(1 / p + 1.0027 - FAST) < .002 else ''))
d = rd('gaia_dr3.csv'); show('Gaia 2014-2017', fit([float(r['mjd_sun']) for r in d], [float(r['G']) for r in d], [1] * len(d), W + [(1, 1)])[0], ('Gaia', '2014.7'))
# ATLAS, year by year
W = [(1, 0), (0, 1), (2, 0), (0, 2), (1, 1), (1, -1)]; R = []; A = [r for r in rd('atlas.csv') if r['filter'] == 'o']
for z in range(2022, 2027):
    d = [r for r in A if z <= float(r['year']) < z + 1]; t = [float(r['mjd_sun']) for r in d]; y = [float(r['mag']) for r in d]; g = [r['site'] for r in d]; a = fit(t, y, g, W)[0]; q = [k for k in Q if k[0] == 'ATLAS' and int(float(k[1])) == z][0]; show('ATLAS %d' % z, a, q)
    r = fit(t, y, g, [(1, 0), (2, 0)])[1]; p, f = max(scan(t, r, 1.5, 3.8, .3 / (max(t) - min(t)))); print('   fast beat taken out: strongest period left %.4f d (share %.2f), sum wave %.3f mag' % (1 / f, p, a[1, 1])); R.append((float(Q[q]['year']), a[0, 1] / a[1, 0], max(.02, float(Q[q]['ratio_err']))))
a = fit([float(r['mjd_sun']) for r in A], [float(r['neighbour_mag']) for r in A], [r['site'] for r in A], W)[0]; print('   neighbour 8.6 arcsec away, same fit: slow %.3f fast %.3f mag' % (a[0, 1], a[1, 0]))
# TESS, sector by sector
W = [(1, 0), (0, 1), (2, 0), (3, 0), (0, 2), (0, 3), (1, 1), (1, -1), (2, 1), (1, 2), (2, -1), (2, 2)]; T = {}
for r in rd('tess.csv'): T.setdefault(int(r['sector']), []).append((float(r['mjd_sun']), float(r['light_percent'])))
for s, v in T.items():
    a = fit([p[0] for p in v], [p[1] for p in v], None, W, floor=1., half=True, rounds=2)[0]; q = [k for k in Q if k[0] == 'TESS sector %d' % s][0]; show('TESS sector %d, %s' % (s, Q[q]['year']), a, q); print('   sum wave %.1f, difference wave %.1f per cent' % (a[1, 1], a[1, -1])); R.append((float(Q[q]['year']), a[0, 1] / a[1, 0], .02))
w = [1 / e ** 2 for _, _, e in R]; x0 = sum(a * b[0] for a, b in zip(w, R)) / sum(w); y0 = sum(a * b[1] for a, b in zip(w, R)) / sum(w); k = sum(a * (b[0] - x0) * (b[1] - y0) for a, b in zip(w, R)) / sum(a * (b[0] - x0) ** 2 for a, b in zip(w, R)); print('straight line through TESS and ATLAS: +%.3f a year, both beats equal in %.1f' % (k, x0 + (1 - y0) / k))
print('period ratio today %.4f; slow period then minus now %.0f s' % (SLOW / FAST, 86400 * (.46123 - .460715)))
c = [r for r in rd('tess_checks.csv') if r['what'].startswith('VY Oct')]; print('TESS: places of the slow beat and of the sum wave agree with the fast beat to %.2f pixels; the neighbour stands 0.41 pixels away' % max(math.hypot(float(r['east_px_from_fast']), float(r['north_px_from_fast'])) for r in c))
print('ALL FITS AGREE WITH swings.csv' if not bad else '%d FITS DIFFER' % bad)
