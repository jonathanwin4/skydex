#!/usr/bin/env python3
# /// script
# requires-python = ">=3.12"
# dependencies = ["asdf>=5", "asdf-astropy", "astropy", "gwcs", "numpy", "scipy", "pyarrow", "pandas"]
# ///
"""Profile the native F158 size against faint controls in Roman program 1020.

Usage: uv run size_controls.py CACHE_DIR [--workers 6] [--output FILE]
Requires curl. An empty cache works and needs roughly 0.8 GB. The default
output is size_controls.csv alongside this script. The Gaia measurements
come from the public Legacy Surveys DR10 Tractor table.
"""

import argparse
from concurrent.futures import ProcessPoolExecutor, ThreadPoolExecutor
from contextlib import ExitStack
import csv
import os
from pathlib import Path
import subprocess
from urllib.parse import urlencode
import warnings
from xml.etree import ElementTree

# Each worker solves a small least-squares problem. Threading BLAS would
# compete with the process pool.
for variable in ("OPENBLAS_NUM_THREADS", "VECLIB_MAXIMUM_THREADS", "OMP_NUM_THREADS"):
    os.environ.setdefault(variable, "1")

import asdf
from astropy.io import fits
import numpy as np
import pandas as pd
import pyarrow.parquet as pq
from scipy.ndimage import binary_dilation, gaussian_filter, map_coordinates, spline_filter
from scipy.optimize import least_squares
from scipy.spatial import cKDTree

S3 = "https://stpubdata.s3.us-east-1.amazonaws.com"
PROGRAM = "/roman/public/1020"
L4_PREFIX = "r01020_p_v03002001"
CRDS = ("https://roman-crds.stsci.edu/unchecked_get/references/roman/"
        "roman_wfi_epsf_0364.asdf")
AREA = ("https://raw.githubusercontent.com/RomanSpaceTelescope/roman-technical-information/"
        "14a9b0c98b0da723d0f2e4c6277956183c1fdd06/roman_technical_information/data/"
        "WideFieldInstrument/Imaging/EffectiveAreas/Roman_effarea_v8_SCA01_20240301.ecsv")
TRACTOR = ("https://portal.nersc.gov/cfs/cosmo/data/legacysurvey/dr10/south/tractor/155/"
           "tractor-1555p195.fits")
DITHERS = ("0003", "0004")
BANDS = dict(f062=2, f087=7, f106=3, f129=4, f158=5, f184=6, f213=1)
TARGET = (155.541465, 19.448629)
TARGET_CELL = "156p18x53y71"
ARCSEC = np.array([np.cos(np.deg2rad(19.45)), 1.]) * 3600
RADII = np.linspace(0., .09, 61)
PIX = .11
OS = 4
VAR_STEP = .02
R_TO_SIGMA = PIX * 1.17741
MAG_FACTOR = 2.5 / np.log(10)
DIFFERENCE = np.eye(7)[:-1] - np.eye(7)[1:]
Y, X = np.mgrid[-6:7, -6:7].astype(float)
R = np.hypot(X, Y)


def fetch(url, path):
    if not path.exists():
        partial = path.with_suffix(path.suffix + ".part")
        subprocess.run(
            ["curl", "-fsSL", "--retry", "4", "--connect-timeout", "15",
             "--max-time", "240", "-o", str(partial), url], check=True,
        )
        partial.replace(path)
    return path


def fetch_many(paths, cache, threads=24):
    urls = list(dict.fromkeys(paths))
    with ThreadPoolExecutor(max_workers=threads) as pool:
        return dict(zip(urls, pool.map(
            lambda url: fetch(url, cache / url.rsplit("/", 1)[-1]), urls,
        )))


def catalog_urls():
    """List the public prompt visit catalogs, without downloading segmentations."""
    root = f"{PROGRAM}/L4/{L4_PREFIX}".lstrip("/")
    ns = {"s3": "http://s3.amazonaws.com/doc/2006-03-01/"}

    def list_band(band, obs):
        params = {"list-type": "2", "prefix": f"{root}{obs:03d}001_"}
        result = {}
        while True:
            doc = ElementTree.fromstring(subprocess.check_output(
                ["curl", "-fsSL", "--retry", "4", "--max-time", "45",
                 f"{S3}/?{urlencode(params)}"],
            ))
            for node in doc.findall("s3:Contents/s3:Key", ns):
                if node.text.endswith(f"_{band}_cat.parquet"):
                    result[node.text.split("_")[3]] = f"{S3}/{node.text}"
            token = doc.findtext("s3:NextContinuationToken", namespaces=ns)
            if token is None:
                return result
            params["continuation-token"] = token

    with ThreadPoolExecutor(max_workers=len(BANDS)) as pool:
        return dict(zip(BANDS, pool.map(lambda item: list_band(*item), BANDS.items())))


def tangent(positions):
    return np.asarray(positions) * ARCSEC


def sky(table):
    return table[["ra", "dec"]].to_numpy()


def read_f158(path):
    p = pq.ParquetFile(path)
    region = p.schema_arrow.metadata[b"roman.meta.wcsinfo.s_region"]
    corners = np.array(region.decode().split()[2:], float).reshape(-1, 2)
    table = p.read(columns=[
        "label", "ra", "dec", "aper04_flux", "aper04_flux_err", "psf_flux",
        "is_extended", "psf_flags", "warning_flags", "nn_distance",
    ]).to_pandas()
    return corners, table


def intersects(corners, lower, upper):
    return np.all(corners.max(axis=0) >= lower) and np.all(corners.min(axis=0) <= upper)


def load_legacy(path):
    with fits.open(path) as hdul:
        t = hdul[1].data
        positions = np.column_stack((t["ra"], t["dec"]))
        psf = t["type"] == "PSF"
        color = t["gaia_phot_bp_mean_mag"] - t["gaia_phot_rp_mean_mag"]
        motion2 = t["pmra"]**2*t["pmra_ivar"] + t["pmdec"]**2*t["pmdec_ivar"]
        parallax_snr = t["parallax"] * np.sqrt(t["parallax_ivar"])
        with np.errstate(invalid="ignore", divide="ignore"):
            absolute_g = t["gaia_phot_g_mean_mag"] + 5*np.log10(t["parallax"]) - 10
        gaia = ((t["ref_cat"] == "GE") & psf & ((motion2 >= 25) | (parallax_snr >= 5))
                & (color >= .8) & (color <= 3.)
                & ((parallax_snr < 5) | (absolute_g >= 3 + 1.5*color)))
        return positions, psf, positions[gaia], t["ref_id"][gaia].copy()


def select_controls(catalogs, lower, upper, wcs, legacy_xy, legacy_psf):
    tables = []
    for cell, (corners, t) in catalogs.items():
        if intersects(corners, lower, upper):
            t = t[t.psf_flux.between(800, 4000) & (t.psf_flags == 0)
                  & (t.warning_flags == 0) & (t.nn_distance > 1.5)]
            tables.append(t.assign(cell=cell))
    t = pd.concat(tables, ignore_index=True)
    coords = sky(t)
    in_box = ((coords >= lower) & (coords <= upper)).all(axis=1)
    t, coords = t[in_box].copy(), coords[in_box]
    dist, index = cKDTree(tangent(legacy_xy)).query(tangent(coords))
    t["optical_psf"] = (dist <= .6) & legacy_psf[index]
    candidate = ~t.is_extended | t.optical_psf
    t, coords = t[candidate], coords[candidate]
    on_detector = np.ones(len(t), bool)
    for w in wcs:
        xy = np.column_stack(w.invert(*coords.T))
        on_detector &= ((xy > 10) & (xy < 4078)).all(axis=1)
    t = t[on_detector].reset_index(drop=True)
    perm = np.random.default_rng(1581020).permutation(len(t))
    order = perm[np.argsort(t.cell.to_numpy()[perm] != TARGET_CELL, kind="stable")]
    # Keep the version in the target's skycell when catalog footprints overlap.
    coords = sky(t)
    selected = []
    distance_scale = np.array([.943, 1.]) * 3600
    for i in order:
        if np.linalg.norm((coords[i] - TARGET)*distance_scale) < 5:
            continue
        if selected and np.any(np.linalg.norm((coords[selected] - coords[i])*distance_scale, axis=1) < .5):
            continue
        selected.append(i)
    return t.iloc[selected].to_dict("records")


def stamp(array, xy):
    x, y = np.rint(xy).astype(int)
    return np.asarray(array[y-6:y+7, x-6:x+7])


def psf_at_position(tiles, px, py, xy):
    x, y = np.clip(xy + 4, [px[0], py[0]], [px[-1], py[-1]])
    i, j = np.clip([np.searchsorted(px, x)-1, np.searchsorted(py, y)-1], 0, 1)
    a, b = (x-px[i])/(px[i+1]-px[i]), (y-py[j])/(py[j+1]-py[j])
    return ((1-a)*(1-b)*tiles[j, i] + a*(1-b)*tiles[j, i+1]
            + (1-a)*b*tiles[j+1, i] + a*b*tiles[j+1, i+1])


def wavelength_variance(area):
    """Continuum f_nu proportional to lambda**0.4 relative to flat f_nu."""
    table = np.genfromtxt(area, delimiter=",", names=True, skip_header=17)
    wave = table["Wave"]
    weight = table["F158"] / wave
    star = np.average(wave**2, weights=weight)
    target = np.average(wave**2, weights=weight*wave**.4)
    radians_to_arcsec = 206265
    scale = 1.028e-6 * radians_to_arcsec / (2.4 * 2.35482 * PIX)
    return float(scale**2 * (target-star))


def extract(row, wcs, exposures, reference, chromatic_variance):
    data = []
    for w, (image, error, dq) in zip(wcs, exposures):
        xy = np.array(w.invert(row["ra"], row["dec"]))
        signal = stamp(image, xy).astype(float)
        sigma = stamp(error, xy).astype(float)
        flags = stamp(dq, xy)
        use = ((flags == 0) & np.isfinite(signal) & np.isfinite(sigma) & (sigma > 0))
        wide = use & ~binary_dilation(flags != 0, structure=np.ones((3, 3)))
        if not np.any(use & (R >= 5)) or np.count_nonzero(wide & (R <= 4.5)) < 40:
            return None
        background = np.median(signal[use & (R >= 5)])
        data.append((signal-background, sigma, use, wide, xy-np.rint(xy),
                     psf_at_position(*reference, xy), chromatic_variance))
    return row, data


def profile(signal, sigma, mask, phase, grid, chromatic_variance):
    good = mask & (R <= 4.5)
    x, y, data, error = X[good], Y[good], signal[good], sigma[good]
    bg_scale = np.median(error)
    flux_scale = max(np.sum(data), bg_scale*5)
    start = [1., 0., *phase]
    bounds = ([0., -20., -1.6, -1.6], [4., 20., 1.6, 1.6])

    def residual(params, var):
        flux, bg, dx, dy = params
        psf = map_coordinates(
            grid, [np.full(x.shape, var/VAR_STEP),
                   28.+OS*(y-dy), 28.+OS*(x-dx)],
            order=3, prefilter=False, mode="mirror",
        )
        return (data - flux*flux_scale*psf - bg*bg_scale)/error

    return np.array([
        2*least_squares(residual, start, bounds=bounds,
                        args=((r/R_TO_SIGMA)**2+chromatic_variance,)).cost
        for r in RADII
    ])


def profile_summary(p):
    i = int(np.argmin(p))
    return float(RADII[i]), float(p[0]-p[i]), float(p[i])


def fit_pair(job):
    row, data = job
    ordinary, expanded = [], []
    for signal, sigma, mask, wide, phase, psf, chromatic_variance in data:
        grid = spline_filter(np.stack([
            gaussian_filter(psf, OS*np.sqrt(v), mode="constant")
            for v in VAR_STEP*np.arange(61)
        ]))
        ordinary.append(profile(signal, sigma, mask, phase, grid, chromatic_variance))
        expanded.append(profile(signal, sigma, wide, phase, grid, chromatic_variance))
    for name, profiles in (("ordinary", ordinary), ("expanded", expanded)):
        row[name] = profile_summary(np.sum(profiles, axis=0))
        row[name+"_dithers"] = [profile_summary(p) for p in profiles]
    return row


def cell_photometry(cell, base, urls, files, ra_dec, tolerance=.2):
    """Nearest sources within 0.2 arcsec, as in the seven-band catalog merge."""
    flux = np.full((len(ra_dec), 7), np.nan)
    err = flux.copy()
    good = np.zeros((len(ra_dec), 7), bool)
    for j, band in enumerate(BANDS):
        if band == "f158":
            t = base
        else:
            path = files[urls[band][cell]]
            t = pq.read_table(path, columns=[
                "ra", "dec", "warning_flags", "aper04_flux", "aper04_flux_err",
            ]).to_pandas()
        if t.empty:
            continue
        dist, idx = cKDTree(tangent(sky(t))).query(tangent(ra_dec))
        chosen = t.iloc[idx]
        matched = dist <= tolerance
        flux[matched, j] = chosen.aper04_flux.to_numpy()[matched]
        err[matched, j] = chosen.aper04_flux_err.to_numpy()[matched]
        good[matched, j] = chosen.warning_flags.to_numpy()[matched] == 0
    return flux, err, good


def gaia_matches(base, gaia_xy):
    dist, idx = cKDTree(tangent(sky(base))).query(tangent(gaia_xy))
    match = base.iloc[idx]
    ok = (dist < .75) & (match.warning_flags.to_numpy() == 0) & (match.nn_distance.to_numpy() > 1.5)
    return sky(match)[ok], ok


def photometry(rows, catalogs, urls, files, gaia, ids):
    """Rebuild local Gaia and control photometry from the released L4 catalogs."""
    controls = np.array([(r["ra"], r["dec"]) for r in rows])
    best = {}
    matched = {}
    for cell, (_, base) in catalogs.items():
        if base.empty or not all(cell in urls[b] and urls[b][cell] in files for b in BANDS):
            continue
        gaia_positions, use_gaia = gaia_matches(base, gaia)
        if np.any(use_gaia):
            flux, err, good = cell_photometry(cell, base, urls, files, gaia_positions, tolerance=.3)
            with np.errstate(divide="ignore", invalid="ignore"):
                snr = flux/err
            valid = (good & np.isfinite(snr) & (err > 0) & (snr >= 10)).all(axis=1)
            for sid, f, e in zip(ids[use_gaia][valid], flux[valid], err[valid]):
                quality = (f/e).min()
                if sid not in best or quality > best[sid][0]:
                    best[sid] = (quality, f, e)
        subset = base[base.aper04_flux.between(600, 12000, inclusive="neither")]
        if subset.empty:
            continue
        dist, idx = cKDTree(tangent(sky(subset))).query(tangent(controls))
        indices = np.flatnonzero(dist < .25)
        if not len(indices):
            continue
        flux, err, _ = cell_photometry(cell, base, urls, files, sky(subset.iloc[idx[indices]]))
        for i, f, e in zip(indices, flux, err):
            loss = (cell != rows[i]["cell"], dist[i])
            if i not in matched or loss < matched[i][0]:
                matched[i] = (loss, f, e)
    anchors = np.array([(f, e) for _, f, e in best.values()])
    return anchors, matched


def colors(flux, error):
    return (-MAG_FACTOR*np.log(flux))@DIFFERENCE.T, MAG_FACTOR*error/flux


def fit_color_locus(m, xgrid):
    x = m[:, 0]
    features = np.column_stack((np.ones(len(x)), x, x**2))
    keep = np.ones(len(x), bool)
    for _ in range(3):
        coeff = np.linalg.lstsq(features[keep], m[keep, 1:], rcond=None)[0]
        residual = m[:, 1:] - features@coeff
        median = np.median(residual[keep], axis=0)
        scatter = np.maximum(.025, 1.4826*np.median(np.abs(residual[keep]-median), axis=0))
        keep = (np.abs(residual-median) < 4*scatter).all(axis=1)
    covariance = np.eye(6)*.03**2
    covariance[1:, 1:] += np.cov(residual[keep].T)
    g = np.column_stack((np.ones(len(xgrid)), xgrid, xgrid**2))
    return np.column_stack((xgrid, g@coeff)), covariance, keep


def locus_score(color, error, models, intrinsic):
    covariance = intrinsic + (DIFFERENCE*error**2)@DIFFERENCE.T
    delta = models-color
    return float(np.einsum("ni,ij,nj->n", delta, np.linalg.inv(covariance), delta).min())


def mark_locus(rows, anchors, matched):
    m, errors = colors(anchors[:, 0], anchors[:, 1])
    xgrid = np.linspace(m[:, 0].min(), m[:, 0].max(), 801)
    models, intrinsic, keep = fit_color_locus(m, xgrid)
    loo = []
    for j in np.flatnonzero(keep):
        submodel, subcov, _ = fit_color_locus(np.delete(m, j, axis=0), xgrid)
        loo.append(locus_score(m[j], errors[j], submodel, subcov))
    cutoff = max(11.0705, float(np.quantile(loo, .95)))
    for i, (_, f, e) in matched.items():
        if np.all(np.isfinite(f) & np.isfinite(e) & (e > 0) & (f >= 5*e)):
            row = rows[i]
            row["stellar_locus_chi2"] = locus_score(*colors(f, e), models, intrinsic)
            row["stellar_locus"] = row["stellar_locus_chi2"] <= cutoff
    print(f"Color locus: {len(anchors)} Gaia anchors, {keep.sum()} after clipping, cutoff {cutoff:.3f}")


def write_results(path, labels, target):
    fields = ["sample", "mask", "target_re_arcsec", "target_delta_chi2",
              "n_controls", "n_delta_chi2_at_or_above", "rank_fraction",
              "n_radius_at_or_above", "target_re_dither_0003_arcsec",
              "target_re_dither_0004_arcsec"]
    output = []
    for name, control in labels.items():
        for mask in ("ordinary", "expanded"):
            radius, delta, _ = target[mask]
            exceedances = sum(row[mask][1] >= delta for row in control)
            radius_exceedances = sum(row[mask][0] >= radius for row in control)
            rank = (1+exceedances) / (1+len(control))
            first, second = target[mask+"_dithers"]
            output.append(dict(zip(fields, [
                name, mask, f"{radius:.4f}", f"{delta:.4f}", len(control), exceedances,
                f"{rank:.6f}", radius_exceedances, f"{first[0]:.4f}", f"{second[0]:.4f}",
            ])))
            print(f"{name} / {mask}: target r_e={radius:.4f} arcsec, Δχ²={delta:.4f}, "
                  f"{exceedances}/{len(control)} controls ≥ target Δχ², rank fraction={rank:.4f}")
    with path.open("w", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=fields, lineterminator="\n")
        writer.writeheader()
        writer.writerows(output)


def main(cache, output, workers):
    cache.mkdir(parents=True, exist_ok=True)
    cal_urls = [f"{S3}{PROGRAM}/L2/r0102003002001005001_{d}_wfi01_f158_cal.asdf"
                for d in DITHERS]
    with ThreadPoolExecutor(max_workers=2) as pool:
        native = pool.submit(fetch_many, [*cal_urls, CRDS, AREA, TRACTOR], cache)
        urls = catalog_urls()
        f158 = fetch_many(urls["f158"].values(), cache)
        other = native.result()
    catalogs = {cell: read_f158(f158[url]) for cell, url in sorted(urls["f158"].items())}
    legacy_xy, optical_psf, gaia, ids = load_legacy(other[TRACTOR])
    with asdf.open(other[CRDS]) as af:
        ref = af["roman"]
        tiles = np.asarray(ref["psf"][0, 1, :, 152:209, 152:209]).reshape(3, 3, 57, 57)
        meta = ref["meta"]
        reference = (tiles.copy(), np.asarray(meta["pixel_x"]).reshape(3, 3)[0],
                     np.asarray(meta["pixel_y"]).reshape(3, 3)[:, 0])
    chromatic_variance = wavelength_variance(other[AREA])

    with ExitStack() as stack:
        wcs, corners, exposures = [], [], []
        for url in cal_urls:
            r = stack.enter_context(asdf.open(other[url]))["roman"]
            w = r["meta"]["wcs"]
            wcs.append(w)
            corners.append(np.array(w([0, 0, 4087, 4087], [0, 4087, 0, 4087])))
            exposures.append((r["data"], r["err"], np.asarray(r["dq"]) | np.asarray(r["dq2"])))
        lower = np.max(np.min(corners, axis=2), axis=0)
        upper = np.min(np.max(corners, axis=2), axis=0)
        rows = select_controls(catalogs, lower, upper, wcs, legacy_xy, optical_psf)
        target = fit_pair(extract(dict(zip(("ra", "dec"), TARGET)), wcs, exposures,
                                  reference, chromatic_variance))
        jobs = [extract(row, wcs, exposures, reference, chromatic_variance) for row in rows]
        jobs = [job for job in jobs if job is not None]

    # Only cells covering the controls or Gaia calibrators need all seven bands.
    want = []
    for cell, (corners, base) in catalogs.items():
        if base.empty or not all(cell in urls[b] for b in BANDS):
            continue
        if intersects(corners, lower, upper) or gaia_matches(base, gaia)[1].any():
            want.extend(urls[b][cell] for b in BANDS if b != "f158")
    with ThreadPoolExecutor(max_workers=1) as io:
        phot_files = io.submit(fetch_many, want, cache)
        with ProcessPoolExecutor(max_workers=workers) as pool:
            controls = list(pool.map(fit_pair, jobs))
        anchors, matched = photometry(controls, catalogs, urls, {**f158, **phot_files.result()}, gaia, ids)
    mark_locus(controls, anchors, matched)

    roman = [r for r in controls if not r["is_extended"]]
    stellar = [r for r in roman if r.get("stellar_locus", False)]
    labels = {
        "Roman point-like, F158=0.8–4 uJy": roman,
        "Roman point-like, K/M stellar locus": stellar,
        "Roman point-like, K/M stellar locus, F158=1.2–2.4 uJy":
            [r for r in stellar if 1200 <= r["psf_flux"] <= 2400],
        "Roman point-like, target skycell": [r for r in roman if r["cell"] == TARGET_CELL],
    }
    print(f"Paired fits: {len(controls)} controls, {len(rows)-len(controls)} insufficient unmasked pixels")
    write_results(output, labels, target)


if __name__ == "__main__":
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("cache", type=Path)
    p.add_argument("--workers", type=int, default=min(6, os.cpu_count() or 1))
    p.add_argument("--output", type=Path, default=Path(__file__).with_suffix(".csv"))
    args = p.parse_args()
    warnings.filterwarnings("ignore", module="asdf", category=Warning)
    main(args.cache, args.output, args.workers)
