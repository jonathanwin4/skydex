#!/usr/bin/env python3
"""Non-circular SDSS DR16Q+JHK FeLoBAL refit (free E(B-V)) and archival depth audit
for Roman J102209.95+192655.1 (RA=155.541465, Dec=+19.448629).

1. Screens SDSS DR16Q (0.7 <= z <= 2.6) quasars with real UKIDSS or 2MASS JHK across
   all 7 Roman WFI bands (SCA01 effective area), plus all 200 extreme absorbers from
   the parent finding's felobal_top200_fits.csv.
2. Downloads actual SDSS DR17 1D spectra for the broadband sweep winners and all
   JHK-covered top-200 extreme FeLoBALs, stitches each spectrum to real UKIDSS/2MASS
   JHK + WISE W1/W2, and refits freely over z in [1.5, 4.2] and SMC E(B-V) in [0, 0.5]
   with 10% and 5% systematic error floors (flagging z->J catalog star-blend artifacts).
3. Verifies SDSS J150348.11+104251.4 (5480-56001-0028) redshift via cross-correlation
   with canonical FeLoBAL J1154+0300, Gaia DR3 zero motion/parallax, and WISE color.
4. Measures previously unchecked public archive depths at the target position:
   CFHT MegaPipe u/g/r/i (CADC SODA), full-depth unWISE neo11 W1/W2 (PSF-deblended),
   and WSA UHSDR3 J/K.

Usage: python3 felobal_refit.py CACHE_DIR
Writes felobal_refit.csv and archive_limits.csv next to this script.
"""
import concurrent.futures
import csv
import io
import os
import re
import sys
from pathlib import Path

import numpy as np
import requests
from astropy.coordinates import SkyCoord
from astropy.io import fits
from astropy.wcs import WCS
import astropy.units as u
from scipy.ndimage import median_filter

RA = 155.541465
DEC = 19.448629
COORD = SkyCoord(RA * u.deg, DEC * u.deg)

AREA_URL = (
    "https://raw.githubusercontent.com/RomanSpaceTelescope/roman-technical-information/"
    "14a9b0c98b0da723d0f2e4c6277956183c1fdd06/roman_technical_information/data/"
    "WideFieldInstrument/Imaging/EffectiveAreas/Roman_effarea_v8_SCA01_20240301.ecsv"
)
VIZ_URL = "https://vizier.cfa.harvard.edu/viz-bin/asu-tsv"
DR16Q_COLS = (
    "SDSS,RAJ2000,DEJ2000,z,Plate,MJD,Fiber,PBAL,BI(CIV),"
    "umag,gmag,rmag,imag,zmag,FY,FJ,FH,FK,Jmag,Hmag,Kmag,W1mag,W2mag"
)

BANDS = ["F062", "F087", "F106", "F129", "F158", "F184", "F213"]
# Follow-up 1 live MAST L3 skycell 156p18x53y71 (nJy)
OBS_F = np.array([-8.0, -20.8, 346.5, 1446.9, 1617.9, 1749.4, 1770.5], dtype=np.float64)
OBS_E_RAW = np.array([22.8, 23.4, 23.8, 29.9, 32.6, 42.5, 62.0], dtype=np.float64)
OBS_E10 = np.hypot(OBS_E_RAW, 0.10 * np.maximum(OBS_F, 0.0))
OBS_E05 = np.hypot(OBS_E_RAW, 0.05 * np.maximum(OBS_F, 0.0))
# Parent finding photometry (retired/v1.0.2 skycell 156p18x71y47, nJy)
FIND_F = np.array([-4.9, -23.8, 429.0, 1856.6, 2179.5, 2455.3, 2418.7], dtype=np.float64)
FIND_E_RAW = np.array([21.3, 32.5, 30.7, 31.8, 36.0, 49.5, 80.2], dtype=np.float64)
FIND_E10 = np.hypot(FIND_E_RAW, 0.10 * np.maximum(FIND_F, 0.0))
FIND_E05 = np.hypot(FIND_E_RAW, 0.05 * np.maximum(FIND_F, 0.0))

# Gordon+03 SMC extinction k(lambda) = A(lambda)/E(B-V)
SMC_LAM = np.array([0.09, 0.12, 0.15, 0.18, 0.22, 0.25, 0.30, 0.36, 0.44, 0.55,
                    0.70, 0.90, 1.25, 1.65, 2.20, 3.40, 4.60, 10.0])
SMC_K = np.array([25.0, 17.5, 13.5, 11.2, 9.2, 7.6, 5.8, 4.6, 3.74, 2.74,
                  2.05, 1.38, 0.75, 0.47, 0.28, 0.14, 0.09, 0.02])


def sf(x):
    try:
        v = float(x)
        return v if np.isfinite(v) else np.nan
    except Exception:
        return np.nan


def download_cached(url, path, params=None, timeout=45, retries=3):
    path = Path(path)
    if path.exists() and path.stat().st_size > 0:
        return path
    path.parent.mkdir(parents=True, exist_ok=True)
    last_err = None
    for _ in range(retries):
        try:
            r = requests.get(url, params=params, timeout=timeout)
            r.raise_for_status()
            tmp = path.with_suffix(path.suffix + ".part")
            tmp.write_bytes(r.content)
            tmp.replace(path)
            return path
        except Exception as e:
            last_err = e
    raise last_err


def load_sca01_weights(cache_dir):
    ecsv_path = download_cached(AREA_URL, Path(cache_dir) / "Roman_effarea_v8_SCA01_20240301.ecsv")
    lines = [l for l in ecsv_path.read_text().splitlines() if l.strip() and not l.startswith("#")]
    rdr = list(csv.DictReader(lines))
    wave = np.array([float(r["Wave"]) for r in rdr], dtype=np.float64)
    dlam = np.gradient(wave)
    sup = (wave >= 0.45) & (wave <= 2.40)
    fw = wave[sup]
    wgt = []
    for b in BANDS:
        col = f" {b}" if f" {b}" in rdr[0] else b
        t = np.maximum(np.array([float(r[col]) for r in rdr], dtype=np.float64), 0.0)
        w = t[sup] / fw * dlam[sup]
        wgt.append(w / np.sum(w))
    return fw, np.vstack(wgt)


def parse_vizier_tsv(text):
    lines = [l for l in text.splitlines() if l.strip() and not l.startswith("#")]
    if len(lines) < 4:
        return []
    hdr = [h.strip() for h in lines[0].split("\t")]
    rows = []
    for l in lines[3:]:
        parts = l.split("\t")
        if len(parts) < len(hdr):
            parts += [""] * (len(hdr) - len(parts))
        rows.append(dict(zip(hdr, [p.strip() for p in parts])))
    return rows


def has_real_jhk(r):
    fj, fh, fk = sf(r.get("FJ")), sf(r.get("FH")), sf(r.get("FK"))
    if fj > 0 and fh > 0 and fk > 0:
        return "UKIDSS"
    jm, hm, km = sf(r.get("Jmag")), sf(r.get("Hmag")), sf(r.get("Kmag"))
    if 5 < jm < 22 and 5 < hm < 22 and 5 < km < 22:
        return "2MASS"
    return None


def jhk_ab_mags(r, nir_src):
    if nir_src == "UKIDSS":
        return (
            -2.5 * np.log10(sf(r["FJ"]) * 1e26 / 3631.0),
            -2.5 * np.log10(sf(r["FH"]) * 1e26 / 3631.0),
            -2.5 * np.log10(sf(r["FK"]) * 1e26 / 3631.0),
        )
    return sf(r["Jmag"]) + 0.91, sf(r["Hmag"]) + 1.39, sf(r["Kmag"]) + 1.85


def fetch_dr16q_jhk_sample(cache_dir):
    """Fetch ALL SDSS DR16Q quasars in 0.7 <= z <= 2.6 with real UKIDSS or 2MASS JHK."""
    qdir = Path(cache_dir) / "vizier_dr16q"
    qdir.mkdir(parents=True, exist_ok=True)
    queries = [
        ("bal_ukidss", {"z": "0.7..2.6", "PBAL": ">=0.1", "FJ": ">0", "FH": ">0", "FK": ">0"}),
        ("bal_2mass", {"z": "0.7..2.6", "PBAL": ">=0.1", "Jmag": ">5", "Hmag": ">5", "Kmag": ">5"}),
        ("all_2mass_lo", {"z": "0.70..1.40", "Jmag": ">5", "Hmag": ">5", "Kmag": ">5"}),
        ("all_2mass_hi", {"z": "1.40..2.50", "Jmag": ">5", "Hmag": ">5", "Kmag": ">5"}),
    ]
    z_edges = [0.70, 0.95, 1.15, 1.35, 1.55, 1.75, 2.00, 2.50]
    for z0, z1 in zip(z_edges[:-1], z_edges[1:]):
        queries.append((
            f"all_ukidss_{z0:.2f}_{z1:.2f}",
            {"z": f"{z0:.2f}..{z1:.2f}", "FJ": ">0", "FH": ">0", "FK": ">0"},
        ))

    def run_one(item):
        name, extra = item
        p = qdir / f"{name}.tsv"
        params = {"-source": "VII/289/dr16q", "-out": DR16Q_COLS, "-out.max": "50000", **extra}
        download_cached(VIZ_URL, p, params=params, timeout=60)
        return name, parse_vizier_tsv(p.read_text())

    by_sdss = {}
    with concurrent.futures.ThreadPoolExecutor(max_workers=8) as ex:
        for _, rows in ex.map(run_one, queries):
            for r in rows:
                key = r.get("SDSS") or f"{r.get('Plate')}-{r.get('MJD')}-{r.get('Fiber')}"
                by_sdss[key] = r
    return list(by_sdss.values())


def broadband_prescreen(rows, fw_full, wgt_full):
    """Vectorized 7-band broadband sweep across all BAL/UV-drop DR16Q+JHK quasars."""
    fw = fw_full[::10]
    wgt = wgt_full[:, ::10]
    wgt = wgt / np.sum(wgt, axis=1, keepdims=True)
    z_grid = np.linspace(1.80, 4.20, 61)
    ebv_grid = np.linspace(0.0, 0.50, 11)
    lr_mat = fw[None, :] / (1.0 + z_grid[:, None])
    k_mat = np.interp(lr_mat, SMC_LAM, SMC_K)
    att_mat = 10.0 ** (-0.4 * ebv_grid[:, None, None] * k_mat[None, :, :])
    inv10 = 1.0 / (OBS_E10 ** 2)

    hits = []
    n_tested = 0
    for r in rows:
        z0 = sf(r.get("z"))
        if not (0.68 <= z0 <= 2.65):
            continue
        nir = has_real_jhk(r)
        if not nir:
            continue
        um, gm, rm, im, zm = sf(r["umag"]), sf(r["gmag"]), sf(r["rmag"]), sf(r["imag"]), sf(r["zmag"])
        pbal = sf(r.get("PBAL"))
        is_bal = (np.isfinite(pbal) and pbal >= 0.1) or (sf(r.get("BI(CIV)")) > 0)
        has_drop = (
            (np.isfinite(um) and np.isfinite(im) and (um - im > 0.8)) or
            (np.isfinite(gm) and np.isfinite(im) and (gm - im > 0.45)) or
            (np.isfinite(um) and np.isfinite(gm) and (um - gm > 0.5)) or
            (np.isfinite(gm) and np.isfinite(zm) and (gm - zm > 0.6))
        )
        if not (is_bal or has_drop):
            continue

        pts = []
        for m, lam in [(um, 0.3551), (gm, 0.4686), (rm, 0.6166), (im, 0.7480), (zm, 0.8932)]:
            if 10 < m < 27:
                pts.append((lam, 3631.0 * 10.0 ** (-0.4 * m)))
        if len(pts) < 4:
            continue
        if nir == "UKIDSS":
            fy = sf(r.get("FY"))
            if fy > 0:
                pts.append((1.031, fy * 1e26))
            pts += [(1.248, sf(r["FJ"]) * 1e26), (1.631, sf(r["FH"]) * 1e26), (2.201, sf(r["FK"]) * 1e26)]
        else:
            j_ab, h_ab, k_ab = jhk_ab_mags(r, nir)
            pts += [(1.235, 3631.0 * 10**(-0.4*j_ab)), (1.662, 3631.0 * 10**(-0.4*h_ab)), (2.159, 3631.0 * 10**(-0.4*k_ab))]
        w1, w2 = sf(r.get("W1mag")), sf(r.get("W2mag"))
        if 5 < w1 < 22:
            pts.append((3.353, 3631.0 * 10**(-0.4*(w1 + 2.699))))
        if 5 < w2 < 22:
            pts.append((4.603, 3631.0 * 10**(-0.4*(w2 + 3.339))))
        pts.sort(key=lambda x: x[0])
        lr = np.array([p[0] for p in pts]) / (1.0 + z0)
        fnu = np.array([p[1] for p in pts])
        if lr[0] > 0.23 or lr[-1] < 0.72:
            continue

        n_tested += 1
        log_lr = np.log(lr)
        log_f = np.log(np.maximum(fnu, 1e-12))
        f_base = np.exp(np.interp(np.log(lr_mat), log_lr, log_f, left=log_f[0], right=log_f[-1]))
        f_base = np.where(lr_mat < 0.0912, 0.0, f_base)
        m7 = np.einsum("ezw,bw->ezb", f_base[None, :, :] * att_mat, wgt)
        num = np.sum(m7 * (OBS_F * inv10)[None, None, :], axis=2)
        den = np.sum((m7 ** 2) * inv10[None, None, :], axis=2)
        s = np.maximum(0.0, num / np.maximum(den, 1e-30))
        c7 = np.sum(((s[:, :, None] * m7 - OBS_F[None, None, :]) ** 2) * inv10[None, None, :], axis=2)
        cmin = float(np.min(c7))
        cmin0 = float(np.min(c7[0]))
        if cmin < 25.0 or cmin0 < 25.0:
            pmf = f"{int(r['Plate']):04d}-{int(r['MJD']):05d}-{int(r['Fiber']):04d}"
            hits.append((cmin, cmin0, is_bal, pmf, r))
    hits.sort(key=lambda x: x[0])
    return n_tested, hits


def load_parent_top200_pmfs():
    here = Path(__file__).resolve().parent
    rel = here.parents[3] / "code" / "roman-1020-j102209p192655-dropout" / "felobal_top200_fits.csv"
    if not rel.exists():
        raise FileNotFoundError(f"Expected parent table at {rel}")
    with rel.open() as f:
        return [r["sdss_spec"].strip() for r in csv.DictReader(f)]


def fetch_missing_dr16q_by_pmf(pmfs, existing_by_pmf, cache_dir):
    out = dict(existing_by_pmf)
    todo = [p for p in pmfs if p not in out]
    pdir = Path(cache_dir) / "vizier_pmf"
    pdir.mkdir(parents=True, exist_ok=True)

    def one(pmf):
        plate, mjd, fiber = [int(x) for x in pmf.split("-")]
        fp = pdir / f"{pmf}.tsv"
        try:
            download_cached(
                VIZ_URL, fp,
                params={"-source": "VII/289/dr16q", "-out": DR16Q_COLS, "-out.max": "2",
                        "Plate": str(plate), "MJD": str(mjd), "Fiber": str(fiber)},
                timeout=20,
            )
            rows = parse_vizier_tsv(fp.read_text())
            return pmf, (rows[0] if rows else None)
        except Exception:
            return pmf, None

    with concurrent.futures.ThreadPoolExecutor(max_workers=12) as ex:
        for pmf, rec in ex.map(one, todo):
            if rec:
                out[pmf] = rec
    return out


SPARCL_API = "https://astrosparcl.datalab.noirlab.edu/api"


def decode_sdss_specid(specid):
    sid = int(specid)
    plate = sid >> 50
    fiber = (sid >> 38) & 0xFFF
    mjd = ((sid >> 24) & 0x3FFF) + 50000
    return plate, mjd, fiber


def fetch_sdss_spectra_sparcl(pmfs, phot_map, cache_dir):
    """Fetch real SDSS-DR17 / BOSS-DR17 1D spectra in batch via NOIRLab SPARCL REST API."""
    sdir = Path(cache_dir) / "sparcl_specs"
    sdir.mkdir(parents=True, exist_ok=True)
    out = {}
    todo = []
    for pmf in pmfs:
        p = sdir / f"{pmf}.npz"
        if p.exists() and p.stat().st_size > 1000:
            out[pmf] = p
        elif pmf in phot_map:
            todo.append(pmf)
    if not todo:
        return out

    # Step A: find exact matching SPARCL UUID for each (ra, dec, plate, mjd, fiber)
    def find_one(pmf):
        rec = phot_map[pmf]
        ra, dec = sf(rec.get("RAJ2000")), sf(rec.get("DEJ2000"))
        if not (np.isfinite(ra) and np.isfinite(dec)):
            return pmf, None
        p_t, m_t, f_t = [int(x) for x in pmf.split("-")]
        tol = 0.0015  # ~5.4"
        payload = {
            "outfields": ["sparcl_id", "specid", "ra", "dec", "data_release", "spectype"],
            "search": [
                ["ra", ra - tol, ra + tol],
                ["dec", dec - tol, dec + tol],
                ["data_release", "BOSS-DR17", "SDSS-DR17"],
            ],
        }
        for _ in range(3):
            try:
                r = requests.post(f"{SPARCL_API}/find/?limit=10", json=payload, timeout=20)
                if r.status_code == 200:
                    recs = r.json()[1:]
                    if not recs:
                        return pmf, None
                    # Prefer exact (plate, mjd, fiber) match; else BOSS-DR17; else first
                    for x in recs:
                        if decode_sdss_specid(x["specid"]) == (p_t, m_t, f_t):
                            return pmf, x["sparcl_id"]
                    boss = [x for x in recs if x.get("data_release") == "BOSS-DR17"]
                    return pmf, (boss[0]["sparcl_id"] if boss else recs[0]["sparcl_id"])
            except Exception:
                pass
        return pmf, None

    uuid_to_pmf = {}
    with concurrent.futures.ThreadPoolExecutor(max_workers=10) as ex:
        for pmf, uid in ex.map(find_one, todo):
            if uid:
                uuid_to_pmf[uid] = pmf

    # Step B: batch-retrieve spectra in chunks of 15 in parallel via /api/spectras/
    uids = list(uuid_to_pmf.keys())
    chunks = [uids[i : i + 15] for i in range(0, len(uids), 15)]
    inc = "sparcl_id,specid,wavelength,flux,ivar,redshift,spectype,data_release"

    def fetch_chunk(chunk):
        got = {}
        for _ in range(3):
            try:
                r = requests.post(f"{SPARCL_API}/spectras/?include={inc}", json=chunk, timeout=60)
                if r.status_code == 200:
                    for rec in r.json()[1:]:
                        pmf = uuid_to_pmf.get(rec.get("sparcl_id"))
                        if not pmf or rec.get("wavelength") is None:
                            continue
                        fp = sdir / f"{pmf}.npz"
                        np.savez_compressed(
                            fp,
                            wavelength=np.asarray(rec["wavelength"], dtype=np.float64),
                            flux=np.asarray(rec["flux"], dtype=np.float64),
                            ivar=np.asarray(rec["ivar"], dtype=np.float64),
                            spectype=str(rec.get("spectype") or ""),
                            data_release=str(rec.get("data_release") or ""),
                        )
                        got[pmf] = fp
                    return got
            except Exception:
                pass
        return got

    with concurrent.futures.ThreadPoolExecutor(max_workers=4) as ex:
        for got in ex.map(fetch_chunk, chunks):
            out.update(got)
    return out


def fit_real_spectrum_plus_jhk(spec_path, dr16_row, source_tag, fw, wgt_mat, w1_obs, w2_obs, z_override=None):
    z0 = z_override if z_override is not None else sf(dr16_row.get("z"))
    nir_src = has_real_jhk(dr16_row)
    if not (0.5 < z0 < 3.0) or not nir_src:
        return None
    try:
        zdat = np.load(spec_path, allow_pickle=False)
        lam_a = np.asarray(zdat["wavelength"], dtype=np.float64)
        lam_obs_um = lam_a / 1e4
        flam = np.asarray(zdat["flux"], dtype=np.float64) * 1e-17
        ivar = np.asarray(zdat["ivar"], dtype=np.float64)
        sp_class = str(zdat["spectype"])
    except Exception:
        return None

    lam_a = lam_obs_um * 1e4
    fnu_spec_jy = (lam_a ** 2 / 2.99792458e18) * flam / 1e-23
    good = (ivar > 0) & np.isfinite(fnu_spec_jy)
    if np.sum(good) < 200:
        return None
    lr_spec = lam_obs_um[good] / (1.0 + z0)
    fn_spec = median_filter(fnu_spec_jy[good], size=9)

    # Photometric continuity check: detect z->J star-blend artifacts (|z_AB - J_AB| > 1.2)
    zm = sf(dr16_row.get("zmag"))
    j_ab, h_ab, k_ab = jhk_ab_mags(dr16_row, nir_src)
    z_minus_j = round(float(zm - j_ab), 2) if np.isfinite(zm) else np.nan
    star_blend = bool(np.isfinite(z_minus_j) and abs(z_minus_j) > 1.2)

    nir_pts = []
    if nir_src == "UKIDSS":
        fy = sf(dr16_row.get("FY"))
        if fy > 0:
            nir_pts.append((1.031, fy * 1e26))
        nir_pts += [(1.248, sf(dr16_row["FJ"]) * 1e26), (1.631, sf(dr16_row["FH"]) * 1e26), (2.201, sf(dr16_row["FK"]) * 1e26)]
    else:
        nir_pts += [
            (1.235, 3631.0 * 10**(-0.4 * j_ab)),
            (1.662, 3631.0 * 10**(-0.4 * h_ab)),
            (2.159, 3631.0 * 10**(-0.4 * k_ab)),
        ]
    w1, w2 = sf(dr16_row.get("W1mag")), sf(dr16_row.get("W2mag"))
    if 5 < w1 < 22:
        nir_pts.append((3.353, 3631.0 * 10**(-0.4 * (w1 + 2.699))))
    if 5 < w2 < 22:
        nir_pts.append((4.603, 3631.0 * 10**(-0.4 * (w2 + 3.339))))
    nir_pts.sort(key=lambda x: x[0])

    # Cross-calibrate SDSS spectrum to r/i/z PSF mags
    ratios = []
    for k, l0, l1 in [("rmag", 0.56, 0.67), ("imag", 0.69, 0.81), ("zmag", 0.83, 0.94)]:
        mval = sf(dr16_row.get(k))
        if 10 < mval < 25:
            f_phot = 3631.0 * 10.0 ** (-0.4 * mval)
            mm = (lam_obs_um[good] >= l0) & (lam_obs_um[good] <= l1)
            if np.sum(mm) > 30:
                f_sp = float(np.median(fn_spec[mm]))
                if f_sp > 0:
                    ratios.append(f_phot / f_sp)
    spec_scale = float(np.median(ratios)) if ratios else 1.0
    fn_spec = fn_spec * spec_scale

    keep_sp = lam_obs_um[good] <= 0.92
    lr_sp = lr_spec[keep_sp]
    fn_sp = np.maximum(fn_spec[keep_sp], 0.0)
    sp_min, sp_max = float(lr_sp[0]), float(lr_sp[-1])

    lr_nir = np.array([p[0] for p in nir_pts]) / (1.0 + z0)
    fn_nir = np.array([p[1] for p in nir_pts])
    red_m = lr_nir > sp_max
    lr_full = np.concatenate([lr_sp, lr_nir[red_m]])
    fn_full = np.concatenate([fn_sp, fn_nir[red_m]])

    z_grid = np.linspace(1.50, 4.20, 136)
    ebv_grid = np.linspace(0.0, 0.50, 21)
    inv10 = 1.0 / (OBS_E10 ** 2)
    inv05 = 1.0 / (OBS_E05 ** 2)
    f9 = np.append(OBS_F, [w1_obs[0], w2_obs[0]])
    iv9_10 = 1.0 / (np.append(OBS_E10, [w1_obs[1], w2_obs[1]]) ** 2)
    inv10_find = 1.0 / (FIND_E10 ** 2)

    best = {"chi2_7_10pct": 1e9}
    best_nodust = 1e9
    best_find = 1e9
    in_box = False

    for z in z_grid:
        if (0.869 / (1.0 + z)) < sp_min or (2.125 / (1.0 + z)) > lr_full[-1]:
            continue
        lr_w = fw / (1.0 + z)
        f_base = np.interp(lr_w, lr_full, fn_full, left=fn_full[0], right=fn_full[-1])
        f_base = np.where(lr_w < 0.0912, 0.0, f_base)
        k_w = np.interp(lr_w, SMC_LAM, SMC_K)
        att = 10.0 ** (-0.4 * ebv_grid[:, None] * k_w[None, :])
        m7 = (f_base[None, :] * att) @ wgt_mat.T

        r087 = m7[:, 1] / np.maximum(m7[:, 3], 1e-30)
        r106 = m7[:, 2] / np.maximum(m7[:, 3], 1e-30)
        r213 = m7[:, 3] / np.maximum(m7[:, 6], 1e-30)
        if np.any((r087 < 0.04) & (r213 >= 0.75)):
            in_box = True

        num = np.sum(m7 * (OBS_F * inv10)[None, :], axis=1)
        den = np.sum((m7 ** 2) * inv10[None, :], axis=1)
        s = np.maximum(0.0, num / np.maximum(den, 1e-30))
        c7 = np.sum(((s[:, None] * m7 - OBS_F[None, :]) ** 2) * inv10[None, :], axis=1)

        # Also check finding photometry (x71y47)
        nf = np.sum(m7 * (FIND_F * inv10_find)[None, :], axis=1)
        df = np.sum((m7 ** 2) * inv10_find[None, :], axis=1)
        sf_v = np.maximum(0.0, nf / np.maximum(df, 1e-30))
        c7f = float(np.min(np.sum(((sf_v[:, None] * m7 - FIND_F[None, :]) ** 2) * inv10_find[None, :], axis=1)))
        if c7f < best_find:
            best_find = c7f

        if float(c7[0]) < best_nodust:
            best_nodust = float(c7[0])

        ie = int(np.argmin(c7))
        val = float(c7[ie])
        if val < best["chi2_7_10pct"]:
            m7b = m7[ie]
            s5 = max(0.0, float(np.sum(m7b * OBS_F * inv05) / max(np.sum(m7b**2 * inv05), 1e-30)))
            c5 = float(np.sum(((s5 * m7b - OBS_F) ** 2) * inv05))
            fw1 = float(np.interp(3.353/(1+z), lr_full, fn_full) * 10**(-0.4*ebv_grid[ie]*np.interp(3.353/(1+z), SMC_LAM, SMC_K)) * s[ie])
            fw2 = float(np.interp(4.603/(1+z), lr_full, fn_full) * 10**(-0.4*ebv_grid[ie]*np.interp(4.603/(1+z), SMC_LAM, SMC_K)) * s[ie])
            c9 = float(np.sum(((np.append(s[ie]*m7b, [fw1, fw2]) - f9)**2) * iv9_10))
            best = {
                "z_fit": round(float(z), 3),
                "ebv": round(float(ebv_grid[ie]), 3),
                "chi2_7_10pct": round(val, 2),
                "chi2_7_5pct": round(c5, 2),
                "chi2_9_10pct": round(c9, 2),
                "f087_pred_nJy": round(float(s[ie] * m7b[1]), 1),
                "f087_f129": round(float(r087[ie]), 4),
                "f106_f129": round(float(r106[ie]), 3),
                "f129_f213": round(float(r213[ie]), 3),
            }

    if best["chi2_7_10pct"] > 1e8:
        return None
    return {
        "sdss": dr16_row.get("SDSS"),
        "pmf": f"{int(dr16_row['Plate']):04d}-{int(dr16_row['MJD']):05d}-{int(dr16_row['Fiber']):04d}",
        "source": source_tag,
        "z_orig": round(float(z0), 4),
        "nir_src": nir_src,
        "z_minus_j_ab": z_minus_j,
        "star_blend_flag": star_blend,
        "spec_scale": round(spec_scale, 3),
        "z_fit": best["z_fit"],
        "ebv_fit": best["ebv"],
        "chi2_7_10pct": best["chi2_7_10pct"],
        "chi2_7_5pct": best["chi2_7_5pct"],
        "chi2_9_10pct": best["chi2_9_10pct"],
        "chi2_7_finding_10pct": round(best_find, 2),
        "chi2_7_nodust_10pct": round(best_nodust, 2),
        "f087_pred_nJy": best["f087_pred_nJy"],
        "f087_f129": best["f087_f129"],
        "f106_f129": best["f106_f129"],
        "f129_f213": best["f129_f213"],
        "in_color_box": in_box,
        "sp_class": sp_class,
    }


def verify_j1503_redshift(spec_1503, spec_1154, dr16_1503, fw, wgt_mat, w1_obs, w2_obs):
    """Confirm J1503+1042 is an extragalactic z~1.35-1.50 FeLoBAL (not zPipe=6.33 or a star)."""
    def load_lf(p):
        z = np.load(p, allow_pickle=False)
        return np.asarray(z["wavelength"], dtype=np.float64), np.asarray(z["flux"], dtype=np.float64), np.asarray(z["ivar"], dtype=np.float64)

    l1, f1, iv1 = load_lf(spec_1503)
    l2, f2, iv2 = load_lf(spec_1154)
    # Cross-correlate J1503 against canonical FeLoBAL J1154+0300 (z=1.465) over rest 1900-3700 A
    g2 = np.linspace(1900.0, 3700.0, 1800)
    lr2 = l2 / (1.0 + 1.465)
    m2 = (lr2 >= 1800) & (lr2 <= 3800) & (iv2 > 0)
    s2 = np.interp(g2, lr2[m2], f2[m2])
    s2 = (s2 - np.mean(s2)) / np.std(s2)
    best_r, best_z = -1.0, 1.5
    m1 = iv1 > 0
    for z in np.linspace(1.25, 1.75, 501):
        s1 = np.interp(g2, l1[m1] / (1.0 + z), f1[m1])
        s1 = (s1 - np.mean(s1)) / np.std(s1)
        r = float(np.mean(s1 * s2))
        if r > best_r:
            best_r, best_z = r, float(z)

    # Check continuum SNR blueward of putative z=6.33 Lya (8910 A): 6500-8500 A & 6000-6250 A window
    m_65_85 = (l1 >= 6500) & (l1 <= 8500) & (iv1 > 0)
    snr_65_85 = float(np.median(f1[m_65_85] * np.sqrt(iv1[m_65_85])))
    m_60_62 = (l1 >= 6000) & (l1 <= 6250) & (iv1 > 0)
    snr_60_62 = float(np.median(f1[m_60_62] * np.sqrt(iv1[m_60_62])))

    # Query Gaia DR3 parallax & proper motion
    ra, dec = sf(dr16_1503["RAJ2000"]), sf(dr16_1503["DEJ2000"])
    rg = requests.get(
        VIZ_URL,
        params={"-source": "I/355/gaiadr3", "-c": f"{ra} {dec}", "-c.rs": "3",
                "-out": "Source,Plx,e_Plx,pmRA,e_pmRA,pmDE,e_pmDE,Gmag"},
        timeout=15,
    )
    grows = parse_vizier_tsv(rg.text)
    gaia = grows[0] if grows else {}

    # Check sensitivity of Roman 7-band chi2 to z_0 = z_xcorr (1.345) vs z_vis (1.500)
    refit_xcorr = fit_real_spectrum_plus_jhk(spec_1503, dr16_1503, "j1503_z_xcorr", fw, wgt_mat, w1_obs, w2_obs, z_override=best_z)
    w1_w2 = round(sf(dr16_1503["W1mag"]) - sf(dr16_1503["W2mag"]), 3)
    return {
        "xcorr_r_vs_J1154": round(best_r, 3),
        "z_xcorr": round(best_z, 4),
        "snr_6500_8500A": round(snr_65_85, 1),
        "snr_6000_6250A": round(snr_60_62, 1),
        "wise_W1_minus_W2_vega": w1_w2,
        "gaia_plx_mas": f"{gaia.get('Plx','')}±{gaia.get('e_Plx','')}",
        "gaia_pm_masyr": f"({gaia.get('pmRA','')}±{gaia.get('e_pmRA','')}, {gaia.get('pmDE','')}±{gaia.get('e_pmDE','')})",
        "fit_at_z_xcorr": {
            "z_fit": refit_xcorr["z_fit"], "ebv": refit_xcorr["ebv_fit"],
            "chi2_7_10pct": refit_xcorr["chi2_7_10pct"], "chi2_7_5pct": refit_xcorr["chi2_7_5pct"],
        } if refit_xcorr else None,
    }


def measure_archives(cache_dir):
    """Measure CFHT MegaPipe u/g/r/i, full-depth unWISE neo11 W1/W2, and WSA UHSDR3 J/K."""
    rows_out = []
    # 1. CFHT MegaPipe via CADC SODA (5 stacks in parallel)
    cfht_stacks = [
        ("CFHT_u",  0.37, 1600, "cadc:CFHTSG/G010.155.880+19.865.U.fits", 1.30),
        ("CFHT_g",  0.48, 5043, "cadc:CFHTSG/MegaPipe.293.219.G.MP9401.fits", 1.34),
        ("CFHT_r",  0.63, 3106, "cadc:CFHTSG/MegaPipe.293.219.R.MP9601.fits", 1.12),
        ("CFHT_i",  0.77, 1221, "cadc:CFHTSG/MegaPipe.293.219.I.MP9702.fits", 1.15),
        ("CFHT_i2", 0.77,  400, "cadc:CFHTSG/G010.155.880+19.865.I2.fits", 1.14),
    ]
    c_star = SkyCoord(155.539694 * u.deg, 19.451635 * u.deg)  # Gaia/LS star 12.3" away

    def one_cfht(item):
        band, lam, expt, cid, ac_def = item
        fp = download_cached(
            "https://ws.cadc-ccda.hia-iha.nrc-cnrc.gc.ca/caom2ops/sync",
            Path(cache_dir) / "cfht" / f"{band}.fits",
            params={"ID": cid, "CIRCLE": f"{RA} {DEC} 0.015"},
            timeout=45,
        )
        with fits.open(fp) as h:
            img = np.array(h[0].data, dtype=np.float64)
            hdr = h[0].header
            wcs = WCS(hdr, naxis=2)
        zp = float(hdr.get("PHOTZP", 30.0))
        ps = float(np.hypot(wcs.pixel_scale_matrix[0, 0], wcs.pixel_scale_matrix[1, 0]) * 3600.0)
        xc, yc = [float(v) for v in wcs.world_to_pixel(COORD)]
        yy, xx = np.mgrid[:img.shape[0], :img.shape[1]]
        rp = 1.0 / ps
        im0 = img - float(np.nanmedian(img[img != 0]))
        rng = np.random.default_rng(99)
        aps = []
        for _ in range(600):
            rx = rng.uniform(rp + 5, img.shape[1] - rp - 5)
            ry = rng.uniform(rp + 5, img.shape[0] - rp - 5)
            m = ((xx - rx)**2 + (yy - ry)**2) <= rp**2
            if np.all(np.isfinite(im0[m])) and np.all(img[m] != 0):
                aps.append(float(np.sum(im0[m])))
        aps = np.array(aps)
        med = float(np.median(aps))
        sig = float(1.4826 * np.median(np.abs(aps - med)))
        tgt = float(np.sum(im0[((xx - xc)**2 + (yy - yc)**2) <= rp**2]) - med)
        xs, ys = [float(v) for v in wcs.world_to_pixel(c_star)]
        f1 = float(np.sum(im0[((xx - xs)**2 + (yy - ys)**2) <= (1.0 / ps)**2]))
        f2 = float(np.sum(im0[((xx - xs)**2 + (yy - ys)**2) <= (2.0 / ps)**2]))
        ac = (f2 / f1) if (band != "CFHT_u" and f1 > 0 and f2 > 0) else ac_def
        adu_to_njy = 3631e9 * 10.0 ** (-0.4 * zp)
        fnjy, enjy = tgt * ac * adu_to_njy, sig * ac * adu_to_njy
        return {
            "survey": "CFHT MegaPipe (CADC)", "band": band, "lam_um": lam, "exptime_s": expt,
            "flux_nJy": round(fnjy, 1), "err_nJy": round(enjy, 1), "snr": round(fnjy / enjy, 2),
            "limit_2sig_AB": round(float(-2.5 * np.log10(2.0 * enjy * 1e-9 / 3631.0)), 2),
            "limit_3sig_AB": round(float(-2.5 * np.log10(3.0 * enjy * 1e-9 / 3631.0)), 2),
            "notes": f"r=1.0\" forced phot, ac={ac:.2f}, ZP={zp:.1f}",
        }

    with concurrent.futures.ThreadPoolExecutor(max_workers=5) as ex:
        rows_out.extend(list(ex.map(one_cfht, cfht_stacks)))

    # 2. Full-depth unWISE neo11 W1/W2 (PSF-deblended vs LS DR10 Tractor neighbors within 35")
    # Download static LS DR10 Tractor brick 1555p195 directly from NERSC (fast, reliable)
    ls_brick = download_cached(
        "https://portal.nersc.gov/cfs/cosmo/data/legacysurvey/dr10/south/tractor/155/tractor-1555p195.fits",
        Path(cache_dir) / "tractor-1555p195.fits",
        timeout=45,
    )
    ls_rows = []
    with fits.open(ls_brick) as hdul_t:
        tr = hdul_t[1].data
        m_box = (
            (tr["ra"] >= RA - 0.03) & (tr["ra"] <= RA + 0.03)
            & (tr["dec"] >= DEC - 0.03) & (tr["dec"] <= DEC + 0.03)
            & (tr["brick_primary"] == True)
        )
        for row in tr[m_box]:
            ls_rows.append({
                "ra": float(row["ra"]), "dec": float(row["dec"]),
                "type": str(row["type"]).strip(),
                "flux_w1": float(row["flux_w1"]), "flux_w2": float(row["flux_w2"]),
            })
    c_ls = SkyCoord([r["ra"] for r in ls_rows] * u.deg, [r["dec"] for r in ls_rows] * u.deg)
    seps = COORD.separation(c_ls).arcsec

    neo11_path = download_cached(
        f"https://www.legacysurvey.org/viewer/fits-cutout?ra={RA}&dec={DEC}&size=100&layer=unwise-neo11&pixscale=2.75",
        Path(cache_dir) / "unwise_neo11.fits",
        timeout=30,
    )
    w_res = {}
    with fits.open(neo11_path) as hdul:
        cube = np.array(hdul[0].data, dtype=np.float64)
        wcs_w = WCS(hdul[0].header, naxis=2)
    ny, nx = cube.shape[1], cube.shape[2]
    xc, yc = [float(v) for v in wcs_w.world_to_pixel(COORD)]
    yy, xx = np.mgrid[:ny, :nx]
    src_xy = np.array([[float(v) for v in wcs_w.world_to_pixel(c)] for c in c_ls])

    for bidx, bname, lam, sig_init in [(0, "W1", 3.35, 0.93), (1, "W2", 4.60, 0.99)]:
        img = cube[bidx]
        med0 = float(np.median(img))
        mad0 = float(1.4826 * np.median(np.abs(img - med0)))
        im = img - float(np.median(img[np.abs(img - med0) < 3 * mad0]))
        fkey = f"flux_{bname.lower()}"
        star_idx = [i for i, r in enumerate(ls_rows) if r["type"] == "PSF" and 12 < seps[i] < 95 and (r[fkey] or 0) > 6.0]
        ratios = []
        for i in star_idx:
            sx, sy = src_xy[i]
            if 6 < sx < nx - 6 and 6 < sy < ny - 6:
                m = ((xx - sx)**2 + (yy - sy)**2) <= 3.5**2
                g = np.exp(-0.5 * ((xx[m] - sx)**2 + (yy[m] - sy)**2) / sig_init**2)
                amp = float(np.sum(im[m] * g) / np.sum(g * g))
                if amp > 0:
                    ratios.append(float(ls_rows[i][fkey]) / amp)
        nmgy_per_amp = float(np.median(ratios))
        near_idx = [i for i in range(len(ls_rows)) if seps[i] < 35.0]
        fit_m = ((xx - xc)**2 + (yy - yc)**2) <= (25.0 / 2.75)**2
        cols_x = [np.exp(-0.5 * ((xx[fit_m] - xc)**2 + (yy[fit_m] - yc)**2) / sig_init**2)]
        for i in near_idx:
            sx, sy = src_xy[i]
            cols_x.append(np.exp(-0.5 * ((xx[fit_m] - sx)**2 + (yy[fit_m] - sy)**2) / sig_init**2))
        cols_x.append(np.ones(int(np.sum(fit_m))))
        X = np.column_stack(cols_x)
        beta, _, _, _ = np.linalg.lstsq(X, im[fit_m], rcond=None)
        cov = np.linalg.inv(X.T @ X)
        deblend = float(np.sqrt(cov[0, 0] * np.sum(cols_x[0] ** 2)))
        rng = np.random.default_rng(123)
        blanks = []
        for _ in range(1500):
            rx, ry = rng.uniform(8, nx - 8), rng.uniform(8, ny - 8)
            if np.min(np.hypot(src_xy[:, 0] - rx, src_xy[:, 1] - ry)) < 4.5:
                continue
            m = ((xx - rx)**2 + (yy - ry)**2) <= 3.5**2
            g = np.exp(-0.5 * ((xx[m] - rx)**2 + (yy[m] - ry)**2) / sig_init**2)
            blanks.append(float(np.sum(im[m] * g) / np.sum(g * g)))
            if len(blanks) >= 250:
                break
        blanks = np.array(blanks)
        emp_sig = float(1.4826 * np.median(np.abs(blanks - np.median(blanks)))) * deblend
        fnjy = float(beta[0] * nmgy_per_amp * 3631.0)
        enjy = float(emp_sig * nmgy_per_amp * 3631.0)
        w_res[bname] = (fnjy, enjy)
        rows_out.append({
            "survey": "unWISE neo11", "band": bname, "lam_um": lam, "exptime_s": "",
            "flux_nJy": round(fnjy, 1), "err_nJy": round(enjy, 1), "snr": round(fnjy / enjy, 2),
            "limit_2sig_AB": round(float(-2.5 * np.log10(2.0 * enjy * 1e-9 / 3631.0)), 2),
            "limit_3sig_AB": round(float(-2.5 * np.log10(3.0 * enjy * 1e-9 / 3631.0)), 2),
            "notes": f"PSF-deblended vs {len(near_idx)} LS DR10 neighbors within 35\"",
        })

    # 3. WSA UHSDR3 J/K 5-sigma coverage & depth check
    uhs_html = Path(cache_dir) / "wsa_uhsdr3.html"
    if not uhs_html.exists():
        ru = requests.post(
            "http://wsa.roe.ac.uk:8080/wsa/WSASQL",
            data={
                "database": "UHSDR3", "formaction": "freeform",
                "sqlstmt": (f"SELECT TOP 500 ra, dec, jAperMag3, jAperMag3Err, kAperMag3, kAperMag3Err "
                            f"FROM uhsSource WHERE dec BETWEEN {DEC-0.08} AND {DEC+0.08} "
                            f"AND ra BETWEEN {RA-0.08} AND {RA+0.08}"),
                "rows": "500", "timeout": "25", "format": "HTML", "compress": "NONE",
            },
            timeout=30,
        )
        ru.raise_for_status()
        uhs_html.write_text(ru.text)
    trs = re.findall(r"<tr[^>]*>(.*?)</tr>", uhs_html.read_text(), re.I | re.S)
    jm5, km5 = [], []
    min_sep = 999.0
    for tr in trs[1:]:
        tds = [re.sub(r"<[^>]+>", "", td).strip() for td in re.findall(r"<td[^>]*>(.*?)</td>", tr, re.I | re.S)]
        if len(tds) < 7:
            continue
        try:
            sep = COORD.separation(SkyCoord(float(tds[1]) * u.deg, float(tds[2]) * u.deg)).arcsec
            min_sep = min(min_sep, sep)
            jm, je, km, ke = float(tds[3]), float(tds[4]), float(tds[5]), float(tds[6])
            if 10 < jm < 25 and 0.15 < je < 0.25:
                jm5.append(jm)
            if 10 < km < 25 and 0.15 < ke < 0.25:
                km5.append(km)
        except Exception:
            pass
    for band, lam, vals, ab_off in [("UHS_J", 1.25, jm5, 0.938), ("UHS_K", 2.20, km5, 1.900)]:
        m5 = float(np.median(vals)) + ab_off if vals else np.nan
        rows_out.append({
            "survey": "WSA UHSDR3 (UKIRT)", "band": band, "lam_um": lam, "exptime_s": "",
            "flux_nJy": "", "err_nJy": "", "snr": "",
            "limit_2sig_AB": "", "limit_3sig_AB": round(m5 + 0.55, 2) if np.isfinite(m5) else "",
            "notes": f"Covered; blank at target (nearest={min_sep:.1f}\"); 5sig={m5:.2f} AB",
        })
    return rows_out, w_res["W1"], w_res["W2"]


def main():
    if len(sys.argv) != 2:
        sys.exit(f"Usage: {sys.argv[0]} CACHE_DIR")
    cache_dir = Path(sys.argv[1])
    cache_dir.mkdir(parents=True, exist_ok=True)
    out_dir = Path(__file__).resolve().parent

    print("1. Downloading official Roman SCA01 effective-area curve...", flush=True)
    fw, wgt_mat = load_sca01_weights(cache_dir)

    print("2. Measuring CFHT MegaPipe u/g/r/i, unWISE neo11 W1/W2, and WSA UHSDR3 J/K...", flush=True)
    arch_rows, w1_obs, w2_obs = measure_archives(cache_dir)
    arch_csv = out_dir / "archive_limits.csv"
    with arch_csv.open("w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=list(arch_rows[0].keys()))
        w.writeheader()
        w.writerows(arch_rows)

    print("3. Fetching SDSS DR16Q (0.7<=z<=2.6) quasars with real UKIDSS/2MASS JHK...", flush=True)
    dr16_rows = fetch_dr16q_jhk_sample(cache_dir)
    print(f"   Unique DR16Q+JHK quasars fetched: {len(dr16_rows)}", flush=True)
    n_tested, bb_hits = broadband_prescreen(dr16_rows, fw, wgt_mat)
    print(f"   BAL/UV-drop quasars screened on all 7 bands: {n_tested} (broadband chi2<25: {len(bb_hits)})", flush=True)

    # Assemble candidate pool: top 30 broadband + top 15 nodust + top 15 known BAL + ALL 200 parent top200
    pmf_tags = {}
    def add_pmf(pmf, tag):
        if pmf and pmf not in pmf_tags:
            pmf_tags[pmf] = tag

    for _, _, _, pmf, _ in bb_hits[:30]:
        add_pmf(pmf, "sweep_top30")
    for _, _, _, pmf, _ in sorted(bb_hits, key=lambda x: x[1])[:15]:
        add_pmf(pmf, "sweep_nodust")
    for _, _, is_bal, pmf, _ in [h for h in bb_hits if h[2]][:15]:
        add_pmf(pmf, "sweep_bal")
    for pmf in load_parent_top200_pmfs():
        add_pmf(pmf, "parent_top200")

    existing_by_pmf = {
        f"{int(r['Plate']):04d}-{int(r['MJD']):05d}-{int(r['Fiber']):04d}": r
        for r in dr16_rows if r.get("Plate") and r.get("MJD") and r.get("Fiber")
    }
    phot_map = fetch_missing_dr16q_by_pmf(list(pmf_tags.keys()), existing_by_pmf, cache_dir)
    jhk_pmfs = [p for p in pmf_tags if p in phot_map and has_real_jhk(phot_map[p])]
    print(f"4. Fetching real SDSS-DR17 / BOSS-DR17 1D spectra via SPARCL for {len(jhk_pmfs)} JHK-covered candidates...", flush=True)
    spec_paths = fetch_sdss_spectra_sparcl(jhk_pmfs, phot_map, cache_dir)
    print(f"   Retrieved {len(spec_paths)} / {len(jhk_pmfs)} SDSS/BOSS DR17 1D spectra.", flush=True)

    fitted = []
    for pmf, sp in spec_paths.items():
        res = fit_real_spectrum_plus_jhk(sp, phot_map[pmf], pmf_tags[pmf], fw, wgt_mat, w1_obs, w2_obs)
        if res is not None:
            fitted.append(res)
    fitted.sort(key=lambda x: x["chi2_7_10pct"])

    refit_csv = out_dir / "felobal_refit.csv"
    with refit_csv.open("w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=list(fitted[0].keys()))
        w.writeheader()
        w.writerows(fitted)

    # Verify J1503+1042 redshift directly from spectrum + Gaia DR3 + WISE
    j1503_check = verify_j1503_redshift(
        spec_paths["5480-56001-0028"], spec_paths["4765-55674-0082"],
        phot_map["5480-56001-0028"], fw, wgt_mat, w1_obs, w2_obs,
    )

    genuine = [x for x in fitted if not x["star_blend_flag"]]
    blends = [x for x in fitted if x["star_blend_flag"]]
    print("\n=== SUMMARY ===")
    print(f"DR16Q+JHK fetched: {len(dr16_rows)} | BAL/UV-drop screened: {n_tested} | real SDSS+JHK refitted: {len(fitted)} ({len(genuine)} genuine, {len(blends)} star-blend flagged)")
    print(f"Genuine chi2_7(10%) < 8: {sum(x['chi2_7_10pct'] < 8 for x in genuine)} | < 10: {sum(x['chi2_7_10pct'] < 10 for x in genuine)} | in color box (F087/F129<0.04 & F129/F213>=0.75): {sum(x['in_color_box'] for x in genuine)}")
    print("\nTop 10 overall (blends flagged):")
    for r in fitted[:10]:
        fl = "BLEND" if r["star_blend_flag"] else "CLEAN"
        print(f"  [{fl}] {r['sdss']} ({r['pmf']}, {r['source']}) z0={r['z_orig']} {r['nir_src']} z-J={r['z_minus_j_ab']} | z={r['z_fit']} ebv={r['ebv_fit']} chi2(10%)={r['chi2_7_10pct']} (5%={r['chi2_7_5pct']}, find={r['chi2_7_finding_10pct']}) F087={r['f087_pred_nJy']}nJy F087/129={r['f087_f129']} F129/213={r['f129_f213']} box={r['in_color_box']}")
    print("\nTop 5 GENUINE (non-blend) FeLoBALs:")
    for r in genuine[:5]:
        print(f"  {r['sdss']} ({r['pmf']}, {r['source']}) z0={r['z_orig']} {r['nir_src']} | z={r['z_fit']} ebv={r['ebv_fit']} chi2(10%)={r['chi2_7_10pct']} (5%={r['chi2_7_5pct']}, find={r['chi2_7_finding_10pct']}, nodust={r['chi2_7_nodust_10pct']}) F087={r['f087_pred_nJy']}nJy F129/213={r['f129_f213']}")
    print("\nJ1503+1042 (5480-56001-0028) redshift verification:")
    for k, v in j1503_check.items():
        print(f"  {k}: {v}")
    print("\nArchival limits:")
    for r in arch_rows:
        print(f"  {r['survey']:22s} {r['band']:7s} ({r['lam_um']} um): flux={r['flux_nJy']}±{r['err_nJy']} nJy | 3sig>{r['limit_3sig_AB']} AB | {r['notes']}")
    print(f"\nWrote {refit_csv} ({refit_csv.stat().st_size} bytes) and {arch_csv} ({arch_csv.stat().st_size} bytes)")


if __name__ == "__main__":
    main()
