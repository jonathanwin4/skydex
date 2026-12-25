"""Shared figure style and map panels."""

import io

import matplotlib as mpl

mpl.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
from matplotlib.colors import LinearSegmentedColormap
from matplotlib.patches import Ellipse
from PIL import Image

from radiolib import TARGET, beam, noise, read, response, sample, u

BG, PANEL, INK, MUTED, LINE = "#060912", "#0b111f", "#f3f6fc", "#a9b6ca", "#2a3850"
BLUE, ORANGE, GREEN, GOLD = "#3987e5", "#d95926", "#199e70", "#c98500"
DIVERGE = LinearSegmentedColormap.from_list("div", ["#5aa2f5", "#1d4f94", "#0d1526", "#9c3f1c", "#ffa070"])
GLOW = LinearSegmentedColormap.from_list("glow", ["#070c18", "#14305c", "#2f76c9", "#9cc8ff", "#ffffff"])
mpl.rcParams.update({
    "figure.facecolor": BG, "axes.facecolor": PANEL, "axes.edgecolor": LINE, "axes.labelcolor": MUTED,
    "text.color": INK, "xtick.color": MUTED, "ytick.color": MUTED, "font.size": 11.5, "grid.color": "#1a2438",
    "font.family": ["Liberation Sans", "DejaVu Sans"], "legend.frameon": False,
    "axes.spines.top": False, "axes.spines.right": False, "axes.titlelocation": "left",
    "axes.titleweight": "bold", "axes.titlesize": 14, "axes.titlepad": 10, "lines.linewidth": 2,
})


def sky_grid(i, r=12, n=181):
    y, x = np.mgrid[-r:r:n * 1j, -r:r:n * 1j]
    return TARGET[i].spherical_offsets_by(-x * u.arcsec, y * u.arcsec)


def vlass_stack(folder, i, weight):
    """Inverse-variance mean of the three visits on a common 24 arcsec grid, in uJy/beam."""
    total, shape = 0, 0
    n = 161
    y, x = np.mgrid[-12:12:n * 1j, -12:12:n * 1j]
    for e, wt in zip((1, 2, 3), weight):
        a, h, w = read(folder, f"v{i}{e}")
        total = total + wt * 1e6 * sample(a, w, sky_grid(i, 12, n)).reshape(n, n) / response(w, h, TARGET[i])[0]
        major, minor, pa = beam(h)
        t = np.deg2rad(pa)
        # Image x runs west, so east offsets are -x.
        p, q = -x * np.sin(t) + y * np.cos(t), -x * np.cos(t) - y * np.sin(t)
        shape = shape + wt * np.exp(-4 * np.log(2) * ((p / major) ** 2 + (q / minor) ** 2))
    return total, (x, y, shape)


def sky_panel(ax, image, cmap, lo, hi, title, value):
    show = ax.imshow(image, origin="lower", extent=(-12, 12, -12, 12), cmap=cmap, vmin=lo, vmax=hi,
                     interpolation="bicubic")
    for s in (-1, 1):
        ax.plot([s * 1.6, s * 3.6], [0, 0], color=INK, lw=2)
        ax.plot([0, 0], [s * 1.6, s * 3.6], color=INK, lw=2)
    ax.set(xticks=[], yticks=[], title=title)
    ax.text(0.97, 0.035, value, transform=ax.transAxes, ha="right", fontsize=12.5, weight="bold",
            bbox={"fc": BG, "ec": "none", "alpha": 0.85, "pad": 4})
    ax.plot([5.5, 10.5], [10.6, 10.6], color=INK, lw=2.5)
    ax.text(8, 9.0, '5″', ha="center", fontsize=11.5)
    return show


def bar(fig, ax, show, label):
    c = fig.colorbar(show, ax=ax, orientation="horizontal", fraction=0.045, pad=0.03, aspect=36)
    c.outline.set_visible(False)
    c.ax.tick_params(length=0, labelsize=10.5)
    c.set_label(label, fontsize=11)


def ellipse(ax, major, minor, pa):
    ax.add_patch(Ellipse((-9.4, -9.2), minor, major, angle=pa, fc=INK, ec="none"))


def save(fig, path, limit=145_000, width=1560):
    """Write the largest-quality WebP below the size limit."""
    buf = io.BytesIO()
    fig.savefig(buf, dpi=200)
    im = Image.open(buf).convert("RGB")
    im = im.resize((width, round(im.height * width / im.width)), Image.LANCZOS)
    for q in range(96, 30, -1):
        out = io.BytesIO()
        im.save(out, "WEBP", quality=q, method=6)
        if out.tell() <= limit:
            break
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_bytes(out.getvalue())
    print(path.name, im.size, f"quality {q}, {out.tell() / 1000:.0f} kB")
    plt.close(fig)
