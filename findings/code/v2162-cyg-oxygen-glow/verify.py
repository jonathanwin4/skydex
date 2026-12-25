#!/usr/bin/env python3
"""Recomputes the numbers quoted for the oxygen glow at V2162 Cygni from the tables in this folder.
Standard library only, runs in seconds. Exit code 0 when every number agrees with results.json."""
import csv
import json
import math
import random
import statistics as st
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
RESULTS = json.loads((HERE / "results.json").read_text())
bad = []


def table(name):
    with open(HERE / name, newline="") as f:
        return list(csv.DictReader(f))


def check(key, value, digits=2):
    want, tol = RESULTS[key]["value"], RESULTS[key]["tolerance"]
    ok = abs(value - want) <= tol
    if not ok:
        bad.append(key)
    print(f"  {'ok ' if ok else 'BAD'} {key}: {value:.{digits}f} (quoted {want})")


def wmean(pairs):
    """Weighted mean of (value, error); the error grows with the scatter when there are more than 4 values."""
    w = [1 / e ** 2 for _, e in pairs]
    m = sum(v * a for (v, _), a in zip(pairs, w)) / sum(w)
    chi = math.sqrt(sum(((v - m) / e) ** 2 for v, e in pairs) / (len(pairs) - 1)) if len(pairs) > 4 else 1
    return m, max(1, chi) / math.sqrt(sum(w))


# ---------------------------------------------------------------- 1. NSNS rings
print("NSNS: 5007 angstrom brightness around the star, as published, background from 18 to 30 arcmin")
SEC = ["N_NE", "NE_E", "E_SE", "SE_S", "S_SW", "SW_W", "W_NW", "NW_N"]
rings = table("nsns_rings.csv")
back = [r for r in rings if (r["r_in_arcmin"], r["r_out_arcmin"]) == ("18", "30")][0]
b = [float(back["oiii_" + s]) for s in SEC]
b0, eb = st.median(b), st.stdev(b) / math.sqrt(8)
prof = []
for r in rings[:-1]:
    v = [float(r["oiii_" + s]) for s in SEC]
    prof.append((float(r["r_in_arcmin"]), float(r["r_out_arcmin"]), float(r["oiii_all"]) - b0,
                 math.hypot(st.stdev(v) / math.sqrt(8), eb)))
    print("     %4.1f to %4.1f arcmin: %5.2f +- %.2f R" % prof[-1])
check("nsns_2_to_3_arcmin_R", prof[1][2])
check("nsns_2_to_3_arcmin_error_R", prof[1][3])
half = prof[0][2] / 2
for p, q in zip(prof, prof[1:]):
    if p[2] >= half > q[2]:
        a, c = (p[0] + p[1]) / 2, (q[0] + q[1]) / 2
        r_half = a + (p[2] - half) / (p[2] - q[2]) * (c - a)
        break
check("nsns_half_brightness_radius_arcmin", r_half)
PC = 758.6  # Gaia DR4 distance, pc (zero-point corrected)
check("nsns_half_brightness_radius_pc", r_half * PC / 3437.75)

# ---------------------------------------------------------------- 2. centre
print("Centre of the glow (exponential disc with the inner 1.25 arcmin masked, 400 block resamples)")
cen = [(float(r["east_arcmin"]), float(r["north_arcmin"])) for r in table("centre_resamples.csv")]
BLUE = (-0.99, -2.23)  # Gaia DR4 1970974274701893760 relative to V2162 Cyg, arcmin
dist = sorted(math.hypot(*c) for c in cen[1:])
check("centre_95pc_radius_arcmin", dist[int(0.95 * len(dist))])
check("resamples_nearer_the_blue_star", sum(math.dist(c, BLUE) < math.hypot(*c) for c in cen[1:]), 0)
check("blue_star_separation_arcmin", math.hypot(*BLUE))

# ---------------------------------------------------------------- 3. B stars of the same brightness
print("Control: B stars of similar brightness in the same survey, 2 to 3 arcmin ring")
ctl = table("b_star_controls.csv")
me, ctl = float(ctl[0]["oiii_2_3"]), [float(r["oiii_2_3"]) for r in ctl[1:]]
check("control_stars", len(ctl), 0)
check("control_median_R", st.median(ctl))
check("controls_brighter", sum(x >= me for x in ctl), 0)

# ---------------------------------------------------------------- 4. LAMOST, rule fixed in advance
print("LAMOST: 5007 line, mean of the fibres near a position minus the mean 14 to 35 arcmin away")
fib = table("lamost_fibres.csv")
for f in fib:
    f["ra"], f["de"], f["E"], f["N"] = (float(f[k]) for k in ("ra_deg", "dec_deg", "east_arcmin", "north_arcmin"))
    f["r"], f["grp"] = math.hypot(f["E"], f["N"]), (f["plate"], f["spectrograph"])
    for c in ("5007_simple", "5007_star_model", "5007_lookalike", "6563", "6585"):
        f[c] = (float(f["f" + c]), float(f["e" + c])) if f["f" + c] else None


def score(ra, de, rad, col, fibres=fib):
    d = [(60 * math.hypot((f["ra"] - ra) * math.cos(math.radians(de)), f["de"] - de), f) for f in fibres if f[col]]
    grp = {f["grp"] for x, f in d if x < rad}
    a = [f[col] for x, f in d if x < rad]
    o = [f[col] for x, f in d if 14 <= x < 35 and f["grp"] in grp]
    if not a or len(o) < 8:
        return None
    (m, e), (m2, e2) = wmean(a), wmean(o)
    return m - m2, math.hypot(e, e2), (m - m2) / math.hypot(e, e2)


pos = table("lamost_test_positions.csv")
for setno, col, name in (("1", "5007_simple", "test"), ("2", "5007_star_model", "second_method")):
    for rad in (5, 9):
        s = [(score(float(p["ra_deg"]), float(p["dec_deg"]), rad, col), p["what"]) for p in pos if p["set"] == setno]
        mine = [x[2] for x, w in s if w != "random"][0]
        check(f"lamost_{name}_{rad}arcmin_sigma", mine, 1)
        check(f"lamost_{name}_{rad}arcmin_best_random_sigma", max(x[2] for x, w in s if w == "random" and x), 1)

# ---------------------------------------------------------------- 5. LAMOST, thousands of random positions
print("LAMOST long plate: share of 3,000 random positions that do as well as V2162 Cyg inside 5 arcmin")
F = [f for f in fib if f["plate"] == "long" and f["5007_lookalike"]]
ratio = [f["5007_lookalike"][0] / f["5007_lookalike"][1] for f in F]
grow = max(1, 1.4826 * st.median(abs(x) for x in ratio))
for f in F:
    f["v"], f["s"] = f["5007_lookalike"][0], math.hypot(f["5007_lookalike"][1] * grow, 10)


def simple(e0, n0, rad):
    q = [f for f in F if math.hypot(f["E"] - e0, f["N"] - n0) < rad]
    return (sum(f["v"] / f["s"] ** 2 for f in q) / math.sqrt(sum(1 / f["s"] ** 2 for f in q)), len(q)) if q else (0, 0)


rng = random.Random(3)
s0, n0 = simple(0, 0, 5)
vals = []
while len(vals) < 3000:
    k = rng.choice(F)
    e1, n1 = k["E"] + rng.gauss(0, 2), k["N"] + rng.gauss(0, 2)
    if math.hypot(e1, n1) < 19:
        continue
    s1, m1 = simple(e1, n1, 5)
    if m1 >= min(4, n0):
        vals.append(s1)
check("lamost_random_share_percent", 100 * sum(v >= s0 for v in vals) / len(vals))

# ---------------------------------------------------------------- 6. the two LAMOST plates
print("LAMOST by plate, inside 5 arcmin, star-model method")
res = {}
for plate in ("long", "short"):
    P = [f for f in fib if f["plate"] == plate]
    far = [f["5007_star_model"] for f in P if f["r"] > 14 and f["5007_star_model"]]
    g = 1.4826 * st.median(abs(v / e) for v, e in far)
    wide = [dict(f, **{"5007_star_model": (f["5007_star_model"][0], f["5007_star_model"][1] * max(1, g))})
            for f in P if f["5007_star_model"]]
    res[plate] = score(322.31188, 44.33812, 5, "5007_star_model", wide)
    check(f"lamost_{plate}_plate_excess", res[plate][0], 0)
    check(f"lamost_{plate}_plate_error", res[plate][1], 0)


def slope(I, V):
    """Weighted straight line, clipping points beyond 4 sigma; returns slope and error."""
    keep, s = list(range(len(I))), 1
    for _ in range(4):
        w = [1 / V[i][1] ** 2 for i in keep]
        W, X, Y = sum(w), sum(a * I[i] for a, i in zip(w, keep)), sum(a * V[i][0] for a, i in zip(w, keep))
        XX, XY = sum(a * I[i] ** 2 for a, i in zip(w, keep)), sum(a * I[i] * V[i][0] for a, i in zip(w, keep))
        k = (W * XY - X * Y) / (W * XX - X * X)
        c = (Y - k * X) / W
        r = [(V[i][0] - k * I[i] - c) / V[i][1] for i in range(len(I))]
        md = st.median(r)
        s = max(1, 1.4826 * st.median(abs(x - md) for x in r))
        err = s * math.sqrt(W / (W * XX - X * X))
        keep = [i for i in range(len(I)) if abs(r[i]) < 4 * s]
    return k, err


print("Response of the plates to diffuse light (line flux per NSNS hydrogen rayleigh, fibres beyond 1.5 arcmin)")
sl = {}
for plate, spec in (("long", ("16",)), ("long", ("11", "16")), ("short", ("16",)), ("short", ("11", "16"))):
    q = [f for f in fib if f["plate"] == plate and f["spectrograph"] in spec and f["r"] > 1.5 and f["nsns_halpha_R"] and f["6585"]]
    sl[plate, len(spec)] = slope([float(f["nsns_halpha_R"]) for f in q], [f["6585"] for f in q])[0]
q = [f for f in fib if f["plate"] == "long" and f["spectrograph"] == "16" and f["r"] > 1.5 and f["nsns_halpha_R"] and f["6563"]]
kH = slope([float(f["nsns_halpha_R"]) for f in q], [f["6563"] for f in q])[0]
scale = kH * 6564.61 / 5008.24
check("short_to_long_response_spectrograph_16", sl["short", 1] / sl["long", 1])
check("short_to_long_response_both", sl["short", 2] / sl["long", 2])
check("lamost_units_per_rayleigh_5007", scale, 0)
for name, f_ in (("low", sl["short", 1] / sl["long", 1]), ("high", sl["short", 2] / sl["long", 2])):
    want_ = res["long"][0] * f_
    check(f"lamost_short_plate_expected_{name}", want_, 0)
    check(f"lamost_short_plate_shortfall_sigma_{name}", (want_ - res["short"][0]) / math.hypot(res["short"][1], res["long"][1] * f_), 1)

print("LAMOST long plate in rings, converted with that one factor")
P = [f for f in fib if f["plate"] == "long" and f["5007_star_model"]]
outer = wmean([f["5007_star_model"] for f in P if 14 <= f["r"] < 35])[0]
for lo, hi in ((0, 1.25), (1.25, 4), (4, 7), (7, 10), (10, 14), (14, 20), (20, 27), (27, 35)):
    q = [(f["5007_star_model"][0], f["5007_star_model"][1] * 1.55) for f in P if lo <= f["r"] < hi]
    m, e = wmean(q)
    print("     %5.2f to %5.2f arcmin, %2d fibres: %5.2f +- %.2f R" % (lo, hi, len(q), (m - outer) / scale, e / scale))
    if lo in (1.25, 4):
        check(f"lamost_ring_{lo:g}_R", (m - outer) / scale)

# ---------------------------------------------------------------- 7. SDSS-V
print("SDSS-V")
sd = table("sdssv_fibres.csv")
near = [r for r in sd if r["catalogid"] == "63050394928587608"][0]
check("sdssv_5007_R", float(near["f5007_R"]), 1)
check("sdssv_sigma", float(near["f5007_R"]) / float(near["noise_R"]), 1)
far = [r for r in sd if float(r["r_arcmin"]) > 14]
check("sdssv_far_spectra", len(far), 0)
check("sdssv_far_above_4_sigma", sum(float(r["f5007_R"]) > 4 * float(r["noise_R"]) for r in far), 0)


def diffuse(sky, line):
    """Line brightness in the SDSS-V fibres of MJD 60532 against NSNS hydrogen, straight line clipped at 3.5 sigma."""
    q = [r for r in sd if r["mjd"] == "60532" and r["sky_fibre"] == sky and r["nsns_halpha_R"] and r[f"f{line}_R"]]
    x, y = [float(r["nsns_halpha_R"]) for r in q], [float(r[f"f{line}_R"]) for r in q]
    e2 = [float(r[f"e{line}_R"]) ** 2 + 4 for r in q]
    w = [1 / a for a in e2]
    for _ in range(6):
        W, X, Y = sum(w), sum(a * b for a, b in zip(w, x)), sum(a * b for a, b in zip(w, y))
        XX, XY = sum(a * b * b for a, b in zip(w, x)), sum(a * b * c for a, b, c in zip(w, x, y))
        k = (W * XY - X * Y) / (W * XX - X * X)
        r_ = [b - k * a - (Y - k * X) / W for a, b in zip(x, y)]
        s = 1.4826 * st.median(abs(a) for a in r_)
        w = [1 / a if abs(b) < 3.5 * s else 0 for a, b in zip(e2, r_)]
    return k, math.sqrt(W / (W * XX - X * X)) * max(1, s / math.sqrt(st.median(e2)))


by_h, by_h_error = diffuse("0", "6563")
by_n = diffuse("0", "6585")[0] / diffuse("1", "6585")[0]
check("sdssv_star_fibres_over_nsns_halpha", by_h, 1)
check("sdssv_star_fibres_over_nsns_halpha_error", by_h_error, 1)
check("sdssv_star_over_sky_fibres_nitrogen", by_n, 1)
check("sdssv_5007_rescaled_low_R", float(near["f5007_R"]) / by_h, 1)
check("sdssv_5007_rescaled_high_R", float(near["f5007_R"]) / by_n, 1)

# ---------------------------------------------------------------- 8. star and light budget
print("Star: 12 ultraviolet and UBV bands against model atmospheres")
band = [(r["band"], float(r["flux_erg_s_cm2_A"]), float(r["fractional_error"])) for r in table("star_photometry.csv")]
fit = {}
for r in table("star_models.csv"):
    P = [float(r[n]) for n, _, _ in band]
    k = sum(p / (o * e * e) for p, (_, o, e) in zip(P, band)) / sum((p / (o * e)) ** 2 for p, (_, o, e) in zip(P, band))
    chi2 = sum(((o - k * p) / (o * e)) ** 2 for p, (_, o, e) in zip(P, band))
    radius = math.sqrt(k) * PC * 3.0857e18                              # cm
    logq = float(r["log_photons_above_35eV_per_cm2_s"]) + math.log10(4 * math.pi * radius ** 2)
    fit[int(r["teff_K"]), float(r["logg"])] = (chi2, radius / 6.957e10, logq)
    print("     %d K, log g %s: chi-square %5.1f, %.1f solar radii, log photons above 35 eV %.1f" % (int(r["teff_K"]), r["logg"], *fit[int(r["teff_K"]), float(r["logg"])]))
best = min(v[0] for v in fit.values())
check("star_best_temperature_K", [t for (t, g), v in fit.items() if v[0] == best][0], 0)
for t in (17000, 18000, 19000, 20000, 21000, 22000):
    check(f"star_chi2_{t}K", fit[t, 3.5][0], 1)
check("star_chi2_25000K", fit[25000, 3.5][0], 1)
check("star_chi2_32500K", fit[32500, 4.75][0], 1)
# errors widened until the best model fits (12 bands, 3 free numbers)
check("star_25000K_above_best_sigma", math.sqrt((fit[25000, 3.5][0] - best) * 9 / best), 1)

print("Light budget: least number of photons above 35.1 eV that keeps the oxygen doubly ionised")
# Lower limit on purpose: published NSNS values, no dust correction, radiative recombination only
# (Badnell 2006, ApJS 167, 334), no light lost to hydrogen and helium.
total = sum(max(p[2], 0) * math.pi * (p[1] ** 2 - (p[0] if i else 0) ** 2) for i, p in enumerate(prof) if p[1] <= 12)
photons = total * 3600 * 1e6 / 4 / math.pi / 206265 ** 2 * 4 * math.pi * (PC * 3.0857e18) ** 2   # 5007 photons per second
check("log_5007_photons_per_s", math.log10(photons))
check("luminosity_5007_1e32_erg_s", photons * 3.967e-12 / 1e32, 1)
need = {}
for t in (8000, 10000, 15000):
    q12 = 8.629e-6 / (9 * math.sqrt(t)) * 2.29 * math.exp(-29170 / t)   # excitation 3P to 1D2, cm3/s
    x = math.sqrt(t / 0.1602)
    alpha = 2.096e-9 / (x * (1 + x) ** (1 - 0.7668) * (1 + math.sqrt(t / 4.377e6)) ** (1 + 0.7668))
    need[t] = photons * alpha / (0.745 * q12)
    print("     gas at %d K: log %.2f per second" % (t, math.log10(need[t])))
check("log_photons_needed_gas_15000K", math.log10(need[15000]))
check("log_photons_needed_gas_10000K", math.log10(need[10000]))
check("shortfall_star_25000K_gas_15000K", need[15000] / 10 ** fit[25000, 3.5][2], 0)
check("shortfall_star_22000K_gas_15000K", need[15000] / 10 ** fit[22000, 3.5][2], 0)
check("shortfall_star_19000K_gas_15000K", math.log10(need[15000]) - fit[19000, 3.5][2], 1)
check("log_photons_star_28000K", fit[28000, 3.5][2])
check("log_photons_star_32500K", fit[32500, 4.75][2])

print("The same for a fast-spinning star with hot poles (Espinosa Lara & Rieutord 2011, 10 solar masses, mean radius 4.6)")
grid = {(int(r["teff_K"]), float(r["logg"])): float(r["log_photons_above_35eV_per_cm2_s"]) for r in table("star_models.csv")}
temps = sorted(t for t, g in grid if g == 3.5)


def log_q(temp, logg):
    """log photons above 35 eV per cm2, linear in temperature and gravity"""
    temp = max(temp, temps[0])
    i = min(sum(t <= temp for t in temps), len(temps) - 1)
    a, b = temps[i - 1], temps[i]
    lo, hi = (grid[a, g] + (grid[b, g] - grid[a, g]) * (temp - a) / (b - a) for g in (3.5, 4.0))
    return lo + (hi - lo) * (min(max(logg, 3.3), 4.1) - 3.5) / 0.5


def solve(f, a, b):
    rising = f(b) > f(a)
    for _ in range(60):
        m = (a + b) / 2
        a, b = (a, m) if (f(m) > 0) == rising else (m, b)
    return (a + b) / 2


def spinning(w, mean_temp, n=300):
    """w: equatorial speed over the orbital speed there; returns equatorial speed in km/s and log photons per second"""
    GM, step, rows = 1.32712e27, math.pi / 2 / n, []
    for i in range(n):
        t = (i + 0.5) * step
        s, c = math.sin(t), math.cos(t)
        r = solve(lambda x: 1 / x + 0.5 * (w * x * s) ** 2 - 1 - 0.5 * w * w, 0.5, 1)
        gr, gt = w * w * r * s * s - 1 / r ** 2, w * w * r * s * c
        g = math.hypot(gr, gt)
        k = w * w * (r * c) ** 3 / 3 + c + math.log(math.tan(t / 2))
        v = solve(lambda x: math.cos(x) + math.log(math.tan(x / 2)) - k, 1e-7, math.pi / 2 - 1e-9)
        rows.append((g, g * (math.tan(v) / math.tan(t)) ** 2, 4 * math.pi * r * r * s * g / -gr * step))
    area = sum(a for _, _, a in rows)
    mean = sum(f * a for _, f, a in rows) / area
    R = 4.6 * 6.957e10 / math.sqrt(area / 4 / math.pi)
    q = sum(10 ** log_q(mean_temp * (f / mean) ** 0.25, math.log10(g * GM / R ** 2)) * a for g, f, a in rows)
    return w * math.sqrt(GM / R) / 1e5, math.log10(q * R ** 2)


spin = {}
for w in (0, 0.6, 0.8, 0.9, 0.98):
    speed, lq = spin[w] = spinning(w, 25000)
    print("     %.0f km/s at the equator: log photons above 35 eV %.2f, %.0f times too few" % (speed, lq, need[15000] / 10 ** lq))
check("spinning_star_equator_km_s", spin[0.9][0], 0)
check("shortfall_spinning_star_25000K_gas_15000K", need[15000] / 10 ** spin[0.9][1], 0)
check("spinning_star_near_break_up_km_s", spin[0.98][0], 0)
check("shortfall_star_near_break_up_25000K_gas_15000K", need[15000] / 10 ** spin[0.98][1], 0)
check("shortfall_spinning_star_22000K_gas_15000K", need[15000] / 10 ** spinning(0.9, 22000)[1], 0)

# ---------------------------------------------------------------- 9. sulphur
print("Sulphur to hydrogen, background from the east side removed")
for r, key in zip(table("sulphur_hydrogen.csv"), ("sulphur_ratio_core", "sulphur_ratio_plateau", "sulphur_ratio_rim", "sulphur_ratio_rim_bright", None)):
    v = (float(r["sii_R"]) - float(r["sii_background_R"])) / (float(r["halpha_R"]) - float(r["halpha_background_R"]))
    print("     %s: %.2f" % (r["region"], v))
    if key:
        check(key, v)

print("ALL NUMBERS AGREE" if not bad else "DISAGREE: " + ", ".join(bad))
sys.exit(1 if bad else 0)
