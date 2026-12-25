"""How often would an unrelated companion follow Gaia's prediction for BD+29 2346 as closely as the measured velocities do? Needs numpy; half a minute.

Ten million stellar companions: log-normal periods of Sun-like binaries (mean log P 5.03, width 2.28, 100 d to 1e8 d), mass ratios 0.08 to 1 and
eccentricities 0 to 0.9 with equal chance, random orientation and phase, host 0.88 solar masses. Each is "observed" on our dates with our errors.
A match is a chi2 inside the 95% range against Gaia's prediction, with a free constant; Gaia's own uncertainty is included.
The question of the entry is the last line of each block: among companions whose velocity drops by as much as ours (within 20%), how many match?"""
import csv, json, math
import numpy as np
import fit_orbit as F
rng = np.random.default_rng(20); FLOOR = 0.072          # km/s, scatter of single visits of quiet G dwarfs on the same plates
D = {k: np.array([float(r[k]) for r in csv.DictReader((F.H/"draws_gaia_only.csv").open())]) for k in ("period_d", "eccentricity", "t_periastron_d", "omega_deg", "inclination_deg", "a_phot_mas", "parallax_mas")}
t = np.r_[F.ta, F.to]; v = np.r_[F.va, F.vo+F.ZERO[0]]; c = lambda x: x[:, None]
P, e = D["period_d"], D["eccentricity"]; K = F.AU_YR*D["a_phot_mas"]/D["parallax_mas"]*np.sin(np.radians(D["inclination_deg"]))/(P/F.YR)/np.sqrt(1-e*e)
V = F.velocity(t[None], c(P), c(e), c(D["t_periastron_d"]), c(np.radians(D["omega_deg"])), c(K))
C = np.diag(np.r_[np.hypot(F.ea, FLOOR), F.eo]**2); C[16:, 16:] += F.ZERO[1]**2
LIMIT = {16: 24.996, 19: 28.869}                        # 95% points of chi2 for 15 and 18 degrees of freedom


def setup(n):
    A = V[:, :n]-V[:, :n].mean(1, keepdims=True); Ci = np.linalg.inv(C[:n, :n]+np.cov(A.T)); o = np.ones(n); return V[:, :n].mean(0), Ci-np.outer(Ci@o, o@Ci)/(o@Ci@o)


chi2 = lambda r, W: np.einsum("...i,ij,...j->...", r, W, r); sets = {n: setup(n) for n in (16, 19)}; L = np.linalg.cholesky(C); drop = v[:5].mean()-v[15]; count = {n: [0, 0, 0, 0] for n in sets}
for _ in range(200):
    N = 50000; p = 10**rng.normal(5.03, 2.28, 5*N); p = p[(p > 100) & (p < 1e8)][:N]; q, ec, si = rng.uniform(.08, 1, N), rng.uniform(0, .9, N), np.sqrt(1-rng.uniform(-1, 1, N)**2)
    k = 212.91*.88*q*si*(.88*(1+q))**(-2/3)*p**(-1/3)/np.sqrt(1-ec*ec)
    S = F.velocity(t[None], c(p), c(ec), c(rng.uniform(0, 1, N)*p), c(rng.uniform(0, 2*np.pi, N)), c(k))+rng.normal(size=(N, 19))@L.T; like = np.abs((S[:, :5].mean(1)-S[:, 15])/drop-1) < .2
    for n, (mu, W) in sets.items(): m = chi2(S[:, :n]-mu, W) < LIMIT[n]; b = count[n]; b[0] += N; b[1] += int(m.sum()); b[2] += int(like.sum()); b[3] += int((m & like).sum())
out = {}
for n, name in ((16, "APOGEE"), (19, "APOGEE, SOPHIE, ELODIE")):
    b = count[n]; out[name] = dict(chi2_measured=round(float(chi2(v[:n]-sets[n][0], sets[n][1])), 2), degrees_of_freedom=n-1, simulated=b[0], match=b[1], share_match=b[1]/b[0], drop_like_ours=b[2], drop_like_ours_and_match=b[3], share_of_those=b[3]/b[2]); print(name, out[name])
json.dump(out, (F.H/"chance_match.json").open("w"), indent=1)
