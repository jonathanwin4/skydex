#!/usr/bin/env python3
"""Recomputes the quoted numbers for V542 Lyrae from the tables in this folder (standard library only, a few seconds)."""
import csv, math, os, sys

HERE = os.path.dirname(os.path.abspath(__file__))


def rows(name):
    with open(os.path.join(HERE, name), newline="") as f:
        return list(csv.DictReader(f))


def solve(a, b):
    """Solve a small linear system; return the solution and the inverse matrix."""
    n = len(b)
    m = [list(map(float, a[i])) + [float(b[i])] + [1.0 if i == j else 0.0 for j in range(n)] for i in range(n)]
    for i in range(n):
        k = max(range(i, n), key=lambda r: abs(m[r][i]))
        m[i], m[k] = m[k], m[i]
        d = m[i][i]
        m[i] = [x / d for x in m[i]]
        for r in range(n):
            if r != i:
                q = m[r][i]
                m[r] = [x - q * y for x, y in zip(m[r], m[i])]
    return [r[n] for r in m], [r[n + 1:] for r in m]


def fit(columns, y, s):
    """Weighted linear least squares: values, errors, chi-square."""
    n = len(columns)
    a = [[sum(u * v / e**2 for u, v, e in zip(columns[i], columns[j], s)) for j in range(n)] for i in range(n)]
    b = [sum(u * v / e**2 for u, v, e in zip(columns[i], y, s)) for i in range(n)]
    c, inv = solve(a, b)
    chi = sum(((v - sum(c[i] * columns[i][k] for i in range(n))) / s[k]) ** 2 for k, v in enumerate(y))
    return c, [math.sqrt(inv[i][i]) for i in range(n)], chi


bad = []


def check(label, value, expected, tolerance):
    ok = abs(value - expected) <= tolerance
    print(("ok   " if ok else "FAIL ") + f"{label}: {value:.4f} (quoted {expected})")
    if not ok:
        bad.append(label)


print("Hipparcos, 1990 to 1993")
h = [r for r in rows("hipparcos.csv") if r["orbit_phase"]]
err = [math.hypot(float(r["error"]), 0.005) for r in h]  # 0.005 mag added for the star's own flicker
mag = [float(r["hp_mag"]) - float(r["orbit_wave_tess"]) for r in h]
one = [1.0] * len(h)
c, e, chi = fit([[float(r["main_shape"]) for r in h], [float(r["second_shape"]) for r in h], one], mag, err)
check("main eclipse, mag", c[0], 0.083, 0.001)
check("its error in this one fit", e[0], 0.003, 0.0006)
check("second eclipse, mag", c[1], 0.000, 0.001)
check("its error in this one fit", e[1], 0.006, 0.001)
print("     the entry quotes 0.005 and 0.008 mag: these include other ways to remove the star's slow waves (see README)")
print(f"     points in the deeper half of the main eclipse: {sum(float(r['main_shape']) > .5 for r in h)}, of the second: {sum(float(r['second_shape']) > .5 for r in h)}")
for label, key, quoted in (("eclipses predicted from TESS alone", "predicted_from_tess", 100), ("eclipses unchanged since then", "if_unchanged_since_2022", None)):
    y = [m - float(r[key]) for m, r in zip(mag, h)]
    _, _, chi = fit([one], y, err)
    print(f"     {label}: chi-square {chi:.0f} for {len(h)} points")
    if key == "predicted_from_tess":
        good = chi
    else:
        poor = chi
if not (good < len(h) and poor > 2 * len(h)):
    bad.append("chi-square comparison")

print("TESS, 2019 to 2024")
t = rows("tess_eclipses.csv")
quoted = {r["year"]: r for r in rows("depths.csv") if r["telescope"] == "TESS"}
groups = {"2019.6": ["14"], "2020.5": ["26"], "2021.6": ["40", "41"], "2022.5": ["53", "54"], "2024.5": ["80", "81"]}
for year, sectors in groups.items():
    for kind in ("main", "second"):
        d = [float(r["depth_mag"]) for r in t if r["sector"] in sectors and r["eclipse"] == kind]
        check(f"{year} {kind} eclipse, mag", sum(d) / len(d), float(quoted[year][kind + "_depth"]), 0.00015)
print(f"     single eclipses measured: {sum(int(r['eclipses_used']) for r in t)}")
print(f"     largest difference between odd and even eclipses of a sector: {max(abs(float(r['depth_odd']) - float(r['depth_even'])) for r in t):.4f} mag")
for kind, minutes in (("main", -2.2), ("second", 3.2)):
    w = {r["sector"]: float(r["width_at_half_depth_h"]) for r in t if r["eclipse"] == kind}
    check(f"{kind} eclipse, change of length 2019 to 2024, minutes", 60 * ((w["80"] + w["81"]) / 2 - w["14"]), minutes, 0.3)

print("Turning orbit (model table)")
m = rows("turning_orbit_model.csv")
f = lambda r, k: float(r[k])
cross = next(b for a, b in zip(m, m[1:]) if f(a, "main_depth") > f(a, "second_depth") and f(b, "main_depth") <= f(b, "second_depth"))
check("year of equal eclipses", f(cross, "year"), 2036, 2)
check("year of the deepest main eclipse", f(max(m, key=lambda r: f(r, "main_depth")), "year"), 1970, 3)
check("main eclipse below 0.01 mag from", f(next(r for r in m if f(r, "main_depth") < 0.01), "year"), 2058, 2)
angle = {int(r["year"]): f(r, "axis_angle_deg") for r in m}
check("turn of the long axis, degrees a year", (angle[2020] - angle[1990]) / 30, 1.7, 0.05)
print("ALL CHECKS PASSED" if not bad else "FAILED: " + ", ".join(bad))
sys.exit(1 if bad else 0)
