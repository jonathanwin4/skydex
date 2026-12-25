"""Run python3 presentation.py [--gif] in this directory.
Use Python 3.12, NumPy, pandas, Matplotlib, Pillow, Astropy, SciPy and requests.
Restore the SPHEREx cutouts with archive.py first.
"""

import hashlib
import sys
from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
from astropy.io import fits
from astropy.wcs import WCS
from matplotlib.colors import LinearSegmentedColormap
from matplotlib.patches import Arc
from PIL import Image
from scipy.ndimage import map_coordinates

bg = "#060c18"
base = "#f3f8ff"
dim = "#b2c5df"
accent = "#66edda"
gold = "#ffc16c"
pink = "#ec93ca"
ice = "#7ab6ff"


def capture(fig):
    fig.canvas.draw()
    frame = Image.fromarray(np.asarray(fig.canvas.buffer_rgba())[:, :, :3].copy())
    plt.close(fig)
    return frame


def movie(name, frames, ms):
    kwargs = dict(save_all=True, append_images=frames[1:], duration=ms, loop=0)
    path = Path(name + ".webp")
    for q in (88, 80, 72, 64, 54, 46):
        frames[0].save(path, quality=q, method=5, **kwargs)
        if path.stat().st_size <= 149000:
            break
    print(path, q, path.stat().st_size)
    assert path.stat().st_size <= 149000 and Image.open(path).n_frames == len(frames)
    if "--gif" in sys.argv:
        frames[0].save(name + ".gif", disposal=1, **kwargs)


def textat(fig, x, y, label, size=16, c=base, bold=False, ha="left"):
    fig.text(
        x,
        y,
        label,
        fontsize=size,
        color=c,
        weight="bold" if bold else "normal",
        ha=ha,
        va="center",
    )


def box(fig, coords, color="#0e1a2e"):
    ax = fig.add_axes(coords, facecolor=color)
    for s in ax.spines.values():
        s.set_visible(False)
    ax.set_xticks([])
    ax.set_yticks([])
    return ax


def graph(fig, rect, xlim, ylim, xt, yt):
    ax = box(fig, rect)
    ax.set(xlim=xlim, ylim=ylim)
    ax.set_xticks(xt)
    ax.set_yticks(yt)
    ax.tick_params(length=0, color=dim, labelcolor=dim, pad=7, labelsize=13)
    ax.set_axisbelow(True)
    ax.grid(color="#223751", lw=0.85)
    return ax


def note(fig, x, y, s, col=dim, size=14):
    textat(fig, x, y, s, size, col, False, "right")


q = pd.read_csv("target.csv")
m = pd.read_csv("checksums.csv").set_index("file")
summary = pd.read_csv("summary.csv")
# Use the same matched pair sets as the detector 1 photometry.
triplets = [q[(q.d == 1) & (q.i == 0) & (q.j == v)] for v in [1, 2]]


def stack(files):
    fields = []
    north, west = np.mgrid[-59.5:59.5:120j, -59.5:59.5:120j]
    ra = 23.294458 - west / 3600 / np.cos(np.deg2rad(30.454083))
    dec = 30.454083 + north / 3600
    for file in files:
        assert hashlib.sha256(Path(file).read_bytes()).hexdigest() in (
            m.loc[file, "original_sha256"],
            m.loc[file, "slim_sha256"],
        )
        with fits.open(file, memmap=False) as f:
            assert f[1].header["DETECTOR"] == 1
            w = WCS(f[1].header)
            x, y = w.all_world2pix(ra, dec, 0)
            a = f[1].data.astype(float)
            valid = (
                ((f[2].data.astype(int) & ~(1 << 21)) == 0)
                & (f[3].data > 0)
                & np.isfinite(f[3].data)
                & np.isfinite(a)
            )
            a[~valid] = np.nan
            field = map_coordinates(a, [y, x], order=1, cval=np.nan)
            fields.append(field - np.nanmedian(field))
    final = np.nanmedian(np.stack(fields), axis=0)
    assert np.isfinite(final).all()
    return final


assert all(len(t) == 19 for t in triplets)
# A single display of the first visit uses the unique baseline exposures.
sets = [sorted(set(triplets[0].file1) | set(triplets[1].file1))] + [
    sorted(set(t.file2)) for t in triplets
]
maps = [stack(f) for f in sets]
maps = [np.arcsinh(frame / 0.10) for frame in maps]
bounds = np.nanpercentile(maps, [0.1, 99.9])
print("limits", bounds, "exposures", list(map(len, sets)))
frames = []
cols = [ice, accent, gold]
labels = ["Jul–Aug 2025", "Dec 2025–Jan 2026", "Jul–Aug 2026"]
cmap = LinearSegmentedColormap.from_list(
    "ir", ["#05091a", "#2b2254", "#8e477f", "#e68062", "#ffd591", "#fffae6"]
)
for idx in range(3):
    fig = plt.figure(figsize=(12, 6.5), facecolor=bg, dpi=89)
    textat(fig, 0.036, 0.913, "Infrared light in M33", 23, base, True)
    textat(fig, 0.036, 0.839, "SPHEREx     /     " + labels[idx], 16, cols[idx], True)
    a = box(fig, [0.036, 0.171, 0.408, 0.636])
    a.imshow(
        maps[idx],
        origin="lower",
        extent=[-60, 60, -60, 60],
        interpolation="nearest",
        cmap=cmap,
        vmin=bounds[0],
        vmax=bounds[1],
    )
    for ang in (45, 135, 225, 315):
        a.add_patch(
            Arc((0, 0), 34, 34, theta1=ang - 17, theta2=ang + 17, color=accent, lw=1.9)
        )
    a.plot([-54, -24], [-52, -52], color=base, lw=2)
    a.text(-39, -48, "30″", ha="center", color=base, fontsize=13)
    textat(
        fig,
        0.036,
        0.108,
        f"{len(sets[idx])} exposures    ·    0.74–1.11 μm",
        15,
        base,
        True,
    )
    textat(fig, 0.036, 0.051, "Median stack    /    north up, east left", 14, dim)
    textat(fig, 0.504, 0.913, "Change by wavelength", 22, base, True)
    textat(fig, 0.504, 0.839, "Relative to the first visit", 15, dim)
    p = graph(
        fig,
        [0.576, 0.26, 0.38, 0.49],
        (-0.55, 4.55),
        (-0.11, 0.48),
        range(5),
        [-0.1, 0, 0.1, 0.2, 0.3, 0.4],
    )
    p.set_xticklabels(["0.9", "1.4", "2.0", "3.1", "4.1"])
    p.axhline(0, color=base, lw=1)
    p.set_ylabel("Brightening (mag)", color=dim, size=13)
    for j in [1, 2]:
        z = summary[
            (summary["i"] == 0) & (summary.j == j) & (summary.d <= 5)
        ].sort_values("d")
        assert len(z) == 5
        p.bar(
            np.arange(5) + (-0.19 if j == 1 else 0.19),
            -z.change,
            0.34,
            color=cols[j],
            alpha=1 if j == idx else 0.26,
        )
    textat(fig, 0.767, 0.15, "Band centres (μm, approximate)", 14, dim, False, "center")
    textat(fig, 0.5, 0.067, "■  Winter 2025–26", 14, accent, True)
    textat(fig, 0.753, 0.067, "■  Summer 2026", 14, gold, True)
    frames.append(capture(fig))
movie("infrared-visits", frames, [1700, 2350, 2350])
