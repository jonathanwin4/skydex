#!/usr/bin/env python3
"""Recompute the numbers quoted in the entry from the tables in this folder. Standard library only, under a minute.

  python3 verify.py        prints each number, the value quoted, and OK or DIFFERS; exit code 1 if any differs
"""
import cmath
import csv
import json
import math
import random
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
Q = json.loads((HERE / "results.json").read_text())["quoted"]

# Radio orbit from pulsar timing (Fermi LAT third pulsar catalogue, arXiv 2307.11132)
PERIOD = 0.33511972756536590       # days
NODE = 56644.857252691405          # MJD (TDB): the pulsar crosses the sky plane moving away from us
X = 0.506050498                    # projected size of the pulsar's orbit, light-seconds
TESS_FLUX = 6.69                   # electrons per second expected for TESS magnitude 18.38
TSUN, C, MINUTES = 4.925490947e-6, 299792.458, PERIOD * 1440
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


def solve(M, v):
    """solve M x = v and return x and the inverse of M"""
    n = len(v)
    A = [list(r) + [v[i]] + [float(i == j) for j in range(n)] for i, r in enumerate(M)]
    for i in range(n):
        p = max(range(i, n), key=lambda r: abs(A[r][i]))
        A[i], A[p] = A[p], A[i]
        A[i] = [a / A[i][i] for a in A[i]]
        for r in range(n):
            if r != i:
                A[r] = [a - A[r][i] * b for a, b in zip(A[r], A[i])]
    return [r[n] for r in A], [r[n + 1:] for r in A]


def fit(columns, y, e):
    """weighted least squares: values, errors, chi2"""
    n = len(columns)
    w = [1 / s ** 2 for s in e]
    M = [[sum(a * b * k for a, b, k in zip(columns[i], columns[j], w)) for j in range(n)] for i in range(n)]
    x, inv = solve(M, [sum(a * b * k for a, b, k in zip(c, y, w)) for c in columns])
    chi2 = sum(((b - sum(x[i] * columns[i][m] for i in range(n))) / e[m]) ** 2 for m, b in enumerate(y))
    return x, [math.sqrt(inv[i][i]) for i in range(n)], chi2


def waves(t, period=PERIOD):
    """constant, once per orbit (cos, sin), twice per orbit (cos, sin); a peak at the node is +cos"""
    p = [2 * math.pi * (a - NODE) / period for a in t]
    return [[1.0] * len(p), [math.cos(a) for a in p], [math.sin(a) for a in p],
            [math.cos(2 * a) for a in p], [math.sin(2 * a) for a in p]]


def percentiles(values, weights, *share):
    pairs, total, run, out, want = sorted(zip(values, weights)), sum(weights), 0.0, [], list(share)
    for v, w in pairs:
        run += w
        while want and run >= want[0] * total:
            out.append(v)
            want.pop(0)
    return out


# ---- Gaia ----
def gaia(star):
    rows = [r for r in table("gaia_points.csv") if r["star"] == star]
    f = [float(r["g_flux"]) for r in rows]
    m = sorted(f)[len(f) // 2]
    return rows, [float(r["bjd_tdb_minus_2400000.5"]) for r in rows], [v / m for v in f], [float(r["g_flux_error"]) / m for r in rows]


print("GAIA")
rows, t, f, e = gaia("companion")
W = waves(t)
x, s, chi2 = fit(W, f, e)
check("gaia_points", len(t), 0, "measurements of the companion")
check("gaia_twice_percent", 100 * x[3], 0.02, "twice per orbit, in phase with the radio timing, %")
check("gaia_twice_error", 100 * s[3], 0.01, "its error")
check("gaia_sigma", x[3] / s[3], 0.5, "in sigma")
check("gaia_twice_out_of_phase_percent", 100 * x[4], 0.02, "twice per orbit, out of phase, %")
phase = math.atan2(x[4], x[3]) / (4 * math.pi)
phase_error = math.hypot(x[4] * s[3], x[3] * s[4]) / (x[3] ** 2 + x[4] ** 2) / (4 * math.pi)
check("gaia_peak_offset_minutes", phase * MINUTES, 0.2, "peaks minus radio prediction, minutes")
check("gaia_peak_offset_error", phase_error * MINUTES, 0.2, "its error")
check("gaia_once_percent", 100 * x[2], 0.02, "once per orbit (sin), %; negative = brighter with the pulsar-facing side in view")
check("gaia_once_error", 100 * s[2], 0.01, "its error")
check("chi2_constant", fit(W[:1], f, e)[2], 0.5, "chi2, constant light")
check("chi2_waves", chi2, 0.5, "chi2, both waves")

mean = sum(a / b ** 2 for a, b in zip(f, e)) / sum(1 / b ** 2 for b in e)
y = [(a - mean) / b ** 2 for a, b in zip(f, e)]
low, high, step = 0.5, 24.0, 1 / (25 * (max(t) - min(t)))
z = [v * cmath.exp(2j * math.pi * low * (a - t[0])) for v, a in zip(y, t)]
turn = [cmath.exp(2j * math.pi * step * (a - t[0])) for a in t]
best, count = (0.0, 0.0), int((high - low) / step)
for k in range(count):
    p = abs(sum(z))
    if p > best[0]:
        best = (p, low + k * step)
    z = [a * b for a, b in zip(z, turn)]
check("gaia_search_orbit_days", 2 / best[1], 0.00002, f"orbit from the strongest of {count:,} trial frequencies, Gaia alone, days")

_, tn, fn, en = gaia("neighbour")
xn, sn, _ = fit(waves(tn), fn, en)
check("neighbour_twice_percent", 100 * math.hypot(xn[3], xn[4]), 0.04, "the neighbour 3.6 arcsec away, twice per orbit, %")

SEP, ANGLE = 3.60, 256.4           # neighbour: arcsec, degrees east of north
near, far = [], []
for i, r in enumerate(rows):
    if r["scan_angle_deg"]:
        across = abs(SEP * math.sin(math.radians(float(r["scan_angle_deg"]) - ANGLE)))
        (near if across < 1.8 else far).append(i)
for key, group, what in (("gaia_neighbour_in_line_percent", near, "neighbour in line with the scan"),
                         ("gaia_neighbour_aside_percent", far, "neighbour well to the side")):
    xx, ss, _ = fit([[c[i] for i in group] for c in W], [f[i] for i in group], [e[i] for i in group])
    check(key, 100 * xx[3], 0.02, f"twice per orbit from the {len(group)} passages with the {what}, % (+- {100 * ss[3]:.2f})")

# ---- TESS ----
print("TESS")
sectors = {}
for r in table("tess_points.csv"):
    sectors.setdefault(r["sector"], []).append((float(r["bjd_tdb_minus_2400000.5"]), float(r["flux_e_per_s"])))
factors = [0.70 + 0.0057 * i for i in range(50)] + [1.015 + 0.0081 * i for i in range(50)]
trials = {name: [fit(waves([a for a, _ in p], PERIOD * k), [b for _, b in p], [1.0] * len(p))[0][1:] for k in [1.0] + factors]
          for name, p in sectors.items()}


def rms(v):
    return math.sqrt(sum(a * a for a in v) / len(v))


def combine(first):
    """mean over the sectors, each weighted by the scatter of its amplitudes at the other periods"""
    w = {k: 1 / rms([a for r in v[1:] for a in r[first:first + 2]]) ** 2 for k, v in trials.items()}
    m = [[sum(w[k] * v[j][first + i] for k, v in trials.items()) / sum(w.values()) for i in (0, 1)] for j in range(len(factors) + 1)]
    return m[0], rms([a for r in m[1:] for a in r]), max(math.hypot(*r) for r in m[1:])


twice, err2, strongest = combine(2)
once, err1, _ = combine(0)
check("tess_sectors", len(sectors), 0, "sectors")
check("tess_twice_percent", 100 * twice[0] / TESS_FLUX, 0.15, "twice per orbit, in phase with the radio timing, %")
check("tess_twice_error", 100 * err2 / TESS_FLUX, 0.06, "its error, from other periods")
check("tess_sigma", twice[0] / err2, 1.0, "in sigma")
check("tess_once_percent", 100 * once[1] / TESS_FLUX, 0.15, "once per orbit (sin), %")
print(f"        strongest of {len(factors)} other periods: {strongest / math.hypot(*twice):.2f} of the signal")
for name in "AB":
    R = [r for r in table("tess_sectors.csv") if r["extraction"] == name]
    w2, w1 = [float(r["error2"]) ** -2 for r in R], [float(r["error1"]) ** -2 for r in R]
    c2 = sum(a * float(r["cos2"]) for a, r in zip(w2, R)) / sum(w2)
    s1 = sum(a * float(r["sin1"]) for a, r in zip(w2 if name == "B" else w1, R)) / sum(w2 if name == "B" else w1)
    check(f"tess_{name}_twice_percent", 100 * c2 / TESS_FLUX, 0.06, f"extraction {name}, from the sector table, twice per orbit, %")
    check(f"tess_{name}_sigma", c2 * math.sqrt(sum(w2)), 0.6, "in sigma")
    check(f"tess_{name}_once_percent", 100 * s1 / TESS_FLUX, 0.06, "once per orbit (sin), %")
    check(f"tess_{name}_sectors_positive", sum(float(r["cos2"]) > 0 for r in R), 0, "sectors with the wave in phase")

# ---- What star makes this swing: a model, not a measurement ----
# Inputs: Gaia swing; mass function from the radio orbit; MeerKAT Shapiro delay (H3 0.277 +- 0.051 microseconds, ratio
# 0.709 +- 0.121, arXiv 2412.01148). Assumed, and not results: neutron star anywhere between 1.0 and 2.5 solar masses, broad ranges
# for limb and gravity darkening, reddening E(B-V) 0.10 to 0.17.
print("MODEL")
rng = random.Random(8)
P = PERIOD * 86400
FM = 4 * math.pi ** 2 * X ** 3 / (TSUN * P ** 2)
K1 = 2 * math.pi * X * C / P
draws = []
while len(draws) < 60000:
    m1, ci = rng.uniform(1.0, 2.5), rng.random()
    si = math.sqrt(1 - ci * ci)
    if si < 0.2:
        continue
    m2 = 0.2
    for _ in range(25):
        m2 = (FM * (m1 + m2) ** 2) ** (1 / 3) / si
    ratio = si / (1 + ci)
    w = math.exp(-0.5 * ((ratio - 0.709) / 0.121) ** 2 - 0.5 * ((TSUN * 1e6 * m2 * ratio ** 3 - 0.277) / 0.051) ** 2)
    swing = rng.gauss(0.0186, 0.0015) * rng.uniform(1.0, 1.1)       # heating can hide up to 10% of it
    grav, limb = rng.uniform(0.25, 0.75), rng.uniform(0.35, 0.60)
    a = (TSUN * (m1 + m2) * (P / 2 / math.pi) ** 2) ** (1 / 3) * C / 695700
    radius = a * (swing * (3 - limb) / (0.15 * (15 + limb) * (1 + grav) * m1 / m2 * si * si)) ** (1 / 3)
    distance = []
    for temperature, bolometric in ((rng.gauss(7900, 400), 0.03), (rng.gauss(9250, 300), -0.085)):
        light = radius ** 2 * (temperature / 5772) ** 4                 # solar units; next line: G 18.585, dust, Sun 4.74
        distance.append(10 ** ((18.585 - 2.7 * rng.uniform(0.10, 0.17) - 4.74 + 2.5 * math.log10(light) + bolometric + 5) / 5) / 1000)
    draws.append((math.degrees(math.acos(ci)), m2, radius, K1 * m1 / m2, *distance, math.log10(27423 * m2 / radius ** 2), w))
column = list(zip(*draws))
for i, (key, tolerance, what) in enumerate((("model_tilt_deg", 1.5, "tilt of the orbit, degrees"),
                                            ("model_mass_msun", 0.01, "companion mass, solar masses"),
                                            ("model_radius_rsun", 0.01, "companion radius, solar radii"),
                                            ("model_velocity_km_s", 8, "expected speed of the companion, km/s"),
                                            ("model_distance_7900K_kpc", 0.1, "distance for 7,900 K, kpc"),
                                            ("model_distance_9250K_kpc", 0.15, "distance for 9,250 K, kpc"),
                                            ("model_gravity_log_g", 0.05, "surface gravity, log g"))):
    lo, mid, hi = percentiles(column[i], column[-1], 0.16, 0.5, 0.84)
    check(key, mid, tolerance, what)
    print(f"        68% range {lo:.3g} to {hi:.3g}")
distance_7900 = percentiles(column[4], column[-1], 0.5)[0]
check("model_swing_at_1kpc_percent", 1.86 / distance_7900 ** 3, 0.03,
      "swing expected at the radio distance of 1 kpc (same brightness, so a star smaller in proportion), %")

# ---- SOAR velocities by others: not copied here, checked only if you fetch their file ----
print("SOAR")
SOAR_FILE = "pulsars.json"
SOAR_LINK = ("https://raw.githubusercontent.com/edscott321/research-programs/"
             "fdbe7228922ab55104908b4b78d36a864c5d4837/soar-pulsars/results/pulsars.json")
FIRST = 57402.11372                # middle of the first exposure (start 2016-01-15 02:34:55.6 UT, NOIRLab archive), MJD (TDB, barycentric)
if (HERE / SOAR_FILE).is_file():
    published = json.loads((HERE / SOAR_FILE).read_text(encoding="utf-8"))["j1036_8317"]
    rv = published["rv"]
    V = waves([FIRST + h / 24 for h in rv["hours"]])[:3]
    xv, _, _ = fit(V, rv["v"], rv["e"])
    xh, sh, chi2 = fit(V[:2], rv["v"], rv["e"])                         # held to the radio phase: fastest approach at the node
    check("soar_speed_km_s", math.hypot(xv[1], xv[2]), 3, "speed of the companion, km/s")
    check("soar_late_minutes", math.atan2(-xv[2], -xv[1]) / (2 * math.pi) * MINUTES, 1.5,
          "velocity curve behind the radio clock, minutes")
    lo, mid, hi = percentiles(column[3], column[-1], 0.16, 0.5, 0.84)
    check("soar_model_difference_sigma", (mid - published["K2"]) / math.hypot(published["K2_err"], (hi - lo) / 2), 0.3,
          "model speed above the SOAR speed, in sigma")
    check("soar_held_speed_km_s", -xh[1], 2, "speed with the phase held to the radio clock, km/s")
    check("soar_held_error_km_s", sh[1], 1, "its error")
    check("soar_held_chi2", chi2, 1, "its chi2, for 10 degrees of freedom")
    check("soar_held_difference_sigma", (mid + xh[1]) / math.hypot(sh[1], (hi - lo) / 2), 0.2, "model speed above it, in sigma")
else:
    print(f"        skipped: to check the SOAR comparison, save this file next to verify.py as {SOAR_FILE}\n        {SOAR_LINK}")

print("\nAll quoted numbers agree." if not bad else f"\n{bad} numbers differ.")
sys.exit(bool(bad))
