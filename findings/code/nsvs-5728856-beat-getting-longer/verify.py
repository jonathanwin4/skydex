"""Recomputes the numbers of the entry from the tables in this folder and compares each with the text (standard library only, under a minute).
Exit code 1 if a quoted number is missing from the text or does not agree with the data."""
import csv, math, os, sys
H = os.path.dirname(os.path.abspath(__file__)); rd = lambda n: list(csv.DictReader(open(os.path.join(H, n), encoding='utf-8'))); med = lambda x: sorted(x)[len(x) // 2]; pi2 = 2 * math.pi
T0, Y = 48000., 3.15576e7; wrap = lambda x: (x + .5) % 1 - .5; yr = lambda t: 2000 + (t - 51544.5) / 365.25
def solve(X, y, w):   # weighted least squares: solution, inverse matrix, chi2
    n = len(X[0]); M = [[0.] * (2 * n + 1) for _ in range(n)]
    for r, v, k in zip(X, y, w):
        for i in range(n):
            if r[i]:
                a = r[i] * k
                for j in range(n): M[i][j] += a * r[j]
                M[i][2 * n] += a * v
    for i in range(n): M[i][n + i] = 1.
    for i in range(n):
        p = max(range(i, n), key=lambda k: abs(M[k][i])); M[i], M[p] = M[p], M[i]; q = M[i][i]; M[i] = [a / q for a in M[i]]
        for k in range(n):
            if k != i and M[k][i]: f = M[k][i]; M[k] = [a - f * b for a, b in zip(M[k], M[i])]
    c = [M[i][2 * n] for i in range(n)]; return c, [m[n:2 * n] for m in M], sum(k * (v - sum(a * b for a, b in zip(r, c))) ** 2 for r, v, k in zip(X, y, w))
h = rd('harvard.csv')
for r in h: r['t'], r['y'], r['m'], r['w'] = float(r['bjd']), float(r['year']), float(r['dmag']), 1 / float(r['err']) ** 2
def pick(a, b): d = [r for r in h if a <= r['y'] < b]; c = {}; [c.__setitem__(r['series'], c.get(r['series'], 0) + 1) for r in d]; return [r for r in d if c[r['series']] >= 6]
def pl(d, phase):     # a level for every plate series and one sine wave: swing, brightest moment, its error, chi2
    G = sorted({r['series'] for r in d}); X = []
    for r in d: p = pi2 * (phase(r['t']) % 1); X.append([1. if r['series'] == g else 0. for g in G] + [math.cos(p), math.sin(p)])
    w = [r['w'] for r in d]; c, _, q = solve(X, [r['m'] for r in d], w); a, b = c[-2:]; A = math.hypot(a, b); e = math.sqrt(2 / sum(w)) * max(1, math.sqrt(q / (len(d) - len(X[0])))); return 2 * A, math.atan2(-b, -a) / pi2, e / A / pi2, q
def sector(d, P, col, nh):
    t = [r['t'] for r in d]; y = [float(r[col]) for r in d]; cut = [0] + [i for i in range(1, len(t)) if t[i] - t[i - 1] > .5] + [len(t)]; S = [(a, b) for a, b in zip(cut, cut[1:]) if b - a >= 30]; ok = [i for a, b in S for i in range(a, b)]; t0 = sum(t[i] for i in ok) / len(ok); X = {}
    for j, (a, b) in enumerate(S):
        c = sum(t[a:b]) / (b - a)
        for i in range(a, b): v = [0.] * (2 * len(S)); v[2 * j] = 1.; v[2 * j + 1] = (t[i] - c) / 10; X[i] = v + [f(pi2 * k * (t[i] - t0) / P) for k in range(1, nh + 1) for f in (math.cos, math.sin)]
    keep = ok
    for _ in range(3): c = solve([X[i] for i in keep], [y[i] for i in keep], [1.] * len(keep))[0]; r = {i: y[i] - sum(a * b for a, b in zip(X[i], c)) for i in ok}; s = 4 * 1.4826 * med([abs(r[i]) for i in keep]); keep = [i for i in ok if abs(r[i]) < s]
    a, b = c[2 * len(S):2 * len(S) + 2]; return 2 * math.hypot(a, b), t0 + P * (math.atan2(-b, -a) / pi2 % 1)
# TESS, sector by sector
Z = {}
for name, table in (('star', 'tess.csv'), ('v402cyg', 'tess_v402cyg.csv')):
    for r in rd(table): r['t'] = float(r['bjd']); Z.setdefault((name, int(r['sector'])), []).append(r)
SEC = sorted({k[1] for k in Z}); TT, SW, VV = [], [], []
for q in SEC: a = [sector(Z['star', q], 2.51664, c, 3) for c in ('dmag_r15', 'dmag_r20', 'dmag_r25')]; TT.append(a[1][1]); SW.append(sum(z[0] for z in a) / 3); VV.append(sector(Z['v402cyg', q], 4.3649, 'dmag_r20', 8)[0])
# the clock: 15 stretches of plates and 7 sectors, parabola with the red-blue delay 0.020 +- 0.015 beats
CUTS = [1932, 1934, 1936, 1938, 1940, 1943, 1945, 1946, 1948, 1952, 1956, 1970, 1976, 1981, 1985, 1990]; P0, D = 2.51547, 1.0e-7
def beats(t, P=None, G=None): P, G = P or P0, D if G is None else G; return (t - T0) / P - .5 * G * (t - T0) ** 2 / P ** 2
def parab(L, plates_only=False):
    X, y, w = [], [], []
    for t, l, e, red in L:
        if plates_only and red: continue
        x = (t - T0) / 1e4; X.append([1., x, x * x] + ([] if plates_only else [float(red)])); y.append(l); w.append(1 / e ** 2)
    if not plates_only: X.append([0, 0, 0, 1.]); y.append(.020); w.append(1 / .015 ** 2)
    c, C, q = solve(X, y, w); return c, C, q, len(y) - len(c)
for _ in range(3):
    L = []
    for a, b in zip(CUTS, CUTS[1:]): d = pick(a, b); z = pl(d, beats); L.append([sum(r['t'] for r in d) / len(d), z[1], math.hypot(z[2], .01), 0])
    c0 = math.atan2(sum(math.sin(pi2 * l) / e ** 2 for _, l, e, _ in L), sum(math.cos(pi2 * l) / e ** 2 for _, l, e, _ in L)) / pi2; L = [[t, wrap(l - c0), e, 0] for t, l, e, _ in L] + [[t, wrap(beats(t) - c0), .004, 1] for t in TT]
    c, C, chi, dof = parab(L); U = (P0, D); P1 = 1 / (1 / P0 - c[1] / 1e4); D = 2 * P1 ** 2 * (D / 2 / P0 ** 2 + c[2] / 1e8); P0 = P1
P0, D = U; at = lambda t: P0 + D * (t - T0); t35, t22 = 27799.5, 59580.; rate, erate = D * Y, 2 * math.sqrt(C[2][2]) / 1e8 * P0 ** 2 * Y; n15 = L[:15]
cp, Cp, chp, dp = parab(L, True); prate, eprate = (D + 2 * cp[2] / 1e8 * P0 ** 2) * Y, 2 * math.sqrt(Cp[2][2]) / 1e8 * P0 ** 2 * Y; g = [0, 1 / 1e4 * P0 ** 2, 2 * (t22 - T0) / 1e8 * P0 ** 2]; pred = at(t22) + sum(a * b for a, b in zip(g, cp)); epred = math.sqrt(sum(g[i] * g[j] * Cp[i][j] for i in range(3) for j in range(3)))
# other counts of beats: every length and growth, the 22 timings
best = {}; steady = 1e9
F = [(t - T0, (l - beats(t)) if not red else 0., e, red) for t, l, e, red in L]   # plates: count minus phase
Nk = lambda P, G: beats(TT[3], P, G) - beats(T0 - 15000., P, G); N0 = Nk(P0, D)
for i in range(-34, 95):
    G = i * 3.15e-9; base = [.5 * G * x * x for x, *_ in F]
    for j in range(425):
        P = 2.5138 + 8e-6 * j; r = [x / P - b / P / P + o for (x, o, e, red), b in zip(F, base)]; sc = sum(math.sin(pi2 * v) / e ** 2 for v, (_, _, e, red) in zip(r[:15], F)); cc = sum(math.cos(pi2 * v) / e ** 2 for v, (_, _, e, red) in zip(r[:15], F)); o = math.atan2(sc, cc) / pi2; q = sum(min(abs(wrap(v - o)) / e, 8) ** 2 for v, (_, _, e, _) in zip(r[:15], F))
        if q > 700: continue
        ts = [wrap(v - o - .02) for v in r[15:]]; m = math.atan2(sum(math.sin(pi2 * v) for v in ts), sum(math.cos(pi2 * v) for v in ts)) / pi2; q += (m / .025) ** 2 + sum((wrap(v - m) / .006) ** 2 for v in ts); k = round(Nk(P, G) - N0)
        if q < best.get(k, 1e9): best[k] = q
        if i == 0 and q < steady: steady = q
other = min(v for k, v in best.items() if k)
# each stretch by itself
def free(a, b, p0):
    d = pick(a, b); q = [(pl(d, lambda t, p=p0 + k * 4e-5: (t - T0) / p)[3], p0 + k * 4e-5) for k in range(-12, 13)]; m = min(q); u = [p for c, p in q if c < m[0] * (1 + 1 / len(d))]; return m[1], (max(u) - min(u)) / 2
B = [free(*z) for z in ((1932, 1943, 2.5136), (1943, 1956, 2.5140), (1956, 1990, 2.5149))]; W = [pl(pick(a, b), beats)[0] for a, b in ((1932, 1943), (1943, 1956), (1956, 1990), (1932, 1990), (1889, 1932))]
n = [round((t - TT[0]) / 2.51664) for t in TT]; m = sum(n) / 7; ct = solve([[1., k - m] for k in n], TT, [1.] * 7)[0]; c2 = solve([[1., k - m, (k - m) ** 2] for k in n], TT, [1.] * 7); own, eown = 2 * c2[0][2] / 2.51664 * Y, 2 * math.sqrt(c2[1][2][2] * c2[2] / 4) / 2.51664 * Y
ga = {r['quantity']: r for r in rd('gaia_values.csv')}; gv = lambda k, c='gaia_dr4': float(ga[k][c]); off = wrap(beats(gv('brightest moment in G (epoch_g)')) - c0)
sv = {(r['source'], float(r['first']), float(r['last'])): r for r in rd('swings.csv')}; con = [float(r['v402cyg_swing']) for k, r in sv.items() if k[0] == 'Harvard plates, blue light' and k[2] - k[1] < 60]; fac = med(con) / (sum(VV) / 7); now = sum(SW) / 7 * fac
a1 = gv('orbital velocity swing K') * gv('orbital period (velocities)') * 86400 * math.sqrt(1 - gv('eccentricity (velocities)') ** 2) / pi2 / 299792.458 / 60; kms = 299792.458 * D / P0 * 365.25; lp = math.log10(P0 + D * (t22 - T0)); first = 10 ** (-7.57 + 2.15 * lp) * Y; later = 10 ** (-9.92 + 2.79 * lp) * Y
off3 = wrap(beats(gv('brightest moment in G (epoch_g)', 'gaia_dr3')) - c0); early = pl(pick(1926, 1932), beats); late = wrap(early[1] - c0); gt = (ct[1] - gv('beat (p1_o)')) * 86400 / ((sum(TT) / 7 - gv('mean time of the G data')) / 365.25); egt = gv('beat (p1_o)', 'gaia_dr4_err') * 86400 / ((sum(TT) / 7 - gv('mean time of the G data')) / 365.25)
c3, C3, q3 = solve([[1., (t - T0) / 1e4, ((t - T0) / 1e4) ** 2, ((t - T0) / 1e4) ** 3, float(red)] for t, _, _, red in L] + [[0, 0, 0, 0, 1.]], [l for _, l, _, _ in L] + [.020], [1 / e ** 2 for _, _, e, _ in L] + [1 / .015 ** 2]); K3, eK3 = [6 * z / 1e12 * P0 ** 2 * Y * 36525 for z in (c3[3], math.sqrt(C3[3][3]))]   # growth that itself changes: seconds a year per century
E = os.path.join(H, '..', '..', os.path.basename(H) + '.md'); text = ' '.join(open(E, encoding='utf-8').read().split()) if os.path.exists(E) else None; bad = 0
def quote(words, *checks):   # words must stand in the text; every number in checks = (quoted, computed, tolerance)
    global bad; here = text is None or words in text; ok = here and all(abs(a - b) <= t for a, b, t in checks); bad += not ok
    print('%-8s %-95s %s' % ('ok' if ok else 'FAILS' if here else 'NOT IN TEXT', words[:95], '; '.join('%g against %.5g' % (a, b) for a, b, _ in checks)))
longer = D * (t22 - t35) * 1440
quote("it is 4.6 minutes longer than in 1935", (4.6, longer, .05)); quote("has grown 4.6 minutes longer since 1935", (4.6, longer, .05)); quote("now lasts 4.6 minutes longer than in 1935", (4.6, longer, .05)); quote("2.51664 days: 4.6 minutes longer than in 1935", (2.51664, ct[1], 1e-5), (4.6, longer, .05))
quote("grows by 2.9 ± 0.2 seconds a year", (2.9, prate, .1), (.2, eprate, .07)); quote("One steady growth of 3.18 ± 0.03 seconds a year", (3.18, rate, .015), (.03, erate, .01)); quote("one steady growth of 3.18 seconds a year", (3.18, rate, .015)); quote('value: "3.18 ± 0.03 seconds a year"', (3.18, rate, .015)); quote("Harvard plates alone: 2.9 ± 0.2", (2.9, prate, .1))
quote('value: "2.51343 days"', (2.51343, at(t35), 1.5e-5)); quote('value: "2.51664 ± 0.00001 days"', (2.51664, ct[1], 1e-5)); quote("Gaia DR4 lists 2.51647 for 2014-2020", (2.51647, gv('beat (p1_o)'), 1e-5)); quote('value: "22 days"', (22, .5 * D * (60600 - t35) ** 2 / at(t35), .6)); quote('value: "0.19 mag on the plates, about 0.11 now"', (.19, W[3], .005), (.11, now, .012))
quote("The 22 timings: 15 stretches of plates, seven TESS sectors", (22, len(L), 0), (15, len(n15), 0)); quote("The star on 2,241 Harvard plates, 1889 to 1989", (2241, len(h), 0), (1889, int(h[0]['y']), 0), (1989, int(h[-1]['y']), 0)); quote("V402 Cygni on 3,609 Harvard plates", (3609, len(rd('harvard_v402cyg.csv')), 0))
quote("2.51657 and 2.51647 d; DR4 also lists a 357-day orbit", (2.51657, gv('beat (p1_o)', 'gaia_dr3'), 1e-5), (2.51647, gv('beat (p1_o)'), 1e-5), (357, gv('orbital period (velocities)'), .5))
quote("on 1,566 Harvard plates, nearly all blue (DASCH)", (1566, len(pick(1932, 1990.5)), 0), (54, sum(r['series'] in ('dnr', 'dny') for r in pick(1932, 1990.5)), 0)); quote("V402 Cygni, a steady Cepheid 2.6 degrees away", (2.6, math.hypot((305.196211 - 302.2823) * math.cos(math.radians(37.72)), 38.285191 - 37.152), .05))
quote("| 1932-1943 | Harvard | 2.51360 ± 0.00008 | 0.17 ± 0.02, blue |", (2.5136, B[0][0], 6e-5), (8e-5, B[0][1], 4e-5), (.17, W[0], .008)); quote("| 1943-1956 | Harvard | 2.51398 ± 0.00008 | 0.21 ± 0.01, blue |", (2.51398, B[1][0], 6e-5), (8e-5, B[1][1], 4e-5), (.21, W[1], .008)); quote("| 1956-1990 | Harvard | 2.51488 ± 0.00002 | 0.19 ± 0.02, blue |", (2.51488, B[2][0], 3e-5), (.19, W[2], .008))
quote("| 2014-2020 | Gaia DR4, its table | 2.51647 ± 0.00003 | 0.081 blue, 0.056 red |", (2.51647, gv('beat (p1_o)'), 1e-5), (3e-5, gv('beat (p1_o)', 'gaia_dr4_err'), 6e-6), (.081, gv('swing in BP (blue)'), .0005), (.056, gv('swing in RP (red)'), .0006)); quote("| 2019-2024 | TESS | 2.51664 ± 0.00001 | 0.055 to 0.048, red |", (2.51664, ct[1], 1e-5), (.055, max(SW), .0006), (.048, min(SW), .0006))
quote("2.9 ± 0.2 seconds a year, which predicts a beat of 2.5164 ± 0.0001 days for 2022", (2.9, prate, .1), (2.5164, pred, 5e-5), (1e-4, epred, 3e-5)); quote("by themselves (1.6 ± 0.7 seconds a year)", (1.6, own, .15), (.7, eown, .15)); quote("With 3.18 ± 0.03 seconds a year, all 22 timings agree (chi-square 23 for 19 degrees of freedom)", (3.18, rate, .015), (23, chi, 1), (19, dof, 0))
quote("Any other count of beats is worse by more than 200, and so is any steady beat.", (200, min(other - chi, 200), 0), (200, min(steady - chi, 200), 0)); quote("fall on the curve to 0.03 beats", (.03, max(abs(off), abs(off3)), .005)); quote("A changing growth fits no better.", (0, K3, eK3), (0, chi - q3, 2)); quote("from Gaia's beat to TESS's it is 3.1 ± 0.5", (3.1, gt, .06), (.5, egt, .06)); quote("TESS independently measures 2.51664. Its five years", (2.51664, ct[1], 1e-5)); quote("Gaia DR4 lists a 357-day orbit, but", (357, gv('orbital period (velocities)'), .5)); quote("the star is 22 days behind a clock", (22, .5 * D * (60600 - t35) ** 2 / at(t35), .6))
quote("it fell by 12% from 2019 to 2022-2024, while V402 Cygni held steady to 1%", (12, 100 * (1 - sum(SW[3:]) / 4 / (sum(SW[:2]) / 2)), .6), (1, max(1, 100 * abs(sum(VV[3:]) / 4 / (sum(VV[:2]) / 2) - 1)), 0)); quote("it is now about 0.11 mag, against 0.19 on the plates", (.11, now, .012), (.19, W[3], .005))
quote("gain 3 to 12 seconds a year on the first trip, but less than 0.1 on a later one", (3, first / 10 ** .3, .3), (12, first * 10 ** .3, .5), (.1, max(.1, later * 10 ** .2), 0)); quote("shifts the beats by less than five minutes", (5, max(5, a1), 0)); quote("speed the star up by 4 km/s every year", (4, kms, .5)); quote("those of 1926-1932 follow the same clock with a swing of 0.14 ± 0.03 mag", (.14, early[0], .006), (.03, 2 * math.sqrt(2 / sum(r['w'] for r in pick(1926, 1932))), .005), (0, late, .03)); quote("0.19 on the plates since 1932", (.19, W[3], .005)); quote("Our conversion from red to blue light is good to about 20%", (20, 100 * (max(con) - min(con)) / 2 / med(con), 5))
print('chi-square: best %.1f, next count of beats %.0f more, steady beat %.0f more' % (chi, other - chi, steady - chi)); print('blue-to-TESS factor %.2f from V402 Cygni; plates before 1932 on the clock: swing %.3f mag' % (fac, W[4])); print('ALL QUOTED NUMBERS AGREE' if not bad else '%d QUOTES FAIL' % bad); sys.exit(bool(bad))
