"""1) How strong can the slow beat have been in 2000 to 2012?  2) Is it there on each Harvard camera alone?  Needs numpy.   python3 limits.py   (a few seconds)
1) Its period in 2000 to 2012 is unknown, so every period from 0.4604 to 0.4616 d is tried (today 0.46072 d, on the plates of 1942 to 1951 0.46123 d).
Limit: slow waves of known swing are added to the light curve without its slow beat (scatter shuffled); the limit is the swing
that comes out stronger than the wave found in the real data in 95 per cent of the trials."""
import csv, os
import numpy as np
H = os.path.dirname(os.path.abspath(__file__)); d = list(csv.DictReader(open(os.path.join(H, 'asas3_catalina.csv')))); FAST = 1 / .341871
t = np.array([float(r['mjd_sun']) for r in d]) - 54000; m = np.array([float(r['mag']) for r in d]); g = np.array([r['telescope'] + r['field'] for r in d])
wave = lambda f, t: np.c_[np.cos(2 * np.pi * f * t), np.sin(2 * np.pi * f * t)]; G = np.array([(g == x).astype(float) for x in np.unique(g)]).T
B = np.c_[G, wave(FAST, t), wave(2 * FAST, t)]; keep = np.ones(len(t), bool)               # a level per field, the fast beat and its overtone
for _ in range(4): r = m - B @ np.linalg.lstsq(B[keep], m[keep], rcond=None)[0]; keep = abs(r) < 4 * 1.4826 * np.median(abs(r[keep]))
t, m, B = t[keep], m[keep], B[keep]; Q = np.linalg.qr(B)[0]; F = np.arange(1 / .4616, 1 / .4604, .2 / np.ptp(t)); qr = [np.linalg.qr(w - Q @ (Q.T @ w)) for w in (wave(f, t) for f in F)]; U = np.concatenate([q.T for q, _ in qr])
def slow(y):                                      # full height of the best slow wave, and its place in F
    p = (U @ (y - Q @ (Q.T @ y))).reshape(-1, 2); k = (p ** 2).sum(1).argmax(); return 2 * np.hypot(*np.linalg.solve(qr[k][1], p[k])), k
c = np.linalg.lstsq(B, m, rcond=None)[0]; n = G.shape[1]; fast = 2 * np.hypot(c[n], c[n + 1]); seen, k = slow(m)
w = wave(F[k], t); rest = m - B @ c; rest = rest - w @ np.linalg.lstsq(w, rest, rcond=None)[0]; rng = np.random.default_rng(1)
print('%d points; fast beat %.3f mag; best slow wave %.3f mag at %.5f d' % (len(t), fast, seen, 1 / F[k]))
S = [(a, np.mean([slow(rng.permutation(rest) + a / 2 * np.cos(2 * np.pi * (rng.choice(F) * t + rng.random())))[0] > seen for _ in range(1000)])) for a in np.arange(0, .1301, .01)]
for a, s in S: print('  planted %.2f mag (%.2f of the fast beat): comes out stronger than that in %3.0f per cent of the trials' % (a, a / fast, 100 * s))
x = np.interp(.95, [s for _, s in S], [a for a, _ in S]); print('95 per cent limit: slow beat below %.2f mag, slow / fast below %.2f' % (x, x / fast))
# the slow beat on the plates of 1942 to 1951, each of the two main cameras alone
h = [r for r in csv.DictReader(open(os.path.join(H, 'harvard.csv'))) if 1942.3 <= float(r['year']) < 1954]
for cam in ('am', 'rb'):
    e = [r for r in h if r['series'] == cam]; x = np.array([float(r['mjd_sun']) for r in e]) - 32000; y = np.array([float(r['mag_corrected']) for r in e]); y = np.clip(y - np.median(y), -1.2, 1.2); y -= y.mean()
    f = np.arange(1.1, 4.4, .1 / np.ptp(x)); p = np.concatenate([2 * ((np.cos(z) @ y) ** 2 + (np.sin(z) @ y) ** 2) / len(y) / (y @ y) for z in (2 * np.pi * np.outer(q, x) for q in np.array_split(f, 60))])
    print('Harvard camera %s, 1942-1951: %d plates, strongest period of all (0.23 to 0.9 d) %.5f d, share of the scatter %.2f' % (cam, len(y), 1 / f[p.argmax()], p.max()))
