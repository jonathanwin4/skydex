"""Puts DESI imaging colours on the SDSS scale with galaxies in both surveys. Uses photometry only, no emission line.

Usage: python3 colour_map.py RAW_DIR      writes desi_colour_map.json (S: DECam imaging, N: BASS and MzLS imaging)
The southern map was fitted to hp 0 3 5 7 8 9 10 11 and frozen before hp 1 2 4 6 were read; the northern map uses all."""

import json
import sys

import numpy as np
import pandas as pd
from select_galaxies import DESI_BANDS, HERE, SDSS_BANDS, colour, matches, shape

m = matches(sys.argv[1])
first = pd.concat([pd.read_csv(f"{sys.argv[1]}/desi_hp{h:02d}.csv", usecols=["tid"]) for h in (0, 3, 5, 7, 8, 9, 10, 11)]).tid
m["cd"] = colour(np.log10(m[["FLUX_G", "FLUX_R", "FLUX_Z"]].clip(lower=1e-9).values), DESI_BANDS, m.z)
m["cs"] = colour(-0.4 * m[["u", "g", "r", "i", "zz"]].values, SDSS_BANDS, m.z)
m = m[(abs(m.cd - m.cs) < 0.15) & (m.r < 18.5)]
out = {}
for side, k in (("S", m.tid.isin(first)), ("N", m.phs == "N")):
    t = m[k]
    x, y, w = shape(t.cd, t.z), t.cs.to_numpy(), np.ones(k.sum())
    for _ in range(11):  # robust least squares
        p = np.linalg.lstsq(x * w[:, None], y * w, rcond=None)[0]
        w = (1 + ((y - x @ p) / 0.02) ** 2) ** -0.5
    out[side] = p.round(6).tolist()
    print(side, len(t), "galaxies, scatter", round(1.4826 * np.median(abs(y - x @ p)), 4), out[side])
json.dump(out, open(sys.argv[2] if len(sys.argv) > 2 else f"{HERE}/desi_colour_map.json", "w"), indent=1)
