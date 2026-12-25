"""Run python3 presentation.py [--gif] in this directory.
Use Python 3.12, NumPy, pandas, Matplotlib, Pillow, Astropy, SciPy and requests.
"""

import hashlib
import sys
from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
from astropy.io import fits
from astropy.wcs import WCS
from PIL import Image
from scipy.ndimage import gaussian_filter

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


def colorfield(path):
    data, h = fits.getdata(path, header=True)
    w = WCS(h, naxis=2)
    assert data.shape == (3, 512, 512) and h["BANDS"] == "grz"
    assert w.pixel_scale_matrix[0, 0] < 0 < w.pixel_scale_matrix[1, 1]
    assert (
        max(abs(w.pixel_scale_matrix[0, 1]), abs(w.pixel_scale_matrix[1, 0])) < 1.0e-10
    )
    g, r, z = [
        gaussian_filter(np.nan_to_num(b - np.nanmedian(b)) * k, 0.78)
        for b, k in zip(data, [2.07, 1.13, 0.67])
    ]
    rgb = np.stack([z, 0.8 * r + 0.1 * (g + z), g], axis=-1)
    lev = np.maximum(0.0001, rgb.mean(axis=-1, keepdims=True))
    rgb = rgb * np.arcsinh(18 * lev) / lev / np.arcsinh(18 * 2.25)
    return Image.fromarray(
        (255 * np.clip(rgb[::-1] + [0.024, 0.037, 0.068], 0, 1)).astype("uint8")
    ), w


import requests


def make_field(name, place):
    url, digest = fields[name]
    p = Path(name + ".fits")
    if not p.exists():
        r = requests.get(url, timeout=90)
        r.raise_for_status()
        assert hashlib.sha256(r.content).hexdigest() == digest
        p.write_bytes(r.content)
    assert hashlib.sha256(p.read_bytes()).hexdigest() == digest
    img, w = colorfield(p)
    x, y = w.all_world2pix([place], 0)[0]
    u, v = (x + 0.5) / 512, 1 - (y + 0.5) / 512
    assert 0 < u < 1 and 0 < v < 1
    print(name, "crosshair", round(u, 6), round(v, 6))
    file = Path(name + ".webp")
    for q in [91, 85, 79, 74, 67]:
        img.save(file, quality=q, method=6)
        if file.stat().st_size <= 149000:
            break
    assert file.stat().st_size <= 149000


fields = {
    "tic": (
        "https://www.legacysurvey.org/viewer/fits-cutout?ra=68.27588128&dec=-24.01330655&pixscale=0.83&layer=ls-dr10&size=512&bands=grz",
        "f609dbd00543d921a29b581565ee1658d36fbaf3b901e76c47074d482635e333",
    )
}
make_field("tic", (68.27588128, -24.01330655))
q = pd.read_csv("results/pairs.csv")
r = pd.read_csv("results/raw.csv")
events = r.query("kind=='A'").merge(q, on=["sector", "cycle"], validate="1:1")
assert len(events) == len(q) == 17
assert np.allclose(events.center - events.t_B, events.free, atol=1e-7, rtol=0)
groups = [
    ("2018", [5]),
    ("2020", [32]),
    ("2025–26", [98]),
    ("2026", [106, 107, 108, 109]),
]
med = np.array([q.loc[q.sector.isin(s), "free"].median() for _, s in groups])
off = (med - med[1]) * 1440
assert round(off[3], 2) == 23.66
colors = [ice, accent, pink, gold]
frames = []
for active in [3, 0, 1, 2]:
    tag, subset = groups[active]
    fig = plt.figure(figsize=(8.5, 8.5), facecolor=bg)
    textat(fig, 0.052, 0.938, "The second eclipse shifts", 24, base, True)
    textat(fig, 0.052, 0.87, "TIC 178938417     /     TESS", 15, dim)
    textat(fig, 0.95, 0.87, "+23.66 min since 2020", 16, gold, True, "right")
    ax = graph(
        fig,
        [0.126, 0.535, 0.814, 0.268],
        (-80, 100),
        (-1.01, 0.085),
        [-60, -30, 0, 30, 60, 90],
        [0, -0.4, -0.8],
    )
    tx = np.linspace(-80, 100, 640)
    for ix in dict.fromkeys([1, active]):
        group = events[events.sector.isin(groups[ix][1])]
        hz = group.width_min.median() / 2
        y = (
            -group.ppm.median()
            * 1e-4
            * np.exp(-np.log(2) * abs((tx - off[ix]) / hz) ** group["shape"].median())
        )
        ax.plot(tx, y, color=colors[ix], lw=3.3, ls="--" if ix != active else "-")
        ax.axvline(off[ix], color=colors[ix], alpha=0.4, lw=1.4)
    ax.set_ylabel("Flux change (%)", color=dim, fontsize=13)
    ax.text(
        0.95,
        0.18,
        tag,
        fontsize=18,
        weight="bold",
        color=colors[active],
        ha="right",
        transform=ax.transAxes,
    )
    textat(
        fig, 0.53, 0.45, "Minutes from the 2020 median gap", 15, dim, False, "center"
    )
    textat(fig, 0.052, 0.365, "17 measured eclipse pairs", 17, base, True)
    note(fig, 0.943, 0.365, "Bars show medians")
    ax = graph(
        fig,
        [0.126, 0.124, 0.814, 0.20],
        (-0.55, 3.55),
        (-7, 36),
        range(4),
        [0, 10, 20, 30],
    )
    ax.set_xticklabels([k for k, _ in groups])
    ax.set_ylabel("Delay (min)", color=dim, fontsize=13)
    ax.axhline(0, color=accent, ls="--", lw=1)
    for ix, (_, sectors) in enumerate(groups):
        vals = (q.loc[q.sector.isin(sectors), "free"].to_numpy() - med[1]) * 1440
        col = colors[ix]
        if ix == active:
            ax.axvspan(ix - 0.39, ix + 0.39, color=col, alpha=0.12)
        ax.scatter(
            ix + np.linspace(-0.22, 0.22, len(vals)), vals, s=59, c=col, zorder=4, ec=bg
        )
        ax.plot(ix + np.array([-0.31, 0.31]), [off[ix]] * 2, color=col, lw=3)
    textat(
        fig,
        0.53,
        0.034,
        "Top panel uses fitted profiles aligned on the first eclipse.",
        13,
        dim,
        False,
        "center",
    )
    frames.append(capture(fig))
movie("eclipse-timing", frames, [2400, 1650, 1850, 1650])
