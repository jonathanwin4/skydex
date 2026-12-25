#!/usr/bin/env python3
"""Recomputes the numbers quoted for MNIC V69 from the tables in this folder. Standard library, about a minute.

  python3 findings/code/mnic-v69-eclipses-come-and-go/verify.py

An eclipse is a smooth dip, depth x (1 - (h/H)^2)^n, with h the hours from its middle. For ASAS-SN, WISE, Gaia and the plates
the shape is fixed (H = 3.4, n = 2.7: 3.2 hours at half depth, as in TESS) and every survey and season has its own depth.
The plates may also shift the eclipse by up to 1.8 hours. In TESS shape, middle and depth are free in every sector."""
import csv
import math
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
PERIOD, T0 = 3.693602, 58750.1012       # days; middle of a main eclipse, BJD_TDB - 2400000.5
LONG = PERIOD * 24
SECOND = 0.55                           # hours: the second eclipse comes this much later than half-way
bad = 0
rows = []


def table(name):
    return list(csv.DictReader(open(HERE / name, encoding="utf-8")))


def check(what, value, low, high, digits=2):
    global bad
    ok = low <= value <= high
    bad += not ok
    print(f"  {'ok  ' if ok else 'FAIL'} {what}: {value:.{digits}f}")


def mean(v):
    return sum(v) / len(v)


def median(v):
    v = sorted(v)
    return (v[(len(v) - 1) // 2] + v[len(v) // 2]) / 2


def spread(v):
    m = mean(v)
    return math.sqrt(sum((x - m) ** 2 for x in v) / (len(v) - 1))


def dip(h, half=3.4, power=2.7):
    return max(1 - (h / half) ** 2, 0) ** power


def lost(mag):
    """Magnitudes to percent of the light."""
    return 100 * (1 - 10 ** (-0.4 * mag))


def line(x, y, e):
    w = [1 / s ** 2 for s in e]
    xm, ym = (sum(a * b for a, b in zip(w, v)) / sum(w) for v in (x, y))
    sxx = sum(a * (b - xm) ** 2 for a, b in zip(w, x))
    b = sum(a * (u - xm) * (v - ym) for a, u, v in zip(w, x, y)) / sxx
    chi = sum(a * (v - ym - b * (u - xm)) ** 2 for a, u, v in zip(w, x, y))
    return b, math.sqrt(max(1, chi / max(len(x) - 2, 1)) / sxx)


print("1. Depth of the eclipses today, each survey by itself (magnitudes)")
points = table("eclipse_points.csv")


def depth(use):
    """Depth at mid-eclipse with its error. The normal brightness is zero by construction; outliers weigh less.
    Points of one eclipse share errors that the scatter does not show, so 0.03 / sqrt(number of eclipses) is added."""
    v = [(dip(float(p["hours_from_its_middle"])), float(p["magnitudes_fainter_than_normal"]), float(p["error"])) for p in use]
    v = [(d, m, e) for d, m, e in v if d > 0.02]
    near = [p for p in use if dip(float(p["hours_from_its_middle"])) > 0.5]
    if len(near) < 2:
        return None
    w = [1 / e ** 2 for _, _, e in v]
    for _ in range(20):
        q = sum(a * d * m for a, (d, m, _) in zip(w, v)) / sum(a * d * d for a, (d, _, _) in zip(w, v))
        r = [(m - q * d) / e for d, m, e in v]
        w = [1 / e ** 2 / (1 + (x / 3) ** 2) for (_, _, e), x in zip(v, r)]
    scale = math.sqrt(max(1, mean([x * x for x in r if abs(x) < 8])))
    n = len({round((float(p["mjd_barycentric"]) - T0) / PERIOD * 2) for p in near})
    return q, math.hypot(scale / math.sqrt(sum(a * d * d for a, (d, _, _) in zip(w, v))), 0.03 / math.sqrt(n)), len(near), n


GROUPS = {"ASAS-SN": [(f"{y}", y + 0.25, y + 1.25) for y in range(2014, 2027)],
          "WISE": [("2010", 2010, 2011.5), ("2014-2016", 2013.9, 2017.0), ("2017-2019", 2017.0, 2020.0), ("2020-2021", 2020.0, 2022.0),
                   ("2022-2024", 2022.0, 2025.0)],
          "Gaia": [("2015", 2015, 2015.6), ("2018", 2018.0, 2019.0)]}
got = {}
for survey, groups in GROUPS.items():
    for which in ("main", "second"):
        for name, a, b in groups:
            use = [p for p in points if p["survey"] == survey and p["nearest_eclipse"] == which and a <= float(p["year"]) < b]
            r = depth(use)
            if r is None:
                continue
            got[survey, which, name] = r
            when = mean([float(p["year"]) for p in use if dip(float(p["hours_from_its_middle"])) > 0.5])
            rows.append([survey, name, f"{when:.2f}", which, f"{r[0]:.3f}", f"{r[1]:.3f}", f"{lost(r[0]):.1f}", "", r[2], r[3]])
            print(f"  {survey} {name} {which}: {r[0]:.3f} +- {r[1]:.3f} mag = {lost(r[0]):.0f} % of the light ({r[2]} points in {r[3]} eclipses)")
A = lambda y, w="main": got["ASAS-SN", w, str(y)][0]
check("ASAS-SN main eclipse, 2016", A(2016), 0.50, 0.60)
check("ASAS-SN main eclipse, 2026", A(2026), 0.21, 0.29)
for which in ("main", "second"):
    for band, y1, y2 in (("both filters", 2014, 2026), ("V only", 2014, 2018), ("g only", 2018, 2026)):
        s = []
        for y in range(y1, y2 + 1):
            r = depth([p for p in points if p["survey"] == "ASAS-SN" and p["nearest_eclipse"] == which and y + 0.25 <= float(p["year"]) < y + 1.25
                       and (band == "both filters" or p["band"] == band[0])])
            if r:
                s.append((y, r[0], r[1]))
        if len(s) > 2:
            b, e = line(*zip(*s))
            print(f"  ASAS-SN, {which} eclipse, {band}, {s[0][0]} to {s[-1][0]}: change {b:.3f} +- {e:.3f} mag per year ({abs(b) / e:.1f} times its error)")
            if band == "g only":
                check(f"  {which} eclipse fades in the g filter alone, mag per year", b, -0.05, -0.015, 3)
W = lambda n, w="main": got["WISE", w, n]
for which in ("main", "second"):
    a, b = W("2014-2016", which), W("2022-2024", which)
    check(f"WISE alone, {which} eclipse, 2014-2016 minus 2022-2024, in units of its error", (a[0] - b[0]) / math.hypot(a[1], b[1]), 2, 9, 1)

print("2. Photographic plates (magnitudes)")
plates = table("plates.csv")
SHIFTS = [0.3 * k - 1.8 for k in range(13)]


def wrap(h):
    return (h + LONG / 2) % LONG - LONG / 2


def fit_plates(hours, mags, noise):
    """Best common shift of both eclipses, their depths, and the number of plates near the main eclipse."""
    best = None
    for s in SHIFTS:
        gain, d, n = 0.0, [], []
        for k, offset in enumerate((0.0, LONG / 2 + SECOND)):
            v = [(dip(x), m) for x, m in ((wrap(h - offset - s), m) for h, m in zip(hours, mags)) if abs(x) < 3.4]
            n.append(sum(a > 0.4 for a, _ in v))
            if sum(a for a, _ in v) < (0.8 if k == 0 else 0.3):
                d.append(None)
                continue
            w = [1.0] * len(v)
            for _ in range(6):
                q = sum(c * a * m for c, (a, m) in zip(w, v)) / sum(c * a * a for c, (a, m) in zip(w, v))
                w = [1 / (1 + ((m - q * a) / (2.2 * noise)) ** 2) for a, m in v]
            d.append(q)
            gain += sum(math.log1p((m / (2.2 * noise)) ** 2) - math.log1p(((m - q * a) / (2.2 * noise)) ** 2) for a, m in v)
        if d[0] is not None and (best is None or gain > best[0]):
            best = (gain, s, d[0], d[1], n[0], n[1])
    return best


ERAS = (("1925-1931", "Harvard", 1925, 1932), ("1932-1939", "Harvard", 1932, 1940), ("1940-1954", "Harvard", 1940, 1955),
        ("1940-1946", "Harvard", 1940, 1947), ("1947-1954", "Harvard", 1947, 1955),
        ("1955-1965", "APPLAUSE", 1955, 1966), ("1970-1989", "Harvard", 1970, 1992), ("1940-1989", "both", 1940, 1992))
old = {}


def era(name, use):
    """Depth, its scatter at 200 other times of the orbit, and the deepest eclipse that could still be there."""
    hours = [float(p["hours_from_main_eclipse"]) for p in use]
    raw = [float(p["magnitudes_fainter_than_normal"]) for p in use]
    mags = [m - median(raw) for m in raw]
    noise = 1.48 * median([abs(m) for m in mags])
    dilute = [1.0 if p["camera_size"] == "large" else 0.85 for p in use]      # light of close neighbours on small-camera plates
    _, s, d, d2, n, n2 = fit_plates(hours, mags, noise)
    other = [f[2] for f in (fit_plates([h + 6 + 0.16 * k for h in hours], mags, noise) for k in range(200)) if f]
    err = spread(other)
    chance = sum(x >= d for x in other) / len(other)
    limit = None
    for step in range(1, 15):
        big, seen = 0.05 * step, []
        for k in range(100):
            x, t = 6 + 0.32 * k, -1.5 + 1.8 * ((k * 0.618034) % 1)
            hh = [h + x for h in hours]
            z = [m + big * q * (dip(wrap(h - t)) + 0.85 * dip(wrap(h - LONG / 2 - SECOND - t))) for h, m, q in zip(hh, mags, dilute)]
            f = fit_plates(hh, z, noise)
            if f:
                seen.append(f[2])
        if sum(x <= d for x in seen) / len(seen) < 0.05:
            limit = big
            break
    old[name] = (d, err, limit, chance, n)
    print(f"  {name}: {len(use)} plates, scatter {noise:.2f}, {n} near the main and {n2} near the second eclipse; best shift {s:+.1f} h")
    print(f"       main {d:.2f} +- {err:.2f} mag = {lost(d):.0f} % of the light; second {'-' if d2 is None else format(d2, '.2f')}; chance at other times "
          f"{chance:.3f}" + ("" if limit is None else f"; a real eclipse deeper than {limit:.2f} mag is excluded (95 %)"))


for name, where, y1, y2 in ERAS:
    use = [p for p in plates if (where == "both" or p["collection"] == where) and y1 <= float(p["year"]) < y2]
    era(name, use)
    d, err, limit, _, n = old[name]
    if name not in ("1940-1946", "1947-1954"):
        rows.append(["Harvard plates" if where == "Harvard" else "APPLAUSE plates" if where == "APPLAUSE" else "all plates", name,
                     f"{mean([float(p['year']) for p in use]):.1f}", "main", f"{d:.3f}", f"{err:.3f}", f"{lost(d):.1f}", f"{limit:.2f}" if limit else "", n, ""])
check("1925-1931, main eclipse", old["1925-1931"][0], 0.55, 0.80)
check("1932-1939, main eclipse", old["1932-1939"][0], 0.20, 0.40)
check("1940-1989 together, main eclipse", old["1940-1989"][0], 0.03, 0.20)
check("fall from 1925-1931 to 1940-1954, in units of its error", (old["1925-1931"][0] - old["1940-1954"][0]) / math.hypot(old["1925-1931"][1], old["1940-1954"][1]), 3, 9, 1)
for name, low, high in (("1940-1954", 0.15, 0.35), ("1955-1965", 0.35, 0.60), ("1970-1989", 0.15, 0.35)):
    check(f"{name}, deepest eclipse still possible", old[name][2], low, high)
for size, y1, y2 in (("large", 1925, 1932), ("large", 1932, 1955), ("small", 1932, 1940), ("small", 1940, 1955)):
    era(f"{size} Harvard telescopes only, {y1}-{y2 - 1}", [p for p in plates if p["collection"] == "Harvard" and p["camera_size"] == size and y1 <= float(p["year"]) < y2])
big1, big2 = old["large Harvard telescopes only, 1925-1931"], old["large Harvard telescopes only, 1932-1954"]
check("the fall in the large telescopes alone, in units of its error", (big1[0] - big2[0]) / math.hypot(big1[1], big2[1]), 3, 6, 1)
era("all plates, 1955-1989", [p for p in plates if 1955 <= float(p["year"]) < 1992])
check("1955-1989 together, deepest eclipse still possible", old["all plates, 1955-1989"][2], 0.2, 0.4)
big = [(float(p["hours_from_main_eclipse"]) + 1.5, float(p["magnitudes_fainter_than_normal"])) for p in plates
       if p["collection"] == "Harvard" and p["camera_size"] == "large" and 1925 <= float(p["year"]) < 1932]
near = [m for h, m in big if dip(wrap(h)) > 0.4]
away = [m for h, m in big if abs(wrap(h)) > 3.4 and abs(wrap(h - LONG / 2 - SECOND)) > 3.4]
print(f"  {len(near)} plates near mid-eclipse, all at least {min(near):.2f} mag fainter than normal; outside the eclipses {sum(m >= min(near) for m in away)} of {len(away)}")
check("plates outside the eclipses that are as faint", sum(m >= min(near) for m in away), 0, 2, 0)
nights = {round((float(p["mjd_barycentric"]) - T0) / PERIOD) for p in plates if p["collection"] == "Harvard" and 1925 <= float(p["year"]) < 1932
          and -3.2 < float(p["hours_from_main_eclipse"]) < 0.8 and float(p["magnitudes_fainter_than_normal"]) > 0.3}
check("different eclipses seen at more than 0.3 mag, 1925-1931", len(nights), 6, 9, 0)

print("3. TESS (public QLP light curve; percent of the light)")


def solve(a, y):
    n = len(y)
    m = [r[:] + [v] for r, v in zip(a, y)]
    for i in range(n):
        p = max(range(i, n), key=lambda r: abs(m[r][i]))
        m[i], m[p] = m[p], m[i]
        for r in range(n):
            if r != i:
                m[r] = [x - m[r][i] / m[i][i] * z for x, z in zip(m[r], m[i])]
    return [m[i][n] / m[i][i] for i in range(n)]


def lsq(cols, y, w):
    a = [[sum(c * p * q for c, p, q in zip(w, u, v)) for v in cols] for u in cols]
    return solve(a, [sum(c * p * q for c, p, q in zip(w, u, y)) for u in cols])


tess = {}
for r in table("tess_light_curve.csv"):
    tess.setdefault(r["sector"], []).append((float(r["mjd_tdb_barycentric"]), float(r["relative_brightness"])))
YEAR = {"16": 2019.73, "17": 2019.80, "56": 2022.71, "57": 2022.79, "76": 2024.20, "77": 2024.27, "83": 2024.72, "84": 2024.79}
shape = {}
for which, offset in (("main", 0.0), ("second", LONG / 2 + SECOND)):
    for sector, data in tess.items():
        ev = {}
        for t, f in data:
            u = (t - T0 - offset / 24) / PERIOD
            n = math.floor(u + 0.5)
            ev.setdefault(n, []).append(((u - n) * LONG, f))
        folded, used = {}, 0
        for v in ev.values():
            v = [(h, f) for h, f in v if abs(h) < 8]
            side = [(h, f) for h, f in v if abs(h) > 4.2]
            if sum(h < 0 for h, _ in side) < 4 or sum(h > 0 for h, _ in side) < 4 or sum(abs(h) < 0.7 for h, _ in v) < 2:
                continue
            b, a = lsq([[h for h, _ in side], [1.0] * len(side)], [f for _, f in side], [1.0] * len(side))
            used += 1
            for h, f in v:
                folded.setdefault(round(h / 0.1), []).append((h, f / (a + b * h)))
        curve = [(mean([h for h, _ in v]), median([f for _, f in v])) for v in folded.values()]

        def trial(p):
            d = [dip(h - p[0], p[1], p[2]) for h, _ in curve]
            q, c = lsq([d, [1.0] * len(d)], [f for _, f in curve], [1.0] * len(d))
            return sum(min(abs(f - c - q * x), 0.02) ** 2 for (_, f), x in zip(curve, d)), -100 * q / c
        p, step = [0.0, 3.5, 2.8], [0.1, 0.3, 0.4]
        best = trial(p)
        while step[0] > 0.0005:
            moved = False
            for k in range(3):
                for sign in (1, -1):
                    new = p[:]
                    new[k] += sign * step[k]
                    r = trial(new)
                    if r[0] < best[0]:
                        best, p, moved = r, new, True
            if not moved:
                step = [x / 2 for x in step]
        width = 2 * p[1] * math.sqrt(1 - 0.1 ** (1 / p[2]))
        shape[which, sector] = (best[1], width, 60 * p[0])
        mag = -2.5 * math.log10(1 - best[1] / 100)
        rows.append(["TESS", f"sector {sector}", f"{YEAR[sector]:.2f}", which, f"{mag:.3f}", "", f"{best[1]:.1f}", "", "", used])
        print(f"  sector {sector} ({YEAR[sector]:.1f}) {which}: {best[1]:.1f} % = {mag:.2f} mag; {width:.2f} hours long at a tenth of its depth; middle {60 * p[0]:+.1f} minutes from the clock")
check("main eclipse, late 2019, % of the light", mean([shape["main", s][0] for s in ("16", "17")]), 34, 37, 1)
check("main eclipse, late 2024, % of the light", mean([shape["main", s][0] for s in ("83", "84")]), 23, 25, 1)
check("second eclipse, late 2019, % of the light", mean([shape["second", s][0] for s in ("16", "17")]), 28.5, 31, 1)
check("second eclipse, late 2024, % of the light", mean([shape["second", s][0] for s in ("83", "84")]), 20, 21.5, 1)
check("length of the main eclipse, late 2019, hours", mean([shape["main", s][1] for s in ("16", "17")]), 5.2, 5.35)
check("length of the main eclipse, late 2024, hours", mean([shape["main", s][1] for s in ("83", "84")]), 4.9, 5.05)
times = table("tess_eclipse_times.csv")
pix = {s: median([float(r["light_lost_own_pixels_electrons_per_second"]) for r in times if r["sector"] == s and r["eclipse"] == "main"]) for s in YEAR}
print("  own measurement from the pixels, light lost in the main eclipse (electrons per second, aperture of 1.6 pixels): " +
      ", ".join(f"sector {s} {v:.0f}" for s, v in pix.items()))
check("the same, late 2024 / late 2019", mean([pix["83"], pix["84"]]) / mean([pix["16"], pix["17"]]), 0.55, 0.75)

print("4. Clock: eclipse times in TESS (minutes)")
t = [float(r["predicted_mjd_tdb"]) for r in times]
y = [float(r["minutes_late_qlp"]) for r in times]
e = [math.hypot(float(r["error"]), 0.25) for r in times]
own = [float(r["minutes_late_own_pixels"]) for r in times]
second = [float(r["eclipse"] == "second") for r in times]
check("all TESS eclipses fall this close to one clock (largest offset)", max(abs(v) for v in y), 2, 5, 1)
m1, m2 = mean(y), mean(own)
check("agreement of the two measurements (correlation)", sum((a - m1) * (b - m2) for a, b in zip(y, own)) / math.sqrt(
    sum((a - m1) ** 2 for a in y) * sum((b - m2) ** 2 for b in own)), 0.8, 1)
for lab, k in (("main", 0.0), ("second", 1.0)):
    a = [v for v, s, u in zip(y, second, t) if s == k and 60558 < u < 60583]
    b = [v for v, s, u in zip(y, second, t) if s == k and 60597 < u < 60609]
    check(f"{lab} eclipse, second half of October minus September 2024", mean(b) - mean(a), 1.5, 3.2, 1)
control = table("tess_comparison_star.csv")
for lab in ("main", "second"):
    c = [(float(r["predicted_mjd_tdb"]), float(r["minutes_late_qlp"]), float(r["light_lost_percent"]), r["sector"]) for r in control if r["eclipse"] == lab]
    check(f"MNIC V64, {lab} eclipse, the same difference", mean([v for u, v, _, _ in c if 60597 < u < 60609]) - mean([v for u, v, _, _ in c if 60558 < u < 60583]), -0.6, 0.6, 1)
    check(f"MNIC V64, {lab} eclipse, depth late 2024 / late 2019", median([d for _, _, d, s in c if s in ("83", "84")]) / median([d for _, _, d, s in c if s in ("16", "17")]), 0.95, 1.06)
w = [1 / x ** 2 for x in e]
base = [[1.0] * len(t), [(x - 59700) / 1000 for x in t], second, [s * (x - 59700) / 1000 for s, x in zip(second, t)]]


def chi(cols):
    q = lsq(cols, y, w)
    return sum(c * (v - sum(a * b[i] for a, b in zip(q, cols))) ** 2 for i, (c, v) in enumerate(zip(w, y))), q


plain = chi(base)[0]
scan = []
for k in range(1500):
    P = math.exp(math.log(20) + k / 1499 * math.log(20))
    c, q = chi(base + [[math.sin(2 * math.pi * x / P) for x in t], [math.cos(2 * math.pi * x / P) for x in t]])
    scan.append((c, P, math.hypot(q[4], q[5])))
scan.sort()
best = []
for c, P, a in scan:
    if all(abs(math.log(P / b[1])) > 0.15 for b in best):
        best.append((c, P, a))
print(f"  steady clock, own period for each kind of eclipse: chi-square {plain:.0f} for {len(t)} eclipse times; with one wobble shared by both kinds: " +
      "; ".join(f"{P:.0f} days {c:.0f} (swing {a:.1f} minutes either way)" for c, P, a in best[:4]))
check("improvement by a wobble, chi-square", plain - best[0][0], 100, 250, 0)

print("5. Comparison stars: other known eclipsing binaries in ASAS-SN, g filter; change in % of the eclipse depth per year")
stars = table("comparison_stars.csv")
mine = [r for r in stars if r["star"] == "MNIC V69"][0]
rest = [r for r in stars if r["star"] != "MNIC V69"]
value = lambda r: float(r["change_per_year_percent_of_depth"])
check(f"MNIC V69 (error {mine['error']})", value(mine), -11, -6, 1)
check(f"median of the {len(rest)} others", median([value(r) for r in rest]), -1, 1, 1)
check("others that fade by more than 3 times their error", sum(value(r) < -3 * float(r["error"]) for r in rest), 0, 1, 0)
check("others that fade faster than MNIC V69", sum(value(r) < value(mine) for r in rest), 0, 0, 0)

kept = table("comparison_stars_plates.csv")
gap = [float(r["depth_mag_1940_1992"]) - float(r["depth_mag_1885_1939"]) for r in kept]
check(f"Harvard plates, {len(kept)} other known binaries: median change of depth between 1885-1939 and 1940-1992, mag", median(gap), -0.05, 0.05)
check("  how many of them keep their depth within 0.15 mag", sum(abs(g) < 0.151 for g in gap), 14, 19, 0)

print("6. Model: two round stars of equal size, circular orbit (an illustration, not a measurement of the stars)")


def hidden(z, u=0.35, n=300):
    out = total = 0.0
    for i in range(n):
        s = (i + 0.5) / n
        light = s * (1 - u * (1 - math.sqrt(1 - s * s)))
        total += light
        out += light * math.acos(min(max((z * z + s * s - 1) / (2 * z * s), -1), 1)) / math.pi
    return out / total


def tilt(mag, surface, radius=0.1165):
    share = (1 - 10 ** (-0.4 * mag)) * (1 + surface)
    low, high = 1e-6, 2.0
    for _ in range(40):
        z = (low + high) / 2
        low, high = (z, high) if hidden(z) > share else (low, z)
    return math.degrees(math.acos(low * radius))


mag = lambda s: -2.5 * math.log10(1 - shape["main", s][0] / 100)
a, b = tilt(mean([mag("16"), mag("17")]), 0.85), tilt(mean([mag("83"), mag("84")]), 0.85)
check(f"tilt of the orbit in late 2019 {a:.1f}, late 2024 {b:.1f} degrees; change per year", (a - b) / 5, 0.35, 0.55)
z = hidden(math.cos(math.radians(86.2)) / 0.1165)
mags = {name: -2.5 * math.log10(1 - z / (1 + s)) for name, s in (("blue plates", 0.76), ("visible", 0.80), ("TESS", 0.85), ("infrared", 0.92))}
print("  the same eclipse in different light: " + ", ".join(f"{k} {v:.2f} mag" for k, v in mags.items()))
check("largest difference by colour alone", mags["blue plates"] - mags["infrared"], 0, 0.08)
for months, share in ((94, 0.1), (189, 0.39)):
    print(f"  a third star with a period of {months} days and {100 * share:.0f} % of the total mass would swing the orbit once in about "
          f"{4 / 3 * months ** 2 / PERIOD / share / 365.25:.0f} years (order of magnitude)")
print(f"  the fades of 1936 (0.3 mag) and 2024 (0.3 mag) are {2024 - 1936} years apart")

with open(HERE / "depth_per_season.csv", "w", newline="", encoding="utf-8") as f:
    out = csv.writer(f, lineterminator="\n")
    out.writerow(["survey", "season", "mean_year", "eclipse", "depth_mag", "error", "light_lost_percent", "upper_limit_95_mag", "points_near_middle", "eclipses"])
    out.writerows(rows)
print("ALL CHECKS PASS" if not bad else f"{bad} CHECKS FAILED")
sys.exit(bool(bad))
