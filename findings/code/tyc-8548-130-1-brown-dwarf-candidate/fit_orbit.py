#!/usr/bin/env python3
"""Joint orbit of TYC 8548-130-1: Gaia DR4 epoch astrometry, Gaia, APOGEE and GALAH velocities.

  python3 fit_orbit.py            about a minute; needs numpy
Four fits: companion dark; its light left free; and, companion dark, without GALAH and without the APOGEE visit of MJD 58884.
Writes draws_*.csv and fit_results.json next to this file.

Conventions: times are days from J2017.5 (BJD 2457936.875). omega is the star's argument of periastron, so that
v = gamma + K [cos(f + omega) + e cos(omega)]. The photocentre moves on an ellipse with semi-major axis a0 = r * a1 * parallax:
r = 1 for a dark companion, r < 1 if the companion gives light. a1 (au) is the star's own orbit, and K follows from a1.
Free parameters (flat priors): P, Tp, e, omega, cos i, node, ln a1, parallax, two velocity zero points (Gaia; APOGEE and GALAH),
extra scatter of the along-scan positions and of Gaia's velocities, and r in the second fit. The extra scatter of the APOGEE
visits is log-normal around 80 m/s, because few visits cannot fix it. Position and proper motion are solved analytically.
"""
import csv
import json
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
T0, YEAR, MJUP = 2457936.875, 365.25, 1047.5655            # Jupiter masses per solar mass
GM, AU, DAY = 1.32712440018e20, 1.495978707e11, 86400.0
KFAC = 2 * np.pi * AU / DAY / 1e3                          # km/s for a [au] / P [d]
M1, M1_ERR = 1.05, 0.05                                    # host mass, solar masses (isochrones)
NAMES = ["P", "Tp", "e", "omega", "cosi", "node", "ln_a1", "plx", "gamma_ground", "gamma_gaia", "ln_s_apogee", "s_gaia", "s_al", "r"]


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


def plate_shift():
    """velocity shift of the night MJD 58884 from steady stars seen that night and on at least two others: n, median, scatter"""
    v = {}
    for r in table("plate_mates.csv"):
        if float(r["snr"]) > 40:
            v.setdefault(r["apogee_id"], {})[r["mjd"]] = float(r["v_kms"])
    d = []
    for q in v.values():
        o = [x for m, x in q.items() if m != "58884"]
        if "58884" in q and len(o) >= 2 and np.std(o, ddof=1) < 0.3:
            d.append(q["58884"] - np.median(o))
    d = np.array(d)
    return len(d), float(np.median(d)), float(1.4826 * np.median(np.abs(d - np.median(d)))), d


def galah_zero():
    """GALAH minus APOGEE for steady stars of the same exposure (outliers beyond 3.5 sigma left out): n, median, error of one star.
    The error joins the scatter of the stars, the error of the median and 0.06 km/s between GALAH's own velocity reductions."""
    r = table("galah_same_exposure.csv")
    d = column(r, "v_galah_kms") - column(r, "v_apogee_median_kms")
    for _ in range(5):
        d = d[np.abs(d - np.median(d)) < 3.5 * 1.4826 * np.median(np.abs(d - np.median(d)))]
    s = np.std(d)
    return len(d), float(np.median(d)), float(np.sqrt(s ** 2 * (1 + 1.2533 ** 2 / len(d)) + 0.06 ** 2)), d


def ground_velocities(galah=True, drop=True):
    """APOGEE visits (MJD 58884 corrected for the plate shift, or left out) and the GALAH velocity on the APOGEE scale"""
    a = table("apogee_visits.csv")
    t, y, s = column(a, "t_days_from_J2017.5_TCB"), column(a, "v_kms"), column(a, "e_v_kms")
    _, m, d, _ = plate_shift()
    k = np.array([r["mjd"] == "58884" for r in a])
    y, s, is_apogee = y - m * k, np.hypot(s, d * k), np.ones(len(t), bool)
    if not drop:
        t, y, s, is_apogee = t[~k], y[~k], s[~k], is_apogee[~k]
    if galah:
        g = json.loads((HERE / "galah_velocity.json").read_text())
        _, m, d, _ = galah_zero()
        t, y, s = np.r_[t, g["t_days_from_J2017.5"]], np.r_[y, g["v_kms"] - m], np.r_[s, d]
        is_apogee = np.r_[is_apogee, False]
    return t, y, s, is_apogee


class Data:
    def __init__(self, galah=True, drop=True):
        r = table("gaia_transits.csv")
        self.t, self.psi, self.f, self.w, self.s = (column(r, k) for k in ("t_days_from_J2017.5_TCB", "scan_angle_rad", "parallax_factor_al", "position_al_mas", "error_mas"))
        S, C, T = np.sin(self.psi), np.cos(self.psi), self.t / YEAR
        self.S, self.C, self.lin = S, C, np.stack([S, C, T * S, T * C], 1)      # position and proper motion
        r = [q for q in table("gaia_velocities.csv") if q["used_by_gaia"] == "1"]
        self.tr, self.yr, self.sr = column(r, "t_days_from_J2017.5"), column(r, "v_kms"), column(r, "e_v_kms")
        self.tg, self.yg, self.sg, self.apogee = ground_velocities(galah, drop)
        self.orbit = json.loads((HERE / "gaia_dr4_orbit.json").read_text())
        self.bias = self.orbit["tentative_parallax_bias"]

    def lnl(self, p):
        P, Tp, e, w, ci, W, la, plx, gg, gr, ls, sr, sj, r = p.T
        a1, si = np.exp(la), np.sqrt(1 - ci * ci)
        K, a0 = k_of(a1, si, P, e), r * a1 * plx
        cw, sw, cW, sW = np.cos(w), np.sin(w), np.cos(W), np.sin(W)              # Thiele-Innes constants
        A, B, F, G = a0 * (cw * cW - sw * sW * ci), a0 * (cw * sW + sw * cW * ci), a0 * (-sw * cW - cw * sW * ci), a0 * (-sw * sW + cw * cW * ci)
        E = kepler(2 * np.pi * (self.t[None] - Tp[:, None]) / P[:, None], e[:, None])
        X, Y = np.cos(E) - e[:, None], np.sqrt(1 - e * e)[:, None] * np.sin(E)
        q = self.w - (plx[:, None] + self.bias) * self.f - (B[:, None] * X + G[:, None] * Y) * self.S - (A[:, None] * X + F[:, None] * Y) * self.C
        V = 1 / (self.s ** 2 + sj[:, None] ** 2)
        N = np.einsum("ki,kj,wk->wij", self.lin, self.lin, V)
        b = np.einsum("ki,wk,wk->wi", self.lin, V, q)
        L = -0.5 * (np.sum(V * q * q, 1) - np.sum(b * np.linalg.solve(N, b[..., None])[..., 0], 1) + np.linalg.slogdet(N)[1] - np.sum(np.log(V), 1))
        for t, y, s2, g in ((self.tr, self.yr, self.sr ** 2 + sr[:, None] ** 2, gr), (self.tg, self.yg, self.sg ** 2 + np.exp(2 * ls)[:, None] * self.apogee, gg)):
            z = y - g[:, None] - velocity(t[None], P[:, None], Tp[:, None], e[:, None], w[:, None], K[:, None])
            L = L - 0.5 * np.sum(z * z / s2 + np.log(s2), 1)
        return L - 0.5 * ((ls - np.log(0.08)) / 0.5) ** 2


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


def fit(data, light_free, steps, seed=1, walkers=64):
    rng, o = np.random.default_rng(seed), data.orbit["elements"]
    v = lambda k: o[k]["value"]
    plx = v("parallax") - data.bias
    c = np.array([v("period"), v("t_periastron"), v("eccentricity"), np.radians(v("arg_periastron")), np.cos(np.radians(v("inclination"))), np.radians(v("pos_ascending_node")),
                  np.log(v("semi_major_axis") / plx), plx, 25.1, v("center_of_mass_velocity"), np.log(0.08), 0.3, 0.01, 1.0])
    w = np.array([0.1, 1.6, 0.05, 0.1, 0.08, 0.08, 0.06, 0.0055, 0.2, 0.1, 0.3, 0.2, 0.005, 0.05])
    n = 14 if light_free else 13

    def lnp(q):
        p = q if light_free else np.c_[q, np.ones(len(q))]
        ok = (np.abs(p[:, 0] / c[0] - 1) < 0.3) & (np.abs(p[:, 1] - c[1]) < c[0] / 2) & (p[:, 2] >= 0) & (p[:, 2] < 0.95) & (np.abs(p[:, 3] - c[3]) < np.pi)
        ok &= (np.abs(p[:, 4]) < 1) & (np.abs(p[:, 5] - c[5]) < np.pi) & (np.abs(p[:, 6]) < 9) & (p[:, 7] > 0.05) & (np.abs(p[:, 8] - p[:, 9]) < 20) & (np.abs(p[:, 10]) < 6)
        ok &= (p[:, 11] >= 0) & (p[:, 11] < 5) & (p[:, 12] >= 0) & (p[:, 12] < 0.3) & (p[:, 13] > 0) & (p[:, 13] < 3)
        out = np.full(len(p), -np.inf)
        if ok.any():
            out[ok] = data.lnl(p[ok])
        return out

    p0 = c[:n] + 0.5 * w[:n] * rng.standard_normal((walkers, n))
    p0[:, 2], p0[:, 4] = np.clip(p0[:, 2], 0.01, 0.9), np.clip(p0[:, 4], -0.98, 0.98)
    p0[:, 11:13] = np.abs(p0[:, 11:13])
    x = sample(lnp, p0, steps, 3000, max(1, steps // 300), rng)
    return x if light_free else np.c_[x, np.ones(len(x))]


def derived(x, seed=5):
    """draws -> dictionary with the inclination, K and companion mass (host mass drawn from its error)"""
    d = dict(zip(NAMES, x.T))
    d["m1"] = np.random.default_rng(seed).normal(M1, M1_ERR, len(x))
    d["i_deg"], sini = np.degrees(np.arccos(d["cosi"])), np.sqrt(1 - d["cosi"] ** 2)
    d["K"] = k_of(np.exp(d["ln_a1"]), sini, d["P"], d["e"])
    d["omega_deg"] = np.mod(np.degrees(d["omega"]), 360)
    d["plx_mas"] = d["plx"]
    d["a0_mas"] = d["r"] * np.exp(d["ln_a1"]) * d["plx"]
    d["m2_mjup"] = companion_mass(d["P"], d["K"], d["e"], sini, d["m1"])
    return d


def summary(x):
    q = np.percentile(x, [2.5, 15.865, 50, 84.135, 97.5])
    return dict(median=float(q[2]), minus=float(q[2] - q[1]), plus=float(q[3] - q[2]), low95=float(q[0]), high95=float(q[4]))


KEEP = ["P", "Tp", "e", "omega_deg", "i_deg", "K", "a0_mas", "r", "plx_mas", "gamma_ground", "gamma_gaia", "m1", "m2_mjup"]
FORMAT = {"P": "%.4f", "Tp": "%.3f", "omega_deg": "%.2f", "i_deg": "%.2f", "m2_mjup": "%.2f"}

if __name__ == "__main__":
    out = {}
    for tag, use, free, steps, rows in (("dark", {}, False, 9000, 2000), ("light_free", {}, True, 24000, 2000),
                                        ("without_galah", dict(galah=False), False, 9000, 1000), ("without_apogee_drop", dict(drop=False), False, 9000, 1000)):
        d = derived(fit(Data(**use), free, steps))
        out[tag] = {k: summary(d[k]) for k in KEEP}
        out[tag]["fraction_of_draws_below_75_mjup"] = float(np.mean(d["m2_mjup"] < 75))
        out[tag]["n_draws"] = len(d["P"])
        j = np.random.default_rng(6).choice(len(d["P"]), rows, replace=False)
        with open(HERE / f"draws_{tag}.csv", "w", newline="") as f:
            c = csv.writer(f, lineterminator="\n")
            c.writerow(KEEP)
            c.writerows([[FORMAT.get(k, "%.5f") % d[k][i] for k in KEEP] for i in j])
        print(tag, {k: "%.4g -%.2g +%.2g" % (z["median"], z["minus"], z["plus"]) for k, z in out[tag].items() if isinstance(z, dict)}, flush=True)
    (HERE / "fit_results.json").write_text(json.dumps(out, indent=1) + "\n")
