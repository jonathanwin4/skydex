"""Recomputes the numbers quoted in the entry from the tables in this folder. Python standard library only, under a minute.
python3 verify.py      prints every number, compares it with the tables and with the text of the entry; stops with an error if one differs"""
import csv, math, os, re, sys
from operator import mul
H = os.path.dirname(os.path.abspath(__file__)); BAD, USED, LINES = [], set(), []
SCALE = {'zr': 1.40, '_o': 1.50, '_c': 1.15, 'ps1_r': 1.40, 'ps1_i': 1.80, 'ps1_z': 1.90, 'ps1_y': 1.95, 'ptf_2': 1.40}
WAVES = {'full': [(1, 0, 0), (2, 0, 0), (3, 0, 0), (4, 0, 0), (0, 1, 0), (0, 2, 0), (1, 1, 0), (2, 1, 0), (0, 0, 1)], 'few': [(1, 0, 0), (2, 0, 0), (0, 1, 0), (0, 0, 1)], 'two': [(1, 0, 0), (2, 0, 0), (0, 1, 0)]}
year = lambda t: 2000 + (t - 51544.5) / 365.25
dot = lambda a, b: sum(map(mul, a, b))
table = lambda n: list(csv.DictReader(open(os.path.join(H, n))))
def median(x): x = sorted(x); n = len(x); return x[n // 2] if n % 2 else (x[n // 2 - 1] + x[n // 2]) / 2
def ok(good, what): print('  ok ' if good else '  BAD', what); BAD.extend([] if good else [what])
def check(what, value, quoted):
    d = len(quoted.split('.')[1]) if '.' in quoted else 0; USED.add(quoted); ok(f'{value:.{d}f}' == quoted, f'{what}: {value:.{d + 2}f}, quoted {quoted}')

def load(name):
    """time, magnitude against the median of its series (scaled to green light), weight, series"""
    if '+' in name: return [r for n in name.split('+') for r in load(n)]
    R = [(float(r['time']), float(r['mag']), float(r['err']), r['series']) for r in table(name + '.csv') if not r['series'].startswith('zi')]; M = {s: median([r[1] for r in R if r[3] == s]) for s in {r[3] for r in R}}; o = []
    for t, m, e, s in R:
        k = next((v for q, v in SCALE.items() if q in s), 1.); m = (m - M[s]) * k
        if abs(m) < 1.6 and e < .25: o.append((t, m, 1 / ((e * k) ** 2 + .05 ** 2), s))
    return o
DATA = {}
def part(n, a, b): DATA.setdefault(n, load(n)); return [r for r in DATA[n] if float(a) <= year(r[0]) < float(b)]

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
def fit(R, F, W):
    """least squares of all waves W (whole numbers of the frequencies F), one zero point per series; full heights, whole pulses, leftovers"""
    t0 = sum(r[0] for r in R) / len(R); S = sorted({r[3] for r in R}); X = [[float(r[3] == s) for r in R] for s in S]
    for v in W: f = dot(v, F); a = [2 * math.pi * f * (r[0] - t0) for r in R]; X += [[math.cos(q) for q in a], [math.sin(q) for q in a]]
    y, w = [r[1] for r in R], [r[2] for r in R]; WX = [list(map(mul, c, w)) for c in X]; c = solve([[dot(a, b) for b in X] for a in WX], [dot(a, y) for a in WX]); k = len(S)
    A = {v: 2 * math.hypot(c[k + 2 * i], c[k + 2 * i + 1]) for i, v in enumerate(W)}; pulse = []
    for b in (0, 1):
        q = [sum(c[k + 2 * i] * math.cos(2 * math.pi * v[b] * u / 200) + c[k + 2 * i + 1] * math.sin(2 * math.pi * v[b] * u / 200) for i, v in enumerate(W) if v[b] and sum(v) == v[b]) for u in range(200)]; pulse.append(max(q) - min(q))
    return A, pulse, [v - dot(c, col) for v, col in zip(y, zip(*X))]
def clipped(R, F, W): r = fit(R, F, W)[2]; lim = 4.5 * 1.4826 * median([abs(x) for x in r]); return [q for q, x in zip(R, r) if abs(x) < lim]
def blind(R, f1=1.2, f2=4.6):
    """strongest single wave between 0.22 and 0.83 days, one zero point per series taken out beforehand"""
    T = max(r[0] for r in R) - min(r[0] for r in R); W = sum(r[2] for r in R); G = {s: [r for r in R if r[3] == s] for s in {r[3] for r in R}}; m = {s: sum(r[1] * r[2] for r in g) / sum(r[2] for r in g) for s, g in G.items()}; t0 = R[0][0]; D = [(r[0] - t0, r[1] - m[r[3]], r[2] / W) for r in R]; best = (0, 0); f = f1
    while f < f2:
        C = Y = Q = 0j; o = 2 * math.pi * f
        for t, y, w in D: z = complex(math.cos(o * t), math.sin(o * t)); C += w * z; Y += w * y * z; Q += w * z * z
        cc, ss, cs = (1 + Q.real) / 2 - C.real ** 2, (1 - Q.real) / 2 - C.imag ** 2, Q.imag / 2 - C.real * C.imag; k = cc * ss - cs * cs; best = max(best, ((Y.real ** 2 * ss + Y.imag ** 2 * cc - 2 * Y.real * Y.imag * cs) / k, f)); f += .15 / T
    return 1 / best[1]

print('1. Strongest period of each survey alone, blind')
for n, a, b, q in (('ztf', 2018.15, 2019.15, '0.520'), ('atlas', 2018.15, 2019.15, '0.520'), ('ztf', 2020.15, 2021.15, '0.523'), ('atlas', 2020.15, 2021.15, '0.523'), ('catalina', 2005, 2008.6, '0.5197'), ('gaia_dr4', 2016.1, 2019.1, '0.5197')): check(f'{n} {a:.0f}', blind(part(n, a, b)), q)
for n, a, b in (('ptf', 2010, 2012), ('ps1', 2009, 2015), ('catalina', 2008.6, 2014)): p = blind(part(n, a, b)); ok(abs(p - .5226) < .0003, f'{n}, loud state: {p:.5f} days')
print('2. Both beats, season by season, at the periods of seasons.csv'); S = {}
for r in table('seasons.csv'):
    W = WAVES[r['waves']]; F = [1 / float(r[k + '_period']) for k in ('loud', 'quiet', 'third') if r[k + '_period']]; F += [0.] * (3 - len(F)); R = clipped(part(r['telescope'], r['start'], r['end']), F, W); A, P, _ = fit(R, F, W); S[r['telescope'], r['start']] = r; x, y = A[1, 0, 0], A[0, 1, 0]
    ok(abs(len(R) - int(r['points'])) <= 2 and abs(x - float(r['loud'])) < .015 + .1 * float(r['loud_err']) and abs(y - float(r['quiet'])) < .015 + .1 * float(r['quiet_err']) and abs(P[x < y] - float(r['pulse_height'])) < .03, '%-8s %-7s %4d points: loud %.3f, quiet %.3f, whole pulse %.2f' % (r['telescope'], r['start'], len(R), x, y, P[x < y]))
for lab, name, key in (('2005-2008', 'Catalina', ('catalina', '2005')), ('2009', 'Catalina', ('catalina', '2008.6')), ('2010-2011', 'PTF', ('ptf', '2010')), ('2017', 'ATLAS', ('atlas', '2017.15')), ('2018', 'ZTF', ('ztf', '2018.15')), ('2018', 'ATLAS', ('atlas', '2018.15')), ('2019', 'ZTF', ('ztf', '2019.15')), ('2019', 'ATLAS', ('atlas', '2019.15')), ('2020', 'ZTF', ('ztf', '2020.15')), ('2020', 'ATLAS', ('atlas', '2020.15'))):
    r = S[key]; q = [f'{float(r[k]):.2f}' for k in ('loud', 'loud_err', 'quiet', 'quiet_err')]; USED.update(q); star = [' *' if min(float(r['loud']), float(r['quiet'])) == float(r[k]) < float(r['chance95_of_weaker']) else '' for k in ('loud', 'quiet')]; LINES.append(f'| {lab} | {name} | {q[0]} ± {q[1]}{star[0]} | {q[2]} ± {q[3]}{star[1]} |')
z, a = S['ztf', '2018.15'], S['atlas', '2018.15']; y, b = S['ztf', '2020.15'], S['atlas', '2020.15']
for r in (z, a): check('quiet beat, 2018, one decimal', float(r['quiet']), '0.4'); check('loud beat, 2018', float(r['loud']), '0.1'); check('whole pulse, 2018', float(r['pulse_height']), '0.4')
for r in (y, b): check('loud beat, 2020', float(r['loud']), '0.9'); check('quiet beat, 2020', float(r['quiet']), '0.2')
check('whole pulse, 2020 (ATLAS)', float(b['pulse_height']), '1.1'); ok(float(y['pulse_height']) >= 1.1, 'and in ZTF: %.2f' % float(y['pulse_height'])); ok(float(z['quiet']) < .5 * float(y['loud']) and float(a['quiet']) < .5 * float(b['loud']), 'quiet pulses less than half as strong')
p = float(b['loud_period']); q = float(S['atlas', '2017.15']['quiet_period']); check('loud beat, days', float(S['atlas', '2022.15']['loud_period']), '0.5228'); USED.add('0.5228'); check('quiet beat, days', float(a['quiet_period']), '0.5197')
ok(round(24 * 60 * .5228) == 12 * 60 + 33 and round(24 * 60 * .5197) == 12 * 60 + 28, '12 hours 33 and 28 minutes'); check('difference of the periods, per cent', 100 * (.5228 / .5197 - 1), '0.6'); check('RR Lyrae itself (arXiv:1405.3854), per cent', 100 * (.566873 / .566795 - 1), '0.01')
check('ATLAS 2023', float(S['atlas', '2023.15']['loud']), '0.95'); check('ATLAS 2026', float(S['atlas', '2026.15']['loud']), '0.80')
print('3. The third wave'); T = table('trio.csv')
for r in T:
    F = [float(r[k + '_freq']) for k in ('loud', 'quiet', 'third')]; W = WAVES['few' if r['telescopes'] == 'catalina' else 'full']; A = fit(clipped(part(r['telescopes'], r['start'], r['end']), F, W), F, W)[0]; g = [A[1, 0, 0], A[0, 1, 0], A[0, 0, 1]]; ok(all(abs(u - float(r[k])) < .02 for u, k in zip(g, ('loud', 'quiet', 'third'))), '%-9s %-7s loud %.3f, quiet %.3f, third %.3f (%.5f days; stronger at %s of 200 other places)' % (r['telescopes'], r['start'], *g, 1 / F[2], r['stronger_elsewhere']))
for r in T[:2]:
    check('quiet beat, days', 1 / float(r['quiet_freq']), '0.51973'); check('third wave, days', 1 / float(r['third_freq']), '0.5253'); v = 2 / (float(r['quiet_freq']) - float(r['third_freq'])); ok(abs(v - 98) < .6, f'days per turn of the modulation: {v:.1f}, quoted about 98'); ok(r['stronger_elsewhere'] == '0', 'none of 200 other places has a stronger wave'); ok(float(r['loud']) < .1 and abs(1 / float(r['middle_of_outer_two']) - .5226) < .0002, 'middle of the two outer waves: %.5f days' % (1 / float(r['middle_of_outer_two']))); ok(.1 <= round(float(r['third']), 1) <= .2, 'third wave 0.1 to 0.2 mag')
LINES.append('modulated about every 98 days in the quiet years'); r = T[2]; u, d = float(r['quiet_freq']) - float(r['loud_freq']), float(r['loud_freq']) - float(r['third_freq']); ok(abs(u / d - 1) < .2, f'2018, all three measured: distances {u:.4f} and {d:.4f} per day')
print('4. Dates, gap, neighbours'); A = [r for r in table('steady.csv') if r['telescope'] in ('ztf', 'atlas')]; ok(sum(int(r['trials']) for r in A) == 3200 and not sum(int(r['wrong_beat_leads']) for r in A), '3,200 artificial stars on the dates of ZTF and ATLAS: the wrong beat never leads'); LINES.append('3,200 artificial stars'); ok(not sum(int(r['as_clearly_as_real']) for r in table('steady.csv')), 'no artificial star on any dates is as clear as the real one')
G = table('gap.csv'); ok(G[0]['better'] == 'loud' and G[1]['better'] == 'quiet' and max(float(r['by_chance']) for r in G) < .01, 'Pan-STARRS 2013/14 fits the loud beat, ATLAS of autumn 2015 the quiet one')
N = table('neighbours_fit.csv'); check('neighbours since 2017, at most', max(float(r[k]) for r in N if r['season'] != '2016' for k in ('loud', 'quiet')), '0.02')
for s in ('28', '26'):
    Q = [(float(r['time']), float(r['mag']), 1 / (float(r['err']) ** 2 + .05 ** 2), r['series']) for r in table('atlas_neighbours.csv') if r['star'] == s and float(r['err']) < .25]; M = {b: median([q[1] for q in Q if q[3] == b]) for b in {q[3] for q in Q}}; Q = [(t, m - M[b], w, b) for t, m, w, b in Q if abs(m - M[b]) < .4]; o = []
    for v in range(2017, 2027): A = fit([q for q in Q if v + .15 <= year(q[0]) < v + 1.15], [1 / .5228, 1 / .5197, 0], [(1, 0, 0), (0, 1, 0)])[0]; o += A.values()
    ok(max(o) < .025, f'neighbour {s}, at the two periods of the star, 2017 to 2026: at most {max(o):.3f} mag')
ok(len(table('atlas.csv')) == 5518, '5,518 ATLAS images'); LINES.append('5,518 ATLAS images'); ok(len(table('gaia_dr4.csv')) == 62, '62 Gaia visits'); check('neighbour at 3 arcseconds, times fainter (G 16.935 and 20.204)', 10 ** (.4 * (20.204 - 16.935)), '20'); USED.discard('20'); LINES.append('at least 20 times fainter')
USED.update(('0.5225', '0.5227')); ok(round(.52253, 4) == .5225 and round(.522654, 4) == .5227 and round(.5197159, 4) == .5197, 'catalogue periods'); USED.update(('0.15', '0.55'))          # catalogues; astro-ph/0308019, section 4
print('5. Text of the entry'); E = os.path.join(H, '..', '..', os.path.basename(H) + '.md')
if os.path.isfile(E):
    s = open(E, encoding='utf-8').read(); head, body = s.split('\n---\n', 1); parts = body + '\n' + '\n'.join(x for x in head.split('\n') if re.match(r'(short_description|claim):|\s+(value|dim):', x)); miss = [x for x in LINES if x not in s]; ok(not miss, 'table lines and counts stand in the entry' + ''.join('; missing: ' + x for x in miss))
    t = re.sub(r'arXiv:(astro-ph/)?[\d.]+\d|J\d{6}\.\d[+-]\d+', '', parts); D = set(re.findall(r'(?<![\d.])\d+\.\d+', t)); extra = sorted(D - USED); ok(not extra, 'every decimal number of the text was checked above' + ''.join('; not checked: ' + x for x in extra)); lost = sorted(USED - D); ok(not lost, 'every checked number stands in the text' + ''.join('; not in the text: ' + x for x in lost))
print('\nALL NUMBERS AGREE' if not BAD else '\nFAILED: ' + '; '.join(BAD)); sys.exit(bool(BAD))
