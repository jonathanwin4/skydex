"""Make the four clean north-up stamps from the CFHT FITS cutouts in frames.csv.
Use python blink.py FITS_DIRECTORY OUTPUT_DIRECTORY. No automatic downloads.
"""
import csv
import hashlib
import sys
import warnings
from datetime import datetime, timedelta, timezone
from pathlib import Path

import numpy as np
from astropy.io import fits
from astropy.wcs import FITSFixedWarning, WCS
from PIL import Image
from scipy.ndimage import gaussian_filter, map_coordinates

BASE = Path(__file__).resolve().parent
RA, DEC, SIDE = 318.936600, -16.896750, 9.0
COS = np.cos(np.radians(DEC))


def read(name):
    with (BASE / name).open(newline='') as f:
        return list(csv.DictReader(f))


def project(wcs, plate, sky):
    # Gaia field-star correction to the cutout header WCS, zero-based pixels.
    xy = wcs.all_world2pix(sky, 0)
    mat = np.array([float(plate[k]) for k in ("offset_x", "offset_y", "dx_dx",
                                               "dy_dx", "dx_dy", "dy_dy")]).reshape(3, 2)
    return xy + mat[0] + xy @ mat[1:]


def field(file, meta, plate, obs):
    content = file.read_bytes()
    if hashlib.sha256(content).hexdigest() != meta["sha256"]:
        # CADC can regenerate the Java FITS timestamp in the SIMPLE comment.
        if not content[:44].endswith(b"Java FITS: ") or \
                hashlib.sha256(content[:44] + content[72:]).hexdigest() != plate["stable_sha256"]:
            raise ValueError(f"Check the original cutout for {file.name}")
    data, header = fits.getdata(file, header=True)
    start = datetime(1858, 11, 17, tzinfo=timezone.utc) + timedelta(days=header["MJD-OBS"])
    middle = start + timedelta(seconds=header["EXPTIME"] / 2)
    epoch = datetime.fromisoformat(obs["utc"].replace("Z", "+00:00"))
    if abs((middle - epoch).total_seconds()) > 0.002:
        raise ValueError("Check the exposure midpoint")
    with warnings.catch_warnings():
        warnings.simplefilter("ignore", FITSFixedWarning)
        wcs = WCS(header).celestial
    ra, dec = float(obs["RA_deg"]), float(obs["Dec_deg"])
    measured = project(wcs, plate, np.array([[ra, dec]]))[0]
    recorded = [float(plate["centroid_x"]), float(plate["centroid_y"])]
    if np.linalg.norm(measured - recorded) > 0.001:
        raise ValueError("Centroid and plate disagree")
    # One fixed celestial grid for all exposures, north up and east left.
    y, x = np.indices((512, 512), dtype=float)
    north, west = SIDE * (0.5 - (y + .5) / 512), SIDE * ((x + .5) / 512 - .5)
    world = np.column_stack((RA - west.ravel() / (3600 * COS), DEC + north.ravel() / 3600))
    xy = project(wcs, plate, world)
    x0, y0 = np.floor(xy.min(axis=0)).astype(int) - 13
    x1, y1 = np.ceil(xy.max(axis=0)).astype(int) + 14
    pixels = data[y0:y1, x0:x1].astype(float)
    if not np.isfinite(pixels).all():
        raise ValueError("Unexpected missing pixels")
    smooth = gaussian_filter(pixels, sigma=1.35)
    background = np.median(smooth)
    scatter = 1.4826 * np.median(np.abs(smooth - background))
    sample = map_coordinates((smooth - background) / scatter, (xy - [x0, y0]).T[::-1],
                             order=1, mode="constant", cval=np.nan)
    return sample.reshape(west.shape)


def main(folder, out):
    out.mkdir(exist_ok=True, parents=True)
    obs = {r['id']: r for r in read('observations.csv') if r['candidate'] == 'J-B6419F'}
    frames = {r['frame']: r for r in read('frames.csv') if r['candidate'] == 'J-B6419F'}
    for plate in read('plates.csv'):
        k = plate['id']
        r = obs[k]
        a = field(folder / (k + '.fits'), frames[k], plate, r)
        if not np.isfinite(a).all():
            raise ValueError(k)
        b = np.clip((a + 1.8) / 7., 0., 1.)
        Image.fromarray(np.rint(255 * b).astype('uint8')).save(out / (k + '.webp'), lossless=True, method=6)
        # Predicted location in normalized screen coordinates from the ITF residual.
        x = .5 + ((RA - float(r['RA_deg'])) * COS * 3600 + float(r['itf_only_E_as'])) / SIDE
        y = .5 + ((DEC - float(r['Dec_deg'])) * 3600 + float(r['itf_only_N_as'])) / SIDE
        print(k, round(x, 6), round(y, 6))


if __name__ == '__main__':
    main(Path(sys.argv[1]), Path(sys.argv[2]))
