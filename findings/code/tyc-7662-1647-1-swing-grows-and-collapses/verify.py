"""Recomputes every quoted number from the tables in this folder. Python standard library only, about a minute.
python3 verify.py            prints all numbers, compares them with swings.csv and with the text of the entry; stops with an error if one differs
python3 verify.py --write    writes swings.csv anew"""
import csv, math, os, sys
from operator import mul
H = os.path.dirname(os.path.abspath(__file__)); BAD = []; TEXT = []; P, T0 = 1.638246, 56000.0; TAU = 2 * math.pi
dot = lambda a, b: sum(map(mul, a, b)); year = lambda t: 2000 + (t - 51544.5) / 365.25; median = lambda x: sorted(x)[len(x) // 2]
table = lambda n: list(csv.DictReader(open(os.path.join(H, n), newline='')))

def solve(A, b):
    n = len(b); M = [list(A[i]) + [b[i]] for i in range(n)]
    for i in range(n):
        p = max(range(i, n), key=lambda r: abs(M[r][i])); M[i], M[p] = M[p], M[i]
        for r in range(i + 1, n): f = M[r][i] / M[i][i]; M[r] = [a - f * c for a, c in zip(M[r], M[i])]
    x = [0.0] * n
    for i in reversed(range(n)): x[i] = (M[i][n] - dot(M[i][i + 1:n], x[i + 1:])) / M[i][i]
    return x
def lsq(X, y, w):
    """weighted least squares, X = list of columns; returns coefficients and chi-square"""
    W = [[a * b * b for a, b in zip(c, w)] for c in X]; A = [[dot(u, v) for v in X] for u in W]; r = [dot(u, y) for u in W]; s = solve(A, r); return s, dot([a * b * b for a, b in zip(y, w)], y) - dot(s, r)
def check(what, value, digits, quoted, text=None):
    """value rounded to digits must equal quoted; text: how the entry writes it"""
    good = f'{value:.{digits}f}' == quoted; print(f'  {"ok " if good else "BAD"} {what}: {value:.{digits + 1}f}  quoted {quoted}'); BAD.extend([] if good else [what]); TEXT.append(quoted if text is None else text)
def true(what, good, *text): print('  ok ' if good else '  BAD', what); BAD.extend([] if good else [what]); TEXT.extend(text)

ROWS = []; S = {}
print('1. TESS: swing in each sector (three waves of the beat, a slope for each orbit)')
def tess(name, col='dmag_r20'):
    O = {}; R = table(name)
    for s in sorted({int(r['sector']) for r in R}):
        t = [float(r['mjd_sun']) for r in R if int(r['sector']) == s]; y = [float(r[col]) for r in R if int(r['sector']) == s]; cut = [0] + [i for i in range(1, len(t)) if t[i] - t[i - 1] > .8] + [len(t)]; X = []; use = [0.] * len(t)
        for a, b in zip(cut, cut[1:]):
            if b - a < 20: continue
            use[a:b] = [1.] * (b - a); m = sum(t[a:b]) / (b - a); X += [[1. if a <= i < b else 0. for i in range(len(t))], [(t[i] - m) / 6 if a <= i < b else 0. for i in range(len(t))]]
        n = len(X)
        for k in (1, 2, 3): u = [TAU * k * (a - T0) / P for a in t]; X += [list(map(math.cos, u)), list(map(math.sin, u))]
        w = use[:]
        for _ in range(4): c = lsq(X, y, w)[0]; r = [q - dot(c, z) for q, z in zip(y, zip(*X))]; lim = 4 * 1.4826 * median([abs(v) for v, g in zip(r, w) if g]); w = [u if abs(v) < lim else 0. for v, u in zip(r, use)]
        c = c[n:]; W = [sum(c[2 * k] * math.cos(TAU * (k + 1) * j / 500) + c[2 * k + 1] * math.sin(TAU * (k + 1) * j / 500) for k in range(3)) for j in range(500)]; O[s] = (max(W) - min(W), math.atan2(c[1], c[0]) / TAU % 1, c, year(sum(t) / len(t)), year(t[0]), year(t[-1]), len(t))
    return O
T = tess('tess.csv'); T1, T3, TN = tess('tess.csv', 'dmag_r15'), tess('tess.csv', 'dmag_r30'), tess('tess_neighbour.csv')
for s, q in T.items(): e = max(.0004, (max(T1[s][0], q[0], T3[s][0]) - min(T1[s][0], q[0], T3[s][0])) / 2, .004 * q[0]); S.setdefault('TESS', []).append((q[3], q[0], e)); ROWS.append(('TESS', '%.3f' % q[3], '%.3f' % q[4], '%.3f' % q[5], q[6], '%.4f' % q[0], '%.4f' % e, '%.3f' % q[1])); print('  sector %3d, %.2f: %.4f +/- %.4f mag, phase %.3f; neighbour %.4f' % (s, q[3], q[0], e, q[1], TN[s][0]))
true('the neighbour never swings by more than 0.001 mag', max(q[0] for q in TN.values()) < .001, '0.001 mag'); check('2019', T[8][0], 3, '0.013'); check('2023, second sector', T[62][0], 2, '0.17'); check('2025', T[89][0], 3, '0.011'); check('2026, last sector', T[111][0], 3, '0.022')
# wave shape, taken from 2023: second and third wave grow with the square and the cube of the first
h = [(T[61][2][i] + T[62][2][i]) / 2 for i in range(6)]; A = [math.hypot(h[2 * j], h[2 * j + 1]) for j in range(3)]; ph = [math.atan2(-h[2 * j + 1], h[2 * j]) for j in range(3)]; R2, R3, D2, D3 = A[1] / A[0] ** 2, A[2] / A[0] ** 3, ph[1] - 2 * ph[0], ph[2] - 3 * ph[0]

def shape(u, k): x = TAU * u; return math.cos(x), R2 / k * math.cos(2 * x + D2), R3 / k / k * math.cos(3 * x + D3)
AMP = [-.05 + .001 * i for i in range(50)] + [.0005 * i for i in range(700)]; TAB = {}
def full(k):
    """full swing for each amplitude, for light in which the star swings k times as much as in TESS light"""
    if k not in TAB: g = [shape(j / 100, k) for j in range(100)]; TAB[k] = [math.copysign(max(v) - min(v), a) for a in AMP for v in [[a * (x + abs(a) * y + a * a * z) for x, y, z in g]]]
    return TAB[k]
def swing(t, m, k, phase, floor, mean=None, jack=True):
    """clock and wave shape held; free: size and mean brightness. Returns swing, error, mean"""
    G = [shape((x - T0) / P - phase, k) for x in t]
    def go(I):
        B = []
        for a in AMP:
            r = [m[i] - a * (G[i][0] + abs(a) * G[i][1] + a * a * G[i][2]) for i in I]; q = sum(r) / len(r) if mean is None else mean; B.append(sum((v - q) ** 2 for v in r) / floor ** 2)
        j = min(range(len(B)), key=B.__getitem__); return j, B
    n = len(t); j, B = go(range(n)); F = full(k); f = max(1, B[j] / max(1, n - (2 if mean is None else 1))); near = [F[i] for i in range(len(AMP)) if B[i] < B[j] + f]; e = (max(near) - min(near)) / 2
    if jack and 4 < n < 12: J = [F[go([i for i in range(n) if i != q])[0]] for q in range(n)]; c = sum(J) / n; e = max(e, math.sqrt((n - 1) / n * sum((v - c) ** 2 for v in J)))
    return F[j], e
def add(name, t, *q): S.setdefault(name, []).append((year(sum(t) / len(t)), q[0], q[1])); ROWS.append((name, '%.3f' % year(sum(t) / len(t)), '%.3f' % year(min(t)), '%.3f' % year(max(t)), len(t), '%.4f' % q[0], '%.4f' % q[1], ''))

print('2. ASAS-3, visible light, quarter by quarter')
def asas(name, tag, win=None):
    R = table(name); med = {f: median([float(r['mag']) for r in R if r['field'] == f]) for f in {r['field'] for r in R}}; Q = [(float(r['mjd_sun']), float(r['mag']) - med[r['field']]) for r in R]; Q = [q for q in Q if abs(q[1]) < .4]
    for a, b, n in win or [(2000.75 + .25 * i, 2001 + .25 * i, 12) for i in range(36)]:
        q = [x for x in Q if a <= year(x[0]) < b]
        if len(q) >= n: t, m = zip(*q); add(tag, t, *swing(t, m, 1 / .6, .80, .03))
asas('asas.csv', 'ASAS-3'); asas('asas_neighbour.csv', 'ASAS-3 neighbour'); asas('asas.csv', 'ASAS-3 weeks', [(2005.75, 2006.065, 6), (2006.065, 2006.15, 6), (2006.15, 2006.23, 6), (2006.23, 2006.312, 6), (2006.312, 2006.39, 6)])
for x in S['ASAS-3'] + S['ASAS-3 weeks']: print('  %.2f: %.3f +/- %.3f' % x)
W = S['ASAS-3 weeks']; check('late 2005 to January 2006', W[0][1], 2, '0.46'); check('May 2006', W[-1][1], 2, '0.10'); check('its error', W[-1][2], 2, '0.02', '')
check('quarter at the start of 2001', S['ASAS-3'][1][1], 2, '0.03'); true('neighbour of the same colour stays below 0.03 mag', max(abs(x[1]) for x in S['ASAS-3 neighbour']) < .03, '0.03 mag')

print('3. Gaia, broad visible light (g) and the blue and red halves')
GA = {b: [(float(r['mjd_sun']), float(r['mag'])) for r in table('gaia_dr4.csv') if r['band'] == b] for b in ('g', 'bp', 'rp')}; GP = {'g': (.687, 1 / .843), 'bp': (.682, 1.55), 'rp': (.689, 1.)}
for b, Q in GA.items():
    cut = [0] + [i for i in range(1, len(Q)) if Q[i][0] - Q[i - 1][0] > 25] + [len(Q)]; i = 0
    while i < len(cut) - 1:
        j = i + 1
        while j < len(cut) - 1 and cut[j] - cut[i] < 6 and Q[cut[j + 1] - 1][0] - Q[cut[i]][0] < 120: j += 1
        if cut[j] - cut[i] >= 5: t, m = zip(*Q[cut[i]:cut[j]]); add('Gaia ' + b, t, *swing(t, m, GP[b][1], GP[b][0], .004))
        i = j
for x in S['Gaia g']: print('  %.2f: %.3f +/- %.3f' % x)
mean = 10.3265
for a, b in ((2017.6, 2017.7), (2017.7, 2017.9), (2017.9, 2018.0)): t, m = zip(*[q for q in GA['g'] if a < year(q[0]) < b]); add('Gaia g, single visits', t, *swing(t, m, 1 / .843, .687, .004, mean)); print('  collapse, %.2f: %.3f +/- %.3f (mean brightness held)' % S['Gaia g, single visits'][-1])
V = S['Gaia g, single visits']; L = min(S['Gaia g'], key=lambda q: abs(q[0] - 2018.11)); check('April 2017', min(S['Gaia g'], key=lambda q: abs(q[0] - 2017.27))[1], 2, '0.30'); check('August 2017', V[0][1], 1, '0.3', ''); check('December 2017', V[2][1], 2, '0.05'); check('February 2018', L[1], 2, '0.02')

print('4. Bochum, red light (r) and near infrared (i)')
B = [(float(r['mjd']), float(r['mag']), r['band']) for r in table('bochum.csv') if r['star'] == 'star']; BM = {'r': 10.276, 'i': 9.557}
for a, b in ((2011.3, 2011.5), (2011.9, 2012.1), (2013, 2013.5), (2014, 2014.5), (2015, 2015.5), (2017, 2017.5)):
    q = [x for x in B if x[2] == 'r' and a < year(x[0]) < b]; t = [x[0] for x in q]; add('Bochum r', t, *swing(t, [x[1] for x in q], 1.13, .677, .008, BM['r'], False)); print('  %.2f: %.3f +/- %.3f, %d nights' % (S['Bochum r'][-1] + (len(q),)))
b_ = S['Bochum r']; check('2013', b_[2][1], 2, '0.02'); check('2017', b_[5][1], 2, '0.32')

print('5. Growth: slope of the natural logarithm of the swing')
def expo(q, extra, what):
    """swing = s * exp(g * (year - x0)), errors plus a share of the swing; returns g, error, chi-square"""
    e = [math.hypot(x[2], extra * x[1]) for x in q]; x0 = sum(x[0] for x in q) / len(q); s, g = q[0][1], .5; s = median([x[1] for x in q])
    for _ in range(60):
        f = [math.exp(g * (x[0] - x0)) for x in q]; X = [f, [s * v * (x[0] - x0) for v, x in zip(f, q)]]; w = [1 / v for v in e]; d, c = lsq(X, [x[1] - s * v for x, v in zip(q, f)], w); s += max(-.5 * s, min(.5 * s, d[0])); g += max(-.2, min(.2, d[1]))
    c = sum(((x[1] - s * math.exp(g * (x[0] - x0))) / v) ** 2 for x, v in zip(q, e)); M = [[dot([a * v * v for a, v in zip(p, w)], r) for r in X] for p in X]; er = math.sqrt(M[0][0] / (M[0][0] * M[1][1] - M[0][1] ** 2) * max(1, c / max(1, len(q) - 2))); print('  %s: %.3f +/- %.3f a year, doubles in %.2f years, chi-square %.1f for %d' % (what, g, er, math.log(2) / g, c, len(q) - 2)); return g, er, c, s, x0
cut = lambda n, a, b: [x for x in S[n] if a < x[0] < b]
gA = expo(cut('ASAS-3', 2000, 2005.6), .03, 'ASAS-3, 2000.9 to 2005.4'); gG = expo(cut('Gaia g', 2014, 2016.6), .02, 'Gaia, 2014.9 to 2016.5'); gT = expo(cut('TESS', 2019, 2024), .02, 'TESS, 2019.1 to 2023.2'); gN = expo(cut('TESS', 2025, 2027), .02, 'TESS, 2025.1 to 2026.9')
for n in ('g', 'bp', 'rp'): expo(cut('Gaia ' + n, 2014, 2017.1), .02, 'Gaia %s, one window more' % n)
def bochum():
    b = None
    for i in range(35):
        g = .45 + .01 * i; c = 0; u = {'r': [], 'i': []}; E = {}
        for s0 in [.07 + .002 * j for j in range(22)]:
            for bd, k, f, sg in (('r', 1.13, 1., .007), ('i', .95, .84, .009)):
                r = []
                for t, m, z in B:
                    if z != bd or year(t) < 2012.5: continue
                    s = s0 * f * math.exp(g * (year(t) - 2015)); F = full(k); a = AMP[min(range(50, len(AMP)), key=lambda q: abs(F[q] - s))]; h = shape((t - T0) / P - .677, k); r.append(m - a * (h[0] + a * h[1] + a * a * h[2]))
                q = sum(r) / len(r); u[bd] = sum((v - q) ** 2 for v in r) / sg ** 2
            E[s0] = u['r'] + u['i']
        s0 = min(E, key=E.get); b = (b or []) + [(E[s0], g, s0)]
    m = min(b); near = [x[1] for x in b if x[0] < m[0] + 1]; return m[1], (max(near) - min(near)) / 2, m[0]
gB = bochum(); print('  Bochum, 2013.1 to 2017.1, both bands: %.2f +/- %.2f, chi-square %.0f for 31' % gB)
check('ASAS-3', gA[0], 2, '0.60', '0.60 ± 0.04'); check('error', gA[1], 2, '0.04', ''); check('Gaia', gG[0], 2, '0.63', '0.63 ± 0.04'); check('error', gG[1], 2, '0.04', ''); check('TESS', gT[0], 3, '0.635', '0.635 ± 0.008'); check('error', gT[1], 3, '0.008', ''); check('Bochum', gB[0], 2, '0.63', '0.63 ± 0.03'); true('its error is at most 0.03', gB[1] <= .03)
check('doubles in', math.log(2) / gT[0], 1, '1.1', '1.1 years'); a, b = T[89], T[109]; check('present rise, 2025.15 to 2026.80', math.log(b[0] / a[0]) / (b[3] - a[3]), 2, '0.37'); check('growth per beat in per cent', 100 * gT[0] * P / 365.25, 1, '0.3', '0.3%')
x = [T[111][3] + math.log(s / T[111][0]) / gT[0] for s in (.10, .17, .25)]; print('  at the usual pace the swing reaches 0.10 mag in %.1f, 0.17 in %.1f, 0.25 in %.1f' % tuple(x)); true('0.10 mag in 2029; size of earlier collapses in 2030 to 2031', 2029 < x[0] < 2030 and 2029.9 < x[1] and x[2] < 2031, '2029', '2030')
z = [math.log(s / T[111][0]) * (1 / .37 - 1 / gT[0]) for s in (.10, .25)]; true('at the present pace %.1f to %.1f years later' % tuple(z), [round(v) for v in z] == [2, 3], 'two to three years later')
q = [(gA, 1), (gG, 1), (gT, 1), (gB, 1)]; w = [1 / g[1] ** 2 for g, _ in q]; m = sum(v * g[0] for v, (g, _) in zip(w, q)) / sum(w); true('the four rates agree: chi-square %.1f for 3' % sum(v * (g[0] - m) ** 2 for v, (g, _) in zip(w, q)), sum(v * (g[0] - m) ** 2 for v, (g, _) in zip(w, q)) < 4)

print('6. TESS, 2019 to 2023: exponential, straight line, or two steady waves beating against each other')
q = cut('TESS', 2019, 2024); e = [math.hypot(x[2], .02 * x[1]) for x in q]; line = lsq([[1.] * len(q), [x[0] - 2021 for x in q]], [x[1] for x in q], [1 / v for v in e])[1]; best = (1e9,)
for L in [3 + .25 * i for i in range(20)] + [8 + i for i in range(53)]:
    for j in range(200):
        t0 = 2012 + .06 * j; s2 = [math.sin(math.pi * (x[0] - t0) / L) ** 2 for x in q]
        for lo in (0, .003, .006, .009, .012):
            u = [(x[1] ** 2 - lo * lo) for x in q]; k0 = max(1e-9, dot(u, s2) / dot(s2, s2))
            for f in (.05, .1, .2, .3, .45, .6, .75, .9, 1., 1.1): v = [math.sqrt(lo * lo + f * k0 * z) for z in s2]; c = sum(((x[1] - a) / b) ** 2 for x, a, b in zip(q, v, e)); best = min(best, (c, L, t0, lo, v))
print('  chi-square: exponential %.1f, straight line %.0f, beating at best %.0f (cycle %.0f years; it would give %s mag instead of %s)' % (gT[2], line, best[0], best[1], ', '.join('%.3f' % v for v in best[4]), ', '.join('%.3f' % x[1] for x in q))); true('the exponential fits, the others miss by far', gT[2] < 3 and line > 500 and best[0] > 300)

print('7. Harvard plates, 1924 to 1953')
def harvard(n, a=1924, b=1954): R = [r for r in table(n) if a < float(r['year']) < b]; return [float(r['mjd_sun']) - T0 for r in R], [float(r['dmag']) for r in R], [1 / float(r['err']) for r in R], [float(r['year']) for r in R]
def beat(D, p, env=None):
    t, y, w, yr = D; c, d = [math.cos(TAU * x / p) for x in t], [math.sin(TAU * x / p) for x in t]
    if env: c, d = list(map(mul, c, env)), list(map(mul, d, env))
    return lsq([[1.] * len(t), c, d], y, w)
D = harvard('harvard.csv'); N = harvard('harvard_neighbour.csv'); check('plates of the star, 1924 to 1953', len(D[0]), 0, '788')
for D_, n in ((D, 'star'), (N, 'neighbour')):
    c0 = lsq([[1.] * len(D_[0])], D_[1], D_[2])[1]; g = min((beat(D_, 1.6380 + .00002 * i)[1], 1.6380 + .00002 * i) for i in range(31)); near = [1.6380 + .00002 * i for i in range(31) if beat(D_, 1.6380 + .00002 * i)[1] < g[0] + 1]; print('  %s: steady beat explains %.0f in chi-square, period %.5f d' % (n, c0 - g[0], g[1])); GN = c0 - g[0] if n == 'star' else GN; PH = g[1] if n == 'star' else PH; NB = c0 - g[0] if n == 'neighbour' else 0
check('beat on the plates', PH, 4, '1.6383', '1.6383'); true('beat clear on the plates (over 150), not in the neighbour (under 15)', GN > 150 and NB < 15)
b = {}
for i in range(31):
    L = 4 + .2 * i
    for j in range(20): env = [math.exp(.635 * (((x - 1940) / L - j / 20) % 1 * L - L)) for x in D[3]]; b[L] = min(b.get(L, (1e9,)), min((beat(D, p, env)[1], 1940 + j / 20 * L, p) for p in (1.63822, 1.63826, 1.6383)))
L = min(b, key=b.get); st = min(beat(D, 1.6380 + .00002 * i)[1] for i in range(31)); print('  regular cycle: best length %.1f years, collapse in %.1f, chi-square %.0f; steady beat %.0f' % (L, b[L][1], b[L][0], st)); true('best length between 5 and 6 years, better than a steady beat by more than 70', 5.2 <= L <= 6 and st - b[L][0] > 70, 'five to six years')
TC = [1928.0, 1934.2, 1940.1, 1945.2, 1950.4]
def free(g, TC=TC):
    """collapses on the given dates; size and phase of the beat free in each cycle"""
    t, y, w, yr = D; n = [sum(x > c for c in TC) for x in yr]; X = [[1.] * len(t)]
    for k in sorted(set(n)): e = [math.exp(g * (x - (TC + [1956.])[k])) if m == k else 0. for x, m in zip(yr, n)]; X += [[a * math.cos(TAU * z / 1.63828) for a, z in zip(e, t)], [a * math.sin(TAU * z / 1.63828) for a, z in zip(e, t)]]
    return lsq(X, y, w)[1]
R = [(free(.2 + .05 * i), .2 + .05 * i) for i in range(21)]; print('  growth from the plates alone, dates held: %.2f a year (within 4 in chi-square: %.2f to %.2f)' % (min(R)[1], min(r[1] for r in R if r[0] < min(R)[0] + 4), max(r[1] for r in R if r[0] < min(R)[0] + 4))); true('between 0.5 and 0.65; error of about 0.1', .5 <= min(R)[1] <= .65, '0.55 ± 0.10')
for k in range(1, 5): c = min((free(.635, TC[:k] + [TC[k] + .1 * i] + TC[k + 1:]), TC[k] + .1 * i) for i in range(-9, 10)); print('  collapse %.1f: best %.1f' % (TC[k], c[1])); true('found again', abs(c[1] - TC[k]) < .55, str(int(TC[k])))
t, y, w, yr = D; n = [sum(x > c for c in TC) for x in yr]; e = [math.exp(.635 * (x - (TC + [1956.])[k])) for x, k in zip(yr, n)]; c = beat(D, 1.63825, e)[0]; CYC = [('collapse %d' % (i + 1), '%.1f' % v) for i, v in enumerate(TC)] + [('top swing', '%.2f' % (2 * math.hypot(c[1], c[2])))]; print('  swing just before a collapse, one size and clock for all cycles: %s mag' % CYC[-1][1])
Y = {}
for s in range(1924, 1954):
    i = [j for j, x in enumerate(D[3]) if s - 1 / 3 <= x < s + 2 / 3]
    if len(i) < 10: continue
    q = [[v[j] for j in i] for v in D]; c, x2 = beat(q, 1.6383); X = [[1.] * len(i), [math.cos(TAU * x / 1.6383) for x in q[0]], [math.sin(TAU * x / 1.6383) for x in q[0]]]; M = [[dot([a * v * v for a, v in zip(p, q[2])], r) for r in X] for p in X]; er = [solve(M, [float(k == j) for k in range(3)])[j] for j in (1, 2)]; Y[s] = (sum(q[3]) / len(i), 2 * math.hypot(c[1], c[2]), 2 * math.sqrt(sum(er) / 2 * max(1, x2 / (len(i) - 3)))); ROWS.append(('Harvard', '%.3f' % Y[s][0], '%.3f' % min(q[3]), '%.3f' % max(q[3]), len(i), '%.4f' % Y[s][1], '%.4f' % Y[s][2], '')); print('  season %d: %.2f +/- %.2f mag, %d plates' % (s, Y[s][1], Y[s][2], len(i)))
check('season 1939', Y[1939][1], 2, '0.54', '0.54 ± 0.06'); check('error', Y[1939][2], 2, '0.06', ''); check('season 1941', Y[1941][1], 2, '0.13', '0.13 ± 0.06'); check('error', Y[1941][2], 2, '0.06', '')
G = [(r['what'], float(r['gain'])) for r in table('harvard_trials.csv')]; true('300 artificial steady stars: largest gain %.1f, star %.1f' % (max(g for a, g in G[2:]), G[0][1]), len(G) == 302 and max(g for a, g in G[2:]) < 5 < 50 < G[0][1], '300 artificial')

print('8. Clock from 2004 to 2026')
def phase(Q, waves):
    t, m = zip(*Q); X = [[1.] * len(t)]
    for k in range(1, waves + 1): X += [[math.cos(TAU * k * (x - T0) / P) for x in t], [math.sin(TAU * k * (x - T0) / P) for x in t]]
    c = lsq(X, m, [1.] * len(t))[0]; return math.atan2(c[2], c[1]) / TAU % 1
R = table('asas.csv'); med = {f: median([float(r['mag']) for r in R if r['field'] == f]) for f in {r['field'] for r in R}}; Q = [(float(r['mjd_sun']), float(r['mag']) - med[r['field']]) for r in R]; Q = [q for q in Q if abs(q[1]) < .4]
F = [('ASAS-3 2004-2006', phase([q for q in Q if 2004 < year(q[0]) < 2006.2], 2)), ('ASAS-3 2007-2008', phase([q for q in Q if 2007 < year(q[0]) < 2008.6], 1)), ('Gaia 2016', phase([q for q in GA['g'] if 2016 < year(q[0]) < 2017.1], 2))] + [('TESS %d' % s, q[1]) for s, q in T.items()]
print('  phase of the faintest moment:', ', '.join('%s %.3f' % f for f in F)); v = [f[1] for f in F]; check('farthest from the middle, in beats', (max(v) - min(v)) / 2, 2, '0.06'); TEXT.append('1.6382')

print('9. Size of the star, and the line of Cepheids')
C = table('overtone_cepheids.csv'); lum = lambda r: float(r['g_mag']) - 1.9 * float(r['bp_rp']) + 5 * math.log10(float(r['parallax_mas']) / 100); me = [r for r in C if r['gaia_dr4'] == '5529523007785725824'][0]; Q = [(math.log10(float(r['period_d'])), lum(r)) for r in C if r is not me]
for _ in range(10): c = lsq([[1.] * len(Q), [q[0] for q in Q]], [q[1] for q in Q], [1.] * len(Q))[0]; r = [q[1] - c[0] - c[1] * q[0] for q in Q]; lim = 3 * 1.4826 * median([abs(v) for v in r]); Q = [q for q, v in zip(Q, r) if abs(v) < lim]
W_ = lum(me); d = W_ - c[0] - c[1] * math.log10(float(me['period_d'])); sc = math.sqrt(sum(v * v for v in r) / len(r)); print('  dust-free brightness %.2f mag; %d overtone Cepheids, scatter %.2f' % (W_, len(Q), sc)); check('distance from their line', abs(d), 1, '0.1', '0.1 mag')
RR = []
for T_, c0, bc in ((5400, .90, -.08), (6000, .70, -.01), (6500, .55, .02), (7000, .42, .03)): RR.append(math.sqrt(10 ** (-.4 * (W_ + 1.9 * c0 + bc - 4.74))) * (5772 / T_) ** 2); print('  %d K: %.0f solar radii; a spin of 1.638 d needs %.0f km/s, it breaks up at %.0f km/s (5 solar masses)' % (T_, RR[-1], 50.6 * RR[-1] / P, 436.8 * math.sqrt(5 / RR[-1])))
true('30 to 35 solar radii', 29.5 < min(RR) and max(RR) < 35.5, '30 to 35'); true('spin of about 1,000 km/s, at least five times the break-up speed', all(900 < 50.6 * r / P < 1100 and 50.6 * r / P > 5 * 436.8 * math.sqrt(5 / r) for r in RR), '1,000 km/s', 'five times'); a = 215.03 * (10 * (P / 365.25) ** 2) ** (1 / 3); print('  an orbit of 1.638 d (10 solar masses together) is %.0f solar radii wide' % a); true('smaller than the star', a < min(RR))

check('Gaia, first window', S['Gaia g'][0][1], 2, '0.08'); check('swing before a collapse, Harvard', float(CYC[-1][1]), 1, '0.6')
TEXT += ['0.46 mag in January 2006 to 0.10 ± 0.02', 'from 0.3 in August 2017 to 0.05 in December (two points each) and 0.02 in February', '0.03 to 0.46 |', '0.02 to 0.32 |', '0.08 to 0.30 |', '0.013 to 0.17 |', 'to about 0.6 |', 'from 0.011 mag in early 2025 to 0.022 in late 2026, only 0.37 a year', '0.10 mag in red light in 2029', 'below 0.03 mag in ASAS-3 and below 0.001 mag in TESS', 'a rate of 0.63 the', '1934, 1940, 1945, 1950 |', 'about 1934, 1940, 1945 and 1950', 'in 1939 to 0.13', 'over five times the speed']
K = {r['kind']: float(r['fainter_than_overtones']) for r in table('cepheid_kinds.csv')}; true('older kinds of Cepheid at this beat are %.2f to %.2f mag fainter' % (K['anomalous, first overtone'], K['Type II']), round(K['anomalous, first overtone'], 1) == .7 and round(K['Type II']) == 2 and .7 <= K['anomalous, fundamental'] + .05 <= 2, '0.7 to 2 mag fainter')
for n, a, b in (('Harvard', 1924, 1953), ('ASAS-3', 2000, 2009), ('Bochum r', 2011, 2017), ('Gaia g', 2014, 2020), ('TESS', 2019, 2026)): q = [r for r in ROWS if r[0] == n]; true('years of ' + n, int(float(min(r[2] for r in q))) == a and int(float(max(r[3] for r in q))) == b, '| %d-%d | %s' % (a, b, n.split()[0]))
TEXT += ['| 0.60 ± 0.04 | 2006 |', '| 0.63 ± 0.03 | 2011, from three nights |', '| 0.63 ± 0.04 | 2017 |', '| 0.635 ± 0.008 | 2023-2025, fall not seen |', '"1.6382 days"', 'at most 0.06 beats from one clock, 2004 to 2026', '"doubles every 1.1 years"', 'Collapse of 2006\n    value: "0.46 to 0.10 mag"', 'Collapse of 2017\n    value: "0.3 to 0.05 mag"', 'Harvard: 1934, 1940, 1945, 1950. Today: 2006, 2011, 2017, 2023-2025', 'ASAS-3 (2000-2009) and Gaia (2014-2020) each watched the 1.638-day beat', 'in 2006 and 2017. TESS followed the next rise to 2023 and found it collapsed by 2025', 'double the swing every 1.1 years within', 'The rise since 2025 is slower', 'Harvard plates of 1924 to 1953', 'the swing doubles every 1.1 years', 'The rises of 2001-2005, 2013-2017 and 2019-2023', '0.13 ± 0.06 in 1941', 'None of 300 artificial', 'Its 1.638-day beat', 'turn once in 1.638 days', 'came after early 2025', 'around 2030 or 2031', 'in cycles of 3.3 and 14.5 years', '5150.3, every 3.4 years', 'full swing of the 1.638-day beat']
HEAD = ('source', 'year', 'from', 'to', 'points', 'swing_mag', 'error', 'phase'); fn = os.path.join(H, 'swings.csv')
if '--write' in sys.argv: csv.writer(open(os.path.join(H, 'harvard_cycle.csv'), 'w', newline=''), lineterminator='\n').writerows([('what', 'value')] + CYC); csv.writer(open(fn, 'w', newline=''), lineterminator='\n').writerows([HEAD] + ROWS); print('swings.csv written,', len(ROWS), 'rows')
elif [tuple(map(str, r)) for r in ROWS] != [tuple(r.values()) for r in table('swings.csv')]: BAD.append('swings.csv differs from the recomputed table')
if [tuple(r.values()) for r in table('harvard_cycle.csv')] != CYC: BAD.append('harvard_cycle.csv differs')
E = os.path.join(H, '..', '..', os.path.basename(H) + '.md')
if os.path.exists(E):
    text = open(E, encoding='utf-8').read(); miss = [q for q in TEXT if q and q not in text]; BAD += ['not in the entry: ' + q for q in miss]; print('%d quoted strings looked up in the entry, %d missing' % (len([q for q in TEXT if q]), len(miss)))
print('ALL GOOD' if not BAD else 'PROBLEMS: ' + '; '.join(BAD)); sys.exit(bool(BAD))
