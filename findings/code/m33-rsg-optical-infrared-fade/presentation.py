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
from astropy.time import Time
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
    "m33gal": (
        "https://www.legacysurvey.org/viewer/fits-cutout?ra=23.4621&dec=30.6008&pixscale=6.75&layer=ls-dr10&size=512&bands=grz",
        "17376e397ed1215d30e287b1e3b3cc433df166d8735cca6b220e7e2e3f4c5cfc",
    ),
    "m33mid": (
        "https://www.legacysurvey.org/viewer/fits-cutout?ra=23.29445833&dec=30.45408333&pixscale=1.5&layer=ls-dr10&size=512&bands=grz",
        "23561b7d281baf36e531049d55ceb5f81bf6b1c462284e8f6a024c226ce631c3",
    ),
    "m33": (
        "https://www.legacysurvey.org/viewer/fits-cutout?ra=23.29445833&dec=30.45408333&pixscale=0.36&layer=ls-dr10&size=512&bands=grz",
        "495701f30139a31943880e30f7f860cf4b69bb2e37e67afc568f349c8ced7ab4",
    ),
}
for name in fields:
    make_field(name, (23.29445833, 30.45408333))
stars = pd.read_csv("results/M33-1675.csv")
ir = pd.read_csv("results/infrared.csv").query("id==0")


def year(t):
    return Time(np.asarray(t), format="mjd").decimalyear


series = []
for oid in [1648211400076161, 651303400015892]:
    d = stars[stars.oid == oid].copy()
    d["t"] = year(d.night)
    a = (
        d.groupby(d.t.astype(int))
        .agg(n=("t", "size"), x=("t", "median"), y=("mag", "median"))
        .query("n>=5")
    )
    zero = a.loc[2018:2020].y.median()
    a["pct"] = 100 * 10 ** (-0.4 * (a.y - zero))
    d["pct"] = 100 * 10 ** (-0.4 * (d.mag - zero))
    if oid == 1648211400076161:
        assert abs(a.loc[2024, "y"] - zero - 0.814) < 0.001
    series.append((d, a))
frames = []
for stop in [2025] + list(range(2018, 2025)):
    fig = plt.figure(figsize=(8.45, 8.45), facecolor=bg)
    textat(fig, 0.046, 0.938, "A red supergiant fades", 24, base, True)
    textat(fig, 0.95, 0.938, str(stop), 22, gold, True, "right")
    textat(fig, 0.047, 0.863, "ZTF     /    optical flux", 16, base, True)
    textat(fig, 0.69, 0.863, "●  r", 16, accent, True)
    textat(fig, 0.84, 0.863, "◆  i", 16, gold, True)
    for j in [0, 1]:
        a = graph(
            fig,
            [0.123, 0.529 - 0.39 * j, 0.812, 0.284],
            (2017.86, 2026.1),
            (28, 155) if not j else (60, 122),
            [2018, 2020, 2022, 2024],
            [40, 70, 100, 130] if not j else [70, 85, 100, 115],
        )
        a.axhline(100, color="#bdcce4", ls="--", alpha=0.6, lw=1.5)
        a.axvspan(2018, 2021, color=accent, alpha=0.05)
        a.axvline(stop + 1, color=base, alpha=0.45, lw=1.3)
        a.set_ylabel("Flux (%)", fontsize=13, color=dim)
        if not j:
            a.set_xticklabels([])
            for (d, annual), color, mark in zip(series, [accent, gold], ["o", "D"]):
                a.scatter(d.t, d.pct, s=13, color=color, lw=0, alpha=0.23)
                a.scatter(
                    annual.x,
                    annual.pct,
                    s=85,
                    marker=mark,
                    ec=bg,
                    fc=color,
                    alpha=0.19,
                    lw=0.6,
                )
                sl = annual[annual.index <= stop]
                a.scatter(sl.x, sl.pct, s=85, marker=mark, ec=bg, fc=color, lw=0.6)
        else:
            for k, col in [("W1", ice), ("W2", pink)]:
                xx = year(ir.mjd)
                yy = 100 * 10 ** (-0.4 * (ir[k] - ir[k].iloc[8:14].median()))
                keep = (xx < stop + 1) & (xx >= 2018)
                a.scatter(xx, yy, s=41, color=col, lw=0, alpha=0.19)
                a.plot(xx[keep], yy[keep], "-o", ms=7, color=col, lw=1.7)
    textat(fig, 0.047, 0.477, "NEOWISE     /    infrared flux", 16, base, True)
    textat(fig, 0.64, 0.477, "●  W1", 15, ice, True)
    textat(fig, 0.818, 0.477, "●  W2", 15, pink, True)
    textat(
        fig,
        0.53,
        0.047,
        "100% marks the early brightness in each band.",
        14,
        dim,
        False,
        "center",
    )
    frames.append(capture(fig))
movie("m33-fade", frames, [2200] + [690] * 6 + [1420])
