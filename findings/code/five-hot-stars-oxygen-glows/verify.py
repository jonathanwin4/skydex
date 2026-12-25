#!/usr/bin/env python3
"""Recomputes the numbers quoted for the five oxygen glows from the tables in this folder.
Standard library only, a few seconds. Exit code 0 when every number agrees with results.json."""
import csv
import json
import math
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
RESULTS = json.loads((HERE / "results.json").read_text())
bad, used = [], set()


def table(name):
    with open(HERE / name, newline="") as f:
        return list(csv.DictReader(f))


def check(key, value, digits=1):
    want, tol = RESULTS[key]["value"], RESULTS[key]["tolerance"]
    used.add(key)
    ok = abs(value - want) <= tol + 1e-9
    if not ok:
        bad.append(key)
    print(f"  {'ok ' if ok else 'BAD'} {key}: {value:.{digits}f} (quoted {want})")


def wmean(pairs, clip=5.0):
    """Weighted mean and error; values more than 5 errors from the mean are left out."""
    keep = list(pairs)
    for _ in range(4):
        w = [1 / e ** 2 for _, e in keep]
        m = sum(v * a for (v, _), a in zip(keep, w)) / sum(w)
        new = [(v, e) for v, e in pairs if abs(v - m) < clip * e]
        if new == keep or len(new) < 2:
            break
        keep = new
    w = [1 / e ** 2 for _, e in keep]
    return sum(v * a for (v, _), a in zip(keep, w)) / sum(w), 1 / math.sqrt(sum(w))


def combine(pairs):
    w = [1 / e ** 2 for _, e in pairs]
    return sum(v * a for (v, _), a in zip(pairs, w)) / sum(w), 1 / math.sqrt(sum(w))


FIVE = ["PG 0046+078", "WDJ0809+1924", "PG 1629+081", "TON 353", "HS 0615+6535"]
STARS = FIVE + ["PG 0834+501"]  # the last one is measured in the same way but not counted
NO_LINE = ["WDJ0228+1520", "WDJ1705+2120", "WDJ1739+3708"]
key = lambda star: star.lower().replace(" ", "").replace("+", "p")

# ------------------------------------------------ 1. spectra: inside minus outside, one instrument at a time
print("Spectra: 5007 line inside each region minus 22 to 60 arcmin away")
growth = {}
for r in table("control_wavelengths.csv"):
    if not r["error"]:
        continue  # no usable spectrum at this wavelength
    growth.setdefault((r["region"], r["instrument"]), []).append(float(r["inside_minus_outside"]) / float(r["error"]))
growth = {k: max(1.0, math.sqrt(sum(x * x for x in v) / len(v))) if len(v) > 10 else 1.5 for k, v in growth.items()}
spec = {}
for name in ("spectra_glows.csv", "spectra_no_line.csv", "spectra_empty_1.csv", "spectra_empty_2.csv"):
    for r in table(name):
        d = spec.setdefault((r["region"], r["instrument"]), {})
        for line in ("5007", "4959"):
            if r["f" + line]:
                d.setdefault((line, r["in_or_out"]), []).append((float(r["f" + line]), float(r["e" + line])))
line = {}
for (region, inst), d in spec.items():
    for l in ("5007", "4959"):
        a, b = wmean(d[l, "in"]), wmean(d[l, "out"])
        line.setdefault((region, l), {})[inst] = (a[0] - b[0], math.hypot(a[1], b[1]) * growth[region, inst])


def sigma(region, l="5007", only=None):
    p = [v for i, v in line[region, l].items() if only is None or i in only]
    if not p:
        return None
    m, e = combine(p)
    return m / e


SLOAN = ("SDSS", "BOSS", "SDSS-V")
for s in STARS:
    check(key(s) + "_5007_sigma", sigma(s))
    if ("DESI" in line[s, "5007"]):
        check(key(s) + "_desi_sigma", sigma(s, only=("DESI",)))
    if s in ("PG 0046+078", "WDJ0809+1924", "TON 353", "PG 0834+501"):
        check(key(s) + "_sdss_sigma", sigma(s, only=SLOAN))
check("egb6_sigma", sigma("EGB 6 (known nebula)"))
check("hewett1_sigma", sigma("Hewett 1 (known nebula)"), 0)

check("strongest_5007_sigma", max(sigma(s) for s in FIVE))
check("weakest_5007_sigma", min(sigma(s) for s in FIVE))
both = [s for s in FIVE if min(sigma(s, only=("DESI",)) or 0, sigma(s, only=SLOAN) or 0) > 3]
check("seen_by_both_desi_and_sdss_above_3_sigma", len(both), 0)

print("Three glows whose spectra show no line (1e-17 erg/s/cm2/arcsec2)")
predicted = {r["star"]: float(r["predicted_5007"]) for r in table("no_line.csv")}
for s in NO_LINE:
    m, e = combine(list(line[s, "5007"].values()))
    check(key(s) + "_5007", m, 2)
    check(key(s) + "_5007_error", e, 2)
    check(key(s) + "_5007_predicted", predicted[s], 2)

print("LAMOST spectra (not used): brightness over error at each position")
lam = {r["position"]: r for r in table("lamost.csv")}
for s in ("PG 0046+078", "WDJ0809+1924", "PG 1629+081", "TON 353", "WDJ0524+1832", "PG 0948+534", "EGB 6"):
    check(key(s) + "_lamost_sigma", float(lam[s]["lamost_5007"]) / float(lam[s]["lamost_error"]))
check("pg0948p534_desi_and_sdss_sigma", float(lam["PG 0948+534"]["desi_sdss_5007"]) / float(lam["PG 0948+534"]["desi_sdss_error"]))
near = [r for r in lam.values() if r["kind"] == "counted star"]
check("lamost_spectra_near_four_stars", sum(int(r["lamost_spectra_inside"]) for r in near), 0)
check("lamost_spectra_of_stars", sum(int(r["of_stars"]) for r in near), 0)

print("Empty positions, same recipe")
regions = table("regions.csv")
blind = [r["region"] for r in regions if r["position_chosen"].startswith("without")]
empty = [r["region"] for r in regions if r["kind"] == "empty"]
z = {r: sigma(r) for r in empty}
check("empty_positions", len(empty), 0)
check("empty_positions_chosen_blind", len(blind), 0)
check("empty_max_sigma", max(z.values()))
check("empty_blind_max_sigma", max(z[r] for r in blind))
mean = sum(z.values()) / len(z)
check("empty_scatter", math.sqrt(sum((v - mean) ** 2 for v in z.values()) / len(z)), 2)

print("Partner line at 4959, the five together")
five = [combine(list(line[s, "4959"].values())) for s in FIVE]
m, e = combine(five)
check("five_4959_sigma", m / e)
exp = [combine(list(line[s, "5007"].values()))[0] / 2.98 for s in FIVE]
w = [1 / b ** 2 for _, b in five]
check("five_4959_over_expected", sum(a * t * q for (a, _), t, q in zip(five, exp, w)) / sum(t * t * q for t, q in zip(exp, w)), 2)
check("five_4959_over_expected_error", 1 / math.sqrt(sum(t * t * q for t, q in zip(exp, w))), 2)

# ------------------------------------------------ 2. shape in the NSNS picture
print("NSNS picture: brightness, offset from the star, width")
dist = {r["star"]: float(r["distance_pc"]) for r in table("stars.csv")}
size = []
for r in table("picture.csv"):
    k = key(r["star"])
    check(k + "_glow_R", float(r["excess_within_6_arcmin_R"]), 2)
    check(k + "_offset_arcmin", math.hypot(float(r["centre_east_arcmin"]), float(r["centre_north_arcmin"])))
    if r["star"] in FIVE:
        size.append((float(r["width_at_half_brightness_arcmin"]), dist[r["star"]]))
check("narrowest_arcmin", min(a for a, _ in size), 0)
check("widest_arcmin", max(a for a, _ in size), 0)
check("smallest_pc", min(a * d / 3437.75 for a, d in size))
check("largest_pc", max(a * d / 3437.75 for a, d in size))

# ------------------------------------------------ 3. search counts
print("Search: how many positions pass the brightness cut (score above 4)")
sc = table("search_scores.csv")
for part, name in (("1", "pilot"), ("2", "wide"), ("3", "pairs")):
    for kind, lab in (("hot star", "stars"), ("random spot", "spots")):
        v = [float(r["score"]) for r in sc if r["search_part"] == part and r["position"] == kind]
        check(f"{name}_{lab}", len(v), 0)
        check(f"{name}_{lab}_pass", sum(x > 4 for x in v), 0)

v = [float(r["score"]) for r in sc if r["search_part"] == "2" and r["position"].startswith("spot 1.2")]
check("wide_second_spots", len(v), 0)
check("wide_second_spots_pass", sum(x > 4 for x in v), 0)

# ------------------------------------------------ 4. chance alignments
print("Chance: blobs in random fields, scaled to the 1,163 hot stars of parts 1 and 2")
f = [r for r in table("random_fields.csv") if r["as_strong_as: TON 353"] != ""]
N = RESULTS["pilot_stars"]["value"] + RESULTS["wide_stars"]["value"]
check("random_fields_used", len(f), 0)
for s in STARS:
    for col, lab in (("as_strong_as: ", "as_strong"), ("as_strong_and_as_close: ", "as_strong_and_close")):
        share = sum(float(r[col + s]) / float(r["usable_cells"]) for r in f) / len(f)
        check(f"{key(s)}_chance_{lab}", N * share, 2)

# ------------------------------------------------ 5. speed of the gas
print("Speed of the gas (km/s), mean of the instruments")
sp = {}
for r in table("gas_speed.csv"):
    sp.setdefault(r["star"], []).append((float(r["speed_km_s"]), float(r["error_km_s"])))
for s in STARS:
    m, e = combine(sp[s])
    check(key(s) + "_gas_speed", m, 0)
    check(key(s) + "_gas_speed_error", e, 0)

left = set(RESULTS) - used
print(f"\n{len(used)} numbers checked, {len(bad)} disagree" + (f"; not checked: {sorted(left)}" if left else ""))
sys.exit(1 if bad or left else 0)
