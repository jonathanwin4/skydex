"""Applies the cuts of the plan and writes lines_sdss.csv, lines_desi_*.csv and lines_jwst.csv. No cut uses the 4363 line.
Usage: python3 select_galaxies.py DATA_DIR OUT_DIR. DATA_DIR holds sdss_0..3.csv (get_sdss.py), desi/hp*.csv (get_desi.py) and
dja.csv.gz (DAWN JWST Archive NIRSpec table v4.4, https://s3.amazonaws.com/msaexp-nirspec/extractions/dja_msaexp_emission_lines_v4.4.csv.gz)."""

import sys
import warnings
from pathlib import Path

import numpy as np
import pandas as pd
from scipy.spatial import cKDTree

from lines import K

warnings.filterwarnings("ignore")
DATA, OUT = Path(sys.argv[1]), Path(sys.argv[2])
LINES = ("ne3", "hg", "o43", "o49", "o50", "ha", "n2")


def dust(d, ebv):
    return {k: 10 ** (0.4 * (K[k] - K["hb"]) * ebv) for k in K}


def common(d):
    """Ratios after dust correction from Ha/Hb = 2.80, and the cuts shared by SDSS and DESI."""
    d = d.copy()
    d["o2"], d["eo2"] = d.o26 + d.o29, np.hypot(d.eo26, d.eo29)
    ebv = np.clip(2.5 / (K["hb"] - K["ha"]) * np.log10(np.maximum(d.ha / d.hb, 1e-3) / 2.80), 0, None)
    f = dust(d, ebv)
    d["R2"], d["R3"], d["EW"] = d.o2 / d.hb * f["o2"], d.o50 / d.hb * f["o50"], -d.ewhb
    keep = (
        (d.o2 > 5 * d.eo2)
        & (d.eo43 > 0)
        & (d.ene3 > 0)
        & (d.ha > 10 * d.eha)
        & (ebv < 0.8)
        & (d.R3 > 3)
        & (d.R3 < 12)
        & (d.R2 < 8)
        & (d.EW > 40)
        & (d.ne3 > 10 * d.ene3)
    )
    return d, keep


def sphere(d):
    r, t = np.radians(d.ra.values), np.radians(d.dec.values)
    return np.c_[np.cos(t) * np.cos(r), np.cos(t) * np.sin(r), np.sin(t)]


def far_from(d, other, arcsec=3.0):
    sep = cKDTree(sphere(other)).query(sphere(d))[0]
    return d[sep > np.radians(arcsec / 3600)].reset_index(drop=True)


def table(d, name, group, ident):
    o = pd.DataFrame({"set": name, "id": d[ident], "group": group, "z": d.z.round(4), "EW_Hb": d.EW.round(1)})
    for c in (("o26", "o29") if "o26" in d else ("o2",)) + LINES:
        for e in ("", "e"):
            o[e + c] = (d[e + c] * 100 / d.hb).map("{:.4g}".format)
    o["ehb"] = (d.ehb * 100 / d.hb).map("{:.4g}".format)
    return o


# SDSS DR8, MPA/JHU lines
def sdss(parts):
    d, keep = common(pd.concat([pd.read_csv(DATA / f"sdss_{i}.csv", comment="#") for i in parts], ignore_index=True))
    return d[keep & (d.z > 0.026) & d.bpt.isin([1, 2])].reset_index(drop=True)


train = sdss((0, 1))
h1 = far_from(sdss((2, 3)), train)
pd.concat([table(train, "train", train.plate, "id"), table(h1, "H1", h1.plate, "id")]).to_csv(OUT / "lines_sdss.csv", index=False)

# DESI DR1, FastSpecFit v4.0
q = pd.concat([pd.read_csv(f) for f in sorted((DATA / "desi").glob("hp*.csv"))], ignore_index=True).drop_duplicates("tid")
names = dict(
    o26="OII_3726",
    o29="OII_3729",
    ne3="NEIII_3869",
    hg="HGAMMA",
    o43="OIII_4363",
    hb="HBETA",
    o49="OIII_4959",
    o50="OIII_5007",
    ha="HALPHA",
    n2="NII_6584",
)
d = pd.DataFrame({k: q[v + "_FLUX"] for k, v in names.items()})
for k, v in names.items():
    d["e" + k] = 1 / np.sqrt(q[v + "_FLUX_IVAR"].where(q[v + "_FLUX_IVAR"] > 0))
d["ewhb"], d["z"], d["ra"], d["dec"], d["id"] = -q.HBETA_EW, q.z, q.ra, q.dec, q.tid
d, keep = common(d)
x, y = np.log10(d.n2.clip(1e-9) / d.ha), np.log10(d.R3)
agn = (d.n2 > 3 * d.en2) & ((x >= 0.05) | (y > 0.61 / (x - 0.05) + 1.3))
broad = q.HALPHA_BROAD_FLUX * np.sqrt(q.HALPHA_BROAD_FLUX_IVAR) > 5
h2 = far_from(d[keep & (d.z > 0.01) & (d.z < 0.49) & ~agn & ~broad.values].reset_index(drop=True), train)
cell = np.floor(h2.dec).astype(int) * 1000 + np.floor(h2.ra * np.cos(np.radians(h2.dec))).astype(int)
t = table(h2, "H2", cell, "id")
for i, k in enumerate(np.array_split(np.arange(len(t)), 4)):
    t.iloc[k].to_csv(OUT / f"lines_desi_{i + 1}.csv", index=False)

# JWST NIRSpec gratings, DAWN JWST Archive v4.4
names = dict(oii="o2", neiii_3867="ne3", hg="hg", oiii_4363="o43", hb="hb", oiii_4959="o49", oiii_5007="o50", ha="ha", nii_6584="n2")
cols = ["srcid", "ra", "dec", "grating", "filter", "root", "grade", "z_best", "comment"] + [f"line_{k}{e}" for k in names for e in ("", "_err")]
d = pd.read_csv(DATA / "dja.csv.gz", usecols=cols, low_memory=False)
d = d.rename(columns={f"line_{k}{e}": p + v for k, v in names.items() for e, p in (("", ""), ("_err", "e"))})
ha, hg = (d.ha > 5 * d.eha) & (d.eha > 0), (d.hg > 5 * d.ehg) & (d.ehg > 0)
e1 = 2.5 / (K["hb"] - K["ha"]) * np.log10((d.ha / d.hb).where(ha) / 2.80)
e2 = 2.5 / (K["hg"] - K["hb"]) * np.log10(0.468 / (d.hg / d.hb).where(hg))
ebv = np.clip(e1.where(ha, e2.where(hg, 0.0)), 0, None)
f = dust(d, ebv)
d["R2"], d["R3"] = d.o2 / d.hb * f["o2"], d.o50 / d.hb * f["o50"]
keep = (
    ~d.grating.astype(str).str.contains("PRISM")
    & (d.z_best > 0.5)
    & (d.grade == 3)
    & (d[["eo2", "ene3", "eo43", "ehb", "eo50"]] > 0).all(axis=1)
    & (d.hb > 8 * d.ehb)
    & (d.o2 > 5 * d.eo2)
    & (d.R3 > 3)
    & (d.R3 < 12)
    & (d.R2 < 8)
    & (ebv < 0.8)
    & (0.075 * d.o50 > 5 * d.ene3)
    & (d.ne3 > 0)
    & ~d.comment.astype(str).str.contains("broad|agn|lrd", case=False)
)
d = d[keep].copy()
d["quality"] = d.hb / d.ehb
d = d.sort_values("quality", ascending=False)
used, first = np.zeros(len(d), bool), []
for i, near in enumerate(cKDTree(sphere(d)).query_ball_point(sphere(d), np.radians(0.3 / 3600))):
    if not used[i]:
        first.append(i)
        used[near] = True
d = d.iloc[first].reset_index(drop=True)
d["z"], d["EW"] = d.z_best, np.nan
d["id"] = d.root + "_" + d.grating.str.lower() + "-" + d["filter"].str.lower() + "_" + d.srcid.astype(str)
table(d, "H3", np.arange(len(d)), "id").to_csv(OUT / "lines_jwst.csv", index=False)
print(len(train), len(h1), len(h2), len(d))
