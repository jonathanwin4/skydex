#!/usr/bin/env python3
"""Recompute the counts, recovery rates and 95% limits quoted in this entry.

Standard library only. It checks the arithmetic of the attached tables.
It does not download images or repeat the searches.
"""
import csv
import math
from pathlib import Path

HERE = Path(__file__).resolve().parent


def read(name):
    with open(HERE / name, newline="", encoding="utf-8") as handle:
        return list(csv.DictReader(handle))


def poisson_upper(count, level=0.95):
    """Classical Poisson upper limit on the mean for an observed count."""
    low, high = 0.0, 50.0
    for _ in range(200):
        mid = (low + high) / 2
        tail = sum(math.exp(-mid) * mid**k / math.factorial(k) for k in range(count + 1))
        low, high = (mid, high) if tail > 1 - level else (low, mid)
    return low


def check(label, got, want):
    if isinstance(got, float) or isinstance(want, float):
        ok = math.isclose(got, want, abs_tol=0.006)
    else:
        ok = got == want
    print(f"{'ok  ' if ok else 'FAIL'} {label}: {got if not isinstance(got, float) else round(got, 3)}")
    return ok


results = []

objects = read("tno_objects.csv")
imaged = [o for o in objects if o["images_inspected"] == "yes"]
reported = [o for o in objects if o["status"].startswith("submitted")]
results.append(check("objects listed", len(objects), 47))
results.append(check("objects with inspected images", len(imaged), 40))
results.append(check("objects reported to the MPC", len(reported), 6))
results.append(check("overlaps removed", len(read("excluded_overlaps.csv")), 9))

astrometry = read("submitted_astrometry.csv")
for name in sorted({row["object"] for row in astrometry}):
    nights = {row["utc"][:10] for row in astrometry if row["object"] == name}
    results.append(check(f"nights for {name}", len(nights), 3))

fields = {f["field"]: f for f in read("distant_search_fields.csv")}
used = [k for k, f in fields.items() if f["used_for_limit"] == "yes"]
injections = read("distant_search_injections.csv")
results.append(check("fields used for the limit", used, ["D5", "D7", "D8"]))
results.append(check("independent area, square degrees", sum(float(fields[k]["area_sq_deg"]) for k in used), 7.511))

upper0, upper1 = poisson_upper(0), poisson_upper(1)
for row in read("distant_search_limits.csv"):
    lo, hi = float(row["mag_lo"]), float(row["mag_hi"])
    area = 0.0
    for k in used:
        sample = [int(i["recovered"]) for i in injections if i["field"] == k and lo <= float(i["mag_corrected"]) < hi]
        area += float(fields[k]["area_sq_deg"]) * sum(sample) / len(sample)
    results.append(check(f"effective area at {lo}-{hi}", area, float(row["eff_area_sq_deg"])))
    results.append(check(f"limit at {lo}-{hi}, no real object", upper0 / area, float(row["ul95_zero"])))
    results.append(check(f"limit at {lo}-{hi}, one real object", upper1 / area, float(row["ul95_one"])))

candidates = read("distant_search_candidates.csv")
results.append(check("distant candidates vetted", len(candidates), 776))
results.append(check("candidates confirmed", sum(c["verdict"] == "confirmed" for c in candidates), 0))

for row in read("euclid_activity_limits.csv"):
    limit = row["active_fraction_limit_95_percent"]
    if limit:
        # Lower bound on the limit: every one of 2,857 asteroids searched at the raw recovery rate.
        simple = 100 * upper0 / (2857 * int(row["recovered"]) / int(row["injected"]))
        results.append(check(f"{row['feature']} at {row['surface_brightness_mag_arcsec2']}: published limit within 20% of the unweighted value",
                             abs(simple - float(limit)) / float(limit) < 0.2, True))

print(f"\n{sum(results)} of {len(results)} checks passed")
raise SystemExit(0 if all(results) else 1)
