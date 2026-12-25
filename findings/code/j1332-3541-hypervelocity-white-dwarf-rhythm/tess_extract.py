#!/usr/bin/env python3
"""Light of J1332-3541 from TESS full-frame images. Needs numpy, scipy and astropy.

  python3 tess_extract.py <folder with TESScut files> <folder with TESS star-image files>

writes tess_points.csv, tess_false_periods.csv and tess_places.csv next to this script.

Inputs, all public at MAST:
- 21 x 21 pixel cutouts for RA 203.2415, Dec -35.6863, sectors 11, 37, 64 and 102 (https://mast.stsci.edu/tesscut), zip or fits;
- the TESS star-image files (PRF, set start_s0004) of camera 1, CCDs 1, 2 and 4
  (https://archive.stsci.edu/missions/tess/models/prf_fitsfiles/start_s0004).

Per sector: one-hour averages; a slow trend (cubic spline, one knot per 1.5 days) and the sky level are removed separately before
and after the mid-sector gap; the picture of the 21.03-hour wave is fitted with the star image at the star's place.
"""
import csv
import io
import sys
import zipfile
from pathlib import Path

import numpy as np
from astropy.io import fits
from astropy.wcs import WCS
from scipy.interpolate import BSpline
from scipy.ndimage import map_coordinates

HERE = Path(__file__).resolve().parent
RA, DEC, PMRA, PMDEC = 203.2415004, -35.6862711, -138.996, 68.810      # Gaia DR4, epoch 2017.5; mas per year
F0, TMAX = 1.1411545, 58069.17421                                      # Gaia G light: per day; MJD (TDB) of maximum
KNOT, BOX = 1.5, 5
SECTORS = {11: (1, 1, 2019.33), 37: (1, 2, 2021.28), 64: (1, 2, 2023.30), 102: (1, 4, 2026.10)}     # camera, CCD, year
GRID = {(1, 1): ([513, 1025], [45, 557]), (1, 2): ([513, 1025, 1536], [557, 1069, 1580, 2092]), (1, 4): ([1025, 1536], [557, 1069])}
RNG = np.random.default_rng(3)
FALSE = np.r_[F0 * RNG.uniform(0.65, 0.93, 100), F0 * RNG.uniform(1.07, 1.5, 100)]


def star_image(folder, camera, ccd, row, col):
    rows, cols = GRID[camera, ccd]
    i = max(0, min(len(rows) - 2, np.searchsorted(rows, row) - 1))
    j = max(0, min(len(cols) - 2, np.searchsorted(cols, col) - 1))
    u, v = (row - rows[i]) / (rows[i + 1] - rows[i]), (col - cols[j]) / (cols[j + 1] - cols[j])
    get = lambda r, c: fits.getdata(next(folder.rglob(f"tess*-prf-{camera}-{ccd}-row{r:04d}-col{c:04d}.fits"))).astype(float)
    return ((1 - u) * (1 - v) * get(rows[i], cols[j]) + (1 - u) * v * get(rows[i], cols[j + 1])
            + u * (1 - v) * get(rows[i + 1], cols[j]) + u * v * get(rows[i + 1], cols[j + 1]))


def spline(t):
    k = np.linspace(t[0], t[-1], max(4, int(np.ptp(t) / KNOT)))
    B = BSpline.design_matrix(np.clip(t, k[0], k[-1] - 1e-9), np.r_[[k[0]] * 3, k, [k[-1]] * 3], 3).toarray()
    return B[:, B.sum(0) > 1e-6]


def open_cutout(folder, s):
    for p in sorted(folder.rglob("*")):
        if p.suffix == ".zip" and zipfile.is_zipfile(p):
            with zipfile.ZipFile(p) as z:
                for n in z.namelist():
                    if n.endswith(".fits") and f"-s{s:04d}-" in n and "21x21" in n:
                        return fits.open(io.BytesIO(z.read(n)))
        elif p.suffix == ".fits" and f"-s{s:04d}-" in p.name and "21x21" in p.name:
            return fits.open(p)
    sys.exit(f"no 21 x 21 cutout for sector {s}")


def sector(cutouts, images, s):
    camera, ccd, year = SECTORS[s]
    h = open_cutout(cutouts, s)
    d, H = h[1].data, h[1].header
    t, F = d["TIME"] + 56999.5, d["FLUX"].astype(float)                                   # BTJD to MJD (TDB)
    ok = (d["QUALITY"] == 0) & np.isfinite(t) & np.isfinite(F).all((1, 2))
    t, F = t[ok], F[ok]
    ny, nx = F.shape[1:]
    dt = year - 2017.5
    x, y = WCS(h[2].header).all_world2pix([[RA + PMRA * dt / 3.6e6 / np.cos(np.radians(DEC)), DEC + PMDEC * dt / 3.6e6]], 0)[0]
    _, group = np.unique(np.floor((t - t[0]) * 24).astype(int), return_inverse=True)
    n = np.bincount(group)
    tb = np.bincount(group, t) / n
    X = np.array([np.bincount(group, F[:, j, i]) / n for j in range(ny) for i in range(nx)]).T
    full = n >= 0.6 * np.median(n)
    tb, X = tb[full], X[full]
    level = np.median(X, 0)
    sky = X[:, level <= np.percentile(level, 30)].mean(1)
    calm = sky < np.median(sky) + 3 * 1.4826 * np.median(abs(sky - np.median(sky))) + 15
    tb, X, sky = tb[calm], X[calm], sky[calm]
    gap, N = np.argmax(np.diff(tb)) + 1, []
    for part in (slice(0, gap), slice(gap, len(tb))):
        B = spline(tb[part])
        Z = np.zeros((len(tb), B.shape[1] + 1))
        Z[part, :-1] = B
        Z[part, -1] = sky[part] - sky[part].mean()
        N.append(Z)
    U, S, _ = np.linalg.svd(np.column_stack(N), full_matrices=False)
    U = U[:, S > 1e-8 * S[0]]
    R = X - U @ (U.T @ X)
    sd = 1.4826 * np.median(abs(R), 0)
    D = dict(s=s, t=tb, sky=sky, gap=gap, U=U, R=np.clip(R, -4 * sd, 4 * sd), x=x, y=y, ny=ny, nx=nx,
             P=star_image(images, camera, ccd, H["2CRV4P"] + y, H["1CRV4P"] + x))
    D["var"] = (np.array([picture(D, f) for f in FALSE]) ** 2).mean((0, 1))
    return D


def waves(D, f, tm=TMAX):
    a = 2 * np.pi * f * (D["t"] - tm)
    H = np.column_stack([np.cos(a), np.sin(a)])
    return H - D["U"] @ (D["U"].T @ H)


def picture(D, f):
    H = waves(D, f)
    return np.linalg.solve(H.T @ H, H.T @ D["R"])


def weights(D, x, y, var):
    """the star image at x, y plus a flat sky, fitted in an 11 x 11 pixel box: weight of each pixel"""
    ny, nx = D["ny"], D["nx"]
    yy, xx = np.mgrid[0:ny, 0:nx]
    image = map_coordinates(D["P"], [58 + 9 * (yy - y), 58 + 9 * (xx - x)], order=1, cval=0).ravel()
    box = ((abs(yy - round(y)) <= BOX) & (abs(xx - round(x)) <= BOX)).ravel()
    A, W, w = np.column_stack([image, np.ones(ny * nx)])[box], 1 / var[box], np.zeros(ny * nx)
    w[box] = (np.linalg.inv((A.T * W) @ A) @ (A.T * W))[0]
    return w


if __name__ == "__main__":
    data = [sector(Path(sys.argv[1]), Path(sys.argv[2]), s) for s in SECTORS]
    with open(HERE / "tess_points.csv", "w", newline="") as f:
        w = csv.writer(f, lineterminator="\n")
        w.writerow(["sector", "part", "bjd_tdb_minus_2400000.5", "flux_e_per_s", "sky_e_per_s"])
        for D in data:
            y = D["R"] @ weights(D, D["x"], D["y"], D["var"])
            w.writerows([D["s"], 1 + (i >= D["gap"]), f"{t:.6f}", f"{v:.5f}", f"{b:.4f}"] for i, (t, v, b) in enumerate(zip(D["t"], y, D["sky"])))
    with open(HERE / "tess_false_periods.csv", "w", newline="") as f:
        f.write("frequency_per_day\n" + "".join(f"{v:.7f}\n" for v in FALSE))

    # the same search at other places in the pictures: whole-pixel steps, at least 3.5 pixels from the star
    trial = np.arange(0.4, 6, 0.004)
    for D in data:
        D["var"] = (np.array([picture(D, f) for f in FALSE[::4]]) ** 2).mean((0, 1))
        D["Q"] = []
        for f in trial:
            H = waves(D, f, D["t"].mean())
            e, V = np.linalg.eigh(H.T @ H)
            D["Q"].append((H @ V / np.sqrt(e)).T)
        D["Q"] = np.array(D["Q"])

    def power(dx, dy):
        total = 0
        for D in data:
            y = D["R"] @ weights(D, D["x"] + dx, D["y"] + dy, D["var"])
            total = total + ((D["Q"] @ y) ** 2).sum(1) / y.var()
        return total

    near = abs(trial - F0) < 0.02
    with open(HERE / "tess_places.csv", "w", newline="") as f:
        w = csv.writer(f, lineterminator="\n")
        w.writerow(["place", "dx_pixels", "dy_pixels", "power_at_gaia_frequency", "highest_power_0.4_to_6", "its_frequency_per_day",
                    "highest_power_0.6_to_6", "highest_power_0.8_to_3"])
        for dx, dy in [(0, 0)] + [(i, j) for i in range(-7, 8) for j in range(-7, 8) if np.hypot(i, j) >= 3.5]:
            p = power(dx, dy)
            top = lambda lo, hi: p[(trial >= lo) & (trial <= hi)].max()
            w.writerow(["other" if dx or dy else "star", dx, dy, f"{p[near].max():.3f}", f"{p.max():.3f}", f"{trial[p.argmax()]:.3f}",
                        f"{top(0.6, 6):.3f}", f"{top(0.8, 3):.3f}"])
