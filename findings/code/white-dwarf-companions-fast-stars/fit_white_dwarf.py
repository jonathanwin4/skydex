"""Fit Montreal white dwarf cooling models to every candidate in catalog.csv.

Needs the tables Table_Mass_0.40 ... Table_Mass_1.20 (AllTables.tar.gz) from
https://www.astro.umontreal.ca/~bergeron/CoolingModels/ unpacked in one folder:

    python3 fit_white_dwarf.py <folder with the tables>

The distance is that of the partner star. The mass has a broad prior, 0.60 +- 0.15 Msun.
"""
import os
import sys

import numpy as np
import pandas as pd

HERE = os.path.dirname(os.path.abspath(__file__))
COLUMNS = ("Teff logg Mbol BC U B V R I J H Ks Y J2 H2 K2 W1 W2 W3 W4 S36 S45 S58 S80 u sg sr si sz "
           "g r i z y G2 BP2 RP2 G BP RP FUV NUV u_ v_ g_ r_ i_ z_ Age").split()
MASSES = np.round(np.arange(0.40, 1.2001, 0.05), 2)
FINE = np.round(np.arange(0.40, 1.2001, 0.01), 2)
TEFF = np.arange(2500, 9001, 50.0)
EXTINCTION = dict(g=3.186, r=2.140, i=1.569, z=1.196)   # DECam, per E(B-V), Schlafly and Finkbeiner 2011
FLOOR = 0.05                                             # mag, added to every error


def read_tables(folder):
    out = {}
    for mass in MASSES:
        atmosphere = None
        for text in open(os.path.join(folder, f"Table_Mass_{mass:.2f}")):
            if "Pure-hydrogen" in text or "Pure-helium" in text:
                atmosphere = "hydrogen" if "Pure-hydrogen" in text else "helium"
                out[mass, atmosphere] = []
            elif atmosphere and text.strip()[:1].isdigit() and len(text.split()) == len(COLUMNS):
                out[mass, atmosphere].append([float(v) for v in text.split()])
    return {k: pd.DataFrame(v, columns=COLUMNS) for k, v in out.items()}


def on_fine_masses(cube):
    low = np.clip(np.searchsorted(MASSES, FINE, side="right") - 1, 0, len(MASSES) - 2)
    w = ((FINE - MASSES[low]) / (MASSES[low + 1] - MASSES[low]))[:, None]
    return cube[low] * (1 - w) + cube[low + 1] * w


def fit(star, tables, atmosphere):
    get = lambda column: on_fine_masses(np.array(
        [np.interp(TEFF, tables[m, atmosphere].Teff, tables[m, atmosphere][column]) for m in MASSES]))
    bands = [b for b in "griz" if star[b] == star[b]]
    model = {b: get(b) for b in bands}
    probability, best = 0, 1e9
    for step in np.linspace(-3, 3, 13):                  # over the parallax error
        modulus = 5 * np.log10(100 / (star.star_parallax_mas + step * star.star_parallax_error))
        c = sum((model[b] + modulus + EXTINCTION[b] * star.ebv_used - star[b]) ** 2
                / (star[b + "_error"] ** 2 + FLOOR**2) for b in bands) + step**2
        probability = probability + np.exp(-c / 2)
        best = min(best, c.min())
    probability = probability * np.exp(-0.5 * ((FINE - 0.6) / 0.15) ** 2)[:, None]
    probability = probability * (TEFF >= tables[0.60, atmosphere].Teff.min())
    order = lambda v: np.argsort(v.ravel())

    def median(v):
        k = order(v)
        total = np.cumsum(probability.ravel()[k])
        return v.ravel()[k][np.searchsorted(total, total[-1] / 2)]

    teff, mass = np.meshgrid(TEFF, FINE)
    return best, median(teff), median(mass), median(get("Age")) / 1e9


tables = read_tables(sys.argv[1])
for star in pd.read_csv(os.path.join(HERE, "catalog.csv")).itertuples(index=False):
    star = pd.Series(star._asdict())
    text = "  ".join("{}: chi2 {:.1f}, {:.0f} K, {:.2f} Msun, {:.1f} Gyr".format(a, *fit(star, tables, a))
                     for a in ("hydrogen", "helium"))
    print(star["name"], text)
