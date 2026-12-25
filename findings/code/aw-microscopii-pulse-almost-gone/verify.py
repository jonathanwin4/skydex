#!/usr/bin/env python3
"""Recomputes the quoted numbers of this entry from the tables beside it. Standard library only, about a minute.
Swing = full height (maximum minus minimum) of a sine wave fitted at a fixed period."""
import csv, math, os, random
H = os.path.dirname(os.path.abspath(__file__)); OLD = 0.30565  # days, the old pulse
rows = lambda f: list(csv.DictReader(open(os.path.join(H, f))))

def solve(M, v):
    n = len(v); M = [r[:] + [x] for r, x in zip(M, v)]
    for i in range(n):
        p = max(range(i, n), key=lambda k: abs(M[k][i])); M[i], M[p] = M[p], M[i]
        for k in range(i + 1, n):
            q = M[k][i] / M[i][i]
            for j in range(i, n + 1): M[k][j] -= q * M[i][j]
    x = [0.0] * n
    for i in reversed(range(n)): x[i] = (M[i][n] - sum(M[i][j] * x[j] for j in range(i + 1, n))) / M[i][i]
    return x

def swings(t, y, w, periods):
    """Weighted least squares with one sine wave per period. Returns the swings and the share of the scatter explained."""
    c = sum(t) / len(t); n = 1 + 2 * len(periods); M = [[0.0] * n for _ in range(n)]; v = [0.0] * n; A = []
    for a, b, g in zip(t, y, w):
        r = [1.0]
        for P in periods: k = 2 * math.pi * (a - c) / P; r += [math.cos(k), math.sin(k)]
        A.append(r)
        for i in range(n):
            v[i] += g * r[i] * b
            for j in range(n): M[i][j] += g * r[i] * r[j]
    s = solve(M, v); W = sum(w); m = sum(g * b for g, b in zip(w, y)) / W
    global REST; REST = [b - sum(p * q for p, q in zip(s, r)) for b, r in zip(y, A)]
    left = sum(g * q * q for g, q in zip(w, REST)); tot = sum(g * (b - m) ** 2 for g, b in zip(w, y))
    return [2 * math.hypot(s[1 + 2 * i], s[2 + 2 * i]) for i in range(len(periods))], 1 - left / tot

bad = 0
def check(name, got, want, tol):
    global bad; ok = abs(got - want) <= tol; bad += not ok; print(f"{'ok  ' if ok else 'FAIL'} {name}: {got:.4f} (quoted {want})")

def table(f, tc, mc, key=None, val=None):
    R = [r for r in rows(f) if key is None or r[key] == val]
    return [float(r[tc]) for r in R], [float(r[mc]) for r in R], [float(r.get('weight', 1)) for r in R]

print('Swing of the old 7.3-hour pulse')
for f, tc, mc, L in (('hipparcos.csv', 'bjd', 'Hp_mag', (('1990.7', .094), ('1992.5', .078))),
                     ('asas3.csv', 'hjd', 'V_minus_median', (('2001.5', .045), ('2002.7', .020), ('2003.7', .016), ('2004.6', .010), ('2005.7', .014), ('2008.4', .003))),
                     ('superwasp.csv', 'hjd', 'mag_minus_median', (('2006.6', .003), ('2007.6', .004)))):
    for s, want in L: t, y, w = table(f, tc, mc, 'season', s); a, p = swings(t, y, w, [OLD]); check(f'{f[:-4]} {s}, {len(t)} points', a[0], want, .0006)
t, y, w = table('siding_spring_1973.csv', 'hjd', 'V'); check('1973, points read off the published figure', swings(t, y, w, [OLD])[0][0], .05, .004)
t, y, w = table('asas3.csv', 'hjd', 'V_minus_median'); check('all ASAS-3 years in one fold (0.305684 d)', swings(t, y, [1] * len(t), [.305684])[0][0], .018, .001)
t, y, w = table('gaia_dr4.csv', 'bjd', 'G_minus_median'); check('Gaia, beside the other three', swings(t, y, w, [1 / f for f in (3.49221, 3.42912, 3.39982, 3.2719)])[0][3], .0036, .0002)

print('The weak pulses in Gaia, strongest period from 2.4 hours to 1 day')
for n, P_h, want in (('first', 6.872, .0101), ('second, after taking out the first', 6.999, .0064)):
    T = max(t) - min(t); best = (0, 0); x = 1
    while x < 10: best = max(best, (swings(t, y, w, [1 / x])[1], x)); x += .2 / T
    check(f'{n}, period in hours', 24 / best[1], P_h, .003); check(f'{n}, swing', swings(t, y, w, [1 / best[1]])[0][0], want, .0003); y = REST

print('The 6.87-hour pulse in ASAS-3, 2001 to 2005')
t, y = [], []
for s in ('2001.5', '2002.7', '2003.7', '2004.6', '2005.7'): a, b, w = table('asas3.csv', 'hjd', 'V_minus_median', 'season', s); swings(a, b, w, [OLD]); t += a; y += REST
check('largest swing near that period, below the limit of 0.007', max(swings(t, y, [1] * len(t), [1 / (3.4922 + d * 6e-5)])[0][0] for d in range(-42, 43)), .0045, .002)

print('Strongest period anywhere from 3 hours to 2.5 days')
for name, D in (('all of Hipparcos', [table('hipparcos.csv', 'bjd', 'Hp_mag', 'season', x) for x in ('1990.7', '1992.5')]), ('ASAS-3 in 2001', [table('asas3.csv', 'hjd', 'V_minus_median', 'season', '2001.5')])):
    t, y, w = [sum((d[i] for d in D), []) for i in range(3)]; T = max(t) - min(t); best = (0, 0); x = .4
    while x < 8: best = max(best, (swings(t, y, w, [1 / x])[1], 1 / x)); x += .1 / T
    check(f'{name}, period in days', best[1], .3056, .0002); check(f'{name}, share of the scatter explained', best[0], .67 if 'Hip' in name else .58, .015)

print('The four pulses in TESS, fitted together')
R = rows('tess_pulses.csv'); K = [k for k in R[0] if k.startswith('swing_')]; P = [1 / f for f in (3.4943, 3.4278, 3.3938, 3.2734)]
for r in R:
    t, y, w = table('tess.csv', 'bjd', 'mag_minus_trend', 'sector', r['sector']); a, _ = swings(t, y, w, P)
    for k, g in zip(K, a): check(f"sector {r['sector']} {k}", g, float(r[k]), .0007)
    z = sorted(y); check(f"sector {r['sector']} whole range", z[int(.99 * len(z))] - z[int(.01 * len(z))], float(r['range_1_to_99_percent']), .001)
print('Ratio of the shortest and the longest of the four periods'); check('ratio', P[0] / P[3], .937, .001)

print('The 6.87-hour pulse in SuperWASP')
for s, want in (('2006.6', .0048), ('2007.6', .0052)):
    t, y, w = table('superwasp.csv', 'hjd', 'mag_minus_median', 'season', s); check(s, max(swings(t, y, w, [1 / (3.4943 + d * 2e-4)])[0][0] for d in range(-20, 21, 2)), want, .0008)

print('Harvard plates of 1965 to 1992, near the old period')
R = [r for r in rows('harvard.csv') if float(r['hjd']) > 2438761]; t, y, w = [[float(r[k]) for r in R] for k in ('hjd', 'mag_minus_running_median', 'weight')]
check('number of plates', len(t), 123, 0); check('swing at 0.305638 d', swings(t, y, w, [.305638])[0][0], .111, .003)

print('Fade, corrected for colour'); hip = (.0942 + .0780) / 2; tess = (.0014 + .0047 + .0041 + .0031) / 4; check('factor as measured', hip / tess, 26, 1); check('factor with TESS / 0.71', hip / (tess / .71), 18, 1)
print('Brightness from the Gaia DR4 parallax'); d = 1000 / 1.9816; M = 9.09 - 3.1 * .072 - 5 * math.log10(d / 10); check('distance in parsecs', d, 505, 1); check('luminosity in Suns, no bolometric correction', 10 ** ((4.74 - M) / 2.5), 57, 3)
print('ALL OK' if not bad else f'{bad} FAILED'); raise SystemExit(bool(bad))
