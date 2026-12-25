#!/usr/bin/env python3
"""Recomputes the numbers quoted for HD 319866 from the tables in this folder. Standard library, about a minute.

  python3 findings/code/hd-319866-eclipses-on-and-off/verify.py

Clock: middle of a main eclipse in TESS, 58639.72544 (BJD_TDB - 2400000.5), period 1.4442096 d. The eclipse shape comes from TESS
(2021 to 2025). Depth = the best scale of that shape in every survey and era. On the plates the eclipses of 1932 to 1967 come
3.1 hours early on this clock, so the plates are read 3.1 hours early; for the eras without eclipses the limits allow any clock."""
import csv
import math
import random
from pathlib import Path

HERE = Path(__file__).resolve().parent
PERIOD, T0, EARLY = 1.4442096, 58639.72544, -3.1
LONG = PERIOD * 24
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


print("1. TESS: depth of both eclipses in every sector (magnitudes, within 15 minutes of the middle)")
tess = [(int(r["sector"]), wrap((float(r["mjd_barycentric"]) - T0) * 24), float(r["magnitudes_fainter_than_normal"])) for r in table("tess_light_curve.csv")]
YEAR = {12: 2019.43, 39: 2021.44, 66: 2023.45, 91: 2025.32, 92: 2025.39, 93: 2025.46}
D = {}
for s in YEAR:
    D[s] = [median([m for q, h, m in tess if q == s and abs(abs(h) - c) < 0.25]) for c in (0, LONG / 2)]
    print(f"  sector {s}, {YEAR[s]}: main {D[s][0]:.3f}, second {D[s][1]:.3f} mag = {lost(D[s][0]):.0f} and {lost(D[s][1]):.0f} % of the light")
    out.append(["TESS", YEAR[s], YEAR[s], "", f"{D[s][0]:.3f}", "0.03", "", f"{D[s][1]:.3f}", "0.02", "", ""])
check("main eclipse 2019", D[12][0], 0.39, 0.45)
check("second eclipse 2019", D[12][1], 0.25, 0.29)
for s in (39, 66, 91, 92, 93):
    check(f"main eclipse, sector {s}", D[s][0], 0.53, 0.60)
    check(f"second eclipse, sector {s}", D[s][1], 0.32, 0.36)

# eclipse shape from the sectors 2021 to 2025, in steps of 0.1 hours, scaled to 1 at the middle
SHAPE = []
for c in (0, LONG / 2):
    v = [median([m for q, h, m in tess if q != 12 and abs(wrap(h - c) - k) < 0.13]) for k in [0.1 * j for j in range(-32, 33)]]
    base = (v[0] + v[-1]) / 2
    v = [max(x - base, 0) for x in v]
    SHAPE.append([x / max(v) for x in v])
    wide = 0.1 * sum(x > 0.5 for x in SHAPE[-1])
    print(f"  {'second' if c else 'main'} eclipse: {wide:.1f} hours long at half depth")
RATIO = 0.61                                   # second / main, TESS 2021 to 2025


def shape(h, which):
    """How deep the eclipse is h hours from its middle, 1 = middle."""
    x = (h + 3.2) / 0.1
    if x <= 0 or x >= 64:
        return 0.0
    j = int(x)
    return SHAPE[which][j] * (j + 1 - x) + SHAPE[which][j + 1] * (x - j)


def fit(points, columns):
    """Robust least squares: depth of each column plus a constant. points = (columns..., magnitude, error)."""
    n = columns + 1
    w = [1.0] * len(points)
    for _ in range(8):
        a = [[0.0] * n for _ in range(n)]
        b = [0.0] * n
        for u, p in zip(w, points):
            x = list(p[:columns]) + [1.0]
            q = u / p[-1] ** 2
            for i in range(n):
                b[i] += q * x[i] * p[-2]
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
        r = [(p[-2] - sum(s[i] * p[i] for i in range(columns)) - s[-1]) / p[-1] for p in points]
        w = [1 / (1 + (v / 2.5) ** 2) for v in r]
    return s[:columns], [math.sqrt(inv[i][i]) for i in range(columns)]


def depths(data, shift):
    """Main and second depth with the clock moved by shift hours; also the number of points in the deeper half of each eclipse."""
    p = []
    n = [0, 0]
    for t, m, e in data:
        h = wrap((t - T0) * 24 - shift)
        a, b = shape(h, 0), shape(wrap(h - LONG / 2), 1)
        n[0] += a > 0.5
        n[1] += b > 0.5
        p.append((a, b, m, e))
    r = fit(p, 2)
    return (r[0], r[1], n) if r else None


def era(data, shift, seed=1):
    """Depths, and errors from the scatter of the same fit at 120 clocks that avoid both eclipses."""
    s, f, n = depths(data, shift)
    rng = random.Random(seed)
    other = [depths(data, shift + c * LONG / 2 + rng.uniform(5, LONG / 2 - 5)) for c in (0, 1) for _ in range(60)]
    e = []
    for k in (0, 1):
        v = [o[0][k] for o in other if o and o[2][k] >= 1]
        e.append(max(f[k], 1.48 * median([abs(x - median(v)) for x in v]) if len(v) > 20 else f[k]))
    return s, e, n


def free_limit(data, low=-LONG / 2, high=LONG / 2):
    """Any clock, second eclipse tied to 0.61 of the main one: the largest main depth allowed (95%) at any clock."""
    best = -9
    for k in range(int((high - low) / 0.2) + 1):
        s = low + 0.2 * k
        p = []
        for t, m, e in data:
            h = wrap((t - T0) * 24 - s)
            p.append((shape(h, 0) + RATIO * shape(wrap(h - LONG / 2), 1), m, e))
        r = fit(p, 1)
        if r and sum(q[0] > 0.4 for q in p) >= 2:
            best = max(best, r[0][0] + 1.645 * r[1][0])
    return best


print("2. Plates (magnitudes; 0 = normal brightness)")
plates = [(r["archive"], float(r["year"]), float(r["mjd_barycentric"]), float(r["magnitudes_fainter_than_normal"]), float(r["error"]),
           float(r["magnitudes_deeper_than_star"] or 9)) for r in table("plates.csv")]
ERAS = [("Harvard", 1889, 1912), ("Harvard", 1912, 1926), ("Harvard", 1889, 1926), ("Harvard", 1926, 1932), ("Harvard", 1932, 1936),
        ("Harvard", 1936, 1944), ("Harvard", 1944, 1949), ("Harvard", 1949, 1955), ("Harvard", 1944, 1955), ("Bamberg", 1963, 1968),
        ("Bamberg", 1968, 1977), ("Harvard", 1981, 1990)]
got = {}
for src, a, b in ERAS:
    data = [(t, m, e) for s, y, t, m, e, _ in plates if s == src and a <= y < b]
    med = median([m for _, m, _ in data])
    data = [(t, m - med, e) for t, m, e in data]
    s, e, n = era(data, EARLY)
    lim = free_limit(data) if (a < 1932 or a > 1967) else None      # only where no clear eclipse is seen
    got[src, a, b] = s, e, n, lim
    out.append([src, a, b, len(data), f"{s[0]:.3f}", f"{e[0]:.3f}", n[0], f"{s[1]:.3f}", f"{e[1]:.3f}", n[1], "" if lim is None else f"{lim:.2f}"])
    print(f"  {src} {a}-{b}: {len(data)} plates, main {s[0]:.2f} +- {e[0]:.2f} ({n[0]} plates), second {s[1]:.2f} +- {e[1]:.2f} ({n[1]} plates)"
          + ("" if lim is None else f"; any clock: main eclipse deeper than {lim:.2f} excluded"))

print("2a. Sharp plates (series a, b, mf) and coarse plates (all others) apart")
SHARP = {}
for a, b in ((1889, 1926), (1936, 1944)):
    for name in ("sharp", "coarse"):
        data = [(float(r["mjd_barycentric"]), float(r["magnitudes_fainter_than_normal"]), float(r["error"])) for r in table("plates.csv")
                if r["archive"] == "Harvard" and a <= float(r["year"]) < b and (r["plate"].rstrip("0123456789") in ("a", "b", "mf")) == (name == "sharp")]
        med = median([m for _, m, _ in data])
        data = [(t, m - med, e) for t, m, e in data]
        s, e, n = era(data, EARLY)
        lim = free_limit(data) if a < 1932 else None
        SHARP[name, a] = s[0], e[0], lim
        out.append([f"Harvard, {name} plates", a, b, len(data), f"{s[0]:.3f}", f"{e[0]:.3f}", n[0], f"{s[1]:.3f}", f"{e[1]:.3f}", n[1], "" if lim is None else f"{lim:.2f}"])
        print(f"  {name} {a}-{b}: {len(data)} plates, main {s[0]:.2f} +- {e[0]:.2f} ({n[0]} plates), second {s[1]:.2f} +- {e[1]:.2f} ({n[1]} plates)"
              + ("" if lim is None else f"; any clock: main eclipse deeper than {lim:.2f} excluded"))
check("sharp plates 1889-1926, main", SHARP["sharp", 1889][0], -0.05, 0.1)
check("sharp plates 1889-1926, limit on any clock", SHARP["sharp", 1889][2], 0.08, 0.12)
check("sharp plates 1936-1944, main", SHARP["sharp", 1936][0], 0.65, 0.95)

print("2b. The same eras with few plates, plainly: every plate counts in full, error widened by the scatter")


def plain(src, a, b, which, clock, least=0.3):
    data = [(t, m, e) for s, y, t, m, e, _ in plates if s == src and a <= y < b]
    v = [(shape(wrap((t - T0) * 24 - clock - which * LONG / 2), which), m, e, round(t * 2)) for t, m, e in data]
    v = [q for q in v if q[0] > least]
    if not v:
        return None
    w = sum((g / e) ** 2 for g, _, e, _ in v)
    d = sum(g * m / e ** 2 for g, m, e, _ in v) / w
    chi = sum(((m - d * g) / e) ** 2 for g, m, e, _ in v) / max(len(v) - 1, 1)
    return d, math.sqrt(max(chi, 1) / w), len(v), len({n for *_, n in v})


for src, a, b in (("Bamberg", 1963, 1968), ("Harvard", 1970, 1971), ("Harvard", 1970, 1973), ("Harvard", 1981, 1990), ("Harvard", 1984, 1990)):
    for which in (0, 1):
        for clock in (-3.1, -2.7):
            r = plain(src, a, b, which, clock)
            if r:
                print(f"  {src} {a}-{b} {'second' if which else 'main'}, eclipses {-clock} hours early: {r[0]:.2f} +- {r[1]:.2f} from {r[2]} plates on {r[3]} nights")
BAM = [plain("Bamberg", 1963, 1968, k, EARLY) for k in (0, 1)]
check("Bamberg 1963-1967, main, plain", BAM[0][0], 0.38, 0.62)
for r in out:                                  # few plates: the table takes the plain values
    if r[0] == "Bamberg" and r[1] == 1963:
        r[4:10] = [f"{BAM[0][0]:.3f}", f"{BAM[0][1]:.3f}", BAM[0][2], f"{BAM[1][0]:.3f}", f"{BAM[1][1]:.3f}", BAM[1][2]]
ONE = plain("Harvard", 1970, 1971, 0, -2.7)
out.append(["Harvard, one night", 1970, 1971, 3, f"{ONE[0]:.3f}", f"{ONE[1]:.3f}", 3, "", "", "", ""])
near = sorted((abs(wrap((t - T0) * 24 - EARLY)), y, m) for s, y, t, m, e, _ in plates if s == "Bamberg" and y < 1968)
print("  Bamberg, within 1 hour of the main eclipse:", ", ".join(f"{y:.2f} {m:+.2f}" for h, y, m in near if h < 1))
far = [m for s, y, t, m, e, _ in plates if s == "Bamberg" and min(abs(wrap((t - T0) * 24 - EARLY)), abs(wrap((t - T0) * 24 - EARLY - LONG / 2))) > 4]
print(f"  Bamberg, outside the eclipses: {sum(m > 0.25 for m in far)} of {len(far)} plates more than 0.25 mag faint")

print("3. ASAS-3, 2001 to 2009 (magnitudes, visible light)")
asas = [(float(r["year"]), float(r["mjd_heliocentric"]), float(r["magnitudes_fainter_than_normal"])) for r in table("asas3.csv")]
noise = 1.48 * median([abs(m) for _, _, m in asas])
for a, b in ((2001, 2005), (2005, 2010), (2001, 2010)):
    data = [(t, m, noise) for y, t, m in asas if a <= y < b]
    s, e, n = era(data, 0.0)
    lim = free_limit(data)
    got["ASAS-3", a, b] = s, e, n, lim
    out.append(["ASAS-3", a, b, len(data), f"{s[0]:.3f}", f"{e[0]:.3f}", n[0], f"{s[1]:.3f}", f"{e[1]:.3f}", n[1], f"{lim:.2f}"])
    print(f"  {a}-{b}: {len(data)} points, main {s[0]:.3f} +- {e[0]:.3f} ({n[0]}), second {s[1]:.3f} +- {e[1]:.3f} ({n[1]}); main eclipse deeper than {lim:.2f} excluded")

print("4. Gaia DR4 near the eclipses (hours from the middle on the TESS clock; share = what TESS shows there, 1 = middle)")
quiet = []
for r in table("gaia_dr4.csv"):
    h = wrap((float(r["mjd_barycentric"]) - T0) * 24)
    k = int(abs(h) > LONG / 4)
    x = wrap(h - LONG / 2) if k else h
    if abs(x) < 2.5:
        g = shape(x, k)
        print(f"  {float(r['year']):.2f} {'second' if k else 'main  '} {x:+.2f} h: G {float(r['G']):.3f}, BP {float(r['BP']):.3f}, RP {float(r['RP']):.3f} mag, share {g:.2f}"
              + (f", so {float(r['G']) / g:.2f} at the middle if the shape were that of 2021" if g > 0.4 else ""))
    else:
        quiet.append(float(r["G"]))
print(f"  {len(quiet)} transits outside: largest {max(quiet):.3f}, smallest {min(quiet):.3f} mag")

print("5. Count without any clock: points more than 0.25 mag faint, and what 0.56 and 0.34 mag eclipses would give at random times")


def count(mags, seed=3):
    mid = median(mags)
    v = [m - mid for m in mags]
    rng = random.Random(seed)
    trial = []
    for _ in range(300):
        n = 0
        for m in v:
            h = rng.uniform(-LONG / 2, LONG / 2)
            n += abs(m) * rng.choice((-1, 1)) + 0.56 * shape(h, 0) + 0.34 * shape(wrap(h - LONG / 2), 1) > 0.25
        trial.append(n)
    trial.sort()
    return sum(m > 0.25 for m in v), sum(m < -0.25 for m in v), len(v), trial[7], trial[292]


for name, mags in (("Harvard 1889-1926", [m for s, y, t, m, e, d in plates if s == "Harvard" and y < 1926 and e < 0.25 and d > 0.76]),
                   ("Harvard 1932-1949", [m for s, y, t, m, e, d in plates if s == "Harvard" and 1932 <= y < 1949 and e < 0.25 and d > 0.76]),
                   ("Harvard 1981-1989", [m for s, y, t, m, e, d in plates if s == "Harvard" and y > 1981 and e < 0.25 and d > 0.76]),
                   ("ASAS-3 2001-2009", [m for _, _, m in asas])):
    c = count(mags)
    print(f"  {name}: {c[0]} of {c[2]} faint, {c[1]} bright by as much; such eclipses would give {c[3]} to {c[4]}")
    got[name] = c

print("6. The clock")
old = [(t, m, e) for s, y, t, m, e, _ in plates if s == "Harvard" and 1932 <= y < 1955]


def misfit(data, period, shift):
    q = 0.0
    for t, m, e in data:
        h = ((t - 30517.95) / period % 1) * period * 24 - shift
        h = (h + period * 12) % (period * 24) - period * 12
        x = (m - 0.55 * (shape(h, 0) + RATIO * shape(wrap(h - LONG / 2), 1))) / e
        q += 6.25 * math.log1p((x / 2.5) ** 2)
    return q


def scan(data, periods, shifts):
    g = {(p, s): misfit(data, p, s) for p in periods for s in shifts}
    b = min(g, key=g.get)
    return b, min(p for (p, s), v in g.items() if v < g[b] + 1), max(p for (p, s), v in g.items() if v < g[b] + 1)


b, lo, hi = scan(old, [1.4442096 + 1e-6 * k for k in range(-8, 9)], [0.15 * k for k in range(-8, 9)])
print(f"  period from the Harvard plates of 1932 to 1955 alone: {b[0]:.7f} d ({lo:.7f} to {hi:.7f}); TESS alone: 1.4442096 d")
check("difference in parts per million", (b[0] / PERIOD - 1) * 1e6, -2.5, 2.5, 1)
for src, a, b_ in (("Harvard", 1932, 1940), ("Harvard", 1940, 1944), ("Harvard", 1944, 1955), ("Bamberg", 1963, 1970)):
    data = [(t, m, e) for s, y, t, m, e, _ in plates if s == src and a <= y < b_]
    mid = median([m for _, m, _ in data])
    data = [(t, m - mid, e) for t, m, e in data]
    best = None
    for k in range(-30, 16):
        r = depths(data, 0.2 * k)
        if r is None:
            continue
        q = 0.0
        for t, m, e in data:
            h = wrap((t - T0) * 24 - 0.2 * k)
            q += 6.25 * math.log1p(((m - 0.55 * (shape(h, 0) + RATIO * shape(wrap(h - LONG / 2), 1))) / e / 2.5) ** 2)
        best = min(best or (9e9, 0), (q, 0.2 * k))
    print(f"  {src} {a}-{b_}: eclipses {best[1]:+.1f} hours from the TESS clock")
    check(f"  {src} {a}-{b_} early by about three hours", best[1], -3.7, -2.3, 1)

def blind(data, low, high, step, bins=40, width=4):
    """Box search for a main and a second eclipse half an orbit later, between two frequencies; best score and period."""
    mean = sum(m / e ** 2 for _, m, e in data) / sum(1 / e ** 2 for _, _, e in data)
    pts = [(t - 30000, (min(m, 1.0) - mean) / e ** 2, 1 / e ** 2) for t, m, e in data]
    total, top = sum(q for _, _, q in pts), (0, 0)
    for k in range(int((high - low) / step)):
        f = low + k * step
        a, c = [0.0] * bins, [0.0] * bins
        for t, x, q in pts:
            j = int(t * f % 1 * bins)
            a[j] += x
            c[j] += q
        for j in range(bins):
            x = sum(a[(j + i) % bins] + a[(j + i + bins // 2) % bins] for i in range(width))
            q = sum(c[(j + i) % bins] + c[(j + i + bins // 2) % bins] for i in range(width))
            if x > 0 and 0 < q < total and x * x * total / q / (total - q) > top[0]:
                top = x * x * total / q / (total - q), 1 / f
    return top


deep = [(t, m, e) for s, y, t, m, e, _ in plates if s == "Harvard" and 1936 <= y < 1944]
real = blind(deep, 1 / 1.6, 1 / 1.3, 1e-5)
rng = random.Random(5)
chance = []
for _ in range(3):
    mixed = [(m, e) for _, m, e in deep]
    rng.shuffle(mixed)
    chance.append(blind([(t, m, e) for (t, _, _), (m, e) in zip(deep, mixed)], 1 / 1.6, 1 / 1.3, 1e-5)[0])
print(f"  blind search between 1.3 and 1.6 days, Harvard 1936-1944: {real[1]:.4f} d with score {real[0]:.0f}; shuffled brightness gives at most {max(chance):.0f}")
check("period found blindly", real[1], 1.4438, 1.4446, 4)
check("  its score over the best shuffled one", real[0] / max(chance), 3, 99, 1)

print("7. A turning orbit and the clock: axis 64 degrees from the line of sight, orbit 20 degrees from it, one turn in 82.5 years")


def turning(year, turn=82.5, axis=64.0, lean=20.0, flattest=1984.4):
    """Tilt of the orbit, and the point of the orbit (radians, from its node on the plane across the axis) where the eclipse is seen."""
    a, j, f = math.radians(axis), math.radians(lean), -2 * math.pi * (year - flattest) / turn
    sight = (math.sin(a), 0, math.cos(a))
    pole = (math.sin(j) * math.cos(f), math.sin(j) * math.sin(f), math.cos(j))
    node = (-math.sin(f), math.cos(f), 0)
    side = (pole[1] * node[2] - pole[2] * node[1], pole[2] * node[0] - pole[0] * node[2], pole[0] * node[1] - pole[1] * node[0])
    return math.degrees(math.acos(sum(p * q for p, q in zip(sight, pole)))), math.atan2(sum(p * q for p, q in zip(sight, side)), sum(p * q for p, q in zip(sight, node)))


point = []
for k in range(1261):                          # 1900 to 2026 in steps of 0.1 years, without jumps
    v = turning(1900 + 0.1 * k)[1]
    while point and v - point[-1] > math.pi:
        v -= 2 * math.pi
    while point and v - point[-1] < -math.pi:
        v += 2 * math.pi
    point.append(v)
late = {y: point[round((y - 1900) * 10)] / (2 * math.pi) * LONG for y in (1936.0, 1942.0, 1966.0, 2019.4, 2022.4, 2025.4)}
steady = (late[2025.4] - late[2019.4]) / 6
gap = {y: wrap(v - late[2019.4] - steady * (y - 2019.4)) for y, v in late.items()}
print("  hours late on the clock of 2019 to 2025: " + ", ".join(f"{y:.0f} {v:+.2f}" for y, v in gap.items()))
print("  tilt in degrees: " + ", ".join(f"{y} {turning(y)[0]:.0f}" for y in (1900, 1919, 1934, 1942, 1951, 1966, 1985, 2005, 2015, 2021, 2025)))
check("shift in 1942, hours", gap[1942.0], -3.8, -2.8)
check("drift from 1936 to 1966, hours", gap[1966.0] - gap[1936.0], -0.2, 0.2)
check("bend within the TESS years, minutes", 60 * gap[2022.4], -1, 1)

H = got
check("Harvard 1936-1944, main", H["Harvard", 1936, 1944][0][0], 0.6, 0.78)
check("Harvard 1981-1989, main", H["Harvard", 1981, 1990][0][0], -0.15, 0.12)
check("Bamberg 1963-1967, main", H["Bamberg", 1963, 1968][0][0], 0.38, 0.62)
check("light lost, Harvard 1936-1944, percent", lost(H["Harvard", 1936, 1944][0][0]), 45, 51, 0)
check("upper limit in light, Harvard 1889-1926, percent", lost(H["Harvard", 1889, 1926][3]), 4, 10, 0)
for a, b in ((1889, 1912), (1912, 1926)):
    check(f"  Harvard {a}-{b} alone", lost(H["Harvard", a, b][3]), 6, 11, 0)
check("upper limit in light, Harvard 1981-1989, percent", lost(H["Harvard", 1981, 1990][3]), 18, 26, 0)
check("upper limit in light, ASAS-3, percent", lost(H["ASAS-3", 2001, 2010][3]), 4, 7, 0)
check("  ASAS-3 2005-2009 alone", lost(H["ASAS-3", 2005, 2010][3]), 5, 7.6, 1)
check("ASAS-3 2001-2009, main", H["ASAS-3", 2001, 2010][0][0], 0.0, 0.06)
out.sort(key=lambda r: (float(r[1]), float(r[2])))
with open(HERE / "depth_per_era.csv", "w", newline="", encoding="utf-8") as f:
    w = csv.writer(f)
    w.writerow(["source", "from", "to", "points", "main_depth_mag", "error", "points_near_main", "second_depth_mag", "error_second", "points_near_second", "main_deeper_excluded_95_free_clock"])
    w.writerows(out)
print("FAILED" if bad else "All checks passed")
raise SystemExit(bool(bad))
