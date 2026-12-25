"""Recomputes the numbers quoted in the entry from the tables next to this file. Standard library only, a few seconds.

Exit code 0 only if all quoted values are reproduced. Magnitudes are given as in the public catalogues; only differences are used."""
import csv, math, sys
from datetime import datetime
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
    """straight line y = a + b x, outliers dropped step by step; returns a, b, residuals of all points"""
    use = pts
    for _ in range(10):
        mx, my = sum(p[0] for p in use) / len(use), sum(p[1] for p in use) / len(use)
        b = sum((x - mx) * (y - my) for x, y in use) / sum((x - mx) ** 2 for x, y in use)
        a = my - b * mx
        res = [y - a - b * x for x, y in pts]
        cut = max(3 * mad([y - a - b * x for x, y in use]), 0.1)
        use = [p for p, r in zip(pts, res) if abs(r) < cut]
    return a, b, res


def load():
    out = []
    for r in rows("stars.csv"):
        d = {k: (float(v) if v not in ("", None) else None) for k, v in r.items() if k != "star"}
        d["star"] = r["star"]
        pair = lambda a, b: (d[a] + d[b]) / 2 if d[a] is not None and d[b] is not None else None
        d["f213"] = pair("roman_f213_oct08_a", "roman_f213_oct08_b")
        d["f184"] = pair("roman_f184_oct07_a", "roman_f184_oct07_b")
        d["f158"] = pair("roman_f158_oct12_a", "roman_f158_oct12_b")
        d["w"] = d["webb_f212n_sep13_2353"]
        d["cw"] = d["w"] - d["webb_f480m_sep13_2353"] if d["webb_f480m_sep13_2353"] is not None else None
        d["co"] = d["f184"] - d["f213"] if d["f184"] is not None else None
        out.append(d)
    return out


S = load()
star = next(d for d in S if d["star"])
rest = [d for d in S if not d["star"]]

# 1. brightening from 13 September (Webb) to 8 October (Roman)
z0 = median(d["f213"] - d["w"] for d in rest if 14.5 < d["w"] < 17.3)
steady = [d for d in rest if abs(d["f213"] - d["w"] - z0) < 0.25 and d["w"] < 18.0]
print(f"     steady comparison stars: {len(steady)}, scatter {mad([d['f213'] - d['w'] for d in steady]):.3f} mag")
c2 = check("change, against the later Webb visit, mag", star["w"] + z0 - star["f213"], 2.05, 2.15)
z1 = median(d["f213"] - d["webb_f212n_sep13_0420"] for d in rest if d["webb_f212n_sep13_0420"] and 14.5 < d["webb_f212n_sep13_0420"] < 17.3)
check("change, against the earlier Webb visit, mag", star["webb_f212n_sep13_0420"] + z1 - star["f213"], 2.05, 2.2)
red = [d for d in steady if d["cw"] and abs(d["cw"] - star["cw"]) < 0.4]
check(f"narrow against wide filter: extra term for {len(red)} stars as red as this one, mag", median(d["f213"] - d["w"] for d in red) - z0, -0.02, 0.06)
circ = rows("circle_photometry.csv")
v = [-float(r["star_change_mag"]) for r in circ if r["from_image"].startswith("Webb") and r["to_image"].startswith("Roman")]
check("smallest change in simple circles, mag", min(v), 2.08, 2.2)
check("largest change in simple circles, mag", max(v), 2.08, 2.2)
fac = check("times brighter (2.13 mag)", 10 ** (0.4 * median(v)), 6.6, 7.6)
check("two Roman images of 8 October, mag", abs(star["roman_f213_oct08_a"] - star["roman_f213_oct08_b"]), 0, 0.03)

# 2. the colour
P = [(d["cw"], d["co"]) for d in steady if d["cw"] and d["co"] and 2.3 < d["cw"] < 4.2]
a, b, res = line(P)
near = [r for (x, y), r in zip(P, res) if abs(x - star["cw"]) < 0.3]
check("October colour, 1.8 minus 2.1 micron", star["co"], 1.48, 1.54)
check("October colour minus the one expected from September", star["co"] - a - b * star["cw"], 0.0, 0.1)
check(f"scatter of that among {len(near)} stars as red as this one", mad(near), 0.06, 0.14)

# 3. 12 October, from the 1.6 micron images
P = [(d["co"], d["f158"] - d["f213"]) for d in steady if d["co"] and d["f158"] and d["cw"] and d["cw"] > 2.2 and 1.1 < d["co"] < 2.0]
a, b, res = line(P)
fade = check("12 October: fainter than expected, mag", star["f158"] - star["f213"] - a - b * star["co"], 0.55, 0.68)
near = [r for (x, y), r in zip(P, res) if abs(x - star["co"]) < 0.2]
check(f"scatter of {len(P)} steady stars", mad(res), 0.03, 0.09)
check("steady stars more than 0.2 mag too faint", sum(r > 0.2 for r in res), 0, 0)
check(f"largest excess among {len(near)} stars of similar colour", max(near), 0.05, 0.25)
r12 = check("brightness on 12 October, 8 October = 1", 10 ** (-0.4 * fade), 0.52, 0.62)

# 4. magnitudes on the Ks scale of the VLT survey
k = [d["vlt_ks"] - d["w"] for d in rest if d["vlt_ks"] and 12.8 < d["w"] < 17.2]
k = [x for x in k if abs(x - median(k)) < 0.4]
kw = median(k)
check(f"13 September, Ks scale ({len(k)} shared stars, scatter {mad(k):.2f})", star["w"] + kw, 17.85, 17.95)
check("8 October, Ks scale", star["w"] + kw - median(v), 15.70, 15.85)
check("12 October, Ks scale", star["w"] + kw - median(v) + fade, 16.3, 16.45)

# 5. the VLT image of 2017
V = rows("vlt_similar_stars.csv")
own = float(V[0]["share_of_sep13_brightness"])
sim = [float(r["share_of_sep13_brightness"]) for r in V[1:]]
emp = [float(r["share_of_sep13_brightness"]) for r in rows("vlt_empty_places.csv")]
check("2017: share of the brightness of 13 September", own, 0.6, 0.72)
check(f"scatter at {len(emp)} empty places", mad(emp), 0.14, 0.21)
check(f"similar stars at or below the star's share, of {len(sim)}", sum(x <= own for x in sim), 5, 14)
check("empty places at or above it, of 500", sum(x >= own for x in emp), 10, 26)
check("2017 with 8 October = 1", own / fac, 0.08, 0.105)

# position, detectors, neighbours
check("largest distance from the expected place, arcsec", max(float(r["distance_from_expected_place_mas"]) for r in rows("position_check.csv")) / 1000, 0, 0.014)
check("Roman detectors at 2.1 micron", len({r["detector"] for r in rows("roman_exposures.csv") if r["filter"] == "f213"}), 3, 3)
check("nearest star in the Webb catalogue, arcsec", min(float(r["distance_arcsec"]) for r in rows("close_neighbours.csv") if float(r["distance_arcsec"])), 0.85, 0.9)

# 6. a simple lens
A = lambda u: (u * u + 2) / (u * math.sqrt(u * u + 4))
check("magnification on 12 October if it was 7.1 on 8 October", fac * r12, 3.7, 4.5)
day = lambda t: datetime.fromisoformat(t).timestamp() / 86400
w, o8, o12 = day("2026-09-13T23:53+00:00"), day("2026-10-08T02:00+00:00"), day("2026-10-12T07:21+00:00")
o0 = day("2026-10-01T00:00+00:00")
# u * A(u) grows with u, so the brightness ratio of two dates is at most the ratio of their times from the peak
check("a simple lens 7.1 times brighter on 8 October than on 13 September peaked after October day", o8 - (o8 - w) / (fac + 1) - o0 + 1, 4.8, 5.4)
check("and before October day", o8 + (o8 - w) / (fac - 1) - o0 + 1, 11.5, 12.5)
check("and, brighter on 8 than on 12 October, before October day", (o8 + o12) / 2 - o0 + 1, 10, 10.5)
print("all quoted values reproduced" if not bad else f"{bad} value(s) not reproduced")
sys.exit(1 if bad else 0)
