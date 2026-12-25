"""Gaia DR4 4557113343632888704: lightest companion allowed by any orbit with P < 300 yr, and stability tests.

Usage: python3 analyze.py DIR     (DIR holds EPOCH_ASTROMETRY.csv, see README.md; needs numpy, scipy, orbit.py)
Writes results.json, the source of every refit number in the entry.
"""
import csv, json, sys
import numpy as np
import orbit

BIAS, MG_HOST, M1_REF = -0.053420, 5.571, 0.9087   # DR4 tentative_parallax_bias (mas); absolute G; host mass (Msun)
csv.field_size_limit(10**8)

# MS G-band absolute magnitude -> mass (Pecaut & Mamajek style, solar metallicity)
MG=np.array([-1.0,0.6,1.3,1.8,2.3,2.7,3.2,3.6,4.1,4.45,4.7,5.0,5.4,5.8,6.3,7.0,7.6,8.1,8.8,9.4,10.1,11.0,11.9,13.0,14.3])
MM=np.array([4.7,2.75,2.05,1.88,1.75,1.61,1.46,1.33,1.18,1.08,1.02,.98,.93,.88,.82,.73,.68,.64,.57,.5,.43,.32,.23,.16,.11])
mass=lambda g:np.interp(g,MG,MM); lumG=lambda m:10**(-.4*np.interp(m,MM[::-1],MG[::-1]))
def amrf_max(m1,pair):
    q=np.linspace(.02,2 if pair else 1,400); m2=q*m1
    L=(2*lumG(m2/2) if pair else lumG(m2))/lumG(m1); L=np.where(m2>(2 if pair else 1)*m1*1.0001,np.inf,L)
    f=L/(1+L); A=q/(1+q)**(2/3)*(1-f*(1+q)/q); return np.nanmax(np.abs(np.where(np.isfinite(A),A,0)))
def m2dark(fm,m1):
    m2=np.full_like(fm,1.); 
    for _ in range(200): m2=(fm*(m1+m2)**2)**(1/3)
    return m2
def siglnf(A,w,p,bias,k):
    """1-sigma error of ln(mass function) from the linear parameters (parallax and Thiele-Innes terms) at fixed P, e, Tp."""
    C=np.linalg.pinv((A*w[:,None]).T@(A*w[:,None]))*k; g=np.zeros(len(p)); g[2]=-3/(p[2]-bias); a0=orbit.campbell(*p[5:9])[0]
    for j in range(5,9):
        q=p.copy(); h=1e-4*a0; q[j]+=h; g[j]=3*np.log(orbit.campbell(*q[5:9])[0]/a0)/h
    return float(np.sqrt(g@C@g))
def floor(d,o,bias,M1,n=9000,seed=1):
    """Lightest dark companion allowed at 2 and 3 sigma over all orbits with P<300 yr (profile likelihood explored by MCMC)."""
    rng=np.random.default_rng(seed); w=1/d['s']; k=max(1.,o['chi2']/(len(w)-12)); S=[]
    def ev(q):
        P,e,Tp=np.exp(q[0]),q[1],q[2]
        if not(0<=e<.99 and .5<P<300): return np.inf,None
        A=np.hstack([orbit.base(d),orbit.orbit_cols(d,P,e,Tp)]); p,c=orbit.lsq(A,d['y'],w); a,i=orbit.campbell(*p[5:9]); pc=p[2]-bias
        return c/k,((a/pc)**3/P**2 if pc>0 else np.inf,P,e,i,siglnf(A,w,p,bias,k) if pc>0 else 0.)
    starts=[(np.log(o['P']),o['e'],o['Tp'])]
    for P0,e0 in((30,.6),(80,.8)):
        b=min(((ev((np.log(P0),e0,t))[0],t) for t in np.arange(-12,12,.25))); starts.append((np.log(P0),e0,b[1]))
    for q in starts:
        q=np.array(q); c,x=ev(q); V=np.diag([.05,.03,.05])**2; ch=[]
        for j in range(n//3):
            if j in(300,700,1200,1800): V=np.cov(np.array(ch[j//2:]).T)*1.9+1e-8*np.eye(3)
            t=rng.multivariate_normal(q,V); ct,xt=ev(t)
            if np.log(rng.random())<(c-ct)/2: q,c,x=t,ct,xt
            ch.append(q)
            if x: S.append((c,)+x)
    S=np.array(S); m=S[:,0].min(); out={}
    for s,dc in((1,1),(2,4),(3,9)):
        g=S[S[:,0]<m+dc]; out[f'f{s}']=float((g[:,1]*np.exp(-g[:,5]*np.sqrt(m+dc-g[:,0]))).min()); out[f'P{s}']=[float(g[:,2].min()),float(g[:,2].max())]
    b=S[S[:,0].argmin()]; out.update(fbest=float(b[1]),Pbest=float(b[2]),ebest=float(b[3]),ibest=float(b[4]))
    for s in(1,2,3): out[f'A{s}']=(out[f'f{s}']/M1)**(1/3); out[f'M{s}']=float(m2dark(np.array([out[f'f{s}']]),np.array([M1]))[0])
    out['Mbest']=float(m2dark(np.array([out['fbest']]),np.array([M1]))[0]); out['lim']=float(amrf_max(M1,1)); return out


def need(f, m1, beta):
    """Total companion mass needed for mass function f if it emits a fraction beta of the light (inf: impossible)."""
    x = np.linspace(.05, 8, 16000)
    y = np.where(x / (m1 + x) > beta, (x / (m1 + x) - beta) ** 3 * (m1 + x), 0)
    h = np.flatnonzero(y >= f)
    return float(x[h[0]]) if len(h) else np.inf


def light(*ms):
    l = sum(10 ** (-.4 * (float(np.interp(m, MM[::-1], MG[::-1])) - MG_HOST)) for m in ms)
    return l / (1 + l)


def main(D):
    d = orbit.reduce_epochs(list(csv.DictReader(open(D + "/EPOCH_ASTROMETRY.csv"))))
    t, w = d["t"] + 2017.5, 1 / d["s"]
    keys = ("M1", "M2", "M3", "A3", "lim", "P2", "Mbest", "Pbest", "ebest", "f3")
    def run(m, bias=BIAS, n=20000, seed=1):
        dd = {k: x[m] for k, x in d.items()}
        r = floor(dd, orbit.fit(dd), bias, M1_REF, n=n, seed=seed)
        return {k: r[k] for k in keys} | {"transits": int(m.sum()), "margin": r["A3"] / r["lim"]}
    all_ = np.ones(len(t), bool)
    R = dict(note="M1, M2, M3 = companion mass floors at 1, 2, 3 sigma (Msun); margin = 3-sigma AMRF / inner-pair limit",
             main=run(all_, n=60000), seeds=[run(all_, n=60000, seed=s) for s in (2, 3)], no_bias=run(all_, bias=0, n=60000))
    k = np.arange(len(t)) % 2 == 0
    R["splits"] = {"even": run(k), "odd": run(~k)} | {f"without_{y}": run(np.floor(t) != y) for y in range(2014, 2020)}
    o = orbit.fit(d)
    A = np.hstack([orbit.base(d), orbit.orbit_cols(d, o["P"], o["e"], o["Tp"])])
    p, c = orbit.lsq(A, d["y"], w)
    kk = max(1, c / (len(t) - 12))
    R["red_chi2"] = c / (len(t) - 12)
    R["dbic"] = {nm: (orbit.lsq(orbit.base(d, q), d["y"], w)[1] - c) / kk - (12 - (3 + 2 * q)) * np.log(len(t)) for q, nm in ((1, "single"), (2, "accel"), (3, "jerk"))}
    p3 = orbit.lsq(orbit.base(d, 3), d["y"], w)[0]
    R["acceleration_AU_yr2"] = float(2 * np.hypot(p3[5], p3[6]) / (p3[2] - BIAS))
    f3, R["ordinary_companions"] = R["main"]["f3"], {}
    for m1 in (.68, .82, .91, 1.04):
        ms = np.arange(.2, m1 + .001, .02)
        R["ordinary_companions"][str(m1)] = dict(dark_floor=need(f3, m1, 0), one_star=min(need(f3, m1, light(m)) / m for m in ms),
            pair=min(need(f3, m1, light(a, b)) / (a + b) for a in ms[::2] for b in ms[::2] if b <= a))
    # measured motion after removing position, proper motion and parallax of a jerk fit: deviations from a straight line
    r = d["y"] - orbit.base(d, 3) @ p3
    S0, C0, u = np.sin(d["psi"]), np.cos(d["psi"]), d["t"]
    X, Y = p3[5] * u**2 + p3[7] * u**3, p3[6] * u**2 + p3[8] * u**3
    R["points"] = [[round(float(a), 3), round(float(b), 3)] for a, b in zip(X + r * S0, Y + r * C0)]
    g = np.linspace(u.min(), u.max(), 80)
    R["curve"] = [[round(float(a), 3), round(float(b), 3)] for a, b in zip(p3[5] * g**2 + p3[7] * g**3, p3[6] * g**2 + p3[8] * g**3)]
    json.dump(R, open("results.json", "w"), indent=1, default=float)
    print(json.dumps({k: v for k, v in R.items() if k not in ("points", "curve")}, default=float))


main(sys.argv[1])
