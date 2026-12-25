"""Three tests of the Harvard plates behind the entry.  Needs numpy.   python3 tests.py
1) Is a beat really there? Its strength in the plates against that of 400 other places of the period scale and of shuffled brightnesses.
2) Is 0.4612 d the right period, or its alias by one day or one year?   3) Do the plates see the fast beat?"""
import csv, os
import numpy as np
H = os.path.dirname(os.path.abspath(__file__)); d = list(csv.DictReader(open(os.path.join(H, 'harvard.csv')))); g = lambda k: np.array([float(r[k]) for r in d]); T, Y, M = g('mjd_sun') - 30000, g('year'), g('mag_corrected'); S = np.array([r['series'] for r in d]); FAST, SLOW, W = 1 / .341871, 1 / .4610, .0035
def ps(t, v, f):
    P = np.empty(len(f))
    for i in range(0, len(f), 3000): x = 2 * np.pi * np.outer(f[i:i + 3000], t); P[i:i + 3000] = 2 * ((np.cos(x) @ v) ** 2 + (np.sin(x) @ v) ** 2) / len(v) / (v @ v)
    return P
avoid = [b + k * 1.0027 for b in (FAST, SLOW) for k in (-2, -1, 0, 1, 2)] + [2 * FAST, 2 * SLOW, FAST + SLOW, FAST - SLOW]
print('years, plates | strongest wave near 0.461 d and near 0.342 d (share of the scatter) | other places: median, 95%, 99%, highest | shuffled: highest of 200 | places as strong as the slow beat, the fast beat')
for a, b in ((1889, 1920), (1920, 1935), (1935, 1942.3), (1942.3, 1954.5), (1970, 1981), (1981, 1992)):
    k = (Y >= a) & (Y < b); t, v, s = T[k], M[k].copy(), S[k]
    for x in set(s): v[s == x] -= np.median(v[s == x])
    v = np.clip(v, -1.2, 1.2); v -= v.mean(); st = .1 / np.ptp(t); top = lambda c, v: ps(t, v, np.arange(c - W, c + W, st)).max(); rng = np.random.default_rng(2)
    R = np.array([top(x, v) for x in rng.uniform(1.4, 4.3, 440) if min(abs(x - np.array(avoid))) > .03]); z = [top(SLOW, rng.permutation(v)) for _ in range(200)]; p, q = top(SLOW, v), top(FAST, v)
    print('%d-%d %4d | %.2f %.2f | %.2f %.2f %.2f %.2f | %.2f | %d and %d of %d' % (Y[k].min(), Y[k].max(), k.sum(), p, q, np.median(R), *np.percentile(R, [95, 99]), R.max(), max(z), (R >= p).sum(), (R >= q).sum(), len(R)))
    if a == 1942.3:
        f = np.arange(1.1, 4.4, .1 / np.ptp(t)); P = ps(t, v, f); b = f[P.argmax()]; near = lambda c, w=2e-4: P[abs(f - c) < w].max(); print('   1942-1951, all periods from 0.23 to 0.9 d: strongest %.5f d, share %.2f; shuffled plates reach %.2f' % (1 / b, P.max(), max(ps(t, rng.permutation(v), f).max() for _ in range(20))))
        print('   aliases: one day %.2f and %.2f; one year %.2f (%.5f d) and %.2f (%.5f d); at the slow period of today, 0.46072 d: %.2f' % (near(b + 1.0027), near(b - 1.0027), near(b + 1 / 365.25), 1 / (b + 1 / 365.25), near(b - 1 / 365.25), 1 / (b - 1 / 365.25), near(1 / .460715, 5e-5)))
