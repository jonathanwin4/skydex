"""Recomputes every quoted number from the tables in this folder. Python standard library only, about a minute.
python3 verify.py            prints all numbers, compares them with swings.csv and with the text of the entry; stops with an error if one differs
python3 verify.py --write    writes swings.csv anew"""
import csv, math, os, random, sys
from operator import mul
H = os.path.dirname(os.path.abspath(__file__)); BAD = []; TEXT = []
F1, FA, FB = 1 / .352267, 1 / .47206, 1 / .47396             # fast beat; the two slow waves of today
dot = lambda a, b: sum(map(mul, a, b)); year = lambda t: 2000 + (t - 51544.5) / 365.25
table = lambda n: list(csv.DictReader(open(os.path.join(H, n), newline='')))

def solve(A, b):
    n = len(b); M = [list(A[i]) + [b[i]] for i in range(n)]
    for i in range(n):
        p = max(range(i, n), key=lambda r: abs(M[r][i])); M[i], M[p] = M[p], M[i]
        for r in range(i + 1, n):
            f = M[r][i] / M[i][i]; M[r] = [a - f * c for a, c in zip(M[r], M[i])]
    x = [0.0] * n
    for i in reversed(range(n)): x[i] = (M[i][n] - dot(M[i][i + 1:n], x[i + 1:])) / M[i][i]
    return x

def cols(t, terms, base):
    """base columns, then cosine and sine of every wave; terms = [(frequency, waves), ...]"""
    X = [list(c) for c in base]
    for f, h in terms:
        for k in range(1, h + 1): a = [2 * math.pi * k * f * x for x in t]; X += [list(map(math.cos, a)), list(map(math.sin, a))]
    return X

def fit(t, y, w, terms, base=None, block=None, n=0, seed=1):
    """weighted least squares; returns coefficients, chi-square and, with block, n sets of coefficients from resampled nights"""
    X = cols(t, terms, base or [[1.0] * len(t)]); m = len(X); S = {}
    for g in (sorted(set(block)) if block else [0]):
        i = [k for k in range(len(t)) if not block or block[k] == g]; Z = [[c[k] for k in i] for c in X]; W = [w[k] ** 2 for k in i]; Y = [y[k] for k in i]; V = [list(map(mul, c, W)) for c in Z]
        S[g] = [[dot(V[a], Z[b]) if b >= a else 0 for b in range(m)] for a in range(m)], [dot(v, Y) for v in V], dot(map(mul, Y, W), Y)
    def go(G):
        A = [[sum(S[g][0][min(a, b)][max(a, b)] for g in G) for b in range(m)] for a in range(m)]; r = [sum(S[g][1][a] for g in G) for a in range(m)]; s = solve(A, r); return s, sum(S[g][2] for g in G) - dot(s, r)
    s, c = go(list(S)); R = random.Random(seed); o = []
    while len(o) < n:
        try: o.append(go([R.choice(list(S)) for _ in S])[0])
        except ZeroDivisionError: pass
    return s, c, o

def scan(t, y, w, lo, hi, step, terms=()):
    """share of the scatter explained by one more wave, for every frequency; returns the list and the three best separate periods"""
    Q = []
    for c in cols(t, terms, [[1.0] * len(t)]):
        c = list(map(mul, c, w))
        for q in Q: d = dot(q, c); c = [a - d * b for a, b in zip(c, q)]
        n = math.sqrt(dot(c, c)); Q.append([a / n for a in c])
    def out(c):
        for q in Q: d = dot(q, c); c = [a - d * b for a, b in zip(c, q)]
        return c
    y = out(list(map(mul, y, w))); c0 = dot(y, y); P = []; f = lo
    while f < hi:
        a = [2 * math.pi * f * x for x in t]; u = out(list(map(mul, map(math.cos, a), w))); v = out(list(map(mul, map(math.sin, a), w))); uu, vv, uv, uy, vy = dot(u, u), dot(v, v), dot(u, v), dot(u, y), dot(v, y); D = uu * vv - uv * uv
        P.append(((uy * uy * vv - 2 * uy * vy * uv + vy * vy * uu) / D / c0 if D > 1e-6 * uu * vv else 0, f)); f += step
    P.sort(reverse=True); B = []
    for p, f in P:
        if all(abs(f - q) > 20 * step for _, q in B): B.append((p, f))
        if len(B) == 3: break
    return B
sd = lambda x: (lambda m: math.sqrt(sum((a - m) ** 2 for a in x) / (len(x) - 1)))(sum(x) / len(x))
size = lambda s, i: 2 * math.hypot(s[i], s[i + 1])

def check(what, value, digits, quoted, text=None):
    """value rounded to digits must equal quoted; text: how the entry writes it"""
    good = f'{value:.{digits}f}' == quoted; print(f'  {"ok " if good else "BAD"} {what}: {value:.{digits + 1}f}  quoted {quoted}'); BAD.extend([] if good else [what]); TEXT.append(quoted if text is None else text)

ROWS = []
print('1. Siding Spring, 2005 to 2007')
C = [(float(r['mjd_sun']), float(r['mag']), 1 / math.hypot(float(r['mag_err']), .06)) for r in table('catalina.csv')]; era = lambda a, b: [list(x) for x in zip(*[r for r in C if a <= year(r[0]) < b])]
t, y, w = era(2005, 2008); t = [x - 54000 for x in t]; B = scan(t, y, w, 1.2, 4.6, .12 / (t[-1] - t[0])); print('  strongest periods between 0.22 and 0.83 d, blind:', ', '.join('%.4f d (%.2f)' % (1 / f, p) for p, f in B)); check('blind slow period', 1 / B[0][1], 3, '0.474')
print('2. Siding Spring, three spans; both periods free, best pair found by tests.py')
for r in table('catalina_fits.csv'):
    a, b = map(int, r['years'].split('-')); t, y, w = era(a, b + 1); t = [x - 54500 for x in t]; f1, f0 = 1 / float(r['fast_period']), 1 / float(r['slow_period']); s, c, _ = fit(t, y, w, [(f1, 2), (f0, 2)]); q = {'2005-2007': ('0.12', '0.49', '4.0'), '2008-2010': ('0.31', '0.38', '1.2'), '2011-2013': ('0.26', '0.14', '0.6')}[r['years']]
    check(r['years'] + ' fast', size(s, 1), 2, q[0]); check(r['years'] + ' slow', size(s, 5), 2, q[1]); check(r['years'] + ' slow/fast', size(s, 5) / size(s, 1), 1, q[2], ''); TEXT += ['± %.2f' % float(r[k]) for k in ('fast_err', 'slow_err')]; check(r['years'] + ' slow period', 1 / f0, 4, {'2005-2007': '0.4743', '2008-2010': '0.4724', '2011-2013': '0.4722'}[r['years']], {2005: '0.4743', 2008: '0.4724'}.get(a, ''))
    now = min(fit(t, y, w, [(f1, 2), (x, 2)])[1] for x in (FA, FB)); print('      chi-square %.0f; with the slow periods of today at least %.0f' % (c, now)); ROWS.append((r['years'], 'Siding Spring', '%.3f' % size(s, 1), r['fast_err'], '%.3f' % size(s, 5), r['slow_err'], '', '', '%.2f' % (size(s, 5) / size(s, 1)), ''))
L = {(r['years'], r['true_ratio']): (float(r['found_this_or_more']), float(r['found_this_or_less'])) for r in table('catalina_limits.csv')}
for what, good in (('2005-2007: slow beat over 2.0 times as strong', L['2005-2007', '2'][0] < .025), ('2008-2010: 0.9 to 2.0', L['2008-2010', '0.8'][0] < .025 < L['2008-2010', '1'][0] and L['2008-2010', '1.8'][1] > .025 > L['2008-2010', '2.2'][1]), ('2011-2013: below 1.0 (95 per cent)', L['2011-2013', '1'][1] < .05)): print('  ok ' if good else '  BAD', what); BAD += [] if good else [what]
TEXT += ['over 2.0', '0.9 to 2.0', 'below 1.0']
Z = {r['years']: r for r in table('catalina_fits.csv')}; good = float(Z['2005-2007']['todays_state_gives_this']) == 0 and Z['2011-2013']['nights'] == '13'; print('  ok ' if good else '  BAD', "a star in today's state never gives the ratio of 2005-2007 in 400 trials; 13 nights in 2011-2013"); BAD += [] if good else ['planted stars']; TEXT += ['400 trials', '13 nights']

print('   second slow wave in 2005 to 2007 (periods of the other two waves from second_wave.py)')
t, y, w = era(2005, 2008); t = [x - 54000 for x in t]; c1 = fit(t, y, w, [(1 / .35223, 1), (1 / .47425, 2)])[1]; c2, PB = min((fit(t, y, w, [(1 / .35232, 1), (1 / .47426, 2), (1 / p, 1)])[1], p) for p in [.4712 + 2e-5 * i for i in range(91)]); s = fit(t, y, w, [(1 / .35232, 1), (1 / .47426, 2), (1 / PB, 1)])[0]
print('      chi-square %.0f with one slow wave, %.0f with two' % (c1, c2)); check('period of the second slow wave', PB, 4, '0.4722', 'A second slow wave of 0.4722 days'); check('its swing', size(s, 7), 1, '0.2', '(about 0.2 mag) ran beside it')

print('3. Gaia, 2014 to 2019')
G = table('gaia_dr4.csv'); t = [float(r['mjd_sun']) - 58000 for r in G]; y = [float(r['g_mag']) for r in G]; w = [1 / math.hypot(float(r['g_err']), .012) for r in G]
B = scan(t, y, w, 1.2, 4.6, .06 / (t[-1] - t[0]), [(F1, 2)]); print('  fast beat out, strongest periods left, blind:', ', '.join('%.4f d (%.2f)' % (1 / f, p) for p, f in B)); check('Gaia blind slow period', 1 / B[0][1], 4, '0.4721')
s, c, o = fit(t, y, w, [(F1, 2), (FA, 1), (FB, 1)], block=[int(2 * x) for x in t], n=200); check('fast', size(s, 1), 2, '0.34'); check('wave at 0.4721 d', size(s, 5), 2, '0.10'); check('wave at 0.4740 d', size(s, 7), 2, '0.04')
e = lambda o, f: '%.3f' % sd([f(q) for q in o]); ROWS.append(('2014-2019', 'Gaia', '%.3f' % size(s, 1), e(o, lambda q: size(q, 1)), '%.3f' % size(s, 5), e(o, lambda q: size(q, 5)), '%.3f' % size(s, 7), e(o, lambda q: size(q, 7)), '%.2f' % (size(s, 5) / size(s, 1)), '%.2f' % (size(s, 7) / size(s, 1)))); print('     errors', ROWS[-1][3], ROWS[-1][5], ROWS[-1][7])

span = lambda what, f, a, b, lo, hi: (check(what + ': slow/fast from', abs(a - b) / f, 1, lo, f'{lo} to {hi}'), check(what + ': slow/fast to', (a + b) / f, 1, hi, ''))
span('Gaia', size(s, 1), size(s, 5), size(s, 7), '0.2', '0.4')

print('4. ATLAS, 2017 to 2026 (cyan light divided by 1.40, the ratio of the fast swings)')
A = []
for r in table('atlas.csv'):
    k = 1.4 if r['filter'] == 'c' else 1; T = float(r['mjd_sun']); A.append((T - 59500, float(r['mag']) / k, 1 / math.hypot(float(r['mag_err']) / k, .03), r['site'] + r['filter'], math.floor(T + (0 if r['site'] in ('Haleakala', 'Mauna Loa') else .4)), year(T)))
def atlas(lo, hi, n=0):
    q = [r for r in A if lo <= r[5] < hi]; g = sorted({r[3] for r in q}); t, y, w, G_, N, _ = map(list, zip(*q)); s, c, o = fit(t, y, w, [(F1, 2), (FA, 1), (FB, 1)], [[float(x == u) for x in G_] for u in g], N, n); return s, c, o, len(g), len(t), len(set(N))
print('  beat cycle of the two slow waves: %.1f d' % (1 / (FA - FB))); check('cycle in days', 1 / (FA - FB), 0, '118')
W = {}
for lo, hi in [(a, a + 1) for a in range(2017, 2027)] + [(2017, 2020), (2020, 2023), (2017, 2023), (2024, 2027)]:
    s, c, o, i, n, m = atlas(lo, hi, 120); v = lambda q: (size(q, i), size(q, i + 4), size(q, i + 6), size(q, i + 4) / size(q, i), size(q, i + 6) / size(q, i)); x = v(s); d = [sd(z) for z in zip(*map(v, o))]; W[lo, hi] = x + tuple(d)
    ROWS.append((f'{lo}-{hi - 1}' if hi - lo > 1 else str(lo), 'ATLAS', '%.3f' % x[0], '%.3f' % d[0], '%.3f' % x[1], '%.3f' % d[1], '%.3f' % x[2], '%.3f' % d[2], '%.2f' % x[3], '%.2f' % x[4])); print('  %s: %4d images, %3d nights; fast %.3f; 0.4721 d %.3f(%.0f), 0.4740 d %.3f(%.0f); against the fast beat %.2f(%.0f), %.2f(%.0f)' % (ROWS[-1][0], n, m, x[0], x[1], 1e3 * d[1], x[2], 1e3 * d[2], x[3], 100 * d[3], x[4], 100 * d[4]))
print('  images:', len(A)); BAD += [] if len(A) == 3182 else ['images']; TEXT.append('3,182'); check('fast 2017-19', W[2017, 2020][0], 2, '0.28'); check('0.4721 d 2017-19', W[2017, 2020][1], 2, '0.07'); check('0.4740 d 2017-19', W[2017, 2020][2], 2, '0.03'); check('fast 2024-26', W[2024, 2027][0], 2, '0.28'); check('0.4721 d 2024-26', W[2024, 2027][1], 2, '0.05'); check('0.4740 d 2024-26', W[2024, 2027][2], 2, '0.09'); check('0.4740 d 2026', W[2026, 2027][2], 2, '0.10')
span('2017-2019', *W[2017, 2020][:3], '0.2', '0.4'); span('2024-2026', *W[2024, 2027][:3], '0.1', '0.5'); check('growth of the wave at 0.4740 d, 2017-2019 to 2024-2026', W[2024, 2027][4] / W[2017, 2020][4], 0, '3', 'tripled')
Y = [(a + .5 - 2022, W[a, a + 1]) for a in range(2017, 2027)]
for j, name in ((3, '0.4721'), (4, '0.4740')):
    z = [1 / q[j + 5] ** 2 for _, q in Y]; S0, S1, S2 = sum(z), dot(z, [x for x, _ in Y]), sum(a * x * x for a, (x, _) in zip(z, Y)); T0, T1 = dot(z, [q[j] for _, q in Y]), sum(a * x * q[j] for a, (x, q) in zip(z, Y)); D = S0 * S2 - S1 * S1; print('  %s d against the fast beat, trend per year: %+.3f +/- %.3f' % (name, (S0 * T1 - S1 * T0) / D, math.sqrt(S0 / D)))
level = 2022 + (1 - (S2 * T0 - S1 * T1) / D) / ((S0 * T1 - S1 * T0) / D); print('  at this pace the growing wave reaches the fast beat in %.0f' % level); good = 20 < level - 2026.9 < 30; BAD += [] if good else ['25 years']; TEXT.append('some 25 years')
print('  steady neighbours at the same periods: at most %.3f mag' % max(float(r[k]) for r in table('atlas_neighbours.csv') for k in ('fast', 'slow_4721', 'slow_4740'))); good = max(float(r[k]) for r in table('atlas_neighbours.csv') for k in ('fast', 'slow_4721', 'slow_4740')) <= .0100; BAD += [] if good else ['neighbours']; TEXT.append('0.01 mag')

print('5. TESS against ATLAS: strength of the slow beat (slow/fast) and time of its light maximum, sector by sector')
T = table('tess.csv'); QT = {'1': ('0.47', '0.42'), '28': ('0.26', '0.31'), '68': ('0.15', '0.07'), '95': ('0.28', '0.31'), '105': ('0.18', '0.20'), '106': ('0.36', '0.32')}; X = []
def drift(t):
    cut = [0] + [i for i in range(1, len(t)) if t[i] - t[i - 1] > .8] + [len(t)]; B_ = []
    for a, b in zip(cut, cut[1:]):
        m = sum(t[a:b]) / (b - a); h = (t[b - 1] - t[a]) / 2
        for k in range(3 if h > 1.5 else 1): B_.append([((t[i] - m) / h) ** k if a <= i < b else 0. for i in range(len(t))])
    return B_
def light(sec): return [float(r['mjd_sun']) for r in T if r['sector'] in sec], [float(r['light_percent']) for r in T if r['sector'] in sec]
FM = (FA + FB) / 2
for sec, (q1, q2) in QT.items():
    t, y = light((sec,)); mid = sum(t) / len(t); yr = int(year(mid)); base = drift(t); s, c, o = fit([x - mid for x in t], y, [1.] * len(t), [(F1, 3), (FM, 1)], base, [int(x) for x in t], 100); i = len(base); ratio = size(s, i + 6) / size(s, i)
    a, _, oa, k, _, _ = atlas(yr, yr + 1, 60); x = mid - 59500
    def model(a): z = complex(a[k + 4], -a[k + 5]) * complex(math.cos(2 * math.pi * FA * x), math.sin(2 * math.pi * FA * x)) + complex(a[k + 6], -a[k + 7]) * complex(math.cos(2 * math.pi * FB * x), math.sin(2 * math.pi * FB * x)); return 2 * abs(z) / size(a, k), -z
    m, z = model(a); p1, p2 = -math.atan2(s[i + 7], s[i + 6]) / 2 / math.pi, math.atan2(z.imag, z.real) / 2 / math.pi; dp = (p1 - p2 + .5) % 1 - .5; X.append((ratio, m, dp))
    print('  sector %3s, %.2f: TESS %.2f +/- %.2f, ATLAS %.2f +/- %.2f, maxima %.2f of a beat apart' % (sec, year(mid), ratio, sd([size(q, i + 6) / size(q, i) for q in o]), m, sd([model(q)[0] for q in oa]), abs(dp))); check('TESS sector ' + sec, ratio, 2, q1); check('ATLAS at that time', m, 2, q2); ROWS.append(('%.2f' % year(mid), 'TESS sector ' + sec, '', '', '', '', '', '', '%.3f' % ratio, 'ATLAS %.3f' % m))
print('  largest distance of the maxima: %.2f of a beat' % max(abs(x[2]) for x in X)); check('largest distance of the maxima', max(abs(x[2]) for x in X), 2, '0.07')
t, y = [], []
for sec in ('105', '106'): a, b = light((sec,)); s = fit([x - a[0] for x in a], b, [1.] * len(a), [(F1, 3), (FM, 1)], drift(a))[0]; k = size(s, len(drift(a))); t += a; y += [q / k for q in b]
base = drift(t); u = [x - t[0] for x in t]; c = {n: fit(u, y, [1.] * len(t), [(F1, 3), (f, 1)], base)[1] for n, f in (('0.4721', FA), ('0.4740', FB))}; P = [1 / (2.09 + .001 * i) for i in range(46)]; D = [fit(u, y, [1.] * len(t), [(F1, 3), (1 / p, 1)], base)[1] for p in P]; best = P[D.index(min(D))]; print('  2026, both sectors: leftover scatter with 0.4721 d %.3f, with 0.4740 d %.3f, best at %.4f d' % (c['0.4721'], c['0.4740'], best)); BAD += [] if c['0.4740'] < c['0.4721'] else ['TESS 2026 period']

P0 = 1 / float(Z['2005-2007']['slow_period']); check('old slow period against 0.4740 d, per cent', 100 * (FB * 1 / P0 - 1), 1, '0.1', 'within 0.1%'); check('second old wave against 0.4721 d, per cent', 100 * (FA * PB - 1), 1, '0.0', 'match the two of 2005-2007 within 0.1%'); check('fast / slow period', FA / F1, 3, '0.746', ''); check('fast / slow period', FB / F1, 3, '0.743', ''); TEXT += ['0.742 to 0.748', '0.3523']
print('6. Tables and text'); head = ['years', 'telescope', 'fast', 'fast_err', 'slow_4721', 'slow_4721_err', 'slow_4740', 'slow_4740_err', 'ratio_4721', 'ratio_4740']
if '--write' in sys.argv:
    with open(os.path.join(H, 'swings.csv'), 'w', newline='') as f: q = csv.writer(f, lineterminator='\n'); q.writerow(head); q.writerows(ROWS)
old = [[r[k] for k in head] for r in table('swings.csv')]
def same(a, b):
    try: return abs(float(a) - float(b)) <= .0021
    except ValueError: return a == b
ok = len(old) == len(ROWS) and all(same(a, b) for p, q in zip(old, ROWS) for a, b in zip(p, map(str, q))); print('  swings.csv', 'agrees' if ok else 'DIFFERS'); BAD += [] if ok else ['swings.csv']
V = {(r[0], r[1]): r for r in ROWS}; two = lambda x: f'{float(x):.2f}'; cat = lambda y, star, last: f'| {y} | Siding Spring | {two(V[y, "Siding Spring"][4])} ± {two(V[y, "Siding Spring"][5])} | {two(V[y, "Siding Spring"][2])} ± {two(V[y, "Siding Spring"][3])}{star} | {last} |'
new = lambda y, tel, name, last, star='': f'| {y} | {name} | {two(V[y, tel][4])} and {two(V[y, tel][6])}{star} | {two(V[y, tel][2])} | {last} |'; both = lambda i: ', '.join(f'{x[i]:.2f}' for x in X[:-1]) + f' and {X[-1][i]:.2f}'; g = V['2024-2026', 'ATLAS']; P1, P2, Q = f'{1 / F1:.4f}', f'{1 / FA:.4f}', f'{1 / FB:.4f}'
LINES = [cat('2005-2007', ' *', 'over 2.0'), cat('2008-2010', '', '0.9 to 2.0'), cat('2011-2013', '', 'below 1.0'), new('2014-2019', 'Gaia', 'Gaia', '0.2 to 0.4', ' *'), new('2017-2019', 'ATLAS', 'ATLAS, orange', '0.2 to 0.4'), new('2024-2026', 'ATLAS', 'ATLAS, orange', '0.1 to 0.5'),
    f'TESS finds it at {both(0)} of the fast beat', f"a fit to each year's ATLAS images gives {both(1)} for the same weeks", f'agree to {max(abs(x[2]) for x in X):.2f} of a beat', f'the waves of {P2} and {Q} days', f'two waves, {P2} and {Q} days long', 'so it waxes and wanes every 118 days', 'its slow beat waxes and wanes every 118 days', f'also yields {P2} days', f'The wave of {Q} days has about tripled since 2017-2019', 'Its 0.4743 days are the strongest', 'in 400 trials', 'below 0.01 mag', 'the slow one with 0.4724 days', '1,000 artificial stars', '0.742 to 0.748', 'only 13 nights', 'measured 3,182 ATLAS images', 'every %.1f hours. A faster beat, every %.1f hours' % (24 / P0, 24 / F1),
    f'a fast beat of {P1} days', 'saw the slow beat (0.4743 days) at least twice', '"0.49 ± 0.05 mag, every 0.4743 days"', 'more than 2.0 times as strong', 'slow against fast 0.9 to 2.0', f'"0.28 mag, every {P1} days"', f'"{Q} days, {two(V["2017-2019", "ATLAS"][6])} to {two(g[6])} mag"', 'Waxing and waning in 118 days']
E_ = os.path.join(H, '..', '..', os.path.basename(H) + '.md')
if os.path.isfile(E_):
    body = open(E_, encoding='utf-8').read(); miss = [x for x in TEXT + LINES if x and x not in body]; print('  every quoted number stands in the entry' if not miss else '  NOT in the entry: ' + ', '.join(miss)); BAD += miss
print('\nALL NUMBERS AGREE' if not BAD else '\nFAILED: ' + '; '.join(BAD)); sys.exit(bool(BAD))
