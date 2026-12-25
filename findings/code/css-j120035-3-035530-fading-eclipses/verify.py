#!/usr/bin/env python3
"""Recomputes the numbers quoted for CSS_J120035.3+035530 from the tables in this folder. Standard library, about a minute.

  python3 findings/code/css-j120035-3-035530-fading-eclipses/verify.py
"""
import csv
import json
import math
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.dont_write_bytecode = True
sys.path.insert(0, str(HERE))
import eclipse_model as M  # noqa: E402

bad = 0


def table(name):
    return list(csv.DictReader(open(HERE / name, encoding="utf-8")))


def check(what, value, low, high, digits=1):
    global bad
    ok = low <= value <= high
    bad += not ok
    print(f"  {'ok  ' if ok else 'FAIL'} {what}: {value:.{digits}f}")


def mean(v):
    return sum(v) / len(v)


def spread(v):
    m = mean(v)
    return math.sqrt(mean([(x - m) ** 2 for x in v]))


def lstsq(cols, y, err):
    """Weighted least squares through the normal equations; returns chi-square, coefficients, their errors."""
    n = len(cols)
    a = [[sum(cols[i][k] * cols[j][k] / err[k] ** 2 for k in range(len(y))) for j in range(n)]
         + [sum(cols[i][k] * y[k] / err[k] ** 2 for k in range(len(y)))] + [float(i == j) for j in range(n)] for i in range(n)]
    for i in range(n):
        p = max(range(i, n), key=lambda r: abs(a[r][i]))
        a[i], a[p] = a[p], a[i]
        a[i] = [v / a[i][i] for v in a[i]]
        for r in range(n):
            if r != i:
                f = a[r][i]
                a[r] = [u - f * v for u, v in zip(a[r], a[i])]
    q = [a[i][n] for i in range(n)]
    chi2 = sum(((y[k] - sum(q[i] * cols[i][k] for i in range(n))) / err[k]) ** 2 for k in range(len(y)))
    return chi2, q, [math.sqrt(a[i][n + 1 + i]) for i in range(n)]


print("1. Light lost at mid-eclipse, survey by survey (percent, 95% range)")
points = table("eclipse_points.csv")
QUOTED = [  # survey, first and last season, lowest and highest accepted value of the median
    ("Catalina", 2006, 2008, 47.5, 49.5), ("Catalina", 2011, 2011, 38.5, 42), ("Catalina", 2013, 2014, 25, 29),
    ("Pan-STARRS", 2010, 2010, 44, 47), ("Pan-STARRS", 2011, 2011, 38, 40.5), ("Pan-STARRS", 2012, 2012, 27, 31),
    ("Gaia", 2014, 2014, 22, 24), ("Gaia", 2015, 2015, 20, 22), ("Gaia", 2019, 2019, 8, 10),
    ("ASAS-SN", 2013, 2014, 23.5, 26.5), ("ASAS-SN", 2015, 2016, 17, 19.5), ("ASAS-SN", 2018, 2019, 8.2, 10.2),
    ("ASAS-SN", 2021, 2023, 0, 4), ("ASAS-SN", 2024, 2026, 0, 3),
    ("ZTF", 2018, 2019, 10, 13), ("ZTF", 2021, 2023, 0, 1.5)]
results = []
for survey, first, last, low, high in QUOTED:
    use = [p for p in points if p["survey"] == survey and first <= int(p["season"]) <= last
           and abs(float(p["hours_from_mid_eclipse"])) < 2.8]
    near = [p for p in use if abs(float(p["hours_from_mid_eclipse"])) < 1]
    med, lo, hi, cost = M.fit_depth([(float(p["hours_from_mid_eclipse"]), p["band"], float(p["relative_brightness"]),
                                      float(p["error"])) for p in use])
    n_ecl = len({p["eclipse_number"] for p in near})
    results.append(dict(survey=survey, first=first, last=last, points_within_1h=len(near), eclipses=n_ecl,
                        light_lost_percent=round(med, 1), low_95=round(lo, 1), high_95=round(hi, 1)))
    check(f"{survey} {first}-{last}, {len(near)} points in {n_ecl} eclipses, range {lo:.1f} to {hi:.1f}, "
          f"worse fit of the old depth by {cost:.0f}", med, low, high)
by = {(r["survey"], r["first"]): r for r in results}
for a, b in ((("Catalina", 2006), ("Catalina", 2013)), (("ASAS-SN", 2013), ("ASAS-SN", 2018)), (("ASAS-SN", 2018), ("ASAS-SN", 2024)),
             (("Gaia", 2014), ("Gaia", 2019)), (("ZTF", 2018), ("ZTF", 2021)), (("Pan-STARRS", 2010), ("Pan-STARRS", 2011))):
    gap = by[a]["low_95"] - by[b]["high_95"]
    check(f"{a[0]}: gap between the 95% ranges of {a[1]} and {b[1]} (positive = shallower without overlap)", gap, 0, 99)

old = [p for p in points if p["survey"] == "Catalina" and int(p["season"]) <= 2008 and abs(float(p["hours_from_mid_eclipse"])) < 1]
after = [p for p in old if float(p["hours_from_mid_eclipse"]) > 0]
print(f"  Catalina 2006-2008: {len(old)} points within an hour, {len(after)} of them after mid-eclipse")
bad += not (len(old) in (16, 17) and len(after) == 1)

print("2. TESS: mean light lost within 0.3 h of mid-eclipse (percent), against the same window at other times")
tess = {s: [(float(r["mjd_tdb_barycentric"]), {k: float(r[k]) for k in ("target", "neighbour_31arcsec", "neighbour_41arcsec")})
            for r in table("tess_light_curves.csv") if r["sector"] == s] for s in ("46", "72")}


def eclipses(rows, star, shift, half):
    """Points around `shift` hours after mid-eclipse, one list per orbit, divided by a straight line through both sides."""
    events = {}
    for t, f in rows:
        u = t - M.mid_eclipse(t) - shift / 24
        n = round(u / M.PERIOD)
        h = (u - n * M.PERIOD) * 24
        if abs(h) < 5:
            events.setdefault(n, []).append((h, f[star]))
    got = []
    for n, v in sorted(events.items()):
        side = [x for x in v if abs(x[0]) > 1.1]
        if sum(abs(h) < half for h, _ in v) < 3 or sum(h < 0 for h, _ in side) < 6 or sum(h > 0 for h, _ in side) < 6:
            continue
        for _ in range(3):
            _, q, _ = lstsq([[1.0] * len(side), [h for h, _ in side]], [f for _, f in side], [1.0] * len(side))
            r = sorted(abs(f - q[0] - q[1] * h) for h, f in side)
            sigma = 1.48 * r[len(r) // 2]
            side = [x for x in side if abs(x[1] - q[0] - q[1] * x[0]) < 4 * sigma]
        got.append([(h, f / (q[0] + q[1] * h), sigma / q[0]) for h, f in v])
    return got


def loss_in_window(rows, star, shift, half=0.3):
    return [100 * (1 - mean([f for h, f, _ in e if abs(h) < half])) for e in eclipses(rows, star, shift, half)]


for s, label, count, low, high, need in (("46", "December 2021", 8, 2.9, 3.4, 15), ("72", "November-December 2023", 6, 0.75, 1.05, 5)):
    dip = loss_in_window(tess[s], "target", 0.0)
    other = [mean(loss_in_window(tess[s], "target", 4 + 1.3 * k)) for k in range(53) if abs(4 + 1.3 * k - 41) >= 3]
    print(f"  {label}: {len(dip)} eclipses, each " + ", ".join(f"{d:.1f}" for d in dip))
    bad += len(dip) != count
    check(f"   mean; scatter in {len(other)} other windows {spread(other):.2f}, largest {max(other):.2f}", mean(dip), low, high, 2)
    check("   mean divided by that scatter", mean(dip) / spread(other), need, 99)
    check("   error of the mean from the eclipses themselves", spread(dip) / math.sqrt(len(dip) - 1), 0, 0.21, 2)
    for star in ("neighbour_31arcsec", "neighbour_41arcsec"):
        there = [mean(loss_in_window(tess[s], star, 4 + 1.3 * k)) for k in range(53) if abs(4 + 1.3 * k - 41) >= 3]
        check(f"   same window, {star}, scatter in other windows {spread(there):.2f}", mean(loss_in_window(tess[s], star, 0.0)), -0.25, 0.2, 2)
    use = [(h, "TESS", f, 1.1 * e) for ev in eclipses(tess[s], "target", 0.0, 0.3) for h, f, e in ev if abs(h) < 2.8]
    med, lo, hi, _ = M.fit_depth(use)
    check(f"   depth at mid-eclipse from the eclipse model, range {lo:.1f} to {hi:.1f}", med, *((2.9, 4.0) if s == "46" else (0.9, 1.5)))
season = {int(r["season"]): r for r in table("depth_per_season.csv")}

print("3. All surveys together, by season")
for y, low, high in ((2007, 47, 50), (2014, 22, 24), (2018, 9, 13), (2019, 6.5, 9.6), (2020, 5, 9)):
    check(str(y), float(season[y]["light_lost_percent"]), low, high)
tilt = lambda y: math.degrees(math.acos(float(season[y]["cos_inclination"])))
check("tilt of the orbit 2014 (deg)", tilt(2014), 85.3, 85.8)
check("tilt of the orbit December 2021 (deg)", tilt(2022), 82.3, 83.0)
check("change per year (deg)", (tilt(2014) - tilt(2022)) / (2021.95 - 2014.2), 0.3, 0.5, 2)

print("4. Velocity of the brighter star")
v = [r for r in table("velocities.csv") if r["source"] == "Gaia DR4"]
use = [r for r in v if r["used"] == "1"]


def orbit(rows):
    a = [2 * math.pi * (float(r["mjd_tdb_barycentric"]) - M.T0) / M.PERIOD for r in rows]
    return lstsq([[1.0] * len(rows), [-math.sin(x) for x in a], [math.cos(x) for x in a]], [float(r["velocity_km_s"]) for r in rows],
                 [math.hypot(float(r["error_km_s"]), 5) for r in rows])


chi2, q, err = orbit(use)
flat, _, _ = lstsq([[1.0] * len(use)], [float(r["velocity_km_s"]) for r in use], [math.hypot(float(r["error_km_s"]), 5) for r in use])
print(f"  {len(use)} of {len(v)} Gaia velocities are valid; chi-square {chi2:.1f}, without an orbit {flat:.0f}")
bad += not (len(use) == 13 and len(v) == 28 and chi2 < 35 and flat > 150)
check(f"half-amplitude (km/s), error {err[1]:.1f}", q[1], 58, 66)
for r in table("velocities.csv"):
    if r["source"] != "Gaia DR4":
        t = float(r["mjd_tdb_barycentric"])
        x = 2 * math.pi * (t - M.mid_eclipse(t)) / M.PERIOD
        print(f"  {r['source']} MJD {t:.1f}: measured {float(r['velocity_km_s']):+.0f}, orbit predicts {q[0] - q[1] * math.sin(x) + q[2] * math.cos(x):+.0f} km/s")

print("5. Wobble in Gaia's positions (model-dependent)")
g = table("gaia_transits.csv")


def wobble_fit(rows, period, jitter):
    x = [float(r["mjd_tcb_barycentric"]) - 57936.375 for r in rows]
    a = [math.radians(float(r["scan_angle_deg"])) for r in rows]
    cols = [[math.sin(p) for p in a], [math.cos(p) for p in a], [t / 365.25 * math.sin(p) for t, p in zip(x, a)],
            [t / 365.25 * math.cos(p) for t, p in zip(x, a)], [float(r["parallax_factor"]) for r in rows]]
    if period:
        w = [2 * math.pi * t / period for t in x]
        cols += [[math.cos(u) * math.sin(p) for u, p in zip(w, a)], [math.cos(u) * math.cos(p) for u, p in zip(w, a)],
                 [math.sin(u) * math.sin(p) for u, p in zip(w, a)], [math.sin(u) * math.cos(p) for u, p in zip(w, a)]]
    return lstsq(cols, [float(r["position_along_scan_mas"]) for r in rows], [math.hypot(float(r["error_mas"]), jitter) for r in rows])


c0, _, _ = wobble_fit(g, None, 0.080)
star = json.load(open(HERE / "third_star.json"))
for p, low, high in ((158.9, 40, 45), (66.0, 35, 40), (36.0, 39, 43)):
    c1, period = min((wobble_fit(g, p * (1 + k / 500), 0.080)[0], p * (1 + k / 500)) for k in range(-10, 11))
    check(f"{len(g)} transits: chi-square falls by, orbit of {period:.1f} d", c0 - c1, low, high)
check(f"largest fall in {star['shuffles']} shuffles", star["largest_chi2_drop_in_shuffles"], 0, 35)
field = {}
for r in table("gaia_transits_field_stars.csv"):
    field.setdefault(r["gaia_dr4_id"], []).append(r)
falls = [wobble_fit(r, None, 0.080)[0] - min(wobble_fit(r, 158.9 * (1 + k / 500), 0.080)[0] for k in range(-10, 11)) for r in field.values()]
check(f"largest fall near 159 d in {len(falls)} field stars", max(falls), 0, 20)
near = field["3893236881430096640"]                         # the neighbour at 31 arcsec, with the extra error that suits it
check("the neighbour at 31 arcsec, slow term of 2,500 d: chi-square falls by",
      wobble_fit(near, None, 0.050)[0] - wobble_fit(near, 2500, 0.050)[0], 23, 28)
for days, m_low, m_high, k_low, k_high in ((159.4, 0.12, 0.21, 3.5, 5), (66.0, 0.24, 0.36, 9, 12), (36.0, 0.5, 0.7, 21, 27)):
    q = wobble_fit(g, days, 0.080)[1]
    b, a, gg, f = q[5:9]
    k, m = (a * a + b * b + f * f + gg * gg) / 2, a * gg - b * f
    size = math.sqrt(k + math.sqrt(max(k * k - m * m, 0)))
    pair, third, years = 0.84 + 0.57, 0.1, days / 365.25      # pair: solar masses, from the brighter star's temperature and velocity
    for _ in range(100):
        third = size / q[4] * (pair + third) ** (2 / 3) / years ** (2 / 3)
    swing = 2 * math.pi * size / q[4] / years * 4.7405 * math.sqrt(1 - (m / size ** 2) ** 2)
    check(f"{days} d: wobble {size:.2f} mas; mass of a dark third star (solar masses)", third, m_low, m_high, 2)
    check("   swing of the pair's average velocity, either way (km/s)", swing, k_low, k_high)
late = star["trial_periods"]["158.9"]["after_using_the_depths"]
check("159 d: share of model samples with eclipses above 10% again before 2036",
      late["share_of_samples_with_eclipses_over_10_percent_before_2036"], 0, 0.05, 3)

json.dump(results, open(HERE / "depth_per_survey.json", "w"), indent=1)
print("ALL CHECKS PASS" if not bad else f"{bad} CHECKS FAILED")
sys.exit(bool(bad))
