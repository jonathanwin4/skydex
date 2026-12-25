#!/usr/bin/env python3
"""Recompute the numbers quoted in the entry from the tables in this folder. Standard library only, about half a minute.

  python3 verify.py        prints each number, the value quoted, and OK or DIFFERS; exit code 1 if any differs
"""
import cmath
import csv
import json
import math
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
Q = json.loads((HERE / "results.json").read_text(encoding="utf-8"))["quoted"]
F0, TMAX = 1.1411545, 58069.17421      # from the Gaia light: turns per day; MJD (TDB) of maximum
TESS_FLUX = 1.883                      # electrons per second expected in TESS for the star's Gaia brightness (G 19.456, 66,000 K)
C, RSUN = 299792.458, 695700.0         # km/s, km
bad = 0


def check(key, value, tolerance, what):
    """compare with the quoted value; the tolerance covers rounding"""
    global bad
    ok = abs(value - Q[key]) <= tolerance
    bad += not ok
    print(f"{'OK     ' if ok else 'DIFFERS'} {what}: {value:.6g} (quoted {Q[key]:g})")


def table(name):
    with open(HERE / name, newline="", encoding="utf-8") as f:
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
    """weighted least squares: values, errors (scaled up if the scatter is larger than the errors), chi2"""
    n = len(columns)
    w = [1 / s ** 2 for s in e]
    M = [[sum(a * b * k for a, b, k in zip(columns[i], columns[j], w)) for j in range(n)] for i in range(n)]
    x, inv = solve(M, [sum(a * b * k for a, b, k in zip(c, y, w)) for c in columns])
    chi2 = sum(((b - sum(x[i] * columns[i][m] for i in range(n))) / e[m]) ** 2 for m, b in enumerate(y))
    scale = math.sqrt(max(1, chi2 / (len(y) - n)))
    return x, [scale * math.sqrt(inv[i][i]) for i in range(n)], chi2


def wave(t, f=F0):
    p = [2 * math.pi * f * (a - TMAX) for a in t]
    return [math.cos(a) for a in p], [math.sin(a) for a in p]


def quantile(v, q):
    v = sorted(v)
    k = q * (len(v) - 1)
    i = int(k)
    return v[i] + (k - i) * (v[min(i + 1, len(v) - 1)] - v[i])


# ---- Gaia ----
print("GAIA")
every = table("gaia_points.csv")
rows = [r for r in every if r["used"] == "1"]
t = [float(r["bjd_tdb_minus_2400000.5"]) for r in rows]
f = [float(r["g_flux"]) for r in rows]
e = [float(r["g_flux_error"]) for r in rows]
mean = sum(a / b ** 2 for a, b in zip(f, e)) / sum(1 / b ** 2 for b in e)
f, e = [a / mean for a in f], [b / mean for b in e]
check("gaia_visits", len(every), 0, "visits")
check("gaia_visits_used", len(t), 0, "visits used")

y = [(a - 1) / b ** 2 for a, b in zip(f, e)]
low, high, step = 0.005, 12.0, 1 / (10 * (max(t) - min(t)))
z = [v * cmath.exp(2j * math.pi * low * (a - t[0])) for v, a in zip(y, t)]
turn = [cmath.exp(2j * math.pi * step * (a - t[0])) for a in t]
best, count = (0.0, 0.0), int((high - low) / step)
for k in range(count):
    p = abs(sum(z))
    if p > best[0]:
        best = (p, low + k * step)
    z = [a * b for a, b in zip(z, turn)]
check("gaia_search_hours", 24 / best[1], 0.01, f"period of the strongest of {count:,} trial frequencies from {low} to {high:g} per day, hours")

trial = [(fit([[1.0] * len(t), *wave(t, F0 + k * 1e-6)], f, e)[2], F0 + k * 1e-6) for k in range(-40, 41)]
least, freq = min(trial)
inside = [q for c, q in trial if c < least + least / (len(t) - 4)]
check("gaia_frequency_per_day", freq, 2e-6, "best frequency, per day")
check("gaia_frequency_error", (max(inside) - min(inside)) / 2, 2e-6, "its error")
check("gaia_period_hours", 24 / freq, 0.0002, "period, hours")
x, s, chi2 = fit([[1.0] * len(t), *wave(t)], f, e)
amplitude = math.hypot(x[1], x[2]) / x[0]
check("gaia_wave_percent", 100 * amplitude, 0.02, "wave, either side of average, %")
check("gaia_wave_error", 100 * s[1] / x[0], 0.01, "its error")
check("gaia_wave_sigma", x[1] / s[1], 0.6, "in sigma")
check("gaia_wave_mag", 1.0857 * amplitude, 0.0003, "the same in magnitudes")
check("chi2_constant", fit([[1.0] * len(t)], f, e)[2], 3, "chi2, constant light")
check("chi2_wave", chi2, 0.6, "chi2, one wave")
two = fit([[1.0] * len(t), *wave(t), *wave(t, 2 * F0)], f, e)
check("gaia_second_wave_percent", 100 * math.hypot(*two[0][3:]), 0.03, "a second wave twice per period, %")
check("gaia_second_wave_error", 100 * two[1][3], 0.03, "its error")

for group, key, what in (("comparison", "gaia_comparison", "stars of the same brightness"), ("neighbour", "gaia_neighbours", "neighbours within about a minute of arc")):
    R = [r for r in table("gaia_comparison.csv") if r["group"] == group]
    A = [(math.hypot(float(r["in_phase_percent"]), float(r["quarter_turn_off_percent"])), float(r["error_in_phase"])) for r in R]
    check(f"{key}_stars", len(R), 0, what)
    check(f"{key}_median_percent", quantile([a for a, _ in A], 0.5), 0.02, "their median wave at 21.03 hours, %")
    check(f"{key}_largest_sigma", max(a / b for a, b in A), 0.1, "the most significant, sigma")

# ---- TESS ----
# The slow trend (cubic spline, one knot per 1.5 days, and the sky level, before and after the mid-sector gap) was removed from
# the light, so it is removed from the trial waves too. Errors are the scatter of the same fit at 200 other periods.
print("TESS")


def trend(rows):
    """orthonormal columns that span the trend of one sector"""
    t = [float(r["bjd_tdb_minus_2400000.5"]) for r in rows]
    sky = [float(r["sky_e_per_s"]) for r in rows]
    columns = []
    for part in "12":
        i = [k for k, r in enumerate(rows) if r["part"] == part]
        t0, span, level = t[i[0]], t[i[-1]] - t[i[0]], sum(sky[k] for k in i) / len(i)
        knots = max(4, int(span / 1.5))
        shapes = [lambda u, p=p: u ** p for p in range(4)]
        shapes += [lambda u, k=k / (knots - 1): max(0.0, u - k) ** 3 for k in range(1, knots - 1)]
        for g in shapes:
            c = [0.0] * len(t)
            for k in i:
                c[k] = g((t[k] - t0) / span)
            columns.append(c)
        c = [0.0] * len(t)
        for k in i:
            c[k] = sky[k] - level
        columns.append(c)
    basis = []
    for c in columns:
        start = math.sqrt(sum(a * a for a in c))
        for _ in range(2):
            for b in basis:
                d = sum(p * q for p, q in zip(b, c))
                c = [p - d * q for p, q in zip(c, b)]
        size = math.sqrt(sum(a * a for a in c))
        if size > 1e-9 * start:
            basis.append([a / size for a in c])
    return basis


def tess_wave(D, f):
    """in-phase and quarter-turn-off part of the wave at frequency f, electrons per second"""
    H = []
    for c in wave(D["t"], f):
        for b in D["basis"]:
            d = sum(p * q for p, q in zip(b, c))
            c = [p - d * q for p, q in zip(c, b)]
        H.append(c)
    (a, b), (p, q) = H, [sum(u * v for u, v in zip(c, D["y"])) for c in H]
    aa, bb, ab = sum(u * u for u in a), sum(u * u for u in b), sum(u * v for u, v in zip(a, b))
    det = aa * bb - ab * ab
    return (bb * p - ab * q) / det, (aa * q - ab * p) / det


def rms(v):
    return math.sqrt(sum(a * a for a in v) / len(v))


false = [float(r["frequency_per_day"]) for r in table("tess_false_periods.csv")]
sectors = {}
for r in table("tess_points.csv"):
    sectors.setdefault(r["sector"], []).append(r)
A, W = {}, {}
for k, rows in sectors.items():
    D = dict(t=[float(r["bjd_tdb_minus_2400000.5"]) for r in rows], y=[float(r["flux_e_per_s"]) for r in rows], basis=trend(rows))
    A[k] = [tess_wave(D, q) for q in [F0] + false]
    error = rms([v for pair in A[k][1:] for v in pair])
    W[k] = 1 / error ** 2
    check(f"tess_sector_{k}_percent", 100 * A[k][0][0] / TESS_FLUX, 0.06, f"sector {k}, in phase with Gaia (+- {100 * error / TESS_FLUX:.1f}), %")
M = [[sum(W[k] * A[k][j][i] for k in A) / sum(W.values()) for i in (0, 1)] for j in range(len(false) + 1)]
error = rms([v for pair in M[1:] for v in pair])
size = math.hypot(*M[0])
check("tess_wave_percent", 100 * M[0][0] / TESS_FLUX, 0.06, "four sectors, in phase with Gaia, %")
check("tess_wave_error", 100 * error / TESS_FLUX, 0.06, "its error")
check("tess_wave_sigma", M[0][0] / error, 0.1, "in sigma")
check("tess_quarter_turn_off_percent", 100 * M[0][1] / TESS_FLUX, 0.06, "a quarter turn off, %")
check("tess_other_periods_as_strong", sum(math.hypot(*m) >= size for m in M[1:]), 0, f"of {len(false)} other periods, as strong")
hours = 24 / F0 / (2 * math.pi)
check("tess_early_hours", -math.atan2(M[0][1], M[0][0]) * hours, 0.06, "TESS brightest before the Gaia prediction, hours")
check("tess_early_error", error / size * hours, 0.06, "its error")
ratio = M[0][0] / TESS_FLUX / amplitude
check("tess_over_gaia", ratio, 0.02, f"TESS wave over Gaia wave (+- {ratio * math.hypot(error / M[0][0], s[1] / x[1]):.2f})")

R = table("tess_sectors.csv")
w = [float(r["error_percent"]) ** -2 for r in R]
check("tess_second_method_percent", sum(a * float(r["in_phase_percent"]) for a, r in zip(w, R)) / sum(w), 0.06, "second method, from its sector table, %")

R = table("tess_places.csv")
star, other = [r for r in R if r["place"] == "star"][0], [r for r in R if r["place"] == "other"]
check("places", len(other), 0, "other places in the TESS pictures")
for column, key, what in (("power_at_gaia_frequency", "places_as_strong_at_gaia_frequency", "as strong within 0.02 per day of Gaia's frequency"),
                          ("highest_power_0.4_to_6", "places_with_a_higher_peak_0.4_to_6", "with a peak as high anywhere from 0.4 to 6 per day"),
                          ("highest_power_0.6_to_6", "places_with_a_higher_peak_0.6_to_6", "the same from 0.6 to 6 per day"),
                          ("highest_power_0.8_to_3", "places_with_a_higher_peak_0.8_to_3", "the same from 0.8 to 3 per day")):
    check(key, sum(float(r[column]) >= float(star[column]) for r in other), 0, what)
check("tess_highest_peak_per_day", float(star["its_frequency_per_day"]), 0.0005, "highest TESS peak at the star, per day")

# ---- Catalogue points from the ground, at Gaia's period and phase ----
print("GROUND")
for survey, key in (("Dark Energy Camera", "decam"), ("SkyMapper", "skymapper")):
    R = [r for r in table("ground_points.csv") if r["survey"] == survey]
    t, v, e, b = [float(r["bjd_tdb_minus_2400000.5"]) for r in R], [float(r["value"]) for r in R], [float(r["error"]) for r in R], [r["filter"] for r in R]
    if key == "decam":                                       # magnitudes: to light relative to the mean of each filter
        e = [math.hypot(a, 0.02) for a in e]
        for name in set(b):
            i = [k for k, a in enumerate(b) if a == name]
            m = sum(v[k] / e[k] ** 2 for k in i) / sum(1 / e[k] ** 2 for k in i)
            for k in i:
                v[k] = 10 ** (-0.4 * (v[k] - m))
        e = [0.921 * a for a in e]
    names = sorted(set(b))
    x, s, _ = fit([[float(a == n) for a in b] for n in names] + list(wave(t)), v, e)
    check(f"{key}_points", len(R), 0, f"{survey}, points")
    check(f"{key}_percent", 100 * x[-2], 0.06, "wave in phase with Gaia, %")
    check(f"{key}_error", 100 * s[-2], 0.06, "its error")

# ---- What the period means ----
print("MEANING")
period = 24 / F0
check("own_frame_hours", period / (1 + 1090 / C), 0.006, "period in the star's own frame, receding at 1,090 km/s, hours")
for model, spin in (("0.35", 0.11), ("0.40", 0.075), ("0.45", 0.056)):       # hours, arXiv 2508.12529, Table 1
    check(f"slower_than_model_{model}", period / spin, 1, f"times longer than the {model} solar-mass model of arXiv 2508.12529")
for radius in ("0.010", "0.017"):                                            # solar radii, arXiv 2311.13388 and 2306.03914
    check(f"surface_speed_radius_{radius}", 2 * math.pi * float(radius) * RSUN / (period * 3600), 0.006, f"surface speed for {radius} solar radii, km/s")

print("\nAll quoted numbers agree." if not bad else f"\n{bad} numbers differ.")
sys.exit(bool(bad))
