"""Recomputes the eclipse depths quoted for DK Pyxidis from the tables in this folder.
Standard library only, a few seconds:  python3 verify.py      (writes depths.csv)"""
import csv, math, os, random, statistics as st
H = os.path.dirname(os.path.abspath(__file__))
rd = lambda n: list(csv.DictReader(open(os.path.join(H, n))))
med = st.median

def solve(A, b):
    n = len(b); M = [r[:] + [v] for r, v in zip(A, b)]
    for i in range(n):
        p = max(range(i, n), key=lambda r: abs(M[r][i])); M[i], M[p] = M[p], M[i]
        for r in range(n):
            if r != i:
                f = M[r][i] / M[i][i]; M[r] = [x - f * y for x, y in zip(M[r], M[i])]
    return [M[i][n] / M[i][i] for i in range(n)]

def depths(rows, robust):
    """level, first depth, second depth; rows = (dimming, error, shape of first, shape of second)"""
    w = [1 / r[1] ** 2 for r in rows]
    for _ in range(12 if robust else 1):
        X = [(1, r[2], r[3]) for r in rows]
        A = [[sum(q * x[i] * x[j] for q, x in zip(w, X)) for j in range(3)] for i in range(3)]
        c = solve(A, [sum(q * x[i] * r[0] for q, x, r in zip(w, X, rows)) for i in range(3)])
        if robust:
            w = [1 / r[1] ** 2 / max(1, abs((r[0] - sum(a * b for a, b in zip(c, x))) / r[1]) / 2) for r, x in zip(rows, X)]
    e = [math.sqrt(solve(A, [1 if i == j else 0 for i in range(3)])[j]) for j in range(3)]
    return c, e

out = []
# --- Hipparcos, 1989-1993
h = [r for r in rd('hipparcos.csv') if r['part'] != 'flagged']
o = [r for r in h if r['part'] == 'outside']; lev = med(float(r['hp_mag']) for r in o)
runs = [[o[0]]]
for r in o[1:]:
    runs[-1].append(r) if float(r['jd']) - float(runs[-1][-1]['jd']) < .2 else runs.append([r])
means = [sum((float(r['hp_mag']) - lev) / float(r['error']) ** 2 for r in g) / sum(1 / float(r['error']) ** 2 for r in g) for g in runs]
trip = [min(float(r['hp_mag']) - lev for r in o[i:i + 3]) for i in range(len(o) - 2) if float(o[i + 2]['jd']) - float(o[i]['jd']) < .4]
sd = st.stdev(float(r['hp_mag']) for r in o); flick = math.sqrt(max(0, sd ** 2 - st.mean(float(r['error']) ** 2 for r in o)))
c, e = depths([(float(r['hp_mag']) - lev, math.hypot(float(r['error']), flick), float(r['shape_first']), float(r['shape_second'])) for r in h if r['part'] != 'between'], False)
near = lambda k: [r for r in h if float(r['shape_' + k]) > .3]
npas = lambda k: len({round(float(r['jd']) / 6.17842 - float(r['hours_from_' + k]) / 24 / 6.17842) for r in near(k)})
slow = math.sqrt(max(0, st.stdev(means) ** 2 - st.mean(sum(1 / float(r['error']) ** 2 for r in g) ** -1 for g in runs)))
eh = [math.hypot(e[1], slow / math.sqrt(npas('first'))), math.hypot(e[2], slow / math.sqrt(npas('second')))]
print('Hipparcos: outside both eclipses %d points, brightest to faintest %+.3f to %+.3f mag; highest three in a row all fainter by %.3f' % (len(o), min(float(r['hp_mag']) for r in o) - lev, max(float(r['hp_mag']) for r in o) - lev, max(trip)))
print('  points in the second eclipse:', [(r['hours_from_second'], round(float(r['hp_mag']) - lev, 3), 'flag ' + r['flag']) for r in near('second')])
print('  first  %.3f +- %.3f (%d points, %d eclipses)   second %.3f +- %.3f (%d points, %d eclipse)' % (c[1], eh[0], len(near('first')), npas('first'), c[2], eh[1], len(near('second')), npas('second')))
out.append(('1991.2', 'Hipparcos', c[1], eh[0], c[2], eh[1], npas('first'), npas('second')))
# blind search: the same bell-shaped dip tried at every place of the 6.18-day cycle, in steps of 0.3 hours, with at least three points
Pday, Q = 6.17842 * 24, []; mid = lambda x: (x + Pday / 2) % Pday - Pday / 2
for k in range(494):
    g = [(1 - (d / 4.4) ** 2, 1 / (float(r['error']) ** 2 + flick ** 2), float(r['hp_mag']) - lev) for r in h for d in [mid(float(r['hours_from_second']) - .3 * k)] if abs(d) < 4.3]
    if len(g) >= 3: b = sum(q * s * s for s, q, _ in g); Q.append((sum(q * s * y for s, q, y in g) / math.sqrt(b), .3 * k))
gap = st.median(mid(float(r['hours_from_second']) - float(r['hours_from_first'])) for r in h); b1 = max(Q); b2 = max(q for q in Q if abs(mid(q[1] - b1[1])) > 12)
print('  blind search of the whole cycle: strongest dip (%.1f sigma) %+.1f hours from the second eclipse, next (%.1f sigma) %+.1f hours from the first' % (b1[0], mid(b1[1]), b2[0], mid(b2[1] - gap)))
# --- ASAS-3, 2000-2009
a = rd('asas3.csv'); q = [float(r['dimming_mag']) for r in a if float(r['shape_first']) == 0 == float(r['shape_second'])]
s = 1.4826 * med(abs(x - med(q)) for x in q); rows = [(float(r['dimming_mag']), s, float(r['shape_first']), float(r['shape_second'])) for r in a]
c, e = depths(rows, True); nights = {}
for r, t in zip(a, rows): nights.setdefault(int(float(r['hjd']) - .5), []).append(t)
random.seed(1); N = list(nights); B = [depths([t for n in random.choices(N, k=len(N)) for t in nights[n]], True)[0] for _ in range(150)]
ea = [max(st.stdev(b[i] for b in B), .0055) for i in (1, 2)]   # .0055: scatter of the same fit at 66 other places of the orbit
cnt = lambda k: len({int(float(r['hjd']) - .5) for r in a if float(r['shape_' + k]) > .5})
print('ASAS-3: first %.3f +- %.3f (%d nights)   second %.3f +- %.3f (%d nights)' % (c[1], ea[0], cnt('first'), c[2], ea[1], cnt('second')))
out.append(('2005.4', 'ASAS-3', c[1], ea[0], c[2], ea[1], cnt('first'), cnt('second')))
# --- TESS, one row per date; errors from the scatter of single eclipses
T = rd('tess_eclipses.csv'); P = {}
for r in rd('tess.csv'): P.setdefault((r['date'], r['eclipse']), []).append((float(r['hours_from_middle']), float(r['dimming_mag'])))
for y in sorted({r['date'] for r in T}):
    v = [y, 'TESS']; n = []; W = []
    for k in ('first', 'second'):
        d = [float(r['depth_mag']) for r in T if r['date'] == y and r['eclipse'] == k]; m = [x for g, x in P[y, k] if abs(g) < .25]; f = [x for g, x in P[y, k] if abs(g) > 6]
        W.append(st.mean(float(r['width_hours']) for r in T if r['date'] == y and r['eclipse'] == k))
        v += [st.mean(d), max(.001, st.stdev(d) / math.sqrt(len(d)))]; n.append(len(d)); print('TESS', y, k, 'fit %.4f +- %.4f; plain mean of the points within a quarter hour of the middle %.4f' % (v[-2], v[-1], st.mean(m) - st.mean(f)), '(%d eclipses, %.1f h wide)' % (n[-1], W[-1]))
    out.append(tuple(v + n))
# --- Gaia: only the first eclipse is well covered
g = rd('gaia.csv'); l = med(float(r['g_mag']) for r in g if float(r['model_first_mag']) == 0 == float(r['model_second_mag']))
for k in ('first', 'second'):
    m = [(float(r['g_mag']) - l, float(r['model_%s_mag' % k])) for r in g if float(r['model_%s_mag' % k]) > .02]
    print('Gaia', k, len(m), 'transits: seen / expected from TESS = %.2f +- %.2f' % (sum(a * b for a, b in m) / sum(b * b for a, b in m), .0072 / math.sqrt(sum(b * b for a, b in m))))
# --- line through TESS alone, and which eclipse is deeper
t = [r for r in out if r[1] == 'TESS']; X = [float(r[0]) for r in t]
for k, i in (('first', 2), ('second', 4)):
    y = [r[i] for r in t]; b = sum((x - st.mean(X)) * (v - st.mean(y)) for x, v in zip(X, y)) / sum((x - st.mean(X)) ** 2 for x in X); print('straight line through TESS,', k, 'eclipse: %+.2f thousandths of a mag a year; 1991.2: %.3f' % (1000 * b, st.mean(y) + b * (1991.2 - st.mean(X))))
for r in out: print('%s %-9s second minus first %+.3f +- %.3f' % (r[0], r[1], r[4] - r[2], math.hypot(r[3], r[5])))
m = {r['year']: r for r in rd('model_depths.csv')}
for y in ('1960', '1991.25', '2005.4', '2014', '2026.9', '2065', '2262'): print('turning orbit fitted to TESS only,', y, ': first', m[y]['first_mag'], '+-', m[y]['first_error'], ' second', m[y]['second_mag'], '+-', m[y]['second_error'])
r_ = [float(r['plate_depth_mag']) / float(r['listed_depth_mag']) for r in rd('plate_response.csv')]; print('Harvard plates show %.2f of the true depth of %d known binaries of similar brightness (middle value; range %.2f to %.2f)' % (med(r_), len(r_), min(r_), max(r_)))
with open(os.path.join(H, 'depths.csv'), 'w', newline='') as f:
    w = csv.writer(f); w.writerow('date,telescope,first_mag,first_error,second_mag,second_error,n_first,n_second'.split(',')); w.writerows([r[:2] + tuple('%.4f' % x for x in r[2:6]) + r[6:] for r in out])
