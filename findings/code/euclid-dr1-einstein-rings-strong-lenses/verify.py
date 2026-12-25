"""Verify the released tables using Python 3. No network or archive access.

The deep sample uses 0.1 arcsec VIS pixels. Colors in the plates combine
asinh-stretched VIS intensity with relative VIS to J and H contrast, normalized
per field. Image descriptions record visual impressions from the earlier review.
IDs beginning E denote imaging selections. D denotes DESI fiber selections.
Coordinates are ICRS degrees. J names truncate to whole seconds. Treat all
survey identifiers as strings. Empty cells indicate unavailable or inapplicable
measurements. Photo flags are the original Euclid flags. Spectra are provisional
foreground associations. Emission SNR values in parentheses refer to individual
line fits. The fiber does not localize a line to an arc.

The radius column holds exploratory SIE estimates for E and VIS residual peaks
or visual replacements for D. Master distances apply only to E and refer to
the 101,144 entries before the separate cluster check. The reference controls
are published Q1 radii or injected radii conditional on detection. The aggregate
counts below document earlier tests. This script does not rerun those searches.
"""
import csv
import math
from collections import Counter
from itertools import combinations
from pathlib import Path
from statistics import median


def read(name):
    with Path(__file__).with_name(name).open(encoding="utf-8", newline="") as stream:
        return list(csv.DictReader(stream))


def require(test, message):
    if not test:
        raise ValueError(message)


def separation(a, b):
    ra, dec = (math.radians(float(a[k])) for k in ("ra_deg", "dec_deg"))
    rb, db = (math.radians(float(b[k])) for k in ("ra_deg", "dec_deg"))
    h = math.sin((dec - db) / 2) ** 2
    h += math.cos(dec) * math.cos(db) * math.sin((ra - rb) / 2) ** 2
    return math.degrees(2 * math.asin(math.sqrt(min(h, 1)))) * 3600


def main():
    rows = read("catalog.csv")
    deep = [r for r in rows if r["sample"] == "deep"]
    fiber = [r for r in rows if r["sample"] == "fiber"]
    require((len(rows), len(deep), len(fiber)) == (85, 39, 46), "Sample counts")
    for key in ("id", "designation"):
        require(len({r[key] for r in rows}) == len(rows), key)
    for r in rows:
        require(0 <= float(r["ra_deg"]) < 360 and -90 <= float(r["dec_deg"]) <= 90, r["id"])
    pairs = [(separation(a, b), a, b) for a, b in combinations(rows, 2)]
    closest = min(v for v, a, b in pairs)
    cross = min(v for v, a, b in pairs if a["sample"] != b["sample"])
    require(closest > 10, "Duplicate within 10 arcsec")
    print(f"{len(rows)} candidates. Minimum {closest:.2f} arcsec, across samples {cross:.2f} arcsec.")
    require(len({r["euclid_object_id"] for r in deep}) == 39, "Euclid IDs")
    require(len({r["desi_targetid"] for r in fiber}) == 46, "DESI IDs")
    for r in deep:
        require(r["grade"] == "Gold-A" and float(r["master_sep_arcsec"]) > 30, r["id"])
        require(not r["emitter_z_spec"] and 0.4 < float(r["radius_est_arcsec"]) < 2.5, r["id"])
    spectra = Counter(r["spec_survey"] for r in deep if r["lens_z_spec"])
    photo = [r for r in deep if r["lens_z_photo"]]
    require(len(photo) == 36 and spectra == {"DESI DR1": 2, "SDSS DR17": 1}, "Lens redshifts")
    print("Deep sample", len(deep), "photo-z", len(photo), "flagged",
          sum(int(r["photo_flags"]) != 0 for r in photo), "spectra", dict(spectra))
    for r in fiber:
        require(float(r["emitter_z_spec"]) > float(r["lens_z_spec"]) + 0.1, r["id"])
    grades = Counter(r["grade"] for r in fiber)
    radii = [float(r["radius_est_arcsec"]) for r in fiber]
    small = sum(v < 1 for v in radii)
    require(grades == {"A": 26, "B": 20} and small == 28, "Fiber grades or radii")
    print("Fiber sample", dict(grades), "below one arcsec", small)
    for key in ("radius_est_arcsec", "lens_z_spec", "emitter_z_spec"):
        values = [float(r[key]) for r in fiber]
        print(key, min(values), median(values), max(values))
    controls = read("radius_controls.csv")
    for sample, expected in (("Q1", 8), ("detected_injection", 3)):
        errors = [abs(float(r["fit_arcsec"]) / float(r["reference_arcsec"]) - 1)
                  for r in controls if r["sample"] == sample]
        hits = sum(v <= 0.15 for v in errors)
        require(len(errors) == 10 and hits == expected, sample)
        print(sample, f"{hits}/10 within 15%, median absolute error {median(errors):.2%}")
    print("Recorded controls and selections")
    for label, hits, total in [
        ("Plausible or better in second review", 41 + 48, 91),
        ("Q1 A detector at frozen threshold", 232, 253),
        ("Q1 A including visual grades at frozen threshold", 153, 253),
        ("Q1 A detector at review cut", 220, 253),
        ("Q1 A including visual grades at review cut", 147, 253),
        ("Simulations at frozen threshold", 576, 1189),
        ("Simulations at review cut", 433, 1189),
        ("Spirals after visual review", 8, 110437),
        ("Shifted fields after visual review", 0, 1183),
        ("DESI spectral detections", 562, 185907),
        ("DESI shuffled", 27, 18687),
        ("DESI shuffled excluding real hits", 19, 18687),
        ("Known spectral matches retained", 15, 19),
    ]:
        print(label, f"{hits}/{total} ({hits/total:.4%})")


if __name__ == "__main__":
    main()
