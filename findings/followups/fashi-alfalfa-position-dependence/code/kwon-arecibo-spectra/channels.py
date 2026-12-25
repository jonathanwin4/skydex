"""Sweep through the masked ASKAP cube for AGC 225319."""

import hashlib
import sys
from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np
import requests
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
    "225319": (
        "https://www.legacysurvey.org/viewer/fits-cutout?ra=193.782096&dec=4.04166412&pixscale=0.4&layer=ls-dr10&size=420&bands=grz",
        "b1651dbbce6b75bcd652de49e9372c647c0e8ec399d4dbae830ae6ad4983cc1e",
    ),
}


def render(root, out):
    sky, h = source(root, "225319", *IMAGES["225319"])
    stem = root / "WALLABY_J125507+040229_NGC_4808_TR1_cube.fits"
    cube, c = fits.getdata(stem, header=True)
    mask = fits.getdata(str(stem).replace("cube.fits", "mask.fits")) > 0
    data = np.where(mask, cube, 0) * 1000
    f = c["CRVAL3"] + c["CDELT3"] * (np.arange(len(data)) + 1 - c["CRPIX3"])
    vel = 299792.458 * (c["RESTFRQ"] / f - 1)
    beam = (
        np.pi * c["BMAJ"] * c["BMIN"] / (4 * np.log(2) * abs(c["CDELT1"] * c["CDELT2"]))
    )
    flux = np.nansum(data, axis=(1, 2)) / beam
    table = np.genfromtxt(BASE / "cube_lines.csv", delimiter=",", names=True)
    assert np.allclose(flux, table["flux_mJy"][table["agc"] == 225319], atol=1e-5)
    y, x = np.indices(data.shape[1:])
    rw = WCS(c).celestial
    px, py = WCS(h, naxis=2).world_to_pixel(rw.pixel_to_world(x, y))
    # Each slab is the mean over four channels of the masked cube in mJy/beam.
    inds = np.flatnonzero(mask.any(axis=(1, 2)))
    bins = np.arange(inds.min(), inds.max() + 1)[::-1].reshape(-1, 4)
    maps = np.array([np.nanmean(data[j], axis=0) for j in bins])
    peak = np.nanmax(maps)
    print("Channel-map maximum in mJy/beam", peak)
    frames = []
    for j, m in zip(bins, maps):
        fig = plt.figure(figsize=(10.4, 6.55), dpi=100, facecolor=BG)
        label(fig, 0.046, 0.933, "Hydrogen in AGC 225319", 22, INK, "bold")
        label(fig, 0.959, 0.935, "WALLABY   /   ASKAP", 13, CYAN, "bold", "right")
        ax = fig.add_axes([0.045, 0.125, 0.46, 0.73])
        ax.imshow(sky, origin="lower")
        # Plot at the native radio pixel positions. Fractional contours are for display.
        levels = peak * np.array([0.15, 0.35, 0.65, 1.01])
        if m.max() > levels[0]:
            ax.contourf(
                px,
                py,
                m,
                levels=levels,
                colors=["#53c9fd", CYAN, "#fff4b8"],
                alpha=0.25,
            )
            ax.contour(
                px,
                py,
                m,
                levels=levels[:-1],
                colors=["#52bdf6", CYAN, "#fff4b8"],
                linewidths=[1.2, 1.7, 2.0],
            )
        ax.set(xlim=(-0.5, 419.5), ylim=(-0.5, 419.5))
        ax.axis("off")
        ax.text(19, 390, "N ↑   E ←", color=INK, size=11)
        ax.add_patch(
            plt.Circle(
                (50, 50),
                c["BMAJ"] * 3600 / 0.8,
                fill=False,
                color=INK,
                ls="--",
                lw=1.25,
            )
        )
        ax.text(100, 44, "beam", color=INK, size=11)
        ax.plot([318, 393], [30, 30], c=INK, lw=2)
        ax.text(355, 42, "30″", color=INK, ha="center", size=12)
        label(fig, 0.555, 0.796, "Hydrogen velocity bin", 14, MUTED)
        label(fig, 0.555, 0.715, f"{np.mean(vel[j]):,.0f} km/s", 24, INK, "bold")
        ax = fig.add_axes([0.559, 0.32, 0.39, 0.275], facecolor=BG)
        ax.fill_between(vel, 0, flux, color="#1d4762")
        ax.plot(vel, flux, c="#a7d8fa", lw=1.7)
        ax.axvspan(vel[j[0]] - 2.15, vel[j[-1]] + 2.15, color=CYAN, alpha=0.32)
        ax.axvline(vel[j].mean(), c=CYAN, lw=1.5)
        ax.set(
            xlim=(14305, 14603),
            ylim=(-1, 10),
            xticks=[14350, 14450, 14550],
            yticks=[0, 5, 10],
        )
        ax.tick_params(colors=MUTED, labelsize=11, length=0, pad=6)
        for s in ax.spines.values():
            s.set_visible(False)
        ax.text(
            0,
            1.05,
            "Masked flux density  (mJy)",
            transform=ax.transAxes,
            color=MUTED,
            size=12,
        )
        ax.set_xlabel("Optical velocity  (km/s)", color=MUTED, fontsize=12, labelpad=7)
        label(
            fig, 0.555, 0.145, "12 velocity bins  ·  4 channels each", 12, CYAN, "bold"
        )
        label(fig, 0.046, 0.067, "Legacy Surveys DR10   /   g r z", 12, MUTED)
        label(fig, 0.555, 0.067, "Control galaxy  ·  single radio cube", 12, MUTED)
        frames.append(raster(fig))
        plt.close(fig)
    movie(out, "hydrogen", frames, [850] + [420] * 10 + [1100], 73)


if __name__ == "__main__":
    render(Path(sys.argv[1]), Path.cwd())
