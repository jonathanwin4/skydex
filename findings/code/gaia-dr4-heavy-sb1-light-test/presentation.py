"""Run python3 presentation.py [--gif] in this code directory.
Uses Python 3.12 with NumPy, pandas, SciPy, matplotlib, Astropy, Pillow and requests.
Survey cutouts and any coadds are cached here and verified before use.
"""

import hashlib
import sys
from pathlib import Path

import numpy as np
import pandas as pd
import requests
from astropy.io import fits
from astropy.wcs import WCS
from matplotlib import pyplot as plt
from PIL import Image
from scipy.ndimage import gaussian_filter

base = "#f4f8ff"
bg = "#060c18"
dim = "#b4c9df"
accent = "#5ceadf"
gold = "#ffbc64"
GRID = "#253a53"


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


def colorfield(path):
    data, h = fits.getdata(path, header=True)
    w = WCS(h, naxis=2)
    assert data.shape == (3, 512, 512) and h["BANDS"] == "grz"
    assert w.pixel_scale_matrix[0, 0] < 0 < w.pixel_scale_matrix[1, 1]
    assert (
        max(abs(w.pixel_scale_matrix[0, 1]), abs(w.pixel_scale_matrix[1, 0])) < 1.0e-10
    )
    g, r, z = [
        gaussian_filter(np.nan_to_num(b - np.nanmedian(b)) * k, 0.58)
        for b, k in zip(data, [2.07, 1.13, 0.67])
    ]
    rgb = np.stack([z, 0.8 * r + 0.1 * (g + z), g], axis=-1)
    lev = np.maximum(0.0001, rgb.mean(axis=-1, keepdims=True))
    rgb = rgb * np.arcsinh(18 * lev) / lev / np.arcsinh(18 * 2.25)
    return Image.fromarray(
        (255 * np.clip(rgb[::-1] + [0.024, 0.037, 0.068], 0, 1)).astype("uint8")
    ), w


def download(key, url, digest):
    file = Path(key)
    if not file.exists():
        r = requests.get(url, timeout=90)
        r.raise_for_status()
        assert hashlib.sha256(r.content).hexdigest() == digest, (
            "Input changed. Inspect before use."
        )
        file.write_bytes(r.content)
    assert hashlib.sha256(file.read_bytes()).hexdigest() == digest
    return file


def field(name, position):
    im, w = colorfield(download(name + ".fits", *images[name]))
    x, y = w.all_world2pix([position], 0)[0]
    u, v = (x + 0.5) / 512, 1 - (y + 0.5) / 512
    assert 0 < u < 1 and 0 < v < 1
    print(name, "crosshair", round(u, 6), round(v, 6))
    f = Path(name + ".webp")
    im.save(f, quality=92, method=6)
    assert f.stat().st_size < 149000


def ticks(ax, ticklist):
    ax.set_xticks(ticklist)
    ax.tick_params(axis="both", labelsize=13, labelcolor=dim, length=0, pad=7)
    ax.set_axisbelow(True)
    ax.grid(axis="x", color=GRID, lw=0.8)


images = {
    "3179591300281505664": (
        "https://www.legacysurvey.org/viewer/fits-cutout?ra=73.509967&dec=-13.841708&pixscale=1.0&layer=ls-dr10&size=512&bands=grz",
        "1617a83627c447e645144a06a6f3699d5c7236dd4a27a395f1e9f233fa694459",
    ),
    "5551991527895001728": (
        "https://www.legacysurvey.org/viewer/fits-cutout?ra=99.2506711&dec=-48.3164016&pixscale=1.0&layer=ls-dr10&size=512&bands=grz",
        "7ee1b1e4bee0ff9cad2f7646a7111c89c180607f101808578e7184fe1b442cc6",
    ),
}
from standalone import fmass, ratio

d = pd.read_csv("orbits.csv")
d["size_ratio"] = ratio(d)
d["mass_function"] = fmass(d)
assert len(d) == 408 and sum(d["sample"] == "high") == 204
examples = d.set_index("source_id").loc[[int(s) for s in images]]
for key, r in examples.iterrows():
    field(str(key), (r.ra_gaia, r.dec_gaia))


def xy(e, E):
    return np.array([np.cos(E) - e, np.sqrt(1 - e * e) * np.sin(E)])


frames = []
steps = 16
for step in range(steps):
    fig = plt.figure(figsize=(8.4, 8.4), facecolor=bg, dpi=90)
    textat(fig, 0.048, 0.938, "How far does the light move?", 23, base, True)
    textat(fig, 0.048, 0.868, "━  Inferred stellar orbit", 15, accent, True)
    textat(fig, 0.95, 0.868, "━  Centre of light", 15, gold, True, "right")
    for i, (key, r) in enumerate(examples.iterrows()):
        cx = 0.263 + 0.47 * i
        e = r.eccentricity
        M = 2 * np.pi * step / steps
        E = M
        for _ in range(10):
            E -= (E - e * np.sin(E) - M) / (1 - e * np.cos(E))
        assert abs(E - e * np.sin(E) - M) < 1e-10
        a = box(fig, [cx - 0.16, 0.455, 0.32, 0.32], bg)
        a.set(xlim=(-1.15 - e, 1.15 - e), ylim=(-1.15, 1.15), aspect="equal")
        a.plot(0, 0, "+", color=base, ms=9, mew=1.3)
        for scale, col in [(1, accent), (r.size_ratio, gold)]:
            a.plot(
                *(scale * xy(e, np.linspace(0, 2 * np.pi, 360))),
                color=col,
                lw=2,
                alpha=0.8,
            )
            for sz, alp in [(28, 0.08), (17, 0.25), (9, 1.0)]:
                a.plot(
                    *(scale * xy(e, E)), marker="o", color=col, alpha=alp, ms=sz, mew=0
                )
        textat(fig, cx, 0.802, str(key), 13.2, base, True, "center")
        textat(
            fig,
            cx,
            0.423,
            f"{r.period:.0f} days    ·    ratio {r.size_ratio:.2f}",
            14,
            base,
            True,
            "center",
        )
    textat(
        fig,
        0.5,
        0.365,
        "Orbital plane model   ·   one cycle per loop",
        14,
        dim,
        False,
        "center",
    )
    a = box(fig, [0.098, 0.112, 0.846, 0.2])
    a.set_xscale("log")
    a.set(xlim=(0.042, 9), ylim=(0, 2.54))
    ticks(a, [0.05, 0.1, 0.3, 1, 3, 7])
    a.set_xticklabels(["0.05", "0.1", "0.3", "1", "3", "7"])
    a.minorticks_off()
    a.set_yticks([0, 1, 2])
    a.axhline(1, color=base, ls="--", lw=1, alpha=0.7)
    for high, c in [(False, "#81b8ff"), (True, "#dc93ff")]:
        part = d[(d["sample"] == "high") == high]
        a.scatter(part.mass_function, part.size_ratio, s=16, color=c, alpha=0.66, lw=0)
    a.scatter(
        examples.mass_function,
        examples.size_ratio,
        facecolor=gold,
        s=90,
        lw=1,
        edgecolors=base,
    )
    a.set_ylabel("Ratio", color=dim, fontsize=14)
    textat(
        fig,
        0.5,
        0.029,
        "Mass function (solar masses)   ·   408 systems",
        14,
        dim,
        False,
        "center",
    )
    frames.append(capture(fig))
movie("orbit-sizes", frames, [230] * steps)
