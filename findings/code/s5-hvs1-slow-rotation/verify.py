#!/usr/bin/env python3
"""Recomputes the numbers quoted in the entry from the tables beside this file. Standard library only, about 20 seconds.

  python3 findings/code/s5-hvs1-slow-rotation/verify.py
"""
import csv
import math
import statistics as st
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
C = 299792.458
PERIOD, T0 = 1.359817, 57936.875          # days; zero of phase (MJD, barycentric)
BARY = 4.80                               # Earth's motion on 1 Aug 2018, 16:23 UT, towards the star (km/s, astropy)
bad = 0


def table(name):
    with open(HERE / name, newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))


def check(label, value, want, tol, unit=""):
    global bad
    ok = abs(value - want) <= tol
    bad += not ok
    print(f"{'ok  ' if ok else 'FAIL'} {label}: {value:.4g}{unit} (entry: {want:g}{unit})")


def solve(A, b):
    """Gaussian elimination with pivoting."""
    n = len(b)
    M = [list(r) + [y] for r, y in zip(A, b)]
    for i in range(n):
        p = max(range(i, n), key=lambda k: abs(M[k][i]))
        M[i], M[p] = M[p], M[i]
        for k in range(i + 1, n):
            f = M[k][i] / M[i][i]
            for j in range(i, n + 1):
                M[k][j] -= f * M[i][j]
    x = [0.0] * n
    for i in reversed(range(n)):
        x[i] = (M[i][n] - sum(M[i][j] * x[j] for j in range(i + 1, n))) / M[i][i]
    return x


def lsq(cols, y, w):
    """Weighted least squares; returns coefficients, chi2 and the normal matrix."""
    n = len(cols)
    N = [[sum(a * b * c for a, b, c in zip(cols[i], cols[j], w)) for j in range(n)] for i in range(n)]
    r = [sum(a * b * c for a, b, c in zip(cols[i], y, w)) for i in range(n)]
    q = solve(N, r)
    chi2 = sum(c * (b - sum(q[i] * cols[i][k] for i in range(n))) ** 2 for k, (b, c) in enumerate(zip(y, w)))
    return q, chi2, N


def limits(vs, y, level):
    """Best value (parabola through the three lowest points) and where the curve crosses `level` (straight lines)."""
    j = min(range(len(y)), key=y.__getitem__)
    j = min(max(j, 1), len(y) - 2)
    (a, b, c), (p, q, r) = vs[j - 1:j + 2], y[j - 1:j + 2]
    d = (b - a) * (q - r) - (b - c) * (q - p)
    best = b - 0.5 * ((b - a) ** 2 * (q - r) - (b - c) ** 2 * (q - p)) / d
    lo, hi = vs[0], vs[-1]
    for k in range(j, 0, -1):
        if y[k - 1] > level:
            lo = vs[k] + (vs[k - 1] - vs[k]) * (level - y[k]) / (y[k - 1] - y[k])
            break
    for k in range(j, len(y) - 1):
        if y[k + 1] > level:
            hi = vs[k] + (vs[k + 1] - vs[k]) * (level - y[k]) / (y[k + 1] - y[k])
            break
    return best, lo, hi


# 1. V sin i from the three calcium lines: model star, curved background per line and exposure, all refitted here
rows = [r for r in table("spectrum.csv") if r["used"] == "1"]
groups = {}
for r in rows:
    groups.setdefault((r["exposure"], r["line"]), []).append(r)
names = [k for k in rows[0] if k.startswith("model_")]
vs = [float(k[6:]) for k in names]


def powers(g, deg):
    s = [float(r["speed_kms"]) for r in g]
    mid, half = (max(s) + min(s)) / 2, (max(s) - min(s)) / 2
    return [[((x - mid) / half) ** d for x in s] for d in range(deg + 1)]


def chi2_model(name, gs):
    out = 0.0
    for g in gs:
        m, y = [float(r[name]) for r in g], [float(r["flux"]) for r in g]
        w = [1 / float(r["error"]) ** 2 for r in g]
        out += lsq([[a * b for a, b in zip(p, m)] for p in powers(g, 2)], y, w)[1]
    return out


chi = [chi2_model(n, list(groups.values())) for n in names]
scale = min(chi) / len(rows)
y = [(c - min(chi)) / scale for c in chi]
best, lo1, hi1 = limits(vs, y, 1.0)
_, lo3, hi3 = limits(vs, y, 9.0)
print(f"V sin i from the model star: {best:.1f} km/s, 1 sigma {lo1:.0f} to {hi1:.0f}, 3 sigma {lo3:.0f} to {hi3:.0f}, "
      f"chi2 per pixel {scale:.3f} for {len(rows)} pixels")
check("V sin i, model star", best, 38, 1.5, " km/s")
check("no-spin fit is worse by (chi2)", y[vs.index(0.0)], 47, 2)
check("120 km/s fit is worse by (chi2)", y[vs.index(120.0)], 70, 3)

# 2. The same without any star model: smooth background plus three nearly unblurred lines, blurred by spin and instrument
SIG = {"8527": 11.3, "8571": 10.8, "8692": 10.6}


def profile(v, sig):
    """Rotation curve (limb darkening 0.3) blurred by the instrument; table in 1 km/s steps, area 1."""
    s = math.hypot(sig, 3.0)
    if v < 1:
        ker = [(0.0, 1.0)]
    else:
        ker = [(u, 1.4 * math.sqrt(1 - (u / v) ** 2) + 0.15 * math.pi * (1 - (u / v) ** 2)) for u in
               [v * (k + 0.5) / 20 - v for k in range(40)]]
    tot = sum(k for _, k in ker)
    return [sum(k * math.exp(-0.5 * ((x - u) / s) ** 2) for u, k in ker) / tot / s / math.sqrt(2 * math.pi) for x in range(0, 260)]


def prepare(deg):
    out = {}
    for (e, l), g in groups.items():
        yy, w = [float(r["flux"]) for r in g], [1 / float(r["error"]) ** 2 for r in g]
        out.setdefault(l, []).append((powers(g, deg), yy, w, [float(r["speed_kms"]) for r in g]))
    return out


def chi2_free(prep, v, V, tabs):
    out = 0.0
    for l, gs in prep.items():
        tab, a, b, c0 = tabs[l], 0.0, 0.0, 0.0
        for P, yy, w, s in gs:                          # background removed from data and line alike, one depth per line
            t = []
            for x in s:
                d = abs(x - V)
                k = int(d)
                t.append(tab[k] + (tab[k + 1] - tab[k]) * (d - k) if k < 258 else 0.0)
            q, c, N = lsq(P, yy, w)
            z = solve(N, [sum(p * f * u for p, f, u in zip(col, t, w)) for col in P])
            tr = [f - sum(z[i] * P[i][k] for i in range(len(P))) for k, f in enumerate(t)]
            a += sum(u * f * f for u, f in zip(w, tr))
            b += sum(u * f * q_ for u, f, q_ in zip(w, tr, yy))
            c0 += c
        out += c0 - b * b / a
    return out


prep, free, grid = prepare(4), [], [0, 20, 30, 35, 40, 45, 50, 60, 70, 80]
for v in grid:
    tabs = {l: profile(v, s) for l, s in SIG.items()}
    free.append(min((chi2_free(prep, v, V, tabs), V) for V in range(1003, 1022, 3)))
smin = min(free)[0]
yy = [(c - smin) / (smin / len(rows)) for c, _ in free]
fb, f1, f2 = limits(grid, yy, 1.0)
_, f3, f4 = limits(grid, yy, 9.0)
print(f"V sin i without a star model: {fb:.1f} km/s, 1 sigma {f1:.0f} to {f2:.0f}, 3 sigma {f3:.0f} to {f4:.0f}")
check("V sin i, no star model", fb, 43, 2.5, " km/s")
check("radial velocity, corrected for Earth's motion", min(free)[1] + BARY, 1016, 4, " km/s")

# 2b. The same without a star model, on a straight background: beside each calcium line one broad hydrogen line (Paschen 16, 15, 13; sigma 166 km/s)
HYD = {"8527": 157.4, "8571": 115.6, "8692": 99.6}     # distance of the hydrogen line from the calcium line (km/s)
prep, free, grid, n = {}, [], [0, 20, 25, 30, 35, 40, 45, 50, 55, 60, 72.6, 90, 120, 200], 0
for (e, l), g in groups.items():
    g = [r for r in g if abs(float(r["speed_kms"]) - 1011) < 350]
    s, n = [float(r["speed_kms"]) for r in g], n + len(g)
    hyd = [math.exp(-0.5 * ((x - 1011 - HYD[l]) / 166) ** 2) for x in s]
    prep.setdefault(l, []).append((powers(g, 1) + [hyd], [float(r["flux"]) for r in g], [1 / float(r["error"]) ** 2 for r in g], s))
for v in grid:
    tabs = {l: profile(v, s) for l, s in SIG.items()}
    free.append(min((chi2_free(prep, v, V, tabs), V) for V in range(1003, 1022, 3)))
smin = min(free)[0]
yy = [(c - smin) / (smin / n) for c, _ in free]
fb, f1, f2 = limits(grid, yy, 1.0)
_, f3, f4 = limits(grid, yy, 9.0)
print(f"V sin i, calcium beside hydrogen, no star model: {fb:.1f} km/s, 1 sigma {f1:.0f} to {f2:.0f}, 3 sigma {f3:.0f} to {f4:.0f}, "
      f"chi2 per pixel {smin / n:.3f} for {n} pixels; worse by {yy[grid.index(120)]:.0f} at 120 and {yy[grid.index(200)]:.0f} at 200 km/s")
check("V sin i, calcium beside hydrogen", fb, 38, 3, " km/s")
check("its 3 sigma upper limit", f4, 56, 3, " km/s")

# 3. Speeds planted in the star's own spectrum and measured again; the instrument's own blur
rec = {}
for r in table("recovery_test.csv"):
    rec.setdefault((r["set"], float(r["planted"])), []).append(float(r["recovered"]))
A = "best-fit strength"
for v, want in ((0, 4), (40, 39), (72, 68), (120, 116), (200, 190)):
    check(f"planted {v} km/s, came back", st.median(rec[A, v]), want, 1, " km/s")
check("scatter at 40 km/s (the quoted error)", st.stdev(rec[A, 40]), 6, 1, " km/s")
big = rec[A + ", larger run", 60.0]
check("true 60 km/s measured at 37.5 or lower", sum(x <= 37.5 for x in big), 1, 0, f" of {len(big)}")
arc = table("arc_line_widths.csv")
check("instrument blur, mean of 22 lamp lines", st.mean(float(r["sigma_kms"]) for r in arc), 11, 0.5, " km/s")

# 4. The light cycle. Gaia: sine plus constant, without and with four scan-angle terms; TESS: sine per sector, weighted mean


def sine(pts, scan):
    t, y = [float(r["mjd"]) for r in pts], [float(r["flux_pct"]) for r in pts]
    e, one = [float(r["error_pct"]) for r in pts], [1.0] * len(pts)
    ph = [2 * math.pi * (a - T0) / PERIOD for a in t]
    cols = [[math.cos(p) for p in ph], [math.sin(p) for p in ph], one]
    if scan:
        a = [float(r["scan_angle_rad"]) for r in pts]
        cols += [[f(h * x) for x in a] for h in (2, 4) for f in (math.cos, math.sin)]
    lo, hi = 0.0, 5.0                                   # extra scatter that brings chi2 to the number of free points
    for _ in range(25):
        j = (lo + hi) / 2
        w = [1 / (x * x + j * j) for x in e]
        q, c, N = lsq(cols, y, w)
        lo, hi = (j, hi) if c > len(y) - len(cols) else (lo, j)
    var = [solve(N, [1.0 if k == i else 0.0 for k in range(len(cols))])[i] for i in (0, 1)]
    return math.hypot(q[0], q[1]), math.sqrt(sum(var) / 2), math.atan2(q[1], q[0]) / 2 / math.pi % 1


g = [r for r in table("gaia_points.csv") if r["used"] == "1"]
a, ea, pa = sine(g, False)
b, eb, pb = sine([r for r in g if r["scan_angle_rad"]], True)
check("Gaia, height of the cycle", a, 0.41, 0.01, " %")
check("Gaia, with scan-angle terms", b, 0.38, 0.01, " %")
check("Gaia, its error", ea, 0.05, 0.005, " %")
secs, pts = table("tess_sectors.csv"), table("tess_points.csv")
U = (math.cos(2 * math.pi * 0.5220), math.sin(2 * math.pi * 0.5220))   # phase of the joint Gaia and TESS fit
S = []
for s in secs:
    p = [r for r in pts if r["sector"] == s["sector"]]
    c, d, y = ([float(r[k]) for r in p] for k in ("cos_term", "sin_term", "flux_pct"))
    q = lsq([c, d], y, [1.0] * len(p))[0]
    S.append((int(s["sector"]), q[0] * U[0] + q[1] * U[1], q[1] * U[0] - q[0] * U[1], 1 / float(s["error_pct"]) ** 2))


def mean(sel):
    w = sum(x[3] for x in sel)
    return sum(x[1] * x[3] for x in sel) / w, sum(x[2] * x[3] for x in sel) / w, w ** -0.5


i, q, e = mean(S)
check("TESS, height of the cycle, 7 sectors", i, 0.21, 0.01, " %")
check("TESS, its error", e, 0.035, 0.002, " %")
check("TESS sectors with the right sign", sum(x[1] > 0 for x in S), 7, 0)
pt = 0.5220 + math.atan2(q, i) / 2 / math.pi
dp, de = pb - pt, math.hypot(eb / b, e / math.hypot(i, q)) / 2 / math.pi
print(f"     Gaia peaks {dp * PERIOD * 24:.1f} +- {de * PERIOD * 24:.1f} h after TESS ({dp / de:.1f} sigma)")
new = mean([x for x in S if x[0] > 100])
print(f"     TESS 2026 only, looked at again with these points: {new[0]:.2f} +- {new[2]:.2f} %")

# 5. What the two numbers mean together (radius 1.95 Suns), and ordinary A stars of 2.2 to 2.6 solar masses
veq = 2 * math.pi * 1.95 * 695700 / (PERIOD * 86400)
tilt = math.asin(38 / veq)
check("equator speed for one turn per cycle", veq, 72.6, 0.2, " km/s")
check("tilt from pole-on", math.degrees(tilt), 31, 1, " deg")
check("chance of a tilt this small", 100 * (1 - math.cos(tilt)), 15, 1, " %")
check("equator speed for one turn per two cycles", veq / 2, 36, 0.5, " km/s")


def share(limit):
    """Zorec & Royer 2012, table of normal stars, 2.20 to 2.60 Msun: 8% slow (mode 37), 92% fast (sqrt2 alpha 164, lag 18); random tilt."""
    out = 0.0
    for part, s, lag in ((0.08, 37.0, 0.0), (0.92, 164.0, 18.0)):
        for k in range(4000):
            x = (k + 0.5) * 5 / 4000
            v = lag + s * x
            f = 4 / math.sqrt(math.pi) * x * x * math.exp(-x * x) * 5 / 4000
            out += part * f * (1.0 if v <= limit else 1 - math.sqrt(1 - (limit / v) ** 2))
    return 100 * out


check("ordinary A stars with V sin i below 40", share(40), 9, 0.5, " %")
check("ordinary A stars with V sin i below 60", share(60), 15.5, 0.5, " %")
print("ALL OK" if not bad else f"{bad} FAILED")
sys.exit(1 if bad else 0)
