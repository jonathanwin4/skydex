#!/usr/bin/env python3
"""The main fit: V sin i of S5-HVS1 from spectrum.csv and PHOENIX model spectra (needs numpy, scipy, astropy).

  python3 fit_vsini.py <folder>

The folder must hold WAVE_PHOENIX-ACES-AGSS-COND-2011.fits and the 12 HiRes files for 9600 and 9800 K, log g 4.00 and 4.50,
metallicity -0.5, -0.0 and +0.5 from the Goettingen Spectral Library (Husser et al. 2013, arXiv:1303.5632). They are not copied here.
Steps: model at 9630 K, log g 4.23; blurred by rotation (limb darkening 0.3) and by the instrument (11.3 to 10.4 km/s, sigma);
times a curved background for each line and exposure; velocity and calcium strength free at every speed.
"""
import csv
import sys
from pathlib import Path

import numpy as np
from scipy.fft import irfft, next_fast_len, rfft
from scipy.interpolate import CubicSpline
from scipy.optimize import minimize

C, DV = 299792.458, 0.5
LINES = {"8527": 8500.35, "8571": 8544.44, "8692": 8664.52}      # vacuum wavelengths at rest
LG = np.arange(np.log(8260.0), np.log(8945.0), DV / C)
NF = next_fast_len(len(LG) + 4000)
FREQ = np.fft.rfftfreq(NF, DV)
Z = [-0.5, 0.0, 0.5]


def read(folder, T, g, z):
    from astropy.io import fits
    tag = "+0.5" if z > 0 else f"-{abs(z):.1f}"
    w = fits.getdata(folder / "WAVE_PHOENIX-ACES-AGSS-COND-2011.fits").astype(float)
    f = fits.getdata(folder / f"lte{T:05d}-{g:.2f}{tag}.PHOENIX-ACES-AGSS-COND-2011-HiRes.fits").astype(float)
    return w, f


def templates(folder):
    out = []
    for z in Z:
        m = 0
        for T, a in ((9600, 0.85), (9800, 0.15)):
            for g, b in ((4.0, 0.54), (4.5, 0.46)):
                w, f = read(folder, T, g, z)
                f = np.interp(LG, np.log(w), f)
                m = m + a * b * f / np.median(f)
        out.append(rfft(m, NF))
    return out


def blurred(ft, v):
    """ln(model) for the three metallicities at rotation speed v."""
    rot = np.ones_like(FREQ)
    if v > 0.1:
        n = int(np.ceil(v / DV)) + 1
        x = np.arange(-n, n + 1) * DV
        y = np.clip(1 - ((x[:, None] + np.linspace(-0.5, 0.5, 41) * DV) / v) ** 2, 0, None)
        k = (1.4 * np.sqrt(y) + np.pi * 0.15 * y).mean(1)
        rot = np.real(rfft(np.roll(np.r_[k / k.sum(), np.zeros(NF - len(k))], -n)))
    t = np.clip((np.exp(LG) - 8500) / 250, -0.5, 1.5)
    res = []
    for f in ft:
        lo, hi = (irfft(f * rot * np.exp(-2 * (np.pi * s * FREQ) ** 2), NF)[:len(LG)] for s in (11.3, 10.4))
        res.append(np.log(lo * (1 - t) + hi * t))
    return res


def model(L, z):
    i = int(np.clip(np.searchsorted(Z, z) - 1, 0, 1))
    a = (z - Z[i]) / 0.5
    return np.exp(L[i] * (1 - a) + L[i + 1] * a)


def chi2(groups, m, V):
    out = 0.0
    for lw, x, f, w in groups:
        A = np.vander(x, 3) * np.interp(lw - np.log(1 + V / C), LG, m)[:, None] * w[:, None]
        q = np.linalg.lstsq(A, f * w, rcond=None)[0]
        out += ((f * w - A @ q) ** 2).sum()
    return out


def main(folder):
    d = {}
    with open(Path(__file__).resolve().parent / "spectrum.csv", newline="", encoding="utf-8") as f:
        for r in csv.DictReader(f):
            if r["used"] == "1":
                d.setdefault((r["exposure"], r["line"]), []).append([float(r[k]) for k in ("speed_kms", "flux", "error")])
    groups = []
    for (_, line), rows in d.items():
        s, f, e = np.array(rows).T
        x = (s - (s.max() + s.min()) / 2) / ((s.max() - s.min()) / 2)
        groups.append((np.log(LINES[line]) + s / C, x, f, 1 / e))
    n = sum(len(g[2]) for g in groups)
    ft = templates(folder)
    grid = np.r_[0.0, np.arange(10, 100, 5.0), np.arange(100, 160, 10.0), np.arange(160, 301, 20.0)]
    res = []
    for v in grid:
        L = blurred(ft, v)

        def cost(p):
            z = np.clip(p[1] / 10, -1, 1.6)
            return chi2(groups, model(L, z), p[0]) + 1e4 * (p[1] / 10 - z) ** 2
        res.append(min((minimize(cost, [1011, z0], method="Nelder-Mead", options=dict(
            xatol=0.05, fatol=0.02, initial_simplex=[[1011, z0], [1016, z0], [1011, z0 + 2]])) for z0 in (5, 12)), key=lambda r: r.fun))
    c = np.array([r.fun for r in res])
    y = (c - c.min()) / (c.min() / n)
    fine = np.arange(0, 300, 0.25)
    Y = CubicSpline(grid, y)(fine)
    Y -= Y.min()
    j = Y.argmin()
    r = res[int(c.argmin())]
    print(f"V sin i {fine[j]:.1f} km/s, 1 sigma {fine[:j + 1][Y[:j + 1] <= 1][0]:.1f} to {fine[j:][Y[j:] <= 1][-1]:.1f}; "
          f"velocity {r.x[0]:.1f} km/s before Earth's motion; strength {r.x[1] / 10:.2f}; chi2 per pixel {c.min() / n:.3f} ({n} pixels)")


if __name__ == "__main__":
    main(Path(sys.argv[1]))
