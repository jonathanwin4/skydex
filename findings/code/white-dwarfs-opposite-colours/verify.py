#!/usr/bin/env python3
"""Recomputes the numbers of the entry from the tables in this folder. Standard library only, about half a minute.

  python3 findings/code/white-dwarfs-opposite-colours/verify.py

Every colour of every survey gets its own single wave at the ZTF period: level + swing * cos(2 pi (turns - phase)).
"Swing" is half the way from faintest to brightest. Turns are counted from MJD 57936.875 (TDB)."""
import csv, math, sys
from pathlib import Path
D = Path(__file__).resolve().parent
rd = lambda n: list(csv.DictReader(open(D / n, encoding='utf-8')))
med = lambda v: (sorted(v)[len(v) // 2] + sorted(v)[(len(v) - 1) // 2]) / 2
T0 = 57936.875

def solve3(A, b):
    """inverse and solution of a 3 x 3 system"""
    a, e, c = A; d = a[0] * (e[1] * c[2] - e[2] * c[1]) - a[1] * (e[0] * c[2] - e[2] * c[0]) + a[2] * (e[0] * c[1] - e[1] * c[0])
    I = [[(A[(j + 1) % 3][(i + 1) % 3] * A[(j + 2) % 3][(i + 2) % 3] - A[(j + 1) % 3][(i + 2) % 3] * A[(j + 2) % 3][(i + 1) % 3]) / d for j in range(3)] for i in range(3)]
    return I, [sum(I[i][j] * b[j] for j in range(3)) for i in range(3)]

def fit(P, f):
    """P = [(time, value, error)] -> swing, error, phase, error, gain in chi-square, cos and sin parts"""
    m = .3 * med([p[2] for p in P]); A = [[0.] * 3 for _ in range(3)]; b = [0.] * 3; yy = 0
    for t, y, e in P:
        w = 1 / (e * e + m * m); x = 2 * math.pi * f * (t - T0); r = (1, math.cos(x), math.sin(x)); yy += w * y * y
        for i in range(3):
            b[i] += w * r[i] * y
            for j in range(3): A[i][j] += w * r[i] * r[j]
    I, c = solve3(A, b); X = yy - sum(c[i] * b[i] for i in range(3)); X0 = yy - b[0] ** 2 / A[0][0]; s = max(1, X / (len(P) - 3)); a = math.hypot(c[1], c[2]); u, v = c[1] / a, c[2] / a
    ea = math.sqrt(s * (u * u * I[1][1] + 2 * u * v * I[1][2] + v * v * I[2][2])); ep = math.sqrt(s * (v * v * I[1][1] - 2 * u * v * I[1][2] + u * u * I[2][2])) / a / 2 / math.pi
    return dict(a=a, ea=ea, ph=(math.atan2(c[2], c[1]) / 2 / math.pi) % 1, ep=ep, gain=(X0 - X) / s)

def along(P, f, phase):
    """swing in step with a given peak; negative means the opposite way"""
    W = [1 / p[2] ** 2 for p in P]; X = [math.cos(2 * math.pi * (f * (p[0] - T0) - phase)) for p in P]; w = sum(W); xm = sum(a * b for a, b in zip(W, X)) / w; ym = sum(a * p[1] for a, p in zip(W, P)) / w
    S = sum(a * (x - xm) ** 2 for a, x in zip(W, X)); a = sum(u * (x - xm) * (p[1] - ym) for u, x, p in zip(W, X, P)) / S; r = sum(u * (p[1] - ym - a * (x - xm)) ** 2 for u, x, p in zip(W, X, P))
    return a, math.sqrt(max(1, r / (len(P) - 2)) / S)

def visits(P, gap=.04):
    """Pan-STARRS takes its exposures in groups minutes apart: average each group"""
    P = sorted(P); G = [[P[0]]]
    for p in P[1:]: G[-1].append(p) if p[0] - G[-1][-1][0] <= gap else G.append([p])
    o = []
    for g in G: W = sum(1 / p[2] ** 2 for p in g); o.append((sum(p[0] / p[2] ** 2 for p in g) / W, sum(p[1] / p[2] ** 2 for p in g) / W, max(W ** -.5, 1.)))
    return o

def nightly(P, f):
    """one value per night, with the night-to-night scatter about the wave added to its error; some nights hold more than 100 exposures"""
    N = {}; s = 0
    for p in P: N.setdefault(int(p[0]), []).append(p)
    o = []
    for v in N.values(): W = sum(1 / p[2] ** 2 for p in v); o.append((sum(p[0] / p[2] ** 2 for p in v) / W, sum(p[1] / p[2] ** 2 for p in v) / W, W ** -.5))
    for _ in range(4):
        q = fit([(t, y, math.hypot(e, s)) for t, y, e in o], f); m = [y - q['a'] * math.cos(2 * math.pi * (f * (t - T0) - q['ph'])) for t, y, e in o]; lo, hi = 0, 30
        for _ in range(30):
            s = (lo + hi) / 2; w = [1 / (e * e + s * s) for _, _, e in o]; mu = sum(a * b for a, b in zip(w, m)) / sum(w); lo, hi = (s, hi) if sum(a * (b - mu) ** 2 for a, b in zip(w, m)) > len(o) - 3 else (lo, s)
    return [(t, y, math.hypot(e, s)) for t, y, e in o]

def period(B, P0):
    """best common period of the ZTF colours near P0"""
    T = max(max(p[0] for p in v) - min(p[0] for p in v) for v in B.values()); best = (0, 0)
    for k in range(-40, 41):
        f = 1 / P0 + k / (100 * T); g = sum(fit(v, f)['gain'] for v in B.values()); best = max(best, (g, f))
    return 1 / best[1]

bad = []
def check(name, got, want, tol):
    if abs(got - want) > tol: bad.append('%s: %.4f, quoted %.4f' % (name, got, want))

S = {r['number']: r for r in rd('stars.csv')}; PT = {}
for sv, n in (('ZTF', 'ztf_points.csv'), ('Gaia', 'gaia_points.csv'), ('PS1', 'panstarrs_points.csv')):
    for r in rd(n): PT.setdefault((r['star_number'], sv), {}).setdefault(r['band'], []).append((float(r['time']), float(r['brightness_percent']), float(r['error_percent'])))
Q = {r['star'] + r['band']: r for r in rd('results.csv')}
for k, s in S.items():
    Z = PT[k, 'ZTF']; P = period(Z, float(s['period_days'])); f = 1 / P; print('\n%s   one turn = %.6f days = %.4f hours' % (s['star'], P, 24 * P)); check(s['star'] + ' period', P, float(s['period_days']), 1.5 * float(s['period_error'])); f = 1 / float(s['period_days']); g = None
    for sv in ('ZTF', 'Gaia', 'PS1'):
        for b in [b for b in ('g', 'r', 'i', 'z', 'y', 'G', 'BP', 'RP') if b in PT[k, sv]]:
            v = PT[k, sv][b]; v = visits(v) if sv == 'PS1' else v
            if len(v) < 6 and sv == 'PS1': continue
            q = fit(v, f); g = q if (sv, b) == ('ZTF', 'g') else g; d = abs((q['ph'] - g['ph'] + .5) % 1 - .5)
            print('  %-4s %-2s %5d points  swing %6.2f +- %.2f %%  peak at %.3f +- %.3f turn  %.2f turn from the g peak  chi-square gain %.0f' % (sv, b, len(v), q['a'], q['ea'], q['ph'], q['ep'], d, q['gain']))
            if sv == 'ZTF' and b != 'g':
                x = along(PT[k, 'ZTF']['g'], f, q['ph']); y = along(v, f, g['ph']); z = min(-x[0] / x[1], -y[0] / y[1]); print('          against g: g swings %.2f +- %.2f %% in step with it, it swings %.2f +- %.2f %% in step with g: opposite at %.1f sigma' % (*x, *y, z)); check(s['star'] + ' opposite ' + b, z, float(Q[s['star'] + b]['opposite_sigma']), .15)
                x = along(nightly(PT[k, 'ZTF']['g'], f), f, q['ph']); y = along(nightly(v, f), f, g['ph']); z = min(-x[0] / x[1], -y[0] / y[1]); print('          the same with one value per night: %.1f sigma' % z); check(s['star'] + ' opposite, one value per night, ' + b, z, float(Q[s['star'] + b]['opposite_sigma_night_means']), .15)
            if sv == 'ZTF': r = Q[s['star'] + b]; check(s['star'] + ' ' + b, q['a'], float(r['swing_percent']), .06); check(s['star'] + ' shift ' + b, d, float(r['shift_from_g_turns']), .01)
T = [(float(r['time']), float(r['flux_change_e_per_s']), float(r['error_e_per_s'])) for r in rd('tess_points_J0157.csv')]; P0 = float(S['1']['period_days'])
best = max((fit(T, f / 2000)['gain'], f / 2000) for f in range(2800, 12001, 2)); fine = max((fit(T, best[1] + k * 5e-5)['gain'], best[1] + k * 5e-5) for k in range(-200, 201)); q = fit(T, 1 / P0); g = fit(PT['1', 'ZTF']['g'], 1 / P0)
print('\nTESS, GALEX J0157+3358: strongest period between 4 and 17 hours, found without ZTF: %.4f hours; at the ZTF period swing %.3f +- %.3f electrons per second (%.0f sigma), peak at %.3f +- %.3f turn, %.2f turn from the g peak' % (24 / fine[1], q['a'], q['ea'], q['a'] / q['ea'], q['ph'], q['ep'], abs((q['ph'] - g['ph'] + .5) % 1 - .5)))
check('TESS period', 24 / fine[1], 24 * P0, .01)
C = rd('census.csv'); out = [r for r in C if float(r['largest_shift_turns']) > .2]; ins = [r for r in C if r not in out]
print('\nComparison: %d stars; %d in step (largest shift %.2f turn, %d of the %d with a spectral type known to be magnetic); %d out of step (smallest %.2f): %d known to be magnetic, %d without a measurement' % (len(C), len(ins), max(float(r['largest_shift_turns']) for r in ins), sum(r['known_magnetic'] == 'yes' for r in ins), sum(r['known_magnetic'] != 'no type' for r in ins), len(out), min(float(r['largest_shift_turns']) for r in out), sum(r['known_magnetic'] == 'yes' for r in out), sum(r['known_magnetic'] != 'yes' for r in out)))
check('census', len(C), 723, 0); check('out of step', len(out), 11, 0); check('magnetic', sum(r['known_magnetic'] == 'yes' for r in out), 7, 0)
print('\nAll quoted numbers reproduced.' if not bad else '\nDIFFERENT: ' + '; '.join(bad)); sys.exit(bool(bad))
