#!/usr/bin/env python3
"""Recompute every headline count from the attached tables. Standard library only."""
import csv, json, math
from pathlib import Path
from statistics import median

HERE = Path(__file__).resolve().parent
read = lambda name: list(csv.DictReader(open(HERE / name, newline="")))
yes = lambda v: v == "True"


def check(label, got, want, tol=0):
    ok = abs(got - want) <= tol
    print(f"{'PASS' if ok else 'FAIL'}  {label}: {got if tol == 0 else round(got, 4)}")
    assert ok, f"{label}: got {got}, expected {want}"


def sep_arcsec(a, b):
    r1, d1, r2, d2 = (math.radians(float(x)) for x in (a["ra_deg"], a["dec_deg"], b["ra_deg"], b["dec_deg"]))
    h = math.sin((d2 - d1) / 2) ** 2 + math.cos(d1) * math.cos(d2) * math.sin((r2 - r1) / 2) ** 2
    return math.degrees(2 * math.asin(math.sqrt(h))) * 3600


cat = read("catalog.csv")
by = {s: [r for r in cat if r["survey"] == s] for s in ("GALEX", "TESS", "DESI DR1")}
g, t, d = by.values()

check("events in the batch", len(cat), 357)
check("unique event identifiers", len({r["event_id"] for r in cat}), 357)
check("distinct host stars", len({r["host"] for r in cat}), 249)

check("GALEX events", len(g), 37)
check("GALEX hosts", len({r["host"] for r in g}), 37)
check("GALEX events at 3 sigma or more in FUV", sum(float(r["fuv_sigma"] or 0) >= 3 for r in g), 10)
check("GALEX M dwarfs", sum(r["host_class"] == "M dwarf" for r in g), 29)
check("GALEX late-M/ultracool-locus candidates", sum(r["host_class"].startswith("late-M") for r in g), 6)
check("GALEX K dwarfs", sum(r["host_class"] == "K dwarf" for r in g), 2)
check("GALEX lowest significance is at least 10", float(min(float(r["significance_sigma"]) for r in g) >= 10), 1)
check("GALEX median log NUV energy", median(float(r["log10_energy_erg"]) for r in g), 31.71, 0.01)

tier1 = [r for r in t if yes(r["tess_tier1_provisional"])]
post = [r for r in t if yes(r["tess_post_catalog_s73_s109"])]
check("TESS events", len(t), 266)
check("TESS hosts", len({r["host"] for r in t}), 158)
check("TESS provisional new flare stars", len({r["host"] for r in tier1}), 29)
check("TESS flares on those stars", len(tier1), 51)
check("TESS post-catalogue events", len(post), 263)
check("TESS post-catalogue hosts", len({r["host"] for r in post}), 155)
check("TESS earliest post-catalogue sector", min(int(r["observation"].split()[1]) for r in post), 73)
check("TESS events inspected one by one", sum(yes(r["individually_inspected"]) for r in t), 30)
check("TESS events of 1e34 erg or more", sum(float(r["log10_energy_erg"] or 0) >= 34 for r in t), 112)

check("DESI events", len(d), 54)
check("DESI Gold", sum(r["desi_tier"] == "Gold" for r in d), 43)
check("DESI Silver", sum(r["desi_tier"] == "Silver" for r in d), 11)

for a, b in (("GALEX", "TESS"), ("GALEX", "DESI DR1"), ("TESS", "DESI DR1")):
    check(f"pairs within 30 arcsec, {a} and {b}", sum(sep_arcsec(p, q) < 30 for p in by[a] for q in by[b]), 0)
    shared = {r["gaia_dr4_id"] for r in by[a]} & {r["gaia_dr4_id"] for r in by[b]}
    check(f"shared Gaia identifiers, {a} and {b}", len(shared), 0)

sup = json.loads((HERE / "supporting_results.json").read_text())
wd = sup["galex"]
years = wd["white_dwarf_visits"] * wd["mean_visit_hours"] / 8766
check("white-dwarf star-years searched", years, 5.5, 0.01)
check("white-dwarf 95% upper limit per star per year", -math.log(0.05) / years, 0.55, 0.01)

swift = read("swift_uvot_stellar_flares.csv")
sw = sup["swift_uvot"]
check("Swift flares listed", len(swift), sw["rows_released"])
check("Swift flares in the census", len(swift) + sw["rows_only_in_totals"], sw["stellar_flares"])
stack = sw["xrt_stack"]
check("Swift X-ray counts, observed over expected", stack["observed"] / stack["expected"], 1.40, 0.005)

kep = read("kepler_bright_flares.csv")
for star, n, m in (("GJ 1243", 109, 51), ("GJ 1245AB", 61, 34)):
    rows = [r for r in kep if r["star"] == star]
    check(f"Kepler bright flares, {star}", len(rows), n)
    check(f"Kepler strict clipped peaks, {star}", sum(float(r["matched"]) == 1 for r in rows), m)
check("Kepler peaks flagged as cosmic rays", sum(yes(r["flagged"]) for r in kep), 166)
check("Kepler peaks lowered by any correction", sum(float(r["peak_flux_loss_any_correction"] or 0) > 0 for r in kep), 164)
print("All checks passed.")
