#!/usr/bin/env python3
"""Can the companion be a star of a given mass? Best orbit for each fixed companion mass, with its light left free.

  python3 mass_test.py            half a minute; needs numpy. Writes mass_test.csv
The orbit is fitted to Gaia's positions, Gaia's velocities and the APOGEE visits, with the extra scatter of each fixed at the value of
the joint fit. The host has 0.229 solar masses. chi2 is compared with the best fit of any mass. light_needed is the companion's light
in G, relative to the star's, that brings the photocentre orbit to the size Gaia measured (negative: impossible for a companion).
"""
import csv
import json
import sys
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent))
from fit_orbit import FLOOR, HERE, M1, YEAR, Data, k_of, kepler, start, thiele_innes, velocity  # noqa: E402

COLUMNS = ["companion_solar_masses", "chi2", "chi2_above_best", "light_needed_percent", "K_kms", "P", "Tp", "e", "omega", "cosi", "node", "r", "plx", "gamma_apogee", "gamma_gaia"]


def residuals(q, m2, data, s_al, s_gaia):
    P, Tp, e, w, ci, W, r, plx, ga, gg = q
    e, ci = np.clip(e, 0, 0.95), np.clip(ci, -0.999, 0.999)
    a1 = m2 / (M1 + m2) * ((M1 + m2) * (P / YEAR) ** 2) ** (1 / 3)
    K = k_of(a1, np.sqrt(1 - ci * ci), P, e)
    A, B, F, G = thiele_innes(r * a1 * plx, w, W, ci)
    E = kepler(2 * np.pi * (data.t - Tp) / P, e)
    X, Y = np.cos(E) - e, np.sqrt(1 - e * e) * np.sin(E)
    s = np.hypot(data.s, s_al)
    z = (data.w - (plx + data.bias) * data.f - (B * X + G * Y) * data.S - (A * X + F * Y) * data.C) / s
    M = data.lin / s[:, None]                              # position and proper motion, solved here
    z = z - M @ np.linalg.lstsq(M, z, rcond=None)[0]
    v = lambda t: velocity(t, P, Tp, e, w, K)
    return np.concatenate([z, (data.yr - gg - v(data.tr)) / np.hypot(data.sr, s_gaia), (data.ya - ga - v(data.ta)) / np.hypot(data.sa, FLOOR)])


def best(q, scale, args, steps=400):
    r, lam = residuals(q, *args), 1e-2
    for _ in range(steps):
        J = np.stack([(residuals(q + np.eye(len(q))[k] * scale[k] * 1e-4, *args) - r) / 1e-4 for k in range(len(q))], 1)
        H, g = J.T @ J, J.T @ r
        gain = 0
        while lam < 1e9:
            step = np.clip(np.linalg.solve(H + lam * np.diag(np.diag(H) + 1e-9), g), -5, 5) * scale
            r2 = residuals(q - step, *args)
            if r2 @ r2 < r @ r:
                gain, q, r, lam = r @ r - r2 @ r2, q - step, r2, lam * 0.3
                break
            lam *= 4
        if gain < 1e-7:
            break
    return float(r @ r), q


if __name__ == "__main__":
    data, fitted = Data(), json.loads((HERE / "fit_results.json").read_text())["light_free"]
    c, w = start(data)
    use = [0, 1, 2, 3, 4, 5, 13, 7, 8, 9]
    q0, scale, noise = c[use], w[use], (fitted["s_al"]["median"], fitted["s_gaia"]["median"])
    for i, k in enumerate(("P", "Tp", "e")):
        q0[i] = fitted[k]["median"]
    q0[3] = np.radians(fitted["omega_deg"]["median"])
    grid = np.round(np.r_[np.arange(0.060, 0.0901, 0.001), 0.1, 0.12, 0.15, 0.2], 4)
    middle, rows = int(np.argmin(np.abs(grid - 0.073))), {}
    for order in (range(middle, -1, -1), range(middle, len(grid))):
        q = q0.copy()
        for j in order:                                    # each mass starts from its neighbour's orbit, and from others tilted more
            tries = [best(p, scale, (grid[j], data, *noise)) for p in [q] + [np.r_[q[:4], ci, q[5:]] for ci in (-0.6, -0.8)]]
            c2, q = min(tries, key=lambda x: x[0])
            share = grid[j] / (M1 + grid[j]) * (1 - q[6])
            a1 = grid[j] / (M1 + grid[j]) * ((M1 + grid[j]) * (q[0] / YEAR) ** 2) ** (1 / 3)
            rows[j] = [grid[j], c2, 0, 100 * share / (1 - share), k_of(a1, np.sqrt(1 - q[4] ** 2), q[0], q[2]), *q]
    low = min(r[1] for r in rows.values())
    with open(HERE / "mass_test.csv", "w", newline="") as f:
        out = csv.writer(f, lineterminator="\n")
        out.writerow(COLUMNS)
        for j in sorted(rows):
            r = rows[j]
            r[2] = r[1] - low
            out.writerow(["%g" % r[0], "%.2f" % r[1], "%.2f" % r[2], "%.2f" % r[3], "%.2f" % r[4]] + ["%.6f" % x for x in r[5:]])
            print("%.3f solar masses: chi2 above best %.1f, light %.1f%%, K %.1f km/s, i %.0f deg" % (r[0], r[2], r[3], r[4], np.degrees(np.arccos(r[9]))))
