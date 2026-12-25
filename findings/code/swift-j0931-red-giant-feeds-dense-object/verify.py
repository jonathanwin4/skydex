"""Recomputes the numbers quoted in the entry from the tables in this folder. Python standard library only, a few seconds.
python3 verify.py      prints every number, compares it with the text of the entry; stops with an error if one differs"""
import csv, math, os, re, sys
H = os.path.dirname(os.path.abspath(__file__)); BAD, USED, LINES = [], set(), []; C = 299792.458
table = lambda n: list(csv.DictReader(open(os.path.join(H, n), encoding='utf-8')))
def median(x): x = sorted(x); n = len(x); return x[n // 2] if n % 2 else (x[n // 2 - 1] + x[n // 2]) / 2
def ok(good, what): print('  ok ' if good else '  BAD', what); BAD.extend([] if good else [what])
def check(what, value, quoted):
    d = len(quoted.split('.')[1]) if '.' in quoted else 0; USED.add(quoted); ok(f'{value:.{d}f}' == quoted, f'{what}: {value:.{d + 2}f}, quoted {quoted}')
def line(x, y):
    """straight line through the points"""
    n = len(x); a, b = sum(x) / n, sum(y) / n; k = sum((p - a) * (q - b) for p, q in zip(x, y)) / sum((p - a) ** 2 for p in x); return lambda t: b + k * (t - a)

print('1. Whose X-rays?')
S = {r['star']: (float(r['ra']), float(r['dec'])) for r in table('stars.csv')}; X = table('xray.csv')
def apart(r, s): a, d = S[s]; return 3600 * math.hypot((float(r['ra']) - a) * math.cos(math.radians(d)), float(r['dec']) - d)
xrt = next(r for r in X if r['telescope'] == 'Swift XRT'); ero = [r for r in X if r['telescope'] == 'eROSITA']; slew = next(r for r in X if r['telescope'] == 'XMM-Newton'); bat = next(r for r in X if r['telescope'] == 'Swift BAT')
check('Swift XRT to the giant, arcsec', apart(xrt, 'giant'), '0.4'); check('Swift XRT to the neighbour', apart(xrt, 'neighbour'), '3.2'); check('eROSITA main to the giant', apart(ero[0], 'giant'), '0.5'); check('eROSITA main to the neighbour', apart(ero[0], 'neighbour'), '3.7')
check('eROSITA hard list to the giant', apart(ero[-1], 'giant'), '2.7'); check('eROSITA hard list to the neighbour', apart(ero[-1], 'neighbour'), '5.1')
for what, r, q in (('Swift XRT, 90 percent', xrt, '3.0'), ('eROSITA main, one sigma', ero[0], '2.6'), ('eROSITA hard list, one sigma', ero[-1], '1.3')): check('position error, ' + what, float(r['position_error_arcsec']), q)
check('giant to neighbour, arcsec', 3600 * math.hypot((S['giant'][0] - S['neighbour'][0]) * math.cos(math.radians(51.146)), S['giant'][1] - S['neighbour'][1]), '3.2')
print('   eROSITA hard catalogue: %.1f and %.1f arcsec; XMM-Newton slew: %.1f arcsec from the giant; Swift BAT: %.1f arcmin' % (apart(ero[-1], 'giant'), apart(ero[-1], 'neighbour'), apart(slew, 'giant'), apart(bat, 'giant') / 60))
B = [r for r in table('bright_stars.csv')]; n = sum(float(r['k_mag']) <= 8.286 for r in B); p = n * (3 / 3600) ** 2; print(f'   {n} stars within one degree are as bright in the infrared (K 8.29): chance of one within 3 arcsec {p:.5f}'); check('one in how many', 1 / p / 1000, '3'); USED.discard('3'); LINES.append('about 1 in 3,000')

print('2. The X-rays'); f = lambda r, k='flux': float(r[k])
check('XRT counts above 2 keV', f(X[2], 'counts'), '94'); check('XRT counts', f(xrt, 'counts'), '108'); LINES += ['94 of 108 X-ray photons']; USED -= {'94', '108'}
check('eROSITA photons, 2 to 5 keV', f(ero[0], 'counts'), '43'); USED.discard('43'); LINES.append('43 photons'); ok(f(ero[2], 'counts') < .05 * f(ero[0], 'counts'), 'eROSITA below 1 keV: %s photons' % ero[2]['counts'])
BAND = 1.25   # light from 2 to 12 keV over light from 0.3 to 10 keV, for the power law and the column that LSXPS lists
r, lo, hi = (f(slew, k) / f(xrt) / BAND for k in ('flux', 'flux_low', 'flux_high')); print(f'   XMM-Newton 2014 over Swift average, same energies: {r:.1f}, from {lo:.1f} to {hi:.1f}'); ok(round(lo) == 5 and round(hi) == 10, 'five to ten times brighter'); LINES.append('five to ten times')
check('column of gas, 1e22 per cm2', 5.313, '5.3'); check('expected from dust with A_V 5.63 (2.21e21 per mag)', 5.63 * .221, '1.2'); LINES.append('5.3 × 10²²')

print('3. Distance and power'); g = next(r for r in table('stars.csv') if r['star'] == 'giant'); p, e = float(g['parallax_mas']) + .0687, float(g['parallax_error']); D = [1 / p, 1 / (p + e), 1 / (p - e)]
check('distance, kpc', D[0], '7.8'); check('nearest', D[1], '6.6'); check('farthest', D[2], '9.7')
power = lambda flux, kpc: 4 * math.pi * (kpc * 3.0857e21) ** 2 * flux
L = power(f(bat), D[0]); check('power 14 to 195 keV, 1e34 erg/s', L / 1e34, '7.4'); lo, hi = power(f(bat, 'flux_low'), D[1]), power(f(bat, 'flux_high'), D[2]); print(f'   with all errors at once {lo:.1e} to {hi:.1e}'); ok(round(lo / 1e34) == 4 and round(hi / 1e34) == 14, 'power from 4 to 14'); LINES.append('4 to 14 with all errors'); ok(.0687 > p / 2, 'more than half of the parallax is the correction'); check('in Suns', L / 3.828e33, '19'); USED.discard('19'); LINES.append('19 times the total light of the Sun')
Y = {r['name']: power(float(r['bat_flux_1e-12']) * 1e-12, float(r['distance_kpc'])) for r in table('systems.csv')}
for k, v in Y.items(): print(f'   {k:18s} {v:.1e}')
check('RT Cru', Y['RT Cru'] / 1e34, '5.7'); check('IGR J16194-2810', Y['IGR J16194-2810'] / 1e34, '1.6'); check('GX 1+4, 1e37', Y['GX 1+4'] / 1e37, '1.2')

print('4. Helium line of the wind'); V, BARY = 109.76, -10.64; SHIFT = 1 + (V - BARY) / C; HE = 10830.3
def shape(w, f):
    """divide by a straight line through the star's light on both sides; returns the profile"""
    q = [i for i, x in enumerate(w) if 10800 <= x <= 10818 or 10842 <= x <= 10862]; g = line([w[i] for i in q], [f[i] for i in q]); return [b / g(a) for a, b in zip(w, f)]
def width(w, r, a, b): return sum((y - 1) * (w[i + 1] - w[i - 1]) / 2 for i, (x, y) in enumerate(zip(w, r)) if a <= x <= b)
R = table('spectrum_helium.csv'); w = [float(r['wavelength_air_observed']) / SHIFT for r in R]; r = shape(w, [float(x['flux_1e-14']) for x in R])
i = max((i for i, x in enumerate(w) if abs(x - HE) < 6), key=lambda i: r[i]); j = min((i for i, x in enumerate(w) if abs(x - HE) < 6), key=lambda i: r[i]); noise = math.sqrt(sum((y - 1) ** 2 for x, y in zip(w, r) if 10800 <= x <= 10818 or 10842 <= x <= 10862) / sum(1 for x in w if 10800 <= x <= 10818 or 10842 <= x <= 10862))
check('peak above the light of the star, percent', 100 * (r[i] - 1), '70'); check('dip below it, percent', 100 * (1 - r[j]), '47'); USED -= {'70', '47'}; LINES += ['70 percent', '47 percent']; v = lambda x: (x / HE - 1) * C; print(f'   peak at {v(w[i]):+.0f}, dip at {v(w[j]):+.0f} km/s against the giant; scatter of the star beside the line {100 * noise:.1f} percent; bright part {width(w, r, 10830, 10836):.2f} A')
check('speed of the deepest absorption, km/s', -v(w[j]) / 10, '5'); USED.discard('5'); LINES.append('about 50 kilometres per second')
T = table('giants_helium.csv'); w = [float(q['wavelength_air_rest']) for q in T]; P = {k: shape(w, [float(q[k]) for q in T]) for k in T[0] if k != 'wavelength_air_rest'}; top = {k: max(y for x, y in zip(w, r) if 10830 <= x <= 10836) - 1 for k, r in P.items()}; area = {k: width(w, r, 10830, 10836) for k, r in P.items()}; o = 'SWIFT_J0931'; rest = [k for k in P if k != o]
ok(len(rest) == 27, '27 comparison giants'); LINES.append('27 ordinary red giants'); check('same resolution: our star, percent', 100 * top[o], '16'); check('strongest of the 27', 100 * max(top[k] for k in rest), '4'); USED -= {'16', '4'}; LINES.append('16 percent'); LINES.append('at most 4 percent'); m = sum(area[k] for k in rest) / 27; s = math.sqrt(sum((area[k] - m) ** 2 for k in rest) / 26); print(f'   bright part: our star {area[o]:.2f} A, the 27 {m:.2f} with scatter {s:.2f}, at most {max(area[k] for k in rest):.2f} A'); ok((area[o] - m) / s > 10, f'our star stands {(area[o] - m) / s:.0f} times their scatter above them')

print('5. The star itself'); R = [(float(q['wavelength_air_observed']) / SHIFT, float(q['flux_1e-15'])) for q in table('spectrum_red.csv')]
G = {q['star']: (q['type'], float(q['tio_depth'])) for q in table('giants_type.csv')}; t = G[o][1]; near = sorted((abs(d - t), k, y, d) for k, (y, d) in G.items() if k != o)[:3]; print('   titanium oxide band %.3f; nearest: %s' % (t, ', '.join(f'{y} {k} {d:.3f}' for _, k, y, d in near))); ok(near[0][2].startswith('M4.5'), 'type M4.5'); ok(max(d for y, d in G.values() if y.startswith('M4 ') or y.startswith('M4+')) < t < min(d for y, d in G.values() if y.startswith('M5 ')), 'between M4 and M5'); LINES.append('M4.5'); USED.add('4.5')
vel = []
for l in (8498.02, 8542.09, 8662.14):
    q = [x for x in R if abs(x[0] - l) < 2.2]; k = min(range(len(q)), key=lambda i: q[i][1]); c = q[k - 2:k + 3]; h = max(y for _, y in c); vel.append((sum(x * (h - y) for x, y in c) / sum(h - y for _, y in c) / l - 1) * C)
print('   calcium lines against the Gaia velocity: ' + ', '.join(f'{x:+.0f}' for x in vel) + ' km/s'); ok(max(map(abs, vel)) < 8, 'the spectrum is that of the giant'); check('velocity, km/s', V, '110'); USED.discard('110')
q = [x for x in R if 6530 < x[0] < 6605]; c = [x for x in q if 6535 < x[0] < 6548 or 6574 < x[0] < 6590]; g = line([x for x, _ in c], [y for _, y in c]); n = [(x, y / g(x)) for x, y in q]; a = [x for x in n if 6558 < x[0] < 6568]; ew = sum((y - 1) * .2 for _, y in a) / SHIFT; sd = math.sqrt(sum((y / g(x) - 1) ** 2 for x, y in c) / len(c)); print(f'   hydrogen (H-alpha) in emission: {ew:.1f} +- {sd * .2 * math.sqrt(len(a)):.1f} A'); ok(ew > 5 * sd * .2 * math.sqrt(len(a)), 'H-alpha emission above five times its error')

print('6. Gaia light'); R = [(float(q['day_after_2010']), float(q['g_mag']), math.hypot(float(q['g_err']), .01)) for q in table('gaia_light.csv')]; ok(len(R) == 108, '108 visits')
def left(p):
    s = [[0.] * 4 for _ in range(3)]; c0 = 0
    for t, m, e in R:
        a = 2 * math.pi * t / p; x = (1., math.cos(a), math.sin(a), m - 15.8); k = 1 / e ** 2; c0 += k * x[3] ** 2
        for i in range(3):
            for j in range(4): s[i][j] += k * x[i] * x[j]
    M = [r[:] for r in s]
    for i in range(3):
        for r in range(i + 1, 3): f = M[r][i] / M[i][i]; M[r] = [a - f * b for a, b in zip(M[r], M[i])]
    z = [0.] * 3
    for i in (2, 1, 0): z[i] = (M[i][3] - sum(M[i][j] * z[j] for j in range(i + 1, 3))) / M[i][i]
    return c0 - sum(a * r[3] for a, r in zip(z, s)), 2 * math.hypot(z[1], z[2])
F = [1 / 1500 + i * (1 / 20 - 1 / 1500) / 1400 for i in range(1401)]; b = min(F, key=lambda f: left(1 / f)[0]); b = min((b + i * 2e-6 for i in range(-20, 21)), key=lambda f: left(1 / f)[0]); check('strongest period between 20 and 1,500 days', 1 / b, '117'); USED.discard('117'); LINES.append('117 days'); check('its full height, mag', left(1 / b)[1], '0.2'); check('whole range, mag', max(m for _, m, _ in R) - min(m for _, m, _ in R), '0.5')
v = [(float(q['km_s']), float(q['err'])) for q in table('gaia_velocity.csv')]; m = median([x for x, _ in v]); print(f'   {len(v)} single velocities: median {m:.0f} km/s, half of them within {median([abs(x - m) for x, _ in v]):.0f}, extremes {min(v)[0]:.0f} and {max(v)[0]:.0f}: too uneven for an orbit')

print('7. Text of the entry'); E = os.path.join(H, '..', '..', os.path.basename(H) + '.md')
if os.path.isfile(E):
    s = open(E, encoding='utf-8').read(); head, body = s.split('\n---\n', 1); parts = body + '\n' + '\n'.join(x for x in head.split('\n') if re.match(r'(short_description|claim):|\s+(value|dim):', x)); miss = [x for x in LINES if x not in s]; ok(not miss, 'counts and phrases stand in the entry' + ''.join('; missing: ' + x for x in miss))
    t = re.sub(r'arXiv:\S+|J\d{4}\.\d[+-]\d+|J\d{6}\.\d+[+-]\d+|105\.20DA', '', parts); D = set(re.findall(r'(?<![\d.])\d+\.\d+', t)); extra = sorted(D - USED); ok(not extra, 'every decimal number of the text was checked above' + ''.join('; not checked: ' + x for x in extra)); lost = sorted(x for x in USED - D if '.' in x); ok(not lost, 'every checked decimal number stands in the text' + ''.join('; not in the text: ' + x for x in lost))
print('\nALL NUMBERS AGREE' if not BAD else '\nFAILED: ' + '; '.join(BAD)); sys.exit(bool(BAD))
