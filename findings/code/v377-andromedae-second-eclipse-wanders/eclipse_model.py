#!/usr/bin/env python3
"""Two round stars (darker towards the edge) on an oval orbit whose long axis turns at a steady rate, tilt fixed. Prints depth and place of both
eclipses for the years given (needs numpy):  python3 eclipse_model.py 1900 1950 1991.2 2019.9 2024.9 2035 2060 2100
Parameters: fit to all data; use --tess for the fit to TESS alone."""
import csv, os, sys
import numpy as np
args = [a for a in sys.argv[1:] if a != "--tess"]; col = 1 if "--tess" in sys.argv else 3
par = [float(r[col]) for r in list(csv.reader(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "fit_parameters.csv"))))[1:]]
r1, k, J, tilt, e, w0, rate, dt, dP, quad = par; r2 = r1 * k; YEAR = 365.25; P, T0 = 4.0634699, 18790.94043; THIRD = 0.125; LD = (0.13, 0.22)
tilt, w0, wd = np.radians(tilt), np.radians(w0), np.radians(rate) / YEAR; tref = T0 + 3 * P + dt; Pa = (P + dP * 1e-5) * (1 - wd * P / 2 / np.pi)
gx, gw = np.polynomial.legendre.leggauss(48)


def mean_from_true(nu):
    E = 2 * np.arctan2(np.sqrt(1 - e) * np.sin(nu / 2), np.sqrt(1 + e) * np.cos(nu / 2)); return E - e * np.sin(E)


def geometry(t):
    """distance of the two centres on the sky (in mean distances) and which star is in front"""
    t = t - quad * ((t - 19713.0) / 36525) ** 2; M = mean_from_true(np.pi / 2 - w0) + 2 * np.pi * (t - tref) / Pa; M = np.mod(M + np.pi, 2 * np.pi) - np.pi; E = M + e * np.sin(M)
    for _ in range(12):
        E = E - (E - e * np.sin(E) - M) / (1 - e * np.cos(E))
    nu = 2 * np.arctan2(np.sqrt(1 + e) * np.sin(E / 2), np.sqrt(1 - e) * np.cos(E / 2)); th = nu + w0 + wd * (t - tref)
    return (1 - e * np.cos(E)) * np.sqrt(1 - (np.sin(tilt) * np.sin(th)) ** 2), np.sin(th)


def hidden(d, a, b):
    """share of the light of star a (radius a) hidden by star b"""
    d = np.asarray(d, float); lo = np.minimum(abs(d - b), a); hi = np.minimum(a, d + b); s = (gx + 1) / 2 * np.pi / 2; r = lo[:, None] + (hi - lo)[:, None] * np.sin(s) ** 2
    w = gw * np.pi / 2 * np.sin(s) * np.cos(s) * (hi - lo)[:, None]; light = lambda q: (lambda m: 1 - LD[0] * (1 - m) - LD[1] * (1 - m) ** 2)(np.sqrt(np.clip(1 - (q / a) ** 2, 0, None)))
    c = (d[:, None] ** 2 + r ** 2 - b ** 2) / np.clip(2 * d[:, None] * r, 1e-12, None); out = (light(r) * 2 * np.arccos(np.clip(c, -1, 1)) * r * w).sum(1); full = np.clip(b - d, 0, a); r = full[:, None] * (gx + 1) / 2
    return np.where(d < a + b, (out + (light(r) * 2 * np.pi * r * gw / 2).sum(1) * full) / (np.pi * a ** 2 * (1 - LD[0] / 3 - LD[1] / 6)), 0)


for year in (float(a) for a in args or [1900, 1950, 1991.2, 2019.9, 2024.9, 2035, 2060, 2100]):
    t = 11545 + (year - 2000) * YEAR + np.arange(0, P, 0.0005); d, front = geometry(t); share1 = 1 / (1 + J * k * k); line = f"{year:.1f}"; mid = {}
    for name, side, a, b, share in (("main", front > 0, r1, r2, share1), ("second", front < 0, r2, r1, 1 - share1)):
        dd = np.where(side, d, 9); i = int(dd.argmin()); depth = -2.5 * np.log10(1 - (1 - THIRD) * share * float(hidden(dd[i:i + 1], a, b)[0])); mid[name] = t[i]; line += f"   {name}: {depth:.4f} mag at {((t[i] - T0) / P) % 1:.4f}"
    print(line)
