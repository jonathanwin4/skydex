"""Compare the published and shifted FAST positions with ASKAP."""

import hashlib
import sys
from pathlib import Path

import astropy.units as u
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
import requests
from astropy.coordinates import SkyCoord
from astropy.io import fits
from astropy.wcs import WCS
from PIL import Image
from scipy.ndimage import gaussian_filter

BASE = Path(__file__).resolve().parent
BG = "#080f1e"
INK = "#f4f7ff"
MUTED = "#afc1d6"
CYAN = "#5be9de"
GOLD = "#ffb867"


def label(fig, x, y, s, size, c=INK, weight="normal", ha="left"):
    fig.text(x, y, s, fontsize=size, color=c, weight=weight, ha=ha, va="center")


def raster(fig):
    fig.canvas.draw()
    return Image.fromarray(np.asarray(fig.canvas.buffer_rgba())[:, :, :3].copy())


def movie(out, name, frames, durations, quality=85):
    for ext in ["webp", "gif"] if "--gif" in sys.argv else ["webp"]:
        args = {"quality": quality, "method": 6} if ext == "webp" else {"disposal": 2}
        frames[0].save(
            out / (name + "." + ext),
            save_all=True,
            append_images=frames[1:],
            duration=durations,
            loop=0,
            **args,
        )


def optical(file):
    image, header = fits.getdata(file, header=True)
    assert header["BANDS"] == "grz" and image.shape == (3, 420, 420)
    # Asinh stretch on an RGB made from z, r, g in decreasing wavelength order
    bands = np.array([gaussian_filter(b - np.median(b), 0.88) for b in image])
    s = np.stack([bands[2] * 0.53, bands[1], bands[0] * 1.65], axis=2)
    rgb = np.arcsinh(20 * s) / np.arcsinh(20 * 1.6)
    return np.clip(rgb + [0.043, 0.062, 0.104], 0, 1), header


def source(folder, name, url, digest):
    path = folder / (name + ".fits")
    if not path.exists():
        r = requests.get(url, timeout=90)
        r.raise_for_status()
        assert hashlib.sha256(r.content).hexdigest() == digest, (
            "Verify changed survey cutout before use"
        )
        path.write_bytes(r.content)
    assert hashlib.sha256(path.read_bytes()).hexdigest() == digest
    return optical(path)


IMAGES = {
    "20260117401": (
        "https://www.legacysurvey.org/viewer/fits-cutout?ra=189.822341&dec=-0.530497&pixscale=0.4&layer=ls-dr10&size=420&bands=grz",
        "7a15d89fdd612306794e5565e7b349a3450906e99c946623e2c3f446751dcd0e",
    ),
    "20260123993": (
        "https://www.legacysurvey.org/viewer/fits-cutout?ra=198.137402&dec=7.183158&pixscale=0.4&layer=ls-dr10&size=420&bands=grz",
        "52269832a96bf849232612436bbb4d6233c28dd48566354bff9754da70c76553",
    ),
}


def plot(root, out):
    a = pd.read_csv(BASE / "askap.csv").set_index("fid")
    examples = []
    for name, info in IMAGES.items():
        rgb, h = source(root, name, *info)
        r = a.loc[int(name)]
        ref = SkyCoord(r.ref_ra, r.ref_dec, unit="deg")
        fast = SkyCoord(r.ra, r.dec, unit="deg")
        trial = fast.spherical_offsets_by(8 * u.arcsec, -7 * u.arcsec)
        w = WCS(h, naxis=2)
        positions = np.array([w.world_to_pixel(p) for p in (ref, fast, trial)])
        assert abs(ref.separation(trial).arcsec - r.translated) < 0.05
        assert abs(ref.separation(fast).arcsec - r.r) < 0.05
        examples.append((r, rgb, positions))
    frames = []
    for shifted in [False, True]:
        fig = plt.figure(figsize=(11.8, 8.45), facecolor=BG, dpi=100)
        label(fig, 0.042, 0.944, "Two positions for the same gas", 23, INK, "bold")
        label(
            fig,
            0.957,
            0.942,
            "8″ east, 7″ south" if shifted else "Published positions",
            16,
            CYAN if shifted else GOLD,
            "bold",
            "right",
        )
        for j, (r, sky, xy) in enumerate(examples):
            l = 0.042 + 0.475 * j
            ax = fig.add_axes([l, 0.211, 0.438, 0.612])
            ax.imshow(sky, origin="lower")
            (x, y), old, new = xy
            # Concentric outlines keep the markers visible on bright or faint galaxies.
            ax.plot(x, y, "+", markersize=20, mew=5, color=BG)
            ax.plot(x, y, "+", markersize=19, mew=2.5, color=INK)
            if shifted:
                ax.plot(*old, "o", mfc="none", mec=GOLD, mew=1.5, ms=14)
                ax.plot(*np.array([old, new]).T, c=GOLD, lw=1.4, ls=":")
            p = new if shifted else old
            ax.plot(*p, "o", mfc="none", mec=BG, mew=5, ms=17)
            ax.plot(*p, "o", mfc="none", mec=CYAN if shifted else GOLD, mew=2.8, ms=17)
            ax.set(xlim=(-0.5, 419.5), ylim=(-0.5, 419.5))
            ax.axis("off")
            ax.text(18, 390, "N ↑   E ←", color=INK, size=12)
            ax.plot([317, 392], [27, 27], color=INK, lw=2.4)
            ax.text(355, 39, "30″", color=INK, size=12, ha="center")
            label(fig, l, 0.862, r.ref_name, 14, INK, "bold")
            label(
                fig,
                l + 0.438,
                0.862,
                "No Arecibo pair" if j == 0 else "Shared coordinates",
                12,
                MUTED,
                ha="right",
            )
            label(fig, l, 0.163, "Distance to ASKAP", 14, MUTED)
            label(
                fig,
                l + 0.438,
                0.163,
                f"{(r.translated if shifted else r.r):.1f}″",
                21,
                CYAN if shifted else GOLD,
                "bold",
                "right",
            )
        label(fig, 0.042, 0.086, "+  ASKAP", 14, INK, "bold")
        label(fig, 0.187, 0.086, "○  FAST", 14, GOLD, "bold")
        label(fig, 0.317, 0.086, "○  Shifted FAST", 14, CYAN, "bold")
        label(
            fig, 0.957, 0.086, "Legacy Surveys DR10   /   g r z", 12, MUTED, ha="right"
        )
        label(
            fig,
            0.042,
            0.036,
            "The markers compare catalog positions. Both sky images stay fixed.",
            12,
            MUTED,
        )
        frames.append(raster(fig))
        plt.close(fig)
    movie(out, "positions", frames, [1650, 2150], 80)


def vectors():
    tab = pd.read_csv(BASE / "askap.csv")
    fig = plt.figure(figsize=(13.6, 6.82), facecolor=BG, dpi=105)
    label(fig, 0.038, 0.925, "A fixed shift across 401 radio sources", 22, INK, "bold")
    label(fig, 0.958, 0.925, "8″ east   /   7″ south", 15, MUTED, "bold", "right")
    for i, (group, title) in enumerate(
        [
            ("Unpaired", "No Arecibo pair"),
            ("Distinct", "Different coordinates"),
            ("Same", "Shared coordinates"),
        ]
    ):
        g = tab[tab["sample"] == group]
        cx = 0.184 + 0.316 * i
        label(fig, cx, 0.806, title, 15, INK, "bold", "center")
        ax = fig.add_axes([cx - 0.147, 0.235, 0.294, 0.556], facecolor=BG)
        ax.set(aspect="equal", xlim=(-84, 84), ylim=(-84, 84))
        ax.axis("off")
        for radius in [30, 60]:
            ax.add_patch(
                plt.Circle((0, 0), radius, fill=False, color="#52657d", ls=":", lw=1.3)
            )
        ax.axhline(0, c="#283449", lw=1, zorder=-1)
        ax.axvline(0, c="#283449", lw=1, zorder=-1)
        for cond, color in [(True, CYAN), (False, GOLD)]:
            part = g[g.improve == cond]
            x, y = -part.east.to_numpy(), part.north.to_numpy()
            ax.plot([x, x - 8], [y, y - 7], lw=1.35, c=color, alpha=0.53)
            ax.scatter(x - 8, y - 7, c=color, s=15, edgecolors="none", alpha=0.93)
        ax.plot(0, 0, "+", mew=2, color=INK, ms=12)
        n = g.improve.sum()
        label(fig, cx, 0.215, f"{n} / {len(g)} closer", 15, CYAN, "bold", "center")
        label(
            fig,
            cx,
            0.158,
            f"Median   {g.r.median():.1f}″  →  {g.translated.median():.1f}″",
            14,
            INK,
            ha="center",
        )
    label(fig, 0.037, 0.062, "N ↑    E ←", 12, INK, "bold")
    label(fig, 0.159, 0.062, "●  Closer", 13, CYAN, "bold")
    label(fig, 0.29, 0.062, "●  Farther", 13, GOLD, "bold")
    label(
        fig,
        0.958,
        0.062,
        "Rings at 30″ and 60″ from ASKAP   ·   central 168″ shown",
        13,
        MUTED,
        ha="right",
    )
    raster(fig).save("vectors.webp", quality=88, method=6)
    plt.close(fig)


if __name__ == "__main__":
    vectors()
    if len(sys.argv) > 1:
        plot(Path(sys.argv[1]), Path.cwd())
