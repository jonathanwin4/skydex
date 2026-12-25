"""Paired radio line display. Run with the data directory to regenerate lines.csv."""

import hashlib
import sys
from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
from matplotlib.cm import ScalarMappable
from matplotlib.colors import LinearSegmentedColormap, Normalize
from PIL import Image

HERE = Path(__file__).resolve().parent
BG = "#080f1e"
WHITE = "#f4f7ff"
MUTED = "#a7bcd2"
CYAN = "#5be9de"
edges = np.arange(-200, 201, 8)


def paired():
    g = pd.read_csv(HERE / "measurements.csv").query(
        'scale==1.5 and score>=5 and status=="ok"'
    )
    g = g[g.groupby("pair").agc.transform("size") == 2].copy()
    g["order"] = g.groupby("pair").width.transform("mean")
    g = g.sort_values(["order", "pair", "Q"])
    assert len(g) == 254 and g.groupby("Q").DR2.sum().to_list() == [106, 51]
    return g


def rebuild(g, root):
    from astropy.io import fits

    hashes = pd.read_csv(HERE / "manifest.csv").set_index("path")
    rows = []
    for r in g.itertuples():
        name = f"spectra/{r.agc}.fits.gz"
        assert (
            hashlib.sha256((root / name).read_bytes()).hexdigest()
            == hashes.loc[name, "sha256"]
        )
        t = fits.getdata(root / name)
        v = t["VHELIO"].astype(float)
        f = t["FLUX"].astype(float)
        w = t["WEIGHT"]
        ok = (w > 0) & np.isfinite(w) & np.isfinite(f) & (f != -999) & (abs(v) >= 300)
        counts = np.histogram(v[ok] - r.cz, edges)[0]
        sums = np.histogram(v[ok] - r.cz, edges, weights=f[ok] / r.side_rms)[0]
        rows.append(
            [
                r.agc,
                *np.divide(
                    sums, counts, out=np.full(sums.shape, np.nan), where=counts > 0
                ),
            ]
        )
    tab = pd.DataFrame(rows, columns=["agc", *edges[:-1] + 4])
    tab.to_csv("lines.csv", index=False, float_format="%.4f")
    return Path("lines.csv")


def render(g, filename):
    data = pd.read_csv(filename).set_index("agc")
    assert np.array_equal(data.index, g.agc)
    assert np.array_equal(data.columns.astype(int), edges[:-1] + 4)
    fig = plt.figure(figsize=(12, 9.7), dpi=108, facecolor=BG)

    def txt(x, y, s, z, c=WHITE, b="normal", ha="left"):
        fig.text(x, y, s, color=c, weight=b, fontsize=z, va="center", ha=ha)

    txt(0.055, 0.944, "127 pairs of Arecibo spectra", 23, WHITE, "bold")
    txt(0.944, 0.94, "ALFALFA   /   21 cm", 14, MUTED, "bold", "right")
    colors = LinearSegmentedColormap.from_list(
        "flux",
        [
            "#090f23",
            "#19234d",
            "#4e377e",
            "#954483",
            "#dc6261",
            "#ffa053",
            "#ffda82",
            "#fff9d7",
        ],
    )
    colors.set_bad("#919da8")
    norm = Normalize(-1.7, 5.5)
    for left, q, title in [
        (0.059, 0, "Dark galaxy candidates"),
        (0.53, -1, "Matched controls"),
    ]:
        d = g[g.Q == q]
        txt(left, 0.863, title, 17, WHITE, "bold")
        txt(left, 0.818, f"{d.DR2.sum()} FAST matches", 14, CYAN, "bold")
        ax = fig.add_axes([left, 0.227, 0.384, 0.55])
        ax.imshow(
            data.loc[d.agc].values,
            cmap=colors,
            norm=norm,
            aspect="auto",
            interpolation="nearest",
            extent=(-200, 200, 127, 0),
        )
        ax.tick_params(length=0, labelsize=12, colors=MUTED, pad=7)
        ax.set(yticks=[], xticks=[-200, -100, 0, 100, 200])
        for s in ax.spines.values():
            s.set_visible(False)
        ax = fig.add_axes([left + 0.394, 0.227, 0.014, 0.55])
        ax.imshow(
            np.where(
                d.DR2.values[:, None, None],
                np.array([91, 233, 222]),
                np.array([29, 43, 66]),
            ).astype("uint8"),
            aspect="auto",
            interpolation="nearest",
        )
        ax.axis("off")
    txt(
        0.5,
        0.155,
        "Velocity relative to the Arecibo line centre  (km/s)",
        14,
        WHITE,
        ha="center",
    )
    bar = fig.add_axes([0.059, 0.085, 0.31, 0.017])
    cb = fig.colorbar(
        ScalarMappable(norm=norm, cmap=colors),
        cax=bar,
        orientation="horizontal",
        ticks=[-1, 0, 1, 2, 3, 4, 5],
    )
    cb.outline.set_visible(False)
    cb.ax.tick_params(colors=MUTED, length=0, labelsize=11, pad=6)
    txt(0.392, 0.094, "Flux / noise", 12, MUTED)
    txt(0.545, 0.094, "▍ FAST match", 13, CYAN, "bold")
    txt(0.726, 0.094, "Rows run narrow to broad", 12, MUTED)
    fig.canvas.draw()
    img = Image.fromarray(np.asarray(fig.canvas.buffer_rgba())[:, :, :3].copy())
    img.save("spectra.webp", quality=88, method=6)
    plt.close(fig)


if __name__ == "__main__":
    g = paired()
    render(
        g, rebuild(g, Path(sys.argv[1])) if len(sys.argv) > 1 else HERE / "lines.csv"
    )
