#!/usr/bin/env python3
"""Measure the transient at RA 254.25948, Dec +34.17845 in public Roman visit images, on two dates.

For each filter it downloads a few single-visit L3 mosaics from 2026-10-15 (program 1093) and from
2026-10-28/29 (program 1009), places the source with the sky coordinates stored in each file, and
measures it and every other compact source within 20 arcsec in the same way.

Needs: numpy scipy asdf gwcs lz4, requests.
"""
import argparse, json, os
import numpy as np, requests, asdf
from scipy.ndimage import gaussian_filter, maximum_filter

RA, DEC = 254.259478, 34.178450
CELL = "253p34x48y68"
S3 = "https://stpubdata.s3.amazonaws.com/roman/public/{p}/L3/r0{p}_p_v{v}_{c}_{f}_coadd.asdf"
MJY_SR_TO_NJY_AS2 = 23504.43
# share of a star's light inside the 0.176 arcsec aperture, from bright unsaturated stars in the same tile
IN_APERTURE = dict(f062=.76, f087=.73, f106=.70, f129=.68, f146=.65, f158=.64, f184=.565, f213=.53)


def fetch(url, folder):
    path = os.path.join(folder, url.rsplit("/", 1)[1])
    if not os.path.exists(path):
        with requests.get(url, stream=True, timeout=120) as r:
            r.raise_for_status()
            with open(path + ".part", "wb") as f:
                for b in r.iter_content(1 << 20):
                    f.write(b)
        os.rename(path + ".part", path)
    return path


def cutout(path, half=380):
    with asdf.open(path) as f:
        r = f["roman"]
        x, y = [float(v) for v in r["meta"]["wcs"].invert(RA, DEC)]
        xi, yi = int(round(x)), int(round(y))
        d = np.full((2 * half + 1, 2 * half + 1), np.nan)
        x0, y0 = xi - half, yi - half
        a = np.asarray(r["data"][max(0, y0):yi + half + 1, max(0, x0):xi + half + 1], float)
        d[max(0, -y0):max(0, -y0) + a.shape[0], max(0, -x0):max(0, -x0) + a.shape[1]] = a
    d[d == 0] = np.nan
    return d * MJY_SR_TO_NJY_AS2 * 0.055 ** 2, x - xi + half, y - yi + half


def phot(im, x, y, radius=3.2):
    xi, yi, h = int(round(x)), int(round(y)), 21
    if min(xi, yi) < h or xi + h >= im.shape[1] or yi + h >= im.shape[0]:
        return np.nan
    a = im[yi - h:yi + h + 1, xi - h:xi + h + 1]
    yy, xx = np.mgrid[-h:h + 1, -h:h + 1]
    r = np.hypot(xx - (x - xi), yy - (y - yi))
    ring = (r > 12) & (r < 20) & np.isfinite(a)
    return float(np.nansum((a - np.median(a[ring])) * np.clip(radius + .5 - r, 0, 1))) if ring.sum() > 200 else np.nan


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--data", default="data")
    ap.add_argument("--filters", default="f087,f129,f146,f158")
    ap.add_argument("--visits", type=int, default=5)
    ap.add_argument("--list", default=os.path.join(os.path.dirname(os.path.abspath(__file__)), "visits.json"))
    a = ap.parse_args()
    os.makedirs(a.data, exist_ok=True)
    V, out = json.load(open(a.list)), {}
    rng = np.random.default_rng(0)
    for f in a.filters.split(","):
        S = {}
        for when in ("early", "late"):
            c = [cutout(fetch(S3.format(p=p, v=v, c=CELL, f=f), a.data)) for p, v in V[f][when][:a.visits]]
            S[when] = np.nanmedian([q[0] for q in c], 0)
            tx, ty = c[0][1:]
        fe = {}
        for when, im in S.items():
            blank = [phot(im, *rng.uniform(40, im.shape[0] - 40, 2)) for _ in range(500)]
            m = np.nanmedian(blank)
            fe[when] = (phot(im, tx, ty) / IN_APERTURE[f], 1.48 * np.nanmedian(np.abs(np.array(blank) - m)) / IN_APERTURE[f])
        g = gaussian_filter(np.nan_to_num(S["late"] - np.nanmedian(S["late"])), 1.2)
        peaks = np.argwhere((g == maximum_filter(g, 15)) & (g > 0))
        ratio = []
        for y, x in peaks:
            l, e = phot(S["late"], x, y), phot(S["early"], x, y)
            if np.hypot(x - tx, y - ty) > 6 and l / IN_APERTURE[f] > 15 * fe["late"][1] and l < 3e5:
                ratio.append(l / e)
        ratio = np.array([q for q in ratio if np.isfinite(q)])
        out[f] = dict(early_njy=round(fe["early"][0]), early_err=round(fe["early"][1]), late_njy=round(fe["late"][0]), late_err=round(fe["late"][1]), ratio=round(fe["late"][0] / fe["early"][0], 2),
                      comparison_sources=len(ratio), comparison_median_ratio=round(float(np.median(ratio)), 3), comparison_scatter=round(float(1.48 * np.median(np.abs(ratio - np.median(ratio)))), 3))
        print(f, json.dumps(out[f]), flush=True)
    json.dump(out, open("results.json", "w"), indent=1)


if __name__ == "__main__":
    main()
