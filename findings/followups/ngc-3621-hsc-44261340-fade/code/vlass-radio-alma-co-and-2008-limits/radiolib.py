"""Geometry, sampling and noise helpers for the VLASS and ALMA images. Fluxes are at fixed ICRS positions."""

import csv
import warnings
from pathlib import Path

import numpy as np
from astropy import units as u
from astropy.coordinates import SkyCoord
from astropy.io import fits
from astropy.stats import sigma_clip
from astropy.wcs import WCS, FITSFixedWarning
from scipy.ndimage import map_coordinates

warnings.filterwarnings("ignore", category=FITSFixedWarning)

# Index 0 is HSC 44261340 in NGC 3621, index 1 is HSC 85058936 in NGC 7250.
TARGET = [SkyCoord(169.553735, -32.828286, unit="deg"), SkyCoord(334.583555, 40.546721, unit="deg")]
CENTER = [SkyCoord("11h18m16.8s -32d48m49s"), SkyCoord("22h18m17.6s +40d33m45s")]
BAND6 = "https://almascience.eso.org/soda/sync?ID=member.uid___A001_X1284_X2775.NGC3621_sci.spw19_25_27_29.cont.I.pbcor.fits&CIRCLE=169.553735+-32.828286+0.01"
CADC = "https://ws.cadc-ccda.hia-iha.nrc-cnrc.gc.ca/caom2ops/sync"


def fetch(folder, names):
    """Download small public cutouts that are not in the folder yet."""
    from concurrent.futures import ThreadPoolExecutor

    import requests

    folder = Path(folder)
    folder.mkdir(exist_ok=True)
    here = Path(__file__).resolve().parent
    other = here.parents[2] / "ngc-7250-hsc-85058936-fading/code/vlass-radio-focas-and-outburst-limits"
    url = {r["dataset"]: r["url"] for d in (here, other) for r in csv.DictReader((d / "products.csv").open())}

    def one(name):
        path = folder / (name + ".fits")
        if path.exists():
            return
        if name.startswith("v"):
            i = int(name[1])
            par = {"ID": "nrao:VLASS/" + url[name].split("/")[-1],
                   "CIRCLE": f"{TARGET[i].ra.deg} {TARGET[i].dec.deg} {[0.042, 0.034][i]}"}
            r = requests.get(CADC, params=par, timeout=90)
        else:
            r = requests.get(BAND6 if name == "cont0" else url[name], timeout=90)
        r.raise_for_status()
        path.write_bytes(r.content)

    with ThreadPoolExecutor(4) as pool:
        list(pool.map(one, names))


def read(folder, name):
    a, h = fits.getdata(Path(folder) / (name + ".fits"), header=True)
    return a.squeeze().astype(float), h, WCS(h).celestial


def offsets(i, dx, dy):
    return TARGET[i].spherical_offsets_by(np.asarray(dx) * u.arcsec, np.asarray(dy) * u.arcsec)


def disk_grid(i):
    """5 arcsec grid inside the RC3 optical ellipse, without the nucleus and the target."""
    p, q = np.mgrid[-140:141:5, -140:141:5].reshape(2, -1)
    a = 3 * 10 ** [2.09, 1.24][i]
    b = a * 10 ** (-[0.24, 0.34][i])
    pa = np.deg2rad([159, 157][i])
    dx, dy = TARGET[i].spherical_offsets_to(CENTER[i])
    x = p * np.sin(pa) + q * np.cos(pa) + dx.arcsec
    y = p * np.cos(pa) - q * np.sin(pa) + dy.arcsec
    keep = ((p / a) ** 2 + (q / b) ** 2 < 1) & (np.hypot(x, y) > 10) & (np.hypot(p, q) > 8)
    keep &= np.hypot(x, y) < [114, 107][i]
    return offsets(i, x[keep], y[keep])


def ring_grid(i, step=2.5, lo=4, hi=25):
    x, y = np.mgrid[-14:15, -14:15].reshape(2, -1) * step
    r = np.hypot(x, y)
    keep = (r >= lo) & (r <= hi)
    return offsets(i, x[keep], y[keep])


def sample(a, w, sky, order=3):
    x, y = w.world_to_pixel(sky)
    xy = [np.atleast_1d(y), np.atleast_1d(x)]
    val = map_coordinates(np.nan_to_num(a), xy, order=order, cval=np.nan)
    val[map_coordinates(np.isfinite(a).astype(float), xy, order=1) < 0.999] = np.nan
    return val


def noise(a):
    """Count, median and standard deviation after 3 sigma clipping."""
    x = sigma_clip(a[np.isfinite(a)], sigma=3, maxiters=5).compressed()
    return len(x), np.median(x), np.std(x, ddof=1)


def beam(h):
    return np.array([h["BMAJ"] * 3600, h["BMIN"] * 3600, h["BPA"]])


def response(w, h, sky):
    """Interpolation response to a unit point source at each pixel phase."""
    x, y = map(np.atleast_1d, w.world_to_pixel(sky))
    p, q = np.mgrid[-8:9, -8:9]
    major, minor, pa = beam(h)
    t = np.deg2rad(pa)
    dx = (q[:, :, None] - x % 1) * h["CDELT1"] * 3600
    dy = (p[:, :, None] - y % 1) * h["CDELT2"] * 3600
    z = np.exp(-4 * np.log(2) * (((dx * np.sin(t) + dy * np.cos(t)) / major) ** 2
                                 + ((dx * np.cos(t) - dy * np.sin(t)) / minor) ** 2))
    return np.array([map_coordinates(m, [[8 + yy % 1], [8 + xx % 1]], order=3)[0]
                     for m, xx, yy in zip(np.moveaxis(z, -1, 0), x, y)])
