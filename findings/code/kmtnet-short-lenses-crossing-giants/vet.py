"""Careful fits and break-it tests for short events that seem to show the size of the background star.
Usage: python vet.py NAME[,NAME...] ; needs starts.csv (name,t0,te,u0,rho) and lc/<NAME>/ in the current folder. Writes vet/<NAME>.json"""
import sys, os, json
import numpy as np, pandas as pd
from scipy.optimize import least_squares
from concurrent.futures import ProcessPoolExecutor
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import shortlens as sl
GAM = .45                      # I-band limb darkening of a cool giant (Gamma convention)

def model(x, p, fs):           # p = t0, ln tE, ln u0, ln rho, asymmetry
    p = [p[0], np.clip(p[1], -4, 5), np.clip(p[2], -8, 1), np.clip(p[3], -8, 2.3) if len(p) > 3 else 0, *p[4:]]
    dt = x.t.values-p[0]; a = p[4] if len(p) > 4 else 0
    u = np.hypot(np.exp(p[2]), dt/np.exp(p[1]+a*np.sign(dt)))
    return sl.fspl(u, np.exp(p[3]), GAM) if fs else sl.pspl(u)

def baseline(x):               # total flux of the catalogued star in difference-flux units
    c = np.polyfit(x.f, 10**(-.4*x.m), 1); return c[1]/c[0]

def resid(D, F, p, fs, blend): # blend None = free source and blend flux per camera; number = share of light that is lensed
    if blend is None: return sl.lin(D, [model(x, p, fs) for _, x in D])
    R, C = [], []
    for (l, x), f in zip(D, F):
        w = 1/x.ef.values; m = 1+blend*(model(x, p, fs)-1); y = x.f.values+f
        c = (m*y*w*w).sum()/(m*m*w*w).sum(); R.append((y-c*m)*w); C.append([c*blend, c*(1-blend)-f])
    return np.concatenate(R), C

def fit(D, F, starts, fs=True, blend=None, asym=False):
    best = None
    for s in starts:
        s = list(s[:4 if fs else 3])+([0.] if asym else [])
        def fun(p): return np.nan_to_num(np.concatenate([resid(D, F, p, fs, blend)[0], [20*max(np.log(1e-3)-p[2], 0), 20*max(p[2]-1, 0), 20*max(-4-p[1], 0)]+([20*max(p[3]-np.log(8), 0), 20*max(np.log(1e-3)-p[3], 0)] if fs else [])]), nan=1e3)
        try: r = least_squares(fun, s, x_scale=[.05, .1, .2, .1, .1][:len(s)], loss="soft_l1", f_scale=3, max_nfev=80)
        except Exception: continue
        if best is None or r.cost < best.cost: best = r
    J = best.jac; V = np.linalg.pinv(J.T@J); e = np.r_[np.sqrt(np.abs(np.diag(V))), 0, 0]; q = np.exp([*best.x[1:4], 0][:3])
    out = dict(chi2=2*best.cost, t0=best.x[0], tE=q[0], etE=e[1]*q[0], u0=q[1], eu0=e[2]*q[1], rho=q[2], erho=e[3]*q[2], tstar=q[0]*q[2],
               etstar=q[0]*q[2]*np.sqrt(max(V[1, 1]+V[3, 3]+2*V[1, 3], 0)) if fs else 0)
    if asym: out.update(asym=best.x[4], easym=e[4])
    return out, best.x

def main(n, win=40, sims=16):
    s = pd.read_csv("starts.csv").set_index("name").loc[n]; raw = sl.load("lc/"+n)
    D = sl.renorm(raw, s.t0, 8); keep = [i for i, (l, x) in enumerate(D) if (abs(x.t-s.t0) < win).sum() > 8 and (abs(x.t-s.t0) < 3*max(s.te, 1)).sum() > 2]
    F = [baseline(raw[i][1]) for i in keep]; D = [(D[i][0], D[i][1][abs(D[i][1].t-s.t0) < win].reset_index(drop=True)) for i in keep]
    p0 = [s.t0, np.log(s.te), np.log(max(s.u0, .02)), np.log(s.rho)]
    S = [p0, [p0[0], p0[1]+.2, np.log(.3), p0[3]-.2], [p0[0], p0[1]-.2, np.log(.6), p0[3]+.2]]; o = dict(name=n, npts=sum(len(x) for _, x in D), cams=[l for l, _ in D])
    o["free"], pf = fit(D, F, S); o["noblend"], pn = fit(D, F, S, blend=1.)
    P = S+[[p0[0], p0[1], np.log(u), 0] for u in (.1, .4, .9)]
    o["point_free"], pp = fit(D, F, P, fs=False); o["point_noblend"], _ = fit(D, F, P, fs=False, blend=1.)
    o["asym"], _ = fit(D, F, [pf], asym=True)
    C = resid(D, F, pf, True, None)[1]; o["fs"] = {l: c[0]/(f+c[1]) for (l, _), c, f in zip(D, C, F)}
    r = resid(D, F, pf, True, None)[0]; i = 0; o["chi2_cam"] = {}
    for l, x in D: o["chi2_cam"][l] = [float((np.minimum(r[i:i+len(x)]**2, 25)).sum()), len(x), int((abs(x.t-s.t0) < 2*s.te).sum())]; i += len(x)
    o["site"] = {}
    for c in "ACS":
        j = [i for i, (l, _) in enumerate(D) if l[0] == c]
        if not j: continue
        d, f = [D[i] for i in j], [F[i] for i in j]
        try: a, _ = fit(d, f, [pf], blend=1.); b, _ = fit(d, f, P[:4], fs=False, blend=1.); o["site"][c] = dict(rho=a["rho"], erho=a["erho"], tE=a["tE"], etE=a["etE"], gain=b["chi2"]-a["chi2"])
        except Exception as e: o["site"][c] = repr(e)
    # colour: V light curve predicted from the I-band fit, only its source and blend flux free
    o["V"] = {}
    for l, x in sl.renorm(sl.load("lc/"+n, "V"), s.t0, 8):
        near = abs(x.t-s.t0) < 1.5*s.te*max(1, s.rho)
        if near.sum() < 1: continue
        rr, c = sl.lin([(l, x)], [model(x, pf, True)]); fl = baseline(x); m = near.values
        o["V"][l] = dict(n=int(m.sum()), chi2=float((rr[m]**2).sum()), snr=float(c[0][0]*np.max(model(x, pf, True)-1)/np.median(x.ef)), fs=c[0][0]/(fl+c[0][1]))
    # null test: how much does the star-size fit gain on made-up point-star events with this sampling and noise?
    rng = np.random.default_rng(5); g = []
    for _ in range(sims):
        A = [model(x, pp, False) for _, x in D]; cc = sl.lin(D, A)[1]
        E = [(l, x.assign(f=c[0]*(a-1)+c[1]+x.ef*rng.standard_normal(len(x)))) for (l, x), a, c in zip(D, A, cc)]
        g.append(fit(E, F, [pp], fs=False)[0]["chi2"]-fit(E, F, [[*pp[:3], np.log(max(.5*np.exp(pp[2]), .02))], [*pp[:3], np.log(1.2*np.exp(pp[2]))]])[0]["chi2"])
    o["null_gain_max"] = float(np.max(g)); o["pfree"] = list(pf); o["pnoblend"] = list(pn); o["ppoint"] = list(pp)
    os.makedirs("vet", exist_ok=True); json.dump(o, open(f"vet/{n}.json", "w"), default=float, indent=1); return n

if __name__ == "__main__":
    with ProcessPoolExecutor(os.cpu_count()) as ex:
        for f in [ex.submit(main, n) for n in (sys.argv[1].split(",") if len(sys.argv) > 1 else pd.read_csv("starts.csv").name)]:
            try: print("done", f.result(), flush=True)
            except Exception as e: print("failed", repr(e), flush=True)
