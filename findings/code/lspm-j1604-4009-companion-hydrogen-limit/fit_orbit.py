#!/usr/bin/env python3
"""Joint orbit of LSPM J1604+4009: Gaia DR4 epoch astrometry, Gaia's own velocities and APOGEE visits.

  python3 fit_orbit.py            a few minutes; needs numpy
Four fits: all data, companion dark; all data, its light left free; Gaia alone, companion dark; Gaia's positions and APOGEE
without Gaia's velocities, light left free. Writes draws_*.csv and fit_results.json next to this file.
  python3 fit_orbit.py common     the first two fits with the APOGEE velocities of apogee_common_velocities.csv instead of the pipeline's;
writes draws_dark_common.csv, draws_light_free_common.csv and fit_results_common.json.

Conventions: times are days from J2017.5 (BJD 2457936.875). omega is the star's argument of periastron, so that
v = gamma + K [cos(f + omega) + e cos(omega)]. The photocentre moves on an ellipse with semi-major axis a0 = r * a1 * parallax:
r = 1 for a dark companion, r < 1 if the companion gives light. a1 (au) is the star's own orbit, and K follows from a1.
Free parameters (flat priors): P, Tp, e, omega, cos i, node, ln a1, parallax, two velocity zero points (APOGEE, Gaia),
extra scatter of the along-scan positions and of Gaia's velocities, and r where the light is free. The extra scatter of the
APOGEE visits is log-normal around 0.2 km/s, because four visits cannot fix it. Position and proper motion are solved analytically.
"""
import csv
import json
import sys
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
T0, YEAR, MJUP = 2457936.875, 365.25, 1047.5655            # Jupiter masses per solar mass
GM, AU, DAY = 1.32712440018e20, 1.495978707e11, 86400.0
KFAC = 2 * np.pi * AU / DAY / 1e3                          # km/s for a [au] / P [d]
M1, M1_ERR = 0.229, 0.006                                  # host mass, solar masses (its K magnitude, Mann et al. 2019)
FLOOR = 0.2                                                # km/s, scatter assumed for APOGEE velocities of so cool a star
LIMITS = (70.2, 73.4, 76.5, 78.5)                               # published hydrogen-burning limits, Jupiter masses (see results.json)
NAMES = ["P", "Tp", "e", "omega", "cosi", "node", "ln_a1", "plx", "gamma_apogee", "gamma_gaia", "ln_s_apogee", "s_gaia", "s_al", "r"]


def table(name):
    with open(HERE / name, newline="") as f:
        return list(csv.DictReader(f))


def column(rows, key):
    return np.array([float(r[key]) for r in rows])


def kepler(M, e):
    M = np.mod(M + np.pi, 2 * np.pi) - np.pi
    E = M + 0.85 * e * np.sign(M)
    for _ in range(50):
        s, c = np.sin(E), np.cos(E)
        f, g = E - e * s - M, 1 - e * c
        d = f / (g - 0.5 * f * e * s / g)
        E = E - d
        if np.max(np.abs(d)) < 1e-11:
            break
    return E


def velocity(t, P, Tp, e, w, K):
    """radial velocity without the zero point; the arguments broadcast"""
    E = kepler(2 * np.pi * (t - Tp) / P, e)
    d = 1 - e * np.cos(E)
    c, s = (np.cos(E) - e) / d, np.sqrt(1 - e * e) * np.sin(E) / d
    return K * (np.cos(w) * (c + e) - np.sin(w) * s)


def k_of(a1, sini, P, e):
    return KFAC * a1 * sini / (P * np.sqrt(1 - e * e))


def companion_mass(P, K, e, sini, m1):
    """companion mass in Jupiter masses from (m2 sin i)^3 / (m1 + m2)^2 = mass function"""
    f = (K * 1e3) ** 3 * P * DAY * (1 - e * e) ** 1.5 / (2 * np.pi * GM)
    m = (f * m1 ** 2) ** (1 / 3.0) / sini
    for _ in range(60):
        g = (m * sini) ** 3 - f * (m1 + m) ** 2
        m = m - g / (3 * m * m * sini ** 3 - 2 * f * (m1 + m))
    return m * MJUP


def thiele_innes(a0, w, W, ci):
    cw, sw, cW, sW = np.cos(w), np.sin(w), np.cos(W), np.sin(W)
    return a0 * (cw * cW - sw * sW * ci), a0 * (cw * sW + sw * cW * ci), a0 * (-sw * cW - cw * sW * ci), a0 * (-sw * sW + cw * cW * ci)


class Data:
    def __init__(self, common=False):
        r = table("gaia_transits.csv")
        self.t, self.psi, self.f, self.w, self.s = (column(r, k) for k in ("t_days_from_J2017.5_TCB", "scan_angle_rad", "parallax_factor_al", "position_al_mas", "error_mas"))
        S, C, T = np.sin(self.psi), np.cos(self.psi), self.t / YEAR
        self.S, self.C, self.lin = S, C, np.stack([S, C, T * S, T * C], 1)      # position and proper motion
        r = [q for q in table("gaia_velocities.csv") if q["used_by_gaia"] == "1"]
        self.tr, self.yr, self.sr = column(r, "t_days_from_J2017.5"), column(r, "v_kms"), column(r, "e_v_kms")
        r = table("apogee_visits.csv")
        self.ta, self.ya, self.sa = column(r, "t_days_from_J2017.5_TCB"), column(r, "v_kms"), column(r, "e_v_kms")
        if common:
            c = table("apogee_common_velocities.csv")
            assert [q["mjd"] for q in r] == [q["mjd"] for q in c]
            self.ya = column(c, "v_common_kms")
        self.orbit = json.loads((HERE / "gaia_dr4_orbit.json").read_text())
        self.bias = self.orbit["tentative_parallax_bias"]

    def lnl(self, p, gaia_v=True, apogee=True):
        P, Tp, e, w, ci, W, la, plx, ga, gr, ls, sr, sj, r = p.T
        a1, si = np.exp(la), np.sqrt(1 - ci * ci)
        K = k_of(a1, si, P, e)
        A, B, F, G = thiele_innes(r * a1 * plx, w, W, ci)
        E = kepler(2 * np.pi * (self.t[None] - Tp[:, None]) / P[:, None], e[:, None])
        X, Y = np.cos(E) - e[:, None], np.sqrt(1 - e * e)[:, None] * np.sin(E)
        q = self.w - (plx[:, None] + self.bias) * self.f - (B[:, None] * X + G[:, None] * Y) * self.S - (A[:, None] * X + F[:, None] * Y) * self.C
        V = 1 / (self.s ** 2 + sj[:, None] ** 2)
        N = np.einsum("ki,kj,wk->wij", self.lin, self.lin, V)
        b = np.einsum("ki,wk,wk->wi", self.lin, V, q)
        L = -0.5 * (np.sum(V * q * q, 1) - np.sum(b * np.linalg.solve(N, b[..., None])[..., 0], 1) + np.linalg.slogdet(N)[1] - np.sum(np.log(V), 1))
        for use, t, y, s2, g in ((gaia_v, self.tr, self.yr, self.sr ** 2 + sr[:, None] ** 2, gr), (apogee, self.ta, self.ya, self.sa ** 2 + np.exp(2 * ls)[:, None], ga)):
            if use:
                z = y - g[:, None] - velocity(t[None], P[:, None], Tp[:, None], e[:, None], w[:, None], K[:, None])
                L = L - 0.5 * np.sum(z * z / s2 + np.log(s2), 1)
            else:                                          # keeps an unused zero point finite
                L = L - 0.5 * (g + 3) ** 2
        return L - 0.5 * ((ls - np.log(FLOOR)) / 0.5) ** 2


def sample(lnp, p, steps, burn, thin, rng):
    """affine-invariant stretch moves mixed with differential-evolution moves"""
    nw, nd = p.shape
    lp, half, keep = lnp(p), nw // 2, []
    for it in range(steps + burn):
        order = rng.permutation(nw)
        for S, O in ((order[:half], order[half:]), (order[half:], order[:half])):
            if rng.random() < 0.4:
                a = rng.integers(half, size=half)
                b = (a + 1 + rng.integers(half - 1, size=half)) % half
                g = np.where(rng.random(half) < 0.1, 1.0, 2.38 / np.sqrt(2 * nd) * (1 + 0.1 * rng.standard_normal(half)))
                q, lz = p[S] + g[:, None] * (p[O][a] - p[O][b]), 0.0
            else:
                z = (rng.random(half) * (np.sqrt(2) - np.sqrt(0.5)) + np.sqrt(0.5)) ** 2
                j = rng.integers(half, size=half)
                q, lz = p[O][j] + z[:, None] * (p[S] - p[O][j]), (nd - 1) * np.log(z)
            lq = lnp(q)
            ok = np.log(rng.random(half)) < lq - lp[S] + lz
            p[S[ok]], lp[S[ok]] = q[ok], lq[ok]
        if it >= burn and (it - burn) % thin == 0:
            keep.append(p.copy())
    return np.concatenate(keep)


def start(data):
    """Gaia's published astrometric orbit; omega and node turned by 180 degrees, the choice the velocities make"""
    o = data.orbit["OrbitalAlternative"]["elements"]
    v = lambda k: o[k]["value"]
    plx = v("parallax") - data.bias
    c = np.array([v("period"), v("t_periastron"), v("eccentricity"), np.radians(v("arg_periastron") + 180), np.cos(np.radians(v("inclination"))), np.radians(v("pos_ascending_node") + 180),
                  np.log(v("semi_major_axis") / plx), plx, -4.0, -3.0, np.log(FLOOR), 2.5, 0.08, 1.0])
    w = np.array([0.007, 1.1, 0.04, 0.2, 0.025, 0.035, 0.025, 0.02, 0.5, 0.8, 0.4, 0.8, 0.01, 0.06])
    return c, w


def fit(data, light_free, steps, seed=1, walkers=64, **use):
    rng, (c, w) = np.random.default_rng(seed), start(data)
    n = 14 if light_free else 13

    def lnp(q):
        p = q if light_free else np.c_[q, np.ones(len(q))]
        ok = (np.abs(p[:, 0] / c[0] - 1) < 0.3) & (np.abs(p[:, 1] - c[1]) < c[0] / 2) & (p[:, 2] >= 0) & (p[:, 2] < 0.95) & (np.abs(p[:, 3] - c[3]) < np.pi)
        ok &= (np.abs(p[:, 4]) < 1) & (np.abs(p[:, 5] - c[5]) < np.pi) & (np.abs(p[:, 6]) < 9) & (p[:, 7] > 0.05) & (np.abs(p[:, 8] - p[:, 9]) < 20) & (np.abs(p[:, 10]) < 6)
        ok &= (p[:, 11] >= 0) & (p[:, 11] < 5) & (p[:, 12] >= 0) & (p[:, 12] < 0.3) & (p[:, 13] > 0) & (p[:, 13] < 3)
        out = np.full(len(p), -np.inf)
        if ok.any():
            out[ok] = data.lnl(p[ok], **use)
        return out

    p0 = c[:n] + 0.5 * w[:n] * rng.standard_normal((walkers, n))
    p0[:, 2], p0[:, 4] = np.clip(p0[:, 2], 0.01, 0.9), np.clip(p0[:, 4], -0.98, 0.98)
    p0[:, 11:13] = np.abs(p0[:, 11:13])
    x = sample(lnp, p0, steps, 3000, max(1, steps // 300), rng)
    return x if light_free else np.c_[x, np.ones(len(x))]


def derived(x, seed=5):
    """draws -> dictionary with the inclination, K, companion mass and light ratio (host mass drawn from its error)"""
    d = dict(zip(NAMES, x.T))
    d["m1"] = np.random.default_rng(seed).normal(M1, M1_ERR, len(x))
    d["i_deg"], sini = np.degrees(np.arccos(d["cosi"])), np.sqrt(1 - d["cosi"] ** 2)
    d["K"] = k_of(np.exp(d["ln_a1"]), sini, d["P"], d["e"])
    d["omega_deg"] = np.mod(np.degrees(d["omega"]), 360)
    d["plx_mas"] = d["plx"]
    d["a0_mas"] = d["r"] * np.exp(d["ln_a1"]) * d["plx"]
    d["m2_mjup"] = companion_mass(d["P"], d["K"], d["e"], sini, d["m1"])
    m2 = d["m2_mjup"] / MJUP
    share = m2 / (d["m1"] + m2) * (1 - d["r"])              # companion's share of the light in G
    d["light_ratio"] = share / (1 - share)
    d["K2"] = d["K"] * d["m1"] / m2
    return d


def summary(x):
    q = np.percentile(x, [2.5, 15.865, 50, 84.135, 97.5])
    return dict(median=float(q[2]), minus=float(q[2] - q[1]), plus=float(q[3] - q[2]), sd=float(np.std(x)), low95=float(q[0]), high95=float(q[4]))


KEEP = ["P", "Tp", "e", "omega_deg", "i_deg", "K", "a0_mas", "r", "plx_mas", "gamma_apogee", "gamma_gaia", "m1", "m2_mjup"]
FORMAT = {"P": "%.5f", "Tp": "%.3f", "e": "%.4f", "omega_deg": "%.2f", "i_deg": "%.2f", "K": "%.4f", "gamma_apogee": "%.3f", "gamma_gaia": "%.3f", "m2_mjup": "%.2f"}
FITS = (("dark", {}, False, 12000, 2000), ("light_free", {}, True, 40000, 4000),
        ("gaia_only", dict(apogee=False), False, 12000, 2000), ("without_gaia_velocities", dict(gaia_v=False), True, 30000, 2000))

if __name__ == "__main__":
    common = sys.argv[1:] == ["common"]
    data, out, end = Data(common), {}, "_common" if common else ""
    for tag, use, free, steps, rows in FITS[:2] if common else FITS:
        d = derived(fit(data, free, steps, **use))
        out[tag] = {k: summary(d[k]) for k in KEEP + ["K2", "light_ratio", "s_al", "s_gaia"]}
        out[tag].update({f"probability_below_{m}": float(np.mean(d["m2_mjup"] < m)) for m in LIMITS})
        if free:
            q = d["light_ratio"][d["r"] <= 1]
            out[tag]["light_ratio_95_percent_limit"] = float(np.percentile(q, 95))
            q = d["m2_mjup"][d["r"] <= 1]                  # only orbits that need no negative light
            out[tag]["m2_mjup_light_zero_or_more"] = summary(q)
            out[tag].update({f"probability_below_{m}_light_zero_or_more": float(np.mean(q < m)) for m in LIMITS})
        out[tag]["n_draws"] = len(d["P"])
        j = np.random.default_rng(6).choice(len(d["P"]), rows, replace=False)
        with open(HERE / f"draws_{tag}{end}.csv", "w", newline="") as f:
            c = csv.writer(f, lineterminator="\n")
            c.writerow(KEEP)
            c.writerows([[FORMAT.get(k, "%.5f") % d[k][i] for k in KEEP] for i in j])
        print(tag, {k: "%.5g -%.2g +%.2g" % (z["median"], z["minus"], z["plus"]) for k, z in out[tag].items() if isinstance(z, dict)}, {k: round(z, 4) for k, z in out[tag].items() if not isinstance(z, dict)}, flush=True)
    (HERE / f"fit_results{end}.json").write_text(json.dumps(out, indent=1) + "\n")
