#!/usr/bin/env python3
"""Candidate third star: wobble in Gaia DR4 positions, and whether its pull tips the eclipsing pair at the observed speed.
Needs numpy; about three minutes. Reads gaia_transits.csv and depth_per_season.csv, writes third_star.json and
third_star_curve.csv. Everything here depends on a model; the eclipse depths do not use it.

  python3 findings/code/css-j120035-3-035530-fading-eclipses/third_star.py
"""
import csv
import json
import math
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
YEAR = 365.25
T_REF = 57936.375                 # J2017.5 as MJD
PAIR = 3.172496 / YEAR            # period of the eclipsing pair (yr)
JITTER = 0.080                    # extra error (mas) that a star without an orbit needs
CANDIDATES = (158.9, 66.0, 36.0)  # trial outer periods (d)
rng = np.random.default_rng(11)

rows = list(csv.DictReader(open(HERE / "gaia_transits.csv")))
t, y, e, psi, plx = (np.array([float(r[k]) for r in rows]) for k in
                     ("mjd_tcb_barycentric", "position_along_scan_mas", "error_mas", "scan_angle_deg", "parallax_factor"))
s, c, x = np.sin(np.radians(psi)), np.cos(np.radians(psi)), t - T_REF
base = np.array([s, c, x / YEAR * s, x / YEAR * c, plx])


def circle(p):
    a = 2 * np.pi * x / p
    return np.array([np.cos(a) * s, np.cos(a) * c, np.sin(a) * s, np.sin(a) * c])


def ellipse(p, ecc, phase):
    m = 2 * np.pi * (x / p - phase)
    u = m.copy()
    for _ in range(25):
        u -= (u - ecc * np.sin(u) - m) / (1 - ecc * np.cos(u))
    a, b = np.cos(u) - ecc, math.sqrt(1 - ecc ** 2) * np.sin(u)
    return np.array([a * s, a * c, b * s, b * c])


def solve(cols, err):
    a = (cols / err).T
    q = np.linalg.lstsq(a, y / err, rcond=None)[0]
    r = y / err - a @ q
    return float(r @ r), q


def wobble(q):
    """Size of the wobble (mas) and cosine of the tilt of the outer orbit from the four linear orbit terms."""
    b, a, g, f = q[..., 5], q[..., 6], q[..., 7], q[..., 8]
    k, m = (a * a + b * b + f * f + g * g) / 2, a * g - b * f
    size = np.sqrt(k + np.sqrt(np.maximum(k * k - m * m, 0)))
    return size, m / size ** 2


out = {"note": "Depends on a model. The outer period is not settled."}

# 1. Is the wobble real? Period scan, then the same scan after shuffling the residuals.
err = np.hypot(e, JITTER)
c0, q0 = solve(base, err)
periods = 1 / np.arange(1 / 2500, 1 / 12, 1 / 2100 / 6)
drops = np.array([c0 - solve(np.vstack([base, circle(p)]), err)[0] for p in periods])
out["chi2_without_orbit"], out["transits"] = round(c0, 1), len(y)
out["best_period_days"], out["best_chi2_drop"] = round(float(periods[drops.argmax()]), 1), round(float(drops.max()), 1)
out["chi2_drop_near"] = {str(p): round(float(drops[abs(periods / p - 1) < 0.03].max()), 1) for p in CANDIDATES}
r0 = (y - q0 @ base) / err
q_base = np.linalg.qr((base / err).T)[0]
q_orbit = [np.linalg.qr((np.vstack([base, circle(p)]) / err).T)[0] for p in periods[::2]]


def drop(r):
    return ((r @ r) - ((q_base.T @ r) ** 2).sum()) - min(r @ r - ((k.T @ r) ** 2).sum() for k in q_orbit)


null = np.array([drop(rng.permutation(r0) * rng.choice([-1, 1], len(r0))) for _ in range(5000)])
out["shuffles"], out["largest_chi2_drop_in_shuffles"] = len(null), round(float(null.max()), 1)
out["shuffles_reaching_the_observed_drop"] = int((null >= drops.max()).sum())

# 2. For each period: mass of a dark third star, and does it tip the pair as fast as the eclipses fade?
season = [r for r in csv.DictReader(open(HERE / "depth_per_season.csv"))
          if int(r["season"]) in (2006, 2007, 2008, 2011, *range(2013, 2021), 2022, 2024)]
when = np.array([float(r["year"]) for r in season])
tilt = np.array([0.0 if int(r["season"]) < 2009 else float(r["cos_inclination"]) for r in season])
wide = np.array([0.017 if int(r["season"]) < 2009 else
                 max((float(r["cos_high_68"]) - float(r["cos_low_68"])) / 2, 0.0035) for r in season])


def turn(n, axis, angle):
    ca, sa = np.cos(angle)[:, None], np.sin(angle)[:, None]
    return n * ca + np.cross(axis, n) * sa + axis * ((n * axis).sum(1)[:, None] * (1 - ca))


years = np.arange(2005.5, 2027.01, 0.25)
out["trial_periods"], curve = {}, None
small = np.hypot(e, 0.012)
for p0 in CANDIDATES:
    trial = []
    for _ in range(6000):
        p, ecc, ph = p0 * rng.uniform(0.97, 1.03), rng.uniform(0, 0.6), rng.random()
        trial.append((solve(np.vstack([base, ellipse(p, ecc, ph)]), small)[0], p, ecc, ph))
    trial = np.array(trial)
    w = np.exp(-0.5 * (trial[:, 0] - trial[:, 0].min()))
    like, keep = [], []
    for i in rng.choice(len(trial), 900, p=w / w.sum()):
        _, p, ecc, ph = trial[i]
        cols = np.vstack([base, ellipse(p, ecc, ph)])
        q, n = solve(cols, small)[1], 500
        a = cols / small
        size, c3 = wobble(rng.multivariate_normal(q, np.linalg.inv(a @ a.T), n))
        m1, m2 = rng.normal(0.84, 0.06, n), rng.normal(0.57, 0.07, n)     # pair, solar masses (assumed)
        m12, py, au = m1 + m2, p / YEAR, size / q[4]
        m3 = np.full(n, 0.1)
        for _ in range(80):
            m3 = au * (m12 + m3) ** (2 / 3) / py ** (2 / 3)               # third star gives no light
        m = m12 + m3
        l1 = m1 * m2 / m12 * np.sqrt(m12 * (m12 * PAIR ** 2) ** (1 / 3))
        l2 = m12 * m3 / m * np.sqrt(m * (m * py ** 2) ** (1 / 3) * (1 - ecc ** 2))
        node, c1 = rng.uniform(0, 2 * np.pi, n), rng.uniform(0, 0.02, n) * rng.choice([-1, 1], n)
        s3 = np.sqrt(1 - c3 ** 2)
        n1 = np.c_[np.sqrt(1 - c1 ** 2), 0 * c1, c1]
        n2 = np.c_[s3 * np.cos(node), s3 * np.sin(node), c3]
        mutual = (n1 * n2).sum(1)
        total = l1[:, None] * n1 + l2[:, None] * n2
        size_l = np.linalg.norm(total, axis=1)
        axis = total / size_l[:, None]
        rate = -2 * np.pi * 0.75 * m3 / m * PAIR / py ** 2 / (1 - ecc ** 2) ** 1.5 * mutual * size_l / l2   # rad/yr
        cz = np.array([turn(n1, axis, rate * (z - 2007.2))[:, 2] for z in when]).T
        scale = rng.normal(1, 0.05, n)[:, None]                           # 5% on the star sizes
        chi2 = (((abs(cz) * scale - tilt) / wide) ** 2).sum(1)
        like.append(np.exp(-0.5 * chi2))
        keep.append(np.c_[m3, np.degrees(np.arccos(mutual)), 2 * np.pi / abs(rate), n1, axis, rate, scale, chi2])
    like, keep = np.concatenate(like), np.concatenate(keep)
    q = solve(np.vstack([base, circle(p0)]), small)[1]
    size, _ = wobble(q)
    res = {"wobble_mas": round(float(size), 3), "mean_likelihood_of_depth_history": float("%.3g" % like.mean()),
           "best_chi2_of_%d_seasons" % len(when): round(float(keep[:, -1].min()), 1),
           "dark_third_star_solar_masses_68": [round(float(v), 2) for v in np.percentile(keep[:, 0], [16, 50, 84])]}
    if p0 == CANDIDATES[0]:
        k = keep[rng.choice(len(keep), 4000, p=like / like.sum())]
        res["after_using_the_depths"] = {
            "independent_samples": round(float(like.sum() ** 2 / (like ** 2).sum())),
            "third_star_solar_masses_95": [round(float(v), 2) for v in np.percentile(k[:, 0], [2.5, 50, 97.5])],
            "angle_between_orbits_deg_68": [round(float(v)) for v in np.percentile(k[:, 1], [16, 50, 84])],
            "one_turn_of_the_plane_years_68": [round(float(v)) for v in np.percentile(k[:, 2], [16, 50, 84])]}
        cz = np.array([abs(turn(k[:, 3:6], k[:, 6:9], k[:, 9] * (z - 2007.2))[:, 2]) * k[:, 10] for z in years])
        curve = np.percentile(cz, [2.5, 50, 97.5], axis=1).T
        later = np.arange(2024, 2100, 0.5)
        cz = np.array([abs(turn(k[:, 3:6], k[:, 6:9], k[:, 9] * (z - 2007.2))[:, 2]) * k[:, 10] for z in later])
        back = [later[np.argmax(v < 0.107)] if (v < 0.107).any() else 2100 for v in cz.T]
        res["after_using_the_depths"]["share_of_samples_with_eclipses_over_10_percent_before_2036"] = round(float(np.mean(np.array(back) < 2036)), 3)
    out["trial_periods"][str(p0)] = res
best = out["trial_periods"][str(CANDIDATES[0])]["mean_likelihood_of_depth_history"]
out["depth_history_prefers_158.9_d_over"] = {str(p): float("%.1g" % (best / out["trial_periods"][str(p)]["mean_likelihood_of_depth_history"]))
                                             for p in CANDIDATES[1:]}
json.dump(out, open(HERE / "third_star.json", "w"), indent=1)

import eclipse_model as M  # noqa: E402
with open(HERE / "third_star_curve.csv", "w", newline="") as f:
    w = csv.writer(f, lineterminator="\n")
    w.writerow(["year", "light_lost_percent", "low_95", "high_95"])
    for z, (lo, mid, hi) in zip(years, curve):
        w.writerow([z, *("%.2f" % M.loss(v) for v in (mid, hi, lo))])
print(json.dumps(out, indent=1))
