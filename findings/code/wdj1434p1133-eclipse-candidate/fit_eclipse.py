"""Eclipse width, depth, period and companion size of WDJ143449.08+113322.38 from ztf_points.csv and atlas_points.csv. Needs numpy. About 2 min.
1. Trapezoid in flux: centre, width at half depth, ingress, light left at the bottom, small period change; ZTF alone, ATLAS alone, both together.
2. Light left at the bottom in ATLAS cyan and orange separately.
3. A dark round companion crossing a round white dwarf on a circular orbit: smallest companion radius.
ZTF detections and ATLAS fluxes are Gaussian, with errors scaled to the scatter away from eclipse and a 2% outlier term. A usable ZTF non-detection
counts through its 50% limit (0.15 mag wide), mixed with the star's own miss rate away from eclipse. 30 s exposures are averaged over.
The models were chosen after the folded light curve had been seen."""
import csv, math
from pathlib import Path
import numpy as np
P0, T0 = 0.057559084769070686, 2459374.7304376257
H = Path(__file__).parent; Z, A = (list(csv.DictReader((H/n).open())) for n in ("ztf_points.csv", "atlas_points.csv"))
mins = lambda t: (((t-T0)/P0+.5) % 1-.5)*P0*1440
t, F, E, tag = [], [], [], []
for rows, bands, k in ((Z, "gri", 0), (A, "co", 1)):
    for i, b in enumerate(bands):
        q = [r for r in rows if r["band"] == b and r.get("kind") != "missing"]; x = np.array([float(r["bjd_tdb_mid"]) for r in q]); far = np.abs(mins(x)) > 4
        if k: f, e = (np.array([float(r[c]) for r in q]) for c in ("flux_ujy", "err_ujy")); m = np.median(f[far]); f, e = f/m, e/m; s = 1.4826*np.median(np.abs(f[far]-1)); e = e*max(1., s/np.median(e[far]))
        else: d, u = (np.array([float(r[c]) for r in q]) for c in ("mag_minus_median_or_limit", "err")); f = 10**(-.4*d); v = d[far]/u[far]; e = np.maximum(f, .3)*.921*u*max(1., 1.4826*np.median(np.abs(v-np.median(v))))
        t.append(x); F.append(f); E.append(e); tag.append(np.full(len(x), 10*k+i))
t, F, E, tag = map(np.concatenate, (t, F, E, tag)); n = np.abs(mins(t)) < 7; t, F, E, tag = t[n], F[n], E[n], tag[n]
M = [r for r in Z if r["kind"] == "missing"]; tm, lim = (np.array([float(r[c]) for r in M]) for c in ("bjd_tdb_mid", "mag_minus_median_or_limit")); bg = (np.abs(mins(tm)) > 5).sum()/(np.abs(mins(np.array([float(r["bjd_tdb_mid"]) for r in Z]))) > 5).sum()
n = np.abs(mins(tm)) < 7; tm, lim = tm[n], lim[n]; SUB = np.array([-.4, -.2, 0, .2, .4])[:, None]*30/86400
gone = lambda N: np.log(bg+(1-bg)/(1+np.exp(-(-2.5*np.log10(np.maximum(N, 1e-3))-lim)/.15))).sum()


def trap(x, P, dt, w, g, f):
    m = np.abs((((x[None]+SUB-T0-dt/1440)/P+.5) % 1-.5)*P)*1440; return f+(1-f)*np.clip((m-(w-g)/2)/g, 0, 1).mean(0)


def sample(lp, x, step, n=60000, seed=1):
    rng = np.random.default_rng(seed); x = np.array(x, float); k = len(x); v = lp(x); hist, keep, cov = [], [], None
    for i in range(n):
        if i in (6000, 14000): cov = np.linalg.cholesky(np.cov(np.array(hist).T)+1e-13*np.eye(k))*2.38/k**.5; hist = []
        y = x+(np.array(step)*rng.normal(size=k)*.4 if cov is None else np.dot(cov, rng.normal(size=k))*rng.choice([.3, 1.])); u = lp(y)
        if np.log(rng.random()) < u-v: x, v = y, u
        hist.append(x)
        if i >= 18000 and i % 15 == 0: keep.append(x)
    return np.array(keep)


def fit(sel, ztf, floors=1):
    tt, FF, EE, G = t[sel], F[sel], E[sel], tag[sel]
    def lp(x):
        if not (.1 < x[3] <= x[2] < 5 and all(-.4 < f < 1 for f in x[4:]) and abs(x[0]) < 20 and abs(x[1]) < 1.5): return -np.inf
        P = P0+x[0]*1e-8; f = np.where(G == 11, x[-1], np.where(G == 10, x[-2], x[4])) if floors == 3 else x[4]
        return np.log(.98*np.exp(-.5*((FF-trap(tt, P, x[1], x[2], x[3], f))/EE)**2)/EE+.01).sum()+(gone(trap(tm, P, *x[1:5])) if ztf else 0)
    return sample(lp, [1., -.08, 2.3, 1.1]+[.05]*floors, [.3, .05, .1, .2]+[.04]*floors)


q = lambda v, n=2: " ".join(f"{z:.{n}f}" for z in np.percentile(v, [2.5, 16, 50, 84, 97.5]))
print("percentiles 2.5 16 50 84 97.5")
for name, sel, ztf in (("ZTF alone", tag < 9, True), ("ATLAS alone", tag > 9, False), ("both", tag >= 0, True)):
    K = fit(sel, ztf); P = P0+K[:, 0]*1e-8
    print(f"{name}\n  width at half depth, min {q(K[:, 2])}\n  first to last contact, min {q(K[:, 2]+K[:, 3])}\n  light left at the bottom {q(K[:, 4])}\n  period {np.median(P):.11f} +- {P.std():.1e} d = {np.median(P)*24:.8f} h; mid-eclipse BJD_TDB {T0+np.median(K[:, 1])/1440:.5f} +- {K[:, 1].std()/1440:.5f}")
K = fit(tag >= 0, True, 3); print(f"light left at the bottom, ATLAS cyan {q(K[:, 5])}\nlight left at the bottom, ATLAS orange {q(K[:, 6])}")


def covered(d, R1, R2):
    out = np.zeros_like(d); out[d <= abs(R1-R2)] = min(R1, R2)**2/R1**2; p = (d < R1+R2) & (d > abs(R1-R2)); x = d[p]
    a, b = np.arccos(np.clip((x*x+R1*R1-R2*R2)/(2*x*R1), -1, 1)), np.arccos(np.clip((x*x+R2*R2-R1*R1)/(2*x*R2), -1, 1))
    out[p] = (R1*R1*(a-np.sin(2*a)/2)+R2*R2*(b-np.sin(2*b)/2))/(np.pi*R1*R1); return np.clip(out, 0, 1)


print("dark companion: radius in solar radii, any inclination up to 0.3 Rsun")
for M1, R1 in ((.42, .0164), (.60, .0126)):
    for M2 in (.03, .06, .30):
        a = 4.208*(M1+M2)**(1/3)*P0**(2/3)
        def model(tt, x):
            ph = 2*np.pi*((((tt[None]+SUB-T0-x[1]/1440)/(P0+x[0]*1e-8))+.5) % 1-.5); d = np.sqrt((a*np.sin(ph))**2+(x[2]*np.cos(ph))**2); return 1-covered(d.ravel(), R1, x[3]).reshape(d.shape).mean(0)
        def lp(x):
            if not (.01 < x[3] < .3 and 0 <= x[2] < R1+x[3] and abs(x[0]) < 20 and abs(x[1]) < 1.5): return -np.inf
            return np.log(.98*np.exp(-.5*((F-model(t, x))/E)**2)/E+.01).sum()+gone(model(tm, x))
        K = sample(lp, [1.2, -.08, .02, .05], [.2, .03, .01, .005], 50000); print(f"  white dwarf {M1} Msun ({R1} Rsun), companion {M2} Msun: {q(K[:, 3], 3)}   edge-on size from the width {math.pi*a*2.22/(P0*1440):.3f}")
