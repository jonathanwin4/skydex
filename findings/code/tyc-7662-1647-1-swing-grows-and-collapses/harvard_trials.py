"""How often does a star with a STEADY beat and the noise of these plates look like a grow-and-collapse cycle? (numpy; about 20 seconds)
Usage: python3 harvard_trials.py   -> harvard_trials.csv: gain in chi-square of the cycle over the steady beat, for the star, its neighbour and 300 artificial steady stars.
The growth rate of the cycle is fixed at the value measured by TESS (0.635 a year); free are its length (3 to 12 years), its date, the period, the size and the phase of the beat."""
import csv, os, numpy as np
H = os.path.dirname(os.path.abspath(__file__)); G = .635; LEN, DATE, PER = np.arange(3, 12, .3), np.arange(0, 1, .1), np.arange(1.6381, 1.63841, .0001)
def load(n):
    r = [q for q in csv.DictReader(open(os.path.join(H, n))) if 1924 < float(q['year']) < 1954]; a = lambda k: np.array([float(q[k]) for q in r]); return a('mjd_sun') - 56000, a('dmag'), 1 / a('err'), a('year'), np.array([q['series'] for q in r])
def lsq(X, y, w): A = X * w[:, None]; c = np.linalg.lstsq(A, y * w, rcond=None)[0]; return ((y * w - A @ c) ** 2).sum(), c
def gain(t, y, w, yr):
    o = np.ones(len(t)); W = [(np.cos(2 * np.pi * t / p), np.sin(2 * np.pi * t / p)) for p in PER]; s = min((lsq(np.c_[o, c, d], y, w)[0], i) for i, (c, d) in enumerate(W)); b = (1e9,)
    for L in LEN:
        for f in DATE:
            e = np.exp(G * (((yr - 1940) / L - f) % 1 * L - L))
            for i, (c, d) in enumerate(W): x = lsq(np.c_[o, e * c, e * d], y, w)[0]; b = min(b, (x, L, f, i))
    return s, b
t, y, w, yr, ser = load('harvard.csv'); s, b = gain(t, y, w, yr); out = [('star', s[0] - b[0])]; print('star: gain %.1f with a cycle of %.1f years' % (s[0] - b[0], b[1]))
c, d = np.cos(2 * np.pi * t / PER[b[3]]), np.sin(2 * np.pi * t / PER[b[3]]); e = np.exp(G * (((yr - 1940) / b[1] - b[2]) % 1 * b[1] - b[1])); X = np.c_[np.ones(len(t)), e * c, e * d]; rest = y - X @ lsq(X, y, w)[1]
c, d = np.cos(2 * np.pi * t / PER[s[1]]), np.sin(2 * np.pi * t / PER[s[1]]); X = np.c_[np.ones(len(t)), c, d]; steady = X @ lsq(X, y, w)[1]
n = load('harvard_neighbour.csv'); a, q = gain(*n[:4]); out.append(('neighbour', a[0] - q[0])); rng = np.random.default_rng(3)
for i in range(300):
    r = rest.copy()
    for z in np.unique(ser): k = np.where(ser == z)[0]; r[k] = rest[rng.permutation(k)]
    a, q = gain(t, steady + r, w, yr); out.append(('steady %d' % (i + 1), a[0] - q[0]))
csv.writer(open(os.path.join(H, 'harvard_trials.csv'), 'w'), lineterminator='\n').writerows([('what', 'gain')] + [(a, '%.1f' % g) for a, g in out]); g = [v for a, v in out[2:]]; print('neighbour %.1f; steady stars: median %.1f, largest %.1f' % (out[1][1], np.median(g), max(g)))
