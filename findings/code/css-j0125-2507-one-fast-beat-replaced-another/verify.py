"""Recomputes the numbers quoted in the entry from the tables in this folder. Python standard library only, under a minute.
python3 verify.py      prints every number, compares it with the tables and with the text of the entry; stops with an error if one differs"""
import csv, math, os, re, sys
from operator import mul
H = os.path.dirname(os.path.abspath(__file__)); BAD, USED = [], set(); SCALE = {'zr': 1.48, '_o': 1.42}
year = lambda t: 2000 + (t - 51544.5) / 365.25
dot = lambda a, b: sum(map(mul, a, b))
table = lambda n: list(csv.DictReader(open(os.path.join(H, n))))
def median(x): x = sorted(x); n = len(x); return x[n // 2] if n % 2 else (x[n // 2 - 1] + x[n // 2]) / 2
def ok(good, what): print('  ok ' if good else '  BAD', what); BAD.extend([] if good else [what])
def check(what, value, quoted):
    d = len(quoted.split('.')[1]) if '.' in quoted else 0; USED.add(quoted); ok(f'{value:.{d}f}' == quoted, f'{what}: {value:.{d + 2}f}, quoted {quoted}')

def load(name):
    """time, magnitude against the median of its series (red and orange scaled to green light), weight, series"""
    if '+' in name: return [r for n in name.split('+') for r in load(n)]
    R = [(float(r['time']), float(r['mag']), float(r['err']), r['series']) for r in table(name + '.csv')]; M = {s: median([r[1] for r in R if r[3] == s]) for s in {r[3] for r in R}}; o = []
    for t, m, e, s in R:
        k = next((v for q, v in SCALE.items() if q in s), 1.); m -= M[s]
        if abs(m) < (1.5 if name == 'catalina' else 1.) and e < .25: o.append((t, m * k, 1 / ((e * k) ** 2 + .05 ** 2), s))
    return o
DATA = {n: load(n) for n in ('ztf', 'atlas', 'gaia_dr4', 'catalina')}; DATA['gaia_dr4+atlas'] = DATA['gaia_dr4'] + DATA['atlas']
part = lambda n, a, b: [r for r in DATA[n] if float(a) <= year(r[0]) < float(b)]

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

def fit(R, waves):
    """least squares of all waves [(beats per day, harmonics)] with one zero point per series; returns the full heights and the leftovers"""
    t0 = sum(r[0] for r in R) / len(R); S = sorted({r[3] for r in R}); X = [[float(r[3] == s) for r in R] for s in S]
    for f, h in waves:
        for j in range(1, h + 1): a = [2 * math.pi * j * f * (r[0] - t0) for r in R]; X += [[math.cos(q) for q in a], [math.sin(q) for q in a]]
    y, w = [r[1] for r in R], [r[2] for r in R]; WX = [list(map(mul, c, w)) for c in X]; c = solve([[dot(a, b) for b in X] for a in WX], [dot(a, y) for a in WX]); k = len(S); A = []
    for f, h in waves: A.append(2 * math.hypot(c[k], c[k + 1])); k += 2 * h
    return A, [v - dot(c, col) for v, col in zip(y, zip(*X))]
def clipped(R, waves): r = fit(R, waves)[1]; lim = 4.5 * 1.4826 * median([abs(x) for x in r]); return [q for q, x in zip(R, r) if abs(x) < lim]

def blind(R, f1=1.2, f2=4.6):
    """strongest single wave with a free mean between 0.22 and 0.83 days"""
    T = max(r[0] for r in R) - min(r[0] for r in R); W = sum(r[2] for r in R); m = sum(r[1] * r[2] for r in R) / W; t0 = R[0][0]; D = [(r[0] - t0, (r[1] - m), r[2] / W) for r in R]; best = (0, 0); f = f1
    while f < f2:
        C = Y = Q = 0j
        for t, y, w in D: z = complex(math.cos(2 * math.pi * f * t), math.sin(2 * math.pi * f * t)); C += w * z; Y += w * y * z; Q += w * z * z
        cc, ss, cs = (1 + Q.real) / 2 - C.real ** 2, (1 - Q.real) / 2 - C.imag ** 2, Q.imag / 2 - C.real * C.imag; k = cc * ss - cs * cs; p = (Y.real ** 2 * ss + Y.imag ** 2 * cc - 2 * Y.real * Y.imag * cs) / k; best = max(best, (p, f)); f += .15 / T
    return 1 / best[1]

print('1. Strongest period of each survey alone, blind')
for n in ('ztf', 'atlas'):
    check(n + ' 2018/19', blind(part(n, 2018.2, 2019.2)), '0.334'); check(n + ' 2021/22', blind(part(n, 2021.25, 2022.25)), '0.340')
print('2. The three beats, season by season, at the periods of swings.csv')
S = {}
for r in table('swings.csv'):
    P = [1 / float(r[k + '_period']) for k in ('slow', 'old', 'new')]; w = list(zip(P, (2, 1, 1))); R = clipped(part(r['telescope'], r['start'], r['end']), w); A = fit(R, w)[0]; S[r['telescope'], r['start'], r['end']] = r
    good = abs(len(R) - int(r['points'])) <= 3 and all(abs(a - float(r[k])) < .012 + .1 * float(r[k + '_err']) for a, k in zip(A, ('slow', 'old', 'new'))); ok(good, '%-5s %s-%s: %3d points, slow %.3f, 0.3343 d %.3f, 0.3400 d %.3f' % (r['telescope'], r['start'], r['end'], len(R), *A))
Q = [('2018/19', '2018.2', '2019.2', ('0.47', '0.02', '0.10', '0.02'), ('0.40', '0.03', '0.14', '0.03')), ('Autumn 2019', '2019.62', '2019.82', ('0.33', '0.03', '0.32', '0.02'), ('0.26', '0.05', '0.28', '0.07')), ('Winter 2020/21', '2020.65', '2021.25', ('0.08', '0.02', '0.42', '0.02'), ('0.12', '0.02', '0.42', '0.02')), ('2024/25', '2024.25', '2025.25', ('0.05', '0.02', '0.44', '0.02'), ('0.04', '0.02', '0.38', '0.02'))]; LINES = []
for lab, a, b, z, t in Q:
    for n, name, q in (('ztf', 'ZTF', z), ('atlas', 'ATLAS', t)):
        r = S[n, a, b]; [check(f'{name} {lab} {k}', float(r[k]), v) for k, v in zip(('old', 'old_err', 'new', 'new_err'), q)]; star = ' *' if float(r['old']) < float(r['chance95_of_weaker']) else ''; LINES.append(f'| {lab} | {name} | {q[0]} ± {q[1]}{star} | {q[2]} ± {q[3]} |')
z = S['ztf', '2018.2', '2019.2']; y = S['ztf', '2020.65', '2021.25']; check('first fast beat, days', float(z['old_period']), '0.3343'); check('second fast beat, days', float(S['ztf', '2020.25', '2020.65']['new_period']), '0.3400'); check('slow beat, days', float(y['slow_period']), '0.458'); check('first fast beat, hours', 24 * float(z['old_period']), '8.02'); check('second fast beat, hours', 24 * float(S['ztf', '2020.25', '2020.65']['new_period']), '8.16')
check('first ratio', float(z['old_period']) / float(z['slow_period']), '0.730'); check('second ratio', float(y['new_period']) / float(y['slow_period']), '0.742')
r = S['atlas', '2017.45', '2018.2']; check('ATLAS 2017/18, first fast beat', float(r['old']), '0.35'); check('its error', float(r['old_err']), '0.02'); LINES.append('0.35 ± 0.02 mag (ATLAS)'); v = S['ztf', '2025.25', '2026.25']; check('ZTF autumn 2025', float(v['old']), '0.17'); check('its error', float(v['old_err']), '0.07') ; ok(v['nights'] == '23', '23 nights'); LINES.append("ZTF's last 23 nights")
for n in ('ztf', 'atlas'):
    check(f'{n}, period of the second fast beat in 2018/19', float(S[n, '2018.2', '2019.2']['new_period']), '0.3408')
    check(f'{n}, the same in 2023/24', float(S[n, '2023.25', '2024.25']['new_period']), '0.3398')
LINES.append('0.3408 days in 2018/19, 0.3398 in 2023/24 (both surveys)')
print('3. TESS, three sectors')
T = {}
for r in table('tess_waves.csv'):
    R = [(float(q['time']), float(q['flux']), 1., 'T') for q in table('tess.csv') if q['sector'] == r['sector']]; w = [(1 / float(r[k + '_period']), 1) for k in ('slow', 'old', 'new')]; A = fit(R, w)[0]; T[r['sector']] = r
    ok(all(abs(a - float(r[k])) < .05 for a, k in zip(A, ('slow', 'old', 'new'))), 'sector %s, %s: slow %.2f, 0.3343 d %.2f, 0.3400 d %.2f electrons per second; chance level %s' % (r['sector'], r['mean_year'], *A, r['chance95']))
q = T['17']; ok(.8 < float(q['new']) / float(q['old']) < 1.2 and min(float(q['old']), float(q['new'])) > 4 * float(q['single_beat_max']), 'October 2019: both about equally strong; one beat alone never gives more than %s of the other' % q['single_beat_max'])
ok(all(float(T[s]['old']) < float(T[s]['chance95']) and float(T[s]['new']) > 8 * float(T[s]['chance95']) for s in ('57', '84')), 'October 2022 and 2024: 0.3343 d within the noise, 0.3400 d far above it')
print('4. Sum waves, and the test for a split family')
for s, name, p in (('17', 'old', (.3343, .3403)), ('57', 'new', (.3399,)), ('84', 'new', (.3398,))):
    R = [(float(q['time']), float(q['flux']), 1., 'T') for q in table('tess.csv') if q['sector'] == s]; w = [(1 / .4581, 2)] + [(1 / x, 2) for x in p]; at = lambda f: fit(R, w + [(f, 1)])[0][-1]; a = at(1 / .4581 + 1 / p[0]); o = max(at(u) for u in [3.4 + .05 * i for i in range(16)] + [4.55 + .05 * i for i in range(8)] + [5.3 + .05 * i for i in range(8)]); ok(a > 1.5 * o, f'TESS sector {s}, slow + fast ({name}): {a:.2f} electrons per second, at 32 other places at most {o:.2f}')
LINES.append('in TESS two separate stars would give none')
Z = table('sums.csv')
for n, a, w in (('ztf', '2018.2', 'slow + fast (old)'), ('ztf', '2019.2', 'slow + fast (old)'), ('ztf', '2020.65', 'slow + fast (new)'), ('atlas', '2020.65', 'slow + fast (new)'), ('atlas', '2023.25', 'slow + fast (new)')):
    r = next(r for r in Z if (r['telescope'], r['start'], r['wave']) == (n, a, w)); F = [(1 / .4581, 2)] + [(1 / p, 2) for p in ((.33428,) if a == '2018.2' else (.33428, .3404) if a == '2019.2' else (.34003,) if a == '2020.65' else (.33977,))]; A = fit(part(n, r['start'], r['end']), F + [(float(r['found']), 1)])[0]
    ok(abs(A[-1] - float(r['swing'])) < .03 and int(r['stronger_elsewhere']) <= 2, '%s from %s, %s: %.3f mag, stronger at %s of 200 other places' % (n, a, w, A[-1], r['stronger_elsewhere']))
F = [r for r in Z if '0.050' in r['wave']]; ok(sum(int(r['stronger_elsewhere']) <= 5 for r in F) <= 1, 'split family: %d of %d places reach the top 5 of 200' % (sum(int(r['stronger_elsewhere']) <= 5 for r in F), len(F)))
print('5. Limits and aliases')
L = {(r['telescope'], r['start'], r['end'], r['fast_beat']): r for r in table('limits.csv')}; top = lambda r: max(float(r['limit95']), float(r['chance95']))
for k, r in L.items():
    if k[0] in ('ztf', 'atlas') and k[3] == 'old' and k[2] in ('2022.25', '2023.25', '2024.25', '2025.25', '2026.25') : ok(round(top(r), 2) <= .08, '%s %s-%s: 0.3343 d at most %.3f mag' % (*k[:3], top(r)))
USED.add('0.08'); LINES += ['and at most 0.08 mag from spring 2021 to spring 2025', 'At most 0.08 mag from spring 2021 to spring 2025']; ok(max(top(L['catalina', '2005', '2014', w]) for w in ('old', 'new')) <= .2, 'Catalina: a steady fast beat of 0.2 mag would have shown'); USED.add('0.2')
check('Catalina, slow beat, mag', fit(part('catalina', 2005, 2014), [(1 / .45816, 3)])[0][0], '0.59'); p = blind(part('catalina', 2005, 2014)); check('Catalina, blind period, days', p, '0.4582'); check('in hours', 24 * p, '11.0')
for w, p in (('old', '0.3343'), ('new', '0.3400')): r = L['gaia_dr4+atlas', '2016.5', '2017.2', w]; ok(float(r['by_chance']) <= .005, f'late 2016, {p} d: by chance in {r["by_chance"]} of trials'); check('late 2016, mag', float(r['seen']), '0.1')
r = L['atlas', '2025.25', '2025.76', 'old']; ok(float(r['by_chance']) > .5, 'ATLAS on the dates of autumn 2025: %s mag, by chance in %s' % (r['seen'], r['by_chance']))
A = table('alias.csv'); n = sum(int(r['trials']) for r in A); ok(n == 1200 and not sum(int(r['other_beat_preferred']) for r in A), '1,200 artificial stars with one fast beat: the other never wins'); LINES.append('1,200 artificial stars'); USED.update(('0.4', '0.10'))
print('6. Counts and published numbers'); ok(len(table('atlas.csv')) == 3798, '3,798 ATLAS images'); LINES.append('3,798 ATLAS images'); ok(max(float(r[k]) for r in table('atlas_neighbours.csv') for k in ('old_2018', 'new_2018', 'old_2022', 'new_2022')) <= .025, 'steady neighbours at most 0.025 mag'); LINES.append('58 arcseconds')
O = [(.4419265, .2199141), (.4804440, .2865899), (.5964392, .3558438), (.4296175, .2561699), (.5758730, .3415855)]; check('third beat of the five OGLE stars, smallest', min(b / a for a, b in O), '0.50'); check('largest', max(b / a for a, b in O), '0.60'); check('OGLE-BLG-RRLYR-10728 before', .358121 / .481690, '0.7435'); USED.add('0.7377')
USED.update(('0.742', '0.748', '0.725', '0.738'))                                                 # arXiv:1608.00576
print('7. Metal content from the SDSS spectrum of 2015 (lines and formula of arXiv:2012.02284)')
B = {'K': ((3910, 3925), (3923.67, 3943.67), (3940, 3955)), 'Hd': ((4010, 4060), (4091.74, 4111.74), (4145, 4195)), 'Hg': ((4230, 4280), (4330.47, 4350.47), (4400, 4450)), 'Hb': ((4750, 4800), (4851.33, 4871.33), (4920, 4970))}; P = [(float(r['wavelength_air_rest']), float(r['flux'])) for r in table('spectrum.csv')]
def width(k):
    side = [[p for p in P if lo <= p[0] <= hi] for lo, hi in (B[k][0], B[k][2])]; (x0, y0), (x1, y1) = [(sum(p[0] for p in q) / len(q), sum(p[1] for p in q) / len(q)) for q in side]; lo, hi = B[k][1]; s = 0
    for i in range(400):
        g = lo + (i + .5) * (hi - lo) / 400; j = next(n for n, p in enumerate(P) if p[0] > g); (a, u), (b, z) = P[j - 1], P[j]; s += (1 - (u + (z - u) * (g - a) / (b - a)) / (y0 + (y1 - y0) * (g - x0) / (x1 - x0))) * (hi - lo) / 400
    return s
V = {k: width(k) for k in B}; metal = -3.84323 + .36828 * V['K'] - .22182 * V['Hd'] + .00433 * V['Hg'] + .51481 * V['Hb']; print('  widths in angstroms:', ', '.join('%s %.2f' % q for q in V.items())); check('[Fe/H], sign left out', -metal, '1.4'); check('its error (scatter of the calibration 0.33, noise 0.10)', math.hypot(.33, .10), '0.3'); LINES.append('of -1.4 ± 0.3')
X = [float(r['our_feh']) - float(r['sdss_feh']) for r in table('spectrum_controls.csv')]; m = sum(X) / len(X); ok(len(X) == 15 and abs(m) < .15, '%d known RR Lyrae stars: ours minus SDSS %.2f, scatter %.2f' % (len(X), m, math.sqrt(sum((x - m) ** 2 for x in X) / (len(X) - 1)))); USED.update(('1.0', '0.5')); LINES.append('need -1.0 to -0.5')
print('8. Text of the entry'); E = os.path.join(H, '..', '..', os.path.basename(H) + '.md')
if os.path.isfile(E):
    s = open(E, encoding='utf-8').read(); head, body = s.split('\n---\n', 1); parts = body + '\n' + '\n'.join(x for x in head.split('\n') if re.match(r'(short_description|claim):|\s+(value|dim):', x)); miss = [x for x in LINES if x not in s]; ok(not miss, 'table lines and counts stand in the entry' + ''.join('; missing: ' + x for x in miss))
    t = re.sub(r'arXiv:\d+\.\d+|J\d{6}\.\d[+-]\d+', '', parts); D = set(re.findall(r'(?<![\d.])\d+\.\d+', t)); extra = sorted(D - USED); ok(not extra, 'every decimal number of the text was checked above' + ''.join('; not checked: ' + x for x in extra)); lost = sorted(x for x in USED - D if x not in ('0.334', '0.340')); ok(not lost, 'every checked number stands in the text' + ''.join('; not in the text: ' + x for x in lost))
print('\nALL NUMBERS AGREE' if not BAD else '\nFAILED: ' + '; '.join(BAD)); sys.exit(bool(BAD))
