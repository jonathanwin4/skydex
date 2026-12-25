#!/usr/bin/env python3
"""Recompute the numbers quoted in the entry from the tables in this folder. Standard library only, about a minute.

  python3 verify.py        prints each number, the value quoted, and OK or DIFFERS; exit code 1 if any differs
"""
import csv
import itertools
import json
import math
import random
import sys
from pathlib import Path
from statistics import mean, median, pstdev, stdev

HERE = Path(__file__).resolve().parent
T0, YEAR, MJUP, KFAC = 2457936.875, 365.25, 1047.5655, 2 * math.pi * 1.495978707e11 / 86400 / 1e3
M1, FLOOR = 0.229, 0.2                                    # host mass; km/s added to every APOGEE error
Q = json.loads((HERE / "results.json").read_text())["quoted"]
bad = 0


def report(ok, text):
    global bad
    bad += not ok
    print(("OK      " if ok else "DIFFERS ") + text)


def check(key, value, tolerance, what):
    """compare with the quoted value; the tolerance covers rounding and the noise of random draws"""
    report(abs(value - Q[key]) <= tolerance, f"{what}: {value:.4g} (quoted {Q[key]:g})")


def table(name):
    with open(HERE / name, newline="") as f:
        return list(csv.DictReader(f))


def numbers(name):
    return [{k: float(v) for k, v in r.items()} for r in table(name)]


def numbers_of(name, columns):
    return [[float(r[k]) for k in columns] for r in table(name)]


def percentiles(x, *p):
    x = sorted(x)
    return [x[min(len(x) - 1, int(q / 100 * len(x)))] for q in p]


def anomaly(M, e):
    M = math.remainder(M, 2 * math.pi)
    E = M + 0.85 * e * math.copysign(1, M)
    for _ in range(50):
        d = (E - e * math.sin(E) - M) / (1 - e * math.cos(E))
        E -= d
        if abs(d) < 1e-10:
            break
    return E


def velocity(t, P, Tp, e, w, K):
    """v without the zero point; w = the star's argument of periastron, radians"""
    E = anomaly(2 * math.pi * (t - Tp) / P, e)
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


def thiele_innes(a0, w, W, ci):
    cw, sw, cW, sW = math.cos(w), math.sin(w), math.cos(W), math.sin(W)
    return a0 * (cw * cW - sw * sW * ci), a0 * (cw * sW + sw * cW * ci), a0 * (-sw * cW - cw * sW * ci), a0 * (-sw * sW + cw * cW * ci)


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


def least_squares(M, y, s):
    """weighted linear fit: solution, normal matrix, chi2"""
    n = len(M[0])
    N = [[sum(r[i] * r[j] / q ** 2 for r, q in zip(M, s)) for j in range(n)] for i in range(n)]
    x = solve(N, [sum(r[i] * v / q ** 2 for r, v, q in zip(M, y, s)) for i in range(n)])
    return x, N, sum(((v - sum(a * b for a, b in zip(r, x))) / q) ** 2 for r, v, q in zip(M, y, s))


class Match:
    """best fit of Gaia's astrometric elements (with their covariance) and four velocities: companion dark, zero point and direction free"""
    order = ["semi_major_axis", "arg_periastron", "inclination", "eccentricity", "period", "t_periastron"]

    def __init__(self, orbit, bias):
        k = [orbit["order"].index(q) for q in self.order]
        u = [math.pi / 180 if q in ("arg_periastron", "inclination") else 1.0 for q in self.order]
        self.x = [orbit["elements"][q]["value"] * f for q, f in zip(self.order, u)]
        self.sd = [orbit["elements"][q]["error"] * f for q, f in zip(self.order, u)]
        self.L = cholesky([[orbit["correlation"][k[i]][k[j]] * self.sd[i] * self.sd[j] for j in range(6)] for i in range(6)])
        self.plx = orbit["elements"]["parallax"]["value"] - bias

    def draw(self, rng):
        while True:
            u = [rng.gauss(0, 1) for _ in range(6)]
            z = [self.x[i] + sum(self.L[i][j] * u[j] for j in range(i + 1)) for i in range(6)]
            if 0 < z[3] < 0.95:
                return z

    def predict(self, z, t, turn=0.0):
        a0, w, i, e, P, T = z
        return velocity(t, P, T, e, w + turn, k_of(a0 / self.plx, math.sin(i), P, e))

    def residuals(self, z, x, data):
        z = z[:3] + [min(max(z[3], 0.0), 0.96)] + z[4:]
        d, r = [p - q for p, q in zip(z, x)], []
        for n in range(6):
            r.append((d[n] - sum(self.L[n][k] * r[k] for k in range(n))) / self.L[n][n])
        y = [(v - self.predict(z, t), s) for t, v, s in data]
        g = sum(v / s ** 2 for v, s in y) / sum(1 / s ** 2 for v, s in y)
        return r + [(v - g) / s for v, s in y]

    def minimise(self, z, x, data):
        r = self.residuals(z, x, data)
        c, lam = sum(q * q for q in r), 1e-2
        for _ in range(60):
            J = []
            for k in range(6):
                q = z[:]
                q[k] += self.sd[k] * 1e-4
                J.append([(a - b) / 1e-4 for a, b in zip(self.residuals(q, x, data), r)])
            H = [[sum(a * b for a, b in zip(p, q)) for q in J] for p in J]
            g = [sum(a * b for a, b in zip(p, r)) for p in J]
            gain = 0.0
            while lam < 1e8:
                step = solve([[H[i][j] + (lam * H[i][i] + 1e-12) * (i == j) for j in range(6)] for i in range(6)], g)
                q = [a - max(-4, min(4, b)) * s for a, b, s in zip(z, step, self.sd)]
                q[3] = min(max(q[3], 0.001), 0.95)
                r2 = self.residuals(q, x, data)
                c2 = sum(v * v for v in r2)
                if c2 < c:
                    gain, z, r, c, lam = c - c2, q, r2, c2, lam * 0.3
                    break
                lam *= 4
            if gain < 1e-4:
                break
            lam = max(lam, 1e-9)
        return c

    def D(self, data, omega=None, Tp=None):
        low = math.inf
        for turn in (0, math.pi):
            x = self.x[:]
            x[1], x[5] = (x[1] if omega is None else omega) + turn, x[5] if Tp is None else Tp
            for a, b in ((0, 0), (1.2, 0), (-1.2, 0), (0, 1.2), (0, -1.2)):
                low = min(low, self.minimise([x[0], x[1] + a * self.sd[1], *x[2:5], x[5] + b * self.sd[5]], x, data))
        return low


def main():
    rng = random.Random(3)
    G = json.loads((HERE / "gaia_dr4_orbit.json").read_text())
    bias = G["tentative_parallax_bias"]
    a = numbers("apogee_visits.csv")
    visits = [(r["t_days_from_J2017.5_TCB"], r["v_kms"], math.hypot(r["e_v_kms"], FLOOR)) for r in a]
    v = [q[1] for q in visits]

    print("APOGEE and Gaia's published astrometric orbit")
    check("apogee_range", max(v) - min(v), 0.05, "range of the four visits, km/s")
    check("scatter_before", pstdev(v), 0.02, "scatter of the visits, km/s")
    M = Match(G["Orbital"], bias)
    w = [1 / s ** 2 for _, _, s in visits]
    off = [y - M.predict(M.x, t, math.pi) for t, y, _ in visits]
    check("scatter_after", pstdev(off), 0.03, "scatter after subtracting Gaia's prediction, km/s")
    zero = sum(p * q for p, q in zip(off, w)) / sum(w)
    print("        prediction, zero point free:", ", ".join(f"{y - q + zero:+.2f} (measured {y:+.2f})" for y, q in zip(v, off)))
    draws = []
    for _ in range(12000):
        z = M.draw(rng)
        p = [M.predict(z, t, math.pi) for t, _, _ in visits]
        draws.append([p[i] - p[3] for i in range(3)])
    centre = [M.predict(M.x, t, math.pi) for t, _, _ in visits]
    m = [mean(q[i] for q in draws) for i in range(3)]
    C = [[mean((q[i] - m[i]) * (q[j] - m[j]) for q in draws) + visits[3][2] ** 2 + (visits[i][2] ** 2 if i == j else 0) for j in range(3)] for i in range(3)]
    d = [v[i] - v[3] - (centre[i] - centre[3]) for i in range(3)]
    check("prediction_chi2", sum(p * q for p, q in zip(d, solve(C, d))), 0.3, "chi2 of the visits against the prediction and its error, 3 degrees of freedom")

    print("APOGEE velocities against 14 common red dwarf spectra (apogee_common_velocities.py)")
    c = numbers("apogee_common_velocities.csv")
    shifts = [[float(r[k]) for k in r if k.startswith("shift")] for r in table("apogee_common_shifts.csv")]
    fix = [median(r[i] for r in shifts) for i in range(4)]
    report(all(abs(r["v_pipeline_kms"] + f - r["v_common_kms"]) < 0.002 and abs(r["v_pipeline_kms"] - y) < 1e-4 for r, f, y in zip(c, fix, v)), "corrected velocity = pipeline velocity + median shift over the 14 spectra, all visits")
    check("field_offset", median(mean(r[2:]) - mean(r[:2]) for r in shifts), 0.03, "2018 relative to 2015, common spectra minus pipeline, km/s")
    r = numbers_of("apogee_plate_zero_point.csv", ("v_2018_kms", "v_2015_kms"))
    check("plate_stars", len(r), 0, "stars of other types on both plates, steady within each year")
    check("plate_zero_point", median(a - b for a, b in r), 0.02, "their 2018 minus 2015 velocity, median, pipeline, km/s")
    r = numbers_of("apogee_common_control.csv", ("pipeline_difference_kms", "common_difference_kms"))
    check("control_stars", len(r), 0, "steady red dwarfs seen in two fields with different model spectra")
    for k, key in enumerate(("control_rms_pipeline", "control_rms_common")):
        check(key, math.sqrt(mean(q[k] ** 2 for q in r)), 0.006, f"their velocity difference between the fields, rms, {'pipeline' if k == 0 else 'common spectra'}, km/s")
    check("scatter_after_common", pstdev(p + q for p, q in zip(off, fix)), 0.03, "scatter after subtracting Gaia's prediction with the corrected velocities, km/s")
    check("D_common", M.D([(t, y + f, s) for (t, y, s), f in zip(visits, fix)]), 0.05, "chi2 of one dark-companion orbit for both with them, 3 degrees of freedom")

    print("How often something unrelated matches")
    best = M.D(visits)
    check("D", best, 0.05, "chi2 of one dark-companion orbit for both")
    R = json.loads((HERE / "chance_match.json").read_text())
    C = table("chance_orbits.csv")
    for kind, key in (("random_omega_and_phase", "chance_random_orientation_and_phase"), ("random_phase", "chance_random_phase")):
        check(key, 100 * R[kind]["as_good"] / R[kind]["n"], 0.5, f"share of {R[kind]['n']:,} orbits like Gaia's that fit as well ({kind.replace('_', ' ')}), %")
        r = [float(c["D"]) <= best for c in C if c["unrelated_orbit"] == kind]
        report(abs(100 * mean(r) - Q[key]) < 2, f"    the same from the {len(r):,} orbits listed: {100 * mean(r):.1f}%")
    sample, diff = rng.sample(C, 60), 0
    for c in sample:
        x = M.D(visits, math.radians(float(c["omega_deg"])), float(c["t_periastron"]))
        diff += (x <= best) != (float(c["D"]) <= best)
    report(diff <= 1, f"60 of these orbits fitted again: {diff} change sides")
    other = [M.D([(t[0], visits[k][1], visits[k][2]) for t, k in zip(visits, p)]) for p in itertools.permutations(range(4)) if p != (0, 1, 2, 3)]
    check("other_orders_as_good", sum(x <= best for x in other), 0, f"of the {len(other)} other orders of the four velocities, as good (lowest chi2 {min(other):.0f})")
    stars = {}
    for r in table("other_star_velocities.csv"):
        stars.setdefault(r["gaia_dr4_source_id"], []).append(float(r["v_kms"]))
    check("other_stars", len(stars), 0, "other stars with four or more nights")
    check("other_star_sets", sum(20 if len(q) > 4 else 8 for q in stars.values()), 0, "sets of four velocities drawn from them")
    check("other_star_sets_as_good", R["other_stars"]["as_good"], 0, "of these, as good on this star's dates")
    x = [M.D([(t[0], y, math.hypot(0.025, FLOOR)) for t, y in zip(visits, rng.sample(rng.choice(list(stars.values())), 4))]) for _ in range(60)]
    report(min(x) > best, f"60 new sets: lowest chi2 {min(x):.0f}")

    print("Joint fit (draws from fit_orbit.py; masses recomputed)")
    D, F = numbers("draws_dark.csv"), numbers("draws_light_free.csv")
    mass = lambda d: companion_mass(d["P"], d["K"], d["e"], math.sin(math.radians(d["i_deg"])), d["m1"])
    MD, MF = [mass(d) for d in D], [mass(d) for d in F]
    ML = [m for m, d in zip(MF, F) if d["r"] <= 1]        # only orbits that need no negative light
    check("mass_dark", median(MD), 0.4, "companion mass, dark, Jupiter masses")
    check("mass_dark_error", stdev(MD), 0.4, "its error")
    p = percentiles(ML, 15.865, 50, 84.135)
    check("mass_light", p[1], 0.4, "companion mass, any light the orbit allows, Jupiter masses")
    check("mass_light_minus", p[1] - p[0], 0.4, "its lower error")
    check("mass_light_plus", p[2] - p[1], 0.4, "its upper error")
    check("mass_negative_light_allowed", median(MF), 0.4, "the same fit with negative light allowed, Jupiter masses")
    check("mass_negative_light_allowed_error", stdev(MF), 0.4, "its error")
    for tag, r in (("dark", MD), ("light", ML)):
        for limit in (70.2, 73.4, 76.5, 78.5):
            check(f"below_{str(limit).replace('.', 'p')}_{tag}", 100 * mean(x < limit for x in r), 2, f"probability below {limit} Jupiter masses, {'dark' if tag == 'dark' else 'any light allowed'}, %")
    r = [mass(d) for d in numbers("draws_dark_common.csv")]
    check("mass_dark_common", median(r), 0.4, "companion mass, dark, with the APOGEE velocities from common spectra, Jupiter masses")
    check("mass_dark_common_error", stdev(r), 0.4, "its error")
    p = percentiles([mass(d) for d in numbers("draws_light_free_common.csv") if d["r"] <= 1], 15.865, 50, 84.135)
    check("mass_light_common", p[1], 0.4, "the same, any light the orbit allows")
    check("mass_light_common_minus", p[1] - p[0], 0.4, "its lower error")
    check("mass_light_common_plus", p[2] - p[1], 0.4, "its upper error")
    for k, tol in (("P", 0.002), ("e", 0.005), ("K", 0.03), ("i_deg", 0.3)):
        check(k, median(d[k] for d in D), tol, k)
        check(k + "_error", stdev(d[k] for d in D), tol, k + ", error")
    ratio = [d["m1"] * MJUP / x for d, x in zip(D, MD)]
    check("companion_velocity_ratio", median(ratio), 0.05, "companion's velocity amplitude over the star's")
    check("companion_velocity", median(q * d["K"] for q, d in zip(ratio, D)), 0.3, "companion's velocity amplitude, km/s")
    check("companion_velocity_error", stdev(q * d["K"] for q, d in zip(ratio, D)), 0.1, "its error, km/s")
    r = [mass(d) for d in numbers("draws_without_gaia_velocities.csv")]
    check("mass_without_gaia_velocities", median(r), 0.6, "companion mass without Gaia's velocities, light free, Jupiter masses")
    check("mass_without_gaia_velocities_error", stdev(r), 0.6, "its error")
    b = G["SB1"]["semi_amplitude_primary"]
    check("gaia_spectrometer_K", b["value"], 0.05, f"velocity amplitude from Gaia's own spectrometer, km/s (error {b['error']:.2f})")

    print("Light and mass")
    share = [x / MJUP / (d["m1"] + x / MJUP) * (1 - d["r"]) for d, x in zip(F, MF)]
    light = [100 * q / (1 - q) for q in share]
    (zero, slope), _, _ = least_squares([[1.0, q] for q in light], MF, [1.0] * len(MF))
    check("mass_per_percent", slope, 0.1, "Jupiter masses added per percent of the star's light in G")
    check("light_limit", percentiles([q for q in light if q >= 0], 95)[0], 0.2, "limit on the light from the orbit, 95%, %")
    X = table("companion_light_models.csv")
    for m in (70, 75, 80):
        q = [float(r["percent_of_star_light_in_G"]) for r in X if r["companion_mjup"] == str(m)]
        check(f"model_light_{m}_low", min(q), 0.03, f"light of a companion of {m} Jupiter masses in published models, 1 to 10 Gyr, lowest, %")
        check(f"model_light_{m}_high", max(q), 0.05, "    highest, %")
    agree = []
    for key in sorted({(r["models"], r["age_gyr"]) for r in X}):
        s = [(float(r["companion_mjup"]), zero + slope * float(r["percent_of_star_light_in_G"])) for r in X if (r["models"], r["age_gyr"]) == key]
        for (m, y), (m2, y2) in zip(s, s[1:]):
            if (y - m) * (y2 - m2) <= 0:
                agree.append(m + (y - m) / ((y - m) - (y2 - m2)))
    check("agree_low", min(agree), 0.6, "mass at which orbit and model light agree, lowest, Jupiter masses")
    check("agree_high", max(agree), 0.7, "    highest")

    print("Could it be an ordinary star? (chi2 recomputed from the data at the listed orbits)")
    noise = json.loads((HERE / "fit_results.json").read_text())["light_free"]
    tr = numbers("gaia_transits.csv")
    gv = [r for r in numbers("gaia_velocities.csv") if r["used_by_gaia"] == 1]

    def chi2(r):
        m2, P, Tp, e = r["companion_solar_masses"], r["P"], r["Tp"], r["e"]
        a1 = m2 / (M1 + m2) * ((M1 + m2) * (P / YEAR) ** 2) ** (1 / 3)
        K = k_of(a1, math.sqrt(1 - r["cosi"] ** 2), P, e)
        A, B, FF, GG = thiele_innes(r["r"] * a1 * r["plx"], r["omega"], r["node"], r["cosi"])
        M_, y, s = [], [], []
        for q in tr:
            t, S, C_ = q["t_days_from_J2017.5_TCB"], math.sin(q["scan_angle_rad"]), math.cos(q["scan_angle_rad"])
            E = anomaly(2 * math.pi * (t - Tp) / P, e)
            X_, Y_ = math.cos(E) - e, math.sqrt(1 - e * e) * math.sin(E)
            y.append(q["position_al_mas"] - (r["plx"] + bias) * q["parallax_factor_al"] - (B * X_ + GG * Y_) * S - (A * X_ + FF * Y_) * C_)
            M_.append([S, C_, t / YEAR * S, t / YEAR * C_])
            s.append(math.hypot(q["error_mas"], noise["s_al"]["median"]))
        c = least_squares(M_, y, s)[2]
        c += sum((q["v_kms"] - r["gamma_gaia"] - velocity(q["t_days_from_J2017.5"], P, Tp, e, r["omega"], K)) ** 2 / (q["e_v_kms"] ** 2 + noise["s_gaia"]["median"] ** 2) for q in gv)
        return c + sum(((y_ - r["gamma_apogee"] - velocity(t, P, Tp, e, r["omega"], K)) / s_) ** 2 for t, y_, s_ in visits)

    T = {r["companion_solar_masses"]: r for r in numbers("mass_test.csv")}
    low = min(T.values(), key=lambda r: r["chi2"])
    c0 = chi2(low)
    for m, key in ((0.08, "star_008"), (0.1, "star_010"), (0.15, "star_015")):
        check(key + "_chi2", chi2(T[m]) - c0, 1.0, f"companion of {m} solar masses, light free: chi2 above the best orbit")
        check(key + "_light", T[m]["light_needed_percent"], 0.3, "    light it would need, %")

    print("A third star")
    o = G["OrbitalAlternative"]["elements"]
    P, Tp, e, j = (o[k]["value"] for k in ("period", "t_periastron", "eccentricity", "astrometric_jitter"))
    M_, y, s = [], [], []
    for q in tr:
        t, S, C_ = q["t_days_from_J2017.5_TCB"], math.sin(q["scan_angle_rad"]), math.cos(q["scan_angle_rad"])
        E, yr = anomaly(2 * math.pi * (t - Tp) / P, e), t / YEAR
        X_, Y_, k = math.cos(E) - e, math.sqrt(1 - e * e) * math.sin(E), 0.5 * (yr * yr - 2.25)
        M_.append([S, C_, q["parallax_factor_al"], yr * S, yr * C_, X_ * C_, X_ * S, Y_ * C_, Y_ * S, k * S, k * C_])
        y.append(q["position_al_mas"])
        s.append(math.hypot(q["error_mas"], j))
    x, N, _ = least_squares(M_, y, s)
    I = [solve(N, [float(i == k) for i in range(11)]) for k in (9, 10)]
    q = solve([[I[0][9], I[0][10]], [I[1][9], I[1][10]]], x[9:])
    check("acceleration_sigma", math.sqrt(x[9] * q[0] + x[10] * q[1]), 0.15, "acceleration on top of Gaia's orbit, in units of its error")
    r = []
    for d in D:
        si = math.sin(math.radians(d["i_deg"]))
        r.append(companion_mass(d["P"], k_of(d["a0_mas"] / d["plx_mas"] / 0.9, si, d["P"], d["e"]), d["e"], si, d["m1"]))
    check("mass_third_light_10", median(r), 0.6, "companion mass if a third star gave 10% of the light, Jupiter masses")

    print("Host star and the double-line catalogue")
    H = json.loads((HERE / "host_star.json").read_text())
    k = H["Ks_mag"] + 5 * math.log10(G["source"]["parallax"] - bias) - 10
    check("host_mass", 10 ** sum(c * (k - 7.5) ** i for i, c in enumerate(H["a"])), 0.002, "host mass from its K magnitude, solar masses")
    check("distance_pc", 1000 / (G["source"]["parallax"] - bias), 0.1, "distance, pc")
    r = table("double_line_catalogue_comparison.csv")
    check("steady_dwarfs", len(r), 0, "steady red dwarfs of similar colour and signal-to-noise searched by the catalogue")
    check("steady_dwarfs_listed", sum(int(q["listed_as_two_spectrum"]) for q in r), 0, "of these, listed as two-spectrum binaries")
    for q in table("double_line_catalogue_velocities.csv"):
        t = next(z["t_days_from_J2017.5_TCB"] for z in a if int(z["mjd"]) == int(q["mjd"]))
        c = median(d["gamma_apogee"] - u * velocity(t, d["P"], d["Tp"], d["e"], math.radians(d["omega_deg"]), d["K"]) for d, u in zip(D, ratio))
        print(f"        {q['mjd']}: companion expected at {c:+.1f} km/s; the catalogue's second velocity {q['v2_tied_kms']} (tied fit), {q['v2_free_kms']} (free fit)")

    print("Times of the star's highest and lowest velocity")
    for kind, turn in (("highest", 0.0), ("lowest", math.pi)):
        for n, day in zip(Q[f"{kind}_velocity_orbits"], Q[f"{kind}_velocity_jd"]):
            x = []
            for d in D:
                f = math.remainder(turn - math.radians(d["omega_deg"]), 2 * math.pi)
                E = 2 * math.atan2(math.sqrt(1 - d["e"]) * math.sin(f / 2), math.sqrt(1 + d["e"]) * math.cos(f / 2))
                x.append(T0 + d["Tp"] + d["P"] * ((E - d["e"] * math.sin(E)) / (2 * math.pi) + n))
            c = median(x)
            x = [c + math.remainder(q - c, 34.18) for q in x]
            report(abs(median(x) - day) < 0.3 and stdev(x) < 1.05, f"{kind}: JD {median(x):.1f} +- {stdev(x):.1f} (quoted {day} +- 1)")
    print("All quoted numbers reproduced." if not bad else f"{bad} numbers differ.")
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main())
