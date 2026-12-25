"""Offline check of the numbers in the follow-up, from the attached tables. Needs numpy."""

import csv
import math
from pathlib import Path

import numpy as np

from models import luminosity, supernovae

HERE = Path(__file__).resolve().parent
FAILED = []
MU = 31.48
# Milky Way extinction for E(B-V) = 0.153, Schlafly & Finkbeiner (2011) coefficients.
EXT = {k: 0.153 * v for k, v in {"i": 1.682, "z": 1.322, "y": 1.087, "ip": 1.698, "rp": 2.285}.items()}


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


# VLASS stack.
phot = {r["product"]: r for r in table("photometry.csv")}
control = np.array([[float(r[f"epoch{e}_uJy"]) for r in table("vlass_controls.csv")] for e in (1, 2, 3)])
rms = np.array([clipped(c)[1] for c in control])
for e, value in enumerate(rms, 1):
    check(f"VLASS epoch {e} RMS (uJy/beam)", value, float(phot[f"VLASS epoch {e}"]["rms_uJy"]), 0.05)
weight = rms ** -2 / np.sum(rms ** -2)
stack = weight @ control
n, noise = clipped(stack)
flux = weight @ [float(phot[f"VLASS epoch {e}"]["target_uJy"]) for e in (1, 2, 3)]
check("VLASS stack flux (uJy/beam)", flux, 19.79, 0.02)
check("VLASS stack RMS (uJy/beam)", noise, 81.28, 0.02)
check("VLASS 3 sigma (uJy/beam)", 3 * noise, 243.9, 0.1)
check("3 sigma plus excess over control median (uJy/beam)", 3 * noise + flux + 16.46, 280.1, 0.1)
check("Luminosity at 3 sigma, 19.8 Mpc (1e26)", luminosity(3 * noise, 19.8) / 1e26, 1.14, 0.005)
check("Luminosity at 3 sigma, 13.7 Mpc (1e25)", luminosity(3 * noise, 13.7) / 1e25, 5.48, 0.01)
for label, ages, reported in (("December 2013", (5.4, 7.9, 10.5), (5.37e28, 1.32e27, 3.06e26, 6.3e23)),
                              ("October 2015", (3.6, 6.0, 8.6), (8.86e28, 1.68e27, 4.39e26, 8.57e23))):
    for name, value, expected in zip(("IIn", "II-L", "IIb", "II-P"), supernovae(ages) @ weight, reported):
        check(f"{name} model, {label} event (erg/s/Hz)", value, expected, 0.03 * expected)

# FOCAS: the target is outside both chips in both fitted bands.
edge = table("focas_edges.csv")
near = [float(r[k]) for r in edge if r["chip"] == "right" for k in ("target_off_chip_arcsec_min", "target_off_chip_arcsec_max")]
check("FOCAS, smallest distance off the chip (arcsec)", min(near), 1.2, 0.001)
check("FOCAS, largest distance off the right chip (arcsec)", max(near), 1.9, 0.001)

# Outburst limits. The two frames of 2014-06-16 are a diffraction spike and are left out.
ps1 = [r for r in table("ps1_limits.csv") if r["status"] == "ok"]
spike = [r for r in ps1 if float(r["snr"]) > 5]
check("PS1 frames rejected as a spike", len(spike), 2, 0)
good = [r for r in ps1 if r not in spike]
check("PS1 largest S/N in the other frames", max(float(r["snr"]) for r in good), 1.42, 0.01)
check("PS1 lowest S/N", min(float(r["snr"]) for r in good), -3.23, 0.01)
lco = table("lco_limits.csv")
check("LCOGT frames", len(lco), 17, 0)
check("LCOGT nights", len({r["date"][:10] for r in lco}), 13, 0)
check("LCOGT largest |S/N|", max(abs(float(r["snr"])) for r in lco), 1.72, 0.01)


def absolute(rows):
    m = [float(r["mag_90pct_injection_recovery"]) - MU - EXT[r["filter"]] for r in rows]
    m = [v for v in m if math.isfinite(v)]
    return min(m), max(m)


for name, rows, bright, faint in (("PS1 i and z", [r for r in good if r["filter"] in "iz"], -14.0, -13.0),
                                  ("PS1 y", [r for r in good if r["filter"] == "y"], -14.6, -14.1),
                                  ("LCOGT i and r", lco, -14.2, -12.8)):
    lo, hi = absolute(rows)
    check(f"{name}, shallowest limit (absolute mag)", lo, bright, 0.06)
    check(f"{name}, deepest limit (absolute mag)", hi, faint, 0.06)

# Distance.
check("19.8 Mpc as a modulus", 5 * math.log10(19.8e5), 31.48, 0.005)
check("13.7 Mpc as a modulus", 5 * math.log10(13.7e5), 30.68, 0.005)
check("Luminosity ratio", (19.8 / 13.7) ** 2, 2.09, 0.005)
check("Shift in log L", 2 * math.log10(19.8 / 13.7), 0.32, 0.005)

print("\nALL CHECKS PASS" if not FAILED else f"\nFAILED: {FAILED}")
raise SystemExit(bool(FAILED))
