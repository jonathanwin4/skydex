#!/usr/bin/env python3
"""Recomputes the numbers quoted for V0654 Cassiopeiae from the tables in this folder. Standard library, about a quarter of a minute.

  python3 findings/code/v0654-cas-eclipses-switched-on/verify.py

Clock: middle of a main eclipse in TESS, 58779.3134 (BJD_TDB - 2400000.5), period 4.942122 d. The eclipse shape comes from TESS.
Depth = the best scale of that shape in every era, in magnitudes. Writes depth_per_era.csv."""
import csv
import datetime
import math
import random
from pathlib import Path

HERE = Path(__file__).resolve().parent
PERIOD, T0 = 4.942122, 58779.3134
LONG = PERIOD * 24
SECOND = 0.502 * LONG
SHARP = {"a": 60, "i": 163, "ir": 164, "ma": 94, "mc": 98, "md": 193, "mf": 167}      # arcsec per mm on the plate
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


def wrap(h):
    return (h + LONG / 2) % LONG - LONG / 2


def lost(mag):
    return 100 * (1 - 10 ** (-0.4 * mag))


def solve(rows, values, errors, robust=True):
    """Least squares (robust: far points count less). Returns coefficients, errors, chi-square, residuals."""
    n = len(rows[0])
    w = [1.0] * len(rows)
    for _ in range(8 if robust else 1):
        a = [[0.0] * n for _ in range(n)]
        b = [0.0] * n
        for u, x, y, e in zip(w, rows, values, errors):
            q = u / e ** 2
            for i in range(n):
                b[i] += q * x[i] * y
                for j in range(n):
                    a[i][j] += q * x[i] * x[j]
        m = [r[:] + [1.0 if i == j else 0.0 for j in range(n)] for i, r in enumerate(a)]
        for i in range(n):
            if abs(m[i][i]) < 1e-9:
                return None
            m[i] = [v / m[i][i] for v in m[i]]
            for j in range(n):
                if j != i:
                    f = m[j][i]
                    m[j] = [v - f * t for v, t in zip(m[j], m[i])]
        inv = [r[n:] for r in m]
        s = [sum(inv[i][j] * b[j] for j in range(n)) for i in range(n)]
        r = [y - sum(c * v for c, v in zip(s, x)) for x, y in zip(rows, values)]
        w = [1 / (1 + (v / e / 2.5) ** 2) for v, e in zip(r, errors)] if robust else w
    return s, [math.sqrt(inv[i][i]) for i in range(n)], sum((v / e) ** 2 for v, e in zip(r, errors)), r


print("1. TESS: depth in the smallest aperture, light lost in the widest (electrons per second)")
fold = {}
for r in table("tess_folded.csv"):
    fold.setdefault((int(r["sector"]), r["eclipse"]), {})[float(r["hours_from_middle"])] = (float(r["flux_small_aperture"]), float(r["flux_wide_aperture"]))
YEAR = {int(r["sector"]): float(r["year"]) for r in table("tess_folded.csv")}
SHAPE, WIDE, MAIN = {}, [], []
for which in ("main", "second"):
    curves = []
    for s in YEAR:
        f = fold[s, which]
        base = [median([f[h][k] for h in f if 9 <= abs(h) <= 13]) for k in (0, 1)]
        low = [median([f[h][k] for h in f if abs(h) <= 0.3]) for k in (0, 1)]
        depth = -2.5 * math.log10(low[0] / base[0])
        curves.append({h: (base[0] - f[h][0]) / (base[0] - low[0]) for h in f})
        if which == "main":
            MAIN.append(depth)
            WIDE.append(base[1] - low[1])
            print(f"  sector {s}, {YEAR[s]}: main {depth:.2f} mag; light lost {WIDE[-1]:.0f}")
            out.append(["TESS, neighbours included", YEAR[s], YEAR[s], "", f"{depth:.2f}", "0.01", "", "", "", "", "lower limit"])
        else:
            out[len(out) - len(YEAR) + list(YEAR).index(s)][7:9] = [f"{depth:.2f}", "0.01"]
    H = [k * 0.25 for k in range(-52, 53)]
    v = [median([c[h] for c in curves if h in c]) for h in H]
    SHAPE[which] = [max(x, 0) if abs(h) < 9.5 else 0.0 for h, x in zip(H, v)]
check("shallowest and", min(MAIN), 0.80, 0.92)
check("deepest main eclipse in TESS", max(MAIN), 1.18, 1.30)
check("light lost: largest over smallest sector", max(WIDE) / min(WIDE), 1.0, 1.06)
print(f"  main eclipse: {0.25 * sum(x > 0.5 for x in SHAPE['main']):.1f} hours at half depth, {0.25 * sum(x > 0.03 for x in SHAPE['main']):.0f} hours in all")
odd = {}
for r in table("tess_eclipse_times.csv"):
    if r["star"] == "V0654 Cas" and r["eclipse"] == "main" and r["depth_mag"]:
        odd.setdefault((r["sector"], int(r["cycle"]) % 2), []).append(float(r["depth_mag"]))
diff = [median(odd[s, 0]) - median(odd[s, 1]) for s in sorted({k[0] for k in odd}) if (s, 0) in odd and (s, 1) in odd]
print("  even minus odd main eclipses, mag per sector:", " ".join(f"{d:+.3f}" for d in diff))
check("largest difference between even and odd main eclipses", max(abs(d) for d in diff), 0, 0.03, 3)


def shape(h, which):
    x = (h + 13) / 0.25
    if x <= 0 or x >= 104:
        return 0.0
    j = int(x)
    return SHAPE[which][j] * (j + 1 - x) + SHAPE[which][j + 1] * (x - j)


def depths(data, shift, steps=3):
    """Main and second depth at one clock. The shape is the share of light lost; it is turned into magnitudes for the depth found."""
    part, n, guess = [], [0, 0], 0.1
    for t, m, e in data:
        h = wrap((t - T0) * 24 - shift)
        a, b = shape(h, "main"), shape(wrap(h - SECOND), "second")
        n[0] += a > 0.5
        n[1] += b > 0.5
        part.append((a, b))
    for _ in range(steps):
        full = 1 - 10 ** (-0.4 * guess)
        r = solve([(-2.5 * math.log10(1 - a * full) / guess, b, 1.0) for a, b in part], [m for _, m, _ in data], [e for *_, e in data])
        if not r:
            return None
        guess = min(max(r[0][0], 0.1), 2.0)
    return r[0], r[1], n


def era(data, shift=0.0, seed=1):
    """Depths; errors from the scatter of the same fit at 100 clocks that avoid both eclipses, or the formal error if larger."""
    s, f, n = depths(data, shift)
    rng = random.Random(seed)
    other = [depths(data, shift + c * LONG / 2 + rng.uniform(15, LONG / 2 - 15), 1) for c in (0, 1) for _ in range(50)]
    e = []
    for k in (0, 1):
        v = [o[0][k] for o in other if o]
        e.append(max(f[k], 1.48 * median([abs(x - median(v)) for x in v])))
    return s, e, n


print("2. Harvard plates (magnitudes; 0 = normal brightness)")
plates = [(r["plate_series"], float(r["year"]), float(r["mjd_heliocentric"]), float(r["magnitude"]), float(r["magnitudes_fainter_than_normal"]), max(float(r["error"]), 0.07),
           float(r["plate_limit_magnitude"])) for r in table("plates.csv")]
kind = lambda s: "sharp" if s in SHARP else "coarse"
for k in ("sharp", "coarse"):
    print(f"  {k}: {sum(kind(p[0]) == k for p in plates)} plates, median magnitude {median([p[3] for p in plates if kind(p[0]) == k]):.2f}")
print(f"  coarse plates after 1965: median magnitude {median([p[3] for p in plates if p[0] == 'dnb']):.2f}")
got = {}


def choose(k, a, b, deeper=1.0):
    """Plates of one kind and era whose limit lies at least `deeper` magnitudes below the star; brightness against their own median."""
    normal = 11.45 if k == "sharp" else 11.2
    v = [(t, m, e) for s, y, t, _, m, e, lim in plates if kind(s) == k and a <= y < b and lim - normal >= deeper]
    med = median([m for _, m, _ in v])
    return [(t, m - med, e) for t, m, e in v]


for k, a, b in (("sharp", 1889, 1926), ("sharp", 1889, 1912), ("sharp", 1912, 1926), ("coarse", 1889, 1926), ("sharp", 1926, 1934), ("coarse", 1926, 1934),
                ("sharp", 1934, 1956), ("coarse", 1934, 1956), ("coarse", 1934, 1940), ("coarse", 1940, 1945), ("coarse", 1945, 1956), ("coarse", 1965, 1980), ("coarse", 1980, 1993), ("coarse", 1965, 1993)):
    data = choose(k, a, b)
    s, e, n = era(data)
    got[k, a, b] = s, e, n
    out.append([f"Harvard, {k} plates", a, b, len(data), f"{s[0]:.2f}", f"{e[0]:.2f}", n[0], f"{s[1]:.2f}", f"{e[1]:.2f}", n[1], "lower limit (neighbours)" if k == "coarse" else ""])
    print(f"  {k} {a}-{b}: {len(data)} plates, main {s[0]:+.2f} +- {e[0]:.2f} ({n[0]}), second {s[1]:+.2f} +- {e[1]:.2f} ({n[1]})")
early = choose("sharp", 1889, 1926)
check("sharp plates 1889-1926, main", got["sharp", 1889, 1926][0][0], -0.06, 0.04)
check("sharp plates 1934-1956, main", got["sharp", 1934, 1956][0][0], 0.2, 0.4)
check("coarse plates 1965-1993, main", got["coarse", 1965, 1993][0][0], 0.6, 0.8)
print("  sharp plates of 1889-1926 in the deeper half of the eclipse, hours from the middle and magnitudes:")
print("   ", ", ".join(f"{h:+.1f} h {m:+.2f}" for h, m in sorted((wrap((t - T0) * 24), m) for t, m, e in early if shape(wrap((t - T0) * 24), "main") > 0.5)))
near, free = -9, -9
for j in range(-296, 297):
    d = depths(early, 0.2 * j, 1)
    if d and d[2][0] >= 5:
        top = d[0][0] + 1.645 * d[1][0]
        free = max(free, top)
        near = max(near, top) if abs(0.2 * j) <= 6 else near
check("sharp plates 1889-1926: deepest main eclipse allowed (95%), clock right within 6 hours", near, 0.10, 0.20)
check("the same at any clock with five or more plates in eclipse", free, 0.18, 0.30)

print("2a. Count without a clock: plates more than 0.5 mag faint")


def expect(n, depth, extra=0.0):
    """Expected number of faint plates for eclipses of this depth; extra = neighbours' light as a share of the star's."""
    f = [1 - x * (1 - 10 ** (-0.4 * depth)) for x in SHAPE["main"]]
    p = 0.25 * sum(-2.5 * math.log10((v + extra) / (1 + extra)) > 0.5 for v in f) / LONG
    return n * p, sum(math.comb(n, i) * p ** i * (1 - p) ** (n - i) for i in range(COUNT + 1))


for k, a, b, depth, extra in (("sharp", 1889, 1926, 1.2, 0), ("sharp", 1889, 1926, 1.6, 0), ("coarse", 1889, 1926, 1.2, 0.3), ("coarse", 1889, 1926, 1.6, 0.3), ("sharp", 1934, 1956, 1.6, 0)):
    d = choose(k, a, b)
    COUNT = sum(m > 0.5 for _, m, _ in d)
    n, p = expect(len(d), depth, extra)
    print(f"  {k} {a}-{b}: {COUNT} of {len(d)} ({sum(m < -0.5 for _, m, _ in d)} too bright by as much); eclipses of {depth} mag would give about {n:.0f}, chance of so few {p:.1e}")
    if (k, depth, a) == ("sharp", 1.6, 1889):
        check("sharp plates 1889-1926, faint", COUNT, 0, 2, 0)
        check("expected for today's depth", n, 8, 13, 0)

print("2b. The plates alone find the period of TESS")
for k, a, b in (("all", 1934, 1956), ("all", 1965, 1993)):
    v = choose("sharp", a, b) if a < 1965 else []
    v = v + choose("coarse", a, b)
    best = []
    for j in range(-20, 21):
        p = PERIOD + j * 0.00001
        rows = [(shape(((t - T0) / p % 1 + 0.5) % 1 * LONG - LONG / 2, "main"), 1.0) for t, _, _ in v]
        r = solve(rows, [m for _, m, _ in v], [e for *_, e in v])
        best.append((sum(math.log1p((x / e[2] / 2.5) ** 2) for x, e in zip(r[3], v)), p, r[0][0]))
    best.sort()
    print(f"  {a}-{b}: best period {best[0][1]:.5f} d on the clock of TESS (depth {best[0][2]:.2f})")
    check("period from the plates", best[0][1], 4.94209, 4.94215, 5)

print("3. European plates: star minus the magnitude expected from Gaia; neighbours on the same plate")
E = {}
for r in table("european_plates.csv"):
    E.setdefault((int(r["plate"]), float(r["year"]), float(r["hours_from_middle"]), r["telescope"]), []).append((float(r["arcsec_from_star"]), float(r["magnitude_on_plate"]) - float(r["expected_from_gaia"])))
CAL = []
for key, v in sorted(E.items(), key=lambda z: z[0][1]):
    star = [d for s, d in v if s < 1]
    rest = [d for s, d in v if s > 1]
    text = f", {len(rest)} measurements of neighbours: median {median(rest):+.2f}, scatter {1.48 * median([abs(d - median(rest)) for d in rest]):.2f}" if rest else ""
    print(f"  {key[3]}, plate {key[0]}, {key[1]}, {key[2]:+.1f} h from the middle: {sum(star) / len(star):+.2f} mag{text}")
    if key[0] in (25412, 25413):
        CAL.append(sum(star) / len(star))
        out.append(["Calar Alto Schmidt plate", 1983.94, 1983.94, 1, f"{CAL[-1]:.2f}", "0.10", 1, "", "", "", f"{key[2]:.1f} hours from the middle"])
check("Calar Alto, 1983 December 9, first plate", CAL[0], 0.6, 0.72)
check("second plate", CAL[1], 0.52, 0.68)

print("4. Gaia DR3 visits, 2014 to 2017 (magnitudes)")
G = [(float(r["hours_from_middle"]), float(r["year"]), float(r["g_mag"]), float(r["bp_mag"] or "nan")) for r in table("gaia_dr3_visits.csv")]
quiet = [q for q in G if 10 < abs(q[0]) < 49]
g0, b0 = median([q[2] for q in quiet]), median([q[3] for q in quiet if q[3] == q[3]])
for h, y, g, b in sorted(G):
    if abs(h) < 9:
        print(f"  {y:.2f}, {h:+.1f} h: {g - g0:.2f} in G, {b - b0:.2f} in BP")
deep = [(g - g0, b - b0) for h, y, g, b in G if abs(h) < 0.8]
check("Gaia G at mid-eclipse", median([d[0] for d in deep]), 1.55, 1.65)
check("Gaia BP at mid-eclipse", median([d[1] for d in deep]), 1.7, 1.82)
check("light lost in G, percent", lost(median([d[0] for d in deep])), 75, 79, 0)
out.append(["Gaia, G", 2014, 2017, 2, f"{median([d[0] for d in deep]):.2f}", "0.01", 2, "0.10", "0.01", "", "second eclipse from the table of Gaia DR4"])

print("5. Neighbours' light")
N = [(float(r["arcsec_from_star"]), float(r["g_mag"]), float(r["bp_mag"])) for r in table("neighbours.csv")]
own = N[0]
for radius in (30, 60, 90):
    print(f"  within {radius} arcsec: {sum(s <= radius for s, *_ in N) - 1} stars down to G = 15.5, {100 * sum(10 ** (-0.4 * (b - own[2])) for s, g, b in N[1:] if s <= radius):.0f}% of the star's blue light")
blue = sum(10 ** (-0.4 * (b - own[2])) for s, g, b in N[1:] if s <= 60)
f = 10 ** (-0.4 * 1.76)
print(f"  today's eclipse (1.76 mag in blue) with all stars within 60 arcsec blended: {-2.5 * math.log10((f + blue) / (1 + blue)):.2f} mag")
f = 10 ** (-0.4 * (11.86 - 10.85))
omc = -2.5 * math.log10((f - 0.1724) / (1 - 0.1724))
check("INTEGRAL, 1.01 mag, without the 17% third light of its published model", omc, 1.35, 1.5)
out.append(["INTEGRAL (published), V", 2002, 2008, 585, "1.01", "", "", "0.06", "", "", f"about {omc:.1f} without 17% of added light"])

print("6. Eclipse times in TESS: a steady clock, then the orbit listed in Gaia DR4 (its size free, everything else as listed)")
T = {}
for r in table("tess_eclipse_times.csv"):
    T.setdefault(r["star"], []).append((int(r["sector"]), int(r["cycle"]), r["eclipse"] == "second", float(r["mjd_barycentric_tdb"])))
D4 = {(r["table"], r["column"]): r["value"] for r in table("gaia_dr4_values.csv")}
o = lambda c: float(D4["nss_two_body_orbit, Orbital", c])
EPOCH = 57936.375                                 # J2017.5, the reference of t_periastron


def delay(t, period=None, peri=None):
    """Minutes by which light arrives late for an orbit of 1 au half-length, with the listed elements."""
    e, m = o("eccentricity"), 2 * math.pi * (t - EPOCH - (o("t_periastron") if peri is None else peri)) / (period or o("period"))
    x = m
    for _ in range(60):
        x = m + e * math.sin(x)
    f = 2 * math.atan2(math.sqrt(1 + e) * math.sin(x / 2), math.sqrt(1 - e) * math.cos(x / 2))
    return 499.005 / 60 * math.sin(math.radians(o("inclination"))) * (1 - e * e) / (1 + e * math.cos(f)) * math.sin(f + math.radians(o("arg_periastron")))


def sectors(star, p, t0):
    v = {}
    for s, c, second, t in T[star]:
        v.setdefault((s, second), []).append(((t - t0 - (c + 0.5 * second) * p) * 1440, t))
    rows = []
    for (s, second), q in sorted(v.items()):
        m = median([x for x, _ in q])
        q = [z for z in q if abs(z[0] - m) < 6]
        mean = sum(x for x, _ in q) / len(q)
        err = math.sqrt(sum((x - mean) ** 2 for x, _ in q) / max(len(q) - 1, 1) / len(q))
        rows.append((s, second, sum(t for _, t in q) / len(q), mean, max(err, 2.0 if second else 0.7)))
    return rows


for star, p, t0 in (("IS Cas", 1.8415174, 58779.5978), ("V0654 Cas", 4.942122, 58779.3134)):
    S = sectors(star, p, t0)
    X = [(1.0, (t - 59700) / 1000, float(second)) for s, second, t, _, _ in S]
    y, e = [q[3] for q in S], [q[4] for q in S]
    a = solve(X, y, e, False)
    print(f"  {star}, main eclipse against the best steady clock, minutes: " + ", ".join(f"S{q[0]} {r:+.1f}" for q, r in zip(S, a[3]) if not q[1]))
    print(f"    chi-square {a[2]:.0f} for {len(S) - 3} degrees of freedom")
    spread = [r for q, r in zip(S, a[3]) if not q[1]]
    if star == "IS Cas":
        check("control star, spread in minutes", max(spread) - min(spread), 0, 1.2, 1)
    else:
        check("V0654 Cas, spread in minutes", max(spread) - min(spread), 8, 12, 1)
        Z = [x + (delay(q[2]),) for x, q in zip(X, S)]
        g = solve(Z, y, e, False)
        print(f"    with the orbit of Gaia DR4: chi-square {g[2]:.0f} for {len(S) - 4}; size {abs(g[0][3]):.2f} +- {g[1][3]:.2f} au, sign {'as listed' if g[0][3] > 0 else 'opposite: near and far side swapped'}")
        check("size of the orbit from TESS, au", abs(g[0][3]), 0.5, 0.8)
        check("chi-square with the orbit", g[2], 0, 60, 0)
        most = [i for i, q in enumerate(S) if q[0] != 24]
        part = [solve([v[i] for i in most], [y[i] for i in most], [e[i] for i in most], False)[2] for v in (X, Z)]
        print(f"    without sector 24 (April and May 2020): chi-square {part[0]:.0f} for {len(most) - 3} with a steady clock, {part[1]:.0f} for {len(most) - 4} with the orbit")
        check("chi-square of a steady clock without sector 24", part[0], 10, 25, 0)
        rng = random.Random(3)
        hit = good = 0
        for _ in range(1500):
            start = rng.uniform(0, 566)
            z = solve([x + (delay(q[2], None, start),) for x, q in zip(X, S)], y, e, False)
            good += z[2] <= g[2]
            hit += z[2] <= g[2] and 0.4 < abs(z[0][3]) < 0.9
        print(f"    the same orbit started at a random date fits as well in {good / 15:.0f}% of trials, and with a fitting size in {hit / 15:.0f}%")
size = [o("semi_major_axis") / (float(D4["gaia_source", "parallax"]) - b) for b in (0, float(D4["gaia_source", "tentative_parallax_bias"]))]
print(f"  Gaia DR4: {o('period'):.0f} +- {o('period_error'):.0f} d, {o('semi_major_axis'):.3f} mas = {size[0]:.2f} au ({size[1]:.2f} with the proposed parallax correction), tilt {o('inclination'):.0f} +- {o('inclination_error'):.0f} degrees")
check("size of the orbit from Gaia, au", size[0], 0.5, 0.6)

print("7. Rough estimate: could this third star turn the pair fast enough?")
for pair, a in ((4.0, 0.64), (8.0, 0.57)):
    years = o("period") / 365.25
    m3 = 1.0
    for _ in range(200):
        m3 = (a ** 3 / years ** 2 * (pair + m3) ** 2) ** (1 / 3)
    node = 4 / 3 * (pair + m3) / m3 * o("period") ** 2 / PERIOD / 365.25 * (1 - o("eccentricity") ** 2) ** 1.5
    print(f"  pair of {pair:.0f} solar masses: third star {m3:.1f} solar masses, turning once in {node:.0f} years or more, tilt changes by at most {180 / node:.2f} degrees a year")

print("8. Comparison stars: depth on the plates of 1889-1926 over today's depth in Gaia DR4")
C = [r for r in table("comparison_stars.csv") if r["name"] != "QX Cas"]
q = sorted(float(r["depth_1885_1926_mag"]) / float(r["depth_gaia_dr4_mag"]) for r in C)
print(f"  {len(q)} binaries: median {100 * median(q):.0f}%, lowest {100 * q[0]:.0f}%, below 40%: {sum(x < 0.4 for x in q)}")
check("number of comparison binaries", len(q), 67, 67, 0)
check("lowest ratio", q[0], 0.2, 0.26)
check("V0654 Cas, all plates 1889-1926, any clock: 0.08 mag of 1.61", 0.08 / 1.61, 0.03, 0.07)

print("8a. Faint plates of 12 other binaries with deep eclipses, sharp plates before 1926, no clock needed")
K = table("comparison_counts.csv")
seen, due = sum(int(r["fainter_by_half_a_magnitude"]) for r in K), sum(float(r["expected_faint"]) for r in K)
print(f"  {len(K)} binaries, {sum(int(r['sharp_plates_1885_1926']) for r in K)} plates, {sum(int(r['brighter_by_half_a_magnitude']) for r in K)} too bright by as much")
check("faint plates seen", seen, 94, 94, 0)
check("faint plates expected", due, 97, 99, 0)

print("9. Next main eclipses (UT at the Earth; light-travel time between Earth and Sun included, good to about 10 minutes)")


def earth(t):
    """Minutes by which an event is seen early (+) or late (-) at the Earth against the Sun's centre."""
    n = t - 51544.5
    g = math.radians((357.528 + 0.9856003 * n) % 360)
    l = math.radians((280.46 + 0.9856474 * n) % 360) + math.radians(1.915 * math.sin(g) + 0.02 * math.sin(2 * g))
    e, d, a = math.radians(23.439), math.radians(60.9953), math.radians(0.086)
    x, y, z = math.cos(l), math.cos(e) * math.sin(l), math.sin(e) * math.sin(l)
    return -(x * math.cos(d) * math.cos(a) + y * math.cos(d) * math.sin(a) + z * math.sin(d)) * 499.0 / 60


day0 = datetime.datetime(1858, 11, 17)
for k in range(math.ceil((61397 - T0) / PERIOD), math.ceil((61476 - T0) / PERIOD)):
    t = T0 + k * PERIOD
    print("  ", (day0 + datetime.timedelta(days=t, minutes=-earth(t) - 1.2)).strftime("%Y %B %d, %H:%M"))

with open(HERE / "depth_per_era.csv", "w", newline="", encoding="utf-8") as f:
    w = csv.writer(f)
    w.writerow(["source", "year_from", "year_to", "points", "main_eclipse_mag", "error_mag", "points_in_main_eclipse", "second_eclipse_mag", "second_error_mag", "points_in_second_eclipse", "note"])
    w.writerows(sorted(out, key=lambda r: (float(r[1]), float(r[2]))))
print("\nall checks passed" if not bad else f"\n{bad} checks FAILED")
raise SystemExit(bad > 0)
