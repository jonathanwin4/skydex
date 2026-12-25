"""Run python3 presentation.py [--gif] in this directory.
Use Python 3.12, NumPy, pandas, Matplotlib, Pillow, Astropy, SciPy and requests.
"""

import sys
from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
from PIL import Image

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


d = pd.read_csv("results/changes.csv").set_index("test")
images = pd.read_csv("results/difference.csv").set_index("test")
nights = pd.read_csv("results/nights.csv")
frames = []
for i, tag, first, last in [
    (0, "ZTF  r", "Summer 2025", "Winter 2025–26"),
    (1, "Las Cumbres  r′", "Summer 2025", "Winter 2025–26"),
    (3, "Las Cumbres  i′", "Nov–Dec 2024", "Autumn 2026"),
]:
    row = d.loc[i]
    v = images.loc[i].to_numpy().reshape(13, 13)
    fig = plt.figure(figsize=(12, 6.5), facecolor=bg, dpi=92)
    textat(fig, 0.038, 0.916, "Where did M33 brighten?", 22, base, True)
    textat(fig, 0.038, 0.841, tag + "   /   difference image", 16, dim)
    a = box(fig, [0.04, 0.172, 0.397, 0.612])
    a.imshow(
        v / v.max(),
        origin="lower",
        extent=[6.5, -6.5, -6.5, 6.5],
        cmap="inferno",
        vmin=-0.22,
        vmax=1.04,
        interpolation="nearest",
    )
    a.plot(0, 0, "+", ms=17, color="white", mew=2)
    a.scatter(
        [row.east], [row.north], facecolor="none", edgecolors=accent, s=260, lw=1.75
    )
    a.plot([5.82, 3.82], [-5.65, -5.65], color=base, lw=2.3)
    a.text(4.82, -5.19, "2″", color=base, ha="center", size=13)
    textat(fig, 0.038, 0.11, "+  Star position", 14, base, True)
    textat(fig, 0.238, 0.11, "○  Fitted peak", 14, accent, True)
    textat(
        fig,
        0.038,
        0.052,
        f"{row.offset:.2f}″ apart    ·    north up, east left",
        14,
        dim,
    )
    textat(fig, 0.506, 0.916, f"{-row.change:.2f} mag brighter", 22, gold, True)
    textat(fig, 0.506, 0.841, "One point per night   ·   " + tag, 16, dim)
    p = nights[nights.series == row.series]
    x = p[p.window == row["first"]].sort_values("day").main.to_numpy()
    y = p[p.window == row["last"]].sort_values("day").main.to_numpy()
    assert (len(x), len(y)) == (row.n1, row.n2)
    assert abs(np.median(y) - np.median(x) - row.change) < 0.00001
    zero = np.median(x)
    a = graph(
        fig,
        [0.56, 0.236, 0.39, 0.525],
        (-0.52, 1.52),
        (-0.32, 0.94),
        [0, 1],
        [-0.2, 0, 0.2, 0.4, 0.6, 0.8],
    )
    a.set_xticklabels([first, last], fontsize=12)
    a.set_ylabel("Brightening (mag)", color=dim, fontsize=14)
    for ix, ns, col in [(0, x, ice), (1, y, gold)]:
        z = zero - ns
        assert min(z) > -0.32 and max(z) < 0.94
        a.scatter(
            ix + np.linspace(-0.234, 0.234, len(z)),
            z,
            s=64,
            fc=col,
            ec=bg,
            linewidth=0.7,
            zorder=3,
        )
        a.plot(ix + np.array([-0.29, 0.29]), [np.median(z)] * 2, lw=3, color=col)
    textat(fig, 0.506, 0.11, "Bars show the two medians.", 15, base, True)
    textat(fig, 0.506, 0.052, "Each frame uses its own first interval.", 14, dim)
    frames.append(capture(fig))
movie("m33-difference", frames, [2650, 2650, 2650])
