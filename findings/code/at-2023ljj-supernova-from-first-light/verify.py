"""Recomputes the quoted numbers from the tables in this folder. Standard library only, takes a second. Usage: python3 verify.py"""
import csv, json, math, os, sys
from datetime import datetime, timedelta

D = os.path.dirname(os.path.abspath(__file__)); bad = 0
def tab(n): return list(csv.DictReader(open(os.path.join(D, n))))
def col(r, c): return [float(x[c]) for x in r]
def day(b): return (datetime(2023, 6, 15) + timedelta(days=b - 3110.5)).strftime('%d %B %Hh')     # BTJD = JD - 2457000


def check(what, got, lo, hi):
    global bad; ok = lo <= got <= hi; bad += not ok; print(('ok   ' if ok else 'FAIL ') + f'{what}: {got:.6g}' + ('' if ok else f'   expected {lo} to {hi}'))


Q = json.load(open(os.path.join(D, 'results.json')))
h = tab('tess_halfday.csv'); t = col(h, 'btjd'); f = col(h, 'flux_e_s'); V = [f] + [col(h, f'flux_variant{i}') for i in range(1, 10)]; top = col(h, 'brightest_of_181_empty_places')
E = list(zip(*[[float(x) for x in r[1:]] for r in list(csv.reader(open(os.path.join(D, 'empty_places.csv'))))[1:]]))       # E[place][time]
check('empty places', len(E), 181, 181)

# 1. brighter than every empty place, without any model
i = max(k for k in range(len(t)) if f[k] <= top[k]) + 1; start = math.floor(2 * t[i]) / 2; print('     brighter than all empty places from', day(start)); check('days before the discovery (BTJD 3117.55)', 3117.55 - start, 7.0, 7.1)


# 2. peak: a parabola through the last days of sector 66
def parabola(x, y):
    n = len(x); s = [sum(a ** k for a in x) for k in range(5)]; r = [sum(b * a ** k for a, b in zip(x, y)) for k in range(3)]; M = [[s[2], s[1], s[0], r[0]], [s[3], s[2], s[1], r[1]], [s[4], s[3], s[2], r[2]]]
    for a in range(3):
        p = max(range(a, 3), key=lambda k: abs(M[k][a])); M[a], M[p] = M[p], M[a]
        for b in range(3):
            if b != a: w = M[b][a] / M[a][a]; M[b] = [u - w * v for u, v in zip(M[b], M[a])]
    q, l, c = (M[k][3] / M[k][k] for k in range(3)); return -l / 2 / q, c - l * l / 4 / q


pk = [parabola([a - 3122 for a in t if a > lo], [b for a, b in zip(t, v) if a > lo]) for v in V for lo in (3117.9, 3118.9)]
tp, fp = 3122 + sum(p[0] for p in pk) / len(pk), sum(p[1] for p in pk) / len(pk); mag = Q['tess_zero_point_mag'] - 2.5 * math.log10(fp)
print('     peak on', day(tp)); check('peak, BTJD', tp, 3122.3, 3122.6); check('peak, TESS magnitude', mag, 16.05, 16.15)
for d, m in ((79.6, -18.9), (90.4, -19.1)): check(f'absolute TESS magnitude at {d} Mpc', mag - 5 * math.log10(d * 1e5) - Q['galactic_dimming_tess_mag'], m - .1, m + .1)


# 3. first light: mean of a straight rise, A (t - t0)^n, and the bent one of arXiv:2307.11815; errors and their links from the empty places, usual exponents 1.93 +/- 0.57
def rise(d, a, n, bent):
    if d <= 0: return 0
    if not bent: return d ** n
    x = d / 1.0186; r = (3122.45 - a) / 1.0186; return x ** (n * max(1 - x / (r * (1 + math.log(r))), .1))


def chol(C):
    n = len(C); L = [[0.] * n for _ in C]
    for a in range(n):
        for b in range(a + 1): s = C[a][b] - sum(L[a][k] * L[b][k] for k in range(b)); L[a][b] = math.sqrt(s) if a == b else s / L[b][b]
    return L


def white(L, y):
    o = []
    for a, r in enumerate(L): o.append((y[a] - sum(r[k] * o[k] for k in range(a))) / r[a])
    return o


T0, EX = [3100 + .2 * k for k in range(53)], [.6 + .1 * k for k in range(45)]; PT, PN = [0.] * len(T0), [0.] * len(EX)
for end, bent in ((3113.6, 0), (3115.1, 0), (3113.6, 1), (3115.1, 1)):
    K = [k for k in range(len(t)) if t[k] < end]; m = [sum(e[k] for e in E) / len(E) for k in K]
    C = [[sum((e[a] - m[x]) * (e[b] - m[y]) for e in E) / (len(E) - 1) * (1 if x == y else .7) + .09 + (.16 if x == y else 0) for y, b in enumerate(K)] for x, a in enumerate(K)]; L = chol(C); G = []
    for a in T0:
        for n in EX: w = white(L, [sum(rise(t[k] + d - a, a, n, bent) for d in (-.2, -.1, 0, .1, .2)) / 5 for k in K]); G.append((w, math.sqrt(sum(x * x for x in w))))
    for v in V:
        y = white(L, [v[k] for k in K]); g = [sum(p * q for p, q in zip(w, y)) / s for w, s in G]; best = max(x * x for x in g); W = [math.exp(-.5 * (best - x * x) - .5 * ((EX[j % len(EX)] - 1.93) / .57) ** 2) for j, x in enumerate(g)]; s = sum(W)
        for j, x in enumerate(W): PT[j // len(EX)] += x / s; PN[j % len(EX)] += x / s


def pct(P, X, q):
    c = 0; s = sum(P)
    for p, x, y in zip(P, X, [X[0]] + X):
        if c + p / s >= q: return y + (x - y) * (q - c) / (p / s)
        c += p / s


print('     first light', ', '.join(day(pct(PT, T0, q)) for q in (.16, .5, .84)), '(16, 50, 84 %)')
for q, lo, hi in ((.16, 3106.0, 3106.5), (.5, 3107.3, 3107.7), (.84, 3108.2, 3108.6)): check(f'first light, BTJD, {100 * q:.0f} %', pct(PT, T0, q), lo, hi)
check('exponent of the rise', pct(PN, EX, .5), 2.1, 2.4)

# 4. early bump: found nine times in ten if it lasts 1 to 3 days and reaches 7 % of the peak
for r in tab('bump_test.csv'):
    if r['bump_length_days_fwhm'] in ('1', '2', '3'): check(f"bump of {r['bump_length_days_fwhm']} d and 7 % found", float(r['found_if_7_percent_of_peak']), .9, 1)

# 5. noise in quiet sky, as a share of the peak in 30 minutes
r = [x for x in tab('tess_2hour.csv') if 3098 < float(x['btjd']) < 3104.4]; y = col(r, 'flux_e_s'); m = sum(y) / len(y); check('noise in 30 minutes, % of the peak', 200 * math.sqrt(sum((x - m) ** 2 for x in y) / (len(y) - 1)) / fp, 1, 4)

# 6. sector 67: level for a week
r = [x for x in tab('tess_sector67.csv') if 3140.6 < float(x['btjd']) < 3148]; y = col(r, 'flux_joined_e_s'); m = sum(y) / len(y); check('level part, % of the peak', 100 * m / fp, 60, 75); check('largest departure from level, % of the peak', 100 * max(abs(x - m) for x in y) / fp, 0, 5)

# 7. ATLAS
a = {(x['mjd_utc'].split('.')[0], x['filter']): (float(x['flux_uJy']), float(x['err_uJy'])) for x in tab('atlas_nights.csv')}
check('ATLAS 11 June, in units of its error', a['60106', 'o'][0] / a['60106', 'o'][1], -1, 1); check('ATLAS 11 June, 3-sigma limit, magnitude', 23.9 - 2.5 * math.log10(3 * a['60106', 'o'][1]), 20.0, 20.2)
check('ATLAS 18 June, in units of its error', a['60113', 'c'][0] / a['60113', 'c'][1], 10, 15); o = max((v[0], k) for k, v in a.items() if k[1] == 'o'); check('ATLAS brightest night, MJD', float(o[1][0]), 60127, 60127); check('ATLAS peak, orange magnitude', 23.9 - 2.5 * math.log10(o[0]), 16.4, 16.5)

# 8. type
r = tab('template_fits.csv'); c = [k for k in r[0] if k.startswith('chi2')]; cc = [x for x in r if x['template'].startswith('SN')]; ia = {x['template']: x for x in r}
check('core-collapse templates', len(cc), 66, 66); check('normal Type Ia, chi-square for 73 points', float(ia['Ia Hsiao'][c[0]]), 70, 82); check('1991T-like', float(ia['Ia-91T Nugent'][c[0]]), 70, 82); check('best core-collapse template', min(float(x[c[0]]) for x in cc), 275, 290)
check('core-collapse templates that fit as well as a normal Ia up to 11 July', sum(float(x[c[2]]) <= float(ia['Ia Hsiao'][c[2]]) for x in cc), 10, 30)
print('all checks passed' if not bad else f'{bad} checks failed'); sys.exit(bool(bad))
