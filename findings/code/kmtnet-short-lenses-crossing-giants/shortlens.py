
"""Fit very short microlensing events in KMTNet pySIS light curves, allowing for the size of the background star.
Times are HJD-2450000. Flux = -(difference flux); each camera/field gets its own source and blend flux."""
import glob, os, re, warnings
import numpy as np, pandas as pd
from scipy.optimize import least_squares
warnings.filterwarnings("ignore")

def pspl(u):
    u2 = u*u
    return (u2+2)/np.sqrt(u2*(u2+4))

_x, _w = np.polynomial.legendre.leggauss(48)
def fspl(u, rho, gamma=0.0, nr=1):
    """Point lens, disc source of radius rho (Einstein units). gamma = linear limb darkening (Gamma convention)."""
    u = np.maximum(np.atleast_1d(np.abs(u)).astype(float), 1e-7)
    far = u > 8*rho+0
    out = np.empty_like(u); out[far] = pspl(u[far])*(1+0)  # finite-size correction below 1e-3 out here
    v = u[~far]
    if len(v) == 0: return out
    def disc(v, r):      # flux inside uniform disc radius r (divided by pi)
        res = np.empty_like(v); g = lambda q: q*np.sqrt(q*q+4)
        i = v <= r
        th = np.pi*(_x+1)/2
        a = v[i][:, None]; d = np.sqrt(r*r-(a*np.sin(th))**2)
        res[i] = (np.pi/2*_w*g(a*np.cos(th)+d)).sum(1)/np.pi
        a = v[~i][:, None]; tm = np.arcsin(r/a)
        s = np.sin(np.pi*_x/2); th = tm*s; jac = tm*np.pi/2*np.cos(np.pi*_x/2)
        d = np.sqrt(np.maximum(r*r-(a*np.sin(th))**2, 0)); c = a*np.cos(th)
        res[~i] = (_w*jac*.5*(g(c+d)-g(np.maximum(c-d, 0)))).sum(1)/np.pi
        return res
    if gamma == 0:
        out[~far] = disc(v, rho)/rho**2
    else:                # rings, weights 1-gamma(1-1.5 mu)
        e = rho*np.sqrt(1-np.linspace(1, 0, 13)**2); F = [np.zeros_like(v)]+[disc(v, r) for r in e[1:]]
        tot = 0; nrm = 0
        for j in range(12):
            mu = np.sqrt(np.clip(1-((e[j]**2+e[j+1]**2)/2)/rho**2, 0, 1)); s = 1-gamma*(1-1.5*mu)
            tot = tot+s*(F[j+1]-F[j]); nrm += s*(e[j+1]**2-e[j]**2)
        out[~far] = tot/nrm
    return out

def load(d, band="I"):
    out = []
    for f in sorted(glob.glob(f"{d}/*_{band}.pysis")):
        try: a = pd.read_csv(f, sep=r"\s+", comment="#", header=None).values.astype(float)
        except Exception: continue
        if a.ndim < 2 or len(a) < 20: continue
        t = a[:, 0] - (2450000 if a[0, 0] > 2e6 else 0); t = np.where(t > 5e4, t-50000+.5, t)
        x = pd.DataFrame(dict(t=t, f=-a[:, 1], ef=a[:, 2], m=a[:, 3], fw=a[:, 5])).replace([np.inf, -np.inf], np.nan).dropna()
        x = x[(x.ef > 0)]
        if len(x) < 20: continue
        x = x[(x.fw <= np.percentile(x.fw, 93)) & (x.ef < 5*np.median(x.ef))].sort_values("t").reset_index(drop=True)
        out.append((os.path.basename(f)[3:-len("_I.pysis")], x))
    return out

def renorm(D, t0, w):
    """Scale errors so that nightly-detrended scatter away from the event has chi2/dof 1; clip wild points."""
    out = []
    for l, x in D:
        o = x[abs(x.t-t0) > w]
        if len(o) < 20: o = x
        med = np.median(o.f); r = (o.f-med)/o.ef; k = max(1.4826*np.median(abs(r-np.median(r))), 1)
        x = x.assign(ef=np.sqrt((x.ef*k)**2))
        bad = (abs(x.t-t0) > w) & (abs(x.f-med) > 5*x.ef)
        out.append((l, x[~bad].reset_index(drop=True)))
    return out

def lin(D, A):
    res, co = [], []
    for (l, x), a in zip(D, A):
        w = 1/x.ef.values; M = np.c_[a-1, np.ones(len(a))]*w[:, None]; y = x.f.values*w
        c = np.linalg.lstsq(M, y, rcond=None)[0]
        if c[0] < 0: c = np.array([0, (y*w).sum()/(w*w).sum()])
        res.append(y-M@c); co.append(c)
    return np.concatenate(res), co

def mags(D, p, kind):
    t0, te = p[0], np.exp(p[1])
    if kind == "bell": return [1+np.exp(-.5*((x.t.values-t0)/te)**2) for _, x in D]
    u0 = np.exp(p[2]); out = []
    for _, x in D:
        u = np.hypot(u0, (x.t.values-t0)/te)
        out.append(pspl(u) if kind == "ps" else fspl(u, np.exp(p[3])))
    return out

def fit(D, kind, starts, nfev=60):
    def fun(p):
        r = lin(D, mags(D, p, kind))[0]; z = [max(abs(p[0]-starts[0][0])-3, 0)*50, max(-4-p[1], 0)*50]
        if kind != "bell": z += [20*max(p[2]-np.log(2.5), 0), 20*max(np.log(1e-3)-p[2], 0)]
        if kind == "fs": z += [20*max(p[3]-np.log(8), 0), 20*max(np.log(1e-3)-p[3], 0)]
        return np.nan_to_num(np.r_[r, z], nan=1e3)
    best = None
    for s in starts:
        try: r = least_squares(fun, np.asarray(s, float), loss="soft_l1", f_scale=3, x_scale=np.r_[.1, np.full(len(s)-1, .3)], max_nfev=nfev)
        except Exception: continue
        if best is None or r.cost < best.cost: best = r
    return best
