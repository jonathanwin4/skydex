"""Re-check the V627 Peg 1905 superoutburst table (plates.csv, beside this file).

Offline: no network, numpy + astropy only.
1. Propagates Gaia DR3 positions of V627 Peg and its G=15.0 neighbour from J2016.0
   back to each plate epoch (linear proper motion) and recomputes the separation of
   every DASCH detection from both stars; compares with the stored columns.
2. Fits a straight line (mag vs day) to the good 1905 detections (use_in_fit = 1)
   in each DASCH calibration (APASS and ATLAS) and prints the fade rate.

Run from the repository root:
    python3 findings/code/v627-peg-1905-superoutburst/check.py
"""
import csv
import os

import numpy as np
import astropy.units as u
from astropy.coordinates import SkyCoord

HERE = os.path.dirname(os.path.abspath(__file__))
T0_MJD = 17058.0  # 1905-08-01.0 UT

# Gaia DR3 (I/355/gaiadr3), reference epoch J2016.0: ra, dec (deg), pmra*, pmdec (mas/yr)
GAIA = {
    "V627 Peg (Gaia DR3 1800384942558699008)": (324.52796504307, 26.33250775010, 72.357, 62.181),
    "neighbour (Gaia DR3 1800384942558699136)": (324.52728627869, 26.33287503872, -0.902, -3.793),
}


def position_at(ra, dec, pmra, pmdec, jyear):
    """Linear proper-motion propagation from J2016.0 (parallax and RV ignored)."""
    dt = jyear - 2016.0
    return SkyCoord(ra * u.deg + pmra * dt * u.mas / np.cos(np.radians(dec)),
                    dec * u.deg + pmdec * dt * u.mas)


def fval(s):
    return float(s) if s not in ("", None) else np.nan


def main():
    with open(os.path.join(HERE, "plates.csv"), newline="") as f:
        rows = list(csv.DictReader(f))

    (cv_name, cv), (nb_name, nb) = GAIA.items()
    print("Separation of each Gaia star from the other at J2016.0: %.2f arcsec"
          % position_at(*cv, 2016.0).separation(position_at(*nb, 2016.0)).arcsec)
    print("At 1905.6: %.2f arcsec" % position_at(*cv, 1905.6).separation(position_at(*nb, 1905.6)).arcsec)
    print()
    print("Separations of the DASCH fitted position from each star at the plate epoch (arcsec)")
    print("%-8s %-11s %-13s %6s %6s %6s | %6s %6s %6s" % ("plate", "role", "UT", "mAPASS", "dCV", "dNb", "mATLAS", "dCV", "dNb"))
    worst = 0.0
    for r in rows:
        jy = float(r["jyear"])
        out = []
        for cat in ("apass", "atlas"):
            ra, dec = fval(r["ra_" + cat]), fval(r["dec_" + cat])
            if np.isnan(ra):
                out += ["  --", "  --", "  --"]
                continue
            c = SkyCoord(ra * u.deg, dec * u.deg)
            s_cv = c.separation(position_at(*cv, jy)).arcsec
            s_nb = c.separation(position_at(*nb, jy)).arcsec
            for new, key in ((s_cv, "sep_cv_" + cat), (s_nb, "sep_nb_" + cat)):
                worst = max(worst, abs(new - fval(r[key])))
            out += ["%6.2f" % fval(r["mag_" + cat]), "%6.2f" % s_cv, "%6.2f" % s_nb]
        flag = " *flagged" if r["role"] == "det" and r["use_in_fit"] == "0" else ""
        print("%-8s %-11s %-13s %6s %6s %6s | %6s %6s %6s%s" % (r["plate"], r["role"], r["ut_date"], *out, flag))
    print("Max difference from the stored sep_* columns: %.3f arcsec" % worst)
    assert worst < 0.02, "stored separations do not match"

    print()
    print("Fade rate, linear fit over good 1905 detections (use_in_fit = 1)")
    good = [r for r in rows if r["use_in_fit"] == "1"]
    t = np.array([float(r["mjd"]) - T0_MJD for r in good])
    for cat in ("apass", "atlas"):
        m = np.array([float(r["mag_" + cat]) for r in good])
        (slope, icpt), cov = np.polyfit(t, m, 1, cov=True)
        print("  %-5s n=%d  %.3f +/- %.3f mag/day  (days %.2f-%.2f since 1905-08-01, mag %.2f -> %.2f)"
              % (cat.upper(), len(t), slope, np.sqrt(cov[0, 0]), t.min(), t.max(), m[np.argmin(t)], m[np.argmax(t)]))

    det = [r for r in rows if r["role"] == "det"]
    non = [r for r in rows if r["role"] == "nondet"]
    print()
    print("Summary")
    print("  1905 detections: %d plates, %s to %s; brightest %.2f (APASS) / %.2f (ATLAS), all plates incl. flagged"
          % (len(det), det[0]["ut_date"], det[-1]["ut_date"],
             min(fval(r["mag_apass"]) for r in det), min(fval(r["mag_atlas"]) for r in det)))
    for r in non:
        print("  not seen %s on %-7s (DASCH local limit APASS %s / ATLAS %s)"
              % (r["ut_date"], r["plate"], r["lim_apass"] or "--", r["lim_atlas"] or "--"))
    print("  1942 control plates: %d detections" % sum(r["role"] == "control1942" for r in rows))


if __name__ == "__main__":
    main()
