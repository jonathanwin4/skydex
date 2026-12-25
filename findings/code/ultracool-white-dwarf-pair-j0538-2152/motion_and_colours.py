"""Motion and colours of the candidate infrared-faint white dwarf J053817.23-215237.5.

Reads positions.csv (offsets from a fixed point, in arcsec, measured on DECam images against
Gaia DR3 stars) and known_infrared_faint.csv (Bergeron et al. 2022 stars, Pan-STARRS colours).
Run from any folder: python3 motion_and_colours.py
"""
import os

import numpy as np
import pandas as pd

HERE = os.path.dirname(os.path.abspath(__file__))
HOST_PM = (-19.64, -159.09)      # Gaia DR3 2964315509200377216, mas/yr
HOST_PLX = 6.856                 # Gaia DR4, mas
COMPANION = dict(g=21.61, r=21.152, i=21.596, z=22.051)  # mean of NSC DR2 and Legacy Surveys DR10
FLOOR = 0.012                    # arcsec, added to every position error


def line(x, y, err):
    """Weighted straight-line fit: slope, slope error, chi-square."""
    w = 1 / np.hypot(err, FLOOR)
    a = np.c_[np.ones(len(x)), x]
    cov = np.linalg.inv((a * (w**2)[:, None]).T @ a)
    p = cov @ (a.T @ (w**2 * y))
    return p[1], cov[1, 1] ** 0.5, (((y - a @ p) * w) ** 2).sum()


t = pd.read_csv(os.path.join(HERE, "positions.csv")).dropna(subset=["x_east_arcsec"])
t = t[t.err_x_arcsec < 0.2]
year = ((t.mjd - 57388.5) / 365.25).values
print(f"{len(t)} images over {year.max() - year.min():.1f} years")
for axis, name, factor, host in (("x_east", "RA", "ra", HOST_PM[0]), ("y_north", "Dec", "dec", HOST_PM[1])):
    e = t[f"err_{axis[0]}_arcsec"].values
    y = t[f"{axis}_arcsec"].values - HOST_PLX / 1000 * t[f"parallax_factor_{factor}"].values
    slope, err, chi2 = line(year, y, e)
    print(f"motion in {name}: {1000 * slope:.1f} +- {1000 * err:.1f} mas/yr, star {host}, chi2 {chi2:.1f} for {len(t) - 2}")

c = COMPANION
m_r = c["r"] - 5 * np.log10(100 / HOST_PLX)
print(f"companion: g-r {c['g'] - c['r']:.2f}  r-i {c['r'] - c['i']:.2f}  i-z {c['i'] - c['z']:.2f}  M_r {m_r:.2f} (no extinction correction)")
k = pd.read_csv(os.path.join(HERE, "known_infrared_faint.csv"))
k["d"] = np.sqrt(((k.g_ps1 - k.r_ps1) - (c["g"] - c["r"])) ** 2 + ((k.r_ps1 - k.i_ps1) - (c["r"] - c["i"])) ** 2 + ((k.i_ps1 - k.z_ps1) - (c["i"] - c["z"])) ** 2)
print("known infrared-faint white dwarfs with the nearest colours:")
print(k.nsmallest(6, "d")[["name", "teff_k", "mass_msun", "cooling_age_gyr", "d"]].round(2).to_string(index=False))
