#!/usr/bin/env python3
"""Recomputes the quoted numbers for AY Muscae from the tables in this folder (standard library only, under a minute)."""
import csv, math, statistics as st, sys
from pathlib import Path
H = Path(__file__).resolve().parent
P, T1, T2 = 3.205606, 61050.0728, 61051.6721          # TESS clock 2026: MJD, Barycentric Dynamical Time
PP, TP, S2 = 3.20556, 29002.148, 0.487                 # plate clock 1900-1942 (heliocentric MJD), second eclipse at 0.487
bad = []


def rd(n):
    with open(H / n, newline='') as f:
        return list(csv.DictReader(x for x in f if not x.startswith('#')))


def ok(name, value, lo, hi, fmt='%.4f'):
    good = lo <= value <= hi
    print(('ok   ' if good else 'FAIL ') + name + ': ' + fmt % value)
    if not good:
        bad.append(name)


def solve(A, b):                                       # small linear system
    n = len(b)
    M = [r[:] + [b[i]] for i, r in enumerate(A)]
    for i in range(n):
        p = max(range(i, n), key=lambda k: abs(M[k][i])); M[i], M[p] = M[p], M[i]
        for k in range(n):
            if k != i:
                q = M[k][i] / M[i][i]
                M[k] = [x - q * y for x, y in zip(M[k], M[i])]
    return [M[i][n] / M[i][i] for i in range(n)]


def lsq(X, y, w):
    n = len(X[0])
    A = [[sum(wi * r[i] * r[j] for r, wi in zip(X, w)) for j in range(n)] for i in range(n)]
    b = [sum(wi * r[i] * yi for r, yi, wi in zip(X, y, w)) for i in range(n)]
    return solve(A, b), A


def wrap(x, p):
    return (x + p / 2) % p - p / 2


# 1. Harvard plates: depth of both eclipses per era, robust fit
def shape(d):
    return min(1., max(0., 1.25 * (1 - (abs(d) / .036) ** 1.6)))


rows = [(float(r['mjd_hel']), float(r['year']), max(-1, min(1.5, float(r['dimming_mag']))), float(r['error_mag']), float(r['neighbours_mag'])) for r in rd('plates.csv')]


def era(lo, hi, col=2):
    q = [r for r in rows if lo <= r[1] < hi]
    X = [(1., shape(wrap((r[0] - TP) / PP, 1)), shape(wrap((r[0] - TP) / PP - S2, 1))) for r in q]
    w = [1 / r[3] ** 2 for r in q]
    for _ in range(8):
        c, _a = lsq(X, [r[col] for r in q], w)
        w = [1 / r[3] ** 2 / (1 + ((r[col] - sum(a * b for a, b in zip(c, x))) / r[3] / 2.5) ** 2) for r, x in zip(q, X)]
    return c[1], c[2]


print('1. Harvard plates,', len(rows), 'plates')
for lo, hi, a, b in ((1900, 1924, .239, .175), (1924, 1936, .195, .276), (1936, 1942.5, .20, .14), (1942.5, 1950, .045, .028)):
    d = era(lo, hi); n = era(lo, hi, 4)
    ok(f'{lo}-{hi} eclipse 1', d[0], a - .02, a + .02, '%.3f'); ok(f'{lo}-{hi} eclipse 2', d[1], b - .025, b + .025, '%.3f')
    ok('   neighbours, larger of the two', max(map(abs, n)), 0, .05, '%.3f')
b = rd('plate_binaries.csv')
r = [float(x['main_1942_56']) / float(x['main_1924_42']) for x in b if float(x['main_1924_42']) > .2]
ok('steady binaries on the same plates: median ratio of depth after / before mid-1942', st.median(r), .8, 1.2, '%.2f'); print('     each:', ' '.join('%.2f' % x for x in sorted(r)))

# 2. TESS
print('2. TESS')
E = rd('tess_eclipses.csv')
for y, s in ((2019, '10 11'), (2021, '37 38'), (2023, '64 65')):
    for k in '12':
        d = [(float(x['depth_mag']), float(x['depth_err'])) for x in E if x['sector'] in s.split() and x['eclipse'] == k and x['photometry'].startswith('own, 1.5')]
        ok(f'{y} eclipse {k}, mean of {len(d)}', sum(a / e ** 2 for a, e in d) / sum(1 / e ** 2 for _, e in d), -.0005, .0005, '%.5f')
for s, k, v in (('99', '1', .0317), ('99', '2', .0231), ('100', '1', .0350), ('100', '2', .0258)):
    d = [float(x['depth_mag']) for x in E if x['sector'] == s and x['eclipse'] == k and x['photometry'].startswith('own, 1.5')]
    ok(f'sector {s} eclipse {k}, median of {len(d)}', st.median(d), v - .002, v + .002)
g = [(x['eclipse'], int(x['cycle']), float(x['mid_mjd_bjdtdb']), math.hypot(float(x['mid_err']), .0003)) for x in E if x['sector'] in ('99', '100') and x['photometry'].startswith('own, 1.5')]
X = [(float(k == '1'), float(k == '2'), float(n)) for k, n, _, _ in g]
c, A = lsq(X, [t - T1 for _, _, t, _ in g], [1 / e ** 2 for *_, e in g])
res = [t - T1 - sum(a * b for a, b in zip(c, x)) for (_, _, t, _), x in zip(g, X)]
ok('eclipses timed', len(g), 27, 30, '%d'); ok('scatter about one clock, minutes', st.pstdev(res) * 1440, 0, 1.2, '%.2f')
ok('period 2026, days', c[2], 3.20556, 3.20565, '%.6f'); ok('period 2026 minus 1900-1942, seconds', (c[2] - PP) * 86400, 0, 8, '%.1f'); ok('second eclipse at phase', (c[1] - c[0]) / c[2], .497, .501)
L = [(int(r['sector']), float(r['mjd_bjdtdb']), float(r['dimming_mag'])) for r in rd('tess_light_curve.csv')]
for nm, ss in (('2023', (64, 65)), ('2026', (99, 100))):
    i = [m for s, t, m in L if s in ss and abs(wrap(t - T1, P)) < .02]; o = [m for s, t, m in L if s in ss and .15 < abs(wrap(t - T1, P)) < .4]
    d = st.median(i) - st.median(o); ok(f'light curve {nm}: middle of eclipse 1 against its surroundings', d, *((-.001, .001) if nm == '2023' else (.03, .036)))
print('   growth inside each sector, mag per year (own photometry, 1.5 pixels)')
R = []
for s in ('99', '100'):
    for k in '12':
        q = [(float(x['mid_mjd_bjdtdb']), float(x['depth_mag']), float(x['depth_err'])) for x in E if x['sector'] == s and x['eclipse'] == k and x['photometry'].startswith('own, 1.5')]
        m = st.mean(t for t, *_ in q); c, A = lsq([(1., (t - m) / 365.25) for t, *_ in q], [d for _, d, _ in q], [1 / e ** 2 for *_, e in q]); R.append((c[1], A[1][1] ** -.5)); print('     sector', s, 'eclipse', k, '%.3f +- %.3f' % R[-1])
m = sum(a / e ** 2 for a, e in R) / sum(1 / e ** 2 for _, e in R); ok('   mean growth', m, .015, .035, '%.3f'); ok('   smallest of the four', min(a for a, _ in R), .005, .05, '%.3f')
Q = []
for s in ('99', '100'):
    for k in '12':
        q = [(float(x['mid_mjd_bjdtdb']), float(x['depth_mag']), float(x['depth_err'])) for x in E if x['sector'] == s and x['eclipse'] == k and x['photometry'] == 'MIT' and x['mid_mjd_bjdtdb'] and x['depth_mag']]
        t0 = st.mean(t for t, *_ in q); c, A = lsq([(1., (t - t0) / 365.25) for t, *_ in q], [d for _, d, _ in q], [1 / e ** 2 for *_, e in q]); Q.append(c[1])
ok('   the same in the QLP light curves, smallest of the four', min(Q), .005, .035, '%.3f'); ok('   largest of the four', max(Q), .015, .04, '%.3f')
for ss in ((10, 11), (37, 38), (64, 65)):
    z = [(abs(wrap(t - T1, P / 2)), m) for s, t, m in L if s in ss]; ok(f'   wave in the quiet sectors {ss}: at the eclipse times fainter by', st.median(m for a, m in z if a < .2) - st.median(m for a, m in z if a > P / 4 - .2), .0005, .004)
c = [float(x['relative_growth_per_year']) for x in rd('tess_steady_binaries.csv') if float(x['error']) < .5]
print('     steady binaries, relative growth per year: %.2f to %.2f (%d values)' % (min(c), max(c), len(c))); ok('   largest false growth', max(map(abs, c)), 0, .55, '%.2f')

# 3. SPHEREx
print('3. SPHEREx, detector 4 (2.4 to 3.9 micrometres)')
S = rd('spherex.csv')


def visits(star):
    d = {}
    for x in S:
        if x['star'].startswith(star):
            d.setdefault(x['image'].rsplit('_', 1)[0], []).append((float(x['days_from_mid_eclipse']), float(x['dimming_mag'])))
    return {k: (st.mean(o for o, _ in v), st.mean(m for _, m in v), len(v)) for k, v in d.items()}


a, c1, c2 = visits('AY'), visits('control 1'), visits('control 2'); e = '2026W29_2A_0349'
ok('18 July 2026, images', a[e][2], 4, 4, '%d'); ok('   hours from mid-eclipse', a[e][0] * 24, -.6, 0, '%.2f'); ok('   AY Mus dimmer by', a[e][1], .046, .066, '%.3f'); ok('   control 1', c1[e][1], -.03, .02, '%.3f'); ok('   control 2', c2[e][1], -.02, .02, '%.3f')
o = [v[1] for k, v in a.items() if abs(v[0]) > .075 and v[2] >= 2]; ok(f'   largest dip in {len(o)} other visits', max(o), 0, .03, '%.3f'); med = st.median(o); ok('   scatter of those visits', 1.48 * st.median(abs(x - med) for x in o), 0, .012, '%.3f')
ok('8 July 2025, AY Mus dimmer by', a['2025W28_1B_0222'][1], .02, .04, '%.3f')
o = rd('spherex_other_stars.csv'); n = [x for x in o if x['star'] != 'AY Mus']; v = [float(x['dimming_mag']) for x in n]
ok('second measurement, AY Mus on 18 July 2026', next(float(x['dimming_mag']) for x in o if x['star'] == 'AY Mus' and x['first_image'].startswith(e)), .045, .065, '%.3f')
ok('   other stars', len({x['star'] for x in n}), 25, 25, '%d'); ok('   their visits with three or more images', len(v), 296, 296, '%d'); ok('   largest dip among them', max(v), 0, .04, '%.3f')
print('     expected from TESS for that moment: no growth %.3f, linear growth %.3f' % (.035 * .94, (.035 + m * .42) * .94))

# 4. ASAS-3
print('4. ASAS-3')
Q = [(float(r['mjd_hel']), float(r['dimming_mag'])) for r in rd('asas3.csv')]; best = -1
for i in range(80):
    z = 53000 + i * .04; w = []
    for off in (0, .499 * P):
        u = [m for t, m in Q if abs(wrap(t - z - off, P)) < .05]; v = [m for t, m in Q if .12 < abs(wrap(t - z - off, P)) < .7]; w.append(st.median(u) - st.median(v))
    best = max(best, st.mean(w))
ok('deepest pair of dips at any phase', best, -.01, .012)
print('expected depth of eclipse 1 in February 2027: steady tilt since May 2023 %.3f, linear growth %.3f' % (.035 * ((2027.1 - 2023.42) / (2026.13 - 2023.42)) ** 1.5, .035 + m * .97))
print('ALL CHECKS PASSED' if not bad else 'FAILED: ' + '; '.join(bad)); sys.exit(bool(bad))
