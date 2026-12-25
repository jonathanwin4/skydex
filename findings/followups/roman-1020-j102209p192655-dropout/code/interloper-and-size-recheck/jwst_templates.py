#!/usr/bin/env python3
"""Fit real JWST/NIRSpec prism spectra to the Roman photometry of J102209.95+192655.1.

Every grade-3 spectrum in the public DAWN JWST Archive v4.5 prism table is moved over a grid of
redshifts, reddened or dereddened with an SMC-like law, passed through the Roman WFI01 effective-area
curves, and scaled to the seven measured fluxes (10% and 5% error floors).

Usage: python3 jwst_templates.py CACHE_DIR      (downloads about 1.1 GB on the first run)
Writes jwst_templates.csv next to this script.
"""
import os
import subprocess
import sys
from multiprocessing import Pool

import numpy as np
import pandas as pd
from astropy.io import fits

DJA = "https://s3.amazonaws.com/msaexp-nirspec/extractions/dja_msaexp_emission_lines_v4.5"
AREA = ("https://raw.githubusercontent.com/RomanSpaceTelescope/roman-technical-information/"
        "14a9b0c98b0da723d0f2e4c6277956183c1fdd06/roman_technical_information/data/WideFieldInstrument/"
        "Imaging/EffectiveAreas/Roman_effarea_v8_SCA01_20240301.ecsv")
BANDS = ["F062", "F087", "F106", "F129", "F158", "F184", "F213"]
# Follow-up 1, L3 skycell 156p18x53y71 (nJy)
FLUX = np.array([-8.0, -20.8, 346.5, 1446.9, 1617.9, 1749.4, 1770.5], np.float32)
ERR = np.array([22.8, 23.4, 23.8, 29.9, 32.6, 42.5, 62.0], np.float32)
SHIFT = np.exp(np.arange(np.log(0.12), np.log(4.0), 0.01))
EBV = np.round(np.arange(-0.4, 0.61, 0.1), 1)
# The table redshift is wrong for these: the observed break is Lyman alpha, not a low-redshift break.
WRONG_Z = {"_183348": "JADES-GS-z14-0 (z = 14.18), listed at z = 3.47",
           "_202438": "Lyman break near 0.87 um and Balmer break near 2.5 um, listed at z = 2.78",
           "_201850": "Lyman break near 0.9 um, listed at z = 3.60"}


def fetch(url, path):
    if not os.path.exists(path):
        subprocess.run(["curl", "-sfL", "--retry", "5", "-o", path + ".part", url], check=True)
        os.rename(path + ".part", path)
    return path


def smc(rest_um):
    """A(lambda)/E(B-V), about 13 at 0.15 um and 2.7 at 0.55 um."""
    return 13.0 * (0.15 / np.clip(rest_um, 0.09, 10)) ** 1.2


def fit(job):
    index, wave, flux, err, ok, z, weights = job
    n = len(SHIFT)
    covered = (ok @ weights).reshape(-1, n, 7) > 0.93
    z_new = (1 + z)[:, None] * SHIFT[None, :] - 1
    usable = covered[:, :, 1:5].all(2) & (z_new >= 0)
    rows = []
    for ebv in EBV:
        dust = 10 ** (-0.4 * ebv * smc(wave[None, :] / (1 + z)[:, None])).astype(np.float32)
        model = ((flux * dust) @ weights).reshape(-1, n, 7)
        noise = np.sqrt((((err * dust) ** 2) @ weights ** 2).reshape(-1, n, 7))
        good = usable & ((model[:, :, 3:5] / np.maximum(noise[:, :, 3:5], 1e-12)).min(2) > 5)
        for floor in (0.10, 0.05):
            w = covered / np.hypot(ERR, floor * np.maximum(FLUX, 0)) ** 2
            scale = (model * FLUX * w).sum(2) / np.maximum((model ** 2 * w).sum(2), 1e-30)
            chi2 = (((scale[:, :, None] * model - FLUX) ** 2) * w).sum(2)
            for lo, hi, group in ((1.0, 6.0, "moved to z = 1 to 6"), (6.5, 10.5, "moved to z = 6.5 to 10.5")):
                c = np.where(good & (z_new > lo) & (z_new < hi), chi2, np.inf)
                k = c.argmin(1)
                r = np.where(np.isfinite(c.min(1)))[0]
                k = k[r]
                d = dict(i=index[r], group=group, floor=floor, ebv=ebv, z_fit=z_new[r, k], chi2=c[r, k],
                         n_bands=covered[r, k].sum(1), sig_F087=scale[r, k] * noise[r, k, 1])
                for j, b in enumerate(BANDS):
                    d[b] = np.where(covered[r, k, j], scale[r, k] * model[r, k, j], np.nan)
                rows.append(pd.DataFrame(d))
    return pd.concat(rows)


def main():
    cache = sys.argv[1]
    os.makedirs(cache, exist_ok=True)
    here = os.path.dirname(os.path.abspath(__file__))
    area = pd.read_csv(fetch(AREA, f"{cache}/sca01.ecsv"), comment="#", skipinitialspace=True)
    area.columns = [c.strip() for c in area.columns]
    data = fits.open(fetch(DJA + ".prism_spectra.fits", f"{cache}/prism.fits"))[1].data
    lines = pd.read_csv(fetch(DJA + ".csv.gz", f"{cache}/lines.csv.gz"), low_memory=False,
                        usecols=["file", "grating", "ra", "dec", "z_best", "grade"])
    table = lines[lines.grating.str.upper().str.startswith("PRISM")].reset_index(drop=True)
    wave = np.array(data["wave"], float)
    flux, err = (np.array(data[c], np.float32).T for c in ("flux", "full_err"))
    valid = np.array(data["valid"]).astype(bool).T
    assert flux.shape == (len(table), len(wave))
    ok = valid & np.isfinite(flux) & np.isfinite(err) & (err > 0)
    flux, err = np.where(ok, flux, 0), np.where(ok, err, 0)
    lam = area["Wave"].to_numpy(float)
    weights = np.zeros((len(wave), len(SHIFT), 7), np.float32)
    for j, b in enumerate(BANDS):
        t = np.nan_to_num(area[b].to_numpy(float))
        for i, s in enumerate(SHIFT):
            weights[:, i, j] = (np.interp(wave * s, lam, t, left=0, right=0) / wave * np.gradient(wave)
                                / np.trapezoid(t / lam, lam))
    weights = weights.reshape(len(wave), -1)
    keep = np.where((table.grade >= 3) & (table.z_best > 0) & (table.z_best < 15))[0]
    jobs = [(s, wave, flux[s], err[s], ok[s].astype(np.float32), table.z_best.to_numpy(float)[s], weights)
            for s in np.array_split(keep, 24)]
    with Pool(8) as pool:
        out = pd.concat(pool.map(fit, jobs, chunksize=1))
    out = out.merge(table, left_on="i", right_index=True)
    out["note"] = ""
    for key, why in WRONG_Z.items():
        out.loc[out.file.str.contains(key), "note"] = why
    # a usable low-z match needs a well-measured F087 prediction that is not significantly negative
    out["clean"] = (out.sig_F087 < 30) & (out.F087 > -2 * out.sig_F087) & (out.n_bands >= 6) & out.F213.notna()
    save = []
    for floor in (0.10, 0.05):
        low = out[(out.floor == floor) & (out.group == "moved to z = 1 to 6") & out.clean]
        real = low[low.note == ""].sort_values("chi2").drop_duplicates("i")
        print(f"floor {floor:.0%}: {len(real)} spectra moved to z = 1 to 6, best chi2",
              real.chi2.head(5).round(2).tolist(), {c: int((real.chi2 < c).sum()) for c in (5, 8, 12, 20)})
        high = out[(out.floor == floor) & (out.group != "moved to z = 1 to 6") & (out.z_best >= 6.5)
                   & (out.ebv.abs() < 0.61)].sort_values("chi2").drop_duplicates("i")
        print(f"floor {floor:.0%}: {len(high)} spectra with z > 6.5 kept at z = 6.5 to 10.5,",
              {c: int((high.chi2 < c).sum()) for c in (5, 8, 12, 20)})
        named = low[low.file.str.contains("4233_154183")].sort_values("chi2").head(1)
        print("  The Cliff chi2", named.chi2.round(1).tolist(), "F129/F213", (named.F129 / named.F213).round(2).tolist())
        save += [real.head(25), low[low.note != ""].sort_values("chi2").drop_duplicates("i"), named, high.head(10)]
    cols = ["file", "ra", "dec", "z_best", "group", "floor", "z_fit", "ebv", "chi2"] + BANDS + ["sig_F087", "note"]
    pd.concat(save)[cols].drop_duplicates().round(4).to_csv(f"{here}/jwst_templates.csv", index=False)


if __name__ == "__main__":
    main()
