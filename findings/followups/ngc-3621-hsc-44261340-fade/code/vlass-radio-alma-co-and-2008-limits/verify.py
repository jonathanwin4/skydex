"""Offline check of the numbers in the follow-up, from the attached tables. Needs numpy."""

import csv
import math
from pathlib import Path

import numpy as np

from models import luminosity, shell, supernovae, temperature

HERE = Path(__file__).resolve().parent
FAILED = []


def table(name):
    return list(csv.DictReader((HERE / name).open()))


def check(label, value, expected, tol):
    ok = abs(value - expected) <= tol
    FAILED.extend([] if ok else [label])
    print(f"{'PASS' if ok else 'FAIL'}  {label}: {value:.4g} (reported {expected:g})")


def clipped(x):
    x = np.asarray(x, float)
    x = x[np.isfinite(x)]
    for _ in range(5):
        keep = abs(x - np.median(x)) <= 3 * np.std(x)
        if keep.all():
            break
        x = x[keep]
    return len(x), np.std(x, ddof=1)


# VLASS: recompute each noise level, the weights and the stack.
phot = {r["product"]: r for r in table("photometry.csv")}
rows = table("vlass_controls.csv")
control = np.array([[float(r[f"epoch{e}_uJy"]) for r in rows] for e in (1, 2, 3)])
rms = np.array([clipped(c)[1] for c in control])
for e, value in enumerate(rms, 1):
    check(f"VLASS epoch {e} RMS (uJy/beam)", value, float(phot[f"VLASS epoch {e}"]["rms_uJy"]), 0.05)
weight = rms ** -2 / np.sum(rms ** -2)
flux = weight @ [float(phot[f"VLASS epoch {e}"]["target_uJy"]) for e in (1, 2, 3)]
n, noise = clipped(weight @ control)
check("VLASS stack flux (uJy/beam)", flux, -36.99, 0.02)
check("VLASS stack RMS (uJy/beam)", noise, 80.70, 0.02)
check("VLASS 3 sigma (uJy/beam)", 3 * noise, 242.1, 0.1)
check("3 GHz luminosity at 3 sigma (1e25)", luminosity(3 * noise, 6.64) / 1e25, 1.28, 0.005)
known = table("positive_control.csv")[0]
check("Catalogued source, percent missed", 100 * (1 - float(known["measured_uJy"]) / float(known["published_uJy"])), 9.37, 0.01)

# Supernova comparison: ages at the three visits for the two ends of the fading window.
for label, ages, reported in (("June 2004", (15.1, 17.7, 20.3), (1.42e28, 6.75e26, 1.11e25, 2.72e23)),
                              ("April 2009", (10.2, 12.8, 15.4), (2.38e28, 8.78e26, 7.26e25, 3.78e23))):
    mean = supernovae(ages) @ weight
    for name, value, expected in zip(("IIn", "II-L", "IIb", "II-P"), mean, reported):
        check(f"{name} model, {label} event (erg/s/Hz)", value, expected, 0.02 * expected)

# CO: extinction of a uniform molecular screen.
co, err = 0.0454, 0.5302
per_k = 2 * 2e20 / 0.65 / 1.87e21
check("A_V from CO (mag)", co * per_k, 0.015, 0.001)
check("A_V, estimate + 3 sigma (mag)", (co + 3 * err) * per_k, 0.54, 0.005)
check("CO needed for A_V = 2 (K km/s)", 2 / per_k, 6.08, 0.01)
wing = next(r for r in table("wing_scan.csv") if r["dataset"] == "co21" and r["wing"] == "both")
check("Strongest CO wing (sigma)", float(wing["peak_sigma"]), 2.09, 0.01)
check("Fraction of controls at least as strong", float(wing["rank_fraction"]), 72 / 117, 0.001)
check("224 GHz continuum 3 sigma (uJy/beam)", 3 * float(phot["ALMA Band 6 combined"]["rms_uJy"]), 290.6, 0.1)

# Closed dust shell matched to F770W, compared with F2100W = 24.2 +- 3.3 uJy.
for lsun, expected in ((5e4, ((194.4, 183.4, 48.2), (164.3, 202.1, 53.9), (153.0, 207.3, 55.5))),
                       (3.2e4, ((211.8, 112.4, 26.7), (177.1, 120.8, 29.3), (164.3, 122.5, 29.8)))):
    for beta, (t, f21, excess) in zip((0, 1, 1.5), expected):
        temp = temperature(8.2, beta, lsun)
        f = float(shell(21.0, temp, beta, lsun))
        tag = f"L = {lsun:.0f}, beta = {beta}"
        check(f"{tag}: temperature (K)", temp, t, 0.2)
        check(f"{tag}: 21 micron flux (uJy)", f, f21, 0.3)
        check(f"{tag}: excess in measurement errors", (f - 24.2) / 3.3, excess, 0.15)
check("50,000 Lsun at 60 K, 21 micron flux (uJy)", float(shell(21.0, 60, 0, 5e4)), 7.3, 0.1)

# 2008 epochs.
check("J limit, absolute (Vega mag)", 18.11 - 29.11 - 0.06, -11.06, 0.005)
asas = table("asas3_february_2008.csv")
seen = [r for r in asas if float(r["V_ap0"]) < 29]
check("ASAS-3 measured rows near the event", len(seen), 1, 0)
check("ASAS-3 brightening from smallest to largest aperture (mag)", float(seen[0]["V_ap0"]) - float(seen[0]["V_ap4"]), 1.99, 0.005)
dx = (11.304002 * 15 - 169.553735) * math.cos(math.radians(32.83)) * 3600
check("ASAS-3 offset (arcsec)", math.hypot(dx, (32.832222 - 32.828286) * 3600), 23.7, 0.1)

print("\nALL CHECKS PASS" if not FAILED else f"\nFAILED: {FAILED}")
raise SystemExit(bool(FAILED))
