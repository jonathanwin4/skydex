"""Simple phase check, TIC 467261978, MAST TESSCut.

Use Python 3 with NumPy and Astropy. Run python tess_check.py /path/to/downloads
to read the downloaded per-sector ZIPs. Pass --fetch to retrieve missing ZIPs.
Results go to standard output in CSV format. See TESS.md.
"""
from pathlib import Path
import argparse
import csv
import io
import sys
import urllib.request
import zipfile

import numpy as np

EPOCH = 59000.19413089
SPACING = 0.4199259637661
SECTORS = (15, 16, 17, 24, 55, 56, 57, 75, 76, 77, 82, 83, 84)
ENDPOINT = 'https://mast.stsci.edu/tesscut/api/v0.1/astrocut'
POSITION = 'ra=307.79754638671875&dec=60.5964241027832'


def read_cutout(folder, sector, fetch):
    from astropy.io import fits
    side = 11 if sector in (15, 24, 55, 76, 83) else 7
    url = f'{ENDPOINT}?{POSITION}&sector={sector}&x={side}&y={side}&units=px'
    path = folder / f's{sector}.zip'
    if not path.exists() and fetch:
        with urllib.request.urlopen(url, timeout=180) as resp:
            payload = resp.read(64 * 1024**2)
        if not zipfile.is_zipfile(io.BytesIO(payload)):
            raise ValueError(f'Expected a TESSCut ZIP for sector {sector}')
        with path.open('xb') as f:
            f.write(payload)
    with zipfile.ZipFile(path) as z:
        files = [n for n in z.namelist() if n.endswith('.fits')]
        if len(files) != 1:
            raise ValueError(f'Expected exactly one FITS in {path}, found {files}')
        with fits.open(io.BytesIO(z.read(files[0])), memmap=False) as hdus:
            data = hdus[1].data
            good = data['QUALITY'] == 0
            return (np.array(data['TIME'][good], dtype=float),
                    np.array(data['FLUX'][good], dtype=float))


def light_curve(time, pixels):
    # Use the central seven pixels on each axis for all sectors.
    c = pixels.shape[1] // 2
    p = pixels[:, c-3:c+4, c-3:c+4].astype(float)
    m = np.isfinite(time) & np.isfinite(p).all(axis=(1, 2))
    p = p[m]
    time = time[m].astype(float)
    y, x = np.indices((7, 7))
    r2 = (x-3.5)**2 + (y-3.5)**2
    sky = np.median(p[:, r2 > 2.3**2], axis=1)
    aperture = np.exp(-0.5*r2/0.85**2)
    loss = ((sky[:, None, None] - p) * aperture).sum(axis=(1, 2))

    def reliable(series):
        d = abs(series-np.median(series))
        return d <= 10 * 1.4826 * np.median(d)

    keep = reliable(sky) & reliable(loss)
    # Coarse time only. TIME is in TESS days. The fixed term accounts for
    # TT-UTC. We do not need precise target-dependent light travel times here.
    t = time[keep] + 56999.5 - 69.184/86400
    return t, loss[keep]


def events(t, loss, offset=0.0):
    u = (t-EPOCH)/SPACING - offset
    n = np.rint(u).astype(int)
    ph = u-n
    rows = []
    for i in np.unique(n):
        mid = (n == i) & (abs(ph) < .038)
        left = (n == i) & (ph < -.11) & (ph > -.18)
        right = (n == i) & (ph > .11) & (ph < .18)
        if mid.any() and left.any() and right.any():
            depth = np.mean(loss[mid]) - .5*(np.mean(loss[left])+np.mean(loss[right]))
            rows.append((i, depth))
    return np.array(rows)


def summarize(s, time, pixels, details=None):
    t, loss = light_curve(time, pixels)
    a = events(t, loss)
    control = events(t, loss, .25)
    if details is not None:
        for shift, group in [(0, a), (.25, control)]:
            for cycle, depth in group:
                details.append(dict(sector=s, shift=shift, cycle=int(cycle),
                                    depth=f'{depth:.9f}'))
    odd = a[:, 0] % 2 == 1
    return dict(sector=s, cadences=len(t), cycles=len(a),
                positive=int(sum(a[:, 1] > 0)), median=round(np.median(a[:, 1]), 5),
                even_median=round(np.median(a[~odd, 1]), 5),
                odd_median=round(np.median(a[odd, 1]), 5),
                control_cycles=len(control), control_positive=int(sum(control[:, 1] > 0)),
                control_median=round(np.median(control[:, 1]), 5))


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('folder', type=Path)
    parser.add_argument('--fetch', action='store_true')
    parser.add_argument('--events', type=Path, help='Create a new per-cycle CSV')
    args = parser.parse_args()
    if args.fetch:
        args.folder.mkdir(parents=True, exist_ok=True)
    details = []
    rows = [summarize(s, *read_cutout(args.folder, s, args.fetch), details=details)
            for s in SECTORS]
    if args.events:
        with args.events.open('x', newline='') as f:
            dw = csv.DictWriter(f, fieldnames=details[0], lineterminator='\n')
            dw.writeheader()
            dw.writerows(details)
    output = csv.DictWriter(sys.stdout, fieldnames=rows[0], lineterminator='\n')
    output.writeheader()
    output.writerows(rows)


if __name__ == '__main__':
    main()
