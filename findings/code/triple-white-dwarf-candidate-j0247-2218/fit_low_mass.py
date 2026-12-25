"""Fit Montreal white dwarf cooling models to the two stars of the J0247-2218 pair.

Needs the tables Table_Mass_0.20 ... Table_Mass_1.20 (AllTables.tar.gz) from
https://www.astro.umontreal.ca/~bergeron/CoolingModels/ unpacked in one folder:

    python3 fit_low_mass.py <folder with the tables>
"""
import os
import sys

import numpy as np
import pandas as pd

HERE = os.path.dirname(os.path.abspath(__file__))
COLUMNS = ("Teff logg Mbol BC U B V R I J H Ks Y J2 H2 K2 W1 W2 W3 W4 S36 S45 S58 S80 u sg sr si sz "
           "g r i z y G2 BP2 RP2 G BP RP FUV NUV u_ v_ g_ r_ i_ z_ Age").split()
MASSES = np.round(np.arange(0.20, 1.2001, 0.05), 2)
TEFF = np.arange(3000, 9001, 25.0)
MODULUS = 5 * np.log10(100 / 8.604)          # Gaia DR4 parallax of the bright star, mas
REDDENING = 0.01                             # E(B-V) assumed
EXTINCTION = dict(g=3.17, r=2.27, i=1.68, z=1.32, y=1.09, J=0.71, Ks=0.30)
FLOOR = 0.025                                # mag, added to every error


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


def magnitudes(tables, atmosphere, bands):
    """array (mass, band, temperature)"""
    return np.array([[np.interp(TEFF, tables[m, atmosphere].Teff, tables[m, atmosphere][b], left=np.nan)
                      for b in bands] for m in MASSES])


def chi_square(model, seen, err):
    shape = (-1,) + (1,) * (model.ndim - 1)
    c = (((model - seen.reshape(shape)) / err.reshape(shape)) ** 2).sum(0)
    return np.where(np.isfinite(c), c, 1e9)


tables = read_tables(sys.argv[1])
photometry = pd.read_csv(os.path.join(HERE, "photometry.csv"))
for star, p in photometry.groupby("star"):
    bands = list(p.band)
    seen = p.mag.values - MODULUS - REDDENING * np.array([EXTINCTION[b] for b in bands])
    err = np.hypot(p.error.values, FLOOR)
    for atmosphere in ("hydrogen", "helium"):
        grid = magnitudes(tables, atmosphere, bands)
        fine = np.arange(MASSES[0], 1.2001, 0.01)
        low = np.clip(np.searchsorted(MASSES, fine) - 1, 0, len(MASSES) - 2)
        w = ((fine - MASSES[low]) / (MASSES[low + 1] - MASSES[low]))[:, None, None]
        c = np.array([chi_square(m, seen, err) for m in grid[low] * (1 - w) + grid[low + 1] * w])
        i, j = np.unravel_index(c.argmin(), c.shape)
        print(f"{star}, one {atmosphere} white dwarf: {fine[i]:.2f} Msun, {TEFF[j]:.0f} K, chi2 {c.min():.1f} for {len(bands)} bands")
    if star == "bright":
        flux = 10 ** (-0.4 * magnitudes(tables, "hydrogen", bands)[:, :, ::4])
        rows = []
        for a, m1 in enumerate(MASSES):
            for b in range(a, len(MASSES)):
                pair = -2.5 * np.log10(flux[a][:, :, None] + flux[b][:, None, :])
                rows.append((chi_square(pair, seen, err).min(), m1, MASSES[b]))
        r = pd.DataFrame(rows, columns=["chi2", "lighter", "heavier"]).sort_values("chi2")
        print("bright, two hydrogen white dwarfs, best pairs:")
        print(r.head(5).round(2).to_string(index=False))
        print("largest mass of the lighter one with chi2 within 4 of the best:", r[r.chi2 < r.chi2.min() + 4].lighter.max())
        print("best pair with both at 0.45 Msun or more: chi2", round(r[r.lighter >= 0.45].chi2.min(), 1))
