"""J-band limit on 12 January 2008. Downloads one 52 MB image and 2MASS stars. Usage: python3 cpapir_j.py [folder]"""

import csv
import io
import sys
from pathlib import Path

import numpy as np
import requests
from astropy.io import fits
from astropy.wcs import WCS

NAME = "C080111_IBIS20S_181_dec13_J_SCIRED.fits"
RA, DEC = 169.553735, -32.828286
folder = Path(sys.argv[1] if len(sys.argv) > 1 else "cutouts")
folder.mkdir(exist_ok=True)
if not (folder / NAME).exists():
    r = requests.get("https://ws.cadc-ccda.hia-iha.nrc-cnrc.gc.ca/raven/files/cadc:OMM/" + NAME, timeout=300)
    r.raise_for_status()
    (folder / NAME).write_bytes(r.content)
query = (f"SELECT ra,dec,j_m FROM fp_psc WHERE CONTAINS(POINT('ICRS',ra,dec),CIRCLE('ICRS',{RA},{DEC},0.17))=1 "
         "AND j_m>11 AND j_m<15.5")
r = requests.get("https://irsa.ipac.caltech.edu/TAP/sync", params={"QUERY": query, "FORMAT": "csv"}, timeout=60)
stars = np.array([[float(q[k]) for k in ("ra", "dec", "j_m")] for q in csv.DictReader(io.StringIO(r.text))])

d, h = fits.getdata(folder / NAME, header=True)
d, w, scale = d.astype(float), WCS(h), 0.8


def aperture(x, y):
    """1.5 arcsec aperture minus the median of a 6 to 10 arcsec ring."""
    x0, y0, n = round(float(x)), round(float(y)), 15
    s = d[y0 - n:y0 + n + 1, x0 - n:x0 + n + 1]
    v, u = np.mgrid[y0 - n:y0 + n + 1, x0 - n:x0 + n + 1]
    r = np.hypot(u - x, v - y) * scale
    return np.sum(np.clip((1.5 - r) / scale + 0.5, 0, 1) * (s - np.nanmedian(s[(r > 6) & (r < 10)])))


found = []
for (x, y), m in zip(np.transpose(w.all_world2pix(stars[:, 0], stars[:, 1], 0)), stars[:, 2]):
    x0, y0 = round(float(x)), round(float(y))
    if not (20 < x0 < d.shape[1] - 20 and 20 < y0 < d.shape[0] - 20):
        continue
    s = d[y0 - 7:y0 + 8, x0 - 7:x0 + 8]
    j, i = np.unravel_index(np.nanargmax(s), s.shape)
    j, i = np.clip([j, i], 2, 12)
    p = np.clip(s[j - 2:j + 3, i - 2:i + 3] - np.median(s), 0, None)
    v, u = np.mgrid[j - 2:j + 3, i - 2:i + 3]
    cx, cy = (p * u).sum() / p.sum() + x0 - 7, (p * v).sum() / p.sum() + y0 - 7
    found.append((cx - x, cy - y, cx, cy, m))
found = np.array(found)
dx, dy = np.median(found[:, 0]), np.median(found[:, 1])
good = np.hypot(found[:, 0] - dx, found[:, 1] - dy) < 1.5
zero = np.array([m + 2.5 * np.log10(aperture(x, y)) for _, _, x, y, m in found[good]])
zp = np.nanmedian(zero)
tx, ty = np.array(w.all_world2pix(RA, DEC, 0)) + [dx, dy]
rng = np.random.default_rng(0)
control = []
for _ in range(400):
    r, t = rng.uniform(4, 40) / scale, rng.uniform(0, 2 * np.pi)
    control.append(aperture(tx + r * np.cos(t), ty + r * np.sin(t)))
lo, mid, hi = np.nanpercentile(control, [16, 50, 84])
sigma = (hi - lo) / 2
limit = zp - 2.5 * np.log10(3 * sigma)
print(f"{good.sum()} 2MASS stars, scatter {1.48 * np.nanmedian(abs(zero - zp)):.2f} mag")
print(f"Star: {(aperture(tx, ty) - mid) / sigma:+.1f} sigma. 3 sigma limit J > {limit:.2f} Vega, M_J > {limit - 29.11 - 0.06:.1f}")
