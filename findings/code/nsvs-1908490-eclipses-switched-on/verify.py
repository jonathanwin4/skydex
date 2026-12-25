#!/usr/bin/env python3
"""Recomputes the numbers quoted for NSVS 1908490 from the tables in this folder. Standard library, a few seconds.

  python3 findings/code/nsvs-1908490-eclipses-switched-on/verify.py
  python3 findings/code/nsvs-1908490-eclipses-switched-on/verify.py --shuffle     also the test with shuffled dates (2 minutes)

Clock: middle of a main eclipse 56646.8895 (BJD_TDB - 2400000.5), period 1.193639 d; the second eclipse comes half an orbit later.
Eclipse shape: a V with a rounded foot, 0.07 of an orbit to each side. Writes depth_per_era.csv."""
import csv
import math
import random
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
PERIOD, T0, WIDTH = 1.193639, 56646.8895, 0.07
ERAS = [(1885, 1912), (1912, 1926), (1926, 1934), (1934, 1943), (1943, 1955), (1965, 1980), (1980, 1993)]
KNOWN_CHANGING = "ASASSN-V J173005.67-335457.2"      # HD 319866, another star of the same search whose eclipses come and go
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


def spread(v):
    m = median(v)
    return 1.4826 * median([abs(x - m) for x in v])


def wrap(p):
    return (p + 0.5) % 1 - 0.5


def dip(p):
    return min(1.0, 1.35 * max(0.0, 1 - abs(wrap(p)) / WIDTH))


def fit(rows):
    """Weighted least squares: normal level, main and second depth. rows = (main shape, second shape, magnitude, weight)."""
    s = [0.0] * 9
    for a, b, m, w in rows:
        wa, wb = w * a, w * b
        s[0] += w; s[1] += wa; s[2] += wb; s[3] += wa * a; s[4] += wa * b; s[5] += wb * b; s[6] += w * m; s[7] += wa * m; s[8] += wb * m
    aa, ab, bb = s[3] - s[1] ** 2 / s[0], s[4] - s[1] * s[2] / s[0], s[5] - s[2] ** 2 / s[0]
    am, bm = s[7] - s[1] * s[6] / s[0], s[8] - s[2] * s[6] / s[0]
    det = aa * bb - ab * ab
    if det <= 1e-9:
        return None
    return (bb * am - ab * bm) / det, (aa * bm - ab * am) / det, math.sqrt(bb / det), math.sqrt(aa / det)


def prepare(rows, minus_neighbours=False):
    """(time, magnitudes fainter than the median, weight): far points are pulled in, errors follow the real scatter."""
    v = [r["fainter"] - (r["neighbours"] if minus_neighbours else 0.0) for r in rows]
    mid = median(v)
    sd, ref = 1.4826 * median([abs(x - mid) for x in v]), median([r["error"] for r in rows])
    result = []
    for r, x in zip(rows, v):
        s = sd * min(max(r["error"] / ref, 0.7), 3)
        result.append((r["t"], min(max(x - mid, -3 * s), 4 * s), 1 / s ** 2))
    return result


def depths(data, factor, seed=1, draws=200):
    """Both depths on the fixed clock; error = the larger of formal error times factor and the spread when whole eclipses are drawn anew."""
    rows, orbit = [], {}
    for t, m, w in data:
        p = (t - T0) / PERIOD
        rows.append((dip(p), dip(p - 0.5), m, w))
        orbit.setdefault(math.floor(p), []).append(rows[-1])
    r, keys, rng, d = fit(rows), list(orbit), random.Random(seed), []
    for _ in range(draws):
        f = fit([x for k in rng.choices(keys, k=len(keys)) for x in orbit[k]])
        if f:
            d.append(f[:2])
    e = []
    for k in (0, 1):
        s = sorted(x[k] for x in d)
        e.append(max(factor * r[2 + k], (s[int(0.84 * len(s))] - s[int(0.16 * len(s))]) / 2))
    n = [len({math.floor(((t - T0) / PERIOD - h) + 0.5) for t, *_ in data if dip((t - T0) / PERIOD - h) > 0.6}) for h in (0, 0.5)]
    return r[0], r[1], e[0], e[1], n


def any_clock(data, ppm, drifts, bins=200):
    """Strongest pair of equal dips half an orbit apart, at any phase, any period within +- ppm and any slow drift."""
    t1, t2 = data[0][0], data[-1][0]
    mid, half = (t1 + t2) / 2, (t2 - t1) / 2
    step = WIDTH / 3 * PERIOD / (t2 - t1) * 1e6
    n = math.ceil(ppm / step)
    shape = [(k, dip((k + 0.5) / bins) + dip((k + 0.5) / bins - 0.5)) for k in range(bins)]
    shape = [(k, s) for k, s in shape if s > 0]
    w0 = sum(w for *_, w in data)
    m0 = sum(m * w for _, m, w in data) / w0
    pre = [((t - mid) / PERIOD, ((t - mid) / half) ** 2, w, w * (m - m0)) for t, m, w in data]
    best = (-9.0,)
    for q in drifts:
        for j in range(-n, n + 1):
            f = 1 + j * step * 1e-6
            a, b = [0.0] * bins, [0.0] * bins
            for c, c2, w, wm in pre:
                k = int(((c * f + q * c2) % 1) * bins)
                a[k] += w
                b[k] += wm
            for g in range(0, bins // 2, 2):
                s1 = s2 = sm = 0.0
                for k, s in shape:
                    i = (k + g) % bins
                    s1 += a[i] * s; s2 += a[i] * s * s; sm += b[i] * s
                v = s2 - s1 * s1 / w0
                if v > 0 and sm / math.sqrt(v) > best[0]:
                    best = (sm / math.sqrt(v), sm / v, 1 / math.sqrt(v), j * step, q)
    return best


print("1. Today: TESS and Gaia")
fold = {}
for r in table("tess_folded.csv"):
    fold.setdefault(int(r["sector"]), []).append((float(r["orbit_phase"]), float(r["fainter_small_aperture"]), float(r["fainter_wide_aperture"])))
tess = {}
for s, rows in fold.items():
    for k, ap in ((1, "small"), (2, "wide")):
        for name, c in (("main", 0.0), ("second", 0.5)):
            base = median([r[k] for r in rows if 0.11 <= abs(wrap(r[0] - c)) <= 0.16])
            tess[s, ap, name] = max(r[k] for r in rows if abs(wrap(r[0] - c)) < 0.025) - base
    print(f"  sector {s}: main {tess[s, 'small', 'main']:.3f}, second {tess[s, 'small', 'second']:.3f} (small aperture); {tess[s, 'wide', 'main']:.3f}, {tess[s, 'wide', 'second']:.3f} (wide)")
check("TESS main eclipse 2022", tess[58, "small", "main"], 0.25, 0.26, 3)
check("TESS second eclipse 2022", tess[58, "small", "second"], 0.235, 0.25, 3)
check("largest change from 2022 to 2024, both eclipses, both apertures", max(abs(tess[85, a, n] - tess[58, a, n]) for a in ("small", "wide") for n in ("main", "second")), 0, 0.005, 3)
times = table("tess_eclipse_times.csv")
late = {s: median([float(r["minutes_after_prediction"]) for r in times if int(r["sector"]) == s]) for s in (58, 85)}
print(f"  eclipses with both flanks: {sum(r['sector'] == '58' for r in times)} and {sum(r['sector'] == '85' for r in times)}; minutes after the prediction {late[58]:+.1f} and {late[85]:+.1f}")
odd = [abs(median([float(r["depth_mag"]) for r in times if r["sector"] == s and r["eclipse"] == e and int(r["cycle"]) % 2 == 0]) - median([float(r["depth_mag"]) for r in times if r["sector"] == s and r["eclipse"] == e and int(r["cycle"]) % 2])) for s in ("58", "85") for e in ("main", "second")]
check("largest difference between odd and even eclipses", max(odd), 0, 0.005, 4)
visits = [(((float(r["mjd_barycentric"]) - T0) / PERIOD), float(r["g"]), r["bp"]) for r in table("gaia_dr3_visits.csv")]
level = median([g for p, g, _ in visits if abs(wrap(p)) > 0.1 and abs(wrap(p - 0.5)) > 0.1])
level_bp = median([float(b) for p, _, b in visits if b and abs(wrap(p)) > 0.1 and abs(wrap(p - 0.5)) > 0.1])
near = [(abs(wrap(p)), g - level, float(b) - level_bp) for p, g, b in visits if b]
gaia_main = min(near)
gaia_second = min((abs(wrap(p - 0.5)), g - level, float(b) - level_bp) for p, g, b in visits if b)
check("Gaia visit nearest to the middle of the main eclipse, G", gaia_main[1], 0.30, 0.33, 3)
check("  the same in blue (BP)", gaia_main[2], 0.30, 0.33, 3)
check("Gaia visit nearest to the middle of the second eclipse, G", gaia_second[1], 0.27, 0.31, 3)
listed = {(r["table"].split(".")[1], r["column"]): r["value"] for r in table("gaia_dr4_values.csv")}
MAIN, SECOND = float(listed["vari_eclipsing_binary", "derived_primary_ecl_depth"]), float(listed["vari_eclipsing_binary", "derived_secondary_ecl_depth"])
ref = 55197.0 + float(listed["vari_eclipsing_binary", "reference_time"]) + float(listed["vari_eclipsing_binary", "derived_primary_ecl_phase"]) / float(listed["vari_eclipsing_binary", "frequency"])
print(f"  Gaia DR4 main eclipse against this clock: {wrap((ref - T0) / PERIOD) * PERIOD * 1440:+.1f} minutes")

print("2. Comparison stars: 48 known binaries, G 10.7 to 11.8, period 0.8 to 1.6 d, Gaia depth 0.25 to 0.40 mag")
stars = {}
for r in table("comparison_stars.csv"):
    stars.setdefault(r["star"], []).append({k: (v if k == "star" else float(v)) for k, v in r.items()})
steady = {s: v for s, v in stars.items() if s not in ("NSVS 1908490", KNOWN_CHANGING)}
check("steady stars", len(steady), 47, 47, 0)
pulls, ratio, lowest = {"main": [], "second": []}, {}, []
for s, v in steady.items():
    e = [r for r in v if r["from_year"] < 1955]
    for name in pulls:
        w = [1 / r[name + "_error"] ** 2 for r in e]
        mean = sum(a * r[name + "_depth"] for a, r in zip(w, e)) / sum(w)
        if len(e) > 1:
            pulls[name] += [(r[name + "_depth"] - mean) / r[name + "_error"] / math.sqrt(1 - 1 / len(e)) for r in e]
    w = [1 / r["pair_error"] ** 2 for r in e]
    mean = sum(a * r["pair_depth"] for a, r in zip(w, e)) / sum(w)
    ratio[s] = (mean / v[0]["gaia_main_depth"], [(r["pair_depth"] / mean, r["pair_error"]) for r in v if r["from_year"] == 1965])
    lowest += [r["pair_depth"] / r["gaia_main_depth"] for r in e]
FACTOR = max(math.sqrt(sum(p * p for p in v) / len(v)) for v in pulls.values())
print(f"  scatter from era to era over the formal error: main {math.sqrt(sum(p * p for p in pulls['main']) / len(pulls['main'])):.2f}, second {math.sqrt(sum(p * p for p in pulls['second']) / len(pulls['second'])):.2f}; the larger one is used for all errors")
check("factor on the errors", FACTOR, 1.0, 1.5)
READ = median([r[0] for r in ratio.values()])
check("depth on plates of 1885-1955 over depth in Gaia, median", READ, 0.75, 0.88)
check("  lowest star", min(r[0] for r in ratio.values()), 0.5, 0.7)
check("  lowest single era of any star", min(lowest), 0.3, 0.5)
change = [(x, e) for _, v in ratio.values() for x, e in v]
check("depth 1965-1993 over depth 1885-1955, median", median([x for x, _ in change]), 0.95, 1.15)
good = [x for x, e in change if e < 0.06]
check(f"  largest of the {len(good)} stars with errors below 0.06 mag", max(good), 1.0, 1.5)
print(f"  largest of all {len(change)}: {max(x for x, _ in change):.1f}")
own = [r for r in stars["NSVS 1908490"] if r["from_year"] < 1955]
mean = sum(r["pair_depth"] / r["pair_error"] ** 2 for r in own) / sum(1 / r["pair_error"] ** 2 for r in own)
check("NSVS 1908490, measured alike: depth 1885-1955 over Gaia", mean / MAIN, 0.10, 0.20)
check("  depth 1965-1993 over depth 1885-1955", next(r["pair_depth"] for r in stars["NSVS 1908490"] if r["from_year"] == 1965) / mean, 4, 5, 1)
PAIR = READ * (MAIN + SECOND) / 2
print(f"  today's eclipses would read {READ * MAIN:.2f} and {READ * SECOND:.2f} mag on the plates")

print("3. Harvard plates on today's clock: main and second eclipse")
plates = []
for r in table("plates.csv"):
    plates.append(dict(t=float(r["mjd_heliocentric"]), year=float(r["year"]), fainter=float(r["magnitudes_fainter_than_normal"]), error=float(r["error"]), sharp=r["sharp"] == "yes", mag=float(r["magnitude"]), neighbours=float(r["neighbours_fainter_than_normal"]) if r["neighbours_fainter_than_normal"] else None))
usable = [p for p in plates if p["neighbours"] is not None and abs(p["neighbours"]) < 1]
RESULT = {}
for a, b in ERAS + [(1885, 1955), (1965, 1993)]:
    for kind in ("all", "sharp", "coarse"):
        rows = [p for p in usable if a <= p["year"] < b and (kind == "all" or p["sharp"] == (kind == "sharp"))]
        if len(rows) < 40 or (kind != "all" and (a, b) not in ((1885, 1955), (1965, 1993))):
            continue
        d = depths(prepare(rows), FACTOR)
        c = depths(prepare(rows, True), FACTOR, draws=60)
        RESULT[a, b, kind] = d
        print(f"  {a}-{b} {kind:6} {len(rows):4} plates: main {d[0]:+.2f} +- {d[2]:.2f} ({d[4][0]} eclipses), second {d[1]:+.2f} +- {d[3]:.2f} ({d[4][1]}); against the neighbours {c[0]:+.2f}, {c[1]:+.2f}")
        out.append([f"Harvard plates, {kind}", a, b, len(rows), f"{d[0]:.3f}", f"{d[2]:.3f}", d[4][0], f"{d[1]:.3f}", f"{d[3]:.3f}", d[4][1], f"{c[0]:.3f}", f"{c[1]:.3f}", ""])
for a, b in ERAS[:5]:
    d = RESULT[a, b, "all"]
    check(f"{a}-{b}: today's main eclipse is excluded by (errors)", (READ * MAIN - d[0]) / d[2], 4, 99, 1)
    check(f"{a}-{b}: today's second eclipse is excluded by (errors)", (READ * SECOND - d[1]) / d[3], 4, 99, 1)
d = RESULT[1965, 1993, "all"]
check("1965-1993: main eclipse over its error", d[0] / d[2], 3, 9, 1)
check("1965-1993: second eclipse over its error", d[1] / d[3], 3, 9, 1)
base = [p for p in usable if 1965 <= p["year"] < 1993]
mid = median([p["fainter"] for p in base])
deep = [p["fainter"] - mid for p in base if min(abs(wrap((p["t"] - T0) / PERIOD)), abs(wrap((p["t"] - T0) / PERIOD - 0.5))) < 0.035]
clear = [p["fainter"] - mid for p in base if min(abs(wrap((p["t"] - T0) / PERIOD)), abs(wrap((p["t"] - T0) / PERIOD - 0.5))) > 0.09]
print(f"  1965-1993, within an hour of mid-eclipse: {sum(x > median(clear) for x in deep)} of {len(deep)} plates are fainter than normal, median {median(deep) - median(clear):.2f} mag")


def faint(a, b):
    """Plates at least 0.2 mag too faint or too bright within 75 minutes of mid-eclipse and away from the eclipses, today's clock."""
    rows = [(min(abs(wrap((p["t"] - T0) / PERIOD)), abs(wrap((p["t"] - T0) / PERIOD - 0.5))), p["fainter"]) for p in usable if a <= p["year"] < b]
    level = median([x for q, x in rows if q > 0.1])
    near, away = [x - level for q, x in rows if q < 75 / 1440 / PERIOD], [x - level for q, x in rows if q > 0.1]
    return sum(x > 0.2 for x in near), len(near), sum(x > 0.2 for x in away), len(away), sum(x < -0.2 for x in away), away


def no_clock(a, b, main, second, away, draws=300):
    """Number of faint plates when eclipses are added to plates drawn from those outside the eclipses; no clock enters the count."""
    ph, rng, n = [(p["t"] - T0) / PERIOD for p in usable if a <= p["year"] < b], random.Random(5), []
    for _ in range(draws):
        v = [rng.choice(away) + main * dip(q) + second * dip(q - 0.5) for q in ph]
        level = median(v)
        n.append(sum(x - level > 0.2 for x in v))
    return sorted(n)


for a, b in ((1885, 1955), (1965, 1993)):
    f = faint(a, b)
    v = [p["fainter"] for p in usable if a <= p["year"] < b]
    level = median(v)
    seen, bright = sum(x - level > 0.2 for x in v), sum(x - level < -0.2 for x in v)
    none, full = no_clock(a, b, 0, 0, f[5]), no_clock(a, b, READ * MAIN, READ * SECOND, f[5])
    print(f"  {a}-{b}: 0.2 mag or more too faint near mid-eclipse {f[0]} of {f[1]}, outside {f[2]} of {f[3]} ({f[4]} too bright)")
    print(f"    all plates, no clock: {seen} faint, {bright} bright; expected faint without eclipses {median(none):.0f} ({none[7]} to {none[-8]}), with today's {median(full):.0f} (95% between {full[7]} and {full[-8]})")
    if a == 1885:
        check("  share of faint plates near mid-eclipse over that outside", f[0] / f[1] / (f[2] / f[3]), 0.5, 1.4)
        check("  faint plates seen over the lowest number expected with today's eclipses", seen / full[0], 0, 0.95)
    else:
        check("  share of faint plates near mid-eclipse over that outside", f[0] / f[1] / (f[2] / f[3]), 4, 30, 1)

print("   Known binaries within 5 degrees, on plates that also hold this star")
near = [r for r in table("same_plates.csv") if r["star"] != "NSVS 1908490"]
check("  binaries", len({r["star"] for r in near}), 11, 11, 0)
check("  lowest depth on the plates over depth in Gaia, any era", min(float(r["depth"]) / float(r["gaia_main_depth"]) for r in near), 0.4, 0.6)
check("  lowest depth over its error", min(float(r["depth"]) / float(r["error"]) for r in near), 5, 9, 1)
mine = [r for r in table("same_plates.csv") if r["star"] == "NSVS 1908490"]
check("  NSVS 1908490, highest of the eras before 1955", max(float(r["depth"]) / float(r["gaia_main_depth"]) for r in mine if r["from_year"] != "1965"), 0.1, 0.2)

print("4. Harvard plates, 1885-1955: any other clock, also a slowly drifting one")
tops = []
for a, b in ERAS[:5]:
    data = prepare(sorted((p for p in usable if a <= p["year"] < b), key=lambda p: p["t"]))
    z = any_clock(data, 60, (-0.3, -0.15, 0.0, 0.15, 0.3))
    tops.append(max(z[1] + 1.645 * FACTOR * z[2], 0.10 if a == 1943 else 0))      # 1943-1955: 0.10 from a test with planted dips (README)
    print(f"  {a}-{b}: strongest pair of dips {z[1]:.3f} +- {z[2] * FACTOR:.3f} mag, at most {tops[-1]:.2f} (95%)")
    for row in out:
        if row[0].endswith("all") and row[1:3] == [a, b]:
            row[-1] = f"{tops[-1]:.3f}"
check("smallest and", min(tops), 0.05, 0.10)
check("largest limit of a single era", max(tops), 0.10, 0.17)
data = prepare(sorted((p for p in usable if p["year"] < 1955), key=lambda p: p["t"]))
z = any_clock(data, 40, [k / 8 for k in range(-8, 9)])
check("1885-1955 on one clock: strongest pair of dips (mag)", z[1], 0.02, 0.05, 3)
print(f"  error {z[2] * FACTOR:.3f}; today's eclipses would give {PAIR:.2f} mag")


def shuffled(data, ppm, drifts, draws, rng):
    """Signal over error of the strongest pair of dips: real dates, shuffled dates, shuffled dates with today's eclipses added."""
    empty, full = [], []
    mid, half = (data[0][0] + data[-1][0]) / 2, (data[-1][0] - data[0][0]) / 2
    for k in range(draws):
        v = [x[1:] for x in data]
        rng.shuffle(v)
        empty.append(any_clock([(x[0], m, w) for x, (m, w) in zip(data, v)], ppm, drifts)[0])
        if k % 3 == 0:
            start, off, slow, added = rng.random(), rng.uniform(-ppm, ppm) * 0.8e-6, rng.uniform(min(drifts), max(drifts)) * 0.8, []
            for x, (m, w) in zip(data, v):
                p = (x[0] - mid) / PERIOD * (1 + off) + slow * ((x[0] - mid) / half) ** 2 + start
                added.append((x[0], m + READ * MAIN * dip(p) + READ * SECOND * dip(p - 0.5), w))
            full.append(any_clock(added, ppm, drifts)[0])
    empty.sort()
    return f"real {any_clock(data, ppm, drifts)[0]:.1f}; shuffled: median {median(empty):.1f}, 95% below {empty[int(0.95 * len(empty))]:.1f}; with today's eclipses at least {min(full):.1f}"


if "--shuffle" in sys.argv:
    rng = random.Random(4)
    for a, b in ERAS[:5] + [(1965, 1993)]:
        part = prepare(sorted((p for p in usable if a <= p["year"] < b), key=lambda p: p["t"]))
        print(f"  {a}-{b}: " + shuffled(part, 60, (-0.3, -0.15, 0.0, 0.15, 0.3), 60, rng))
    print("  1885-1955: " + shuffled(data, 40, [k / 8 for k in range(-8, 9)], 40, rng))

print("5. Brightness and neighbours")
for a, b in ERAS:
    v = {k: [p["mag"] for p in usable if a <= p["year"] < b and p["sharp"] == (k == "sharp")] for k in ("sharp", "coarse")}
    print(f"  {a}-{b}: " + ", ".join(f"{k} {median(x):.2f} ({len(x)})" for k, x in v.items() if len(x) >= 25))
light = [10 ** (-0.4 * (float(r["bp"]) - 11.6006)) for r in table("neighbours.csv") if float(r["arcsec"]) < 30]
check("light of the neighbours within 30 arcsec over that of the star, blue", sum(light), 0.12, 0.20)


def light_ratio(seen):
    return (1 - 10 ** (-0.4 * PAIR)) / (1 - 10 ** (-0.4 * seen))


print(f"  to hide today's eclipses down to {max(tops):.2f} mag the star would have to be {2.5 * math.log10(light_ratio(max(tops))):.1f} mag brighter, down to {z[1]:.2f} mag {2.5 * math.log10(light_ratio(z[1])):.1f} mag")

print("6. Tilt, rough: two equal, equally bright round stars")
RADII = float(listed["nss_two_body_orbit", "r_sphere_sum"])


def model(tilt):
    x = math.cos(math.radians(tilt)) / RADII
    return 0.0 if x >= 1 else -2.5 * math.log10(1 - (math.acos(x) - x * math.sqrt(1 - x * x)) / math.pi)


def tilt_for(depth):
    lo, hi = 50.0, 90.0
    for _ in range(50):
        lo, hi = ((lo + hi) / 2, hi) if model((lo + hi) / 2) < depth else (lo, (lo + hi) / 2)
    return lo


TODAY = float(listed["nss_two_body_orbit", "inclination"])
check(f"depth at the tilt that Gaia DR4 lists ({TODAY} degrees)", model(TODAY), 0.27, 0.34)
print(f"  eclipses vanish below {math.degrees(math.acos(RADII)):.0f} degrees")
check("tilt for the strongest dips allowed in 1943-1955", tilt_for(tops[4] / READ), 60, 70, 1)
check("tilt for the depth measured in 1965-1993", tilt_for((d[0] + d[1]) / 2 / READ), 68, 77, 1)

print("7. One swing of a tipping orbit, rough: cos(tilt) follows a sine through time")
POINTS = [((a + b) / 2, (RESULT[a, b, "all"][0] + RESULT[a, b, "all"][1]) / 2 / READ, math.hypot(RESULT[a, b, "all"][2], RESULT[a, b, "all"][3]) / 2 / READ) for a, b in ERAS]
POINTS += [(2013.95, 0.30, 0.03), (2017, PAIR / READ, 0.008), (2022.9, PAIR / READ, 0.006), (2024.9, PAIR / READ + (tess[85, "small", "main"] - tess[58, "small", "main"] + tess[85, "small", "second"] - tess[58, "small", "second"]) / 2, 0.006)]


def depth_at(c):
    x = abs(c) / RADII
    return 0.0 if x >= 1 else -2.5 * math.log10(1 - (math.acos(x) - x * math.sqrt(1 - x * x)) / math.pi)


def misfit(turn, mean, half, top):
    if mean + half > 1 or mean - half < -1 or half < 0:
        return 1e9
    return sum(((d - depth_at(mean - half * math.cos(2 * math.pi * (y - top) / turn))) / e) ** 2 for y, d, e in POINTS)


swing = {}
for turn in (100, 150, 200, 300, 400, 600, 1000, 1500):
    starts = sorted((misfit(turn, m / 20, h / 20, t), m / 20, h / 20, t) for m in range(-2, 18) for h in range(1, 18) for t in range(1950, 2100, 10))[:12]
    best = (1e9,)
    for s in starts:
        step = [0.03, 0.03, 6.0]
        for _ in range(60):
            moved = False
            for k in range(3):
                for sign in (1, -1):
                    q = list(s[1:])
                    q[k] += sign * step[k]
                    v = misfit(turn, *q)
                    if v < s[0]:
                        s, moved = (v, *q), True
            if not moved:
                step = [x / 2 for x in step]
        best = min(best, s)
    swing[turn] = best
    print(f"  full turn {turn:4} years: chi-square {best[0]:.1f} for 11 depths, largest tilt {math.degrees(math.acos(max(best[1] - best[2], 0))):.0f} degrees around {best[3]:.0f}, smallest {math.degrees(math.acos(min(1, best[1] + best[2]))):.0f}")
check("chi-square of the best swing (8 degrees of freedom)", min(v[0] for v in swing.values()), 1, 15, 1)
check("  of a turn of 100 years", swing[100][0], 25, 1e9, 1)


def full_turn(mass, days, angle, pair=16.0):
    """Years in which a third star turns the axis of the pair once around (quadrupole formula, round orbits)."""
    a1, a2 = (pair * (PERIOD / 365.25) ** 2) ** (1 / 3), ((pair + mass) * (days / 365.25) ** 2) ** (1 / 3)
    inner, outer = pair / 4 * math.sqrt(pair * a1), pair * mass / (pair + mass) * math.sqrt((pair + mass) * a2)
    j = math.radians(angle)
    total = math.sqrt(inner ** 2 + outer ** 2 + 2 * inner * outer * math.cos(j))
    return 4 / 3 * (pair + mass) / mass * days ** 2 / PERIOD / math.cos(j) * outer / total / 365.25


print("  third stars for a full turn of 200 to 400 years, angles of 15 to 75 degrees")
for mass in (1, 2, 8):
    fits = [d for d in range(20, 500) for angle in (15, 30, 45, 60, 75) if 200 <= full_turn(mass, d, angle) <= 400]
    print(f"    {mass} suns: {min(fits)} to {max(fits)} days")
check("  a third star of 2 suns in 100 days at 45 degrees: full turn in years", full_turn(2, 100, 45), 200, 400, 0)

out.append(["Gaia DR4, model of all visits", 2014, 2020, 126, f"{MAIN:.3f}", "0.008", "", f"{SECOND:.3f}", "0.004", "", "", "", ""])
for s, y in ((58, 2022.9), (85, 2024.9)):
    out.append([f"TESS sector {s}", y, y, "", f"{tess[s, 'small', 'main']:.3f}", "0.005", "", f"{tess[s, 'small', 'second']:.3f}", "0.005", "", "", "", ""])
with open(HERE / "depth_per_era.csv", "w", newline="", encoding="utf-8") as f:
    w = csv.writer(f, lineterminator="\n")
    w.writerow("source,from_year,to_year,plates,main_depth_mag,main_error,main_eclipses_covered,second_depth_mag,second_error,second_eclipses_covered,main_against_neighbours,second_against_neighbours,limit_any_clock_95".split(","))
    w.writerows(out)
print("ALL CHECKS PASSED" if not bad else f"{bad} CHECKS FAILED")
raise SystemExit(bool(bad))
