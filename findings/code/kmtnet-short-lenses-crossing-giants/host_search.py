"""Could a star be travelling with the small lens? For each event, add a host star of mass q times the lens at separation s
(in Einstein radii of the pair) and direction alpha, refit t0, tE, u0, rho, and compare with the lens alone.
Usage: python host_search.py NAME ; run in the folder holding vet/ and lc/. Writes host/<NAME>.csv
Lens-frame units: Einstein radius of the small lens. Magnifications are computed on a grid of times and interpolated."""
import os, sys, json, time
os.environ["OMP_NUM_THREADS"] = "1"
import numpy as np, pandas as pd
from multiprocessing import Pool
from scipy.interpolate import CubicSpline
from scipy.optimize import least_squares
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import shortlens as sl, VBMicrolensing
V = VBMicrolensing.VBMicrolensing(); V.Tol = 1e-3; V.RelTol = 1e-3; G = .45; V.a1 = 3*G/(2+G)
WIN = 120
_c = {}
def side(s, qi):                        # on which side of the centre of mass the small lens lies, found from the light itself
    k = (round(s, 6), round(qi, 9))
    if k not in _c:
        xcm = s-1/s; r = np.sqrt(qi)*.3; _c[k] = 1. if V.BinaryMag2(s, qi, xcm, 0, r) > V.BinaryMag2(s, qi, -xcm, 0, r) else -1.
    return _c[k]

def nodes(tE, t0, rho):
    w = max(1, rho); a = np.linspace(-3*w, 3*w, 121); b = np.geomspace(3.1*w, WIN*1.2/tE, 45); return np.r_[-b[::-1], a, b]*tE+t0

def curve(p, s, q, al):                 # p = t0, ln tE, ln u0, ln rho
    t0, tE, u0, rho = p[0], np.exp(p[1]), np.exp(p[2]), np.exp(p[3]); qi = 1/q; k = np.sqrt(qi/(1+qi)); T = nodes(tE, t0, rho); tau = (T-t0)/tE
    sg = side(s, qi); xc = sg*(s-1/(1+qi)/s-s*qi/(1+qi))              # where the small lens appears to sit, measured from the centre of mass
    y1 = xc+k*(tau*np.cos(al)-u0*np.sin(al)); y2 = k*(tau*np.sin(al)+u0*np.cos(al))
    return CubicSpline(T, [V.BinaryMag2(s, qi, a, b, rho*k) for a, b in zip(y1, y2)])

def getdata(n):
    v = json.load(open(f"vet/{n}.json")); t0, tE = v["free"]["t0"], v["free"]["tE"]; raw = sl.load("lc/"+n); out = []
    for l, x in sl.renorm(raw, t0, 8):
        x = x[abs(x.t-t0) < WIN]; near = abs(x.t-t0) < 5*tE*max(1, v["free"]["rho"]); f = x[~near]
        if near.sum() < 3: continue
        b = f.assign(d=np.floor(f.t+.2), w=1/f.ef**2); b["wf"] = b.w*b.f; b["wt"] = b.w*b.t; g = b.groupby("d")[["w", "wf", "wt"]].sum()
        n1 = pd.DataFrame(dict(t=g.wt/g.w, f=g.wf/g.w, ef=1/np.sqrt(g.w))); sc = 1.4826*np.median(abs(n1.f-n1.f.median()))  # nights far from peak: real night-to-night scatter as error floor
        n1["ef"] = np.hypot(n1.ef, .7*sc); out.append((l, pd.concat([x[near][["t", "f", "ef"]], n1]).sort_values("t").reset_index(drop=True)))
    return out, v

def fit(D, p0, mk):
    p0 = np.asarray(p0, float)
    def fun(p):
        q = np.clip(p, p0-[2, 1.5, 6, 2], p0+[2, 1.5, 6, 2]); c = mk(q); return np.r_[np.nan_to_num(sl.lin(D, [c(x.t.values) for _, x in D])[0], nan=1e3), 20*(p-q)]
    r = least_squares(fun, p0, x_scale=[.05, .1, .2, .1], loss="soft_l1", f_scale=3, max_nfev=12, diff_step=[1e-7, 1e-3, 1e-3, 1e-3]); return 2*r.cost, r.x

def single(p):
    T = nodes(np.exp(p[1]), p[0], np.exp(p[3])); return CubicSpline(T, sl.fspl(np.hypot(np.exp(p[2]), (T-p[0])/np.exp(p[1])), np.exp(p[3]), G))

def job(a):
    s, q, al = a
    try: c, x = min((fit(DATA, P, lambda p: curve(p, s, q, al)) for P in STARTS), key=lambda z: z[0]); return [s, q, al, c, *x]
    except Exception as e: return [s, q, al, np.nan]+[np.nan]*4

if __name__ == "__main__":
    n = sys.argv[1]; t = time.time(); DATA, v = getdata(n); p = v["pfree"]; p = [p[0], p[1], max(p[2], np.log(.02)), p[3]]
    c0, x0 = fit(DATA, p, single); STARTS = [x0]
    a = curve(x0, 60., 1., 0.); b = single(x0); tt = np.linspace(-2, 2, 9)*np.exp(x0[1])+x0[0]      # far, light companion: must match the lens alone
    print(n, "points", sum(len(x) for _, x in DATA), "alone chi2", round(c0, 1), "| largest code mismatch", np.max(abs(a(tt)/b(tt)-1)).round(4), flush=True)
    grid = [(s, q, al) for q in (30., 100., 300.) for s in (1.5, 2.5, 4, 6, 9, 13) for al in np.arange(8)*np.pi/4]
    with Pool(int(sys.argv[2]) if len(sys.argv) > 2 else 4) as P: R = P.map(job, grid, chunksize=2)
    R = pd.DataFrame(R, columns="s q alpha chi2 t0 lte lu0 lrho".split()); R["d"] = R.chi2-c0; os.makedirs("host", exist_ok=True); R.to_csv(f"host/{n}.csv", index=False)
    print("best improvement", R.d.min().round(1), R.loc[R.d.idxmin(), ["s", "q", "alpha"]].round(2).tolist(), "| failed", int(R.chi2.isna().sum()))
    print(R.assign(out=R.d > 25).pivot_table(index="q", columns="s", values="out").round(2).to_string(), "\n", round(time.time()-t), "s", flush=True)
