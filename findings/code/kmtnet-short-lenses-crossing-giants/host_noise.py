"""Is a slight preference for a host star real? Shows where the gain comes from, and repeats the search on noise alone.
Run in the folder holding vet/, lc/ and host/. Writes host_noise.json"""
import os, sys, time, json
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np, pandas as pd, host_search as h, shortlens as sl
from multiprocessing import Pool
EV = ['KMT-2025-BLG-3184', 'KMT-2021-BLG-2019', 'KMT-2025-BLG-1134', 'KMT-2024-BLG-0792']
def cost(r): return 18*(np.sqrt(1+(r/3)**2)-1)
def one(a):
    n, seed = a; D, v = h.getdata(n); p = v["pfree"]; p = [p[0], p[1], max(p[2], np.log(.02)), p[3]]; c0, x0 = h.fit(D, p, h.single)
    if seed:                                   # lens alone + the event's own left-over scatter, moved in time by a random amount
        rng = np.random.default_rng(seed); E = []
        for l, x in D:
            m = h.single(x0)(x.t.values); r, c = sl.lin([(l, x)], [m]); k = rng.integers(len(r)//6, 5*len(r)//6)
            E.append((l, x.assign(f=c[0][0]*(m-1)+c[0][1]+np.roll(r, k)*x.ef.values)))
        D = E; c0, x0 = h.fit(D, x0, h.single)
    h.STARTS = [x0]; h.DATA = D; best = [h.job((s, q, al)) for s in (4, 6, 9, 13) for q in (30., 300.) for al in np.arange(8)*np.pi/4]
    b = min(best, key=lambda z: z[3] if np.isfinite(z[3]) else 9e9); out = dict(event=n, seed=seed, gain=float(c0-b[3]), s=b[0], q=b[1], al=float(b[2]))
    if not seed and os.path.exists(f"host/{n}.csv"):
        f = pd.read_csv(f"host/{n}.csv"); j = f.loc[f.chi2.idxmin()]; b = [j.s, j.q, j.alpha, j.chi2, j.t0, j.lte, j.lu0, j.lrho]
        A = h.curve(b[4:], b[0], b[1], b[2]); B = h.single(x0); te = np.exp(x0[1])*max(1, np.exp(x0[3])); o = {}
        for l, x in D:
            g = cost(sl.lin([(l, x)], [B(x.t.values)])[0])-cost(sl.lin([(l, x)], [A(x.t.values)])[0]); u = abs(x.t-x0[0])/te; o[l] = [round(float(g[(u >= i) & (u < k)].sum()), 1) for i, k in ((0, 1.5), (1.5, 5), (5, 999))]
        out["where_peak_wing_far"] = o; out["grid_gain"] = float(c0-j.chi2)
    return out
if __name__ == "__main__":
    t = time.time(); J = [(n, 0) for n in EV]+[(n, s) for s in (1, 2, 3, 4) for n in EV[:3]]; R = []
    with Pool(4) as P:
        for r in P.imap_unordered(one, J, chunksize=1): R.append(r); print({k: (round(v, 1) if isinstance(v, float) else v) for k, v in r.items()}, round(time.time()-t), flush=True)
    json.dump(R, open("host_noise.json", "w"), indent=1, default=float)
