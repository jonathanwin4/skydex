#!/usr/bin/env python3
"""Recomputes the numbers of the entry from the tables in this folder. Standard library only, about 20 seconds.

  python3 findings/code/carbon-white-dwarfs-turning-in-colour/verify.py          prints and checks
  python3 findings/code/carbon-white-dwarfs-turning-in-colour/verify.py --write  also writes results.csv

Every colour of a star is fitted with the same curve (a wave at the period plus one at half the period) times its own
swing. "Swing" is half the way from faintest to brightest. Errors treat each night as one block."""
import csv, math, sys
from pathlib import Path
D = Path(__file__).resolve().parent
rd = lambda n: list(csv.DictReader(open(D / n, encoding='utf-8')))
med = lambda v: (sorted(v)[len(v) // 2] + sorted(v)[(len(v) - 1) // 2]) / 2

def solve(A, b):
    n = len(b); M = [r[:] + [x] for r, x in zip(A, b)]
    for i in range(n):
        p = max(range(i, n), key=lambda k: abs(M[k][i])); M[i], M[p] = M[p], M[i]
        for k in range(i + 1, n):
            q = M[k][i] / M[i][i]
            for j in range(i, n + 1): M[k][j] -= q * M[i][j]
    x = [0.0] * n
    for i in reversed(range(n)): x[i] = (M[i][n] - sum(M[i][j] * x[j] for j in range(i + 1, n))) / M[i][i]
    return x

def lsq(X, y, w):
    n = len(X[0]); A = [[0.0] * n for _ in range(n)]; b = [0.0] * n
    for r, v, u in zip(X, y, w):
        for i in range(n):
            q = u * r[i]
            if q:
                b[i] += q * v
                for j in range(i, n): A[i][j] += q * r[j]
    for i in range(n):
        for j in range(i): A[i][j] = A[j][i]
    return solve(A, b)

def load():
    S = {}
    gaia = {r['number']: r['gaia_id'] for r in rd('stars.csv')}
    for r in rd('ztf_points_seven.csv') + rd('ztf_points_others.csv'):
        S.setdefault(gaia[r['star_number']], {}).setdefault(r['band'], []).append((int(r['part']), float(r['time']), float(r['brightness_percent']), float(r['error_percent'])))
    return S

def weights(P):
    y = [p[2] for p in P]; m = sum(y) / len(y); var = sum((v - m) ** 2 for v in y) / len(y); e = med([p[3] for p in P])
    s2 = max(0.0, var - e * e); return [1 / (p[3] ** 2 + .25 * s2 + 1) for p in P]

def waves(t, P): a = 2 * math.pi * (t - 58000) / P; return [math.cos(a), math.sin(a), math.cos(2 * a), math.sin(2 * a)]

def fit(B, P):
    """shared curve times one swing per colour -> curve, {band: (swing, error)}"""
    W = {b: weights(v) for b, v in B.items()}; H = {b: [waves(p[1], P) for p in v] for b, v in B.items()}
    a = {b: 1.0 for b in B}
    a.update({'r': .5, 'i': .3} if len(B) == 3 else {'r': .5}); off = {b: sorted({p[0] for p in v}) for b, v in B.items()}
    for it in range(12):
        X, y, w = [], [], []; col = {}
        for b in B:
            for k in off[b]: col[b, k] = 4 + len(col)
        for b, v in B.items():
            if it and b == 'i' and len(v) < 100: continue   # few i points do not shape the curve
            for p, h, u in zip(v, H[b], W[b]):
                row = [a[b] * q for q in h] + [0.0] * len(col); row[col[b, p[0]]] = 1.0; X.append(row); y.append(p[2]); w.append(u)
        use = [j for j in range(4 + len(col)) if any(r[j] for r in X)]
        c = lsq([[r[j] for j in use] for r in X], y, w)[:4]
        f = [sum(x * z for x, z in zip(c, waves(58000 + P * k / 200, P))) for k in range(200)]; hi, lo = max(f), min(f)
        c = [x / ((hi - lo) / 2) for x in c]; res = {}
        for b, v in B.items():
            n = len(off[b]); X = [[1.0 if p[0] == k else 0.0 for k in off[b]] + [sum(x * z for x, z in zip(c, h))] for p, h in zip(v, H[b])]
            q = lsq(X, [p[2] for p in v], W[b]); ns, xs = {}, {}
            for r, u in zip(X, W[b]):
                for i in range(n): ns[i] = ns.get(i, 0) + u * r[i]; xs[i] = xs.get(i, 0) + u * r[i] * r[n]
            Sxx, night = 0.0, {}
            for r, p, u in zip(X, v, W[b]):
                i = r.index(1.0); d = r[n] - xs[i] / ns[i]; Sxx += u * d * d
                k = math.floor(p[1] - .2); night[k] = night.get(k, 0) + u * d * (p[2] - q[i] - q[n] * r[n])
            m = len(night); res[b] = (q[n], math.sqrt(sum(z * z for z in night.values()) * m / (m - 1)) / Sxx); a[b] = q[n]
    return c, res

def single(P, w, freq):
    """wave at one frequency: swing, error, share of the scatter removed"""
    parts = sorted({p[0] for p in P}); X = [[1.0 if p[0] == k else 0.0 for k in parts] + waves(p[1], 1 / freq)[:2] for p in P]
    y = [p[2] for p in P]; q = lsq(X, y, w); n = len(parts); q0 = lsq([r[:n] for r in X], y, w)
    c1 = sum(u * (v - sum(a * b for a, b in zip(q, r))) ** 2 for r, v, u in zip(X, y, w)); c0 = sum(u * (v - sum(a * b for a, b in zip(q0, r))) ** 2 for r, v, u in zip(X, y, w))
    return math.hypot(q[-1], q[-2]), math.sqrt(2 * c1 / len(P) / sum(w)), 1 - c1 / c0

def patch(T, dT, l1=478.9, l2=642.5):
    """g/r swing ratio of a plain patch dT warmer or cooler than a star of temperature T (black bodies)"""
    B = lambda l, t: 1 / (math.exp(1.4387769e7 / (l * t)) - 1)
    return (B(l1, T + dT) / B(l1, T) - 1) / (B(l2, T + dT) / B(l2, T) - 1)

def main():
    S, out = load(), []
    print('star                    period (h)   swing in g, r, i (%)                      g-r    r-i   g/r')
    for r in rd('stars.csv'):
        B = S[r['gaia_id']]; P = float(r['period_days']); c, a = fit(B, P); (g, eg), (q, eq) = a['g'], a['r']; i = a.get('i')
        ratio = g / q; er = abs(ratio) * math.hypot(eg / g, eq / q); d = (g - q) / math.hypot(eg, eq); e = (q - i[0]) / math.hypot(eq, i[1]) if i else None
        half = {b: single(B[b], weights(B[b]), .5 / P) for b in 'gr'}; main_ = {b: single(B[b], weights(B[b]), 1 / P) for b in B}
        out.append(dict(star=r['star'], gaia_id=r['gaia_id'], group=r['group'], period_hours='%.4f' % (24 * P), **{k + '_' + b: ('%.2f' % a[b][j] if b in a else '') for b in 'gri' for j, k in enumerate(('swing', 'error'))},
                        **{'points_' + b: len(B.get(b, [])) for b in 'gri'}, g_minus_r_sigma='%.1f' % d, r_minus_i_sigma='%.1f' % e if e is not None else '', g_over_r='%.2f' % ratio, g_over_r_error='%.2f' % er,
                        twice_period_g='%.2f' % half['g'][0], twice_period_g_error='%.2f' % half['g'][1], twice_period_r='%.2f' % half['r'][0], twice_period_r_error='%.2f' % half['r'][1]))
        print('%-22s %9.4f   ' % (r['star'], 24 * P) + '  '.join('%5.2f +- %.2f' % a[b] if b in a else '      -      ' for b in 'gri') + '   %5.1f  %5s  %.2f +- %.2f' % (d, '%.1f' % e if e is not None else '-', ratio, er)
              + '   wave at twice the period: g %.1f +- %.1f, r %.1f +- %.1f' % (half['g'][:2] + half['r'][:2]))
    if '--write' in sys.argv:
        with open(D / 'results.csv', 'w', newline='', encoding='utf-8') as f: w = csv.DictWriter(f, out[0], lineterminator='\n'); w.writeheader(); w.writerows(out)
    seven = [o for o in out if o['group'] == 'seven']; f = float; fails = []
    def check(name, ok):
        print(('ok    ' if ok else 'FAIL  ') + name); fails.append(name) if not ok else None
    print('\nPlain patch 1000 K cooler or warmer, g/r between 5,500 and 7,000 K: %.2f to %.2f' % (min(patch(T, -1000) for T in (5500, 7000)), max(patch(T, 1000) for T in (5500, 7000))))
    check('seven stars, g larger than r by 2 sigma or more in each', len(seven) == 7 and all(f(o['g_minus_r_sigma']) >= 2 for o in seven))
    L = next(o for o in seven if o['star'] == 'LP 217-47'); gi = f(L['swing_g']) / f(L['swing_i']); egi = gi * math.hypot(f(L['error_g']) / f(L['swing_g']), f(L['error_i']) / f(L['swing_i'])); T = {r['star']: f(r['temperature_K']) for r in rd('stars.csv') if r['temperature_K']}
    print('Small patch 6000 K hotter: g/r ' + ', '.join('%s %.2f' % (o['star'], patch(T[o['star']], 6000)) for o in seven))
    print('LP 217-47: g/i %.1f +- %.1f; a patch 6000 K hotter gives %.2f' % (gi, egi, patch(T['LP 217-47'], 6000, l2=790.0)))
    check('LP 217-47: g/i above that patch by 2 sigma or more', gi - 2 * egi > patch(T['LP 217-47'], 6000, l2=790.0))
    names = lambda ok: ', '.join(o['star'] for o in seven if ok(o))
    four = [o for o in seven if f(o['r_minus_i_sigma']) >= 3]
    check('r larger than i by 3 sigma or more in four: ' + ', '.join(o['star'] for o in four), len(four) == 4)
    check('i larger than r by 3 sigma or more in one: ' + names(lambda o: f(o['r_minus_i_sigma']) <= -3), sum(f(o['r_minus_i_sigma']) <= -3 for o in seven) == 1)
    steep = lambda o: (f(o['g_over_r']) - 1.48) / f(o['g_over_r_error'])
    check('g/r above the plain patch by 2 sigma or more in five: ' + names(lambda o: steep(o) >= 2), sum(steep(o) >= 2 for o in seven) == 5)
    J = '51090628850761088'; G = {r['gaia_id']: f(r['gaia_period_days']) for r in rd('stars.csv')}
    for o in seven:
        w = [single(S[o['gaia_id']][b], weights(S[o['gaia_id']][b]), .5 / G[o['gaia_id']] if o['gaia_id'] != J else 24 / f(o['period_hours'])) for b in 'gr']
        z = [x[0] / x[1] for x in w]; ok = min(z) > 5 if o['gaia_id'] == J else max(z) < 4
        check('%s: wave at twice the period of Gaia\'s tables g %.1f, r %.1f %% (%.1f and %.1f sigma)' % (o['star'], w[0][0], w[1][0], *z), ok)
    # J1835+6429 with a curve of its own in r; moonlight in the faint g data of J0906+4702; carbon bands in the average colours
    def free(P, w, per):
        parts = sorted({p[0] for p in P}); X = [[1.0 if p[0] == k else 0.0 for k in parts] + waves(p[1], per) for p in P]
        c = lsq(X, [p[2] for p in P], w)[-4:]; v = [sum(x * z for x, z in zip(c, waves(58000 + per * k / 200, per))) for k in range(200)]
        return (max(v) - min(v)) / 2, math.hypot(c[0], c[1]), math.hypot(c[2], c[3])
    o = next(o for o in seven if o['star'] == 'SDSS J1835+6429'); B = S[o['gaia_id']]; per = f(o['period_hours']) / 24
    G1, R1 = free(B['g'], weights(B['g']), per), free(B['r'], weights(B['r']), per)
    print('J1835+6429, own curve per colour: r swings %.2f %% (wave at the turn %.2f, at half of it %.2f); g/r %.1f' % (R1 + (G1[0] / R1[0],)))
    check('J1835+6429: g/r between 3.5 and 4.7 with a curve of its own in r', 3.5 < G1[0] / R1[0] < 4.7)
    moon = lambda t: [q(k * 2 * math.pi * (t - 51549.76) / 29.530589) for k in (1, 2) for q in (math.cos, math.sin)]
    def cost(P, w, freq, extra):
        parts = sorted({p[0] for p in P}); y = [p[2] for p in P]
        X = [extra(p[1]) + [1.0 if p[0] == k else 0.0 for k in parts] + (waves(p[1], 1 / freq)[:2] if freq else []) for p in P]; q = lsq(X, y, w)
        return sum(u * (v - sum(a * b for a, b in zip(q, r))) ** 2 for r, v, u in zip(X, y, w))
    P = S['1012210992942502144']['g']; w = weights(P); own, lunar = 24 / 40.44496, 1 - 1 / 29.530589
    s = [1 - cost(P, w, q, e) / cost(P, w, None, e) for e in (lambda t: [], moon) for q in (own, lunar)]
    print('J0906+4702 in g, share of the scatter at 40.4 h and at the lunar day (24.84 h): %.3f, %.3f; with the age of the Moon fitted too: %.3f, %.3f' % tuple(s))
    check('J0906+4702 in g: the 24.8 h wave is moonlight', s[1] > s[0] and s[2] > 1.5 * s[3])
    PS1 = {'LP 217-47': (17.763, 16.870), 'SDSS J1300+3931': (20.541, 19.287), 'SDSS J0906+4702': (20.334, 19.031), 'Gaia J0351+1937': (19.487, 18.491), 'SDSS J0832-0408': (18.929, 18.263), 'Gaia J0703+0102': (19.120, 18.073), 'SDSS J1835+6429': (17.654, 17.168)}
    ab = lambda l, t: 2.5 * math.log10(l ** 3 * (math.exp(1.4387769e7 / (l * t)) - 1))
    lost = {k: 1 - 10 ** (-.4 * (g - i - ab(481, T[k]) + ab(752, T[k]))) for k, (g, i) in PS1.items()}
    part = {o['star']: f(o['swing_g']) * (1 / lost[o['star']] - 1) for o in seven}
    print('g light missing on average against a black body (Pan-STARRS g, i): ' + ', '.join('%s %.0f %%' % (k, 100 * v) for k, v in lost.items()) + '; it must vary by %.0f to %.0f %% of itself' % (min(part.values()), max(part.values())))
    check('15 to 50 % of the g light missing, varying by a fifth or less', .14 < min(lost.values()) and max(lost.values()) < .53 and max(part.values()) < 21)
    o = next(o for o in seven if o['star'] == 'SDSS J0832-0408'); pub = {b: 100 * math.tanh(.2 * math.log(10) * m) for b, m in (('g', .130), ('r', .069))}   # full range in magnitudes to half swing in percent
    print('J0832-0408 against Myung 2026 (0.130 mag in g, 0.069 in r): half swings %.1f and %.1f %%, here %s and %s' % (pub['g'], pub['r'], o['swing_g'], o['swing_r']))
    check('J0832-0408: both swings within 1.5 sigma of the published ones', all(abs(f(o['swing_' + b]) - pub[b]) < 1.5 * f(o['error_' + b]) for b in 'gr'))
    A = rd('sample.csv'); F = [r for r in A if r['log10_chance'] and f(r['log10_chance']) < -5]
    C = [r for r in F if f(r['period_days']) < 10 and f(r['dec']) > -30 and f(r['bp_rp']) > .3 and r['gaia_class'] != 'CV']
    print('Sample: %d carbon white dwarfs with a Gaia DR4 row, %d with a chance probability below 1e-5, %d of these cool, below 10 days and in the ZTF sky, %d looked at in ZTF' % (len(A), len(F), len(C), sum(r['ztf_checked'] == 'yes' for r in C)))
    check('17 selected, 16 looked at', len(C) == 17 and sum(r['ztf_checked'] == 'yes' for r in C) == 16)
    O = [f(r['g_amplitude']) / f(r['r_amplitude']) for r in rd('other_white_dwarfs.csv')]
    low = min(f(o['g_over_r']) for o in seven); print('Other periodic white dwarfs: %d, median g/r %.2f, %d of them at 1.7 or more; lowest of the seven %.2f' % (len(O), med(O), sum(x >= 1.7 for x in O), low))
    check('all seven at 1.7 or more', low >= 1.7)
    X = [o for o in out if o['g_over_r'] and f(o['g_over_r']) >= 1.7]; check('of the 16 looked at, %d at 1.7 or more: %s' % (len(X), ', '.join(o['star'] for o in X)), len(X) == 9)
    for r in rd('blind_search.csv'):
        P = S[r['gaia_id']].get(r['band'])
        if r['share_at_period'] and P: s = single(P, weights(P), f(r['frequency_checked'])); check('%s %s: share of the scatter %.3f, table %s' % (r['star'], r['band'], s[2], r['share_at_period']), abs(s[2] - f(r['share_at_period'])) < .03)
    print('\nALL CHECKS PASS' if not fails else '\nFAILED: %s' % fails); return bool(fails)

if __name__ == '__main__': sys.exit(main())
