#!/usr/bin/env python3
"""Recomputes the numbers quoted for V507 Mon from the tables in this folder. Standard library, well under a minute.

  python3 findings/code/v507-mon-fading-eclipses/verify.py

No star model is used. An eclipse is a smooth dip, depth x (1 - (h/H)^2)^1.5, with h the hours from mid-eclipse and 2H the
full length. Every survey is fitted by itself; shared are only the period, the eclipse time and, for the surveys other than
TESS, the length of the dip (2.5 hours). In TESS length and centre are free as well."""
import csv
import math
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
PERIOD, T0 = 1.0790220, 58204.22704      # days; middle of an eclipse, BJD_TDB - 2400000.5
HALF = 1.25                              # hours, half the length of the dip for ASAS-SN, ZTF and Gaia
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


def median(v):
    v = sorted(v)
    return (v[(len(v) - 1) // 2] + v[len(v) // 2]) / 2


def spread(v):
    m = mean(v)
    return math.sqrt(sum((x - m) ** 2 for x in v) / (len(v) - 1))


def dip(h, half):
    return max(1 - (h / half) ** 2, 0) ** 1.5


def season_depth(points, half=HALF, free_level=True):
    """points: (hours, brightness, error). Percent of the light lost at mid-eclipse and its error; outliers weigh less."""
    w = [1 / e ** 2 for _, _, e in points]
    d = [dip(h, half) for h, _, _ in points]
    for _ in range(20):
        s, sd, sdd = sum(w), sum(a * b for a, b in zip(w, d)), sum(a * b * b for a, b in zip(w, d))
        sy, sdy = sum(a * y for a, (_, y, _) in zip(w, points)), sum(a * b * y for a, b, (_, y, _) in zip(w, d, points))
        if free_level:
            det = s * sdd - sd * sd
            level, slope, var = (sdd * sy - sd * sdy) / det, (s * sdy - sd * sy) / det, s / det
        else:
            level, slope, var = 1.0, (sdy - sd) / sdd, 1 / sdd
        r = [(y - level - slope * b) / e for (_, y, e), b in zip(points, d)]
        w = [1 / e ** 2 / (1 + (x / 3) ** 2) for (_, _, e), x in zip(points, r)]
    scale = math.sqrt(max(1, mean([x * x for x in r if abs(x) < 6])))
    return -100 * slope / level, 100 * math.sqrt(var) * scale


def line(x, y, e):
    """Straight line y = a + b x: b, its error (widened if the points scatter more than their errors), chi-square of line and constant."""
    w = [1 / s ** 2 for s in e]
    xm, ym = (sum(a * b for a, b in zip(w, v)) / sum(w) for v in (x, y))
    sxx = sum(a * (b - xm) ** 2 for a, b in zip(w, x))
    b = sum(a * (u - xm) * (v - ym) for a, u, v in zip(w, x, y)) / sxx
    c_line = sum(a * (v - ym - b * (u - xm)) ** 2 for a, u, v in zip(w, x, y))
    c_flat = sum(a * (v - ym) ** 2 for a, v in zip(w, y))
    return b, math.sqrt(max(1, c_line / max(len(x) - 2, 1)) / sxx), c_line, c_flat


start = lambda season: int(season[:4])
year = lambda mjd: 1858.876 + mjd / 365.25
rows = []

print("1. Light lost at mid-eclipse by season (July to June), each survey by itself")
points = table("eclipse_points.csv")
# Gaia has too few points per season for a normal brightness of its own: use all its points 1.5 to 4 hours from mid-eclipse
side = [float(p["relative_brightness"]) for p in points if p["survey"] == "Gaia" and abs(float(p["hours_from_mid_eclipse"])) > 1.5]
gaia_level, gaia_error = mean(side), spread(side) / math.sqrt(len(side))
print(f"  Gaia, normal brightness close to the eclipse: {gaia_level:.4f} +- {gaia_error:.4f} of the mean over the orbit ({len(side)} points)")
for p in points:
    if p["survey"] == "Gaia":
        p["relative_brightness"] = float(p["relative_brightness"]) / gaia_level
by_survey = {}
for survey, low, high in (("ASAS-SN", -0.85, -0.69), ("ZTF", -1.05, -0.70), ("Gaia", -1.20, -0.70)):
    got = {}
    for season in sorted({p["season"] for p in points if p["survey"] == survey}):
        use = [p for p in points if p["survey"] == survey and p["season"] == season]
        near = [p for p in use if dip(float(p["hours_from_mid_eclipse"]), HALF) > 0.5]
        if len(near) < (1 if survey == "Gaia" else 2):
            continue
        v = [(float(p["hours_from_mid_eclipse"]), float(p["relative_brightness"]), float(p["error"])) for p in use]
        d, e = season_depth(v, free_level=survey != "Gaia")
        e = math.hypot(e, 100 * gaia_error) if survey == "Gaia" else e
        got[season] = (d, e)
        n_ecl = len({p["eclipse_number"] for p in near})
        rows.append([survey, season, f"{mean([year(float(p['mjd_tdb_barycentric'])) for p in near]):.2f}", f"{d:.1f}", f"{e:.1f}", len(near), n_ecl, "", ""])
        print(f"  {survey} {season}: {d:.1f} +- {e:.1f} %  ({len(near)} points in {n_ecl} eclipses)")
    by_survey[survey] = got
    b, eb, c1, c0 = line([start(s) for s in got], [d for d, _ in got.values()], [e for _, e in got.values()])
    check(f"{survey}: change per year in % of the light, error {eb:.2f}; an unchanging depth is worse by chi-square {c0 - c1:.0f}", b, low, high, 2)
    for half in (1.0, 1.4):
        alt = {}
        for season in got:
            v = [(float(p["hours_from_mid_eclipse"]), float(p["relative_brightness"]), float(p["error"])) for p in points
                 if p["survey"] == survey and p["season"] == season]
            alt[season] = season_depth(v, half, survey != "Gaia")
        b, eb, _, _ = line([start(s) for s in alt], [d for d, _ in alt.values()], [e for _, e in alt.values()])
        print(f"       the same with a dip of {2 * half:.1f} hours: {b:.2f} +- {eb:.2f}; first and last season {list(alt.values())[0][0]:.1f} and {list(alt.values())[-1][0]:.1f} %")
for band, seasons in (("V", ("2014/15", "2015/16", "2016/17", "2017/18")), ("g", tuple(f"{y}/{y - 1999}" for y in range(2018, 2027)))):
    got = {}
    for season in seasons:
        v = [(float(p["hours_from_mid_eclipse"]), float(p["relative_brightness"]), float(p["error"])) for p in points
             if p["survey"] == "ASAS-SN" and p["season"] == season and p["band"] == band]
        if sum(dip(h, HALF) > 0.5 for h, _, _ in v) >= 2:
            got[season] = season_depth(v)
    b, eb, _, _ = line([start(s) for s in got], [d for d, _ in got.values()], [e for _, e in got.values()])
    print(f"  ASAS-SN, {band} filter only, {min(got)} to {max(got)}: {b:.2f} +- {eb:.2f} per year")

print("2. TESS")
STEP, OFFSETS = 0.05, [(k - 3) / 7 for k in range(7)]


def orbits(data, star, shift=0.0):
    """Hours from the nearest middle of an eclipse (shift 0) or from half-way (shift 0.5), one list per orbit."""
    ev = {}
    for t, f in data:
        u = (t - T0) / PERIOD - shift
        n = math.floor(u + 0.5)
        ev.setdefault(n, []).append(((u - n) * PERIOD * 24, f[star]))
    return ev


def solve(a, y):
    """Small set of linear equations."""
    n = len(y)
    m = [r[:] + [v] for r, v in zip(a, y)]
    for i in range(n):
        p = max(range(i, n), key=lambda r: abs(m[r][i]))
        m[i], m[p] = m[p], m[i]
        for r in range(n):
            if r != i:
                m[r] = [x - m[r][i] / m[i][i] * z for x, z in zip(m[r], m[i])]
    return [m[i][n] / m[i][i] for i in range(n)]


def wave(data, star):
    """Rise and fall of the light between eclipses: 1 + a cos(phase) + b cos(2 phase), shared by all orbits of a sector.
    Every orbit has its own straight line; both eclipses are left out. Returns a, b and the error of a from single orbits."""
    cut, per_orbit = 1.6, []
    for v in orbits(data, star).values():
        v = [(h, f) for h, f in v if cut < abs(h) < PERIOD * 12 - cut]
        if len(v) < 20 or min(h for h, _ in v) > -8 or max(h for h, _ in v) < 8:
            continue
        m = median([f for _, f in v])
        per_orbit.append([[1.0, h / 10, math.cos(2 * math.pi * h / 24 / PERIOD), math.cos(4 * math.pi * h / 24 / PERIOD), f / m] for h, f in v])

    def shared(rows):
        ata, aty = [[0.0, 0.0], [0.0, 0.0]], [0.0, 0.0]
        for v in rows:
            base = [[sum(r[i] * r[j] for r in v) for j in (0, 1)] for i in (0, 1)]
            left = [solve(base, [sum(r[i] * r[k] for r in v) for i in (0, 1)]) for k in (2, 3, 4)]
            clean = [[r[k] - c[0] * r[0] - c[1] * r[1] for k, c in zip((2, 3, 4), left)] for r in v]
            size = 1.48 * median([abs(c[2]) for c in clean])
            for c in clean:
                if abs(c[2]) < max(5 * size, 0.03):
                    for i in (0, 1):
                        aty[i] += c[i] * c[2]
                        for j in (0, 1):
                            ata[i][j] += c[i] * c[j]
        return solve(ata, aty)
    a, b = shared(per_orbit)
    single = [shared(per_orbit[:k] + per_orbit[k + 1:])[0] for k in range(len(per_orbit))]
    n = len(single)
    return a, b, math.sqrt((n - 1) / n * sum((x - mean(single)) ** 2 for x in single))


def tess_events(data, star, shift, ab=(0.0, 0.0)):
    """One list (hours from the middle, brightness) per eclipse, divided by the rise and fall and a straight line through both sides."""
    out = {}
    for n, v in sorted(orbits(data, star, shift).items()):
        turn = lambda h: 2 * math.pi * (h / 24 / PERIOD + shift)
        v = [(h, f / (1 + ab[0] * math.cos(turn(h)) + ab[1] * math.cos(2 * turn(h)))) for h, f in v if abs(h) < 3.6]
        side = [p for p in v if abs(p[0]) > 1.5]
        if sum(abs(h) < 0.5 for h, _ in v) < 1 or sum(h < 0 for h, _ in side) < 3 or sum(h > 0 for h, _ in side) < 3:
            continue
        for _ in range(3):
            hm, fm = mean([h for h, _ in side]), mean([f for _, f in side])
            b = sum((h - hm) * (f - fm) for h, f in side) / sum((h - hm) ** 2 for h, _ in side)
            r = [abs(f - fm - b * (h - hm)) for h, f in side]
            cut = 4 * 1.48 * median(r)
            side = [p for p, x in zip(side, r) if x <= cut]
        out[n] = [(h, f / (fm + b * (h - hm))) for h, f in v]
    noise = {n: spread([f for h, f in v if abs(h) > 1.5]) for n, v in out.items()}
    return {n: v for n, v in out.items() if noise[n] < 2.5 * median(list(noise.values()))}


def fold(events, skip=None):
    bins = {}
    for n, v in events.items():
        if n != skip:
            for h, f in v:
                bins.setdefault(round(h / STEP), []).append((h, f))
    out = []
    for v in bins.values():
        m = median([f for _, f in v])
        s = 1.48 * median([abs(f - m) for _, f in v])
        keep = [(h, f) for h, f in v if abs(f - m) <= max(4 * s, 0.004)]
        out.append((mean([h for h, _ in keep]), mean([f for _, f in keep]), len(keep)))
    return out


def fit(curve, smear, half=None, centre=None, begin=(1.1, 0.0)):
    def trial(hh, cc):
        d = [mean([dip(h - cc + o * smear, hh) for o in OFFSETS]) for h, _, _ in curve]
        s, sd, sdd = sum(n for *_, n in curve), sum(n * x for (*_, n), x in zip(curve, d)), sum(n * x * x for (*_, n), x in zip(curve, d))
        sy, sdy = sum(n * y for _, y, n in curve), sum(n * x * y for (_, y, n), x in zip(curve, d))
        det = s * sdd - sd * sd
        level, slope = (sdd * sy - sd * sdy) / det, (s * sdy - sd * sy) / det
        return sum(n * (y - level - slope * x) ** 2 for (_, y, n), x in zip(curve, d)), -100 * slope / level
    hh, cc, step = half or begin[0], begin[1] if centre is None else centre, 0.16
    best = trial(hh, cc)
    while step > 0.002:
        moved = False
        for a, b in ((step, 0), (-step, 0), (0, step / 2), (0, -step / 2)):
            if (half and a) or (centre is not None and b) or hh + a < 0.5 or abs(cc + b) > 0.6:
                continue
            new = trial(hh + a, cc + b)
            if new[0] < best[0]:
                best, hh, cc, moved = new, hh + a, cc + b, True
        if not moved:
            step /= 2
    return best[1], hh, cc


def jack(events, run):
    """Error from leaving out one eclipse at a time."""
    v = [run(fold(events, skip)) for skip in events]
    n = len(v)
    return [math.sqrt((n - 1) / n * sum((x[k] - mean([y[k] for y in v])) ** 2 for x in v)) for k in range(3)]


tess = {}
for r in table("tess_light_curves.csv"):
    tess.setdefault(r["sector"], []).append((float(r["mjd_tdb_barycentric"]), {k: float(r[k]) for k in ("target", "neighbour_21arcsec")}))
WANT = {"6": ("December 2018", "2018/19", 0.49, 10.2, 11.4, 2.25, 2.50), "33": ("December 2020", "2020/21", 0.167, 8.4, 9.4, 2.2, 2.45),
        "87": ("December 2024", "2024/25", 0.167, 5.3, 6.2, 1.95, 2.25), "111": ("November-December 2026", "2026/27", 0.167, 4.0, 4.9, 1.75, 2.05)}
length, depth, middle, waves = {}, {}, {}, {}
for s, (when, season, smear, d1, d2, l1, l2) in WANT.items():
    a, b, ea = wave(tess[s], "target")
    an, _, ean = wave(tess[s], "neighbour_21arcsec")
    print(f"  {when}: light between eclipses {100 * a:+.2f} +- {100 * ea:.2f} % cos(phase), {100 * b:+.2f} % cos(2 phase); neighbour {100 * an:+.2f} +- {100 * ean:.2f}")
    waves[s] = (a, ea)
    ev = tess_events(tess[s], "target", 0.0, (a, b))
    raw = fit(fold(tess_events(tess[s], "target", 0.0)), smear)
    print(f"       without removing it: depth {raw[0]:.2f}, length {2 * raw[1]:.2f}")
    d, hh, cc = fit(fold(ev), smear)
    ed, eh, ec = jack(ev, lambda c: fit(c, smear, begin=(hh, cc)))
    length[s], depth[s], middle[s] = (2 * hh, 2 * eh), (d, ed), (60 * cc, 60 * ec)
    print(f"  {when}: {len(ev)} eclipses, middle {60 * cc:+.1f} +- {60 * ec:.1f} minutes from the clock")
    check(f"  main eclipse, % of the light, scatter error {ed:.2f}", d, d1, d2, 2)
    check(f"  its length in hours, error {2 * eh:.2f}", 2 * hh, l1, l2, 2)
    odd = [fit(fold({n: v for n, v in ev.items() if n % 2 == k}), smear, hh, cc)[0] for k in (0, 1)]
    check("  difference between alternate eclipses, % of the depth", 100 * abs(odd[0] - odd[1]) / d, 0, 6)
    ev2 = tess_events(tess[s], "target", 0.5, (a, b))
    d2nd, _, c2nd = fit(fold(ev2), smear, half=hh)
    e2nd = jack(ev2, lambda c: fit(c, smear, half=hh, begin=(hh, c2nd)))
    check(f"  second eclipse, % of the light, error {e2nd[0]:.2f}; {60 * c2nd:+.0f} +- {60 * e2nd[2]:.0f} minutes from half-way", d2nd, 0.2, 1.9, 2)
    ev3 = tess_events(tess[s], "neighbour_21arcsec", 0.0)
    dn = fit(fold(ev3), smear, half=hh, centre=cc)[0]
    en = jack(ev3, lambda c: fit(c, smear, half=hh, centre=cc))[0]
    check(f"  the neighbour at the same moments, % of its own light, error {en:.1f}", dn, -4, 2)
    rows.append(["TESS", season, f"{year(T0 + PERIOD * mean(list(ev))):.2f}", f"{d:.1f}", f"{max(ed, 0.1):.1f}", sum(abs(h) < 0.76 for v in ev.values() for h, _ in v), len(ev), f"{2 * hh:.2f}", f"{2 * eh:.2f}"])
check("fall of the main eclipse, December 2018 to late 2026, late depth / early depth", depth["111"][0] / depth["6"][0], 0.36, 0.42, 2)
check("the same ratio for the light between eclipses (extra light would lower both alike)", waves["111"][0] / waves["6"][0], 0.85, 1.0, 2)
check("change per year between those sectors, % of the light", (depth["111"][0] - depth["6"][0]) / (2026.92 - 2018.99), -0.95, -0.75, 2)

print("3. Comparison stars, measured the same way on the same clock (change per year, % of their light)")
stars = {}
for r in table("comparison_stars.csv"):
    stars.setdefault((r["survey"], r["gaia_dr4_id"]), []).append(r)
for (survey, star), v in stars.items():
    b, eb, _, _ = line([start(r["season"]) for r in v], [float(r["light_lost_percent"]) for r in v], [max(float(r["error"]), 0.1) for r in v])
    check(f"{survey} {star}, {len(v)} seasons, error {eb:.2f}", b, -0.25, 0.25, 2)

print("4. Old photographic plates (magnitudes; side note)")
plates = [(r["archive"], float(r["year"]), float(r["hours_from_mid_eclipse"]), float(r["magnitudes_fainter_than_normal"])) for r in table("plates.csv")]
for archive, y1, y2, low, high in (("Hamburg", 1948, 1953, 0.25, 0.5), ("Hamburg", 1953, 1965, 0.5, 0.7), ("Harvard", 1925, 1940, -0.1, 0.2),
                                   ("Harvard", 1940, 1994, 0.3, 0.55)):
    v = [(h, m) for a, y, h, m in plates if a == archive and y1 <= y < y2]
    noise = 1.48 * median([abs(m - median([m for _, m in v])) for _, m in v])

    def fainter(shift):
        """Fitted loss at the middle of a dip 3.2 hours long, in magnitudes, with the clock shifted by some hours."""
        w = [(h - shift + PERIOD * 12) % (PERIOD * 24) - PERIOD * 12 for h, _ in v]
        d, e = season_depth([(h, 1 - m, noise) for h, (_, m) in zip(w, v)], 1.6)
        return d / 100, e / 100
    d, e = fainter(0)
    others = [fainter(3 + 0.1 * k)[0] for k in range(199)]
    n = sum(abs(h) < 0.8 for h, _ in v)
    check(f"{archive} {y1}-{y2 - 1}: {len(v)} plates, {n} within 0.8 hours of mid-eclipse, scatter {noise:.2f}; "
          f"largest at 199 other times {max(others):.2f}; fainter at mid-eclipse by, error {e:.2f}", d, low, high, 2)
    if y1 == 1925:
        planted, _ = season_depth([(h, 1 - m - 0.35 * dip(h, 1.6), noise) for h, m in v], 1.6)
        check("  the same plates with an eclipse of 0.35 magnitudes added", planted / 100, 0.25, 0.60, 2)
print(f"  0.3, 0.4 and 0.6 magnitudes are {100 * (1 - 10 ** -0.12):.0f}, {100 * (1 - 10 ** -0.16):.0f} and {100 * (1 - 10 ** -0.24):.0f} % of the light")

print("5. How much the orbit would have to tip (model: two round stars, circular orbit)")


def overlap(d, ratio, n=160):
    """Share of the light of a limb-darkened disc of radius 1 hidden by a dark disc of radius `ratio` at distance d."""
    hidden = total = 0.0
    for i in range(n):
        s = (i + 0.5) / n
        mu = math.sqrt(1 - s * s)
        light = s * (1 - 0.16 * (1 - mu) - 0.25 * (1 - mu) ** 2)
        c = (d * d + s * s - ratio * ratio) / (2 * d * s)
        total += light
        hidden += light * math.acos(min(max(c, -1), 1)) / math.pi
    return hidden / total


def tilt_for(loss, r1, r2, surface=0.13):
    low, high = 1e-6, r1 + r2                      # distance of the centres on the sky at mid-eclipse, in units of the orbit
    for _ in range(40):
        mid = (low + high) / 2
        low, high = (mid, high) if overlap(mid / r1, r2 / r1) / (1 + surface * (r2 / r1) ** 2) > loss else (low, mid)
    return math.degrees(math.acos(low))


for r1, r2 in ((0.30, 0.174), (0.308, 0.230), (0.30, 0.195), (0.27, 0.19)):
    a, b = tilt_for(0.145, r1, r2), tilt_for(0.045, r1, r2)
    check(f"star radii {r1} and {r2} of the orbit: tilt {a:.0f} degrees in 2014/15, {b:.0f} in late 2026; change", a - b, 4.9, 6.5)

print("6. If a third star did it (estimate: circular orbits, most favourable angle, 3.3 solar masses for the pair, 0.5 degrees a year)")
for share, low, high in ((0.1, 95, 110), (0.4, 195, 215)):
    period = math.sqrt(0.75 * share * PERIOD / 365.25 * 360 / 0.5 * 0.5)          # years, longest outer period that tips fast enough
    total = 3.3 / (1 - share)
    size = share * (total * period ** 2) ** (1 / 3)                                # orbit of the pair about the common centre, au
    check(f"third star with {100 * share:.0f} % of the total mass: swing of the pair's average velocity up to {29.8 * size / period:.0f} km/s, "
          f"of the eclipse times {size * 8.32:.1f} minutes, either way; period in days at most", period * 365.25, low, high, 0)

with open(HERE / "depth_per_season.csv", "w", newline="", encoding="utf-8") as f:
    out = csv.writer(f, lineterminator="\n")
    out.writerow(["survey", "season", "mean_year", "light_lost_percent", "error", "points_near_mid_eclipse", "eclipses", "length_hours", "length_error"])
    out.writerows(rows)
print("ALL CHECKS PASS" if not bad else f"{bad} CHECKS FAILED")
sys.exit(bool(bad))
