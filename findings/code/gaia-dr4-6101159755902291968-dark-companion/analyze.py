"""Gaia DR4 6101159755902291968: orbit, companion-mass posterior and impostor tests.

Usage: python3 analyze.py DIR
DIR holds the ESA DataLink CSVs EPOCH_ASTROMETRY.csv and EPOCH_PARAMETERS_RVS_SINGLE.csv
(see README.md). Needs numpy, scipy, and orbit.py / rv.py next to this file.
Every number quoted in the entry comes from results.json, written by this script.
"""
import csv, json, sys
import numpy as np
import orbit, rv

BIAS, ZP_ERR = -0.060438, 0.010          # DR4 tentative_parallax_bias (mas); assumed extra zero-point error
G, AG = 12.810742, 0.1253                # DR4 G; GSP-Phot A_G
M1S = (1.0, 1.15, 1.24, 1.36)            # low check; DR4 nss_masses; DR4 FLAME; photometric MS relation
csv.field_size_limit(10**8)


def m2dark(f, m1):
    m = np.ones_like(np.asarray(f, float))
    for _ in range(200):
        m = (f * (m1 + m) ** 2) ** (1 / 3)
    return m


def linear(d, w, P, e, Tp):
    A = np.hstack([orbit.base(d), orbit.orbit_cols(d, P, e, Tp)])
    p, chi2 = orbit.lsq(A, d["y"], w)
    return A, p, chi2


def main(D):
    rng = np.random.default_rng(1)
    d = orbit.reduce_epochs(list(csv.DictReader(open(D + "/EPOCH_ASTROMETRY.csv"))))
    v = orbit.vet(d, None, nboot=200)
    R = dict(transits=len(d["y"]), cycles=v["cycles"], blind=dict(P_d=v["P"] * 365.25, e=v["e"], inc=v["inc"], a0=v["a0"], plx=v["plx"]),
             red_chi2=v["red_chi2"], boot_same_period=v["boot_P"], dbic={k: v["dbic_" + k] for k in ("single", "accel", "jerk")})
    # Posterior: Metropolis in (lnP, e, Tp); linear parameters marginalised and then drawn exactly
    infl = max(1.0, np.sqrt(v["red_chi2"]))
    w = 1 / d["s"] / infl

    def lnp(q):
        P, e, Tp = np.exp(q[0]), q[1], q[2]
        if not (0 <= e < 0.98 and 1 < P < 30):
            return -np.inf, None
        A, p, c = linear(d, w, P, e, Tp)
        H = (A * w[:, None]).T @ (A * w[:, None])
        return -c / 2 - np.linalg.slogdet(H)[1] / 2, (p, H)

    q = np.array([np.log(v["P"]), v["e"], v["Tp"]])
    L, st = lnp(q)
    C, chain, S = np.diag([.03, .01, .02]) ** 2, [], []
    for k in range(60000):
        if k in (2000, 5000, 10000):
            C = np.cov(np.array(chain[k // 2:]).T) * 2.38**2 / 3 + 1e-12 * np.eye(3)
        t = rng.multivariate_normal(q, C)
        Lt, stt = lnp(t)
        if np.log(rng.random()) < Lt - L:
            q, L, st = t, Lt, stt
        chain.append(q)
        if k >= 15000 and k % 5 == 0:
            p = rng.multivariate_normal(st[0], np.linalg.inv(st[1]))
            a, i = orbit.campbell(*p[5:9])
            S.append((np.exp(q[0]), q[1], a, i, p[2]))
    S = np.array(S)
    z = np.random.default_rng(2).normal(0, ZP_ERR, len(S))
    pc = {"corrected": S[:, 4] - BIAS + z, "raw": S[:, 4] + z}
    pct = lambda x: [round(float(y), 4) for y in np.percentile(x, [.135, 2.275, 15.87, 50, 84.13, 97.725])]
    R["percentiles"] = "0.135, 2.275, 15.87, 50, 84.13, 97.725"
    R["posterior"] = dict(P_d=pct(S[:, 0] * 365.25), e=pct(S[:, 1]), a0=pct(S[:, 2]), inc=pct(S[:, 3]), plx=pct(S[:, 4]))
    half = len(S) // 2
    for nm, x in pc.items():
        f = (S[:, 2] / x) ** 3 / S[:, 0] ** 2
        R["f_" + nm] = pct(f)
        R["f_halves_" + nm] = [round(float(np.median(y)), 4) for y in (f[:half], f[half:])]
        R["M2_" + nm] = {str(m): pct(m2dark(f, m)) for m in M1S}
        R["P_M2_gt_1.38_" + nm] = {str(m): round(float(np.mean(m2dark(f, m) > 1.38)), 4) for m in M1S}
    f0 = R["f_corrected"][0]             # impostor tests use the 3-sigma LOW mass function
    # split-transit refits
    n = np.arange(len(d["y"]))
    R["splits"] = {}
    for nm, m in (("even", n % 2 == 0), ("odd", n % 2 == 1)):
        o = orbit.fit({k: x[m] for k, x in d.items()})
        R["splits"][nm] = dict(P_d=o["P"] * 365.25, e=o["e"], f_raw_plx=o["fm"])
    # Impostors: companion mass needed if it emits a fraction beta of the total light
    MG = G - AG + 5 * np.log10((v["plx"] - BIAS) / 100)
    R["host_MG"] = MG
    ms = np.array([.11,.16,.23,.32,.43,.5,.57,.64,.68,.73,.82,.88,.93,.98,1.02,1.08,1.18])
    mg = np.array([14.3,13,11.9,11,10.1,9.4,8.8,8.1,7.6,7,6.3,5.8,5.4,5,4.7,4.45,4.1])
    lum = lambda m: 10 ** (-.4 * (np.interp(m, ms, mg) - MG))   # relative to all light seen

    def need(m1, beta):   # total companion mass solving f = (m2/(m1+m2) - beta)^3 (m1+m2)
        x = np.linspace(.05, 6, 60000)
        y = (x / (m1 + x) - beta) ** 3 * (m1 + x)
        hit = np.flatnonzero((y >= f0) & (x / (m1 + x) > beta))
        return float(x[hit[0]]) if len(hit) else np.inf   # inf: impossible at any mass
    R["one_MS_star"], R["equal_MS_pair"], R["WD_plus_dwarf"] = {}, {}, {}
    for m1 in M1S:
        # smallest (mass needed / mass available); above 1 means it cannot explain the orbit
        R["one_MS_star"][str(m1)] = min(need(m1, float(lum(m))) / m for m in np.arange(.2, 1.18, .02))
        R["equal_MS_pair"][str(m1)] = min(need(m1, min(.95, 2 * float(lum(m)))) / (2 * m) for m in np.arange(.2, 1.18, .02))
        ok = [(round(float(m), 2), round(need(m1, float(lum(m))) - m, 2)) for m in np.arange(.12, .92, .1)]
        R["WD_plus_dwarf"][str(m1)] = [dict(dwarf=a, dark_mass_needed=b) for a, b in ok]
    # RVs
    t, vv, e = rv.load(list(csv.DictReader(open(D + "/EPOCH_PARAMETERS_RVS_SINGLE.csv"))))
    k = rv.test(v, v["plx"] - BIAS, t, vv, e)
    R["rv"] = {a: float(b) for a, b in k.items()}
    R["rv"]["median_err"] = float(np.median(e))
    a_au = v["a0"] / (v["plx"] - BIAS)
    R["rv"]["K_dark_kms"] = 29.785 * a_au * np.sin(np.radians(v["inc"])) / v["P"] / np.sqrt(1 - v["e"] ** 2)
    R["next_periastra"] = [2017.5 + v["Tp"] + j * v["P"] for j in (0, 1, 2)]
    # plot data: orbital part of each transit, projected on the scan direction
    A, p, _ = linear(d, 1 / d["s"], v["P"], v["e"], v["Tp"])
    M = A[:, 5:] @ p[5:]
    R["residual_rms_mas"] = float(np.std(d["y"] - A @ p))
    R["plot"] = [[round(float(a), 5), round(float(b), 4), round(float(c), 4), round(float(s), 4)] for a, b, c, s in zip(d["t"] + 2017.5, M + d["y"] - A @ p, M, d["s"])]
    # sky-plane version: orbit position plus the measured residual, placed along the scan direction
    S0, C0 = np.sin(d["psi"]), np.cos(d["psi"])
    def sky(tt):
        q = dict(t=tt, psi=np.full(len(tt), np.pi / 2))
        X = orbit.orbit_cols(q, v["P"], v["e"], v["Tp"]) @ p[5:9]
        q["psi"] = np.zeros(len(tt))
        return X, orbit.orbit_cols(q, v["P"], v["e"], v["Tp"]) @ p[5:9]
    x, yy = sky(d["t"])
    r = d["y"] - A @ p
    R["sky_points"] = [[round(float(a), 3), round(float(b), 3)] for a, b in zip(x + r * S0, yy + r * C0)]
    M_ = np.linspace(0, 1, 121)
    E_ = 2 * np.pi * M_                     # uniform in eccentric anomaly for a smooth curve
    tc = v["Tp"] + v["P"] * (E_ - v["e"] * np.sin(E_)) / (2 * np.pi)
    R["sky_curve"] = [[round(float(a), 3), round(float(b), 3)] for a, b in zip(*sky(tc))]
    json.dump(R, open("results.json", "w"), indent=1, default=float)
    print(json.dumps({k: x for k, x in R.items() if k not in ("plot", "sky_points", "sky_curve")}, indent=None, default=float))


main(sys.argv[1])
