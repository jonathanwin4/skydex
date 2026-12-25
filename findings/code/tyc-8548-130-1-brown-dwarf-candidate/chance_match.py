#!/usr/bin/env python3
"""How well the ground-based velocities follow Gaia's own orbit, and how often an unrelated orbit does as well.

  python3 chance_match.py         about half a minute; needs numpy. Writes chance_orbits.csv
D = best chi2 of (Gaia's published elements with their covariance + ground velocities) minus best chi2 of Gaia's elements alone,
for a dark companion (K tied to the size of the photocentre orbit); only the velocity zero point is free. For the right orbit
D follows chi2 with (number of velocities - 1) degrees of freedom. The unrelated orbits keep Gaia's period, eccentricity, size,
inclination and covariance, but get a random periastron time and a random omega (or a random periastron time only).
"""
import csv
import json
import sys
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent))
from fit_orbit import HERE, ground_velocities, k_of, velocity  # noqa: E402

ORDER = ["semi_major_axis", "arg_periastron", "inclination", "semi_amplitude_primary", "eccentricity", "period", "t_periastron"]
FLOOR = 0.08                                              # km/s, added in quadrature to every ground-based velocity


def gaia_elements():
    """values and covariance of the elements in ORDER (angles in radians), and the bias-corrected parallax"""
    o = json.loads((HERE / "gaia_dr4_orbit.json").read_text())
    unit = np.array([np.pi / 180 if k in ("arg_periastron", "inclination") else 1.0 for k in ORDER])
    k = [o["order"].index(q) for q in ORDER]
    s = np.array([o["elements"][q]["error"] for q in ORDER]) * unit
    x = np.array([o["elements"][q]["value"] for q in ORDER]) * unit
    return x, np.array(o["correlation"])[np.ix_(k, k)] * np.outer(s, s), o["elements"]["parallax"]["value"] - o["tentative_parallax_bias"]


def residuals(z, X, Li, plx, t=None, y=None, s=None):
    """z = (a0, omega, i, e, P, Tp), one row per orbit"""
    a0, w, i, e, P, T = z.T
    e = np.clip(e, 0, 0.96)
    K = k_of(a0 / plx, np.sin(i), P, e)
    r = np.einsum("ij,bj->bi", Li, np.stack([a0, w, i, K, e, P, T], 1) - X)
    if t is None:
        return r
    d = y - velocity(t[None], P[:, None], T[:, None], e[:, None], w[:, None], K[:, None])
    d = d - np.sum(d / s ** 2, 1, keepdims=True) / np.sum(1 / s ** 2)
    return np.concatenate([r, d / s], 1)


def minimise(z, scale, args, steps=60):
    """Levenberg-Marquardt for many orbits at once"""
    n, r = z.shape[1], residuals(z, *args)
    c, lam = np.sum(r * r, 1), np.full(len(z), 1e-2)
    for it in range(steps):
        J = np.stack([(residuals(z + np.eye(n)[k] * scale[k] * 1e-4, *args) - r) / 1e-4 for k in range(n)], 2)
        H, g = np.einsum("bki,bkj->bij", J, J), np.einsum("bki,bk->bi", J, r)
        A = H + np.einsum("bi,ij->bij", lam[:, None] * (np.einsum("bii->bi", H) + 1e-9), np.eye(n))
        q = z + np.clip(-np.linalg.solve(A, g[..., None])[..., 0], -4, 4) * scale
        q[:, 3] = np.clip(q[:, 3], 0.001, 0.95)
        r2 = residuals(q, *args)
        c2 = np.sum(r2 * r2, 1)
        ok = c2 < c
        gain = np.where(ok, c - c2, 0).max()
        z, r, c, lam = np.where(ok[:, None], q, z), np.where(ok[:, None], r2, r), np.where(ok, c2, c), np.clip(np.where(ok, lam * 0.3, lam * 4), 1e-9, 1e9)
        if it > 8 and gain < 1e-4 and (lam[~ok] > 1e3).all():
            break
    return c, z


def best(X, C, plx, t=None, y=None, s=None):
    Li, sd = np.linalg.inv(np.linalg.cholesky(C)), np.sqrt(np.diag(C))[[0, 1, 2, 4, 5, 6]]
    X = np.atleast_2d(X)
    z0 = X[:, [0, 1, 2, 4, 5, 6]]
    low, zb = np.full(len(X), np.inf), z0.copy()
    for dw, dT in ((0, 0), (1.2, 0), (-1.2, 0), (0, 1.2), (0, -1.2)) if t is not None else ((0, 0),):
        z = z0.copy()
        z[:, 1] += dw * sd[1]
        z[:, 5] += dT * sd[5]
        c, z = minimise(z, sd, (X, Li, plx, t, y, s))
        k = c < low
        low, zb = np.where(k, c, low), np.where(k[:, None], z, zb)
    return low, zb


def chance(n=5000, galah=True, seed=12):
    x, C, plx = gaia_elements()
    t, y, s, _ = ground_velocities(galah)
    s, rng = np.hypot(s, FLOOR), np.random.default_rng(seed)
    base = best(x, C, plx)[0][0]
    c, z = best(x, C, plx, t, y, s)
    out, rows = dict(n_velocities=len(t), D=float(c[0] - base), dof=len(t) - 1), []
    for name in ("random_omega_and_phase", "random_phase"):
        X = np.repeat(x[None], n, 0)
        X[:, 6] += rng.uniform(-0.5, 0.5, n) * x[5]
        if name == "random_omega_and_phase":
            X[:, 1] = rng.uniform(0, 2 * np.pi, n)
        D = best(X, C, plx, t, y, s)[0] - base
        rows += [[name, "%.4f" % np.degrees(a), "%.4f" % b, "%.2f" % q] for a, b, q in zip(X[:, 1], X[:, 6], D)]
        out[name] = dict(n=n, as_good=int(np.sum(D <= out["D"])), fraction=float(np.mean(D <= out["D"])))
    return out, rows


if __name__ == "__main__":
    result, rows = chance()
    with open(HERE / "chance_orbits.csv", "w", newline="") as f:
        w = csv.writer(f, lineterminator="\n")
        w.writerow(["unrelated_orbit", "omega_deg", "t_periastron", "chi2_match"])
        w.writerows(rows)
    print(json.dumps(result, indent=1))
