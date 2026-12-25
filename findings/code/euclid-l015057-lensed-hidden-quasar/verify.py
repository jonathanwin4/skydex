#!/usr/bin/env python3
"""Recomputes the numbers quoted for EUCL-DR1-L015057 from the tables in this folder.
Standard library only, a second. Exit code 0 when every number agrees with results.json.
line_fits.csv holds our measurements of the Euclid spectra; fit_lines.py repeats them from the public file."""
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


def check(key, value, digits=2):
    want, tol = RESULTS[key]["value"], RESULTS[key]["tolerance"]
    used.add(key)
    ok = abs(value - want) <= tol + 1e-9
    if not ok:
        bad.append(key)
    print(f"  {'ok ' if ok else 'BAD'} {key}: {value:.{digits}f} (quoted {want})")


# ------------------------------------------------------------------ 1. WISE
print("WISE colours (Vega) and the usual limits for active galaxy nuclei")
wise = {r["quantity"]: float(r["value"]) for r in table("catalogues.csv") if r["telescope"] == "WISE"}
a, b = wise["W1"] - wise["W2"], wise["W2"] - wise["W3"]
check("W1_minus_W2", a)
check("W2_minus_W3", b)
print("   W1-W2 >= 0.8 (arXiv:1205.0811):", a >= 0.8)
wedge = 0.315 * b - 0.222 < a < 0.315 * b + 0.796 and a > -3.172 * b + 7.624
print("   inside the W1-W2-W3 wedge (arXiv:1208.2530):", wedge)
if not (a >= 0.8 and wedge):
    bad.append("WISE limits")
f1, f2 = 309.54 * 10 ** (-0.4 * wise["W1"]) * 1e6, 171.787 * 10 ** (-0.4 * wise["W2"]) * 1e6
print(f"   W1 {f1:.0f} and W2 {f2:.0f} microjansky")
lc = table("wise_lightcurve.csv")
ctl = table("wise_controls.csv")
for band in ("W1", "W2"):
    m = [float(r[band + "_mag"]) for r in lc]
    s = [math.hypot(float(r[band + "_err"]), 0.02) for r in lc]
    mean = sum(v / e ** 2 for v, e in zip(m, s)) / sum(1 / e ** 2 for e in s)
    chi = sum(((v - mean) / e) ** 2 for v, e in zip(m, s)) / (len(m) - 1)
    check(band + "_reduced_chi2", chi)
    check(band + "_range_mag", max(m) - min(m))
    check(band + "_fading_mag", sum(m[-5:]) / 5 - sum(m[:5]) / 5)
    print(f"   sources of similar brightness that vary more in {band}: "
          f"{sum(float(r[band + '_reduced_chi2']) >= chi for r in ctl)} of {len(ctl)}")

# ------------------------------------------------------------------ 2. lines in the Euclid spectra
print("Lines in the Euclid spectra (line_fits.csv)")
fits = table("line_fits.csv")


def row(quantity, spectrum="SE image"):
    r = next(r for r in fits if r["quantity"] == quantity and r["spectrum"] == spectrum)
    return float(r["value"]), float(r["error"] or 0)


for name, tag in (("SE image", "SE"), ("ring centre", "ring")):
    for ln, key in (("[O II] 3729", "OII"), ("[Ne III] 3870", "NeIII"), ("narrow H-beta", "Hbeta")):
        v, e = row(ln, name)
        check(f"{tag}_{key}_sigma", v / e, 1)
v, e = row("[O III] 5008 flux of the SE image")
check("SE_OIII_sigma", v / e, 0)
nw, e = row("[O III] 5008 flux of the NW image", "ring centre")
check("NW_OIII_sigma", nw / e, 0)
check("NW_over_SE_OIII_strength", nw / row("[O III] 5008 flux of the SE image", "ring centre")[0], 1)
z_se, z_nw = (row("redshift from [O III], all exposures", s + " image")[0] for s in ("SE", "NW"))
check("NW_minus_SE_km_s", (z_nw - z_se) / (1 + z_se) * 299792.458, 0)
for key, q in (("chi2_with_SE_line", "chi2, every point emits"), ("chi2_without_SE_line", "chi2, no line from the SE image"),
               ("chi2_Halpha_reading", "chi2, H-alpha and [N II] at z = 1.57"), ("chi2_single_line", "chi2, one line instead of the pair")):
    check(key, row(q, "both")[0], 0)

print("SE spectrum: wavelength of [O III] 5008 in five exposures (RGS000 and RGS180 spread the light in opposite directions)")
m = {}
for r in fits:
    if r["quantity"] == "[O III] 5008 in one exposure":
        print(f"   {r['exposure']} {r['grism']} tilt {r['tilt_deg']:>2s}: {r['value']} +- {r['error']} Angstrom")
        m.setdefault(r["grism"], []).append(float(r["value"]))
m = {k: sum(v) / len(v) for k, v in m.items()}
check("SE_redshift", (m["RGS000"] + m["RGS180"]) / 2 / 5008.24 - 1, 4)
check("SE_line_offset_from_image_arcsec", abs(m["RGS180"] - m["RGS000"]) / 2 / (13.4 / 0.3))

# ------------------------------------------------------------------ 3. open or hidden: broad H-beta
print("Open or hidden? Broad H-beta in the SE spectrum (rest-frame equivalent widths, Angstrom)")
AVERAGE_HB, AVERAGE_O3 = 46.21, 13.23          # average quasar, arXiv:astro-ph/0105231, Table 2
o3, hb = row("[O III] 5008, equivalent width")[0], row("narrow H-beta, equivalent width")[0]
check("SE_OIII_equivalent_width_A", o3, 0)
check("SE_OIII_over_narrow_Hbeta", o3 / hb, 0)
broad = {r["quantity"]: (float(r["value"]), float(r["error"])) for r in fits if r["quantity"].startswith("broad H-beta")}
b, eb = broad["broad H-beta 5000 km/s wide, 4600 to 5150 Angstrom, straight continuum"]
check("SE_broad_Hbeta_equivalent_width_A", b, 0)
check("SE_broad_Hbeta_error_A", eb, 0)
top, etop = max(broad.values())
check("SE_broad_Hbeta_highest_fit_A", top, 0)
check("SE_broad_Hbeta_highest_fit_error_A", etop, 0)
check("OIII_over_broad_Hbeta_lower_limit", o3 / (b + 3 * eb), 1)
check("OIII_over_broad_Hbeta_lower_limit_highest_fit", o3 / (top + 3 * etop), 1)
print(f"   average open quasar: [O III] / broad H-beta = {AVERAGE_O3 / AVERAGE_HB:.2f}")
light = row("continuum at H-beta")[0]
g_se = next(float(r["value"]) for r in table("catalogues.csv") if "SE image" in r["source"] and r["quantity"] == "g") * 3.631
# a quasar of this g brightness: 84% of its g light is continuum (the rest lines), which rises as wavelength^0.44
from_g = g_se * 0.84 * (4862.68 / (4770 / 3.365)) ** 0.44
print(f"   light near H-beta: {light:.0f} microjansky in this spectrum, 34.7 in Euclid's catalogue for the image, {from_g:.0f} for an average quasar of its g brightness")
check("share_of_SE_light_in_its_spectrum", 34.7 / light)
lo, hi = AVERAGE_HB * from_g / light, AVERAGE_HB * 34.7 / light
check("average_quasar_broad_Hbeta_low_A", lo, 0)
check("average_quasar_broad_Hbeta_high_A", hi, 0)
check("average_quasar_disfavoured_low_sigma", (lo - b) / eb, 1)
check("average_quasar_disfavoured_high_sigma", (hi - b) / eb, 1)
check("SE_OIII_equivalent_width_image_alone_A", o3 * light / 34.7, 0)

# ------------------------------------------------------------------ 4. open or hidden: visible against infrared light
print("Open or hidden? Light of all images together against the average open quasar (arXiv:astro-ph/0601558, Table 3)")
SED = {"g": 45.76, "W3": 45.44, "W4": 45.45}   # log of wavelength x brightness at rest 0.142, 3.44 and 6.56 micrometres
g_all = sum(float(r["value"]) for r in table("catalogues.csv") if r["catalogue"] == "Legacy Surveys DR10" and r["quantity"] == "g") * 3.631
dust = 10 ** (0.4 * 3.214 * 0.0332)             # Milky Way dust in front of it
nu = {"g": g_all * dust / 0.4770, "SE": g_se * dust / 0.4770,
      "W3": 31.674e6 * 10 ** (-0.4 * wise["W3"]) / 11.56, "W4": 8.363e6 * 10 ** (-0.4 * wise["W4"]) / 22.09}
for w in ("W3", "W4"):
    check(f"times_too_faint_in_g_against_{w}", nu[w] / nu["g"] * 10 ** (SED["g"] - SED[w]), 0)
    check(f"share_of_{w}_from_open_quasar_as_bright_as_SE", nu["SE"] / nu[w] * 10 ** (SED[w] - SED["g"]), 3)

# ------------------------------------------------------------------ 5. DECam and lens model
print("DECam (Legacy Surveys DR10) and the lens model")
dec = {}
for r in table("catalogues.csv"):
    if r["catalogue"] == "Legacy Surveys DR10":
        dec.setdefault("SE" if "SE image" in r["source"] else "ring", {})[r["quantity"]] = (float(r["value"]), float(r["error"]))
mag = lambda f: 22.5 - 2.5 * math.log10(f)
for k in dec:
    for band in "griz":
        check(f"{k}_{band}_mag", mag(dec[k][band][0]))
    check(f"{k}_g_minus_z", mag(dec[k]["g"][0]) - mag(dec[k]["z"][0]))
    print(f"   {k}: g at {dec[k]['g'][0] / dec[k]['g'][1]:.0f} sigma")
img = {r["part"]: r for r in table("images.csv")}
mod = {}
for r in table("lens_model.csv"):
    if r["row"] == "image of the source position of SE" and r["nearest_observed_image"] in ("SE", "NW"):
        mod.setdefault(r["fit"][0], {})[r["nearest_observed_image"]] = abs(float(r["magnification"]))
ratio = sorted(v["NW"] / v["SE"] for v in mod.values())
check("model_NW_over_SE_low", ratio[0], 1)
check("model_NW_over_SE_high", ratio[1], 1)
check("SE_excess_VIS_low", ratio[0] / 0.33, 0)
check("SE_excess_VIS_high", ratio[1] / float(img["NW image"]["VIS_relative"]), 0)
free = [r for r in table("lens_model.csv") if r["fit"].startswith("B")]
check("free_model_distance_source_arcsec", next(float(r["distance_arcsec"]) for r in free if r["row"].startswith("SE image traced")))
check("free_model_distance_image_arcsec", next(float(r["distance_arcsec"]) for r in free if r["row"].startswith("predicted") and r["nearest_observed_image"] == "SE"))

# ------------------------------------------------------------------ 6. line luminosity
n, zs = 20000, 2.365
D = 299792.458 / 70 * sum(1 / math.sqrt(0.3 * (1 + (i + 0.5) * zs / n) ** 3 + 0.7) for i in range(n)) * zs / n * (1 + zs) * 3.0857e24
L = 4 * math.pi * D * D * row("[O III] 5008 flux of the SE image")[0] * 1e-16 / 3.828e33
print("[O III] luminosity of the SE image (flat universe, H0 = 70, matter 0.3), log of solar luminosities")
check("log_L_OIII_SE_as_seen", math.log10(L), 1)
check("log_L_OIII_SE_divided_by_model_magnification", math.log10(L / 3.7), 1)

for k in RESULTS:
    if k not in used:
        bad.append(k + " (not checked)")
print("ALL AGREE" if not bad else "DISAGREE: " + ", ".join(bad))
sys.exit(1 if bad else 0)
