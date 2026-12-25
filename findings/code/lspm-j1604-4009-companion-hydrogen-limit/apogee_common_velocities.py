#!/usr/bin/env python3
"""APOGEE velocities of LSPM J1604+4009 against one common set of red dwarf spectra, and a test of the method on steady red dwarfs.

  python3 apogee_common_velocities.py [folder]      needs numpy, scipy, astropy and 52 public SDSS DR17 files (2 MB each), which it
                                                    downloads into the folder (default: ./sdss_dr17) unless they are there already
The pipeline compares every star and field with the model spectrum that fits best, and for this star it chose different ones for the two
fields: log g 4.50, [Fe/H] -1.61 in 2015 and log g 3.64, [Fe/H] -2.50 in 2018. Here all visits are compared with the same 14 observed
red dwarfs (3,180 to 3,650 K). apStar files hold the visits in the rest frame of the pipeline velocity, so what is left is a correction to it.
In each 60 A window the template, times a free quadratic continuum, is shifted to the lowest chi2. The shifts of all visits and windows are
then solved for one velocity per visit and one constant per window (the misfit between the star and the template).
Writes apogee_common_velocities.csv, apogee_common_shifts.csv and apogee_common_control.csv. In the control, 18 steady red dwarfs were each
seen in two fields for which the pipeline chose different model spectra (log g apart by 0.3 or more); their velocities should agree.
"""
import csv
import sys
import urllib.parse
import urllib.request
from pathlib import Path

import numpy as np
from astropy.io import fits
from scipy.interpolate import CubicSpline

HERE = Path(__file__).resolve().parent
SAS = [f"https://{h}.sdss.org/sas/dr17/apogee/spectro/" for h in ("data", "dr17", "data.mirror")]
STAR = ("2M16041654+4009193", ("065+48_MGA", "063+47_MGA"))                       # 2015 and 2018
TEMPLATES = [("2M10235228+3828139", "185+57_MGA"), ("2M14551146+3006454", "050+63_MGA"), ("2M13033486+2328466", "357+85_MGA"), ("2M09533196+0608076", "232+42_MGA"),
             ("2M12060234+4622016", "144+70_MGA"), ("2M09241949+4343545", "178+44_MGA"), ("2M19412016+3912129", "N6819-RV_btx"), ("2M21105881+4657325", "090+00"),
             ("2M13040418+2744589", "052+87_MGA"), ("2M05222053+3031097", "176-04"), ("2M06334998-5831426", "268-24-O"), ("2M08424313+4432241", "176+37_MGA"),
             ("2M16404891+3618596", "M13"), ("2M16495034+4745402", "N6229")]
CONTROL = [("2M05354715-0629104", "ORIONA-D", "ORIONC"), ("2M05365023-0648582", "ORIONA-D", "ORIONA-C"), ("2M05381918-0720506", "ORIONA-C", "ORIONC"),
           ("2M07303101+4101128", "177+24_MGA", "178+24_MGA"), ("2M07495635+3001032", "189+25_MGA", "191+24_MGA"), ("2M09580145+4418486", "173+52_MGA", "177+51_MGA"),
           ("2M11484727+5305096", "140+62_MGA", "145+62_MGA"), ("2M12520772+2907385", "076+88_MGA", "101+89_MGA"), ("2M12544133+4323125", "121+74_MGA", "120+75"),
           ("2M12551990+2835114", "045+89_MGA", "076+88_MGA"), ("2M13012679+2558044", "023+88_MGA", "350+87_MGA"), ("2M13080500+2910039", "SA57-N", "SA57-S"),
           ("2M13203772+3116159", "068+82_MGA", "075+83_MGA"), ("2M13410096+2711449", "M3-RV", "041+78_btx"), ("2M16060064+3052410", "050+48_MGA", "049+47_MGA"),
           ("2M16124943+3855037", "060+47_MGA", "063+47_MGA"), ("2M16255441+3927317", "063+43_MGA", "062+43_MGA"), ("2M16323955+4220371", "066+42_MGA", "067+43_MGA")]
PIX = 299792.458 * 6e-6 * np.log(10)                                                # km/s per pixel
WAVE, X = 10 ** (4.179 + 6e-6 * np.arange(8575)), np.arange(8575.0)
WINDOWS = [(a, a + 60) for lo, hi in ((15160, 15790), (15880, 16420), (16490, 16940)) for a in np.arange(lo + 8, hi - 60, 60.0)]
BAD = sum(1 << b for b in (0, 1, 2, 3, 4, 5, 6, 7, 12, 13, 14))                     # bad pixels, sky and telluric lines
GRID = np.arange(-4, 4.01, 0.25)


def load(folder, kind, star, field):
    name = f"{kind}-dr17-{star}.fits"
    path = folder / f"{field}_{name}"
    if not path.exists():
        tel = "lco25m" if field == "268-24-O" else "apo25m"
        url = (f"aspcap/dr17/synspec_rev1/{tel}/" if kind == "aspcapStar" else f"redux/dr17/stars/{tel}/") + urllib.parse.quote(f"{field}/{name}")
        for host in 3 * SAS:                                                       # the servers drop connections now and then
            try:
                path.write_bytes(urllib.request.urlopen(host + url, timeout=180).read())
                break
            except OSError as error:
                print("trying again:", name, error, flush=True)
        else:
            sys.exit("could not download " + name)
    return fits.open(path)


def template(folder, star, field):
    h = load(folder, "aspcapStar", star, field)
    f, e = (np.asarray(h[i].data, float) for i in (1, 2))
    ok = np.isfinite(f) & (f > 0) & np.isfinite(e) & (e < 0.05)
    return CubicSpline(X[ok], f[ok]), ok


def visits(folder, star, field):
    """flux, error, good pixels, pipeline velocity and MJD of the visits with a signal-to-noise ratio above 25"""
    h = load(folder, "apStar", star, field)
    head, out = h[0].header, []
    n = head["NVISITS"]
    F, E, K = (np.atleast_2d(h[i].data)[-n:] for i in (1, 2, 3))
    for i in range(n):
        f, e = F[i].astype(float), E[i].astype(float)
        ok = np.isfinite(f) & np.isfinite(e) & (e > 0) & (f > 0) & ((K[i] & BAD) == 0)
        middle = np.median(f[ok])
        ok &= (f < 2.5 * middle) & (f > 0.1 * middle)
        ok = np.convolve(~ok, [1, 1, 1], "same") == 0
        if head[f"SNRVIS{i + 1}"] > 25:
            out.append((f, e, ok, head[f"VHELIO{i + 1}"], head[f"SFILE{i + 1}"].split("-")[3]))
    return out


def shift(f, e, ok, T, lo, hi):
    """km/s by which the visit is redward of the template in one window, and its error; nan if too few good pixels"""
    inside = (WAVE >= lo) & (WAVE < hi)
    k = ok & T[1] & inside
    if k.sum() < 0.6 * inside.sum():
        return np.nan, np.nan
    s, u = np.hypot(e[k], 0.01 * f[k]), (X[k] - X[k].mean()) / (np.ptp(X[k]) / 2)
    y, P = f[k] / s, np.stack([np.ones_like(u), u, u * u], 1) / s[:, None]

    def rest(v, keep):
        M = (P * T[0](X[k] - v / PIX)[:, None])[keep]
        return y[keep] - M @ np.linalg.lstsq(M, y[keep], rcond=None)[0]

    keep = np.ones(k.sum(), bool)
    r = rest(GRID[np.argmin([np.sum(rest(v, keep) ** 2) for v in GRID])], keep)
    keep = np.abs(r - np.median(r)) < 5 * 1.4826 * np.median(np.abs(r - np.median(r)))
    c = np.array([np.sum(rest(v, keep) ** 2) for v in GRID])
    i = min(max(int(c.argmin()), 2), len(GRID) - 3)
    p = np.polyfit(GRID[i - 2:i + 3], c[i - 2:i + 3], 2)
    if p[0] <= 0 or abs(p[1] / 2 / p[0]) > 3.4:
        return np.nan, np.nan
    return -p[1] / 2 / p[0], np.sqrt(max(c.min() / (keep.sum() - 4), 1) / p[0])


def solve(d, e):
    """shift(visit, window) = velocity of the visit + constant of the window; returns the velocities (mean zero) and their covariance"""
    (n, m), good, extra = d.shape, np.isfinite(d), 0.1
    for step in range(40):
        good &= good.sum(0) >= 2
        i, j = np.where(good)
        y, w, col = d[i, j], 1 / (e[i, j] ** 2 + extra ** 2), good.any(0)
        A = np.zeros((len(y) + 1, n + m))
        A[np.arange(len(y)), i] = A[np.arange(len(y)), n + j] = A[-1, :n] = 1
        A = A[:, np.r_[np.ones(n, bool), col]]
        B = A * np.r_[np.sqrt(w), 1e3][:, None]
        x = np.linalg.lstsq(B, np.r_[y * np.sqrt(w), 0], rcond=None)[0]
        r = y - A[:-1] @ x
        c = np.sum(r * r * w) / max(len(y) - n - col.sum() + 1, 1)
        old, extra = extra, np.sqrt(max(0, extra ** 2 + 0.6 * (c - 1) * np.median(1 / w)))
        worst = np.argmax(np.abs(r) * np.sqrt(w))
        if step > 4 and abs(r[worst]) * np.sqrt(w[worst]) > 4:
            good[i[worst], j[worst]] = False
        elif step > 6 and abs(extra - old) < 1e-4:
            break
    return x[:n], np.linalg.pinv(B.T @ B)[:n, :n] * max(1, c)


def measure(folder, star, fields, templates):
    """per template: shifts of the visits; also the pipeline velocities, MJDs and field numbers"""
    V = [(v, j) for j, f in enumerate(fields) for v in visits(folder, star, f)]
    field, rows, err = np.array([j for _, j in V]), [], []
    c = np.where(field == 1, 1 / max((field == 1).sum(), 1), -1 / max((field == 0).sum(), 1))     # second field minus first
    for T in templates:
        s = np.array([[shift(*v[:3], T, lo, hi) for lo, hi in WINDOWS] for v, _ in V])
        x, C = solve(s[:, :, 0], s[:, :, 1])
        rows.append(x)
        err.append(np.sqrt(c @ C @ c))
    return np.array(rows), np.array([v[3] for v, _ in V]), [v[4] for v, _ in V], c, float(np.median(err))


def write(name, head, rows):
    with open(HERE / name, "w", newline="") as f:
        w = csv.writer(f, lineterminator="\n")
        w.writerow(head)
        w.writerows(rows)


if __name__ == "__main__":
    folder = Path(sys.argv[1] if len(sys.argv) > 1 else "sdss_dr17")
    folder.mkdir(exist_ok=True)
    T = [template(folder, *t) for t in TEMPLATES]
    x, v, mjd, c, err = measure(folder, *STAR, T)
    order = np.argsort([int(m) for m in mjd])
    middle = np.median(x, 0)
    write("apogee_common_shifts.csv", ["template_star"] + [f"shift_{mjd[i]}_kms" for i in order], [[t[0]] + ["%.3f" % r[i] for i in order] for t, r in zip(TEMPLATES, x)])
    write("apogee_common_velocities.csv", ["mjd", "v_pipeline_kms", "correction_kms", "v_common_kms"], [[mjd[i], "%.5f" % v[i], "%.3f" % middle[i], "%.5f" % (v[i] + middle[i])] for i in order])
    d = x @ c
    print(f"2018 relative to 2015: {np.median(d):+.3f} km/s, error {err:.3f}, spread over the templates {d.std(ddof=1):.3f}", flush=True)
    rows = []
    for star, a, b in CONTROL:
        y, v, mjd, c, err = measure(folder, star, (a, b), T)
        rows.append([star, a, b, "%.3f" % (c @ v), "%.3f" % (c @ v + np.median(y @ c)), "%.3f" % err])
        print(*rows[-1], flush=True)
    write("apogee_common_control.csv", ["star", "field_1", "field_2", "pipeline_difference_kms", "common_difference_kms", "error_kms"], rows)
    q = np.array([[float(z) for z in r[3:5]] for r in rows])
    print("steady red dwarfs, difference between the fields, rms: pipeline %.2f, common spectra %.2f km/s" % tuple(np.sqrt(np.mean(q ** 2, 0))))
