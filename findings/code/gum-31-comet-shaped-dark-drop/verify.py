#!/usr/bin/env python3
"""Recomputes the numbers quoted in the entry from the tables in this folder (standard library only)."""
import csv, json, math, statistics as st
from pathlib import Path

D = Path(__file__).resolve().parent
rows = lambda n: list(csv.DictReader(open(D / n, encoding="utf-8")))
bad = []


def check(label, value, low, high):
    ok = low <= value <= high
    print(f"{'ok  ' if ok else 'FAIL'} {label}: {value:.4g} (quoted range {low:g} to {high:g})")
    if not ok:
        bad.append(label)


def mad_sigma(object_value, spots):
    m = st.median(spots)
    return (object_value - m) / (1.4826 * st.median(abs(x - m) for x in spots))


# 1. Roman: depth of the shadow and the scatter of the glow around it
depth = {(r["object"], r["filter"]): r for r in rows("roman_depths.csv")}
for (obj, f), want in {("drop", "F062"): (14, 4), ("drop", "F087"): (25, 8), ("drop", "F106"): (20, 7), ("drop", "F158"): (-6, 6),
                       ("drop", "F213"): (-12, 3), ("sibling", "F062"): (4.4, 0.8), ("sibling", "F087"): (-1, 3), ("sibling", "F106"): (-6, 4),
                       ("sibling", "F158"): (-26, 9), ("sibling", "F213"): (-16, 6)}.items():
    r = depth[obj, f]
    d = 100 * (1 - float(r["core_MJy_sr"]) / float(r["surroundings_MJy_sr"]))
    check(f"Roman {obj} {f}, percent darker", d, want[0] - 0.6, want[0] + 0.6)
    check(f"Roman {obj} {f}, scatter of the glow in percent", 100 * float(r["glow_scatter_fraction"]), want[1] - 0.6, want[1] + 0.6)

# 2. Size and least mass from the shadow (2.7 Jupiter masses per square arcsec per visual magnitude at 2.3 kpc)
AV = {"F062": 0.86, "F087": 0.55, "F106": 0.39}
px = rows("shadow_pixels.csv")
for obj, size, mass in (("drop", (2.1, 3.2), {"F062": (2.0, 2.2), "F087": (5.5, 5.7), "F106": (4.4, 4.6)}), ("sibling", (1.3, 1.5), {"F062": (0.17, 0.21)})):
    p = [r for r in px if r["object"] == obj]
    e, n = [float(r["east_arcsec"]) for r in p], [float(r["north_arcsec"]) for r in p]
    a, b, c = st.variance(e), st.variance(n), sum((x - st.mean(e)) * (y - st.mean(n)) for x, y in zip(e, n)) / (len(p) - 1)
    t, q = (a + b) / 2, math.hypot((a - b) / 2, c)
    ax = [4 * math.sqrt(t - q), 4 * math.sqrt(t + q)]
    if obj == "drop":
        check("position angle of the dark core, degrees", 180 + math.degrees(math.atan2(2 * c, b - a)) / 2, 197, 199)
    for k in (0, 1):
        check(f"{obj} axis {k + 1} in arcsec", ax[k], size[k] - 0.06, size[k] + 0.06)
    check(f"{obj} mean radius in au at 2.3 kpc", sum(ax) / 4 * 2300, *((2950, 3150) if obj == "drop" else (1500, 1650)))
    for f, (lo, hi) in mass.items():
        check(f"{obj} least mass from {f}, Jupiter masses", sum(1.086 / AV[f] * math.log(max(1 / float(r[f]), 1)) for r in p) * 0.055 ** 2 * 2.7, lo, hi)

# 3. DECam and VST: contrast against random spots of the same size and similar glow (DECam 1,000, VST 200)
dec = rows("decam_controls.csv")
for (obj, band), (lo, hi) in {("drop", "g"): (2.8, 3.1), ("drop", "r"): (4.8, 4.95), ("drop", "i"): (7.65, 7.75), ("drop", "z"): (6.55, 6.65), ("drop", "Y"): (2.8, 3.1),
                              ("sibling", "r"): (2.8, 3.4), ("sibling", "g"): (-1, 1), ("sibling", "i"): (-1.5, 1), ("sibling", "z"): (-1, 1), ("sibling", "Y"): (-1, 1)}.items():
    x = {r["spot"]: float(r["contrast"]) for r in dec if r["object"] == obj and r["band"] == band}
    o = x.pop("object")
    check(f"DECam {obj} {band}, sigma ({sum(v >= o for v in x.values())} of {len(x)} spots as dark)", mad_sigma(o, list(x.values())), lo, hi)
for r in rows("decam_second_measure.csv"):
    check(f"DECam drop {r['band']}, second measure, sigma", (float(r["drop_contrast"]) - float(r["median_contrast"])) / float(r["scatter_1.4826_MAD"]), 5.7, 5.9)
for obj, (lo, hi) in {"drop": (2.3, 2.9), "sibling": (3.0, 3.6)}.items():
    x = {r["spot"]: float(r["contrast"]) for r in rows("vst_controls.csv") if r["object"] == obj}
    o = x.pop("object")
    check(f"VST hydrogen light {obj}, sigma ({sum(v >= o for v in x.values())} of {len(x)} spots as dark)", mad_sigma(o, list(x.values())), lo, hi)

# 4. Single Roman exposures
one = rows("single_exposures.csv")
for f, (lo, hi) in {"F062": (0.11, 0.13), "F087": (0.20, 0.22), "F106": (0.18, 0.20)}.items():
    for r in one:
        if r["filter"] == f:
            check(f"single exposure {r['exposure'].split('_')[1]} {f}, depth", 1 - float(r["core"]) / float(r["surroundings"]), lo, hi)

# 5. Directions
pl = {r["name"]: (float(r["ra_deg"]), float(r["dec_deg"])) for r in rows("places.csv")}


def to(a, b):
    dx, dy = (pl[b][0] - pl[a][0]) * math.cos(math.radians(pl[a][1])) * 60, (pl[b][1] - pl[a][1]) * 60
    return math.hypot(dx, dy), math.degrees(math.atan2(dx, dy)) % 360


check("drop to HD 92206 A, arcmin", to("drop", "HD 92206 A")[0], 8.3, 8.5)
away = (to("drop", "HD 92206 A")[1] + 180) % 360
check("direction away from HD 92206 A, degrees", away, 161.5, 162.8)
check("direction away from HD 92206 B, degrees", (to("drop", "HD 92206 B")[1] + 180) % 360, 161.5, 163)
check("direction away from HD 92206 C, degrees", (to("drop", "HD 92206 C (CD-57 3378)")[1] + 180) % 360, 157.5, 159)
check("drop to HD 92207, arcmin", to("drop", "HD 92207")[0], 2.3, 2.4)
check("direction to HD 92207, degrees", to("drop", "HD 92207")[1], 304, 306)
check("drop to sibling, arcmin", to("drop", "sibling")[0], 15.2, 15.4)
check("sibling to HD 92206 A, degrees", to("sibling", "HD 92206 A")[1], 223.5, 225)
check("drop to gas clump 37, arcsec", 60 * to("drop", "clump 37")[0], 44, 47)
check("sibling to gas clump 47, arcsec", 60 * to("sibling", "clump 47")[0], 18, 20)
tail = []
for f in ("F087", "F106"):
    r = [(float(x["north_arcsec"]), (float(x["west_edge_east_arcsec"]) + float(x["east_edge_east_arcsec"])) / 2) for x in rows("tail_edges.csv") if x["filter"] == f]
    mx, my = st.mean(x for x, _ in r), st.mean(y for _, y in r)
    s = sum((x - mx) * (y - my) for x, y in r) / sum((x - mx) ** 2 for x, _ in r)
    tail.append(math.degrees(math.atan2(-s, -1)) % 360)
    check(f"tail axis in {f}, degrees", tail[-1], 169.5, 171.5)
off = abs(st.mean(tail) - away)
check("tail against the direction away from HD 92206 A, degrees", off, 7.5, 9)
check("share of random tails that would fit as well", 2 * off / 360, 0.04, 0.055)

# 6. Red sources seen through the dark core
red = [(math.hypot(float(r["east_arcsec"]), float(r["north_arcsec"])), float(r["east_arcsec"]), float(r["north_arcsec"]), float(r["flux_F213"])) for r in rows("red_stars.csv")]
halo = lambda r: any(0 < math.hypot(r[1] - q[1], r[2] - q[2]) < 0.45 and q[3] >= 4 * r[3] for q in red)  # peak in the halo of a much brighter star
red = [r for r in red if not halo(r)]
inside = [r for r in red if r[0] < 1.6]
check("red sources inside the dark core", len(inside), 3, 3)
check("nearest one to the darkest place (0.0 E, 0.3 N), arcsec", min(math.hypot(r[1], r[2] - 0.3) for r in inside), 0.8, 1.0)
faint, area = min(r[3] for r in inside), ((255 - 18) * 0.055) ** 2 - 28
check("field stars that bright expected by chance in the same 8 square arcsec", sum(r[0] > 3 and r[3] >= faint for r in red) / area * 8, 1.4, 1.8)

# 7. Rough estimate only: mass if the extra redness of those sources comes from dust in the drop alone
col = lambda r: -2.5 * math.log10(max(float(r["flux_F158"]), 1e-3) / float(r["flux_F213"]))
dist = lambda r: math.hypot(float(r["east_arcsec"]), float(r["north_arcsec"]))
keep = {(r[1], r[2]) for r in red}
stars = [r for r in rows("red_stars.csv") if (float(r["east_arcsec"]), float(r["north_arcsec"])) in keep]
extra = st.median(col(r) for r in stars if dist(r) < 1.6) - st.median(col(r) for r in stars if dist(r) > 3)
for a in (5.15, 8.0):
    check(f"rough mass if spread over {a} square arcsec, Jupiter masses", extra / (0.19 - 0.11) * 2.7 * a, 135, 225)

json.loads((D / "searches.json").read_text(encoding="utf-8"))
print("\nALL CHECKS PASSED" if not bad else f"\n{len(bad)} CHECK(S) FAILED: {bad}")
raise SystemExit(bool(bad))
