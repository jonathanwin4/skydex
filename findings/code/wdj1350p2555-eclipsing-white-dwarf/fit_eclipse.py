"""Eclipse shape, colour test and companion size of WDJ135057.39+255554.50 from ztf_points.csv and atlas_points.csv. Needs numpy. About 2 min.
1. Trapezoid in flux with one shape and a free depth per filter, ZTF g r i and ATLAS c o together: is the eclipse deeper in red?
2. The same with one depth for all filters, and with separate depths for even and odd cycles (would show a period twice as long).
3. A dark round companion crossing a round white dwarf on a circular orbit: companion radius and closest approach.
30 s exposures are averaged over. Errors are scaled to the scatter away from eclipse, with a 2% outlier term.
The models were chosen after the folded light curve had been seen."""
import csv, math
from pathlib import Path
import numpy as np
P0, T0, BANDS = 0.07326549138358252, 2459329.844352774, "grico"
H = Path(__file__).parent; t, F, E, B = [], [], [], []
for name, a, b in (("ztf_points.csv", "relative_flux", "err"), ("atlas_points.csv", "flux_ujy", "err_ujy")):
    for r in csv.DictReader((H/name).open()): t.append(float(r["bjd_tdb_mid"])); F.append(float(r[a])); E.append(float(r[b])); B.append(BANDS.index(r["band"]))
t, F, E, B = map(np.array, (t, F, E, B)); cyc = np.round((t-T0)/P0); mins = (t-T0-cyc*P0)*1440
for i in range(5):
    q, far = B == i, (B == i) & (np.abs(mins) > 4); m = np.median(F[far]); s = 1.4826*np.median(np.abs(F[far]-m)); E[q] *= max(1., s/np.median(E[far]))/m; F[q] /= m
near = np.abs(mins) < 6; t, F, E, B, odd = t[near], F[near], E[near], B[near], (cyc[near] % 2).astype(int)
SUB = np.array([-.4, -.2, 0, .2, .4])[:, None]*30/86400
like = lambda M: np.log(.98*np.exp(-.5*((F-M)/E)**2)/E+.01).sum()


def sample(lp, x, step, n=60000, seed=1):
    rng = np.random.default_rng(seed); x = np.array(x, float); k = len(x); v = lp(x); hist, keep, cov, best = [], [], None, (v, x)
    for i in range(n):
        if i in (6000, 14000): cov = np.linalg.cholesky(np.cov(np.array(hist).T)+1e-13*np.eye(k))*2.38/k**.5; hist = []
        y = x+(np.array(step)*rng.normal(size=k)*.4 if cov is None else np.dot(cov, rng.normal(size=k))*rng.choice([.3, 1.])); u = lp(y)
        if np.log(rng.random()) < u-v: x, v = y, u
        if v > best[0]: best = (v, x)
        hist.append(x)
        if i >= 18000 and i % 15 == 0: keep.append(x)
    return np.array(keep), best


def shape(P, dt, w, g):
    ph = np.abs((((t[None]+SUB-T0-dt/1440)/P+.5) % 1-.5)*P)*1440
    return 1-np.clip((ph-(w-g)/2)/g, 0, 1).mean(0)


def trapezoid(which, n):
    def lp(x):
        if not (.1 < x[3] <= x[2] < 4 and abs(x[0]) < 5 and abs(x[1]) < 2 and np.all(np.abs(x[4:]) < 1)): return -np.inf
        return like(1-x[4:][which]*shape(P0+x[0]*1e-7, x[1], x[2], x[3]))
    return sample(lp, [0, 0, 1.4, .8]+[.2]*n, [.05, .05, .1, .1]+[.02]*n)


q = lambda v, n=3: " ".join(f"{z:.{n}f}" for z in np.percentile(v, [2.5, 16, 50, 84, 97.5]))
K, b5 = trapezoid(B, 5); print("percentiles 2.5 16 50 84 97.5"); print("one shape, five depths")
for i, c in enumerate(BANDS): print(f"  depth {c}: {q(K[:, 4+i])}")
K, b1 = trapezoid(np.zeros(len(t), int), 1); print(f"one shape, one depth\n  depth {q(K[:, 4])}\n  width at half depth, min {q(K[:, 2])}\n  ingress, min {q(K[:, 3])}\n  first to last contact, min {q(K[:, 2]+K[:, 3])}")
Pd = P0+K[:, 0]*1e-7; print(f"  period, d {np.median(Pd):.10f} +- {Pd.std():.1e} = {np.median(Pd)*24:.8f} h; mid-eclipse BJD_TDB {T0+np.median(K[:, 1])/1440:.5f} +- {K[:, 1].std()/1440:.5f}")
print(f"  2 x log-likelihood gain of five depths over one: {2*(b5[0]-b1[0]):.1f} for 4 more parameters")
K, b2 = trapezoid(odd, 2); print(f"even cycles {q(K[:, 4])}\nodd cycles  {q(K[:, 5])}\n  2 x log-likelihood gain over one depth: {2*(b2[0]-b1[0]):.1f} for 1 more parameter")


def covered(d, R1, R2):
    out = np.zeros_like(d); out[d <= abs(R1-R2)] = min(R1, R2)**2/R1**2; p = (d < R1+R2) & (d > abs(R1-R2)); x = d[p]
    a, b = np.arccos(np.clip((x*x+R1*R1-R2*R2)/(2*x*R1), -1, 1)), np.arccos(np.clip((x*x+R2*R2-R1*R1)/(2*x*R2), -1, 1))
    out[p] = (R1*R1*(a-np.sin(2*a)/2)+R2*R2*(b-np.sin(2*b)/2))/(np.pi*R1*R1); return np.clip(out, 0, 1)


def discs(M1, R1, M2, R2=None):
    A = 4.208*(M1+M2)**(1/3)*P0**(2/3)
    def lp(x):
        r = x[3] if R2 is None else R2
        if not (.003 < r < .3 and 0 <= x[2] < R1+r and abs(x[0]) < 5 and abs(x[1]) < 1): return -np.inf
        ph = 2*np.pi*((((t[None]+SUB-T0-x[1]/1440)/(P0+x[0]*1e-7))+.5) % 1-.5); d = np.sqrt((A*np.sin(ph))**2+(x[2]*np.cos(ph))**2)
        return like(1-covered(d.ravel(), R1, r).reshape(d.shape).mean(0))
    best = None
    for r in ((.01, .03, .08) if R2 is None else (R2,)):
        for f in (.0, .5, 1.1):
            x = [.08, -.13, max(0., r+(f-.6)*R1)]+([r] if R2 is None else [])
            rng = np.random.default_rng(1); y = np.array(x); v = lp(y); s = np.array([.03, .03, .002, .006][:len(x)])
            for i in range(2500):
                z = y+s*rng.normal(size=len(y))*rng.choice([.2, 1.]); u = lp(z)
                if u > v: y, v = z, u
            if best is None or v > best[0]: best = (v, y)
    return (best[0], None) if R2 is not None else (best[0], sample(lp, best[1], [.02, .02, .002, .005], 45000)[0])


print("dark companion, white dwarf mass and radius from published fits; companion radius in solar radii")
top = 0
for M1, R1 in ((.387, .0175), (.42, .0177)):
    for M2 in (.03, .06, .15):
        v, K = discs(M1, R1, M2); top = v if (M1, M2) == (.387, .06) else top; print(f"  white dwarf {M1} Msun, companion {M2} Msun: {q(K[:, 3])}   closest approach {np.median(K[:, 2]):.3f}")
def width(M1, R1, M2, R2, depth):
    """Minutes at half depth of an eclipse by a dark disc whose deepest point hides `depth` of the light (or as much as it can)."""
    A = 4.208*(M1+M2)**(1/3)*P0**(2/3); d = np.linspace(0, R1+R2, 4000); c = covered(d, R1, R2); b = d[c >= min(depth, c.max())-1e-9].max(); h = d[c >= c[np.searchsorted(d, b)]/2].max()
    return 2*math.sqrt(h*h-b*b)/(2*math.pi*A/(P0*1440))


print("a second white dwarf instead (mass, radius): log-likelihood below the best fit above, and the width an eclipse of the observed depth would have")
for M2, R2 in ((.17, .040), (.17, .030), (.20, .022), (.387, .0175), (.60, .0125), (1.0, .0080)): print(f"  {M2} Msun, {R2} Rsun: {discs(.387, .0175, M2, R2)[0]-top:.0f}, {width(.387, .0175, M2, R2, .216):.2f} min")
print("  for comparison, 0.06 Msun, 0.08 Rsun:", f"{width(.387, .0175, .06, .08, .216):.2f} min")
# why a plain average over the search window looks deeper in red: the same grey eclipse, sampled where each filter's exposures fall
K, b1 = trapezoid(np.zeros(len(t), int), 1); x = b1[1]; M = 1-x[4]*shape(P0+x[0]*1e-7, x[1], x[2], x[3]); print("average dip in the 2-minute search window, magnitudes: seen, and expected from one depth for all filters")
for i, c in enumerate(BANDS):
    k = (B == i) & (np.abs(mins[near]) < 1); w = 1/(E[k]/F[k])**2; mag = lambda y: (-2.5*np.log10(y[k])*w).sum()/w.sum(); print(f"  {c}: {k.sum()} exposures, {mag(F):.3f} +- {1.0857/math.sqrt(w.sum()):.3f}, expected {mag(M):.3f}")
