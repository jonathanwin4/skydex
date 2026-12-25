#!/usr/bin/env python3
"""Would a third star that adds light to TYC 8548-130-1 have shown in Gaia's positions? Standard library only, a few seconds.

  python3 third_star.py        writes third_star.json
1. Gaia's 67 passages are fitted with position, proper motion, parallax and the 80.8-day orbit, plus a constant acceleration.
2. A bound third star with a share f of the G light, at distance r, moves the light centre of the system with the acceleration
      G / r^2 * |M3 - f (M12 + M3)|,        M12 = star + companion,
   because the star is pulled towards the third star while the third star's own light is pulled the other way. For two stars
   that are nearly alike the two pulls cancel and nothing can be excluded.
   M3 follows from f with an isochrone (isochrone.csv: MIST, [Fe/H] 0.25, 7.9 billion years, absolute G against mass).
   Only the part of the acceleration across the line of sight counts: for random directions it is at least 0.436 of the whole
   in 90% of cases.
"""
import csv
import json
import math
import random
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
YEAR, M_STAR, M_COMPANION = 365.25, 1.05, 0.0535
PARALLAX, M_G = 5.2957, 4.2326                            # mas, corrected for Gaia's bias; absolute G magnitude, extinction included
SHARES = (0.10, 0.20, 0.30, 0.40)


def solve(A, B):
    """A x = B for a matrix B (list of rows), by elimination with pivoting"""
    n, A = len(A), [r[:] + q[:] for r, q in zip(A, B)]
    for i in range(n):
        p = max(range(i, n), key=lambda k: abs(A[k][i]))
        A[i], A[p] = A[p], A[i]
        d = A[i][i]
        A[i] = [v / d for v in A[i]]
        for k in range(n):
            if k != i and A[k][i]:
                f = A[k][i]
                A[k] = [a - f * b for a, b in zip(A[k], A[i])]
    return [r[n:] for r in A]


def orbit_xy(t, P, Tp, e):
    M = math.remainder(2 * math.pi * (t - Tp) / P, 2 * math.pi)
    E = M + 0.85 * e * math.copysign(1, M)
    for _ in range(50):
        d = (E - e * math.sin(E) - M) / (1 - e * math.cos(E))
        E -= d
        if abs(d) < 1e-11:
            break
    return math.cos(E) - e, math.sqrt(1 - e * e) * math.sin(E)


def columns(r, z, acceleration):
    """design row: position, parallax, proper motion, (acceleration,) Thiele-Innes A F B G; the curvature is centred for stability"""
    s, c, t = math.sin(r[1]), math.cos(r[1]), r[0] / YEAR
    x, y = orbit_xy(r[0], *z)
    q = 0.5 * (t * t - 2.25)
    return [s, c, r[2], t * s, t * c] + ([q * s, q * c] if acceleration else []) + [x * c, y * c, x * s, y * s]


def fit(rows, z, acceleration, jitter):
    """Gauss-Newton for P, Tp, e with everything else linear; returns chi2, lnL, values, covariance"""
    step = (1e-3, 1e-2, 1e-4)
    for _ in range(12):
        M = [columns(r, z, acceleration) for r in rows]
        n, w = len(M[0]), [1 / (r[4] ** 2 + jitter ** 2) for r in rows]
        y = [r[3] for r in rows]
        N = [[sum(k * a[i] * a[j] for k, a in zip(w, M)) for j in range(n)] for i in range(n)]
        x = [q[0] for q in solve(N, [[sum(k * a[i] * v for k, a, v in zip(w, M, y))] for i in range(n)])]
        D = []                                            # derivatives with respect to P, Tp, e
        for k in range(3):
            z2 = [v + step[k] * (i == k) for i, v in enumerate(z)]
            D.append([sum(p * (b - a) for p, a, b in zip(x[-4:], m[-4:], columns(r, z2, acceleration)[-4:])) / step[k] for r, m in zip(rows, M)])
        M = [m + [d[i] for d in D] for i, m in enumerate(M)]
        n += 3
        N = [[sum(k * a[i] * a[j] for k, a in zip(w, M)) for j in range(n)] for i in range(n)]
        full = [q[0] for q in solve(N, [[sum(k * a[i] * v for k, a, v in zip(w, M, y))] for i in range(n)])]
        dz = full[-3:]
        z = [z[0] + dz[0], z[1] + dz[1], min(max(z[2] + dz[2], 0.01), 0.95)]
        if max(abs(d) / s for d, s in zip(dz, (0.1, 1.6, 0.07))) < 1e-5:
            break
    res = [v - sum(p * q for p, q in zip(full, a)) for a, v in zip(M, y)]
    c2 = sum(k * v * v for k, v in zip(w, res))
    C = solve(N, [[float(i == j) for j in range(n)] for i in range(n)])
    return c2, -0.5 * c2 + 0.5 * sum(math.log(k) for k in w), full, C, z


def isochrone():
    with open(HERE / "isochrone.csv", newline="") as f:
        return [(float(r["mass"]), float(r["G"])) for r in csv.DictReader(f)]


def mass_of(magnitude, iso):
    for (m1, g1), (m2, g2) in zip(iso, iso[1:]):
        if g1 >= magnitude >= g2:
            return m1 + (m2 - m1) * (g1 - magnitude) / (g1 - g2)
    raise ValueError("outside the isochrone")


def inside(limit, share, iso):
    """third star's mass, and the distance (au) inside which 90% of directions would exceed the limit (mas/yr^2)"""
    m3, m12 = mass_of(M_G - 2.5 * math.log10(share), iso), M_STAR + M_COMPANION
    pull = lambda m: math.sqrt(4 * math.pi ** 2 * m * math.sqrt(1 - 0.9 ** 2) / (limit / PARALLAX))
    return m3, pull(abs(m3 - share * (m12 + m3))), pull(m3)


def run(n=40000, seed=1):
    o = json.loads((HERE / "gaia_dr4_orbit.json").read_text())["elements"]
    with open(HERE / "gaia_transits.csv", newline="") as f:
        rows = [[float(v) for v in list(r.values())[:5]] for r in csv.DictReader(f)]
    z0 = [o[k]["value"] for k in ("period", "t_periastron", "eccentricity")]
    best = {}
    for acc in (False, True):                             # extra scatter chosen by likelihood
        best[acc] = max((fit(rows, z0, acc, j / 1000) + (j / 1000,) for j in range(0, 21, 4)), key=lambda q: q[1])
    c2, lnl, x, C, z, jitter = best[True]
    a, e = x[5:7], [math.sqrt(C[5][5]), math.sqrt(C[6][6])]
    det = C[5][5] * C[6][6] - C[5][6] ** 2
    sigma = math.sqrt((a[0] ** 2 * C[6][6] - 2 * a[0] * a[1] * C[5][6] + a[1] ** 2 * C[5][5]) / det)
    rng, rho = random.Random(seed), C[5][6] / (e[0] * e[1])
    size = []
    for _ in range(n):
        u, v = rng.gauss(0, 1), rng.gauss(0, 1)
        size.append(math.hypot(a[0] + e[0] * u, a[1] + e[1] * (rho * u + math.sqrt(1 - rho * rho) * v)))
    limit = sorted(size)[int(0.95 * n)]
    iso = isochrone()
    table = [dict(share_of_G_light=f, mass_msun=round(m, 2), excluded_inside_au=round(r, 1), arcsec=round(r * PARALLAX / 1000, 2), if_its_light_is_ignored_au=round(q, 1))
             for f in SHARES for m, r, q in [inside(limit, f, iso)]]
    lo, hi = 0.30, 0.499                                  # share at which the two pulls cancel
    for _ in range(40):
        f = (lo + hi) / 2
        m = mass_of(M_G - 2.5 * math.log10(f), iso)
        lo, hi = (f, hi) if m > f * (M_STAR + M_COMPANION + m) else (lo, f)
    return dict(acceleration_mas_yr2=[round(v, 4) for v in a], error_mas_yr2=[round(v, 4) for v in e], extra_scatter_mas=jitter, chi2=round(c2, 1), n_passages=len(rows),
                significance_sigma=round(sigma, 2), gain_in_2lnL=round(2 * (lnl - best[False][1]), 2), limit_95_mas_yr2=round(limit, 4), directions="excluded in 90% of directions", third_star=table,
                nothing_excluded_near=dict(share_of_G_light=round(f, 2), mass_msun=round(m, 2)))


if __name__ == "__main__":
    sys.dont_write_bytecode = True
    r = run()
    (HERE / "third_star.json").write_text(json.dumps(r, indent=1) + "\n")
    print(json.dumps(r, indent=1))
