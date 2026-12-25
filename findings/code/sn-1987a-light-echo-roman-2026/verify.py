#!/usr/bin/env python3
"""Recomputes the numbers quoted in the entry from the tables in this folder (standard library only)."""
import csv, math
from datetime import date
from pathlib import Path

D = Path(__file__).resolve().parent
rows = lambda n: list(csv.DictReader(open(D / n, encoding="utf-8")))
bad = []


def check(label, value, low, high):
    ok = low <= value <= high
    print(f"{'ok  ' if ok else 'FAIL'} {label}: {value:.4g} (quoted range {low:g} to {high:g})")
    if not ok:
        bad.append(label)


LY = 49590 / 0.306601 / 206264.806                 # light-years per arcsec at 49.59 kpc
PEAK = date(1987, 2, 23).toordinal() + 86          # day of greatest brightness
age = lambda d: (date.fromisoformat(d).toordinal() - PEAK) / 365.25
depth = lambda r, d: ((r * LY) ** 2 - age(d) ** 2) / (2 * age(d))              # light-years in front of the supernova
flat = lambda z, d: math.sqrt(2 * z * age(d) + age(d) ** 2) / LY               # radius of the ring on a flat sheet


def offset(ra, dec, ra0, dec0):
    a, d, a0, d0 = map(math.radians, (ra, dec, ra0, dec0))
    c = math.sin(d0) * math.sin(d) + math.cos(d0) * math.cos(d) * math.cos(a - a0)
    e = math.degrees(math.cos(d) * math.sin(a - a0) / c) * 3600
    n = math.degrees((math.cos(d0) * math.sin(d) - math.sin(d0) * math.cos(d) * math.cos(a - a0)) / c) * 3600
    return e, n


# 1. Scale and detour
check("light-years per arcsec", LY, 0.783, 0.785)
check("extra path in December 2026, light-years", age("2026-12-15"), 39.5, 39.7)

# 2. Place of the bright patch
P = {r["object"]: (float(r["ra_deg"]), float(r["dec_deg"])) for r in rows("positions.csv")}
sn = P["SN 1987A"]
for k in ("bright patch, first measurement", "bright patch, second measurement"):
    e, n = offset(*P[k], *sn)
    check(k + ", arcsec from the supernova", math.hypot(e, n), 265.5, 267.5)
    check(k + ", position angle", math.degrees(math.atan2(e, n)), 93.5, 94.3)
e, n = offset(*P["AT 2019xis"], *sn)
xis = math.hypot(e, n)
check("AT 2019xis, arcsec from the supernova", xis, 242.5, 243.5)
check("AT 2019xis, position angle", math.degrees(math.atan2(e, n)), 93.0, 93.6)

# 3. Radii: mean of two measurements, speeds, depth of the dust
R = {}
for r in rows("radii.csv"):
    a, b = float(r["radius_1_arcsec"]), float(r["radius_2_arcsec"])
    check(f"{r['arc']} {r['date']}, difference of the two measurements", abs(a - b), 0, 1.2)
    R[r["profile"], r["telescope"]] = ((a + b) / 2, r["date"])
quoted = {("patch_2001", "Hubble"): 157, ("patch_2021", "Hubble"): 247, ("patch_2021", "Roman"): 266, ("inner_2021", "Hubble"): 258,
          ("inner_2021", "Roman"): 278, ("outer_east", "Hubble"): 314, ("outer_east", "Roman"): 383, ("outer_west", "Hubble"): 297,
          ("outer_west", "Roman"): 386}
for k, q in quoted.items():
    check(f"radius {k[0]} {k[1]}", R[k][0], q - 0.5, q + 0.5)
for label, a, b, speed, light in (
        ("towards the patch, 2001 to 2021", ("patch_2001", "Hubble"), ("patch_2021", "Hubble"), 4.5, 3.6),
        ("towards the patch, 2021 to 2026", ("patch_2021", "Hubble"), ("patch_2021", "Roman"), 3.2, 2.5),
        ("towards the patch, 2001 to 2026", ("patch_2001", "Hubble"), ("patch_2021", "Roman"), 4.2, 3.3),
        ("inner ring, farther south", ("inner_2021", "Hubble"), ("inner_2021", "Roman"), 3.5, 2.7),
        ("outer ring, east", ("outer_east", "Hubble"), ("outer_east", "Roman"), 5.6, 4.4),
        ("outer ring, west", ("outer_west", "Hubble"), ("outer_west", "Roman"), 5.3, 4.1)):
    v = (R[b][0] - R[a][0]) / (age(R[b][1]) - age(R[a][1]))
    check(label + ", arcsec a year", v, speed - 0.05, speed + 0.05)
    check(label + ", times the speed of light", v * LY, light - 0.06, light + 0.06)
for k, lo, hi in ((("patch_2001", "Hubble"), 530, 550), (("patch_2021", "Hubble"), 530, 550), (("patch_2021", "Roman"), 530, 550),
                  (("inner_2021", "Hubble"), 575, 595), (("inner_2021", "Roman"), 575, 595), (("outer_east", "Hubble"), 1090, 1190),
                  (("outer_east", "Roman"), 1090, 1190), (("outer_west", "Hubble"), 1090, 1190), (("outer_west", "Roman"), 1090, 1190)):
    check(f"dust depth {k[0]} {k[1]}, light-years", depth(*R[k]), lo, hi)
for r in rows("radii.csv"):
    check(f"{r['arc']} {r['telescope']} {r['date']}, signal to noise", float(r["radius_2_signal_to_noise"]), 4, 13.4)
check("dust depth AT 2019xis, light-years", depth(xis, "2019-10-15"), 535, 550)
for d, q in (("2001-02-15", 156), ("2019-10-15", 242), ("2021-01-07", 247), ("2026-12-15", 268)):
    check(f"flat sheet at 540 light-years, radius on {d}", flat(540, d), q - 0.5, q + 0.5)

v = (flat(540, "2026-12-15") - flat(540, "2021-01-07")) / (age("2026-12-15") - age("2021-01-07"))
check("flat sheet at 540 light-years, arcsec a year from 2021 to 2026", v, 3.55, 3.7)
k = {r["image"]: float(r["knot_minus_surroundings_MJy_sr"]) for r in rows("knot_2021.csv")}
others = (k["Hubble F606W 2014-08-16"] + k["Roman F062 2026-12-15"]) / 2
check("knot of 2021 over the same spot in 2014 and 2026", k["Hubble F625W 2021-01-07"] / others, 6.5, 8.5)
check("knot of 2021, excess over the scatter at random places", (k["Hubble F625W 2021-01-07"] - others) / k["scatter at 56 random places, 2021 minus mean of 2014 and 2026"], 10, 13)

# 4. The same radii again, read off the shipped profiles (centre of light around the peak or trough)
prof = {}
for r in rows("profiles.csv"):
    prof.setdefault(r["profile"], []).append((float(r["radius_arcsec"]), float(r["roman_minus_hubble_MJy_sr"])))
for (k, tel), q in quoted.items():
    s = 1 if tel == "Roman" else -1
    near = [(x, s * y) for x, y in prof[k] if abs(x - q) < 6]
    top = max(y for _, y in near)
    use = [(x, y - 0.3 * top) for x, y in near if y > 0.3 * top]
    check(f"profile {k} {tel}, centre", sum(x * y for x, y in use) / sum(y for _, y in use), q - 2, q + 2)

# 5. The patch: brightness on three dates, and in nine single exposures
b = {r["image"]: float(r["patch_minus_surroundings_MJy_sr"]) for r in rows("patch_brightness.csv")}
check("patch 2014", b["Hubble F606W 2014-08-16"], 0.20, 0.23)
check("patch 2021", b["Hubble F625W 2021-01-07"], 0.19, 0.22)
check("patch 2026", b["Roman F062 2026-12-15"], 0.68, 0.72)
check("patch 2026 over 2014", b["Roman F062 2026-12-15"] / b["Hubble F606W 2014-08-16"], 3.0, 3.6)
check("patch 1.58 microns over 0.62", b["Roman F158 2026-12-16"] / b["Roman F062 2026-12-15"], 0.45, 0.55)
check("patch 2.13 microns over 0.62", b["Roman F213 2026-12-16"] / b["Roman F062 2026-12-15"], 0.30, 0.37)
X = rows("single_exposures.csv")
check("single exposures", len(X), 9, 9)
check("detectors", len({r["detector"] for r in X}), 2, 2)
for f in ("F062", "F158", "F213"):
    v = [float(r["patch_minus_surroundings_MJy_sr"]) for r in X if r["filter"] == f]
    check(f"{f}, largest minus smallest exposure in percent", 100 * (max(v) - min(v)) / (sum(v) / len(v)), 0, 6)
s = {float(r["threshold_MJy_sr"]): r for r in rows("patch_shape.csv")}[0.3]
check("patch height, arcsec", float(s["north_south_arcsec"]), 7.5, 8.5)
check("patch mean width, arcsec", float(s["area_arcsec2"]) / float(s["north_south_arcsec"]), 2.3, 3.3)

print("ALL OK" if not bad else f"{len(bad)} FAILED: {bad}")
raise SystemExit(bool(bad))
