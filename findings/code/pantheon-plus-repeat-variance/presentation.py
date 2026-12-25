"""Run python3 presentation.py [--gif] in this code directory after fetch.py.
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
    "sn2006ax": (
        "https://www.legacysurvey.org/viewer/fits-cutout?ra=171.0033200&dec=-12.2951900&pixscale=0.34&layer=ls-dr10&size=512&bands=grz",
        "db12207dcc08d0912e03043bf369f0c0349e52b3c2fb161ac990b301ef43d2ef",
    ),
    "sn2007bc": (
        "https://www.legacysurvey.org/viewer/fits-cutout?ra=169.8171150&dec=20.8124275&pixscale=0.34&layer=ls-dr10&size=512&bands=grz",
        "d5fe838669fdea46108f3770672ce3bc5970106e8bbf2da6e19d3189457cda30",
    ),
    "sn2005ki": (
        "https://www.legacysurvey.org/viewer/fits-cutout?ra=160.1180525&dec=9.1875025&pixscale=0.34&layer=ls-dr10&size=512&bands=grz",
        "ab845a1271b243dbb8dbb610e2cab3824a11c087eb2191cd9426484e02cada11",
    ),
}
df = pd.read_csv("sources.csv").set_index("file")


def source(key):
    p = Path("input", key)
    assert hashlib.sha256(p.read_bytes()).hexdigest() == df.loc[p.as_posix(), "sha256"]
    return p


table = pd.read_csv(source("Pantheon+SH0ES.dat"), sep=r"\s+")
events = ["2006ax", "2007bc", "2005ki"]
curves = {}
for event in events:
    subset = table[(table.CID == event) & (table.zHD > 0.01)]
    assert len(subset) >= 2
    peak = float(subset[subset.IDSURVEY == 5].PKMJD.iloc[0])
    for label, stem, filt in [("CSP", "CSPDR3", "B"), ("CfA3", "CFA3_KEPLERCAM", "g")]:
        path = source("phot/" + stem + "_" + event + ".DAT")
        meta = {}
        rows = []
        for line in path.read_text().splitlines():
            if ":" not in line:
                continue
            k, value = line.split(":", 1)
            if k.strip() == "OBS":
                rows.append(value.split())
            else:
                meta[k.strip()] = value.split()
        if label == "CSP":
            field("sn" + event, (float(meta["RA"][0]), float(meta["DEC"][0])))
        else:
            assert "UBVri -> fghij" in path.read_text()  # g is CfA3's file code for B
        assert meta["SNID"][0] == event
        tab = pd.DataFrame(
            [row[: len(meta["VARLIST"])] for row in rows], columns=meta["VARLIST"]
        )
        p = (
            tab[tab.FLT == filt][["MJD", "FLUXCAL", "FLUXCALERR"]]
            .astype(float)
            .sort_values("MJD")
        )
        p = p[p.FLUXCALERR > 0]
        norm = p.FLUXCAL.max()
        x = p.MJD.to_numpy() - peak
        assert -14 < x[p.FLUXCAL.to_numpy().argmax()] < 53
        curves[event, label] = (
            x,
            p.FLUXCAL.to_numpy() / norm,
            p.FLUXCALERR.to_numpy() / norm,
        )

frames = []
days = [53, -7, -3, 0, 3, 6, 9, 12, 16, 20, 25, 31, 38, 45]
for day in days:
    fig = plt.figure(figsize=(8.4, 8.4), facecolor=bg)
    textat(fig, 0.052, 0.934, "One explosion, two surveys", 24, base, True)
    textat(fig, 0.052, 0.864, "●  CSP", 16, accent, True)
    textat(fig, 0.236, 0.864, "◆  CfA3", 16, gold, True)
    textat(fig, 0.95, 0.864, "Relative B-band flux", 15, dim, False, "right")
    for i, event in enumerate(events):
        ax = box(fig, [0.088, 0.617 - 0.231 * i, 0.852, 0.197])
        ticks(ax, [-10, 0, 10, 20, 30, 40, 50])
        ax.set(ylim=(-0.04, 1.14), xlim=(-14, 53))
        ax.set_yticks([0, 1])
        ax.axvline(0, color="#506888", ls="--", lw=1)
        if i < 2:
            ax.set_xticklabels([])
        for label, color, m in [("CSP", accent, "o"), ("CfA3", gold, "D")]:
            x, y, e = curves[event, label]
            show = x <= day
            ax.plot(x, y, ls="none", marker=m, ms=6, mew=0, color=color, alpha=0.22)
            ax.errorbar(
                x[show],
                y[show],
                yerr=e[show],
                fmt=m,
                ms=7 if m == "o" else 5.5,
                mew=0.5,
                mec=bg,
                color=color,
                elinewidth=1.2,
                alpha=0.96,
            )
        if day < 53:
            ax.axvline(day, color=base, alpha=0.6, lw=1.5)
        ax.text(
            0.954,
            0.77,
            "SN " + event,
            ha="right",
            va="center",
            weight="bold",
            fontsize=17,
            transform=ax.transAxes,
            color=base,
        )
    textat(
        fig, 0.52, 0.057, "Observer days from CSP peak date", 16, dim, False, "center"
    )
    frames.append(capture(fig))
movie("light-curves", frames, [2200] + [320] * (len(days) - 1))
