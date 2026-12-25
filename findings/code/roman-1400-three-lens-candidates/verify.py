#!/usr/bin/env python3
"""Recomputes the numbers quoted for the three lens candidates from the tables in this folder.
Standard library only, about a second. Exit code 0 when every number agrees with results.json."""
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


SHORT = {"J022010.8-173235": "j0220", "J022723.0-205813": "j0227", "J022151.0-223340": "j0221"}
ab = lambda nmgy: 22.5 - 2.5 * math.log10(nmgy)

# ---------------------------------------------------------------- 1. light of the arcs in DECam
print("DECam: light of each arc divided by its error, in two fits")
print("(error = scatter of the same fit with the arc turned to other angles; in fit 2 at least the formal error)")
turned = {}
for r in table("decam_controls.csv"):
    turned.setdefault((r["object"], r["part"], r["fit"], r["band"]), []).append(float(r["flux_nmgy"]))
flux, err, f158 = {}, {}, {}
for r in table("decam_fluxes.csv"):
    k = (r["object"], r["part"], r["fit"], r["band"])
    flux[k] = float(r["flux_nmgy"])
    if r["part"] == "galaxy":
        continue
    c = turned[k]
    err[k] = max(math.sqrt(sum(v * v for v in c) / len(c)), float(r["fit_error_nmgy"] or 0))
    f158[k] = float(r["f158_flux_nmgy"])
sig = lambda k: flux[k] / err[k]
MAIN = {"J022010.8-173235": "main arc", "J022723.0-205813": "arc", "J022151.0-223340": "arc and west image"}
for o, part in MAIN.items():
    for b in "griz":
        s = [sig((o, part, f, b)) for f in "12"]
        check(f"{SHORT[o]}_{b}_weaker_sigma", min(s))
        check(f"{SHORT[o]}_{b}_stronger_sigma", max(s))
    check(f"{SHORT[o]}_best_band_weaker_fit_sigma", max(min(sig((o, part, f, b)) for f in "12") for b in "griz"))
o = "J022151.0-223340"
check("j0221_arc_alone_g_weaker_sigma", min(sig((o, "arc", f, "g")) for f in "12"))
check("j0221_west_alone_g_weaker_sigma", min(sig((o, "west image", f, "g")) for f in "12"))
check("j0227_second_image_best_decam_sigma", max(sig(("J022723.0-205813", "second image", "2", b)) for b in "griz"))

print("Colours")
col = lambda o, p, f: ab(flux[o, p, f, "g"]) - ab(f158[o, p, f, "g"])
check("j0221_arc_g_minus_f158", col(o, "arc", "2"), 2)
check("j0221_west_g_minus_f158", col(o, "west image", "2"), 2)
check("j0221_arc_g_minus_f158_fit1", col(o, "arc", "1"), 2)
check("j0221_west_g_minus_f158_fit1", col(o, "west image", "1"), 2)
e = lambda p: 1.0857 / sig((o, p, "1", "g"))
check("j0221_colour_difference_fit1_sigma", (col(o, "west image", "1") - col(o, "arc", "1")) / math.hypot(e("arc"), e("west image")))
o = "J022010.8-173235"
rz = lambda p: ab(flux[o, p, "2", "r"]) - ab(flux[o, p, "2", "z"])
check("j0220_main_arc_r_minus_z", rz("main arc"))
check("j0220_galaxy_r_minus_z", rz("galaxy"))
up, mn = (o, "upper arc", "2", "g"), (o, "main arc", "2", "g")
check("j0220_upper_arc_g_sigma", sig(up))
check("j0220_upper_to_main_g_over_f158", (flux[up] / f158[up]) / (flux[mn] / f158[mn]), 0)

print("DR10 catalogue, made from the ground images alone: source on the main arc of J022010.8-173235")
g, a = table("dr10_catalogue.csv")
west = (float(g["ra_deg"]) - float(a["ra_deg"])) * 3600 * math.cos(math.radians(float(g["dec_deg"])))
north = (float(a["dec_deg"]) - float(g["dec_deg"])) * 3600
check("j0220_dr10_source_west_arcsec", west, 2)
check("j0220_dr10_source_north_arcsec", north, 2)

# ---------------------------------------------------------------- 2. predicted against seen
print("Lens model: distance between the predicted and the seen place, and brightness difference")
miss, faint = {}, {}
for r in table("predicted_and_seen.csv"):
    if not r["seen_west_arcsec"]:
        continue
    d = math.hypot(float(r["predicted_west_arcsec"]) - float(r["seen_west_arcsec"]),
                   float(r["predicted_north_arcsec"]) - float(r["seen_north_arcsec"]))
    miss.setdefault(SHORT[r["object"]], []).append(d)
    for way in ("", "aperture_"):
        if r[f"seen_f158_{way}ab"]:
            faint.setdefault(SHORT[r["object"]], []).append(float(r[f"seen_f158_{way}ab"]) - float(r[f"predicted_f158_{way}ab"]))
for s in ("j0227", "j0221"):
    check(f"{s}_miss_min_arcsec", min(miss[s]), 2)
    check(f"{s}_miss_max_arcsec", max(miss[s]), 2)
    check(f"{s}_fainter_min_mag", min(faint[s]), 2)
    check(f"{s}_fainter_max_mag", max(faint[s]), 2)

print("Same fit on ordinary galaxies with a chance neighbour")
m = table("model_controls.csv")
check("model_controls", len(m), 0)
check("model_controls_false_prediction", sum(r["clear_second_image_predicted"] == "yes" for r in m), 0)

# ---------------------------------------------------------------- 3. mass inside the ring
print("Mass inside the ring in 1e11 Suns (flat universe, H0 = 70, matter 0.3), for ASSUMED source redshifts")


def comoving(z, n=2000):
    h = z / n
    f = lambda t: 1 / math.sqrt(0.3 * (1 + t) ** 3 + 0.7)
    return 299792.458 / 70 * h / 3 * (f(0) + f(z) + sum((4 if i % 2 else 2) * f(i * h) for i in range(1, n)))


def mass(theta, zl, zs):
    dl, ds = comoving(zl) / (1 + zl), comoving(zs) / (1 + zs)
    dls = (comoving(zs) - comoving(zl)) / (1 + zs)
    return 299792.458 ** 2 / (4 * 4.30091e-3) * (theta / 206264.8) ** 2 * dl * 1e6 * ds / dls / 1e11


for r in table("lenses.csv"):
    s, t, zl = SHORT[r["object"]], float(r["ring_radius_arcsec"]), float(r["lens_redshift"])
    check(f"{s}_mass_far_source", mass(t, zl, float(r["assumed_source_redshift_high"])))
    check(f"{s}_mass_near_source", mass(t, zl, float(r["assumed_source_redshift_low"])))

left = set(RESULTS) - used
if left:
    print("not recomputed:", ", ".join(sorted(left)))
print("ALL AGREE" if not bad and not left else f"PROBLEM: {bad or sorted(left)}")
sys.exit(1 if bad or left else 0)
