"""Repeat the image measurements for both galaxies from public cutouts (about 9 MB).

Usage: python3 measure.py [cutout_folder]
Needs numpy, scipy, astropy and requests.
"""

import sys

import numpy as np

from radiolib import TARGET, SkyCoord, beam, disk_grid, fetch, noise, read, response, ring_grid, sample

folder = sys.argv[1] if len(sys.argv) > 1 else "cutouts"
vlass = [f"v{i}{e}" for i in (0, 1) for e in (1, 2, 3)]
fetch(folder, vlass + ["broad_mom0", "broad_emom0", "cont0"])

for i, galaxy in enumerate(("NGC 3621", "NGC 7250")):
    flux, rms, control = [], [], []
    for e in (1, 2, 3):
        a, h, w = read(folder, f"v{i}{e}")

        def point(sky):
            return 1e6 * sample(a, w, sky) / response(w, h, sky)

        flux.append(point(TARGET[i])[0])
        control.append(point(disk_grid(i)))
        rms.append(noise(control[-1])[2])
        print(f"{galaxy} VLASS {h['DATE-OBS'][:10]}: {flux[-1]:+.1f} +- {rms[-1]:.1f} uJy/beam")
        if (i, e) == (0, 1):
            known = SkyCoord(169.56044884, -32.85809225, unit="deg")
            print(f"  catalogued source: {point(known)[0]:.0f} of 4672 uJy")
    weight = np.array(rms) ** -2.0
    weight /= weight.sum()
    n, _, s = noise(weight @ np.array(control))
    print(f"{galaxy} VLASS stack: {weight @ flux:+.2f} +- {s:.2f} uJy/beam from {n} controls, 3 sigma {3 * s:.1f}")

value = []
for name in ("broad_mom0", "broad_emom0"):
    a, h, w = read(folder, name)
    x, y = np.rint(w.world_to_pixel(TARGET[0])).astype(int)
    value.append(a[y, x])
print(f"CO(2-1): {value[0]:.3f} +- {value[1]:.3f} K km/s in a {beam(h)[0]:.2f} arcsec beam")
a, h, w = read(folder, "cont0")
n, _, s = noise(1e6 * sample(a, w, ring_grid(0)))
print(f"224 GHz continuum: {1e6 * sample(a, w, TARGET[0])[0]:+.1f} +- {s:.1f} uJy/beam, 3 sigma {3 * s:.1f}")
