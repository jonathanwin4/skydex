"""Recomputes the numbers quoted in the entry from the tables in this folder. Python standard library only, under a minute.
python3 verify.py      prints every number, compares it with the tables and with the text of the entry; stops with an error if one differs"""
import csv, math, os, re, sys
from operator import mul
H = os.path.dirname(os.path.abspath(__file__)); ID = 'linear-15621227-second-beat-took-over'; BAD, LINES = [], []
GREEN = {'zg': 1., 'zr': 1.42, 'zi': 1.88, ' c': 1.20, ' o': 1.58}; REF = 59700.; OLD, NEW, SMALL = 1 / .28278, 1 / .28807, 1 / .28706
year = lambda t: 2000 + (t - 51544.5) / 365.25
season = lambda t: math.floor(year(t) + .12)
dot = lambda a, b: sum(map(mul, a, b))
table = lambda n: list(csv.DictReader(open(os.path.join(H, n + '.csv'))))
def median(x): x = sorted(x); n = len(x); return x[n // 2] if n % 2 else (x[n // 2 - 1] + x[n // 2]) / 2
def ok(good, what): print('  ok ' if good else '  BAD', what); BAD.extend([] if good else [what])
def check(what, value, quoted):
    d = len(quoted.split('.')[1]) if '.' in quoted else 0; ok(f'{value:.{d}f}' == quoted, f'{what}: {value:.{d + 2}f}, quoted {quoted}')
def says(text): LINES.append(text)

def load(name, star=None, linear=False, scale=None):
    """time, brightness against the median of its series (scaled to green light), weight, series"""
    R = [(float(r['time']), float(r['mag']), float(r['err']), r['series']) for r in table(name) if star is None or r['gaia_dr3'] == star]; M = {s: median([r[1] for r in R if r[3] == s]) for s in {r[3] for r in R}}; o = []
    for t, m, e, s in R:
        k = (scale or {}).get(s) or next((v for q, v in GREEN.items() if q in s), 1.); m -= M[s]
        if abs(m) < .6 and e < .12: o.append((t, (1 - 10 ** (-.4 * m)) * 1.0857 * k if linear else m * k, 1 / ((e * k) ** 2 + (.02 if linear else .03) ** 2), s))
    return o

def solve(A, b):
    n = len(b); M = [list(A[i]) + [b[i]] for i in range(n)]
    for i in range(n):
        p = max(range(i, n), key=lambda r: abs(M[r][i])); M[i], M[p] = M[p], M[i]
        for r in range(i + 1, n):
            f = M[r][i] / M[i][i]
            if f: M[r] = [x - f * y for x, y in zip(M[r], M[i])]
    x = [0.] * n
    for i in reversed(range(n)): x[i] = (M[i][n] - dot(M[i][i + 1:n], x[i + 1:])) / M[i][i]
    return x

def fit(R, waves, group=None):
    """least squares of all waves [(beats per day, harmonics)] with one zero point per series; with group, zero points and strong waves are free in every season, and the waves of the last entry are common"""
    g = [group(r) if group else 0 for r in R]; S = sorted({(a, r[3]) for a, r in zip(g, R)}); X = [[float((a, r[3]) == s) for a, r in zip(g, R)] for s in S]; own = waves[:-1] if group else waves
    for a in sorted(set(g)):
        for f, h in own:
            for j in range(1, h + 1): p = [2 * math.pi * j * f * (r[0] - REF) for r in R]; X += [[math.cos(q) * (b == a) for q, b in zip(p, g)], [math.sin(q) * (b == a) for q, b in zip(p, g)]]
    if group: p = [2 * math.pi * waves[-1][0] * (r[0] - REF) for r in R]; X += [[math.cos(q) for q in p], [math.sin(q) for q in p]]
    y, w = [r[1] for r in R], [r[2] for r in R]; WX = [list(map(mul, c, w)) for c in X]; n = len(X); A = [[0.] * n for _ in X]
    for i in range(n):
        for j in range(i, n): A[i][j] = A[j][i] = dot(WX[i], X[j])
    c = solve(A, [dot(q, y) for q in WX]); left = [v - dot(c, col) for v, col in zip(y, zip(*X))]
    if group: return 2 * math.hypot(c[-2], c[-1]), left
    k = len(S); o = []
    for f, h in waves: o.append((2 * math.hypot(c[k], c[k + 1]), math.atan2(-c[k + 1], c[k]) / 2 / math.pi % 1)); k += 2 * h
    return o, left
def clipped(R, waves, group=None): r = fit(R, waves, group)[1]; lim = 4.5 * 1.4826 * median([abs(x) for x in r]); return [q for q, x in zip(R, r) if abs(x) < lim]

def blind(R, f1=3.03, f2=4.):
    """strongest single wave with a free mean between 0.25 and 0.33 days; the mean of every series is taken out first"""
    B = {}
    for r in R: B.setdefault(r[3], []).append(r)
    D = []; W = sum(r[2] for r in R)
    for q in B.values(): m = sum(r[1] * r[2] for r in q) / sum(r[2] for r in q); D += [(r[0] - REF, r[1] - m, r[2] / W) for r in q]
    t = [d[0] for d in D]; w = [d[2] for d in D]; wy = [d[1] * d[2] for d in D]; T = max(t) - min(t); best = (0, 0); f = f1
    while f < f2:
        a = [2 * math.pi * f * x for x in t]; c = list(map(math.cos, a)); s = list(map(math.sin, a)); C, Z, Yc, Ys = dot(w, c), dot(w, s), dot(wy, c), dot(wy, s); wc = list(map(mul, w, c)); cc = dot(wc, c) - C * C; cs = dot(wc, s) - C * Z; ss = 1 - dot(wc, c) - Z * Z
        best = max(best, ((Yc * Yc * ss + Ys * Ys * cc - 2 * Yc * Ys * cs) / (cc * ss - cs * cs), f)); f += .15 / T
    return 1 / best[1]

DATA = {n: load(n) for n in ('ztf', 'atlas')}; S = {(r['survey'], int(r['season'])): r for r in table('seasons')}; F = lambda r, k: float(r[k])
print('1. Strongest period of each survey alone, season by season, among 0.25 to 0.33 days')
for (n, y), r in S.items():
    if y != 2022: q = '0.2828' if y < 2022 else '0.2881'; p = blind([r for r in DATA[n] if season(r[0]) == y]); ok(abs(p - float(q)) < .0001 and abs(F(r, 'strongest_period') - float(q)) < .0001, f'{n} {y}: {p:.5f} days, seasons.csv {r["strongest_period"]}, quoted {q}')
says('Among periods from 0.25 to 0.33 days, each survey finds 0.2828 days strongest in every season until 2021 and 0.2881 days in every season since 2023')
print('2. The three beats together, season by season')
for (n, y), r in S.items():
    P = [1 / F(r, k + '_period') for k in ('old', 'new', 'small')]; w = list(zip(P, (2, 2, 1))); R = clipped([q for q in DATA[n] if season(q[0]) == y], w); A = [a for a, _ in fit(R, w)[0]]
    ph = [p for _, p in fit(R, list(zip((OLD, NEW, SMALL), (2, 2, 1))))[0]]; near = lambda a, b: abs((a - b + .5) % 1 - .5)
    ok(abs(len(R) - int(r['images'])) <= 3 and all(abs(a - F(r, k)) < .004 for a, k in zip(A, ('old', 'new', 'small'))) and all(near(p, F(r, k + '_phase')) < .03 for p, k in zip(ph, ('old', 'new', 'small')) if F(r, k) > .04), '%-5s %d: %3d images, 0.2828 d %.3f, 0.2881 d %.3f, 0.2871 d %.3f mag' % (n, y, len(R), *A))
for k, q in (('old', '0.2828'), ('new', '0.2881'), ('small', '0.2871')): v = [F(r, k + '_period') for r in S.values() if F(r, k) > .1]; check(f'mean period of the beat ({k})', sum(v) / len(v), q); says(q)
check('hours', 24 / OLD, '6.79'); check('hours', 24 / NEW, '6.91'); says('6.79 and 6.91 hours')
print('3. The table of the entry')
def cell(r, k): return '–' if r is None else f'{F(r, k):.2f} ± {max(.01, round(F(r, k + "_err"), 2)):.2f}' + (' *' if F(r, k) < F(r, 'chance95_of_weaker') else '')
for y in range(2016, 2027): z, a = S.get(('ztf', y)), S.get(('atlas', y)); says(f'| {y} | {cell(z, "old")} | {cell(z, "new")} | {cell(a, "old")} | {cell(a, "new")} |')
for n, y, k, q in (('ztf', 2018, 'old', '0.25'), ('ztf', 2025, 'old', '0.05'), ('atlas', 2016, 'old', '0.28'), ('atlas', 2026, 'old', '0.02'), ('ztf', 2018, 'new', '0.04'), ('ztf', 2025, 'new', '0.43'), ('atlas', 2016, 'new', '0.05'), ('atlas', 2026, 'new', '0.46'), ('atlas', 2018, 'old', '0.25'), ('atlas', 2025, 'old', '0.05'), ('atlas', 2018, 'new', '0.05'), ('atlas', 2025, 'new', '0.43')): check(f'claim, {n} {y} {k}', F(S[n, y], k), q)
says('fell from 0.25 to 0.05 mag in ZTF (2018 to 2025) and from 0.28 to 0.02 mag in ATLAS (2016 to 2026)'); says('rose from 0.04 to 0.43 mag and from 0.05 to 0.46 mag')
ok(all(8 < F(S[n, b], 'new') / F(S[n, a], 'new') < 13 for n, a, b in (('ztf', 2018, 2025), ('atlas', 2016, 2026))), 'the second beat grew about tenfold: %.0f times (ZTF), %.0f times (ATLAS)' % (F(S['ztf', 2025], 'new') / F(S['ztf', 2018], 'new'), F(S['atlas', 2026], 'new') / F(S['atlas', 2016], 'new'))); says('grew tenfold')
e = [F(r, k) for r in S.values() for k in ('old_err', 'new_err', 'small_err')]; check('smallest error', min(e), '0.003'); check('largest error', max(e), '0.012'); says('(0.003 to 0.012 mag)')
print('4. Equal strength, timing')
for n, q, s in (('ztf', '2022.33', '0.06'), ('atlas', '2022.37', '0.09')):
    a, b = S[n, 2021], S[n, 2022]; d = [F(r, 'new') - F(r, 'old') for r in (a, b)]; slope = (d[1] - d[0]) / (F(b, 'mean_year') - F(a, 'mean_year')); check(f'{n}: both beats equal', F(a, 'mean_year') - d[0] / slope, q); check('   error', math.hypot(F(b, 'old_err'), F(b, 'new_err')) / slope, s); says(f'{q} ± {s} ({n.upper()})')
D = [(1440 * abs((F(S['ztf', y], k + '_phase') - F(S['atlas', y], k + '_phase') + .5) % 1 - .5) / f, y, k) for y in range(2018, 2026) for k, f in (('old', OLD), ('new', NEW)) if min(F(S[n, y], k) for n in ('ztf', 'atlas')) > .1]; check('largest difference in the time of the peaks, minutes (%d %s)' % max(D)[1:], max(D)[0], '9'); says('time of its peaks to 9 minutes')
print('5. Artificial stars, steady stars')
T = table('tests'); U = [r for r in T if r['survey'] != 'linear']; check('artificial stars with steady beats', sum(int(r['trials']) for r in U), '3800'); ok(all(r['steady_new_leads'] == '0' for r in U), 'in none of them the second beat leads'); says('Among 3,800 artificial stars')
v = max(float(r[k]) for r in U for k in ('new_seen_when_only_old_planted_max', 'old_seen_when_only_new_planted_max')); ok(v < .04, f'one beat alone never gives more than {v:.3f} mag of the other')
Q = table('steady_stars'); v = 0.
for star in sorted({r['gaia_dr3'] for r in Q}):
    d = load('atlas_steady_stars', star)
    for y in range(2016, 2027): w = [(OLD, 2), (NEW, 2), (SMALL, 1)]; a = fit(clipped([r for r in d if season(r[0]) == y], w), w)[0]; v = max(v, a[0][0], a[1][0])
ok(v < .03, f'two steady stars, eleven seasons, at the fixed periods: at most {v:.3f} mag'); check('   the same in steady_stars.csv, all seasons', max(float(r[k]) for r in Q for k in ('at_old_period', 'at_new_period')), '0.03'); says('at most 0.03 mag at either period')
print('   with mirror waves (2 old - new, 2 new - old) in the fit'); X = {(r['survey'], r['season']): r for r in table('mirror')}; big = 0.
for (n, y), r in S.items():
    P = [1 / F(r, k + '_period') for k in ('old', 'new', 'small')]; w = list(zip(P, (2, 2, 1))); R = clipped([q for q in DATA[n] if season(q[0]) == y], w); A = [a for a, _ in fit(R, w + [(2 * P[0] - P[1], 1), (2 * P[1] - P[0], 1)])[0]]; x = X[n, str(y)]; big = max([big] + [abs(F(x, k) - F(x, k + '_with_mirrors')) for k in ('old', 'new')])
    ok(abs(A[0] - F(x, 'old_with_mirrors')) < .004 and abs(A[1] - F(x, 'new_with_mirrors')) < .004 and (y == 2022 or (A[1] > A[0]) == (y > 2022)), f'{n} {y}: 0.2828 d {A[0]:.3f}, 0.2881 d {A[1]:.3f} mag, ' + ('about equal' if y == 2022 else 'same order'))
check('largest shift of a swing', big, '0.005' if big > .0045 else '0.004'); ok(big <= .005, 'no shift above 0.005 mag'); says('shifts no swing by more than 0.005 mag'); x = X['atlas', '2025']; check('ATLAS 2025, mirror image of the fading beat', F(x, 'faint_wave_below_new'), '0.02'); ok(x['stronger_elsewhere'] == '0', '   none of 300 other places is as strong; ZTF: ' + X['ztf', '2025']['faint_wave_below_new'] + ' mag, ' + X['ztf', '2025']['stronger_elsewhere'] + ' of 300 are'); says('a faint mirror image of the fading beat (0.02 mag; ZTF only a hint)')
print('6. Further waves, in linear light')
W = {(r['survey'], r['seasons'], r['wave']): r for r in table('further_waves')}
for n, q in (('ztf', '0.035'), ('atlas', '0.030')):
    R = [r for r in load(n, linear=True) if season(r[0]) >= 2023]; g = lambda r: season(r[0]); B = [(OLD, 1), (NEW, 1), (SMALL, 1)]; R = clipped(R, B + [(OLD + NEW, 1)], g); v = max(fit(R, B + [(OLD + NEW + x, 1)], g)[0] for x in (-.0004, -.0002, 0, .0002)); r = W[n, '2023-2026', 'old + new']; ok(abs(v - F(r, 'height')) < .003, f'{n}, sum of the two frequencies since 2023: {v:.4f} mag, further_waves.csv {r["height"]}'); check('   quoted', F(r, 'height'), q)
    ok(all(W[n, s, 'old + new']['stronger_elsewhere'] == '0' for s in ('2021-2022', '2023-2026')), f'{n}: none of 300 other places is as strong, neither in 2021 and 2022 nor since 2023')
    v = F(W[n, '2016-2020', 'mirror of new about old'], 'height'); ok(v < .01, f'{n}: mirror image of the second beat before 2021 {v:.4f} mag'); ok(all(int(W[n, s, 'old - (new - small)']['stronger_elsewhere']) <= 1 for s in ('2021-2022', '2023-2026')), f'{n}: companion of the first beat since 2021: {W[n, "2021-2022", "old - (new - small)"]["height"]} and {W[n, "2023-2026", "old - (new - small)"]["height"]} mag')
says('(0.030 to 0.035 mag since 2023)'); says('on the other side of the first (below 0.01 mag)'); v = [F(r, 'small') for (n, y), r in S.items() if y <= 2023]; check('third beat until 2023, smallest', min(v), '0.11'); check('largest', max(v), '0.15'); check('cycle, days', 1 / (SMALL - NEW), '82'); says('a cycle of 82 days')
print('7. Earlier years')
E = {(r['survey'], r['start'], r['end']): r for r in table('earlier')}; PS = {'g': 1., 'r': .39 / .28, 'i': .39 / .23, 'z': .39 / .19, 'y': .39 / .19}
for key, n, a, b, sc, q in ((('panstarrs', '2010.2', '2014.7'), 'panstarrs', 2010, 2015, PS, ('0.38', None)), (('gaia_dr4', '2014.7', '2017.2'), 'gaia_dr4', 2014.5, 2017.3, {'g': 1.28}, ('0.28', None)), (('linear', '2003.1', '2008.4'), 'linear', 2003, 2009, None, ('0.19', '0.19'))):
    r = E[key]; w = [(1 / F(r, k + '_period'), 1) for k in ('old', 'new', 'small')]; R = clipped([r for r in load(n, scale=sc) if a <= year(r[0]) < b and (n != 'gaia_dr4' or r[3] == 'g')], w); A = [o[0] for o in fit(R, w)[0]]
    ok(all(abs(x - F(r, k)) < .005 for x, k in zip(A, ('old', 'new', 'small'))), f'{n}: 0.2828 d {A[0]:.3f}, 0.2881 d {A[1]:.3f} mag; earlier.csv {r["old"]} ± {r["old_err"]}, {r["new"]} ± {r["new_err"]}'); check('   quoted', F(r, 'old'), q[0])
    if q[1]: check('   quoted', F(r, 'new'), q[1])
    else: ok(F(r, 'old') > 3 * F(r, 'new'), '   the 0.2828-day beat led')
r = next(r for r in T if r['survey'] == 'linear'); ok(float(r['new_seen_when_only_old_planted_max']) < .08 and float(r['old_seen_when_only_new_planted_max']) < .08, 'LINEAR: one beat alone never gives more than 0.07 mag of the other'); check("LINEAR's strongest period", F(E['linear', '2003.1', '2008.4'], 'strongest_period'), '0.28805')
says('(2010 to 2014, 0.38 mag)'); says('(2014 to 2017, 0.28 mag)'); says('both beats at 0.19 mag'); says('lists 0.28805 days'); says('100 images')
print('8. Sizes')
for n, q in (('ztf', '1680'), ('atlas', '3542'), ('linear', '100'), ('panstarrs', '64')): check(f'{n}.csv, rows', len(table(n)), q)
says('1,680 ZTF measurements'); says('3,542 ATLAS images')
for p in (os.path.join(H, '..', '..', ID + '.md'), os.path.join(H, ID + '.md')):
    if os.path.exists(p):
        t = re.sub(r'\s+', ' ', open(p, encoding='utf-8').read()); print('9. The text of the entry'); [ok(re.sub(r'\s+', ' ', s) in t, 'text: ' + s) for s in LINES]; break
else: print('9. Text of the entry not found next to this folder: not compared')
print('ALL NUMBERS AGREE' if not BAD else f'{len(BAD)} NUMBERS DIFFER: {BAD}'); sys.exit(bool(BAD))
