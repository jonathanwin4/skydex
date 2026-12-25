#!/usr/bin/env python3
"""Light of PSR J1036-8317's companion from TESS full-frame images. Needs numpy, scipy and astropy.

  python3 tess_extract.py <folder with TESScut files>      writes tess_points.csv

The files are the 9 x 9 pixel cutouts that https://mast.stsci.edu/tesscut returns for RA 159.16923, Dec -83.29893.
Per sector: average to 30 minutes, weight the pixels by an approximate star image (Gaussian, sigma 0.70 pixels) centred
on the star, and remove a slow trend (cubic spline, one knot per day) and the sky level, separately before and after the
mid-sector gap. Sector 12 is left out: its cutout holds zeros instead of sky.
"""
import csv
import sys
from pathlib import Path

import numpy as np
from astropy.io import fits
from astropy.wcs import WCS
from scipy.interpolate import BSpline
from scipy.special import erf

RA, DEC, SIGMA, KNOT = 159.16923, -83.29893, 0.70, 1.0
HERE = Path(__file__).resolve().parent


def spline(t):
    n = max(4, int(np.ptp(t) / KNOT))
    k = np.linspace(t[0], t[-1], n)
    B = BSpline.design_matrix(np.clip(t, k[0], k[-1] - 1e-9), np.r_[[k[0]] * 3, k, [k[-1]] * 3], 3).toarray()
    return B[:, B.sum(0) > 1e-6]


def star_image(x, y, n=9):
    g = lambda c: 0.5 * (erf((np.arange(n) + 0.5 - c) / SIGMA / 2 ** 0.5) - erf((np.arange(n) - 0.5 - c) / SIGMA / 2 ** 0.5))
    return np.outer(g(y), g(x))


def scatter(v):
    return 1.4826 * np.median(np.abs(v - np.median(v)))


def sector(path):
    with fits.open(path) as h:
        d, number = h[1].data, int(h[0].header["SECTOR"])
        good = (d["QUALITY"] == 0) & np.isfinite(d["TIME"])
        t, F = d["TIME"][good] + 56999.5, d["FLUX"][good].astype(float)          # BTJD to MJD (TDB)
        x, y = WCS(h[2].header).all_world2pix([[RA, DEC]], 0)[0]
    ok = np.isfinite(F).all((1, 2))
    t, F = t[ok], F[ok]
    if abs(np.median(F)) < 1:
        return number, None
    _, group = np.unique(np.floor((t - t[0]) * 48).astype(int), return_inverse=True)
    n = np.bincount(group)
    tb = np.bincount(group, t) / n
    Fb = np.array([np.bincount(group, F[:, j, i]) / n for j in range(9) for i in range(9)]).T
    full = n >= 0.6 * np.median(n)
    tb, Fb = tb[full], Fb[full]
    level = np.median(Fb, 0)
    sky = Fb[:, level <= np.percentile(level, 30)].mean(1)
    calm = sky < np.median(sky) + 3 * scatter(sky) + 20
    tb, Fb, sky = tb[calm], Fb[calm], sky[calm]
    gap = np.argmax(np.diff(tb)) + 1
    columns = []
    for part in (slice(0, gap), slice(gap, len(tb))):
        B = spline(tb[part])
        Z = np.zeros((len(tb), B.shape[1] + 1))
        Z[part, :-1] = B
        Z[part, -1] = sky[part] - sky[part].mean()
        columns.append(Z)
    Q, _ = np.linalg.qr(np.column_stack(columns))
    P = star_image(x, y)
    f = Fb @ (P / (P ** 2).sum()).ravel()
    f = f - Q @ (Q.T @ f)
    keep = np.abs(f) < 4 * 1.4826 * np.median(np.abs(f))
    return number, list(zip(tb[keep], f[keep]))


if __name__ == "__main__":
    out = dict(sector(p) for p in Path(sys.argv[1]).rglob("*.fits"))
    with open(HERE / "tess_points.csv", "w", newline="") as f:
        w = csv.writer(f, lineterminator="\n")
        w.writerow(["sector", "bjd_tdb_minus_2400000.5", "flux_e_per_s"])
        for s in sorted(out):
            print(s, "left out: no sky signal" if out[s] is None else f"{len(out[s])} points")
            w.writerows([s, f"{t:.5f}", f"{v:.3f}"] for t, v in out[s] or [])
