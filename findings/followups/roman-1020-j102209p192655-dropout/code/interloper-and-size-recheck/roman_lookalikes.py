#!/usr/bin/env python3
"""Measure F087 for the compact Program 1020 sources whose colours come closest to J102209.95+192655.1.

1. Match the public L4 source catalogues of every seven-filter skycell of Roman program 1020.
2. Select compact sources with no catalogued F087 counterpart, F106/F129 < 0.36 and F129/F213 > 0.40.
3. Measure each one directly on the F087 L3 image (r = 0.2 arcsec, noise from 300 local apertures).

Usage: python3 roman_lookalikes.py CACHE_DIR
Downloads about 7 GB of catalogues and streams about 45 F087 images (15 GB, deleted after measuring).
Writes roman_lookalikes.csv next to this script.
"""
import collections
import os
import re
import subprocess
import sys
import warnings
from concurrent.futures import ThreadPoolExecutor
from multiprocessing import Pool

import asdf
import numpy as np
import pandas as pd
import pyarrow.parquet as pq
from scipy.spatial import cKDTree

warnings.filterwarnings("ignore")
S3 = "https://stpubdata.s3.us-east-1.amazonaws.com/"
BANDS = ["f062", "f087", "f106", "f129", "f158", "f184", "f213"]
COLS = ["ra", "dec", "aper01_flux", "aper02_flux", "aper04_flux", "aper04_flux_err",
        "fluxfrac_radius_50", "warning_flags"]
NAME = re.compile(r"_v(\d{2})(\d{3})\d{3}(\d{3})\d{3}_(\w+?)_(f\d+)_")
TARGET = (155.541465, 19.448629)


def listing(prefix):
    keys, token = [], None
    while True:
        url = f"{S3}?list-type=2&max-keys=1000&prefix={prefix}"
        cmd = ["curl", "-sfG", "--retry", "5", url]
        if token:
            cmd += ["--data-urlencode", f"continuation-token={token}"]
        text = subprocess.run(cmd, capture_output=True, text=True, check=True).stdout
        keys += re.findall(r"<Key>([^<]+)</Key>", text)
        m = re.search(r"<NextContinuationToken>([^<]+)<", text)
        if not m:
            return keys
        token = m.group(1)


def fetch(key, folder):
    path = os.path.join(folder, os.path.basename(key))
    if not os.path.exists(path):
        subprocess.run(["curl", "-sf", "--retry", "5", "-o", path + ".part", S3 + key], check=True)
        os.rename(path + ".part", path)
    return path


def read(path):
    if "aper04_flux" not in pq.read_schema(path).names:   # empty catalogue
        return None
    return pq.read_table(path, columns=COLS).to_pandas()


def match(job):
    cell, files = job
    base = read(files["f158"])
    if base is None:
        return None
    base = base[base.aper04_flux.between(600, 12000)].reset_index(drop=True)
    if not len(base):
        return None
    out = base.add_suffix("_f158")
    out["cell"] = "_".join(cell)
    ra0, cosd = base.ra.mean(), np.cos(np.radians(base.dec.mean()))
    xy = np.c_[(base.ra - ra0) * cosd, base.dec] * 3600
    for b in BANDS:
        if b == "f158":
            continue
        t = read(files[b])
        if t is None or not len(t):
            return None
        out["depth_" + b] = np.nanmedian(t.aper04_flux_err)
        dist, idx = cKDTree(np.c_[(t.ra - ra0) * cosd, t.dec] * 3600).query(xy)
        t = t.iloc[idx].reset_index(drop=True).astype(float)
        t[dist > 0.2] = np.nan
        out = out.join(t.add_suffix("_" + b))
    return out


def forced(job):
    key, rows, folder = job
    path = fetch(key, folder)
    with asdf.open(path) as af:
        roman = af["roman"]
        wcs, scale = roman["meta"]["wcs"], roman["meta"]["wcsinfo"]["pixel_scale"] * 3600
        image = np.array(roman["data"][...], np.float32)
    njy = np.radians(scale / 3600) ** 2 * 1e15            # MJy/sr per pixel to nJy
    out = []
    for i, ra, dec in rows:
        x, y = (float(v) for v in wcs.invert(ra, dec))
        ix, iy = round(x), round(y)
        cut = image[max(0, iy - 50):iy + 51, max(0, ix - 50):ix + 51].astype(float)
        if cut.shape != (101, 101):
            out.append((i, np.nan, np.nan))
            continue
        yy, xx = np.indices(cut.shape)
        r = np.hypot(xx - 50 - (x - ix), yy - 50 - (y - iy)) * scale
        cut -= np.nanmedian(cut[(r > 1) & (r < 2.5)])
        rng = np.random.default_rng(1)
        sky = [np.nansum(cut[np.hypot(xx - a, yy - b) * scale < 0.2]) * njy
               for a, b in rng.uniform(6, 94, (300, 2)) if np.hypot(a - 50, b - 50) * scale > 0.8]
        noise = 1.4826 * np.median(np.abs(sky - np.median(sky)))
        out.append((i, np.nansum(cut[r < 0.2]) * njy, noise))
    os.remove(path)
    return out


def main():
    cache = sys.argv[1]
    here = os.path.dirname(os.path.abspath(__file__))
    for d in ("cat", "img"):
        os.makedirs(f"{cache}/{d}", exist_ok=True)
    prefixes = [f"r01020_p_v{a:02d}{b:03d}001{c:03d}001_" for a in range(1, 8) for b in range(1, 6)
                for c in range(1, 9)]
    with ThreadPoolExecutor(24) as ex:
        cats = [k for r in ex.map(lambda p: listing("roman/public/1020/L4/" + p), prefixes) for k in r
                if k.endswith("_cat.parquet")]
        images = [k for r in ex.map(lambda p: listing("roman/public/1020/L3/" + p), prefixes) for k in r
                  if k.endswith("f087_coadd.asdf")]
    with ThreadPoolExecutor(32) as ex:
        paths = list(ex.map(lambda k: fetch(k, f"{cache}/cat"), cats))
    cells = collections.defaultdict(dict)
    for p in sorted(paths):
        m = NAME.search(os.path.basename(p))
        cells[(m[1], m[2], m[4])][m[5]] = p
    jobs = [(c, f) for c, f in sorted(cells.items()) if len(f) == 7]
    with Pool(10) as pool:
        t = pd.concat([x for x in pool.map(match, jobs, chunksize=8) if x is not None], ignore_index=True)
    f = {b: t["aper04_flux_" + b] for b in BANDS}
    t["F087_cat"], t["depth"] = f["f087"].fillna(0) / f["f129"], 2 * t.depth_f087 / f["f129"]
    t["F106_F129"], t["F129_F213"], t["F184_F158"] = f["f106"] / f["f129"], f["f129"] / f["f213"], f["f184"] / f["f158"]
    core = t.aper01_flux_f158 / f["f158"], t.aper01_flux_f129 / f["f129"]
    flags = t[["warning_flags_" + b for b in BANDS[2:]]].fillna(0).sum(axis=1)
    q = t[f["f158"].between(700, 6000) & (t.depth < 0.12) & t.F106_F129.between(0.03, 0.36) & (t.F087_cat < 0.08)
          & (t.F129_F213 > 0.40) & t.F184_F158.between(0.6, 2.5) & (flags == 0)
          & core[0].between(0.05, 0.46) & core[1].between(0.05, 0.5) & (t.fluxfrac_radius_50_f158 < 0.17)].copy()
    xy = np.c_[q.ra_f158 * np.cos(np.radians(q.dec_f158)), q.dec_f158] * 3600
    pairs = cKDTree(xy).query_pairs(0.3, output_type="ndarray")
    if len(pairs):
        q = q.drop(q.index[np.unique(pairs.max(1))])
    todo = collections.defaultdict(list)
    for i, r in q.iterrows():
        a, b, sky = r.cell.split("_")
        key = [k for k in images if f"_v{a}{b}001" in k and f"_{sky}_" in k][0]
        todo[key].append((i, r.ra_f158, r.dec_f158))
    with Pool(8) as pool:
        res = [x for l in pool.map(forced, [(k, v, f"{cache}/img") for k, v in todo.items()], chunksize=1) for x in l]
    q = q.join(pd.DataFrame(res, columns=["i", "F087_nJy", "F087_err_nJy"]).set_index("i"))
    q["F087_F129"] = q.F087_nJy / q.aper02_flux_f129
    q["F087_F129_err"] = q.F087_err_nJy / q.aper02_flux_f129
    q = q.rename(columns={"ra_f158": "ra", "dec_f158": "dec", "aper04_flux_f158": "F158_nJy",
                          "fluxfrac_radius_50_f158": "r50_arcsec"})
    q["is_target"] = np.hypot((q.ra - TARGET[0]) * np.cos(np.radians(q.dec)), q.dec - TARGET[1]) * 3600 < 0.5
    q = q.sort_values("F129_F213", ascending=False)
    cols = ["cell", "ra", "dec", "F158_nJy", "r50_arcsec", "F106_F129", "F129_F213", "F087_nJy", "F087_err_nJy",
            "F087_F129", "F087_F129_err", "is_target"]
    q[cols].round({"ra": 6, "dec": 6}).round(4).to_csv(f"{here}/roman_lookalikes.csv", index=False)
    n, me = q[~q.is_target], q[q.is_target].iloc[0]
    ok = n[n.F087_nJy.notna()]
    print(f"{len(jobs)} skycells, {len(n)} lookalikes, {len(ok)} measured in F087")
    print(f"lookalikes: F087/F129 min {ok.F087_F129.min():.3f}, median {ok.F087_F129.median():.3f}, "
          f"max {ok.F087_F129.max():.3f}; F129/F213 max {n.F129_F213.max():.2f}")
    print(f"lookalikes above 3 sigma in F087: {(ok.F087_nJy > 3 * ok.F087_err_nJy).sum()}, "
          f"above 2 sigma: {(ok.F087_nJy > 2 * ok.F087_err_nJy).sum()}")
    print(f"target: F087/F129 {me.F087_F129:.3f} +/- {me.F087_F129_err:.3f}, F129/F213 {me.F129_F213:.2f}")


if __name__ == "__main__":
    main()
