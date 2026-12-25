"""Orbit fits of BD+29 2346 from the tables in this folder. Needs numpy; about five minutes on one core.

  python3 fit_orbit.py            all six fits, rewrites the draws_*.csv files
  python3 fit_orbit.py joint      one fit

joint        Gaia positions + APOGEE + SOPHIE + ELODIE; the size of the star's own orbit is free (kappa)
joint_dark   the same with a companion that gives no light (kappa = 1)
joint_wide   as joint, with every observation that Gaia's main astrometric solution used (gaia_transits_wide.csv)
no_elodie    as joint, without the ELODIE spectrum
gaia_apogee  Gaia positions + APOGEE, kappa free
gaia_only    Gaia positions alone

Times are days from J2017.5 = BJD 2457936.875. Gaia positions are along-scan offsets in mas, one weighted mean per transit.
kappa = a1 / a_phot, the star's orbit over the orbit of the light centre. A companion that shines makes kappa larger than 1.
Priors: flat in ln P, e, time of periastron, ln a_phot, cos i, angles, parallax, zero points and ln of the extra scatters;
kappa flat from 0.2 to 3; APOGEE minus SOPHIE zero point 0.384 +- 0.12 km/s, from other standard stars seen by both.
The single ELODIE spectrum allows a few narrow ranges of the period. To give each its right weight, the fits with "others" are sampled
with SOPHIE only, where the period is broad, and every draw is then weighted by the ELODIE likelihood."""
import csv, math, sys, time
from pathlib import Path
import numpy as np
H = Path(__file__).resolve().parent
YR, AU_YR, T0 = 365.25, 29.784692, 2457936.875
PLX_BIAS = -0.0570476                       # gaia_source.tentative_parallax_bias, subtracted from the parallax
SPOTS, SOPHIE_ERR, ELODIE_ERR = 0.030, 0.036, math.sqrt(.073**2+.030**2+.019**2)      # km/s: spots, season means, scale + spots + error
ZERO = (0.384, 0.12)


def table(name):
    rows = list(csv.DictReader((H/name).open())); return {k: np.array([r[k] for r in rows]) for k in rows[0]}


A, S = table("apogee_visits.csv"), table("sophie_elodie_velocities.csv")
ta, va, ea = (A[k].astype(float) for k in ("t_days", "v_corrected_kms", "e_published_kms"))
ts, vs = S["jd_day"].astype(float)+.5-T0, S["v_published_kms"].astype(float)+S["shift_kms"].astype(float)
to = np.array([ts[S["season"] == k].mean() for k in ("2011", "2012", "2002")]); vo = np.array([vs[S["season"] == k].mean() for k in ("2011", "2012", "2002")])
eo = np.array([SOPHIE_ERR, SOPHIE_ERR, ELODIE_ERR])


def kepler(M, e):
    M = np.mod(M+np.pi, 2*np.pi)-np.pi; E = M+.85*e*np.sign(M)
    for _ in range(60):
        d = (E-e*np.sin(E)-M)/(1-e*np.cos(E)); E = E-d
        if np.abs(d).max() < 1e-11: break
    return E


def velocity(t, P, e, Tp, w, K):
    """Velocity of the star without the systemic part; arguments are columns, t a row."""
    E = kepler(2*np.pi*(t-Tp)/P, e); q = 1-e*np.cos(E)
    return K*((np.cos(E)-e)/q*np.cos(w)-np.sqrt(1-e*e)*np.sin(E)/q*np.sin(w)+e*np.cos(w))


class Fit:                              # "others" = SOPHIE inside the sampler, ELODIE through weight()
    def __init__(s, apogee, others, free_size, gaia="gaia_transits.csv", elodie=True):
        G = table(gaia); s.tg, s.psi, s.pf, s.pos, s.sp = (G[k].astype(float) for k in ("t_days", "scan_angle_rad", "parallax_factor", "position_mas", "error_mas"))
        s.lin = np.c_[np.sin(s.psi), np.cos(s.psi), s.tg/YR*np.sin(s.psi), s.tg/YR*np.cos(s.psi)]          # position and proper motion, integrated out
        s.names = "lnP e Tp lna cosi w O plx lnj".split()+["gamma", "lns"]*apogee+["kappa"]*free_size+["dS"]*others; s.k = {n: i for i, n in enumerate(s.names)}
        s.apogee, s.others, s.elodie = apogee, others, elodie

    def get(s, x, n): return x[:, s.k[n]] if n in s.k else np.ones(len(x))

    def K1(s, x):
        P, e = np.exp(x[:, 0]), x[:, 1]; return s.get(x, "kappa")*AU_YR*np.exp(x[:, 3])/(x[:, 7]-PLX_BIAS)*np.sqrt(1-x[:, 4]**2)/(P/YR)/np.sqrt(1-e*e)

    def weight(s, x):
        if not (s.others and s.elodie): return np.full(len(x), 1/len(x))
        c = lambda v: v[:, None]; r = vo[2]+x[:, s.k["dS"]]-x[:, s.k["gamma"]]-velocity(to[None, 2:], c(np.exp(x[:, 0])), c(x[:, 1]), c(x[:, 2]), c(x[:, 5]), c(s.K1(x)))[:, 0]
        w = np.exp(-.5*(r/eo[2])**2); return w/w.sum()

    def __call__(s, x):
        ok = (x[:, 0] > np.log(800)) & (x[:, 0] < np.log(40000)) & (x[:, 1] > .02) & (x[:, 1] < .985) & (np.abs(x[:, 2]) < 1500) & (np.abs(x[:, 3]) < 5) & (np.abs(x[:, 4]) < 1) & (x[:, 7] > 5) & (x[:, 7] < 20) & (x[:, 8] > np.log(1e-3)) & (x[:, 8] < 0)
        if s.apogee: ok &= (x[:, s.k["lns"]] > np.log(5e-3)) & (x[:, s.k["lns"]] < np.log(2))
        if "kappa" in s.k: ok &= (x[:, s.k["kappa"]] > .2) & (x[:, s.k["kappa"]] < 3)
        out = np.full(len(x), -np.inf)
        if not ok.any(): return out
        x = x[ok]; c = lambda v: v[:, None]; P, e, Tp, w, O, ci, a = np.exp(x[:, 0]), x[:, 1], x[:, 2], x[:, 5], x[:, 6], x[:, 4], np.exp(x[:, 3])
        E = kepler(2*np.pi*(s.tg[None]-c(Tp))/c(P), c(e)); X, Y = np.cos(E)-c(e), np.sqrt(1-c(e)**2)*np.sin(E)
        cw, sw, cO, sO = np.cos(w), np.sin(w), np.cos(O), np.sin(O)
        north = c(a*(cw*cO-sw*sO*ci))*X+c(a*(-sw*cO-cw*sO*ci))*Y; east = c(a*(cw*sO+sw*cO*ci))*X+c(a*(-sw*sO+cw*cO*ci))*Y
        r = s.pos-np.cos(s.psi)*north-np.sin(s.psi)*east-c(x[:, 7])*s.pf; V = s.sp**2+np.exp(2*c(x[:, 8])); W = 1/V
        N = np.einsum("nt,ti,tj->nij", W, s.lin, s.lin); b = np.einsum("nt,ti->ni", W*r, s.lin); z = np.linalg.solve(N, b[..., None])[..., 0]
        L = -.5*((W*r*r).sum(1)-(b*z).sum(1)+np.log(V).sum(1)+np.linalg.slogdet(N)[1])
        if s.apogee:
            K, g = s.K1(x), x[:, s.k["gamma"]]; V = ea**2+np.exp(2*c(x[:, s.k["lns"]])); r = va-c(g)-velocity(ta[None], c(P), c(e), c(Tp), c(w), c(K)); L -= .5*(r*r/V+np.log(V)).sum(1)
        if s.others:
            d = x[:, s.k["dS"]]; r = vo[:2]+c(d)-c(g)-velocity(to[None, :2], c(P), c(e), c(Tp), c(w), c(K)); L -= .5*(r*r/eo[:2]**2).sum(1)+.5*((d-ZERO[0])/ZERO[1])**2
        out[ok] = np.where(np.isfinite(L), L, -np.inf); return out


def sample(f, steps, seed):
    """Affine-invariant ensemble with stretch and differential-evolution moves."""
    rng = np.random.default_rng(seed); d = len(f.names); n = 8*d; h = n//2
    start = dict(lnP=(np.log(2650), .05), e=(.846, .006), Tp=(-514, 1.5), lna=(np.log(2.78), .03), cosi=(-.42, .015), w=(5.252, .03), O=(5.845, .02), plx=(11.247, .008), lnj=(-4.4, .3), gamma=(-.65, .05), lns=(-2.8, .3), kappa=(1, .05), dS=(.38, .05))
    c, w = np.array([start[k] for k in f.names]).T; x = c+w*rng.normal(size=(60*n, d)); lp = f(x); i = np.argsort(-lp)[:30*n]; i = rng.permutation(i)[:n]; x, lp = x[i], lp[i]; keep = []
    for k in range(steps):
        p = rng.permutation(n)
        for a, b in ((p[:h], p[h:]), (p[h:], p[:h])):
            if rng.random() < .5: z = (rng.random(h)+1)**2/2; j = rng.choice(b, h); y = x[j]+z[:, None]*(x[a]-x[j]); q = (d-1)*np.log(z)
            else: j, l = rng.choice(b, h), rng.choice(b, h); y = x[a]+(2.38/math.sqrt(2*d) if rng.random() > .1 else 1)*(x[j]-x[l])+1e-6*rng.normal(size=(h, d)); q = 0
            new = f(y); m = np.log(rng.random(h)) < new-lp[a]+q; x[a[m]], lp[a[m]] = y[m], new[m]
        if k >= .3*steps and k % 20 == 0: keep.append(np.c_[x, lp])
    return np.array(keep), rng


FITS = {"joint": (True, True, True, 6000), "joint_dark": (True, True, False, 3000), "joint_wide": (True, True, True, "gaia_transits_wide.csv", 3000), "no_elodie": (True, True, True, "gaia_transits.csv", False, 3000),
        "gaia_apogee": (True, False, True, 3000), "gaia_only": (False, False, False, 4000)}
if __name__ == "__main__":
    for name in sys.argv[1:] or FITS:
        *how, nout = FITS[name]; f = Fit(*how); t = time.time(); ch, rng = sample(f, 48000 if f.others else 24000, sum(map(ord, name))); m = ch.shape[0]//2; d = len(f.names)
        a, b = (q[..., :-1].reshape(-1, d) for q in (ch[:m], ch[m:])); half = np.abs(a.mean(0)-b.mean(0))/a.std(0); X = ch.reshape(-1, d+1)[:, :-1]; W = f.weight(X)
        note = f"{100*W[np.exp(X[:, 0]) < 2540].sum():.1f}% of the probability below P = 2540 d;" if f.others else ""
        eff = 1/np.sum(W**2); X = X[rng.choice(len(X), nout, replace=False, p=W)]; w = np.degrees(X[:, 5]) % 360
        if name == "gaia_only": w = np.where(np.cos(np.radians(w-300)) < 0, (w+180) % 360, w)      # positions leave omega open by 180 deg; the branch near 300 is written
        out = np.c_[np.exp(X[:, 0]), X[:, 1], X[:, 2], w, np.degrees(np.arccos(X[:, 4])), np.exp(X[:, 3]), X[:, 7]-PLX_BIAS, f.get(X, "kappa")]
        with (H/f"draws_{name}.csv").open("w", newline="") as o:
            c = csv.writer(o, lineterminator="\n"); c.writerow("period_d,eccentricity,t_periastron_d,omega_deg,inclination_deg,a_phot_mas,parallax_mas,kappa".split(","))
            for r in out: c.writerow([f"{r[0]:.1f}", f"{r[1]:.4f}", f"{r[2]:.2f}", f"{r[3]:.2f}", f"{r[4]:.2f}", f"{r[5]:.4f}", f"{r[6]:.4f}", f"{r[7]:.4f}"])
        pc = lambda v: np.percentile(v, [16, 50, 84]); print(f"{name:12s} {time.time()-t:4.0f} s, {len(W)} draws worth {eff:.0f}, halves differ by at most {half.max():.3f} sigma; {note}", "  ".join(f"{n} {q[1]:.4f} +- {(q[2]-q[0])/2:.4f}" for n, q in zip("P e Tp omega i a_phot plx kappa".split(), map(pc, out.T))), flush=True)
