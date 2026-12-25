#!/usr/bin/env python3
"""Catalina by itself: star sizes, period, eclipse time and every depth from its own 66 points only.
Needs numpy and scipy; about two minutes.

  python3 findings/code/css-j120035-3-035530-fading-eclipses/catalina_alone.py

Two eclipse shapes (limb-darkened and uniform discs) and two point errors (0.020 and 0.015).
Prints the light lost at mid-eclipse and how much worse one unchanging eclipse fits, also when the eclipses
of 2011, 2013-2014 and 2016 may each come a few minutes early or late."""
import csv
from pathlib import Path

import numpy as np
from scipy.optimize import minimize
from scipy.stats import chi2, norm

rows = [r for r in csv.DictReader(open(Path(__file__).resolve().parent / "eclipse_points.csv", encoding="utf-8"))
        if r["survey"] == "Catalina"]
t, y = (np.array([float(r[k]) for r in rows]) for k in ("mjd_tdb_barycentric", "relative_brightness"))
season = np.array([int(r["season"]) for r in rows])
group = np.digitize(season, [2011, 2013, 2015])            # 2006-2008, 2011, 2013-2014, 2016
NAMES = ("2006-2008", "2011", "2013-2014", "2016")
P0, T0 = 3.1725, 53845.31                                  # starting values only
X, W = np.polynomial.legendre.leggauss(20)


def blocked(d, big, small, u):
    """Share of the light of a disc of radius `big` hidden by a dark disc of radius `small` at centre distance d."""
    d = np.maximum(np.abs(np.atleast_1d(d)), 1e-9)[:, None]
    full = np.clip(small - d, 0, big)
    lo, hi = np.maximum(d - small, full), np.minimum(d + small, big)
    hi = np.maximum(hi, lo)

    def light(s):
        m = 1 - np.sqrt(np.clip(1 - (s / big) ** 2, 0, None))
        return s * (1 - u[0] * m - u[1] * m * m)
    s = (hi + lo) / 2 + (hi - lo) / 2 * X
    arc = 2 * np.arccos(np.clip((d * d + s * s - small * small) / (2 * d * s), -1, 1))
    v = (arc * light(s) * W * (hi - lo) / 2).sum(1) + (2 * np.pi * light(full / 2 * (1 + X)) * W * full / 2).sum(1)
    return v / (np.pi * big * big * (1 - u[0] / 3 - u[1] / 6))


def cost(z, u, err, early_late=0):
    """-2 ln(likelihood). z: period shift (1e-4 d), time shift (1e-3 d), size (%), size ratio, light of the second star,
    100 cos i (one value or one per group), then with early_late > 0 (minutes) a time shift for each group after the first."""
    late = np.zeros(4)
    if early_late:
        z, late[1:] = z[:-3], z[-3:]
    r1, ratio, second, tilt = z[2] / 100, z[3], z[4], np.abs(z[5:]) / 100
    if not (.03 < r1 < .16 and .3 < ratio < 1.6 and 0 <= second < .5 and (tilt < .25).all() and abs(z[0]) < 15):
        return 1e6
    p = P0 + z[0] * 1e-4
    a = 2 * np.pi * (((t - T0 - z[1] * 1e-3 - late[group] / 1440) / p + .5) % 1 - .5)
    c = tilt[group] if len(tilt) == 4 else tilt[0]
    q = (y - 1 + (1 - second) * blocked(np.hypot(np.sin(a), c * np.cos(a)), r1, ratio * r1, u)) / err
    penalty = ((late / early_late) ** 2).sum() if early_late else 0
    return -2 * np.logaddexp(np.log(.98) - q * q / 2, np.log(.02 / 6) - q * q / 72).sum() + penalty


def best(u, err, tilts, early_late=0):
    fits = []
    for r1 in (7., 8.5):
        for ratio in (.68, .9):
            z = np.array([0., 2., r1, ratio, .05, *tilts, *([0.] * 3 if early_late else [])])
            for _ in range(3):
                z = minimize(cost, z, args=(u, err, early_late), method="Nelder-Mead",
                             options=dict(maxiter=5000, maxfev=5000, adaptive=True, fatol=1e-3)).x
            fits.append((cost(z, u, err, early_late), tuple(z)))
    return min(fits)


def lost(z, u):
    return np.array([100 * (1 - z[4]) * blocked(c / 100, z[2] / 100, z[3] * z[2] / 100, u)[0] for c in z[5:]])


def ranges(z, u, err, steps=120000):
    """Random-walk sampling; light lost in percent, median and 95% range per group."""
    rng, z = np.random.default_rng(1), np.array(z)
    now, step, keep = cost(z, u, err), np.diag([.15, .6, .12, .015, .015, .3, .25, .3, .3]), []
    for i in range(steps):
        new = z + step @ rng.normal(size=9) * (.8 if i % 3 else .25)
        c = cost(new, u, err)
        if np.log(rng.random()) < (now - c) / 2:
            z, now = new, c
        keep.append(z)
        if i in (5000, 15000):
            h = np.array(keep[i // 2:])
            h[:, 5:] = abs(h[:, 5:])
            step = np.linalg.cholesky(np.cov(h.T) + 1e-12 * np.eye(9))
    return np.percentile([lost(k, u) for k in keep[20000::20]], [50, 2.5, 97.5], axis=0).T


if __name__ == "__main__":
    print(len(rows), "points; closest to mid-eclipse (hours):",
          {n: round(min(abs(float(r["hours_from_mid_eclipse"])) for r, k in zip(rows, group) if k == g), 2) for g, n in enumerate(NAMES)})
    for shape, u in (("limb-darkened", (.5, .2)), ("uniform", (0., 0.))):
        for err in (.020, .015):
            print(f"{shape} discs, error {err:.3f}")
            for minutes in (4, 2, 0):
                free, one = best(u, err, (1., 3.5, 6.5, 8.), minutes), best(u, err, (2.,), minutes)
                d = one[0] - free[0]
                print(f"   one unchanging eclipse, seasons early or late by about {minutes} min: worse by chi-square {d:.1f} "
                      f"for 3 parameters = {norm.isf(chi2.sf(d, 3) / 2):.1f} sigma", flush=True)
            print("   light lost (%):", "; ".join(f"{n} {m:.0f} ({a:.0f} to {b:.0f})" for n, (m, a, b) in zip(NAMES, ranges(free[1], u, err))), flush=True)
