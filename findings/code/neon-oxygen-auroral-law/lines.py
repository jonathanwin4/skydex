"""Reads the line tables and turns them into the ratios used by the law."""

from pathlib import Path

import numpy as np
import pandas as pd

HERE = Path(__file__).resolve().parent
WAVE = dict(o2=3728.0, ne3=3870.0, hg=4341.7, o43=4364.4, hb=4862.7, o50=5008.2, ha=6564.6)


def ccm(w):
    """Cardelli, Clayton & Mathis (1989) optical extinction, Rv = 3.1, per unit E(B-V)."""
    y = 1e4 / w - 1.82
    a = np.polyval([0.32999, -0.77530, 0.01979, 0.72085, -0.02427, -0.50447, 0.17699, 1.0], y)
    b = np.polyval([-2.09002, 5.30260, -0.62251, -5.38434, 1.07233, 2.28305, 1.41338, 0.0], y)
    return 3.1 * a + b


K = {k: ccm(w) for k, w in WAVE.items()}


def read(which):
    files = {"sdss": ["lines_sdss.csv"], "desi": [f"lines_desi_{i}.csv" for i in (1, 2, 3, 4)], "jwst": ["lines_jwst.csv"]}[which]
    d = pd.concat([pd.read_csv(HERE / f, dtype={"id": str}) for f in files], ignore_index=True)
    if "o2" not in d:
        d["o2"], d["eo2"] = d.o26 + d.o29, np.hypot(d.eo26, d.eo29)
    return d


def ratios(d, dust=True):
    """R2 = 3727/Hb, R3 = 5007/Hb, Ne = 3869/Hb, Y = 10 x 4363/3869, eY = its catalogue error. Fluxes are on the scale Hb = 100."""
    ha = (d.ha > 5 * d.eha) & (d.eha > 0)
    hg = (d.hg > 5 * d.ehg) & (d.ehg > 0)
    from_ha = 2.5 / (K["hb"] - K["ha"]) * np.log10((d.ha / 100).where(ha) / 2.80)
    from_hg = 2.5 / (K["hg"] - K["hb"]) * np.log10(0.468 / (d.hg / 100).where(hg))
    ebv = from_ha.where(ha, from_hg.where(hg, 0.0)).clip(lower=0) * dust

    def fix(k, ref="hb"):
        return 10 ** (0.4 * (K[k] - K[ref]) * ebv)

    r = pd.DataFrame({"R2": d.o2 / 100 * fix("o2"), "R3": d.o50 / 100 * fix("o50"), "Ne": d.ne3 / 100 * fix("ne3")})
    r["Y"] = 10 * d.o43 / d.ne3 * fix("o43", "ne3")
    r["eY"] = np.hypot(10 * d.eo43 / d.ne3 * fix("o43", "ne3"), r.Y.clip(lower=0.5) * d.ene3 / d.ne3)
    r["N2"] = np.where(d.ha > 0, d.n2 / d.ha.where(d.ha > 0), np.nan)
    r["EW"], r["z"], r["group"], r["ebv"] = d.EW_Hb, d.z, d.group, ebv
    return r


def sigma(r, scale=1.4):
    """Catalogue errors times 1.4, plus 10% of a rough model for real scatter. The same for every formula."""
    return np.hypot(scale * r.eY, 0.1 * (0.14 * r.R3 + 1.34 / r.R2))


def loss(y, model, s):
    return 2 * (np.sqrt(1 + ((y - model) / s) ** 2) - 1)
