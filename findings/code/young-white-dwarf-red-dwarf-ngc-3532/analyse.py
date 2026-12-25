#!/usr/bin/env python3
"""Gaia DR4 5338666510964837248 in NGC 3532: every number quoted in the entry.

1. Orbit of the red dwarf's light from the Gaia DR4 epoch positions, and how well it fixes the orbit size.
2. The star's u, g, r, i light against its cluster siblings, split into a red dwarf and a white dwarf.
3. White dwarf mass from its light alone, from the orbit alone, and from both; cooling age and birth mass.
Run: python3 analyse.py        (under a minute on 4 cores)
"""
import json
import pathlib
from multiprocessing import Pool

import numpy as np
import pandas as pd
from scipy.interpolate import RegularGridInterpolator
from scipy.optimize import least_squares

HERE = pathlib.Path(__file__).resolve().parent
STAR = "5338666510964837248"
T0 = 2457936.875                              # J2017.5
PLX, EPLX = 2.059, 0.02                       # mas, NGC 3532 in Gaia DR4 (CCATS members), uncorrected zero point
MU, EMU = 8.377, 0.03                         # distance modulus, 473.6 pc (CCATS)
AV = 0.09
M1, EM1 = 0.39, 0.03                          # red dwarf, from its 2MASS Ks at the cluster distance
VEGA_TO_AB = dict(u=0.96, g=-0.12, r=0.13, i=0.37)      # VPHAS+ DR2
EXT = dict(u=1.57, g=1.20, r=0.86, i=0.65, G=0.80)      # A_band / A_V
rng = np.random.default_rng(1)

pos = pd.read_csv(HERE / "gaia_positions.csv").values
phot = pd.read_csv(HERE / "cluster_photometry.csv", dtype={"source_id": str})
star = phot[phot.source_id == STAR].iloc[0]
sib = phot[phot.source_id != STAR]


# ---------------------------------------------------------------- orbit
def unit_orbit(t, psi, p, e, tp, w, i, node):
    mean = 2 * np.pi * ((t - tp) / p % 1)
    big_e = mean + e * np.sin(mean)
    for _ in range(40):
        big_e -= (big_e - e * np.sin(big_e) - mean) / (1 - e * np.cos(big_e))
    x, y = np.cos(big_e) - e, np.sqrt(1 - e * e) * np.sin(big_e)
    cw, sw, cn, sn, ci = np.cos(w), np.sin(w), np.cos(node), np.sin(node), np.cos(i)
    north = (cw * cn - sw * sn * ci) * x + (-sw * cn - cw * sn * ci) * y
    east = (cw * sn + sw * cn * ci) * x + (-sw * sn + cw * cn * ci) * y
    return east * np.sin(psi) + north * np.cos(psi)


def fit(start, size=None, ecc=None):
    """Least squares on the epoch positions. size fixes the orbit size (mas), ecc fixes the eccentricity."""
    yr, s, c = (pos[:, 0] - T0) / 365.25, np.sin(pos[:, 1]), np.cos(pos[:, 1])
    base, er = np.c_[s, c, s * yr, c * yr, pos[:, 2]], pos[:, 4]

    def model(q):
        p, h, k, phase, i, node = q
        e = min(h * h + k * k, 0.85) if ecc is None else ecc
        o = unit_orbit(pos[:, 0], pos[:, 1], p, e, T0 + phase * 300, np.arctan2(k, h), i, node)
        y, m = pos[:, 3].copy(), base
        if size is None:
            m = np.c_[base, o]
        else:
            y = y - size * o
        m, y = m / er[:, None], y / er
        prior = np.zeros(m.shape[1])
        prior[4] = 1 / EPLX
        m, y = np.vstack([m, prior]), np.r_[y, PLX / EPLX]
        lin, *_ = np.linalg.lstsq(m, y, rcond=None)
        return y - m @ lin, lin

    r = least_squares(lambda q: model(q)[0], start, x_scale=[1, 0.1, 0.1, 0.05, 0.1, 0.1], max_nfev=200)
    res, lin = model(r.x)
    return float(res @ res), r.x, lin


def best(args):
    size, ecc = args
    out = []
    for phase in np.arange(6) / 6:
        for w in np.arange(4) * np.pi / 2:
            for node in (0.5, 2.0):
                try:
                    out.append(fit([300, 0.7 * np.cos(w), 0.7 * np.sin(w), phase, 2.3, node], size, ecc))
                except (np.linalg.LinAlgError, ValueError):
                    pass
    return min(out, key=lambda z: z[0])


# ---------------------------------------------------------------- light
mod = pd.read_csv(HERE / "white_dwarf_models.csv")
masses, temps = np.sort(mod.mass.unique()), np.arange(9000, 55000, 250.0)
cols = ["u", "g", "r", "i", "G", "age_yr"]
grid = np.array([[np.interp(temps, d.teff, np.log10(d[c]) if c == "age_yr" else d[c]) for c in cols]
                 for _, d in ((m, mod[mod.mass == m].sort_values("teff")) for m in masses)])
wd = RegularGridInterpolator((masses, temps), np.moveaxis(grid, 1, 2), bounds_error=False, fill_value=np.nan)

near = sib[sib.i.between(16.4, 17.9)]
ridge = {}
for b, col in (("u", "u"), ("g", "g"), ("r", "r_blue_epoch"), ("G", "phot_g_mean_mag")):
    x, y = near.i.values - 17.2, (near[col] - near.i).values
    keep = np.isfinite(y)
    for _ in range(8):
        poly = np.polyfit(x[keep], y[keep], 2)
        r = y - np.polyval(poly, x)
        scatter = 1.48 * np.nanmedian(abs(r[keep] - np.nanmedian(r[keep])))
        keep = np.isfinite(y) & (abs(r) < 2.5 * max(scatter, 0.02))
    ridge[b] = (poly, scatter, int(np.isfinite(y).sum()), r)
# 0.10 in u: five lone white dwarfs of the cluster with spectra show VPHAS+ u is only good to about 0.1 mag
seen = dict(u=(star.u, 0.10), g=(star.g, 0.035), r=(star.r_blue_epoch, 0.035), i=(star.i, 0.03))


def split(v):
    """Red dwarf and white dwarf magnitudes, and the white dwarf's share of the Gaia G light."""
    m, t, i0, mu, du, dg, dr = v
    w = wd((m, t))
    wm = {b: w[j] - VEGA_TO_AB[b] + mu + EXT[b] * AV for j, b in enumerate("ugri")}
    offs = dict(u=du, g=dg, r=dr)
    rd = {b: i0 + np.polyval(ridge[b][0], i0 - 17.2) + ridge[b][1] * offs[b] for b in "ugr"}
    rd["i"] = i0
    share = 10 ** (-0.4 * (w[4] + mu + EXT["G"] * AV - star.phot_g_mean_mag))
    return wm, rd, share


def loglike(v, use_light=True, orbit=None):
    m, t, i0, mu, du, dg, dr, m1 = v
    if not (0.5 <= m <= 1.3 and 9000 <= t <= 54000 and 0.2 < m1 < 0.6):
        return -np.inf
    wm, rd, share = split(v[:7])
    out = -0.5 * (((mu - MU) / EMU) ** 2 + du ** 2 + dg ** 2 + dr ** 2 + ((m1 - M1) / EM1) ** 2)
    for b, (val, err) in seen.items():
        out -= 0.5 * ((val + 2.5 * np.log10(10 ** (-0.4 * wm[b]) + 10 ** (-0.4 * rd[b]))) / err) ** 2
    if orbit is not None:
        sizes, logl, period = orbit
        a = ((m1 + m) * (period / 365.25) ** 2) ** (1 / 3)
        size = a * (m / (m1 + m) - share) * 1000 / 10 ** (mu / 5 + 1)
        out += np.interp(size, sizes, logl, left=-50, right=-50)
    return out


def sample(orbit, steps=1500, walkers=24):
    n = walkers
    x = np.c_[rng.uniform(.8, 1.1, n), rng.uniform(15000, 22000, n), rng.normal(17.16, .02, n), rng.normal(MU, .02, n),
              rng.normal(0, .3, (n, 3)), rng.normal(M1, .02, n)]
    lp, keep = np.array([loglike(v, orbit=orbit) for v in x]), []
    for k in range(steps):
        for half in (0, 1):
            a, b = np.arange(half, n, 2), np.arange(1 - half, n, 2)
            z = (rng.random(len(a)) + 1) ** 2 / 2
            y = x[rng.choice(b, len(a))]
            y = y + z[:, None] * (x[a] - y)
            for j, idx in enumerate(a):
                new = loglike(y[j], orbit=orbit)
                if np.log(rng.random()) < 7 * np.log(z[j]) + new - lp[idx]:
                    x[idx], lp[idx] = y[j], new
        if k > steps // 3:
            keep.append(x.copy())
    return np.concatenate(keep)


def summary(v):
    q = np.percentile(v, [2.5, 15.87, 50, 84.13, 97.5])
    return dict(median=q[2], minus=q[2] - q[1], plus=q[3] - q[2], low95=q[0], high95=q[4])


def birth_mass(lifetime_myr):
    """Mass at the end of the giant phase for a given lifetime, MIST isochrones (solar metallicity)."""
    return float(np.interp(np.log10(lifetime_myr), LIFE[0], LIFE[1]))


LIFE = np.array(json.loads((HERE / "mist_lifetimes.json").read_text()))


def main():
    sizes = np.round(np.arange(0.8, 2.41, 0.1), 2)
    jobs = [(None, None), (None, 0.0)] + [(s, None) for s in sizes] + [(None, e) for e in (.1, .2, .3, .4, .5, .6, .7, .8)]
    with Pool() as pool:
        res = pool.map(best, jobs, chunksize=1)
        free, circle = res[0], res[1]
        prof = np.array([r[0] for r in res[2:2 + len(sizes)]])
        logl = -0.5 * (prof - min(prof.min(), free[0]))
        orbit = (sizes, logl, free[1][0])
        light, both = pool.map(sample, [None, orbit])
    dense = np.linspace(.8, 2.4, 1601)
    w = np.exp(np.interp(dense, sizes, logl))
    cdf = np.cumsum(w) / w.sum()
    a0 = [float(np.interp(c, cdf, dense)) for c in (.1587, .5, .8413)]
    # orbit alone: mass that gives each orbit size, with the white dwarf's share of the light from the fit
    share = np.array([split(v[:7])[2] for v in light[::10]])
    pick = np.interp(rng.random(4000), cdf, dense)
    m1 = rng.normal(M1, EM1, 4000)
    sh = rng.choice(share, 4000)
    trial = np.linspace(.2, 3, 561)
    alone = []
    for s, m, b in zip(pick, m1, sh):
        size = ((m + trial) * (free[1][0] / 365.25) ** 2) ** (1 / 3) * (trial / (m + trial) - b) * 1000 / 10 ** (MU / 5 + 1)
        alone.append(np.interp(s, size, trial))
    out = {}
    out["orbit"] = dict(positions=len(pos), period_d=free[1][0], eccentricity=float(min(free[1][1] ** 2 + free[1][2] ** 2, .85)),
                        inclination_deg=float(np.degrees(free[1][4]) % 360), light_orbit_mas=dict(low=a0[0], median=a0[1], high=a0[2]),
                        chi2=free[0], chi2_circular=circle[0],
                        chi2_by_eccentricity={str(j[1]): r[0] for j, r in zip(jobs, res) if j[1] is not None})
    u_off = ridge["u"][3]
    mine = star.u - star.i - np.polyval(ridge["u"][0], star.i - 17.2)
    fin = u_off[np.isfinite(u_off)]
    out["ultraviolet"] = dict(u_excess_mag=-mine, factor=10 ** (-.4 * mine), siblings_with_u=len(fin), sibling_scatter_mag=ridge["u"][1],
                              siblings_brighter_by_half_mag=int((fin < -0.5).sum()), siblings_brighter_by_one_mag=int((fin < -1.0).sum()))
    for name, chain in (("light_only", light), ("light_and_orbit", both)):
        age = 10 ** wd(chain[:, :2])[:, 5] / 1e6
        out[name] = dict(mass=summary(chain[:, 0]), teff=summary(chain[:, 1]), cooling_age_myr=summary(age),
                         share_of_g_light=summary(np.array([split(v[:7])[2] for v in chain[::10]])))
    out["orbit_only_mass"] = summary(np.array(alone))
    m, age = both[:, 0], 10 ** wd(both[:, :2])[:, 5] / 1e6
    out["separation_au"] = summary(((both[:, 7] + m) * (free[1][0] / 365.25) ** 2) ** (1 / 3))
    med = out["light_and_orbit"]["cooling_age_myr"]
    out["birth"] = {str(c): dict(lifetime_myr=c - med["median"], birth_mass=birth_mass(max(c - med["median"], 30)))
                    for c in (350, 385, 430)}
    m2, a_rsun, budget = out["light_and_orbit"]["mass"]["median"], out["separation_au"]["median"] * 215.03, {}
    for radius in (600, 900, 1200):                    # giant of 4.7 Msun, in Rsun
        q = 4.7 / M1
        lobe = 0.49 * q ** (2 / 3) / (0.6 * q ** (2 / 3) + np.log(1 + q ** (1 / 3)))
        gain = m2 * M1 / (2 * a_rsun) - 4.7 * M1 * lobe / (2 * radius)
        budget[str(radius)] = 4.7 * (4.7 - m2) / radius / gain if gain > 0 else None
    out["alpha_lambda_needed"] = budget
    out["birth_mass_from_final_mass"] = float((out["light_and_orbit"]["mass"]["median"] - .471) / .107)
    (HERE / "results.json").write_text(json.dumps(out, indent=1, default=float))
    print(json.dumps(out, indent=1, default=float))


if __name__ == "__main__":
    main()
