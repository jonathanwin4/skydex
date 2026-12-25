"""Fit every downloaded KMTNet short event with a point-lens, a disc-source lens and a bell curve; write screen.csv."""
import os, sys, time
os.environ["OMP_NUM_THREADS"] = "1"; os.environ["OPENBLAS_NUM_THREADS"] = "1"
import numpy as np, pandas as pd
from multiprocessing import Pool
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import shortlens as sl
k = pd.read_csv("sel.csv")
rob = lambda r: 18*(np.sqrt(1+r*r/9)-1)

def job(i):
    r = k.iloc[i]; q = dict(name=r["name"])
    try:
        D = sl.load("lc/"+r["name"]); te = min(max(r.te, .2), 3); w = max(4, 5*te)
        D = sl.renorm(D, r.t0, w); full = D
        D = [(l, x[abs(x.t-r.t0) < 25].reset_index(drop=True)) for l, x in D]; D = [(l, x) for l, x in D if len(x) > 8]
        flat = sum(rob(((x.f-np.average(x.f, weights=1/x.ef**2))/x.ef).values).sum() for _, x in D); n = sum(len(x) for _, x in D)
        ps = sl.fit(D, "ps", [(r.t0, np.log(te), np.log(np.clip(r.u0, .05, 1))), (r.t0, np.log(te*2), np.log(.1)), (r.t0, np.log(te*.6), 0.)])
        fs = sl.fit(D, "fs", [(*ps.x, np.log(.1)), (ps.x[0], ps.x[1]-.7, np.log(.3), np.log(1.)), (ps.x[0], ps.x[1], np.log(.1), np.log(.4)), (ps.x[0], ps.x[1]-1.2, np.log(.5), np.log(2.5))])
        be = sl.fit(D, "bell", [(r.t0, np.log(te*z)) for z in (.4, 1, 2)])
        t0 = ps.x[0]; hw = np.exp(be.x[1])*1.5; sites = {}
        for l, x in D:
            m = abs(x.t-t0) < 2*hw; b = x.f[abs(x.t-t0) > 4*hw]; ex = (x.f[m]-b.median())/x.ef[m]
            s = sites.setdefault(l[0], [0, 0., 0, 0]); s[0] += int(m.sum()); s[1] += float((ex**2).sum()-m.sum()); s[2] += int((m & (x.t < t0)).sum()); s[3] += int((m & (x.t > t0)).sum())
        rep = 0
        for l, x in full:       # strongest one-day brightening elsewhere in the season, in sigma
            o = x[abs(x.t-t0) > w]; d = np.floor(o.t); W = 1/o.ef**2
            g = ((o.f-o.f.median())*W).groupby(d).sum()/np.sqrt(W.groupby(d).sum()); g = g[o.groupby(d).size() >= 3]
            if len(g): rep = max(rep, g.max())
        q.update(n=n, flat=flat, ps=2*ps.cost, fs=2*fs.cost, bell=2*be.cost, t0fit=t0, tefit=np.exp(ps.x[1]), u0fit=np.exp(ps.x[2]), fst0=fs.x[0], fste=np.exp(fs.x[1]), fsu0=np.exp(fs.x[2]), rho=np.exp(fs.x[3]), width=np.exp(be.x[1]),
                 nsite=sum(v[1] > 30 for v in sites.values()), before=sum(v[2] for v in sites.values()), after=sum(v[3] for v in sites.values()), rep=rep, sites=" ".join(f"{a}:{v[0]}/{v[1]:.0f}" for a, v in sites.items()))
    except Exception as e:
        q["err"] = repr(e)[:100]
    return q

if __name__ == "__main__":
    t = time.time(); I = [i for i in range(len(k)) if os.path.isdir("lc/"+k.name[i])]
    with Pool(4) as p: R = pd.DataFrame(p.imap_unordered(job, I, chunksize=4))
    R = k.merge(R, on="name"); R.to_csv("screen.csv", index=False); print(len(R), "events", round(time.time()-t), "s", R.err.notna().sum() if "err" in R else 0, "errors")
