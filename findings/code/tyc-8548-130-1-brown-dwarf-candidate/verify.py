#!/usr/bin/env python3
"""Recompute the numbers quoted in the entry from the tables in this folder. Standard library only, under a minute.

  python3 verify.py        prints each number, the value quoted, and OK or DIFFERS; exit code 1 if any differs
"""
import csv
import json
import math
import random
import sys
from pathlib import Path
from statistics import mean, median, pstdev, stdev

sys.dont_write_bytecode = True
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import third_star  # noqa: E402

T0, YEAR, MJUP, KFAC = 2457936.875, 365.25, 1047.5655, 2 * math.pi * 1.495978707e11 / 86400 / 1e3
M1 = 1.05
FLOOR = 0.08                                              # km/s, added to every ground velocity in the match test
Q = json.loads((HERE / "results.json").read_text())["quoted"]
bad = 0


def check(key, value, tolerance, what):
    """compare with the quoted value; the tolerance covers rounding and the noise of random draws"""
    global bad
    ok = abs(value - Q[key]) <= tolerance
    bad += not ok
    print(f"{'OK     ' if ok else 'DIFFERS'} {what}: {value:.4g} (quoted {Q[key]:g})")


def table(name):
    with open(HERE / name, newline="") as f:
        return list(csv.DictReader(f))


def numbers(name):
    return [{k: float(v) for k, v in r.items()} for r in table(name)]


def percentiles(x, *p):
    x = sorted(x)
    return [x[min(len(x) - 1, int(q / 100 * len(x)))] for q in p]


def scatter(x):
    m = median(x)
    return 1.4826 * median(abs(v - m) for v in x)


def velocity(t, P, Tp, e, w, K):
    """v without the zero point; w = the star's argument of periastron, radians"""
    M = math.remainder(2 * math.pi * (t - Tp) / P, 2 * math.pi)
    E = M + 0.85 * e * math.copysign(1, M)
    for _ in range(50):
        d = (E - e * math.sin(E) - M) / (1 - e * math.cos(E))
        E -= d
        if abs(d) < 1e-10:
            break
    n = 1 - e * math.cos(E)
    c, s = (math.cos(E) - e) / n, math.sqrt(1 - e * e) * math.sin(E) / n
    return K * (math.cos(w) * (c + e) - math.sin(w) * s)


def k_of(a1, sini, P, e):
    return KFAC * a1 * sini / (P * math.sqrt(1 - e * e))


def companion_mass(P, K, e, sini, m1):
    """Jupiter masses, from (m2 sin i)^3 / (m1 + m2)^2 = K^3 P (1 - e^2)^1.5 / (2 pi G)"""
    f = (K * 1e3) ** 3 * P * 86400 * (1 - e * e) ** 1.5 / (2 * math.pi * 1.32712440018e20)
    m = (f * m1 * m1) ** (1 / 3) / sini
    for _ in range(40):
        m -= ((m * sini) ** 3 - f * (m1 + m) ** 2) / (3 * m * m * sini ** 3 - 2 * f * (m1 + m))
    return m * MJUP


def cholesky(C):
    n = len(C)
    L = [[0.0] * n for _ in range(n)]
    for i in range(n):
        for j in range(i + 1):
            s = C[i][j] - sum(L[i][k] * L[j][k] for k in range(j))
            L[i][j] = math.sqrt(s) if i == j else s / L[j][j]
    return L


def solve(A, b):
    n, A = len(b), [r[:] + [q] for r, q in zip(A, b)]
    for i in range(n):
        p = max(range(i, n), key=lambda k: abs(A[k][i]))
        A[i], A[p] = A[p], A[i]
        for k in range(i + 1, n):
            f = A[k][i] / A[i][i]
            for j in range(i, n + 1):
                A[k][j] -= f * A[i][j]
    x = [0.0] * n
    for i in reversed(range(n)):
        x[i] = (A[i][n] - sum(A[i][j] * x[j] for j in range(i + 1, n))) / A[i][i]
    return x


def plate_shift():
    """steady stars (scatter below 0.3 km/s on two or more other nights): their shift on MJD 58884"""
    v = {}
    for r in table("plate_mates.csv"):
        if float(r["snr"]) > 40:
            v.setdefault(r["apogee_id"], {})[r["mjd"]] = float(r["v_kms"])
    out = []
    for q in v.values():
        o = [x for m, x in q.items() if m != "58884"]
        if "58884" in q and len(o) >= 2 and stdev(o) < 0.3:
            out.append(q["58884"] - median(o))
    return out


class Match:
    """best fit of Gaia's elements (with their covariance) and the ground velocities, companion dark, zero point free"""
    order = ["semi_major_axis", "arg_periastron", "inclination", "semi_amplitude_primary", "eccentricity", "period", "t_periastron"]

    def __init__(self, orbit, plx, ground):
        k = [orbit["order"].index(q) for q in self.order]
        u = [math.pi / 180 if q in ("arg_periastron", "inclination") else 1.0 for q in self.order]
        self.x = [orbit["elements"][q]["value"] * f for q, f in zip(self.order, u)]
        s = [orbit["elements"][q]["error"] * f for q, f in zip(self.order, u)]
        self.L = cholesky([[orbit["correlation"][k[i]][k[j]] * s[i] * s[j] for j in range(7)] for i in range(7)])
        self.scale, self.plx, self.ground = [s[i] for i in (0, 1, 2, 4, 5, 6)], plx, ground

    def residuals(self, z, x, use):
        a0, w, i, e, P, T = z
        e = min(max(e, 0.0), 0.96)
        K = k_of(a0 / self.plx, math.sin(i), P, e)
        d, r = [p - q for p, q in zip((a0, w, i, K, e, P, T), x)], []
        for n in range(7):
            r.append((d[n] - sum(self.L[n][k] * r[k] for k in range(n))) / self.L[n][n])
        if use:
            y = [(v - velocity(t, P, T, e, w, K), s) for t, v, s in self.ground]
            g = sum(v / s ** 2 for v, s in y) / sum(1 / s ** 2 for v, s in y)
            r += [(v - g) / s for v, s in y]
        return r

    def minimise(self, z, x, use):
        r = self.residuals(z, x, use)
        c, lam = sum(q * q for q in r), 1e-2
        for _ in range(60):
            J = []
            for k in range(6):
                q = z[:]
                q[k] += self.scale[k] * 1e-4
                J.append([(a - b) / 1e-4 for a, b in zip(self.residuals(q, x, use), r)])
            H = [[sum(a * b for a, b in zip(p, q)) for q in J] for p in J]
            g = [sum(a * b for a, b in zip(p, r)) for p in J]
            gain = 0.0
            while lam < 1e8:
                step = solve([[H[i][j] + (lam * H[i][i] + 1e-12) * (i == j) for j in range(6)] for i in range(6)], g)
                q = [a - max(-4, min(4, b)) * s for a, b, s in zip(z, step, self.scale)]
                q[3] = min(max(q[3], 0.001), 0.95)
                r2 = self.residuals(q, x, use)
                c2 = sum(v * v for v in r2)
                if c2 < c:
                    gain, z, r, c, lam = c - c2, q, r2, c2, lam * 0.3
                    break
                lam *= 4
            if gain < 1e-4:
                break
            lam = max(lam, 1e-9)
        return c

    def chi2(self, omega=None, Tp=None):
        """chi2 of the match for Gaia's orbit, or for an unrelated one with another omega and periastron time"""
        x = self.x[:]
        x[1] = x[1] if omega is None else omega
        x[6] = x[6] if Tp is None else Tp
        z = [x[i] for i in (0, 1, 2, 4, 5, 6)]
        best = min(self.minimise([z[0], z[1] + a * self.scale[1], *z[2:5], z[5] + b * self.scale[5]], x, True) for a, b in ((0, 0), (1.2, 0), (-1.2, 0), (0, 1.2), (0, -1.2)))
        return best - self.minimise(z, x, False)


def main():
    global bad
    rng = random.Random(3)
    orbit = json.loads((HERE / "gaia_dr4_orbit.json").read_text())
    el = orbit["elements"]
    plx = el["parallax"]["value"] - orbit["tentative_parallax_bias"]

    print("APOGEE")
    a = table("apogee_visits.csv")
    visits = [(float(r["t_days_from_J2017.5_TCB"]), float(r["v_kms"]), float(r["e_v_kms"]), r["mjd"] == "58884") for r in a]
    other, (low,) = [v for v in visits if not v[3]], [v for v in visits if v[3]]
    drop, sh = mean(v[1] for v in other) - low[1], plate_shift()
    check("apogee_drop", drop, 0.05, "drop on MJD 58884 below the mean of the other four visits, km/s")
    check("apogee_drop_corrected", drop + median(sh), 0.05, "the same after correcting the shift of that night, km/s")
    check("apogee_spread_other_four", max(v[1] for v in other) - min(v[1] for v in other), 0.01, "range of the other four visits, km/s")
    check("plate_mates", len(sh), 0, "steady stars seen on MJD 58884 and on two or more other nights")
    check("plate_shift", median(sh), 0.005, "their median shift that night, km/s")
    check("plate_scatter", scatter(sh), 0.005, "scatter of their shifts, km/s")

    print("Gaia's published orbit alone")
    n, order = len(orbit["order"]), orbit["order"]
    s = [el[k]["error"] for k in order]
    L = cholesky([[orbit["correlation"][i][j] * s[i] * s[j] for j in range(n)] for i in range(n)])
    predicted, swing, photocentre = [], [], []
    while len(predicted) < 6000:
        u = [rng.gauss(0, 1) for _ in range(n)]
        d = {k: el[k]["value"] + sum(L[i][j] * u[j] for j in range(i + 1)) for i, k in enumerate(order)}
        e, P, inc = d["eccentricity"], d["period"], math.radians(d["inclination"])
        if not 0 < e < 0.95:
            continue
        shape = [velocity(v[0], P, d["t_periastron"], e, math.radians(d["arg_periastron"]), 1.0) for v in other + [low]]
        predicted.append(d["semi_amplitude_primary"] * (mean(shape[:4]) - shape[4]))
        a2, a1 = (((M1 + m) * (P / YEAR) ** 2) ** (1 / 3) * m / (M1 + m) for m in (0.2, 0.1))
        swing.append(k_of(a2, math.sin(inc), P, e) * (max(shape) - min(shape)))
        photocentre.append(plx * a1)
    check("gaia_predicted_drop", median(predicted), 0.08, "predicted APOGEE drop, km/s")
    check("gaia_predicted_drop_error", stdev(predicted), 0.08, "its error, km/s")
    check("star02_swing", median(swing), 0.5, "if the companion were a star of 0.2 solar masses: range over the five visits, km/s")
    check("star01_photocentre", median(photocentre), 0.005, "if it were a star of 0.1 solar masses: size of the photocentre orbit, mas")
    check("gaia_photocentre", el["semi_major_axis"]["value"], 0.0006, "size measured by Gaia, mas")

    D, N = numbers("draws_dark.csv"), numbers("draws_without_galah.csv")
    m = {k: median(d[k] for d in D) for k in D[0]}

    print("Gaia's own velocities")
    g = [(float(r["t_days_from_J2017.5"]), float(r["v_kms"]), float(r["e_v_kms"])) for r in table("gaia_velocities.csv") if r["used_by_gaia"] == "1"]
    near = [abs(math.remainder((t - low[0]) / m["P"], 1)) < 0.08 for t, _, _ in g]
    w = lambda f: (sum(v / s ** 2 for (_, v, s), k in zip(g, near) if k == f), sum(1 / s ** 2 for (_, v, s), k in zip(g, near) if k == f))
    (p, q), (x, y) = w(True), w(False)
    check("gaia_rvs_near", sum(near), 0, "Gaia velocities within 0.08 in phase of the APOGEE drop")
    check("gaia_rvs_drop", x / y - p / q, 0.05, "their mean below the mean of the other 20, km/s")
    check("gaia_rvs_drop_error", math.hypot(q ** -0.5, y ** -0.5), 0.02, "its error, km/s")

    print("GALAH")
    G = json.loads((HERE / "galah_velocity.json").read_text())
    z = [float(r["v_galah_kms"]) - float(r["v_apogee_median_kms"]) for r in table("galah_same_exposure.csv")]
    for _ in range(5):                                    # leave out stars beyond 3.5 sigma
        z = [v for v in z if abs(v - median(z)) < 3.5 * scatter(z)]
    zs = pstdev(z)
    zs = math.sqrt(zs ** 2 * (1 + 1.2533 ** 2 / len(z)) + 0.06 ** 2)
    check("galah_stars", len(z), 0, "steady stars in the same exposure")
    check("galah_velocity", G["v_kms"] - median(z), 0.01, "GALAH velocity on the APOGEE scale, km/s")
    check("galah_error", zs, 0.01, "its error, km/s")
    at = lambda d, t: d["gamma_ground"] + velocity(t, d["P"], d["Tp"], d["e"], math.radians(d["omega_deg"]), d["K"])
    p = percentiles([at(d, G["t_days_from_J2017.5"]) for d in N], 15.9, 50, 84.1)
    check("galah_predicted", p[1], 0.07, "predicted by the orbit fitted without GALAH, km/s")
    check("galah_predicted_minus", p[1] - p[0], 0.07, "its lower error, km/s")
    check("galah_predicted_plus", p[2] - p[1], 0.07, "its upper error, km/s")
    check("mean_other_visits", mean(v[1] for v in other), 0.02, "mean of APOGEE's four other visits, km/s")
    check("galah_below_other_visits", mean(v[1] for v in other) - (G["v_kms"] - median(z)), 0.02, "GALAH below that mean, km/s")

    print("Match between the ground velocities and Gaia's orbit")
    ground = [(t, v - median(sh) * f, math.sqrt(s * s + (scatter(sh) * f) ** 2 + FLOOR ** 2)) for t, v, s, f in visits]
    ground.append((G["t_days_from_J2017.5"], G["v_kms"] - median(z), math.hypot(zs, FLOOR)))
    M = Match(orbit, plx, ground)
    best = M.chi2()
    check("match_chi2", best, 0.1, f"chi2 of one dark-companion orbit for both, {len(ground) - 1} degrees of freedom")
    C = table("chance_orbits.csv")
    for kind, key in (("random_omega_and_phase", "chance_random_orientation_and_phase"), ("random_phase", "chance_random_phase")):
        r = [float(c["chi2_match"]) for c in C if c["unrelated_orbit"] == kind]
        check(key, 100 * mean(v <= best for v in r), 0.3, f"share of {len(r)} unrelated orbits that fit as well ({kind.replace('_', ' ')}), %")
    sample, diff = rng.sample(C, 100), 0
    for c in sample:
        v = M.chi2(math.radians(float(c["omega_deg"])), float(c["t_periastron"]))
        diff += (v <= best) != (float(c["chi2_match"]) <= best)
    print(f"{'OK     ' if diff <= 2 else 'DIFFERS'} 100 of these orbits fitted again: {diff} change sides")
    bad += diff > 2

    print("Joint fit (draws from fit_orbit.py; masses recomputed)")
    F = numbers("draws_light_free.csv")
    for tag, d in (("dark", D), ("free", F)):
        r = [companion_mass(q["P"], q["K"], q["e"], math.sin(math.radians(q["i_deg"])), q["m1"]) for q in d]
        p = percentiles(r, 15.865, 50, 84.135)
        check(f"mass_{tag}", p[1], 0.8, f"companion mass, {'dark' if tag == 'dark' else 'light left free'}, Jupiter masses")
        check(f"mass_{tag}_minus", p[1] - p[0], 0.8, "lower error")
        check(f"mass_{tag}_plus", p[2] - p[1], 0.8, "upper error")
        if tag == "free":
            check("light_free_fraction_below_75", 100 * mean(v < 75 for v in r), 1.0, "share of draws below 75 Jupiter masses, %")
    for k, tol in (("P", 0.02), ("e", 0.01), ("K", 0.02), ("i_deg", 0.6)):
        check(k, m[k], tol, k)
        check(k + "_error", stdev(d[k] for d in D), tol, k + ", error")

    r = numbers("draws_without_apogee_drop.csv")
    r = [companion_mass(q["P"], q["K"], q["e"], math.sin(math.radians(q["i_deg"])), q["m1"]) for q in r]
    check("mass_without_apogee_drop", median(r), 0.8, "companion mass, dark, without the APOGEE visit of MJD 58884, Jupiter masses")
    check("mass_without_apogee_drop_error", stdev(r), 0.8, "its error")

    print("A third star that adds light")
    for f3 in (10, 30):
        r = []
        for d in D:
            si = math.sin(math.radians(d["i_deg"]))
            r.append(companion_mass(d["P"], k_of(d["a0_mas"] / d["plx_mas"] / (1 - f3 / 100), si, d["P"], d["e"]), d["e"], si, d["m1"]))
        check(f"mass_third_light_{f3}", median(r), 1.0, f"companion mass if it gives {f3}% of the light, Jupiter masses")

    r = third_star.run()
    check("third_star_significance", r["significance_sigma"], 0.05, "acceleration of the light centre on top of the orbit, sigma")
    check("acceleration_limit", r["limit_95_mas_yr2"], 0.0005, "its 95% upper limit, mas per year squared")
    for q in r["third_star"][:3]:
        f3 = round(100 * q["share_of_G_light"])
        check(f"third_star_excluded_au_{f3}", q["excluded_inside_au"], 1.0, f"a bound third star with {f3}% of the light ({q['mass_msun']} solar masses) excluded inside, au, 90% of directions")

    print("Next periastron passages")
    for n, day in zip(Q["periastron_numbers"], Q["periastron_jd"]):
        x = [T0 + d["Tp"] + n * d["P"] for d in D]
        ok = abs(median(x) - day) < 0.6 and abs(stdev(x) - Q["periastron_error_days"]) < 0.8
        bad += not ok
        print(f"{'OK     ' if ok else 'DIFFERS'} JD {median(x):.1f} +- {stdev(x):.1f} (quoted {day} +- {Q['periastron_error_days']})")
    print("All quoted numbers reproduced." if not bad else f"{bad} numbers differ.")
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main())
