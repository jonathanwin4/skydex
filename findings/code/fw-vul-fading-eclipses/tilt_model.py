#!/usr/bin/env python3
"""How far would the orbit have to tip? Two round, limb-darkened stars on a circular orbit (needs numpy and scipy, half a minute).

  python3 findings/code/fw-vul-fading-eclipses/tilt_model.py

Star sizes, the brightness ratio and one tilt per TESS sector are fitted to TESS. The same two stars, in blue light and with
10% of added light from the neighbour, are then compared with the plates at every tilt. The size ratio of the two stars is
not known, so four values are tried. This is an estimate, not a full solution."""
import csv
from pathlib import Path

import numpy as np
from scipy.optimize import least_squares

HERE, P = Path(__file__).resolve().parent, 4.526148
RING = (np.arange(60) + 0.5) / 60


def lost(z, rs, ro, u):
    """Part of the light of a star of radius rs hidden by a disc of radius ro at distance z."""
    z = np.maximum(np.atleast_1d(z), 1e-6)[:, None]
    bright = (1 - u * (1 - np.sqrt(1 - RING ** 2))) * RING
    c = (z ** 2 + (RING * rs) ** 2 - ro ** 2) / (2 * z * RING * rs)
    return (np.arccos(np.clip(c, -1, 1)) / np.pi * bright).sum(1) / bright.sum()


def loss(h, r1, r2, tilt, j, u, main):
    a = 2 * np.pi * np.asarray(h, float) / 24 / P
    z = np.sqrt(np.sin(a) ** 2 + (np.cos(np.radians(tilt)) * np.cos(a)) ** 2)
    l1, l2 = r1 ** 2, j * r2 ** 2
    return (lost(z, r1, r2, u) * l1 if main else lost(z, r2, r1, u) * l2) / (l1 + l2)


rows = list(csv.DictReader(open(HERE / "tess_light_curves.csv")))
sets = []
for k, sector in enumerate(("14", "41", "54")):
    for ecl in ("main", "second"):
        bins = {}
        for n in {r["eclipse_number"] for r in rows if r["sector"] == sector and r["eclipse"] == ecl}:
            q = np.array([(float(r["hours_from_mid_eclipse"]), float(r["fw_vul"])) for r in rows if r["sector"] == sector and r["eclipse"] == ecl and r["eclipse_number"] == n])
            side = abs(q[:, 0]) > 3.4
            if (q[side, 0] < 0).sum() < 4 or (q[side, 0] > 0).sum() < 4 or (abs(q[:, 0]) < 1.5).sum() < 4:
                continue
            y = 1 - q[:, 1] / np.polyval(np.polyfit(q[side, 0], q[side, 1], 1), q[:, 0])
            for h, v in zip(q[:, 0], y):
                if abs(h) < 6:
                    bins.setdefault(round(h * 4), []).append((h, v))
        b = np.array([(np.mean([x[0] for x in v]), np.median([x[1] for x in v])) for v in bins.values() if len(v) > 1])
        sets.append((k, ecl == "main", b[:, 0], b[:, 1], np.linspace(-0.25, 0.25, 5) if sector == "14" else [0]))

plates = list(csv.DictReader(open(HERE / "eclipse_points.csv")))
print("size ratio | tilt in TESS 2019, 2021, 2022 | shallower at a fixed tilt instead: misfit larger by | tilt on plates: Hamburg 1948-65, Harvard 1930-39, 1970-91")
for ratio in (0.75, 0.9, 1.0, 1.3):
    def model(total, j, tilts, scale):
        r1, r2 = total / (1 + ratio), total * ratio / (1 + ratio)
        return np.concatenate([(y - scale[k] * np.mean([loss(h + e, r1, r2, tilts[k], j, 0.4, m) for e in ex], 0)) / 0.0012 for k, m, h, y, ex in sets])
    a = least_squares(lambda p: model(p[0], p[1], p[2:5], (1, 1, 1)), [0.196, 0.65, 82.7, 82.4, 82.4])
    b = least_squares(lambda p: model(p[0], p[1], [p[2]] * 3, (1, p[3], p[4])), [0.196, 0.65, 82.5, 0.9, 0.9])
    total, j = a.x[0], a.x[1] ** 1.75                  # brightness ratio carried from red to blue light (about 7,000 against 8,200 K)
    r1, r2, out = total / (1 + ratio), total * ratio / (1 + ratio), []
    for survey, lo, hi in (("APPLAUSE plates", 1948, 1966), ("Harvard plates", 1930, 1940), ("Harvard plates", 1970, 1992)):
        q = [(p["eclipse"] == "main", float(p["hours_from_mid_eclipse"]), float(p["dimming_mag"])) for p in plates if p["survey"] == survey and lo <= float(p["year"]) < hi]
        m, h, y = (np.array(v) for v in zip(*q))
        y = y - np.median(y[abs(h) > 3.4])
        sd = 1.48 * np.median(abs(y[abs(h) > 3.4]))
        grid = np.arange(80, 90.01, 0.25)
        chi = np.array([(9 * np.log1p(((y + 2.5 * np.log10(1 - np.where(m, loss(h, r1, r2, i, j, 0.6, True), loss(h, r1, r2, i, j, 0.6, False)) / 1.1)) / sd / 3) ** 2)).sum() for i in grid])
        ok = grid[chi < chi.min() + 4]
        out.append(f"{grid[chi.argmin()]:.1f} ({ok.min():.1f} to {ok.max():.1f}; today's tilt is worse by {np.interp(a.x[4], grid, chi) - chi.min():.0f})")
    now = loss([0], r1, r2, a.x[4], j, 0.6, True)[0] / loss([0], r1, r2, a.x[4], a.x[1], 0.4, True)[0]
    s2 = 2 * a.cost / (len(a.fun) - 5)
    print(f"{ratio:4.2f} | {a.x[2]:.2f} {a.x[3]:.2f} {a.x[4]:.2f} | {2 * (b.cost - a.cost) / s2:.0f} | " + "; ".join(out) + f" | same eclipse in blue / red light: {now:.2f}")
