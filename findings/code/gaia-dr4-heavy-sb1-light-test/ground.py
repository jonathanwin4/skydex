"""Re-extract comparison spectra from public catalogs. See methods.md for URLs."""

from pathlib import Path
import pandas as pd
import numpy as np
from astropy.io import fits
from scipy.spatial import cKDTree
from standalone import BASE


def rave():
    z = pd.read_csv("rave.tsv", sep="\t", comment="#", dtype=str, skip_blank_lines=True)
    z = z.iloc[2:].reset_index(drop=True)
    z = z.rename(
        columns={
            "RAJ2000": "rao",
            "DEJ2000": "deco",
            "ObsID": "id",
            "HRV": "rv",
            "e_HRV": "erv",
            "S/N": "snr",
            "P": "specflag",
        }
    )
    z.id = z.id.str.strip()
    z["epoch"] = 2000.0
    for i in ["rao", "deco", "snr", "rv", "erv", "R"]:
        z[i] = pd.to_numeric(z[i], errors="coerce")
    z["mjd"] = (
        pd.to_datetime(z["Obs.date"] + " " + z["Obs.st"], errors="coerce")
        - pd.Timestamp("1858-11-17")
    ).dt.total_seconds() / 86400 + 0.02
    z["instr"] = "RAVE"
    return z.dropna(subset=["rao", "deco"])


def galah():
    with fits.open("galah.fits") as f:
        s = f[1].data
        z = pd.DataFrame(
            {
                k: s[i].astype(float)
                for k, i in {
                    "rao": "ra",
                    "deco": "dec",
                    "snr": "snr_px_ccd2",
                    "rv": "rv_comp_1",
                    "erv": "e_rv_comp_1",
                    "ncomp": "rv_comp_nr",
                    "rv2": "rv_comp_2",
                    "specflag": "flag_sp",
                    "mjd": "mjd",
                    "logg": "logg",
                    "teff": "teff",
                    "fe_h": "fe_h",
                }.items()
            }
        )
        z["id"] = s["sobject_id"].astype(str)
        z["gaia3"] = s["gaiadr3_source_id"].astype(str)
        z["epoch"] = 2016.0
        z["instr"] = "GALAH"
    return z.dropna(subset=["rao", "deco"])


def xyz(ra, dec):
    a, b = np.deg2rad(ra), np.deg2rad(dec)
    return np.c_[np.cos(a) * np.cos(b), np.sin(a) * np.cos(b), np.sin(b)]


def xmatch(g, z, shift=0):
    epoch = z.epoch.iloc[0]
    raf = g.ra_gaia + (
        shift + (epoch - 2017.5) * g.pmra_gaia.fillna(0) / 1000.0
    ) / 3600 / np.cos(np.deg2rad(g.dec_gaia))
    def_ = g.dec_gaia + (epoch - 2017.5) * g.pmdec_gaia.fillna(0) / 3600000
    d, j = cKDTree(xyz(raf, def_)).query(xyz(z.rao, z.deco))
    d *= 206265
    good = d < 2.0
    o = pd.concat(
        [g.iloc[j[good]].reset_index(drop=True), z.loc[good].reset_index(drop=True)],
        axis=1,
    )
    o["sep"] = d[good]
    return o


def accepted(z):
    take = z.query("sep<1 and snr>=15 and erv>0 and erv<=10 and mjd>0 and rv==rv")
    if z.instr.iloc[0] == "RAVE":
        return take.query("R>=10")
    return take.query("ncomp==1")


g = pd.read_csv(BASE / "orbits.csv").query('sample=="high"')
passes = []
for read in (rave, galah):
    z = read()
    raw = xmatch(g, z)
    off = xmatch(g, z, 30.0)
    print(
        read.__name__,
        len(z),
        "rows, within two arcsec",
        len(raw),
        "offset +30 arcsec",
        len(off),
    )
    passes.append(accepted(raw))
t = pd.concat(passes, ignore_index=True)
expect = pd.read_csv(BASE / "external.csv", dtype={"id": str})
assert set(t.id) == set(expect.id)
assert dict(zip(t.id, t.source_id)) == dict(zip(expect.id, expect.source_id))
assert np.allclose(t.sort_values("id").rv, expect.sort_values("id").rv)
print("Ground comparisons verified.")
