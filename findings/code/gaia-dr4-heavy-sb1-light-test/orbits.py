"""Compare Gaia photocentre orbits with velocity-derived stellar orbits."""

import hashlib
import sys
from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
import requests
from astropy.io import fits
from PIL import Image
from scipy.ndimage import gaussian_filter
from standalone import proj, ratio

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
        args = {"quality": quality, "method": 6} if ext == "webp" else {"disposal": 1}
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
    assert header["BANDS"] == "grz" and image.shape == (3, 512, 512)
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
    "field": (
        "https://www.legacysurvey.org/viewer/fits-cutout?ra=73.509967&dec=-13.841708&pixscale=1.0&layer=ls-dr10&size=512&bands=grz",
        "1617a83627c447e645144a06a6f3699d5c7236dd4a27a395f1e9f233fa694459",
    ),
}


def one_star(root, out, data):
    sky, h = source(root, "field", *IMAGES["field"])
    row = data[data.source_id == 3179591300281505664]
    r = row.iloc[0]
    assert (
        abs(h["CRVAL1"] - r.ra_gaia) < 0.00001
        and abs(h["CRVAL2"] - r.dec_gaia) < 0.00001
    )
    Image.fromarray(np.round(sky[::-1] * 255).astype("uint8")).save(
        out / "field.webp", quality=89
    )
    external = pd.read_csv(BASE / "external.csv")
    t = external[external.source_id == r.source_id].merge(row, on="source_id")
    assert len(t) == 1 and t.instr.iloc[0] == "RAVE"
    print("RAVE, predicted RV in km/s", t.rv.iloc[0], proj(t)[0, 0])
    e = r.eccentricity
    sizes = [r.semi_major_axis, r.semi_major_axis / r.ratio]

    def xy(a, E):
        return a * (np.cos(E) - e), a * np.sqrt(1 - e**2) * np.sin(E)

    frames = []
    for M in np.linspace(0, 2 * np.pi, 24, endpoint=False):
        E = M
        for _ in range(8):
            E -= (E - e * np.sin(E) - M) / (1 - e * np.cos(E))
        fig = plt.figure(figsize=(10.8, 6.75), dpi=85, facecolor=BG)
        label(fig, 0.043, 0.935, "How far does the light move?", 22, INK, "bold")
        label(
            fig,
            0.954,
            0.936,
            "Gaia DR4   /   3179591300281505664",
            12,
            MUTED,
            ha="right",
        )
        ax = fig.add_axes([0.043, 0.167, 0.416, 0.666])
        ax.imshow(sky, origin="lower")
        ax.axis("off")
        ax.text(20, 474, "N ↑   E ←", color=INK, size=11)
        ax.plot([427, 487], [33, 33], color=INK, lw=2)
        ax.text(457, 46, "1′", color=INK, ha="center", size=12)
        for x in [215, 297]:
            ax.plot([x - 10, x + 10], [256] * 2, color=CYAN, lw=1.8)
        label(fig, 0.043, 0.111, "Legacy Surveys DR10   /   g r z", 14, INK, "bold")
        label(
            fig,
            0.043,
            0.056,
            "The central star is saturated and unresolved.",
            11,
            MUTED,
        )
        ax = fig.add_axes([0.54, 0.259, 0.37, 0.553], facecolor=BG)
        ax.set(xlim=(-1.49, 1.49), ylim=(-1.49, 1.49), aspect="equal")
        ax.axis("off")
        ax.plot(0, 0, "+", ms=10, color=MUTED, lw=1)
        for a, c in zip(sizes, [CYAN, GOLD]):
            x, y = xy(a, np.linspace(0, 2 * np.pi, 420))
            ax.plot(x, y, c=c, alpha=0.67, lw=1.8)
            vx, vy = xy(a, E)
            for ms, alpha in [(26, 0.085), (17, 0.21), (9, 1.0)]:
                ax.plot(vx, vy, "o", color=c, ms=ms, mew=0, alpha=alpha)
        label(
            fig, 0.723, 0.827, "Orbit model   /   862 days", 15, INK, "bold", "center"
        )
        label(
            fig,
            0.723,
            0.237,
            "Orbital plane  ·  angular semimajor axes",
            11,
            MUTED,
            ha="center",
        )
        for k, (a, c, title) in enumerate(
            zip(sizes, [CYAN, GOLD], ["Centre of light", "Star inferred from velocity"])
        ):
            label(fig, 0.515, 0.144 - k * 0.066, title, 13, c, "bold")
            label(fig, 0.954, 0.144 - k * 0.066, f"{a:.3f} mas", 13, c, "bold", "right")
        frames.append(raster(fig))
        plt.close(fig)
    movie(out, "orbit", frames, 200, 74)


def ensemble(out, data):
    fig = plt.figure(figsize=(12, 7.9), dpi=100, facecolor=BG)
    label(fig, 0.044, 0.937, "The orbital size test", 23, INK, "bold")
    label(fig, 0.954, 0.936, "Gaia DR4   /   408 binary systems", 14, MUTED, ha="right")
    for i, (name, title) in enumerate(
        [("high", "High mass function"), ("control", "Matched controls")]
    ):
        t = data[data["sample"] == name].copy()
        a = ratio(t)
        flags = ratio(t, 3) < 1
        assert np.allclose(a, t.ratio) and np.array_equal(flags, t.flag_k3)
        middle = 0.264 + 0.472 * i
        label(fig, middle, 0.839, title, 17, INK, "bold", "center")
        ax = fig.add_axes([middle - 0.22, 0.222, 0.44, 0.586], facecolor=BG)
        ax.set(xlim=(-2.4, 2.4), ylim=(-2.4, 2.4), aspect="equal")
        ax.axis("off")
        E = np.linspace(0, 2 * np.pi, 360)
        for size, e, flag in zip(a, t.eccentricity, flags):
            # Align geometric centres and major axes; this is a comparison of shapes.
            ax.plot(
                size * np.cos(E),
                size * np.sqrt(1 - e**2) * np.sin(E),
                lw=0.88,
                c=GOLD if flag else CYAN,
                alpha=0.34 if flag else 0.19,
            )
        ax.plot([-1, 1], [0, 0], color=INK, lw=1, ls="--")
        for x in [-1, 1]:
            ax.plot([x, x], [-0.07, 0.07], lw=2.3, c=INK)
        label(
            fig,
            middle,
            0.202,
            f"{flags.sum()} of {len(t)} flagged",
            18,
            GOLD,
            "bold",
            "center",
        )
        label(
            fig,
            middle,
            0.151,
            f"Median size ratio  {a.median():.3f}",
            14,
            MUTED,
            ha="center",
        )
    label(
        fig,
        0.5,
        0.064,
        "Each ellipse traces the centre of light. The white bar spans the inferred stellar orbit’s major axis.",
        13,
        INK,
        ha="center",
    )
    raster(fig).save(out / "ellipses.webp", quality=92)
    plt.close(fig)


if __name__ == "__main__":
    data = pd.read_csv(BASE / "orbits.csv")
    ensemble(Path.cwd(), data)
    if len(sys.argv) > 1:
        one_star(Path(sys.argv[1]), Path.cwd(), data)
