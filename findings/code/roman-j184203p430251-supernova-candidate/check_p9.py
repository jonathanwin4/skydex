#!/usr/bin/env python3
"""Check a new source in 2MASX J18420309+4302529 from public files only.

1. Photometry and position in two Roman WFI F146 exposures (program 1087, 2026-10-09).
2. The same spot in Legacy Surveys DR9 g, r, z images (2016-2017): the Roman image is blurred to
   ground sharpness, scaled to the galaxy, and a point source is fitted on top. The spread of the
   same fit at control spots on the galaxy disk is the error.

Needs: numpy scipy astropy asdf gwcs lz4 requests. Downloads about 420 MB into --data.
"""
import argparse, io, json, os
import numpy as np, requests, asdf
from astropy.io import fits
from scipy.ndimage import gaussian_filter, map_coordinates

RA, DEC = 280.514174, 43.047614
S3 = "https://stpubdata.s3.amazonaws.com/roman/public/1087/L2/"
EXPOSURES = ["r0108701001001001016_0001_wfi18_f146_cal.asdf", "r0108701001001001016_0002_wfi18_f146_cal.asdf"]
LEGACY = "https://www.legacysurvey.org/viewer/cutout.fits"
SEEING = {"g": 1.56, "r": 1.53, "z": 1.11}  # DR9 Tractor psfsize at this position, arcsec
NJY_PER_NMGY = 3630.78


def fetch(name, folder):
    path = os.path.join(folder, name)
    if not os.path.exists(path):
        with requests.get(S3 + name, stream=True, timeout=120) as r:
            r.raise_for_status()
            with open(path + ".part", "wb") as f:
                for block in r.iter_content(1 << 20):
                    f.write(block)
        os.rename(path + ".part", path)
    return path


def roman_stamp(path, half=12.0, step=0.1):
    """Resample one exposure (nJy per arcsec^2) on a north-up, east-left grid centred on the source."""
    with asdf.open(path) as f:
        r = f["roman"]
        wcs, meta = r["meta"]["wcs"], r["meta"]
        inv = wcs.get_transform("world", "detector") if hasattr(wcs, "get_transform") else None
        x0, y0 = [float(v) for v in wcs.invert(RA, DEC)]
        xi, yi, h = int(round(x0)), int(round(y0)), 160
        cut = np.array(r["data"][yi - h:yi + h + 1, xi - h:xi + h + 1], float)
        dq = np.array(r["dq"][yi - h:yi + h + 1, xi - h:xi + h + 1])
        mjysr = float(getattr(meta["photometry"]["conversion_megajanskys"], "value", meta["photometry"]["conversion_megajanskys"]))
        when = str(meta["exposure"]["start_time"])
        t = np.arange(-half, half + step / 2, step)
        north, west = np.meshgrid(t, t, indexing="ij")
        ra = RA - west / 3600 / np.cos(np.radians(DEC))
        dec = DEC + north / 3600
        px, py = wcs.invert(ra.ravel(), dec.ravel())
    cut = cut * mjysr * 23504.43  # MJy/sr -> nJy/arcsec^2
    good = np.isfinite(cut) & ((dq & 1) == 0)
    fill = np.where(good, cut, np.nan)
    med = np.nanmedian(fill)
    fill = np.where(good, cut, med)
    im = map_coordinates(fill, [np.asarray(py) - (yi - h), np.asarray(px) - (xi - h)], order=1).reshape(ra.shape)
    return im, t, when, (x0, y0)


def aperture(im, t, radius=0.275, ring=(0.7, 1.2)):
    y, x = np.meshgrid(t, t, indexing="ij")
    r = np.hypot(x, y)
    an = (r > ring[0]) & (r < ring[1])
    A = np.c_[np.ones(an.sum()), x[an], y[an]]
    c = np.linalg.lstsq(A, im[an], rcond=None)[0]
    net = im - (c[0] + c[1] * x + c[2] * y)
    px = (t[1] - t[0]) ** 2
    noise = 1.48 * np.median(np.abs(net[an] - np.median(net[an])))
    w = np.exp(-r ** 2 / 2 / 0.08 ** 2) * (r < 0.3) * np.clip(net, 0, None)
    return net[r < radius].sum() * px, noise * px * np.sqrt((r < radius).sum()) * 1.5, (w * x).sum() / w.sum(), (w * y).sum() / w.sum()


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--data", default="data")
    a = ap.parse_args()
    os.makedirs(a.data, exist_ok=True)
    out = {"ra_deg": RA, "dec_deg": DEC, "roman": [], "legacy": {}}
    stamps = []
    for name in EXPOSURES:
        im, t, when, pix = roman_stamp(fetch(name, a.data))
        f, e, dx, dy = aperture(im, t)
        stamps.append(im)
        out["roman"].append(dict(exposure=name, start=when, detector_xy=[round(v, 1) for v in pix], flux_njy_0p275as=round(f), error=round(e), offset_west_as=round(dx, 3), offset_north_as=round(dy, 3)))
    im = np.mean(stamps, 0)
    y, x = np.meshgrid(t, t, indexing="ij")
    r = np.hypot(x, y)
    # total flux: aperture correction for the F146 point-spread function (0.275 arcsec holds 79% of the light of 14 stars in the first exposure)
    total = np.mean([q["flux_njy_0p275as"] for q in out["roman"]]) / 0.79
    out["roman_total_njy"], out["roman_ab_mag"] = round(total), round(31.4 - 2.5 * np.log10(total), 2)
    ring = (r > 0.45) & (r < 1.0)
    c = np.linalg.lstsq(np.c_[np.ones(ring.sum()), x[ring], y[ring]], im[ring], rcond=None)[0]
    galaxy = np.where(r < 0.45, c[0] + c[1] * x + c[2] * y, im)  # Roman image without the new source
    galaxy -= np.median(galaxy)
    k = np.argmax(np.where(r < 9, gaussian_filter(galaxy, 2), -1e9))
    nx, ny = x.flat[k], y.flat[k]
    out["nucleus_offset_as"] = dict(west=round(float(nx), 2), north=round(float(ny), 2))
    n, pix = 100, 0.2
    q = requests.get(LEGACY, params=dict(ra=RA, dec=DEC, layer="ls-dr9-north", pixscale=pix, size=n, bands="grz"), timeout=120)
    q.raise_for_status()
    cube = fits.open(io.BytesIO(q.content))[0].data.astype(float) * NJY_PER_NMGY
    s = (np.arange(n) - (n - 1) / 2) * pix
    yy, xx = np.meshgrid(s, s, indexing="ij")
    for b, D in zip("grz", cube):
        sg = SEEING[b] / 2.355
        M = map_coordinates(gaussian_filter(galaxy, sg / 0.1), [yy / 0.1 + (len(t) - 1) / 2, xx / 0.1 + (len(t) - 1) / 2], order=1, mode="nearest")

        def fit(px, py, extra=0.0):
            R = np.hypot(xx - px, yy - py)
            m = R < 2.2
            u, v = xx[m] - px, yy[m] - py
            P = np.exp(-R[m] ** 2 / 2 / sg ** 2) * pix ** 2 / (2 * np.pi * sg ** 2)
            A = np.c_[P, M[m], M[m] * u, M[m] * v, np.ones(m.sum()), u, v]
            return np.linalg.lstsq(A, D[m] + extra * P, rcond=None)[0][0]

        control = []
        for ang in np.linspace(0, 2 * np.pi, 60, endpoint=False):
            for scale in (0.85, 1.0, 1.15):
                R0 = np.hypot(nx, ny / 0.5) * scale
                px, py = nx + R0 * np.cos(ang), ny + 0.5 * R0 * np.sin(ang)
                if np.hypot(px, py) > 2.4 and max(abs(px), abs(py)) < 7:
                    control.append(fit(px, py))
        out["legacy"][b] = dict(flux_njy=round(fit(0, 0)), control_mean=round(float(np.mean(control))), control_sd=round(float(np.std(control))), n_control=len(control), flux_with_fake_source_njy=round(fit(0, 0, total)))
    print(json.dumps(out, indent=1))
    json.dump(out, open("results.json", "w"), indent=1)


if __name__ == "__main__":
    main()
