"""Recomputes the numbers quoted in the entry from the tables next to this file. Standard library only, a few seconds.

Exit code 0 only if all quoted values are reproduced. Magnitudes in neighbours.csv are AB values of the light inside a circle of 2 pixels (0.11 arcsec); only differences are used."""
import csv, math, sys
from pathlib import Path
from statistics import median

HERE = Path(__file__).resolve().parent
bad = 0


def rows(name):
    with open(HERE / name, newline="") as f:
        return list(csv.DictReader(f))


def check(label, value, lo, hi):
    global bad
    ok = lo <= value <= hi
    bad += not ok
    print(f"{'ok  ' if ok else 'FAIL'} {label}: {value:.3f}  (expected {lo} to {hi})")
    return value


def mad(v):
    m = median(v)
    return 1.4826 * median(abs(x - m) for x in v)


def line(pts):
    """straight line y = a + b x with outliers dropped step by step; returns a, b, scatter"""
    use = pts
    for _ in range(12):
        mx, my = sum(p[0] for p in use) / len(use), sum(p[1] for p in use) / len(use)
        b = sum((x - mx) * (y - my) for x, y in use) / sum((x - mx) ** 2 for x, y in use)
        a = my - b * mx
        s = mad([y - a - b * x for x, y in use])
        use = [p for p in pts if abs(p[1] - a - b * p[0]) < 3 * s + 0.02]
    return a, b, s


N = [{k: (v if k == "star" else float(v) if v else None) for k, v in r.items()} for r in rows("neighbours.csv")]
star = next(r for r in N if r["star"])
rest = [r for r in N if not r["star"] and r["f213_oct08"] < 21.3 and r["nearest_other_star_arcsec"] > 0.27]

# 1. the change between 7/8 and 19/20 October
ch = {}
for f, a, b in (("2.1", "f213_oct08", "f213_oct19"), ("1.8", "f184_oct07", "f184_oct20")):
    d = [r[b] - r[a] for r in rest if None not in (r[a], r[b]) and r[a] < 20.8]
    z = median(d)
    ch[f] = check(f"change at {f} micron against {len(d)} neighbours (scatter {mad(d):.3f}), mag", star[b] - star[a] - z, -2.95, -2.75)
M = rows("change_by_method.csv")
m213, m184 = [float(r["change_f213_mag"]) for r in M], [float(r["change_f184_mag"]) for r in M]
c213 = check(f"2.1 micron, middle of {len(M)} methods, mag", median(m213), -2.95, -2.85)
check("smallest change at 2.1 micron, mag", max(m213), -2.8, -2.75)
check("largest change at 2.1 micron, mag", min(m213), -3.0, -2.9)
c184 = check("1.8 micron, middle, mag", median(m184), -2.85, -2.75)
check("times brighter at 2.1 micron", 10 ** (-0.4 * c213), 13.5, 15)
check("times brighter at 1.8 micron", 10 ** (-0.4 * c184), 12.5, 14)
T = rows("test_stars.csv")
err = {}
for f in ("f213", "f184"):
    v = [float(r[f + "_circle_2px"]) for r in T]
    err[f] = check(f"error of the faint level from {len(v)} test stars, {f}, mag", 1.0857 * mad(v) / median(v), 0.06, 0.11)
q = [float(r["f184_circle_2px"]) / float(r["f213_circle_2px"]) for r in T]
check("the same for the colour, mag", 1.0857 * mad(q), 0.03, 0.05)
col = check("colour change, 1.8 minus 2.1 micron (plus = redder), middle of the methods, mag", median(b - a for a, b in zip(m213, m184)), 0.08, 0.12)
d = [(r["f184_oct20"] - r["f213_oct19"]) - (r["f184_oct07"] - r["f213_oct08"]) for r in rest if None not in (r["f184_oct20"], r["f213_oct19"], r["f184_oct07"])]
cs = check(f"scatter of the colour change of {len(d)} neighbours, mag", mad(d), 0.03, 0.065)

# 2. 12 October, from three other filters and the colour of 7/8 October
x0 = star["f184_oct07"] - star["f213_oct08"]
for f, lo, hi in (("f158_oct12", -0.7, -0.5), ("f129_oct12", -0.75, -0.45), ("f106_oct12", -0.85, -0.3)):
    P = [(r["f184_oct07"] - r["f213_oct08"], r[f] - r["f213_oct08"]) for r in rest if r[f] is not None and r["f184_oct07"] is not None]
    a, b, s = line(P)
    check(f"change since 8 October from {f} ({len(P)} stars, scatter {s:.2f}), mag", star[f] - star["f213_oct08"] - a - b * x0, lo, hi)
    if f != "f158_oct12":
        P = [(r["f184_oct07"] - r["f213_oct08"], r[f] - r["f158_oct12"]) for r in rest if r[f] is not None and r["f158_oct12"] is not None]
        a, b, s = line(P)
        check(f"colour on 12 October, {f} minus f158, against steady stars (scatter {s:.2f}), mag", star[f] - star["f158_oct12"] - a - b * x0, -0.15, 0.15)

# 3. visible red light, 0.62 micron
zp = 31.4 - 2.5 * math.log10(71.1)
P = [(r["f129_oct12"] - r["f158_oct12"], zp - 2.5 * math.log10(r["f062_oct07_flux"]) - r["f213_oct08"]) for r in rest if r["f062_oct07_flux"] and r["f062_oct07_flux"] > 0.9 and r["f129_oct12"] and r["f158_oct12"]]
a, b, s = line(P)
own = zp - 2.5 * math.log10(star["f062_oct19_flux"]) - star["f213_oct19"]
check(f"0.62 against 2.1 micron on 19 October, minus {len(P)} neighbours of the same infrared colour (scatter {s:.2f}), mag (plus = fainter)", own - a - b * (star["f129_oct12"] - star["f158_oct12"]), 0.5, 1.6)
check("0.62 micron on 19 October, signal over noise (noise 0.45)", star["f062_oct19_flux"] / 0.45, 5.5, 7)

# 4. dust and hot light
check("clearing dust: change expected at 1.8 micron for the measured one at 2.1, mag", -c213 * (1.84 / 2.13) ** -1.6, 3.4, 4.2)
bb = lambda l, t: l ** -3 / (math.exp(14388 / (l * t)) - 1)
for t in (10000, 30000):
    f = lambda l: bb(l, 5500) + (10 ** (-0.4 * c213) - 1) * bb(2.13, 5500) / bb(2.13, t) * bb(l, t)
    check(f"hot light of {t} K added to a star of 5500 K, colour change 1.8 minus 2.1 micron, mag", -2.5 * math.log10(f(1.84) / bb(1.84, 5500) / (f(2.13) / bb(2.13, 5500))), -0.11, -0.05)

for t in (3000, 5000):
    f = lambda l: bb(l, 5500) + (10 ** (-0.4 * c213) - 1) * bb(2.13, 5500) / bb(2.13, t) * bb(l, t)
    check(f"cool light of {t} K added to a star of 5500 K, colour change (plus = redder), mag", -2.5 * math.log10(f(1.84) / bb(1.84, 5500) / (f(2.13) / bb(2.13, 5500))), 0.0, 0.14)

# 5. a simple lens: one lens, one star, steady speed. The error of the faint level (0.08 mag) is common to all points.
A = lambda u: (u * u + 2) / (u * math.sqrt(u * u + 4))
pts = [(12.24, -0.6, 0.15), (19.942, -2.89, 0.05), (20.024, -2.80, 0.05)]
fits = []
for i in range(46):
    te = 5 * 1.1 ** i
    for j in range(36):
        u0 = 0.001 * 1.15 ** j
        for k in range(161):
            t0 = 18 + 0.025 * k
            m0 = A(math.hypot(u0, (8.071 - t0) / te))
            r = [(-2.5 * math.log10(A(math.hypot(u0, (t - t0) / te)) / m0) - m, e) for t, m, e in pts]
            w = [1 / e ** 2 for _, e in r]
            z = sum(x / e ** 2 for x, e in r) / (sum(w) + 1 / 0.08 ** 2)
            fits.append((sum(((x - z) / e) ** 2 for x, e in r) + (z / 0.08) ** 2, te, u0, t0, A(math.hypot(u0, (19.942 - t0) / te))))
best = min(fits)[0]
ok = [f for f in fits if f[0] < best + 4]
check("lens fit, best chi-square", best, 0, 3)
check("earliest peak allowed (2 sigma), October day", min(f[3] for f in ok), 18.9, 19.4)
check("latest peak allowed, October day", max(f[3] for f in ok), 19.9, 20.6)
check("shortest time scale allowed, days", min(f[1] for f in ok), 8, 14)
check("largest closest approach allowed, Einstein radii", max(f[2] for f in ok), 0.03, 0.065)
check("smallest true magnification on 19 October", min(f[4] for f in ok), 15, 22)
gap = [-2.5 * math.log10(A(math.hypot(f[2], (20.024 - f[3]) / f[1])) / f[4]) for f in ok]
check("fading of a fitting lens between the two bright images, largest, mag", max(gap), 0.1, 0.18)
check("the same, smallest (minus = still brightening), mag", min(gap), -0.1, 0.0)
# Rough number of lens changes of 2.8 mag or more between two dates 11.9 days apart, bright on either date. The peak must fall within
# 0.9 days of a date. Stars: 60 to 100 million (faint ones included). Rate per star and year: 1e-5 to 5e-5 (extrapolated). Time scale: 10 to 30 days.
r = 11.9 / 10 ** (0.4 * 2.8)
number = lambda stars, rate, te: 2 * stars * rate / 365.25 * math.pi / 2 * r * r / te
check("lens events this strong in the area searched, low estimate", number(6e7, 1e-5, 30), 0.1, 0.4)
check("middle", number(8e7, 3e-5, 20), 0.3, 2)
check("high", number(1e8, 5e-5, 10), 2.5, 4.5)

# 6. place, exposures, brightness
P = rows("positions.csv")
check("largest distance of the star between images, arcsec", max(math.hypot(float(r["west_mas"]), float(r["north_mas"])) for r in P) / 1000, 0, 0.014)
E = rows("exposures.csv")
check("detectors on 7/8 October", len({r["detector"] for r in E if r["start_utc"] < "2026-10-09"}), 2, 2)
check("detectors on 12 October", len({r["detector"] for r in E if "2026-10-12" in r["start_utc"]}), 3, 3)
check("detectors on 19/20 October", len({r["detector"] for r in E if r["start_utc"] > "2026-10-19"}), 1, 1)
P = rows("same_pixels_before.csv")
for f in ("F213", "F184"):
    v = {w: [float(r["brightest_pixel_within_2px_mjy_sr"]) for r in P if r["filter"] == f and r["star_in_field"] == w] for w in ("yes", "no")}
    check(f"{f}: brightest light on the same pixels in the {len(v['no'])} exposures before, share of the star's peak", max(v["no"]) / v["yes"][0], 0, 0.021)
P = rows("shape.csv")
check("ratio of long to short axis of the star, largest of seven images", max(float(r["star_axis_ratio"]) for r in P), 1, 1.09)
check("the same minus the middle of its neighbours, largest", max(float(r["star_axis_ratio"]) - float(r["neighbours_axis_ratio_median"]) for r in P), -0.1, 0.02)
check("normal level, 2.1 micron, full light, AB", 16.49 - c213, 19.3, 19.5)
check("normal level, VISTA Ks scale", 16.49 - c213 - 2.03, 17.2, 17.5)
mk = 16.49 - 2.03 - 14.5 - 0.6          # bulge distance 8 kpc, about 0.6 mag of dust at 2.1 micron
check("an ordinary dwarf nova (absolute +3 at 2.1 micron, bright end) at 8 kpc would be fainter by a factor of", 10 ** (0.4 * (3 - mk)), 20, 40)
check("the same at 5 kpc", 10 ** (0.4 * (3 - mk - 5 * math.log10(8 / 5))), 8, 15)
print("all quoted values reproduced" if not bad else f"{bad} value(s) not reproduced")
sys.exit(1 if bad else 0)
