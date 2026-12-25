"""Recomputes the quoted numbers from the tables in this folder. Python standard library only, under a minute.
python3 verify.py            prints every number and compares it with swings.csv
python3 verify.py --write    writes swings.csv and pulses_tess.csv anew"""
import csv, math, os, random, sys
from operator import mul
HERE = os.path.dirname(os.path.abspath(__file__))
SLOW, FAST = 0.44578, 0.329807                      # days
SLOW_WINDOW, FAST_WINDOW = (0.4398, 0.4467), (0.32975, 0.32986)
year = lambda t: 2000 + (t - 51544.5) / 365.25
dot = lambda a, b: sum(map(mul, a, b))

def table(name):
    with open(os.path.join(HERE, name)) as f:
        return [{k: (v if k in ('series', 'star') else float(v)) for k, v in r.items()} for r in csv.DictReader(f)]

def median(x):
    x = sorted(x); n = len(x); return x[n // 2] if n % 2 else (x[n // 2 - 1] + x[n // 2]) / 2

def pct(x, q):
    x = sorted(x); p = (len(x) - 1) * q / 100; i = int(p); return x[i] + (x[min(i + 1, len(x) - 1)] - x[i]) * (p - i)

def solve(A, b):
    n = len(b); M = [list(A[i]) + [b[i]] for i in range(n)]
    for i in range(n):
        p = max(range(i, n), key=lambda r: abs(M[r][i])); M[i], M[p] = M[p], M[i]
        if abs(M[i][i]) < 1e-12: M[i][i] += 1e-9
        for r in range(i + 1, n):
            f = M[r][i] / M[i][i]
            if f: M[r] = [a - f * c for a, c in zip(M[r], M[i])]
    x = [0.0] * n
    for i in reversed(range(n)): x[i] = (M[i][n] - dot(M[i][i + 1:n], x[i + 1:])) / M[i][i]
    return x

def waves(t, terms):
    """columns: constant, then cos and sin of every harmonic; terms = [(frequency, harmonics), ...]"""
    X = [[1.0] * len(t)]
    for f, h in terms:
        for k in range(1, h + 1):
            a = [2 * math.pi * k * f * x for x in t]; X += [list(map(math.cos, a)), list(map(math.sin, a))]
    return X

def lsq(X, y, w):
    WX = [list(map(mul, c, w)) for c in X]; A = [[dot(a, c) for c in X] for a in WX]; return solve(A, [dot(a, y) for a in WX])

def model(X, c): return [dot(c, r) for r in zip(*X)]

def search(t, y, w, F, base):
    """share of the weighted scatter one more sine removes, for each frequency, beside the base columns"""
    P = projector(t, w, F, base); return power(P, y, w, base)

def projector(t, w, F, base):
    s = [math.sqrt(x) for x in w]; Q = []
    for c in base:
        v = list(map(mul, c, s))
        for q in Q: d = dot(v, q); v = [a - d * b for a, b in zip(v, q)]
        n = math.sqrt(dot(v, v)); Q.append([a / n for a in v])
    out = []
    for f in F:
        a = [2 * math.pi * f * x for x in t]; pair = []
        for g in (math.cos, math.sin):
            v = list(map(mul, map(g, a), s))
            for q in Q + pair: d = dot(v, q); v = [x - d * b for x, b in zip(v, q)]
            n = math.sqrt(dot(v, v)); pair.append([x / n for x in v] if n > 1e-6 else [0.0] * len(v))
        out.append(pair)
    return out, Q, s

def power(P, y, w, base=None):
    pr, Q, s = P; z = list(map(mul, y, s))
    for q in Q: d = dot(z, q); z = [a - d * b for a, b in zip(z, q)]
    v = dot(z, z); return [(dot(a, z) ** 2 + dot(b, z) ** 2) / v for a, b in pr]

def blind(t, y, w, f1, f2, top=1, apart=None):
    """weighted period search with a free mean over a wide range; returns [(period, share), ...]"""
    T = max(t) - min(t); df = 0.15 / T; n = int((f2 - f1) / df); W = sum(w); m = dot(w, y) / W; y = [a - m for a in y]; w = [a / W for a in w]; v = sum(a * b * b for a, b in zip(w, y))
    C, Y, D = [0j] * n, [0j] * n, [0j] * n
    for x, a, b in zip(t, y, w):
        z = b * complex(math.cos(2 * math.pi * f1 * x), math.sin(2 * math.pi * f1 * x)); q = complex(math.cos(2 * math.pi * df * x), math.sin(2 * math.pi * df * x)); u = z * z / b; qq = q * q
        for i in range(n): C[i] += z; Y[i] += a * z; D[i] += u; z *= q; u *= qq
    p = []
    for c, h, d in zip(C, Y, D):
        cc = (1 + d.real) / 2 - c.real ** 2; ss = (1 - d.real) / 2 - c.imag ** 2; cs = d.imag / 2 - c.real * c.imag; k = cc * ss - cs * cs
        p.append((h.real ** 2 * ss + h.imag ** 2 * cc - 2 * h.real * h.imag * cs) / k / v if k > 1e-9 else 0)
    o = []
    for i in sorted(range(n), key=lambda i: -p[i])[:4000]:
        if all(abs(f1 + i * df - 1 / P) > (apart or 1.5 / T) for P, _ in o): o.append((1 / (f1 + i * df), p[i]))
        if len(o) == top: break
    return o

def season(name, a, b, floor, prefix='', least=1):
    R = [r for r in table(name) if a <= year(r['time']) < b and r['series'].startswith(prefix)]; G = {}
    for r in R: G.setdefault(r['series'], []).append(r['mag'])
    M = {k: median(v) for k, v in G.items() if len(v) >= least}; R = [r for r in R if r['series'] in M and abs(r['mag'] - M[r['series']]) < 1.3]
    t = [r['time'] for r in R]; c = sum(t) / len(t)
    return [x - c for x in t], [r['mag'] - M[r['series']] for r in R], [1 / (r['err'] ** 2 + floor ** 2) for r in R], c

def grid(window, T, step): a, b = 1 / window[1], 1 / window[0]; d = min(step / T, .002); return [a + i * d for i in range(int((b - a) / d) + 1)]

def measure(name, a, b, floor, h0, h1, prefix='', least=1, sims=100, seed=1):
    """both beats fitted together: strongest wave in the slow window, fast beat at its period; errors from redrawn nights;
    noise = 95 % level for a star with only the other beat, on the same dates, with the leftovers shuffled"""
    t, y, w, c0 = season(name, a, b, floor, prefix, least); T = max(t) - min(t); S = grid(SLOW_WINDOW, T, .2); FF = grid(FAST_WINDOW, T, .2) if T > 1200 else [1 / FAST]; f1 = 1 / FAST
    for _ in range(4):
        for _ in range(3 if len(FF) > 1 else 1):
            p = search(t, y, w, S, waves(t, [(f1, h1)])); f0 = S[p.index(max(p))]
            if len(FF) > 1: p = search(t, y, w, FF, waves(t, [(f0, h0)])); f1 = FF[p.index(max(p))]
        X = waves(t, [(f0, h0), (f1, h1)]); c = lsq(X, y, w); r = [p - q for p, q in zip(y, model(X, c))]; lim = 4.5 * 1.4826 * median([abs(x) for x in r]); k = [i for i, x in enumerate(r) if abs(x) < lim]
        if len(k) == len(t): break
        t, y, w = [t[i] for i in k], [y[i] for i in k], [w[i] for i in k]
    X = waves(t, [(f0, h0), (f1, h1)]); c = lsq(X, y, w); fit = model(X, c); r = [p - q for p, q in zip(y, fit)]; j = 1 + 2 * h0
    amp = lambda c: (2 * math.hypot(c[1], c[2]), 2 * math.hypot(c[j], c[j + 1])); A = amp(c); rng = random.Random(seed)
    N = {}
    for i, x in enumerate(t): N.setdefault(math.floor(x + c0), []).append(i)
    N = list(N.values()); n = len(c); Y = []
    for idx in N: Z = [[q[i] for i in idx] for q in X]; u = [w[i] for i in idx]; q = [y[i] for i in idx]; WZ = [list(map(mul, z, u)) for z in Z]; Y.append(([[dot(p, z) for z in Z] for p in WZ], [dot(p, q) for p in WZ]))
    B = []
    for _ in range(300):
        A_ = [[0.0] * n for _ in range(n)]; b_ = [0.0] * n
        for _ in N:
            m, v = Y[rng.randrange(len(N))]
            for i in range(n): A_[i] = [p + q for p, q in zip(A_[i], m[i])]; b_[i] += v[i]
        B.append(amp(solve(A_, b_)))
    mad = lambda x: 1.4826 * median([abs(q - median(x)) for q in x]); E = mad([p for p, _ in B]), mad([q for _, q in B]); ratio = [p / max(q, 1e-6) for p, q in B]
    # one-beat stars on the same dates
    means = [sum(r[i] for i in idx) / len(idx) for idx in N]
    def shuffled():
        if len(N) > .7 * len(t): z = r[:]; rng.shuffle(z); return z
        q = means[:]; rng.shuffle(q); z = [0.0] * len(t)
        for idx, m0, m1 in zip(N, means, q):
            d = [r[i] - m0 for i in idx]; rng.shuffle(d)
            for i, x in zip(idx, d): z[i] = m1 + x
        return z
    slow_part = model(X[1:j], c[1:j]); fast_part = model(X[j:], c[j:]); base = waves(t, [(f1, h1)]); P = projector(t, w, S, base); ns = []; nf = []
    for _ in range(sims):
        z = [p + q for p, q in zip(fast_part, shuffled())]; p = power(P, z, w); f = S[p.index(max(p))]; ns.append(amp(lsq(waves(t, [(f, h0), (f1, h1)]), z, w))[0])
        z = [p + q for p, q in zip(slow_part, shuffled())]; nf.append(amp(lsq(X, z, w))[1])
    return dict(year=round(c0 and year(c0), 1), points=len(t), nights=len(N), slow_period=round(1 / f0, 5), slow=round(A[0], 3), slow_err=round(E[0], 3), slow_noise95=round(pct(ns, 95), 3), fast=round(A[1], 3), fast_err=round(E[1], 3), fast_noise95=round(pct(nf, 95), 3), ratio=round(A[0] / A[1], 2), ratio_low=round(pct(ratio, 2.5), 2), ratio_high=round(pct(ratio, 97.5), 2))

ROWS = [('Harvard plates', 'blue', '1925-1935', 'harvard.csv', 1925, 1935, .15, 2, 1, '', 5), ('Harvard plates', 'blue', '1935-1942', 'harvard.csv', 1935, 1942, .15, 2, 1, '', 5), ('Harvard plates', 'blue', '1942-1955', 'harvard.csv', 1942, 1955, .15, 2, 1, '', 5), ('Harvard plates', 'blue', '1925-1955', 'harvard.csv', 1925, 1955, .15, 2, 1, '', 5),
        ('ASAS-3', 'V', '2003-2009', 'asas3.csv', 2000, 2010, .05, 1, 1, '', 1),
        ('Catalina', 'V', '2005-2006', 'catalina.csv', 2005, 2006.6, .03, 1, 1, '', 1), ('Catalina', 'V', '2007-2008', 'catalina.csv', 2006.6, 2008.7, .03, 1, 1, '', 1), ('Catalina', 'V', '2009-2011', 'catalina.csv', 2009.7, 2012, .03, 1, 2, '', 1), ('Catalina', 'V', '2012-2013', 'catalina.csv', 2012, 2014, .03, 1, 2, '', 1), ('Catalina', 'V', '2014-2016', 'catalina.csv', 2014, 2018, .03, 1, 2, '', 1),
        ('PTF', 'red', '2010', 'ptf.csv', 2009.9, 2010.8, .02, 1, 2, 'R', 1), ('PTF', 'red', '2011', 'ptf.csv', 2010.9, 2011.7, .02, 1, 2, 'R', 1), ('PTF', 'green', '2011', 'ptf.csv', 2010.9, 2011.7, .02, 1, 2, 'g', 1), ('PTF', 'red', '2012', 'ptf.csv', 2011.9, 2012.8, .02, 1, 2, 'R', 1), ('PTF', 'red', '2013-2015', 'ptf.csv', 2012.9, 2015.5, .02, 1, 2, 'R', 1),
        ('Gaia', 'G', '2014-2017', 'gaia_dr4.csv', 2014, 2017.5, .01, 1, 2, 'G', 1), ('ZTF', 'red', '2018-2024', 'ztf.csv', 2018, 2027, .02, 1, 2, 'zr', 1)]

def tess():
    out = []; R = table('tess.csv')
    for s in (23, 46, 91):
        q = [r for r in R if r['sector'] == s]; t = [r['time'] for r in q]; c0 = sum(t) / len(t); t = [x - c0 for x in t]; y = [r['flux'] for r in q]; seg = [r['segment'] for r in q]; D = []
        for g in sorted(set(seg)):
            u = [x for x, k in zip(t, seg) if k == g]; m = sum(u) / len(u); L = max(u) - min(u) or 1
            D += [[(((x - m) / L) ** e if k == g else 0.0) for x, k in zip(t, seg)] for e in range(4)]
        w = [1.0] * len(t); base = D + waves(t, [(1 / FAST, 5)])[1:]
        for _ in range(3):
            c = lsq(base, y, w); r = [a - b for a, b in zip(y, model(base, c))]; lim = 5 * 1.4826 * median([abs(x) for x in r]); k = [i for i, x in enumerate(r) if abs(x) < lim]; t, y, w = [t[i] for i in k], [y[i] for i in k], [w[i] for i in k]; base = [[q[i] for i in k] for q in base]
        A1 = 2 * math.hypot(c[len(D)], c[len(D) + 1]); F = [1.8 + .008 * i for i in range(119)]; p = search(t, y, w, F, base); f = F[p.index(max(p))]; F2 = [f - .012 + .002 * i for i in range(13)]; p = search(t, y, w, F2, base); f = F2[p.index(max(p))]
        X = base + waves(t, [(f, 1)])[1:]; c = lsq(X, y, w); A0 = 2 * math.hypot(*c[-2:]); r = [a - b for a, b in zip(y, model(X, c))]
        # error: leftovers moved in 2-day blocks
        rng = random.Random(3); B = {}; amp = []; per = []; P = projector(t, w, F2, base); fit = model(X, c)
        for i, x in enumerate(t): B.setdefault(math.floor(x / 2), []).append(r[i])
        for _ in range(60):
            b = list(B.values()); rng.shuffle(b); z = [a + e for a, e in zip(fit, [e for q in b for e in q])]; p = power(P, z, w); i = p.index(max(p)); v = 0
            zz = list(map(mul, z, P[2]))
            for q in P[1]: d = dot(zz, q); zz = [a - d * e for a, e in zip(zz, q)]
            amp.append(2 * math.sqrt((dot(P[0][i][0], zz) ** 2 + dot(P[0][i][1], zz) ** 2) * 2 / len(t))); per.append(1 / F2[i])
        sd = lambda x: math.sqrt(sum((q - sum(x) / len(x)) ** 2 for q in x) / len(x))
        # sum wave: strongest leftover between 5.0 and 5.6 per day once both beats are out
        G = [5.0 + .003 * i for i in range(201)]; p = search(t, y, w, G, X); g = G[p.index(max(p))]; XX = X + waves(t, [(g, 1)])[1:]; cc = lsq(XX, y, w)
        out.append(dict(sector=s, year=round(year(c0), 2), slow_period=round(1 / f, 4), period_err=round(sd(per), 4), fast_swing=round(1.0857 * A1, 3), slow_swing=round(1.0857 * A0, 4), ratio=round(A0 / A1, 3), ratio_err=round(sd(amp) / A1, 3), sum_expected=round(f + 1 / FAST, 3), sum_found=round(g, 3), sum_ratio=round(2 * math.hypot(*cc[-2:]) / A1, 3)))
    return out

def hidden(name, a, b, floor, terms, sizes, least):
    """plants a steady fast beat of known size, leftovers swapped night by night; how often does it look as weak as the observed one?"""
    t, y, w, c0 = season(name, a, b, floor, least=least); X = waves(t, terms + [(1 / FAST, 1)]); c = lsq(X, y, w); r = [p - q for p, q in zip(y, model(X, c))]; slow = model(X[:-2], c[:-2]); seen = 2 * math.hypot(*c[-2:]); rng = random.Random(8); N = {}
    for i, x in enumerate(t): N.setdefault(math.floor(x + c0), []).append(i)
    N = list(N.values()); mean = [sum(r[i] for i in q) / len(q) for q in N]; print('  %s %d-%d: observed %.2f mag' % (name, a, b, seen), end='')
    for A in sizes:
        k = 0
        for _ in range(300):
            m = mean[:]; rng.shuffle(m); f = rng.random() * 2 * math.pi; z = [s + A / 2 * math.cos(2 * math.pi * x / FAST + f) for s, x in zip(slow, t)]
            for q, m0, m1 in zip(N, mean, m):
                for i in q: z[i] += r[i] - m0 + m1
            k += 2 * math.hypot(*lsq(X, z, w)[-2:]) <= seen
        print('; a planted %.2f mag beat looks this weak in %.1f %%' % (A, k / 3), end='')
    print()

def main():
    write = '--write' in sys.argv
    print('1. Blind period searches (1.2 to 4.2 per day); share = part of the scatter the wave explains')
    for a, b in ((1925, 1935), (1935, 1942), (1942, 1955)):
        t, y, w, _ = season('harvard.csv', a, b, .15, least=5); print('  Harvard %d-%d: %d plates, strongest %.5f d, share %.2f' % ((a, b, len(t)) + blind(t, y, w, 1.2, 4.2)[0]))
    for n, a, b, fl, pre in (('catalina.csv', 2009.7, 2012, .03, ''), ('catalina.csv', 2012, 2018, .03, ''), ('ptf.csv', 2009.9, 2010.8, .02, 'R'), ('ptf.csv', 2010.9, 2011.7, .02, 'R'), ('ptf.csv', 2011.9, 2012.8, .02, 'R')):
        t, y, w, _ = season(n, a, b, fl, pre); print('  %s %.1f-%.1f: strongest %.5f d, share %.2f' % ((n, a, b) + blind(t, y, w, 1.2, 4.2)[0]), end='')
        if n == 'ptf.csv': X = waves(t, [(1 / FAST, 3)]); r = [p - q for p, q in zip(y, model(X, lsq(X, y, w)))]; lim = 5 * 1.4826 * median([abs(x) for x in r]); k = [i for i, x in enumerate(r) if abs(x) < lim]; print('; fast beat out: strongest %.4f d, share %.2f' % blind([t[i] for i in k], [r[i] for i in k], [w[i] for i in k], 1.2, 4.2)[0], end='')
        print()
    print('2. Plates 1925-1955: side wave of the slow beat'); t, y, w, _ = season('harvard.csv', 1925, 1955, .15, least=5)
    for a, b in ((1925, 1955), (1925, 1940), (1940, 1955)):
        t, y, w, _ = season('harvard.csv', a, b, .15, least=5); T = max(t) - min(t); f0 = 1 / SLOW; F = [f0 + (i - 20) * .05 / T for i in range(41)]; p = search(t, y, w, F, waves(t, [])); f0 = F[p.index(max(p))]
        X = waves(t, [(f0, 3)]); r = [p - q for p, q in zip(y, model(X, lsq(X, y, w)))]; k = [i for i, x in enumerate(r) if abs(x) < .95]; t, r, w = [t[i] for i in k], [r[i] for i in k], [w[i] for i in k]; o = blind(t, r, w, f0 - .12, f0 + .12)[0]; rng = random.Random(4); sh = []
        for _ in range(8): z = r[:]; rng.shuffle(z); sh.append(blind(t, z, w, f0 - .12, f0 + .12)[0][1])
        print('  %d-%d: main %.5f d; leftover wave %.5f d, share %.2f (8 shuffled sets: at most %.2f); cycle %.0f days; next step of the same ladder %.4f d' % (a, b, 1 / f0, o[0], o[1], max(sh), 1 / abs(1 / o[0] - f0), 1 / (2 / o[0] - f0)))
        t, y, w, _ = season('harvard.csv', a, b, .15, least=5); f3 = 2 / o[0] - f0; c = lsq(waves(t, [(f0, 1), (1 / o[0], 1), (f3, 1)]), y, w); print('    fitted together: swings of main, second and next wave %.2f, %.2f, %.2f mag' % tuple(2 * math.hypot(c[i], c[i + 1]) for i in (1, 3, 5)))
    print('3. Whole variation on blue plates, star against four steady neighbours on the same plates (no period used)')
    H, C = table('harvard.csv'), table('harvard_neighbours.csv')
    def spread(a, b, S):
        def dev(R, key):
            G = {}
            for r in R:
                if a <= year(r['time']) < b and r['series'] in S: G.setdefault(key(r), []).append(r['mag'])
            return [x - sum(g) / len(g) for g in G.values() for x in g], len(G)
        d, g = dev(H, lambda r: r['series']); e, h = dev(C, lambda r: (r['star'], r['series'])); rng = random.Random(5); nd, ne = len(d) - g, len(e) - h; d2, e2 = [x * x for x in d], [x * x for x in e]
        sw = lambda v: math.copysign(2 * math.sqrt(2 * abs(v)), v); o = [sw(sum(rng.choices(d2, k=len(d2))) / nd - sum(rng.choices(e2, k=len(e2))) / ne) for _ in range(1000)]
        print('  %d-%d: %d plates, scatter %.2f, neighbours %.2f; extra scatter equals a swing of %.2f mag, 95 %% range %.2f to %.2f' % (a, b, len(d), math.sqrt(sum(d2) / nd), math.sqrt(sum(e2) / ne), sw(sum(d2) / nd - sum(e2) / ne), pct(o, 2.5), pct(o, 97.5)))
    spread(1925, 1955, ('rb', 'rh', 'ac', 'mf', 'am', 'ax', 'i', 'b', 'bm')); spread(1965, 1990, ('dnb', 'dsb'))
    for n in sorted({r['star'] for r in C}):
        R = [r for r in C if r['star'] == n and 1925 <= year(r['time']) < 1955]; G = {}
        for r in R: G.setdefault(r['series'], []).append(r['mag'])
        t = [r['time'] - 29000 for r in R]; y = [r['mag'] - median(G[r['series']]) for r in R]; w = [1 / (r['err'] ** 2 + .15 ** 2) for r in R]; c = lsq(waves(t, [(1 / SLOW, 1), (1 / FAST, 1)]), y, w); print('  neighbour %s, %d plates: swing at the slow period %.2f, at the fast period %.2f mag' % (n, len(t), 2 * math.hypot(c[1], c[2]), 2 * math.hypot(c[3], c[4])))
    t, y, w, _ = season('harvard.csv', 1960, 1990, .15, least=3); T = max(t) - min(t); F = grid(SLOW_WINDOW, T, .3); P = projector(t, w, F, waves(t, [])); rng = random.Random(6)
    def top(z): p = power(P, z, w); m = dot(w, z) / sum(w); return 2 * math.sqrt(2 * max(p) * sum(a * (x - m) ** 2 for a, x in zip(w, z)) / sum(w))
    m0 = top(y); print('  1963-1985, all %d plates: strongest wave in the slow window %.2f mag' % (len(t), m0), end='')
    for A in (.5, .6, .8):
        n = 0
        for _ in range(100): z = y[:]; rng.shuffle(z); f = rng.random() * 6.2832; n += top([a + A / 2 * math.cos(2 * math.pi * x / SLOW + f) for a, x in zip(z, t)]) <= m0
        print('; a planted %.1f mag beat looks this weak in %d %%' % (A, n), end='')
    print()
    print('4. Seven Hamburg plates of 1930-1933 against the slow beat found on the Harvard plates of 1925-1940')
    t, y, w, c0 = season('harvard.csv', 1925, 1940, .15, least=5); X = waves(t, [(1 / SLOW, 2)]); c = lsq(X, y, w); G = [r for r in table('hamburg.csv') if r['start'] > 26000]
    pred = [sum(model(waves([r['start'] + (r['end'] - r['start']) * i / 20 - c0 for i in range(21)], [(1 / SLOW, 2)]), c)) / 21 for r in G]; m = [r['mag'] for r in G]
    def corr(a, b): p, q = sum(a) / len(a), sum(b) / len(b); return sum((x - p) * (z - q) for x, z in zip(a, b)) / math.sqrt(sum((x - p) ** 2 for x in a) * sum((z - q) ** 2 for z in b))
    k0 = corr(m, pred); n = 0
    for _ in range(5000): z = m[:]; rng.shuffle(z); n += corr(z, pred) >= k0
    print('  correlation %.2f, reached by chance in %.1f %% of shuffles' % (k0, n / 50))
    print('5. Could the two slow periods be echoes of each other through the dates?')
    for n, a, b, fl, pre in (('harvard.csv', 1925, 1955, .15, ''), ('catalina.csv', 2005, 2008.7, .03, ''), ('ptf.csv', 2010.9, 2011.7, .02, 'R')):
        t, y, w, _ = season(n, a, b, fl, pre); T = max(t) - min(t); g = 1 / .441286 - 1 / SLOW; W2 = lambda f: math.hypot(sum(math.cos(2 * math.pi * f * x) for x in t), sum(math.sin(2 * math.pi * f * x) for x in t)) ** 2 / len(t) ** 2; o = []
        for P0 in (SLOW, .441286): X = waves(t, [(1 / P0, 1)]); r = [q - v for q, v in zip(y, model(X, lsq(X, y, w)))]; rng.shuffle(r); A = .45 if n[0] == 'h' else .1; o.append(blind(t, [A * math.cos(2 * math.pi * x / P0) + q for x, q in zip(t, r)], w, 2.1, 2.42)[0][0])
        print('  %s: strength of the 44-day gap in the dates %.3f (month %.3f, year %.3f); planted 0.44578 d is found at %.4f, planted 0.4413 d at %.4f' % (n, W2(g), W2(1 / 29.53), W2(1 / 365.25), *o))
    t, y, w, _ = season('catalina.csv', 2005, 2006.6, .03); T = max(t) - min(t); F = [1.15 + i * .15 / T for i in range(int(3.15 * T / .15))]; p = search(t, y, w, F, waves(t, [(1 / FAST, 1)])); g = 1 / .441286; near = lambda f: max(q for q, h in zip(p, F) if abs(h - f) < 1 / T); echo = [g + j * 1.0027379 for j in range(-2, 3)] + [j * 1.0027379 - g for j in range(2, 8)]; k = near(g); o = [near(f) for f in (rng.uniform(1.2, 4.25) for _ in range(1500)) if min(abs(f - e) for e in echo) > .03]
    print('  Catalina 2005-2006, fast beat fitted beside it: share at the period LINEAR lists (0.441286 d) %.2f; %.1f %% of random periods do as well' % (k, 100 * sum(q >= k for q in o) / len(o)))
    N = {}
    for i, x in enumerate(t): N.setdefault(math.floor(x + .5), []).append(i)
    N = list(N.values()); W = [sum(w[i] for i in q) for q in N]; mean = [sum(w[i] * y[i] for i in q) / u for q, u in zip(N, W)]; P = projector(t, w, [g], waves(t, [(1 / FAST, 1)])); k = power(P, y, w)[0]; n = 0
    for _ in range(3000):
        m = mean[:]; rng.shuffle(m); z = y[:]
        for q, m0, m1 in zip(N, mean, m):
            for i in q: z[i] += m1 - m0
        n += power(P, z, w)[0] >= k
    print('  whole nights (%d) swapped at random: a wave this strong at exactly that period in %.2f %% of 3,000 cases' % (len(N), n / 30))
    print('6. Both beats, season by season (swings.csv)'); rows = []
    for tel, light, years, f, a, b, fl, h0, h1, pre, least in ROWS:
        d = dict(telescope=tel, light=light, years=years, **measure(f, a, b, fl, h0, h1, pre, least, 50 if tel[0] == 'H' else 100)); rows.append(d); print('  ' + ' '.join('%s' % v for v in d.values()), flush=True)
    print('7. TESS (pulses_tess.csv)'); T = tess()
    for d in T: print('  ', d)
    print('8. How large could the fast beat have been before it took over?')
    hidden('harvard.csv', 1925, 1955, .15, [(1 / SLOW, 2), (1 / .44348, 1)], (.2, .25, .3), 5); hidden('catalina.csv', 2005, 2006.6, .03, [(1 / .441286, 1)], (.15, .2, .25), 1)
    print('  today in blue light (Gaia BP, 2014-2017): %.2f mag' % measure('gaia_dr4.csv', 2014, 2017.5, .01, 1, 2, 'BP', sims=2)['fast'])
    for n, R in (('swings.csv', rows), ('pulses_tess.csv', T)):
        p = os.path.join(HERE, n)
        if write:
            with open(p, 'w', newline='') as f: g = csv.DictWriter(f, R[0]); g.writeheader(); g.writerows(R)
        else:
            with open(p) as f: old = list(csv.DictReader(f))
            bad = [(i, k, o[k], r[k]) for i, (o, r) in enumerate(zip(old, R)) for k in r if (o[k] != r[k] if isinstance(r[k], str) else abs(float(o[k]) - r[k]) > 1e-6 + .02 * abs(r[k]))]; print(n, 'agrees' if not bad and len(old) == len(R) else 'DIFFERS: %s' % bad)
if __name__ == '__main__': main()
