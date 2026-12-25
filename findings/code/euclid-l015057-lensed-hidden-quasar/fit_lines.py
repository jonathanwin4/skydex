#!/usr/bin/env python3
"""Fits the emission lines in the public Euclid spectra of EUCL-DR1-L015057. Needs numpy, scipy and astropy.

  python3 fit_lines.py EUC_SIR_W-COMBSPEC_102017293_20250826T160014.114981Z.fits [--scan] [--write]

The file (45 MB) is public:
https://nasa-irsa-euclid-dr1.s3.us-east-1.amazonaws.com/dr1/SIR_COMBINED_SPECTRA/102017293/EUC_SIR_W-COMBSPEC_102017293_20250826T160014.114981Z.fits
--write saves the measured values as line_fits.csv, --scan leaves the spreading direction free.

Which point of light emits the lines? Euclid's spectra have no slit. Light sitting a arcsec away from the extracted
object, along the direction in which the spectrum is spread, lands at a wavelength shifted by a x 44.7 Angstrom
(13.4 Angstrom per 0.3 arcsec pixel). The two grism settings spread the light in opposite directions, so the shift
changes sign between them. A line that stays put in all exposures comes from the extracted object itself.
Model: one [O III] pair at each of the three points (SE, NW, NE), each with its own redshift, width and strength,
plus a straight continuum per exposure. The spreading direction is position angle 141 degrees, one edge direction of
the detectors on the sky. Euclid took eight exposures; the five with at least 25 good values near [O III] are used."""
import csv
import sys
from pathlib import Path

import numpy as np
from astropy.io import fits
from scipy.optimize import curve_fit, least_squares

HERE = Path(__file__).resolve().parent
RA0, DE0 = 38.71528, -52.550359
COSD = np.cos(np.radians(DE0))
ID = {"SE image": -387160416525506942, "ring centre": -387152453525503481}
OBJ = {"SE image": (38.71604162, -52.55069421), "ring centre": (38.71524533, -52.55034818)}      # Euclid catalogue
OBJ = {k: ((a - RA0) * 3600 * COSD, (d - DE0) * 3600) for k, (a, d) in OBJ.items()}               # arcsec east, north
IMG = {"SE": (1.70, -1.19), "NW": (-0.60, 0.42), "NE": (1.45, 0.49)}                              # from the VIS image
O3B, O3A = 5008.24, 4960.295        # vacuum wavelengths
DISP = -13.4 / 0.3                  # Angstrom per arcsec; sign for RGS000, opposite for RGS180
C = 299792.458
gauss = lambda x, m, s: np.exp(-0.5 * ((x - m) / s) ** 2)


def load(path):
    """Single exposures near [O III], and the combined spectra (wavelength, flux in 1e-16 erg/s/cm2/A, error)."""
    single, combined = {}, {}
    with fits.open(path) as f:
        name = None
        for h in f:
            if h.name.endswith("_META"):
                name = next((k for k, v in ID.items() if v == h.header.get("OBJ_ID")), None)
            if name is None or not h.name.endswith("SIGNAL"):
                continue
            w, s, v = (np.array(h.data[c], float) for c in ("WAVELENGTH", "SIGNAL", "VAR"))
            ok = (v > 0) & np.isfinite(s) & (s > 0.005)
            if "COMBINED" in h.name:
                ok &= (h.data["NDITH"] >= 2) & (w > 12150) & (w < 18200)
                combined[name] = np.array([w[ok], s[ok], np.sqrt(v[ok])])
            else:
                ok &= ((h.data["MASK"].astype(int) & 1) == 0) & (w > 16440) & (w < 17140)
                if ok.sum() >= 25:
                    single[name, h.header["GWA_POS"], h.header["GWA_TILT"], h.header["PTGID"]] = np.array([w[ok], s[ok], np.sqrt(v[ok])])
    return single, combined


def along(p, pa):
    return p[0] * np.sin(np.radians(pa)) + p[1] * np.cos(np.radians(pa))


def fit(data, pa=141.0, se_emits=True, mode="[O III] pair", move=0.0):
    names = list(IMG)
    pos = dict(IMG)
    pos["SE"] = (IMG["SE"][0] + move * np.sin(np.radians(141)), IMG["SE"][1] + move * np.cos(np.radians(141)))

    def solve(p, full=False):
        res, info = [], {}
        for spec in OBJ:
            keys = [k for k in data if k[0] == spec]
            A, Y = [], []
            for j, key in enumerate(keys):
                _, grism, tilt, _ = key
                x, y, e = data[key]
                e = np.hypot(e, 0.03 * y)
                sgn = 1 if grism == "RGS000" else -1
                B = np.zeros((x.size, 3 + 2 * len(keys)))
                for k, nm in enumerate(names):
                    if nm == "SE" and not se_emits and spec == "SE image":
                        continue
                    sh = sgn * DISP * (along(pos[nm], pa + tilt) - along(OBJ[spec], pa + tilt))
                    main = O3B * (1 + p[k])
                    s = np.exp(p[3 + k])
                    B[:, k] = gauss(x, main + sh, s)
                    if mode == "[O III] pair":
                        B[:, k] += gauss(x, main * O3A / O3B + sh, s) / 2.98
                    elif mode == "H-alpha and [N II]":       # strongest line read as H-alpha, free [N II] strength
                        n2 = np.exp(p[6])
                        B[:, k] += n2 * (gauss(x, main * 6585.27 / 6564.61 + sh, s) + gauss(x, main * 6549.86 / 6564.61 + sh, s) / 2.96)
                B[:, 3 + 2 * j] = 1
                B[:, 4 + 2 * j] = (x - 16790) / 330
                A.append(B / e[:, None])
                Y.append(y / e)
            A, Y = np.vstack(A), np.concatenate(Y)
            c = np.linalg.lstsq(A, Y, rcond=None)[0]
            r = Y - A @ c
            res.append(r)
            cov = np.linalg.pinv(A.T @ A) * max((r ** 2).sum() / r.size, 1)
            w = np.exp(p[3:6]) * 2.507
            info[spec] = {n: (c[k] * w[k], np.sqrt(max(cov[k, k], 0)) * w[k]) for k, n in enumerate(names)}
        r = np.concatenate(res)
        return (r, info) if full else r

    p0 = [2.365] * 3 + list(np.log([25, 35, 35]))
    lo, hi = [2.355] * 3 + [np.log(9)] * 3, [2.375] * 3 + [np.log(75)] * 3
    if mode.startswith("H-alpha"):
        p0, lo, hi = p0 + [np.log(0.3)], lo + [np.log(0.001)], hi + [np.log(3)]
    s = least_squares(solve, p0, bounds=(lo, hi), x_scale=[.002] * 3 + [.3] * (len(p0) - 3))
    r, info = solve(s.x, True)
    return (r ** 2).sum(), r.size, s.x, info


def line_in_one_exposure(d):
    """Wavelength of [O III] 5008 in one exposure, with no assumption about where the light comes from."""
    x, y, e = d
    f = lambda t, a, b, z, s, p: a + b * (t - 16790) / 330 + p * (gauss(t, O3B * (1 + z), s) + gauss(t, O3A * (1 + z), s) / 2.98)
    best = None
    for z0 in (2.362, 2.365, 2.368):
        p, cv = curve_fit(f, x, y, p0=[.08, 0, z0, 25, .2], sigma=e, absolute_sigma=True, bounds=([-9, -9, 2.35, 8, 0], [9, 9, 2.38, 80, 9]))
        c2 = (((y - f(x, *p)) / e) ** 2).sum() / (x.size - 5)
        if best is None or c2 < best[0]:
            best = (c2, p[2], np.sqrt(cv[2, 2] * max(c2, 1)))
    return O3B * (1 + best[1]), O3B * best[2]


def lsq(cols, y, e):
    """Weighted linear least squares; errors scaled up to the scatter."""
    A = np.array(cols).T / e[:, None]
    cov = np.linalg.inv(A.T @ A)
    x = cov @ A.T @ (y / e)
    c2 = ((y / e - A @ x) ** 2).sum() / (y.size - len(cols))
    return x, np.sqrt(np.diag(cov) * max(c2, 1)), c2


def faint_lines(d, z, s):
    """Strength of [O II], [Ne III] and H-beta next to a local straight continuum."""
    out = {}
    for name, rest in (("[O II] 3729", 3728.8), ("[Ne III] 3870", 3869.86), ("narrow H-beta", 4862.68)):
        c = rest * (1 + z)
        q = (abs(d[0] - c) < 350) & (abs(d[0] - 16690) >= 70) & (abs(d[0] - 16850) >= 90)
        x, y, e = d[:, q]
        v, er, _ = lsq([gauss(x, c, s), np.ones(x.size), (x - c) / 350], y, e)
        out[name] = (v[0] * s * 2.507, er[0] * s * 2.507)
    return out


def broad_hbeta(d, width, lo=4600, hi=5150, curve=False, z=2.365):
    """Broad H-beta of a given width (km/s) next to the narrow lines: rest-frame equivalent widths in Angstrom."""
    x = d[0] / (1 + z)
    q = (x > lo) & (x < hi)
    x, y, e = x[q], d[1][q], d[2][q]
    best = None
    for s in np.arange(1.5, 16, 0.5):
        for dz in range(-6, 7):
            p = lambda mu, w: gauss(x - dz * x / 5007, mu, w)
            o3 = lambda w: p(O3B, w) + p(O3A, w) / 2.98
            cols = [o3(s), p(4862.68, s), o3(2.5 * s), np.ones(x.size), (x - 4862) / 275] + ([((x - 4862) / 275) ** 2] if curve else [])
            v, er, c2 = lsq(cols, y, e)
            if v[:3].min() >= 0 and (best is None or c2 < best[0]):
                best = (c2, s, cols, v, p)
    c2, s, cols, v, p = best
    w = width / 2.355 / C * 4862.68
    v2, er2, _ = lsq(cols + [p(4862.68, w)], y, e)
    k = 2.507 / v[3]
    return {"broad": (v2[-1] * w * k, er2[-1] * w * k), "[O III]": s * (v[0] + 2.5 * v[2]) * k, "narrow": s * v[1] * k,
            "continuum": v[3] * 1e-16 * (4862.68 * (1 + z)) ** 2 / 2.998e18 * 1e29}


if __name__ == "__main__":
    args = [a for a in sys.argv[1:] if not a.startswith("--")]
    if not args:
        sys.exit(__doc__)
    single, combined = load(args[0])
    rows = []
    put = lambda *a: (rows.append(a), print("  ".join(str(v) for v in a)))
    for (spec, grism, tilt, exposure), d in single.items():
        if spec == "SE image":
            w, e = line_in_one_exposure(d)
            put("[O III] 5008 in one exposure", spec, exposure, grism, tilt, f"{w:.1f}", f"{e:.1f}", "Angstrom")
    c2, n, p, info = fit(single)
    for k, nm in enumerate(IMG):
        put("redshift from [O III], all exposures", nm + " image", "all", "", "", f"{p[k]:.4f}", "", "")
        for s in OBJ:
            put(f"[O III] 5008 flux of the {nm} image", s, "all", "", "", f"{info[s][nm][0]:.2f}", f"{info[s][nm][1]:.2f}", "1e-16 erg/s/cm2")
    put("chi2, every point emits", "both", "all", "", "", f"{c2:.0f}", "", f"{n} values")
    put("chi2, no line from the SE image", "both", "all", "", "", f"{fit(single, se_emits=False)[0]:.0f}", "", f"{n} values")
    put("chi2, H-alpha and [N II] at z = 1.57", "both", "all", "", "", f"{fit(single, mode='H-alpha and [N II]')[0]:.0f}", "", f"{n} values")
    put("chi2, one line instead of the pair", "both", "all", "", "", f"{fit(single, mode='single line')[0]:.0f}", "", f"{n} values")
    for m in (-.4, -.3, -.2, -.1, 0, .1, .2, .3, .4):
        put(f"chi2, SE line moved by {m:+.1f} arcsec along the spreading direction", "both", "all", "", "", f"{fit(single, move=m)[0]:.0f}", "", f"{n} values")
    for s, z, width in (("SE image", 2.3636, 27.0), ("ring centre", 2.3677, 83.0)):
        for line, (v, e) in faint_lines(combined[s], z, width).items():
            put(line, s, "combined", "", "", f"{v:.2f}", f"{e:.2f}", "1e-16 erg/s/cm2")
    b = broad_hbeta(combined["SE image"], 5000)
    put("continuum at H-beta", "SE image", "combined", "", "", f"{b['continuum']:.1f}", "", "microjansky")
    put("[O III] 5008, equivalent width", "SE image", "combined", "", "", f"{b['[O III]']:.1f}", "", "Angstrom, rest frame")
    put("narrow H-beta, equivalent width", "SE image", "combined", "", "", f"{b['narrow']:.1f}", "", "Angstrom, rest frame")
    for width in (3000, 5000, 8000):
        for lo, hi, curve in ((4600, 5150, False), (4600, 5150, True), (4000, 5300, False)):
            v, e = broad_hbeta(combined["SE image"], width, lo, hi, curve)["broad"]
            put(f"broad H-beta {width} km/s wide, {lo} to {hi} Angstrom, {'curved' if curve else 'straight'} continuum", "SE image", "combined", "", "",
                f"{v:.1f}", f"{e:.1f}", "Angstrom, rest frame")
    if "--write" in sys.argv:
        with open(HERE / "line_fits.csv", "w", newline="") as f:
            csv.writer(f).writerows([("quantity", "spectrum", "exposure", "grism", "tilt_deg", "value", "error", "unit")] + rows)
    if "--scan" in sys.argv:
        print("spreading direction left free, position angle: chi2, NW minus SE (km/s), NW/SE strength")
        for pa in range(0, 180, 10):
            c2, n, p, info = fit(single, pa=pa)
            print(f"  {pa:3d}: {c2:.0f}, {(p[1] - p[0]) / (1 + p[0]) * C:.0f}, {info['ring centre']['NW'][0] / info['ring centre']['SE'][0]:.1f}")
