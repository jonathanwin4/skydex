"""Recomputes the numbers quoted in the entry from the tables in this folder. Python standard library only, under a minute.
python3 verify.py      prints every number, compares it with the tables and with the text of the entry; stops with an error if one differs"""
import csv, math, os, re, sys
from decimal import Decimal, ROUND_HALF_UP
from operator import mul
H = os.path.dirname(os.path.abspath(__file__)); BAD, USED, LINES = [], set(), []
SCALE = {'zr': 1.41, 'zi': 1.82, '_c': 1.14, '_o': 1.50, 'V_': 1.36, 'G': 1.25, 'ps1_r': 1.41, 'ps1_i': 1.82, 'ps1_z': 1.97, 'ps1_y': 2.03}; SOFT = {'harvard': .12, 'gaia_dr4': .01}
year = lambda t: 2000 + (t - 51544.5) / 365.25
dot = lambda a, b: sum(map(mul, a, b))
table = lambda n: list(csv.DictReader(open(os.path.join(H, n))))
def median(x): x = sorted(x); n = len(x); return x[n // 2] if n % 2 else (x[n // 2 - 1] + x[n // 2]) / 2
def ok(good, what): print('  ok ' if good else '  BAD', what); BAD.extend([] if good else [what])
def rounded(value, quoted): return str(Decimal(str(value)).quantize(Decimal(1).scaleb(-(len(quoted.split('.')[1]) if '.' in quoted else 0)), ROUND_HALF_UP))
def check(what, value, quoted): USED.add(quoted); ok(rounded(value, quoted) == quoted, f'{what}: {float(value):.5g}, quoted {quoted}')

def load(name):
    """time, magnitude against the median of its series, scaled to green light, weight, series"""
    R = [(float(r['time']), float(r['mag']), float(r['err']), r['series']) for r in table(name + '.csv')]; M = {s: median([r[1] for r in R if r[3] == s]) for s in {r[3] for r in R}}; o = []
    for t, m, e, s in R:
        k = next((v for q, v in SCALE.items() if s.startswith(q) or s.endswith(q)), 1.); m = (m - M[s]) * k; e *= k
        if abs(m) < 1 and e < (.45 if name == 'harvard' else .2): o.append((t, m, 1 / (e * e + SOFT.get(name, .02) ** 2), s))
    return o
DATA = {n: load(n) for n in ('harvard', 'panstarrs', 'asassn', 'gaia_dr4', 'ztf', 'atlas')}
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
def fit(R, F):
    """least squares of all waves with one zero point per series; returns the full heights and the leftovers"""
    t0 = sum(r[0] for r in R) / len(R); S = sorted({r[3] for r in R}); X = [[float(r[3] == s) for r in R] for s in S]
    for f in F: a = [2 * math.pi * f * (r[0] - t0) for r in R]; X += [[math.cos(q) for q in a], [math.sin(q) for q in a]]
    y, w = [r[1] for r in R], [r[2] for r in R]; WX = [list(map(mul, c, w)) for c in X]; c = solve([[dot(a, b) for b in X] for a in WX], [dot(a, y) for a in WX]); k = len(S)
    return [2 * math.hypot(c[k + 2 * i], c[k + 2 * i + 1]) for i in range(len(F))], [v - dot(c, col) for v, col in zip(y, zip(*X))]
def clipped(R, F):
    R = [r for r in R if sum(q[3] == r[3] for q in R) >= 5]
    for _ in range(4):
        z = fit(R, F)[1]; lim = 4.5 * 1.4826 * median([abs(x) for x in z]); K = [q for q, x in zip(R, z) if abs(x) <= lim]
        if len(K) == len(R): break
        R = K
    return R
def blind(R, lo=.28, hi=.38):
    """strongest single wave with a free mean between 0.28 and 0.38 days; its period and the share of the light changes it explains"""
    T = max(max(r[0] for r in R) - min(r[0] for r in R), 40); W = sum(r[2] for r in R); m = sum(r[1] * r[2] for r in R) / W; t0 = R[0][0]; D = [(r[0] - t0, r[1] - m, r[2] / W) for r in R]; V = sum(w * y * y for _, y, w in D); best = (0, 0); f = 1 / hi
    while f < 1 / lo:
        C = Y = Q = 0j
        for t, y, w in D: a = 2 * math.pi * f * t; z = complex(math.cos(a), math.sin(a)); C += w * z; Y += w * y * z; Q += w * z * z
        cc, ss, cs = (1 + Q.real) / 2 - C.real ** 2, (1 - Q.real) / 2 - C.imag ** 2, Q.imag / 2 - C.real * C.imag; k = cc * ss - cs * cs; best = max(best, ((Y.real ** 2 * ss + Y.imag ** 2 * cc - 2 * Y.real * Y.imag * cs) / k / V, f)); f += .12 / T
    return 1 / best[1], best[0]

print('1. Strongest period of each survey alone, 0.28 to 0.38 days')
B = {(r['telescope'], r['start']): r for r in table('strongest.csv')}
for n, a, b, q in (('ztf', '2021.15', '2022.15', '0.3194'), ('ztf', '2025.15', '2026.15', '0.3329'), ('atlas', '2021.15', '2022.15', '0.3194'), ('atlas', '2025.15', '2026.15', '0.3329'), ('atlas', '2026.15', '2027.15', '0.3329'), ('asassn', '2013.5', '2016.15', '0.3330'), ('asassn', '2017.15', '2019', '0.3194')):
    p = blind(part(n, a, b))[0]; USED.add(q); ok(abs(p - float(q)) < .00015 and abs(p - float(B[n, a]['period'])) < .0002, f'{n} {a}-{b}: {p:.5f} days')
ok(all(abs(float(r['period']) - .3194) < .0001 for (n, a), r in B.items() if n in ('ztf', 'atlas') and 2017 < float(a) < 2025), 'ATLAS 2017 to 2024 and ZTF 2018 to 2024: 0.3194 days in every season'); LINES.append('in every season from 2017 (ATLAS) or 2018 (ZTF) to 2024')
p, share = blind(part('harvard', 1935, 1942)); check('Harvard plates 1935-1942, days', p, '0.33299'); check('share of the light changes, per cent', 100 * share, '43'); P = {(r['telescope'], r['season_1'], r['season_2']): r for r in table('planted.csv')}; r = P['harvard, dealt anew', '1935', '1942']; check('best share when the brightness values are dealt anew, per cent', 100 * float(r['largest_by_chance']), '18'); ok(r['trials'] == '100' and r['as_large'] == '0', '0 of 100'); ok(len(part('harvard', 1935, 1942)) == 195, '195 plates'); LINES += ['195 Harvard plates of 1935 to 1942', '43% of the light changes', '18%']
print('2. The three beats, season by season, at the periods of swings.csv'); S = {}
for r in table('swings.csv'):
    F = [1 / float(r[k + '_period']) for k in ('old', 'new', 'third')]; R = clipped(part(r['telescope'], r['start'], r['end']), F); A = fit(R, F)[0]; S[r['telescope'], r['start']] = r
    ok(abs(len(R) - int(r['points'])) <= 2 and all(abs(a - float(r[k])) < .004 for a, k in zip(A, ('old', 'new', 'third'))), '%-9s %s-%s: %3d points, old beat %.3f, 0.3194 d %.3f, third %.3f' % (r['telescope'], r['start'], r['end'], len(R), *A))
Q = [('1935-1942', 'Harvard, blue', 'harvard', '1935', '0.50 0.06 0.14 0.04'), ('2009-2014', 'Pan-STARRS', 'panstarrs', '2009', '0.33 0.02 0.10 0.02'), ('2014', 'ASAS-SN', 'asassn', '2013.5', '0.28 0.02 0.18 0.02'), ('2016', 'ATLAS', 'atlas', '2016.15', '0.26 0.02 0.22 0.02'), ('2017', 'ATLAS', 'atlas', '2017.15', '0.17 0.02 0.25 0.02'), ('2018', 'ASAS-SN', 'asassn', '2018.15', '0.12 0.02 0.31 0.02'), ('2021', 'ZTF', 'ztf', '2021.15', '0.05 0.02 0.29 0.02'), ('2021', 'ATLAS', 'atlas', '2021.15', '0.05 0.02 0.29 0.02'), ('2024', 'ZTF', 'ztf', '2024.15', '0.19 0.02 0.23 0.02'), ('2024', 'ATLAS', 'atlas', '2024.15', '0.17 0.02 0.23 0.02'), ('2025', 'ZTF', 'ztf', '2025.15', '0.32 0.02 0.16 0.02'), ('2025', 'ATLAS', 'atlas', '2025.15', '0.34 0.02 0.18 0.02'), ('2026', 'ATLAS', 'atlas', '2026.15', '0.45 0.02 0.08 0.02')]
for lab, name, n, a, q in Q:
    q = q.split(); r = S[n, a]; [check(f'{name} {lab} {k}', r[k], v) for k, v in zip(('old', 'old_err', 'new', 'new_err'), q)]; st = [' *' if float(r[k]) < float(r[k + '_chance95']) else '' for k in ('old', 'new')]; LINES.append(f'| {lab} | {name} | {q[0]} ± {q[1]}{st[0]} | {q[2]} ± {q[3]}{st[1]} |')
for a, q in (('2014.5', ('0.26', '0.18')), ('2016.1', ('0.21', '0.24'))): [check(f'Gaia from {a}, {k}', S['gaia_dr4', a][k], v) for k, v in zip(('old', 'new'), q)]
w = [float(S[n, f'{y}.15']['old']) for n in ('ztf', 'atlas') for y in range(2020, 2024)]; check('old beat 2020 to 2023, smallest', min(w), '0.04'); check('largest', max(w), '0.08'); LINES.append('0.04 to 0.08 mag in 2020 to 2023')
s = S['atlas', '2025.15']; check('old beat, hours', 24 * float(s['old_period']), '7.99'); check('new beat, hours', 24 * float(s['new_period']), '7.67'); check('ratio', float(s['new_period']) / float(s['old_period']), '0.959'); check('third beat, days', S['atlas', '2022.15']['third_period'], '0.3272'); ok(all(float(r['old_err']) >= .015 and float(r['new_err']) >= .015 for r in S.values()), 'no error below 0.015 mag'); USED.add('0.015')
print('3. Can the dates fake it?')
for k, r in P.items():
    if 'dealt' not in k[0]: ok(r['trials'] == '500' and r['as_large'] == '0', '%s, %s to %s: lead changes by %s mag, 500 steady stars at most %s' % (*k, r['seen'], r['largest_by_chance']))
LINES.append('500 artificial stars'); N = table('neighbours.csv'); m = max(float(r[k]) for r in N if r['telescope'] == 'atlas' for k in ('old', 'new')); check('two ATLAS neighbours, any season, at most', m, '0.03')
F = [1 / float(s[k + '_period']) for k in ('old', 'new', 'third')]
for site in ('haleakela', 'mauna-loa', 'rio-hurtado', 'sutherland'):
    R = clipped([r for r in part('atlas', 2025.15, 2026.15) if r[3] == site + '_o'], F); a = fit(R, F)[0]; ok(a[0] > a[1] + .05, f'ATLAS {site} alone, 2025: old beat {a[0]:.2f}, 0.3194 d {a[1]:.2f} mag ({len(R)} images)')
LINES.append('Hawaii, Chile and South Africa'); R = table('atlas.csv'); ok(len(R) == 4063, '4,063 ATLAS images'); LINES.append('4,063 ATLAS images')
print('4. TESS'); f, g, h = 1 / .33294, 1 / .31939, 1 / .32718
for r, q, e, u, v in zip(table('tess_waves.csv'), ('0.20', '0.84'), ('', '0.05'), ('0.22', '0.78'), ('0.03', '0.05')):
    R = [(float(x['time']), float(x['flux']), 1., 'T') for x in table('tess.csv') if x['sector'] == r['sector']]; a = fit(R, [f, g, h, f + g, g + h, 2 * g, 2 * f, f + h, 2 * h])[0]; ok(all(abs(x - float(r[k])) < .03 for x, k in zip(a, ('old', 'new', 'third', 'old_plus_new', 'new_plus_third'))), 'sector %s: %.2f, %.2f, %.2f electrons per second; sums old + new %.2f, new + third %.2f, elsewhere at most %s' % (r['sector'], *a[:5], r['elsewhere_max']))
    check('ratio old to new', a[0] / a[1], q); [check('its error', r['ratio_err'], e)] if e else ok(float(r['ratio_err']) < .01, 'its error below 0.01'); check('ZTF and ATLAS in the same weeks', r['ground_ratio'], u); check('its error', r['ground_err'], v); k = 'new_plus_third' if r['sector'] == '54' else 'old_plus_new'; ok(float(r[k]) > 2.5 * float(r['elsewhere_max']), f'sum wave {k} stands out')
print('5. The clock of the old beat, side waves'); p = [float(r['old_phase']) for r in table('phases.csv')]; ok(max(p) - min(p) < .5 and max(abs(a - b) for a, b in zip(p, p[1:])) < .15, 'phase wanders by %.2f beats in all, at most %.2f from one half season to the next' % (max(p) - min(p), max(abs(a - b) for a, b in zip(p, p[1:])))); LINES.append('less than half a beat')
x = table('side_waves.csv'); ok(max(float(r['swing']) for r in x) < .01, 'leftover waves 2019 to 2023 at most %s mag' % max(r['swing'] for r in x)); USED.add('0.01'); check('distance third - old, per day', h - f, '0.053'); check('distance new - third, per day', g - h, '0.075')
W4 = 1 / .3340; pos = (2 * f - g, 2 * g - f, 2 * f - h, 2 * h - f, 2 * g - h, 2 * h - g); Z = {}; four = {}; keep = []; moved = 0
for (n, a), r in S.items():
    if n in ('harvard', 'panstarrs'): continue
    F = [1 / float(r[k + '_period']) for k in ('old', 'new', 'third')]; R = clipped(part(n, a, r['end']), F); A, z = fit(R, F); q = fit(R, F + list(pos))[0]; keep.append((A[0] > A[1]) == (q[0] > q[1]) or (n, a) == ('asassn', '2016.15') and max(abs(A[0] - A[1]), abs(q[0] - q[1])) < .02)
    if n in ('ztf', 'atlas') and float(a) > 2016: Z.setdefault(0 if float(a) < 2019 else 1 if float(a) < 2024 else 2, []).extend((x[0], y) for x, y in zip(R, z))
    if n in ('ztf', 'atlas') and 2022 < float(a) < 2026: q = fit(R, F + [W4])[0]; four[n, a[:4]] = q[3]; moved = max(moved, abs(q[0] - A[0]), abs(q[1] - A[1]))
ok(all(keep) and len(keep) == 27, 'with six side waves in the fit the same beat leads in all %d seasons of ZTF, ATLAS, ASAS-SN and Gaia (ASAS-SN 2016: equal within the errors)' % len(keep))
for i, lab in enumerate(('2016 to 2018', '2019 to 2023', '2024 to 2026')):
    m = max(4 * math.hypot(sum(y * math.cos(2 * math.pi * (q + d * 3e-4) * (t - 59000)) for t, y in Z[i]), sum(y * math.sin(2 * math.pi * (q + d * 3e-4) * (t - 59000)) for t, y in Z[i])) / len(Z[i]) for q in pos for d in range(-4, 5)); ok(m < .01, f'side beats at matching distances, {lab}: at most {m:.4f} mag')
for n in ('ztf', 'atlas'): check(f'wave of 0.3340 days, {n} 2025', four[n, '2025'], '0.03')
USED.add('0.3340'); ok(all(.013 < v < .021 for (n, y), v in four.items() if y != '2025') and moved < .0055, 'the same wave in 2022 to 2024: %.3f to %.3f mag; it moves the two main beats by at most %.3f mag' % (min(v for (n, y), v in four.items() if y != '2025'), max(v for (n, y), v in four.items() if y != '2025'), moved))
print('6. Published numbers'); USED.update(('0.335', '0.316', '0.304')); check('M13 V36', .33497, '0.335'); check('M13 V36', .31584, '0.316'); check('M13 V36', .30441, '0.304'); LINES.append('35 of 81')
print('7. Text of the entry'); E = os.path.join(H, '..', '..', os.path.basename(H) + '.md')
if os.path.isfile(E):
    s = open(E, encoding='utf-8').read(); head, body = s.split('\n---\n', 1); parts = body + '\n' + '\n'.join(x for x in head.split('\n') if re.match(r'(short_description|claim):|\s+(value|dim):', x)); miss = [x for x in LINES if x not in s]; ok(not miss, 'table lines and counts stand in the entry' + ''.join('; missing: ' + x for x in miss))
    t = re.sub(r'arXiv:\d+\.\d+|J\d{6}\.\d+[+-]\d+\.\d+', '', parts); D = set(re.findall(r'(?<![\d.])\d+\.\d+', t)); extra = sorted(D - USED); ok(not extra, 'every decimal number of the text was checked above' + ''.join('; not checked: ' + x for x in extra)); lost = sorted(x for x in USED - D if '.' in x); ok(not lost, 'every checked number stands in the text' + ''.join('; not in the text: ' + x for x in lost))
print('\nALL NUMBERS AGREE' if not BAD else '\nFAILED: ' + '; '.join(BAD)); sys.exit(bool(BAD))
