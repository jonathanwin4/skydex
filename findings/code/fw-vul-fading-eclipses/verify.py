#!/usr/bin/env python3
"""Recomputes the numbers quoted for FW Vul from the tables in this folder. Standard library, about ten seconds.

  python3 findings/code/fw-vul-fading-eclipses/verify.py

No star model is used. An eclipse is a smooth dip, depth x (1 - (h/H)^2)^1.3, with h the hours from its middle and 2H its
full length. Every survey is fitted by itself; shared are the period, the eclipse times and, outside TESS, the length."""
import csv
import math
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
HALF = 2.32                                     # hours, half the length of the dip, from TESS
bad = 0


def table(name):
    return list(csv.DictReader(open(HERE / name, encoding="utf-8")))


def check(what, value, low, high, digits=1):
    global bad
    ok = low <= value <= high
    bad += not ok
    print(f"  {'ok  ' if ok else 'FAIL'} {what}: {value:.{digits}f}")


def median(v):
    v = sorted(v)
    return (v[(len(v) - 1) // 2] + v[len(v) // 2]) / 2


def dip(h, half):
    return max(1 - (h / half) ** 2, 0) ** 1.3


def percent(mag):
    return 100 * (1 - 10 ** (-0.4 * mag))


def depth(points, half=HALF):
    """points: (hours, dimming in mag). Depth, error, points well inside the dip. Outlying points count less."""
    d = [dip(h, half) for h, _ in points]
    out = [y for (h, y) in points if abs(h) >= half]
    mid = median(out)
    sd = 1.4826 * median([abs(y - mid) for y in out])
    w = [1.0] * len(points)
    for _ in range(30):
        s, sx, sxx = sum(w), sum(a * b for a, b in zip(w, d)), sum(a * b * b for a, b in zip(w, d))
        sy, sxy = sum(a * y for a, (_, y) in zip(w, points)), sum(a * b * y for a, b, (_, y) in zip(w, d, points))
        det = s * sxx - sx * sx
        slope, level = (s * sxy - sx * sy) / det, (sxx * sy - sx * sxy) / det
        r = [(y - level - slope * b) / sd for (_, y), b in zip(points, d)]
        w = [1 / (1 + (x / 3) ** 2) for x in r]
    near = [min(abs(x), 6) for x, b in zip(r, d) if b > 0.05]
    worse = max(1, math.sqrt(sum(x * x for x in near) / len(near)))
    return slope, sd * math.sqrt(s / det) * worse, sum(b > 0.3 for b in d)


def line(x, y, e):
    """Slope of a straight line, its error (widened if the points scatter more than their errors), chi-square of line and constant."""
    w = [1 / s ** 2 for s in e]
    xm, ym = (sum(a * b for a, b in zip(w, v)) / sum(w) for v in (x, y))
    sxx = sum(a * (b - xm) ** 2 for a, b in zip(w, x))
    b = sum(a * (u - xm) * (v - ym) for a, u, v in zip(w, x, y)) / sxx
    c1 = sum(a * (v - ym - b * (u - xm)) ** 2 for a, u, v in zip(w, x, y))
    return b, math.sqrt(max(1, c1 / max(len(x) - 2, 1)) / sxx), c1, sum(a * (v - ym) ** 2 for a, v in zip(w, y))


P = [(p["survey"], p["band"], float(p["year"]), p["eclipse"], float(p["hours_from_mid_eclipse"]), float(p["dimming_mag"]))
     for p in table("eclipse_points.csv")]
rows, got = [], {}


def measure(survey, low, high, band=None):
    res = []
    for ecl in ("main", "second"):
        v = [(h, m) for s, b, y, e, h, m in P if s == survey and low <= y < high and e == ecl and (band is None or b == band)]
        n = sum(dip(h, HALF) > 0.3 for h, _ in v)
        res.append(depth(v) if n >= 2 and len(v) - n > 4 else None)
    a, b = res
    name = f"{low}" if high - low == 1 else f"{low}-{high - 1}"
    cell = lambda r: (f"{r[0]:.3f}", f"{r[1]:.3f}", f"{percent(r[0]):.1f}", f"{92.1 * 10 ** (-0.4 * r[0]) * r[1]:.1f}", r[2]) if r else ("",) * 5
    rows.append([survey, band or "", name, *cell(a), *cell(b)])
    print(f"  {survey} {band or ''} {name}: main " + (f"{a[0]:.3f} +- {a[1]:.3f} mag = {percent(a[0]):.1f} % ({a[2]} points)" if a else "not covered")
          + "; second " + (f"{b[0]:.3f} +- {b[1]:.3f} mag = {percent(b[0]):.1f} % ({b[2]})" if b else "not covered"))
    got[survey, band, low, high] = res
    return res


print("1. ASAS-SN and ZTF by themselves, year by year")
for survey, band, years, lo, hi in (("ASAS-SN", "V", [(y, y + 1) for y in range(2015, 2018)], -0.02, 0.02),
                                    ("ASAS-SN", "g", [(y, y + 1) for y in range(2018, 2027)], -0.0115, -0.0075),
                                    ("ZTF", "g", [(2018, 2020), (2020, 2022), (2022, 2024), (2024, 2026)], -0.0115, -0.0045)):
    r = [(a, *measure(survey, a, b, band)) for a, b in years]
    for i, ecl in ((1, "main"), (2, "second")):
        u = [(x[0], x[i][0], x[i][1]) for x in r if x[i]]
        if len(u) < 3:
            continue
        b, e, c1, c0 = line(*zip(*u))
        text = f"{survey} {band}, {ecl} eclipse, change in mag per year, error {e:.4f}; an unchanging depth is worse by chi-square {c0 - c1:.0f}"
        check(text, b, lo, hi, 4) if ecl == "main" else print(f"       {text}: {b:.4f}")
early, late = measure("ASAS-SN", 2018, 2020, "g"), measure("ASAS-SN", 2025, 2027, "g")
check("ASAS-SN 2018-2019, % of the light", percent(early[0][0]), 13.0, 15.0)
check("ASAS-SN 2025-2026, % of the light", percent(late[0][0]), 8.0, 10.6)
check("  second eclipse 2018-2019", percent(early[1][0]), 5.8, 7.6)
check("  second eclipse 2025-2026", percent(late[1][0]), 2.5, 5.5)

u = [(y, *got["ASAS-SN", "g", y, y + 1][0][:2]) for y in range(2018, 2026) if got["ASAS-SN", "g", y, y + 1][0]]
b, e, c1, c0 = line(*zip(*u))
check(f"ASAS-SN g without 2026, main eclipse, change in mag per year, error {e:.4f}", b, -0.0105, -0.0045, 4)

measure("ASAS-SN", 2015, 2018, "V")
early, late = got["ZTF", "g", 2018, 2020], measure("ZTF", 2022, 2026, "g")
check("ZTF 2018-2019, % of the light", percent(early[0][0]), 14.0, 16.5)
check("ZTF 2022-2025, % of the light", percent(late[0][0]), 10.8, 12.6)

print("2. The same dip fitted to comparison stars on the clock of FW Vul")
for survey in ("ASAS-SN", "ZTF"):
    c = [r for r in table("comparison_stars.csv") if r["used"] == "yes" and r["survey"] == survey]
    check(f"{survey}, {len(c)} stars, most negative change per year", min(float(r["change_mag_per_year"]) for r in c), -0.005, 0.0, 4)
    check("  most positive", max(float(r["change_mag_per_year"]) for r in c), 0.0, 0.0085, 4)

print("3. TESS by itself: depth and length free in every sector")
T = table("tess_light_curves.csv")
tess = {}
for sector, year, exposure in (("14", 2019.58, 0.5), ("41", 2021.60, 1 / 6), ("54", 2022.56, 1 / 6)):
    tess_row = {}
    for ecl in ("main", "second"):
        for star in ("fw_vul", "comparison_1", "comparison_2"):
            groups = {}
            for p in T:
                if p["sector"] == sector and p["eclipse"] == ecl:
                    groups.setdefault(p["eclipse_number"], []).append((float(p["hours_from_mid_eclipse"]), float(p[star])))
            pts, sets = [], []
            for g in groups.values():
                side = [q for q in g if abs(q[0]) > 3.2]
                if sum(h < 0 for h, _ in side) < 5 or sum(h > 0 for h, _ in side) < 5 or sum(abs(h) < 1.5 for h, _ in g) < 4:
                    continue
                m = median([f for _, f in side])
                side = [q for q in side if abs(q[1] / m - 1) < 0.02]
                hm, fm = sum(h for h, _ in side) / len(side), sum(f for _, f in side) / len(side)
                k = sum((h - hm) * (f - fm) for h, f in side) / sum((h - hm) ** 2 for h, _ in side)
                sets.append([(h, 1 - f / (fm + k * (h - hm))) for h, f in g if abs(h) < 6])

            def best(use, free=True):
                # bins of 0.1 hour, then a grid in half-length and centre
                bins = {}
                for g in use:
                    for h, y in g:
                        bins.setdefault(round(h * 10), []).append(y)
                b = [(k / 10, median(v), len(v)) for k, v in bins.items()]
                top = None
                for half in ([x / 100 for x in range(215, 256, 1)] if free else [HALF]):
                    for mid in ([x / 100 for x in range(-6, 7, 1)] if free else [0]):
                        d = [sum(dip(h - mid + o * exposure, half) for o in (-0.4, -0.2, 0, 0.2, 0.4)) / 5 for h, _, _ in b]
                        a = sum(n * x * y for x, (_, y, n) in zip(d, b)) / sum(n * x * x for x, (_, y, n) in zip(d, b))
                        chi = sum(n * min(abs(y - a * x), 0.006) ** 2 for x, (_, y, n) in zip(d, b))
                        if top is None or chi < top[0]:
                            top = (chi, 100 * a, 2 * half, 60 * mid)
                return top[1:]
            full = best(sets, star == "fw_vul")
            if star != "fw_vul":
                print(f"       sector {sector}, {ecl}, {star}: {full[0]:+.2f} %")
                continue
            jack = [best(sets[:i] + sets[i + 1:]) for i in range(len(sets))]
            n = len(sets)
            err = [math.sqrt((n - 1) / n * sum((j[k] - sum(q[k] for q in jack) / n) ** 2 for j in jack)) for k in range(3)]
            tess[sector, ecl] = full
            tess_row[ecl] = [f"{full[0]:.2f}", f"{err[0]:.2f}", n]
            print(f"  sector {sector} ({year}), {ecl}, {n} eclipses: {full[0]:.2f} +- {err[0]:.2f} %, length {full[1]:.2f} +- {err[1]:.2f} h, middle {full[2]:+.1f} min")
    rows.append(["TESS", "sector " + sector, f"{year}", "", "", *tess_row["main"], "", "", *tess_row["second"]])
check("main eclipse, 2021/22 against 2019, change in % of its depth", 100 * ((tess["41", "main"][0] + tess["54", "main"][0]) / 2 / tess["14", "main"][0] - 1), -14, -8)
check("second eclipse, the same", 100 * ((tess["41", "second"][0] + tess["54", "second"][0]) / 2 / tess["14", "second"][0] - 1), -14, -8)
check("main eclipse, length 2019 in hours", tess["14", "main"][1], 4.62, 4.80, 2)
check("main eclipse, length 2022 in hours", tess["54", "main"][1], 4.50, 4.66, 2)

e = (58689.7306 + 2400000.5 - 2434706.18) / 4.526148
check("the catalogue's eclipse of 1953 and its period (4.526148 d) predict TESS's eclipse of July 2019, off by minutes", (e - round(e)) * 4.526148 * 1440, -20, 20)

print("4. Older data, same dip")
for a, b in ((1930, 1940), (1940, 1955), (1970, 1992)):
    measure("Harvard plates", a, b)
h = measure("APPLAUSE plates", 1948, 1966)
check("Hamburg plates 1948-1965, main, % of the light", percent(h[0][0]), 41, 48)
check("  second, % of the light", percent(h[1][0]), 13, 21)
check("Harvard plates 1970-1991, main, % of the light", percent(got["Harvard plates", None, 1970, 1992][0][0]), 38, 53)
measure("ASAS-3", 2003, 2008)
for a, b in ((2014, 2017), (2017, 2020), (2020, 2022), (2022, 2025)):
    measure("WISE", a, b)

print("5. Colour: one eclipse seen by Gaia in 2017, within 9 minutes of its middle, and the neighbour 3.8 arcsec away")
g = {b: m for s, b, y, e, h, m in P if s == "Gaia" and e == "main" and abs(h) < 0.2}
print(f"  G {g['G']:.3f}, BP {g['BP']:.3f}, RP {g['RP']:.3f} mag")
check("blue against red depth", percent(g["BP"]) / percent(g["RP"]), 1.0, 1.12, 2)
for band, star, other in (("G", 12.287, 14.592), ("BP", 12.547, 14.994), ("RP", 11.869, 13.864)):
    print(f"  neighbour in {band}: {100 * 10 ** (-0.4 * (other - star)):.0f} % of the light of FW Vul")

with open(HERE / "depth_per_season.csv", "w", newline="", encoding="utf-8") as f:
    w = csv.writer(f)
    w.writerow(["survey", "band", "years", "main_mag", "main_mag_error", "main_percent", "main_percent_error", "main_points",
                "second_mag", "second_mag_error", "second_percent", "second_percent_error", "second_points"])
    w.writerows(rows)
print("wrote depth_per_season.csv (TESS: number of eclipses instead of points)")
print("ALL CHECKS PASS" if not bad else f"{bad} CHECKS FAILED")
sys.exit(1 if bad else 0)
