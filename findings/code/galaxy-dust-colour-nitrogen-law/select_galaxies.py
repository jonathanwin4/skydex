"""From the raw downloads to the galaxy tables: cuts, imaging colour and derived columns.

Usage: python3 select_galaxies.py RAW_DIR OUT_DIR
Writes train.csv, sdss_test.csv, desi_test.csv (hp 1 2 4 6, z < 0.2) and desi_first.csv (the other hp, z < 0.3)."""

import glob
import json
import os
import sys

import numpy as np
import pandas as pd

HERE = os.path.dirname(os.path.abspath(__file__))
SDSS_BANDS = [3551.0, 4686.0, 6166.0, 7480.0, 8932.0]  # u g r i z
DESI_BANDS = [4800.0, 6400.0, 9150.0]  # g r z
SCALE = {"eha": 2.473, "ehb": 1.882}  # MPA/JHU: true line errors are larger than listed by these factors
COLS = ["z", "c", "w_n2", "w_ha", "d", "e", "mass", "n2ha", "s2ha", "sigma"]


def colour(log_flux, bands, z):
    """log10 F_lambda(6563)/F_lambda(4861) in the rest frame: straight lines between bands in log-log, no templates."""
    lw, f = np.log10(bands), np.asarray(log_flux, float) - 2 * np.log10(bands)
    out = []
    for w in (6563.0, 4861.0):
        x = np.log10(w * (1 + np.asarray(z)))
        k = np.clip(np.searchsorted(lw, x) - 1, 0, len(lw) - 2)
        i = np.arange(len(x))
        out.append(f[i, k] + (f[i, k + 1] - f[i, k]) * (x - lw[k]) / (lw[k + 1] - lw[k]))
    return out[0] - out[1]


def read(pattern, **kw):
    return pd.concat([pd.read_csv(f, comment="#", **kw) for f in sorted(glob.glob(pattern))], ignore_index=True)


def common(t, ha, hb, n2, s2, eha, ehb, cont):
    t["d"] = np.log10(ha / hb)
    t["e"] = np.hypot(eha / ha, ehb / hb) / np.log(10)
    t["w_n2"], t["w_ha"] = n2 / cont, ha / cont
    t["n2ha"], t["s2ha"] = np.log10(n2 / ha), np.log10(s2 / ha)
    return t[t.c.between(-0.45, 0.35, inclusive="neither")]


def sdss(raw, sn=30, ew=6):
    from astropy.cosmology import FlatLambdaCDM

    t = read(f"{raw}/sdss_16_*.csv")
    for k, v in SCALE.items():
        t[k] *= v
    ba = np.where(t.fdev > 0.5, t.bad, t.bae)
    fib = t[["fu", "fg", "fr", "fi", "fz"]]
    k = (t.ha > sn * t.eha) & (-t.ewha > ew) & (t.ehb > 0) & (t.hb > 0) & (t.n2 > 0) & (t.s17 > 0) & (t.s31 > 0)
    k &= t.lgm.between(7, 12.5, inclusive="neither") & (t.r50 > 0) & (ba > 0.05) & (t.r < 20) & (t.fr < 22)
    k &= ((fib > 10) & (fib < 24)).all(axis=1) & (t.cha > 0)
    t, ba = t[k].copy(), ba[k]
    t["c"] = colour(-0.4 * t[["fu", "fg", "fr", "fi", "fz"]].values, SDSS_BANDS, t.z)
    t["mass"], t["sigma"], t["ba"] = t.lgm, t.sb, ba
    dist = FlatLambdaCDM(70, 0.3).luminosity_distance(t.z.values).value * 3.0857e24
    t["lha"] = np.log10(4 * np.pi * dist**2 * t.ha * 1e-17) - 40
    t = common(t, t.ha, t.hb, t.n2, t.s17 + t.s31, t.eha, t.ehb, t.cha)
    uv = read(f"{raw}/nsa_16_*.csv")
    uv = uv[(uv.fib > 0) & (uv.f > 0) & (uv.ff * np.sqrt(uv.ivf.clip(lower=0)) > 5)].drop_duplicates(["plate", "mjd", "fib"])
    t = t.merge(uv[["plate", "mjd", "fib", "f", "af"]], on=["plate", "mjd", "fib"], how="left")
    nufnu = t.f * 10 ** (0.4 * t.af) * 3.631e-29 * 2.998e18 / 1539
    t["hu"] = np.log10(t.ha * 1e-17 * 10 ** (0.4 * (t.fr - t.r)) / nufnu) + 2
    return t


def shape(c, z):
    z = np.clip(np.asarray(z), 0, 0.3)
    return np.c_[np.ones(len(c)), c, z, z**2, z**3, c * z, c * c]


def desi(raw, hps, zmax):
    """DESI galaxies with colours put on the SDSS scale (desi_colour_map.json, fitted by colour_map.py)."""
    t = pd.concat([pd.read_csv(f"{raw}/desi_hp{h:02d}.csv") for h in hps], ignore_index=True).drop_duplicates("tid")
    fib = ["FIBERFLUX_G", "FIBERFLUX_R", "FIBERFLUX_Z"]
    k = (t.spt == "GALAXY") & ~(t.HALPHA_BROAD_FLUX > 0) & (t.HBETA_FLUX_IVAR > 0) & (t.HBETA_FLUX > 0) & (t.HALPHA_CONT > 0)
    k &= (t.HALPHA_FLUX * np.sqrt(t.HALPHA_FLUX_IVAR) > 30) & (t.HALPHA_EW > 6) & (t.z < zmax) & (22.5 - 2.5 * np.log10(t.FLUX_R.clip(lower=1e-9)) < 20)
    k &= t.LOGMSTAR.between(7, 12.5, inclusive="neither") & (t.SII_6716_FLUX > 0) & (t.SII_6731_FLUX > 0)
    k &= (t[fib] > 0).all(axis=1) & t.phs.isin(["N", "S"])
    t = t[k].copy()
    m = json.load(open(f"{HERE}/desi_colour_map.json"))
    x = shape(colour(np.log10(t[fib].values), DESI_BANDS, t.z), t.z)
    t["c"] = np.where(t.phs == "N", x @ np.array(m["N"]), x @ np.array(m["S"]))
    t["mass"], t["sigma"] = t.LOGMSTAR + 0.034, t.HALPHA_SIGMA  # 0.034: median mass offset to SDSS
    s2 = t.SII_6716_FLUX + t.SII_6731_FLUX
    return common(t, t.HALPHA_FLUX, t.HBETA_FLUX, t.NII_6584_FLUX, s2, t.HALPHA_FLUX_IVAR**-0.5, t.HBETA_FLUX_IVAR**-0.5, t.HALPHA_CONT)


def matches(raw):
    """DESI targets that are also SDSS galaxies: within 1 arcsec and 0.001 in redshift."""
    import astropy.units as u
    from astropy.coordinates import SkyCoord

    b = read(f"{raw}/desi_hp*.csv", usecols=["tid", "ra", "dec", "z", "phs", "FLUX_G", "FLUX_R", "FLUX_Z"])
    s = read(f"{raw}/sdss_16_*.csv", usecols=["plate", "mjd", "fib", "ra", "dec", "z", "u", "g", "r", "i", "zz"])
    i, sep, _ = SkyCoord(b.ra.values * u.deg, b.dec.values * u.deg).match_to_catalog_sky(SkyCoord(s.ra.values * u.deg, s.dec.values * u.deg))
    k = (sep.arcsec < 1) & (abs(b.z.values - s.z.values[i]) < 0.001)
    return pd.concat([b[k].reset_index(drop=True), s.iloc[i[k]].drop(columns=["ra", "dec", "z"]).reset_index(drop=True)], axis=1)


def save(t, ids, extra, path):
    r = {"z": 4, "c": 4, "w_n2": 3, "w_ha": 2, "d": 4, "e": 4, "mass": 2, "n2ha": 3, "s2ha": 3, "sigma": 0, "lha": 2, "ba": 2, "hu": 3}
    t = t[ids + COLS + extra].round({k: v for k, v in r.items() if k in COLS + extra})
    t["sigma"] = t.sigma.astype(int)
    t.to_csv(path, index=False)
    print(path, len(t))


if __name__ == "__main__":
    raw, out = sys.argv[1:3]
    s = sdss(raw)
    ids = ["plate", "mjd", "fib"]
    save(s[s.plate % 4 == 0], ids, ["lha", "ba", "hu"], f"{out}/train.csv")
    save(s[s.plate % 4 != 0], ids, ["lha", "ba", "hu"], f"{out}/sdss_test.csv")
    m = matches(raw)
    seen = m.tid[m.plate % 4 == 0]
    for name, hps, zmax in (("desi_test", [1, 2, 4, 6], 0.2), ("desi_first", [0, 3, 5, 7, 8, 9, 10, 11], 0.3)):
        t = desi(raw, hps, zmax)
        t = t[~t.tid.isin(seen)].copy()
        t["cell"] = (np.floor(t.ra / 2) * 1000 + np.floor((t.dec + 90) / 2)).astype(int)
        save(t, ["tid", "phs", "cell"], [], f"{out}/{name}.csv")
