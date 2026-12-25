#!/usr/bin/env python3
"""Refit of TIC 460795140 (Gaia DR4 5251776887343821696) from the two files next to this script, and the counts of the catalogue.
The outer orbit is fixed to Gaia DR4; the fit has three free numbers: a zero point, a period correction and the amplitude A."""
import csv
import json
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
LEAD = '5251776887343821696'
rows = list(csv.DictReader(open(HERE / 'triples_catalog.csv')))
r = next(x for x in rows if x['gaia_dr4_source_id'] == LEAD)
P, e, w, T, a = (float(r[k]) for k in ('P_out_d', 'e_out', 'omega_out_deg', 't_periastron_bjd', 'predicted_ltte_min'))


def delay(t):
    """Light-travel delay (min) of the Gaia primary's orbit; t in BJD - 2457000."""
    M = 2 * np.pi * (np.asarray(t) + 2457000 - T) / P
    E = M.copy()
    for _ in range(60):
        E -= (E - e * np.sin(E) - M) / (1 - e * np.cos(E))
    nu = 2 * np.arctan2(np.sqrt(1 + e) * np.sin(E / 2), np.sqrt(1 - e) * np.cos(E / 2))
    return a * (1 - e**2) / (1 + e * np.cos(nu)) * np.sin(nu + np.radians(w))


d = np.array([[float(x[k]) for k in ('t', 'dt', 'err', 't0', 't1')] for x in csv.DictReader(open(HERE / 'lead_times.csv'))])
t, y, s = d[:, 0], d[:, 1] * 1440, d[:, 2] * 1440
z = np.array([delay(np.linspace(a0, a1, 9)).mean() for a0, a1 in d[:, 3:]])     # each time averages one chunk of a TESS sector


def fit(*cols):
    X = np.column_stack([np.ones_like(t), t - t.mean(), *cols]) / s[:, None]
    p, *_ = np.linalg.lstsq(X, y / s, rcond=None)
    return p, float(np.sum((y / s - X @ p)**2)), np.sqrt(np.linalg.inv(X.T @ X)[-1, -1])


(_, lin, _), (p, chi2, sA) = fit(), fit(z)
sA *= max(1, np.sqrt(chi2 / (len(t) - 3)))
print(f'constant period: chi2 = {lin:.0f}; Gaia orbit: chi2 = {chi2:.1f}, {len(t) - 3} dof; A = {p[2]:.3f} +- {sA:.3f} (catalogue: {r["A"]} +- {r["sigma_A"]})')
assert abs(p[2] - float(r['A'])) < 0.01 and abs(chi2 - float(r['chi2_ltte'])) < 1
ab = [x for x in rows if x['grade'] in 'AB']
val = [x for x in ab if x['validated'] == 'True']
new = [x for x in ab if x['first_report'] == 'True']
print(f'{len(ab)} systems of grade A or B, {len(val)} validated; no earlier report found for {len(new)}, {sum(x["validated"] == "True" for x in new)} of them validated')

oc = y - p[0] - p[1] * (t - t.mean())
g = np.arange(np.floor(t.min() / 20) * 20 - 20, t.max() + 40, 20.)
json.dump({'measured': [[round(float(i), 1), round(float(j), 2), round(float(k), 2)] for i, j, k in sorted(zip(t, oc, s))],
           'gaia_orbit': [[float(i), round(float(j), 2)] for i, j in zip(g, p[2] * delay(g))]}, open(HERE / 'plot_points.json', 'w'))
