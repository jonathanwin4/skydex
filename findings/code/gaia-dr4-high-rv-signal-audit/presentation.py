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
    "184401168": (
        "https://www.legacysurvey.org/viewer/fits-cutout?ra=113.3383860&dec=35.6836846&pixscale=0.58&layer=ls-dr10&size=512&bands=grz",
        "56fe7f9d9ff327b17c37b7212924b2e40464944b45236fc7e881ce090c9e352f",
    ),
    "140807178": (
        "https://www.legacysurvey.org/viewer/fits-cutout?ra=225.7663240&dec=35.2950714&pixscale=0.58&layer=ls-dr10&size=512&bands=grz",
        "504f0f37d76ad68d59ca02ebc6f0ca92c9b598512067965e1f58d36aaedd4634",
    ),
}
spectra = {
    140807178: "cfeea965c3c88228e31823ae7766524a398e5be2f22584c286e3680bb131ea7b",
    140907178: "4fe0ab6f07296ca81044af8c98c9e1281bf50cd4dc520d659637ff5414f7ee3b",
    155902083: "4209285ef5be0371eb61f89d63f7da9a27178ccd3e84f8f16bf5a24eb2ce469d",
    184401168: "0c3018a38bea5a27a19208d95ec437ba8662f360f8fec831e1a1c12ac7fdc1c4",
    211114056: "e883b6e3258491f6f9269885d8bc652269061a1997d5c6d4e48082eed3ac2ec1",
    212509204: "3a1d36b5e281ecf86162fb9b86259420d5cada01b6ea4ddf37eecc6343c9ebb3",
    280513062: "b440cc38953b3b3d48f3a984d6c2128c42e28c35fbb1179abade7ee13cbf7c75",
    331001153: "a7d6ef23b4b40d9847677b9d1537c7b161a8d0e0de79bfcbd39805280621144e",
    381914088: "c993ef4b1e51de36235e28d404319d8854ccad697801174b02c675000d1cbb84",
}
import gzip
import io

from lines import BASE, REST

comp = pd.concat(
    [
        pd.read_csv(f"comparisons_{i}.csv", dtype={"ob": str, "source_id": str})
        for i in range(3)
    ]
)
records = pd.read_csv("lines.csv")
groups = [
    (184401168, 212509204, 331001153),
    (211114056, 280513062, 381914088),
    (140807178, 140907178, 155902083),
]
stars = []
for group in groups:
    row = comp[
        (comp.ob == str(group[0])) & (comp.survey == "lamost") & (comp["shift"] == 0)
    ].iloc[0]
    if str(group[0]) in images:
        field(str(group[0]), (row.ra, row.dec))
    stars.append(row)
assert len(set(r.source_id for r in stars)) == 3
curves = {}
for obs, digest in spectra.items():
    raw = download(str(obs) + ".spec", BASE + str(obs), digest).read_bytes()
    with fits.open(
        io.BytesIO(gzip.decompress(raw) if raw.startswith(b"\x1f\x8b") else raw)
    ) as f:
        h = f[0].header
        assert h["VACUUM"] and h["HELIO"] and int(h["OBSID"]) == obs
        data = f[1].data[0]
        for key, rest in REST.items():
            v = 299792.458 * (data["WAVELENGTH"].astype(float) / rest - 1)
            ok = (abs(v) < 1550) & (data["IVAR"] > 0) & (data["ANDMASK"] == 0)
            y = data["FLUX"][ok].astype(float)
            line = records[(records.obsid == obs) & (records.line == key)].iloc[0]
            assert ok.sum() == line.pixels
            curves[obs, key] = (v[ok], y / np.median(y))
frames = []
for key, name in [("Ha", "Hα"), ("Hb", "Hβ"), ("Hg", "Hγ")]:
    fig = plt.figure(figsize=(8.4, 8.4), facecolor=bg)
    textat(fig, 0.05, 0.932, "Where is the hydrogen line?", 23, base, True)
    textat(fig, 0.94, 0.932, name, 25, accent, True, "right")
    textat(fig, 0.052, 0.863, "━  LAMOST spectra", 16, accent, True)
    textat(fig, 0.94, 0.863, "┃  Gaia velocity", 16, gold, True, "right")
    for i, (group, r) in enumerate(zip(groups, stars)):
        low = 0.623 - 0.237 * i
        ax = box(fig, [0.06, low, 0.88, 0.154])
        ticks(ax, [-1000, -750, -500, -250, 0, 250, 500])
        ax.set(xlim=(-1190, 640), ylim=(0.24, 1.18))
        if i != 2:
            ax.set_xticklabels([])
        ax.axvline(r.rv, color=gold, lw=2.5)
        ax.axhline(1, lw=0.9, color="#475e75", ls="--")
        for j, obs in enumerate(group):
            x, y = curves[obs, key]
            ax.plot(x, y, lw=1.8, color=["#3d93d4", accent, "#b6f8fa"][j], alpha=0.92)
        textat(fig, 0.06, low + 0.18, "Gaia  " + r.source_id, 13, base, True)
        textat(
            fig,
            0.94,
            low + 0.18,
            f"{r.rv:.0f} km/s".replace("-", "−"),
            14,
            gold,
            True,
            "right",
        )
    textat(
        fig,
        0.5,
        0.056,
        "Velocity (km/s)    ·    median-normalized flux",
        15,
        dim,
        False,
        "center",
    )
    frames.append(capture(fig))
movie("hydrogen", frames, [2100, 1850, 1850])
