#!/usr/bin/env python3
"""How well the APOGEE velocities follow Gaia's own orbit, and how often unrelated orbits or velocities do as well.

  python3 chance_match.py         about three minutes; needs numpy. Writes chance_match.json and chance_orbits.csv
D = best chi2 of (Gaia's published astrometric elements with their covariance + APOGEE velocities), for a dark companion (K tied to
the size of the photocentre orbit). Free: the velocity zero point, and the direction of motion, which positions alone leave open.
chance_orbits.csv holds the first 4,000 of each kind of unrelated orbit; the counts in chance_match.json are for all.
For the right orbit D follows chi2 with 3 degrees of freedom. Compared with
  random_omega_and_phase, random_phase   20,000 orbits each with Gaia's period, eccentricity, size, inclination and covariance, but a
                                         random periastron time, with a random omega or with Gaia's
  other_order                            the four velocities in each of the 23 other orders
  other_stars                            velocities of other APOGEE stars placed on this star's dates (8 or 20 random picks of four
                                         nights per star, in random order)
"""
import csv
import itertools
import json
import sys
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent))
from fit_orbit import FLOOR, HERE, Data, column, k_of, table, velocity  # noqa: E402

ORDER = ["semi_major_axis", "arg_periastron", "inclination", "eccentricity", "period", "t_periastron"]


def gaia_elements(data):
    """values and covariance of the elements in ORDER (angles in radians), and the bias-corrected parallax"""
    o = data.orbit["Orbital"]
    unit = np.array([np.pi / 180 if k in ("arg_periastron", "inclination") else 1.0 for k in ORDER])
    k = [o["order"].index(q) for q in ORDER]
    s = np.array([o["elements"][q]["error"] for q in ORDER]) * unit
    x = np.array([o["elements"][q]["value"] for q in ORDER]) * unit
    return x, np.array(o["correlation"])[np.ix_(k, k)] * np.outer(s, s), o["elements"]["parallax"]["value"] - data.bias


def residuals(z, X, Li, plx, t, y, s):
    """z = (a0, omega, i, e, P, Tp), one row per orbit; t, y, s one row per orbit"""
    a0, w, i, e, P, T = z.T
    e = np.clip(e, 0, 0.96)
    r = np.einsum("ij,bj->bi", Li, z - X)
    d = y - velocity(t, P[:, None], T[:, None], e[:, None], w[:, None], k_of(a0 / plx, np.sin(i), P, e)[:, None])
    d = d - np.sum(d / s ** 2, 1, keepdims=True) / np.sum(1 / s ** 2, 1, keepdims=True)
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
    return c


def best(X, C, plx, t, y, s):
    """lowest chi2 per row, from several starts in omega and periastron time and for both directions of motion"""
    Li, sd, X = np.linalg.inv(np.linalg.cholesky(C)), np.sqrt(np.diag(C)), np.atleast_2d(X)
    t, y, s = (np.broadcast_to(np.atleast_2d(q), (len(X), 4)) for q in (t, y, s))
    low = np.full(len(X), np.inf)
    for turn in (0, np.pi):
        XT = X + np.array([0, turn, 0, 0, 0, 0])
        for dw, dT in ((0, 0), (1.2, 0), (-1.2, 0), (0, 1.2), (0, -1.2)):
            low = np.minimum(low, minimise(XT + np.array([0, dw * sd[1], 0, 0, 0, dT * sd[5]]), sd, (XT, Li, plx, t, y, s)))
    return low


def other_star_sets(rng):
    v = {}
    for r in table("other_star_velocities.csv"):
        v.setdefault(r["gaia_dr4_source_id"], []).append(float(r["v_kms"]))
    return np.array([rng.permutation(rng.choice(q, 4, replace=False)) for q in v.values() for _ in range(20 if len(q) > 4 else 8)])


def main(n=20000, seed=12):
    data, rng = Data(), np.random.default_rng(seed)
    x, C, plx = gaia_elements(data)
    t, y, s = data.ta, data.ya, np.hypot(data.sa, FLOOR)
    D0 = float(best(x, C, plx, t, y, s)[0])
    out, rows = dict(D=D0, degrees_of_freedom=3), []
    for name in ("random_omega_and_phase", "random_phase"):
        X = np.repeat(x[None], n, 0)
        X[:, 5] += rng.uniform(-0.5, 0.5, n) * x[4]
        if name == "random_omega_and_phase":
            X[:, 1] = rng.uniform(0, 2 * np.pi, n)
        D = best(X, C, plx, t, y, s)
        rows += [[name, "%.4f" % np.degrees(a), "%.4f" % b, "%.2f" % q] for a, b, q in zip(X[:4000, 1], X[:4000, 5], D)]
        out[name] = dict(n=n, as_good=int(np.sum(D <= D0)), percent=float(100 * np.mean(D <= D0)))
    k = np.array(list(itertools.permutations(range(4)))[1:])
    X = lambda m: np.repeat(x[None], m, 0)
    D = best(X(len(k)), C, plx, t, y[k], s[k])
    out["other_order"] = dict(n=len(k), as_good=int(np.sum(D <= D0)), lowest_D=float(D.min()))
    Y = other_star_sets(rng)
    D = best(X(len(Y)), C, plx, t, Y, np.full(4, np.hypot(0.025, FLOOR)))
    out["other_stars"] = dict(n=len(Y), as_good=int(np.sum(D <= D0)), lowest_D=float(D.min()))
    a, y0 = np.ptp(Y, 1), np.ptp(y)
    similar = (a > y0 / 2) & (a < 2 * y0)
    out["other_stars"].update(similar_range=int(similar.sum()), similar_range_as_good=int(np.sum(D[similar] <= D0)))
    return out, rows


if __name__ == "__main__":
    result, rows = main()
    with open(HERE / "chance_orbits.csv", "w", newline="") as f:
        w = csv.writer(f, lineterminator="\n")
        w.writerow(["unrelated_orbit", "omega_deg", "t_periastron", "D"])
        w.writerows(rows)
    (HERE / "chance_match.json").write_text(json.dumps(result, indent=1) + "\n")
    print(json.dumps(result, indent=1))
