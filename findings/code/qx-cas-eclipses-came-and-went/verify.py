#!/usr/bin/env python3
"""Recomputes the numbers quoted for QX Cassiopeiae from the tables in this folder. Standard library, under a minute.

  python3 findings/code/qx-cas-eclipses-came-and-went/verify.py

Clock: period 6.00467 d, middle of a main eclipse at MJD 31503.20 (Sun-centred), second eclipse 0.364 of a period later, all from the
Harvard plates of 1936-1955. Depth = best height of a smooth dip of 8 hours, in magnitudes. Writes depth_per_era.csv."""
import csv
import math
import random
from pathlib import Path

HERE = Path(__file__).resolve().parent
P, T0, GAP, HALF = 6.00467, 31503.20, 0.364, 0.028          # days, MJD, share of a period, half the length of an eclipse
bad = 0
out = []


def table(name):
    return list(csv.DictReader(open(HERE / name, encoding="utf-8")))


def check(what, value, low, high, digits=2):
    global bad
    ok = low <= value <= high
    bad += not ok
    print(f"  {'ok  ' if ok else 'FAIL'} {what}: {value:.{digits}f}")


def median(v):
    v = sorted(v)
    return (v[(len(v) - 1) // 2] + v[len(v) // 2]) / 2


def off(t, start=T0, period=P):
    """Distance from the nearest main eclipse, as a share of a period."""
    return ((t - start) / period + 0.5) % 1 - 0.5


def dip(d):
    return min(1.0, 1.35 * max(0.0, 1 - abs((d + 0.5) % 1 - 0.5) / HALF))


def sums(rows, start=T0, period=P, gap=GAP):
    """Sums for a straight weighted fit of: level + main dip + second dip."""
    s = [0.0] * 11
    for t, m, w in rows:
        d = off(t, start, period)
        a, b = dip(d), dip(d - gap)
        s[0] += w; s[5] += w * m; s[8] += w * m * m
        if a:
            s[1] += w * a; s[3] += w * a * a; s[6] += w * a * m; s[9] += a > 0.6
        if b:
            s[2] += w * b; s[4] += w * b * b; s[7] += w * b * m; s[10] += b > 0.6
    return s


def solve(s):
    """Main depth, its formal error, second depth, its error, plates near each middle. The two dips never overlap."""
    r = []
    for k in (1, 2):
        j = 3 - k
        # remove the level and the other dip
        aa = s[k + 2] - s[k] ** 2 / s[0]
        bb = s[j + 2] - s[j] ** 2 / s[0]
        ab = -s[k] * s[j] / s[0]
        am, bm = s[k + 5] - s[k] * s[5] / s[0], s[j + 5] - s[j] * s[5] / s[0]
        if bb < 1e-9:
            bb, ab, bm = 1.0, 0.0, 0.0
        det = aa * bb - ab * ab
        r += [(am * bb - ab * bm) / det, math.sqrt(bb / det)] if det > 1e-9 else [0.0, 9.0]
    return r + [s[9], s[10]]


def era(rows, trials=400, seed=1):
    """Depths, with errors from drawing whole eclipse cycles at random (plates of one night share their faults)."""
    cycles = {}
    for q in rows:
        cycles.setdefault(round((q[0] - T0) / P), []).append(q)
    part = [sums(v) for v in cycles.values()]
    full = solve([sum(c) for c in zip(*part)])
    rng = random.Random(seed)
    draws = [solve([sum(c) for c in zip(*rng.choices(part, k=len(part)))]) for _ in range(trials)]
    e = []
    for k in (0, 2):
        v = sorted(d[k] for d in draws)
        e.append((v[int(0.84 * trials)] - v[int(0.16 * trials)]) / 2)
    caught = [len({round((t - T0) / P) for t, _, _ in rows if abs(off(t - g * P)) < 0.0125}) for g in (0, GAP)]
    return full[0], e[0], caught[0], full[2], e[1], caught[1], len(rows)


print("1. Harvard plates: both eclipses against three neighbours on the same plates (magnitudes)")
plates = []
for r in table("plates.csv"):
    c = r["neighbours_fainter_than_normal"]
    plates.append(dict(y=float(r["year"]), t=float(r["mjd_heliocentric"]), m=float(r["magnitudes_fainter_than_normal"]), w=1 / float(r["error"]) ** 2, mag=float(r["magnitude"]),
                       c=float(c) if c else None, n=int(r["neighbours_measured"]), sharp=r["image_quality"] == "sharp", series=r["plate_series"], limit=float(r["plate_limit_magnitude"]), width=float(r["image_width_arcsec"] or 999)))


def choose(a, b, kind=None, need=2, what="corrected"):
    v = [p for p in plates if a <= p["y"] < b and p["n"] >= need and (p["c"] is None or abs(p["c"]) < 1) and (kind is None or p["sharp"] == (kind == "sharp"))]
    return [(p["t"], {"corrected": p["m"] - (p["c"] or 0), "star": p["m"], "neighbours": p["c"]}[what], p["w"]) for p in v]


ERAS = [(1899, 1912), (1912, 1924), (1924, 1930), (1930, 1934), (1934, 1938), (1938, 1942), (1942, 1948), (1948, 1955), (1965, 1980), (1980, 1993)]
D, N = {}, {}
for a, b in ERAS:
    r, n = era(choose(a, b)), era(choose(a, b, what="neighbours"))
    D[a], N[a] = r, n
    out.append(["Harvard plates", a, b, r[6], f"{r[0]:.2f}", f"{r[1]:.2f}", r[2], f"{r[3]:.2f}", f"{r[4]:.2f}", r[5], f"{n[0]:.2f}", f"{n[3]:.2f}", "weak" if a >= 1965 else ""])
    print(f"  {a}-{b}: {r[6]} plates, main {r[0]:+.2f} +- {r[1]:.2f} ({r[2]} eclipses), second {r[3]:+.2f} +- {r[4]:.2f} ({r[5]}); neighbours {n[0]:+.2f} / {n[3]:+.2f}")
for a, lo, hi, l2, h2 in ((1899, 0, .06, 0, .06), (1912, 0, .07, -.02, .04), (1924, .1, .16, .07, .13), (1930, .15, .21, .18, .24), (1934, .32, .39, .22, .28), (1938, .4, .46, .25, .31), (1942, .52, .58, .27, .33), (1948, .47, .53, .28, .33)):
    check(f"{a}, main", D[a][0], lo, hi)
    check(f"{a}, second", D[a][3], l2, h2)
check("neighbours on the same clock, lowest", min(min(n[0], n[3]) for n in N.values()), -0.1, 0)
check("neighbours on the same clock, highest", max(max(n[0], n[3]) for n in N.values()), 0, 0.05)
raw = era(choose(1924, 1930, what="star"))
print(f"  1924-1930 without the neighbours: main {raw[0]:+.2f} +- {raw[1]:.2f}, second {raw[3]:+.2f} +- {raw[4]:.2f}: the start is dated by the eras after it")

print("2. Before 1924: how deep could eclipses have been?")
early = choose(1899, 1924)
r = era(early)
print(f"  1899-1924 on our clock: main {r[0]:+.3f} +- {r[1]:.3f} ({r[2]} eclipses), second {r[3]:+.3f} +- {r[4]:.3f} ({r[5]})")
check("main, limit (95%)", r[0] + 1.645 * r[1], 0.05, 0.11)
check("second, limit (95%)", r[3] + 1.645 * r[4], 0.04, 0.11)
mean = sum(t for t, _, _ in early) / len(early)


def scan(rows):
    """Any clock: start free, period free by 100 parts per million. Best score of a pair of dips, and the deepest dips allowed (95%)."""
    best, up = (0,), [0.0, 0.0]
    for j in range(-20, 21):
        p = P * (1 + j * 5e-6)
        for k in range(107):
            s = sums(rows, mean + k * p / 107, p)
            if s[9] < 8 or s[10] < 8:
                continue
            q = solve(s)
            up = [max(up[0], q[0] + 1.645 * q[1]), max(up[1], q[2] + 1.645 * q[3])]
            if q[0] > 0 and q[2] > 0:
                z = (0.55 * q[0] + 0.3 * q[2]) / math.hypot(0.55 * q[1], 0.3 * q[3])
                best = max(best, (z, q[0], q[2]))
    return best, up


found, up = scan(early)
print(f"  any clock: best pair scores {found[0]:.1f} ({found[1]:.2f} and {found[2]:.2f} mag)")
check("deepest main eclipse allowed at any clock (95%)", up[0], 0.10, 0.18)
check("deepest second eclipse allowed at any clock (95%)", up[1], 0.10, 0.18)
rng = random.Random(3)
chance, planted = [], []
for _ in range(2):
    mix = [(t, m, w) for (t, _, _), (_, m, w) in zip(early, rng.sample(early, len(early)))]
    chance.append(scan(mix)[0][0])
    start = rng.uniform(0, P)
    planted.append(scan([(t, m + 0.2 * dip(off(t, start)) + 0.15 * dip(off(t, start) - GAP), w) for t, m, w in mix])[0][0])
print("  shuffled plates score " + ", ".join(f"{z:.1f}" for z in chance) + "; with planted eclipses of 0.20 and 0.15 mag " + ", ".join(f"{z:.1f}" for z in planted))
check("weakest planted pair", min(planted), 8, 99, 1)
check("true plates score no higher than", found[0], 0, 6, 1)

print("3. Sharp and coarse plates")
for k in ("sharp", "coarse"):
    print(f"  {k}: median brightness {median([p['mag'] for p in plates if p['sharp'] == (k == 'sharp') and 1899 <= p['y'] < 1955]):.2f} mag")
S = {}
for a, b in ((1889, 1924), (1924, 1936), (1936, 1955), (1938, 1942)):
    for k in ("sharp", "coarse"):
        r = S[a, k] = era(choose(a, b, k, need=1))
        print(f"  {a}-{b} {k}: main {r[0]:+.2f} +- {r[1]:.2f} ({r[2]} eclipses), second {r[3]:+.2f} +- {r[4]:.2f} ({r[5]})")
check("sharp plates 1938-1942, main", S[1938, "sharp"][0], 0.27, 0.40)
check("coarse plates 1938-1942, main", S[1938, "coarse"][0], 0.40, 0.53)
same = [era([(p["t"], p["m"], p["w"]) for p in plates if p["series"] == "ac" and a <= p["y"] < b]) for a, b in ((1898, 1924), (1924, 1936), (1936, 1955))]
print("  one camera all the way (series ac, without neighbours), 1898-1924, 1924-1936, 1936-1955: main " + ", ".join(f"{r[0]:+.2f} +- {r[1]:.2f}" for r in same) + "; second " + ", ".join(f"{r[3]:+.2f} +- {r[4]:.2f}" for r in same))
check("series ac before 1924, main", same[0][0], -0.04, 0.05)
check("series ac 1936-1955, main", same[2][0], 0.35, 0.5)

print("3a. Plates with star images narrower than 60 arcsec, any camera, against the neighbours")
W = {}
for a, b in ((1899, 1924), (1942, 1955)):
    r = W[a] = era([(p["t"], p["m"] - p["c"], p["w"]) for p in plates if a <= p["y"] < b and p["n"] >= 2 and abs(p["c"]) < 1 and p["width"] < 60])
    print(f"  {a}-{b}: main {r[0]:+.2f} +- {r[1]:.2f} ({r[2]} eclipses), second {r[3]:+.2f} +- {r[4]:.2f} ({r[5]})")
check("sharp images 1899-1924, main", W[1899][0], 0.05, 0.14)
check("sharp images 1942-1955, main", W[1942][0], 0.48, 0.66)

print("3b. Other binaries on the very same plates, main eclipse of 1899-1924 over 1930-1955")
M = []
for r in table("same_plate_neighbours.csv"):
    a, ea, b, eb = (float(r[k]) for k in ("depth_1899_1924", "error_1899_1924", "depth_1930_1955", "error_1930_1955"))
    M.append((r["star"], float(r["plate_magnitude"]), a / b, math.hypot(ea, a / b * eb) / b))
    print(f"  {r['star']} ({r['degrees_from_qx_cas']} degrees, {r['plate_magnitude']} mag): {100 * a / b:.0f} +- {100 * M[-1][3]:.0f}%")
like = [q[2] for q in M[2:] if abs(q[1] - M[0][1]) <= 1]
check("QX Cas", M[0][2], 0.04, 0.10)
check("binaries of similar brightness", len(like), 7, 7, 0)
check("lowest of them", min(like), 0.80, 0.88)
check("highest of them", max(like), 1.18, 1.28)
check("typical one of all", median([q[2] for q in M[2:]]), 0.95, 1.10)

print("4. Known steady binaries within 10 degrees")
C = table("comparison_stars.csv")
early_late = [float(r["depth_1885_1926"]) / float(r["depth_1934_1955"]) for r in C]
check("number of stars", len(C), 36, 36, 0)
check("depth of 1885-1926 over depth of 1934-1955, typical star", median(early_late), 0.85, 0.98)
check("lowest star", min(early_late), 0.4, 0.6)
print("  the three nearest: " + ", ".join(f"{r['star']} ({r['degrees_from_qx_cas']} degrees) {q:.2f}" for r, q in zip(C, early_late[:3])))
check("sharp over coarse plates, typical star", median([float(r["sharp_plates_1934_1955"]) / float(r["coarse_plates_1934_1955"]) for r in C]), 0.95, 1.12)
check("plates over Gaia's range, typical star", median([float(r["depth_1934_1955"]) / float(r["gaia_dr4_range"]) for r in C]), 0.75, 0.92)
print("  General Catalogue of Variable Stars, V: 10.18 outside, 10.70 and 10.50 in the eclipses, so 0.52 and 0.32 mag deep")

print("5. Spacing of the two eclipses")
for a, b in ((1924, 1936), (1936, 1946), (1946, 1955)):
    v = choose(a, b)
    best = []
    for j in range(-10, 11):
        for i in range(-8, 9):
            s = sums(v, T0 + j * 0.02, P, GAP + i * 0.004)
            q = solve(s)
            level = (s[5] - q[0] * s[1] - q[2] * s[2]) / s[0]
            best.append((s[8] - level * s[5] - q[0] * s[6] - q[2] * s[7], j * 0.48, GAP + i * 0.004))
    best.sort()
    print(f"  {a}-{b}: second eclipse {best[0][2]:.3f} of a period after the main one; clock {best[0][1]:+.1f} hours")
    check("spacing", best[0][2], 0.35, 0.38, 3)

print("6. Published photometry of 1979 to 1982 (Moffett and Barnes 1983, IBVS 2413), V")
v = [(float(r["hjd"]) - 2400000.5, float(r["v_mag"])) for r in table("photometry_1979_1982.csv")]
hours = lambda d: d * P * 24
quiet = [m for t, m in v if abs(hours(off(t))) > 9 and abs(hours(off(t - GAP * P))) > 9]
level = median(quiet)
scatter = math.sqrt(sum((m - level) ** 2 for m in quiet) / len(quiet))
print(f"  outside the eclipses {level:.3f} mag, scatter {scatter:.3f} ({len(quiet)} points)")
near = sorted((hours(off(t)), 1858.88 + t / 365.25, m - level) for t, m in v if abs(hours(off(t))) < 8)
for h, y, m in near:
    print(f"  {y:.2f}, {h:+.1f} hours from the main eclipse: {m:+.3f} mag")
check("deepest point, August 1981", max(near, key=lambda q: q[2])[2], 0.11, 0.15, 3)
check("December 1979", [m for h, y, m in near if y < 1980][0], 0.07, 0.11, 3)
out.append(["Moffett and Barnes 1983, V", 1979, 1982, len(v), f"{max(q[2] for q in near):.2f}", f"{scatter:.2f}", 2, "", "", "", "", "", "at least: no point in the middle of the eclipse"])

print("7. TESS: the deepest dip of 8 hours that repeats every 6.00467 days, at any phase")
T = {}
for r in table("tess_light_curve.csv"):
    T.setdefault(r["sector"], []).append((float(r["mjd_barycentric"]), float(r["magnitudes_fainter_than_normal"])))
for s, v in T.items():
    deep = []
    for k in range(125):
        d = []
        for n in range(int(v[0][0] / P) - 1, int(v[-1][0] / P) + 2):
            mid = (n + k / 125) * P
            near = [(24 * (t - mid), m) for t, m in v if abs(t - mid) < 0.34]
            core, left, right = [m for h, m in near if abs(h) < 1], [m for h, m in near if -8 < h < -4.5], [m for h, m in near if 4.5 < h < 8]
            if len(core) > 1 and len(left) > 1 and len(right) > 1:
                d.append(median(core) - (median(left) + median(right)) / 2)
        if len(d) > 1:
            deep.append(sum(d) / len(d))
    check(f"sector {s}: {len(v)} points, deepest repeated dip", max(deep), 0, 0.006, 4)
    out.append(["TESS, sector " + s, 2019 if s == "18" else 2024, 2019 if s == "18" else 2024, len(v), "0.00", "0.01", "", "0.00", "0.01", "", "", "", "no eclipse: less than 0.01"])

print("8. Gaia DR4")
G = {(r["table"], r["column"]): r["value"] for r in table("gaia_dr4_values.csv")}
check("whole range in 97 visits, 2014 to 2020, mag", float(G["vari_summary", "range_mag_g_fov"]), 0.02, 0.03, 3)
check("spread of 17 velocities, km/s", float(G["vari_rad_vel_statistics", "max_rv"]) - float(G["vari_rad_vel_statistics", "min_rv"]), 250, 257, 0)
plx = float(G["gaia_source", "parallax"]) - float(G["gaia_source", "tentative_parallax_bias"])
print(f"  distance about {1000 / plx:.0f} pc; the companion 3.7 arcsec away is about {3.66 * 1000 / plx:.0f} au from the pair")
out.append(["Gaia DR4, G", 2014, 2020, 97, "0.03", "", "", "0.03", "", "", "", "", "whole range of the star: an upper limit"])

print("9. A rough estimate of the turning (not a measurement)")
reach = math.degrees(math.asin(math.sin(2 * math.pi * HALF)))
print(f"  an 8-hour eclipse means the pair eclipses while its orbit is within about {reach:.0f} degrees of edge-on; crossing that band in 55 to 80 years needs {2 * reach / 80:.2f} to {2 * reach / 55:.2f} degrees a year")

with open(HERE / "depth_per_era.csv", "w", newline="", encoding="utf-8") as f:
    w = csv.writer(f, lineterminator="\n")
    w.writerow("source,from,to,measurements,main_depth_mag,main_error,main_eclipses_caught,second_depth_mag,second_error,second_eclipses_caught,neighbours_main,neighbours_second,note".split(","))
    w.writerows(out)
print("ALL CHECKS PASSED" if not bad else f"{bad} CHECKS FAILED")
raise SystemExit(bool(bad))
