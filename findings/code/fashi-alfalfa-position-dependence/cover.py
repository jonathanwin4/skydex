"""Make the optical cutouts, offset plot and coordinate comparison from survey tables and optical FITS.

Run reproduce.py first. From this directory, run python3 cover.py
with Python 3.12, pandas, NumPy, SciPy, matplotlib, astropy, Pillow and requests.
Run from the code directory. This writes five WebP files there.
"""

import csv
import hashlib
import json
import sys
from decimal import Decimal
from pathlib import Path

import matplotlib.patheffects as pe
import matplotlib.pyplot as plt
import numpy as np
import requests
from astropy.io import fits
from astropy.wcs import WCS
from matplotlib.patches import Arc
from PIL import Image
from scipy.ndimage import gaussian_filter

HERE = Path(__file__).resolve().parent
# AGC, field name, FASHI ID, plot width (pixels), Legacy Surveys DR10 URL and expected digest.
FIELDS = [
    (
        1466,
        "NGC 772",
        20260014441,
        916,
        "https://www.legacysurvey.org/viewer/fits-cutout?ra=29.83167&dec=19.00778&pixscale=0.33&layer=ls-dr10&size=1024&bands=grz",
        "048e9f4f0d4c88a978015d7244c2c3dfb850175421fc973b9801e7ad40d3ab6d",
    ),
    (
        7772,
        "NGC 4565",
        20260116838,
        860,
        "https://www.legacysurvey.org/viewer/fits-cutout?ra=189.08751&dec=25.98694&pixscale=1.1&layer=ls-dr10&size=1024&bands=grz",
        "1e0ee6983f0946e7f1e487b3cc0d1c53ee26bdc421d9c780198176778633ff19",
    ),
    (
        8853,
        "NGC 5364",
        20260132282,
        940,
        "https://www.legacysurvey.org/viewer/fits-cutout?ra=209.05000&dec=5.01444&pixscale=0.395&layer=ls-dr10&size=1024&bands=grz",
        "7c0e4edfb3ea0af8060ff7cc70dea05e46228bef690f49163f789c89fd06f01f",
    ),
]

INK = "#f5f8ff"
CYAN = "#55fff0"
GOLD = "#ffb751"
NIGHT = "#060c18"


def check_catalogs(folder):
    """Resolve the positions independently in both catalogs, at the original decimal precision."""
    hashes = json.loads((HERE / "inputs.json").read_text())

    def read(name, key, ids):
        path = folder / name
        assert hashlib.sha256(path.read_bytes()).hexdigest() == hashes[name]
        with path.open() as f:
            return {int(r[key]): r for r in csv.DictReader(f) if int(r[key]) in ids}

    alf = read("alfalfa.csv", "AGCNr", {x[0] for x in FIELDS})
    fas = read("fashi2.csv", "fashi_id", {x[2] for x in FIELDS})
    with (HERE / "exact.csv").open() as f:
        pairs = {(int(t["FASHI_DR2"]), int(t["AGC"])) for t in csv.DictReader(f)}
    assert len(pairs) == 9127
    verified = []
    for agc, name, fid, width, url, digest in FIELDS:
        assert (fid, agc) in pairs
        f, a = fas[fid], alf[agc]
        pos1 = (Decimal(f["ra"]), Decimal(f["dec"]))
        pos2 = (Decimal(a["RAdeg_HI"]), Decimal(a["DECdeg_HI"]))
        assert pos1 == pos2
        assert a["Name"].replace(".", "").strip() == name.replace("NGC ", "N")
        verified.append((name, agc, width, url, digest, pos1, pos2))
    return verified


def optical(path, url, digest):
    if not path.exists():
        r = requests.get(url, timeout=90)
        r.raise_for_status()
        assert hashlib.sha256(r.content).hexdigest() == digest, (
            "Check for revised cutout"
        )
        path.write_bytes(r.content)
    assert hashlib.sha256(path.read_bytes()).hexdigest() == digest
    image, header = fits.getdata(path, header=True)
    assert image.shape == (3, 1024, 1024) and header["BANDS"] == "grz"
    w = WCS(header, naxis=2)
    # North up, east left. Sky subtraction, mild smoothing and an asinh stretch.
    assert w.pixel_scale_matrix[0, 0] < 0 and w.pixel_scale_matrix[1, 1] > 0
    assert max(abs(w.pixel_scale_matrix[0, 1]), abs(w.pixel_scale_matrix[1, 0])) < 1e-10
    bands = [
        gaussian_filter(np.nan_to_num(b - np.nanmedian(b)) * k, 0.33)
        for b, k in zip(image, [2.17, 1.13, 0.64])
    ]
    g, r, z = bands
    rgb = np.stack([z, 0.76 * r + 0.12 * (z + g), g], axis=-1)
    lum = np.maximum(0.0001, rgb.mean(axis=-1, keepdims=True))
    rgb = rgb * np.arcsinh(17 * lum) / lum / np.arcsinh(17 * 2.35)
    return w, np.clip(rgb + [0.023, 0.033, 0.055], 0, 1)


def draw(folder, idx, row):
    name, agc, width, url, digest, p, q = row
    w, rgb = optical(folder / f"{agc}.fits", url, digest)
    # Keep the optical image and the markers in the same WCS. The data
    # margins are chosen to leave room for the coordinate labels below.
    left = (1023 - width) / 2
    bottom = 511.5 - width * 0.565
    px, py = w.all_world2pix([[float(t[0]), float(t[1])] for t in (p, q)], 0).T
    xx = (px - left) / width
    yy = (py - bottom) / width
    assert np.allclose(xx, xx[0]) and np.allclose(yy, yy[0])
    scale = abs(w.pixel_scale_matrix[0, 0]) * 3600
    bar = 60 / (scale * width)
    fig = plt.figure(figsize=(9, 9), dpi=112, facecolor=NIGHT)
    ax = fig.add_axes([0, 0, 1, 1])
    ax.imshow(rgb, origin="lower", interpolation="bilinear")
    ax.set_xlim(left, left + width)
    ax.set_ylim(bottom, bottom + width)
    ax.axis("off")
    # Shade the text margins, keeping the sky unchanged around the source.
    top = fig.add_axes([0, 0, 1, 1])
    top.set(xlim=(0, 1), ylim=(0, 1))
    top.axis("off")
    t = np.linspace(0, 1, 900)
    margin = np.zeros((900, 1, 4))
    margin[..., :3] = [0.015, 0.029, 0.064]
    margin[:, 0, 3] = np.interp(
        t, [0, 0.155, 0.2, 0.33, 0.83, 1], [0.995, 0.97, 0.81, 0, 0, 0.77]
    )
    top.imshow(margin, extent=[0, 1, 0, 1], origin="lower", aspect="auto")

    def label(
        x, y, s, size, col=INK, weight="normal", align="left", family="DejaVu Sans"
    ):
        top.text(
            x,
            y,
            s,
            c=col,
            ha=align,
            va="center",
            fontsize=size,
            fontweight=weight,
            fontfamily=family,
        )

    label(0.049, 0.935, name, 32, INK, "bold")
    label(0.051, 0.882, "Legacy Surveys DR10   /   g r z", 13, "#d3dee9")
    for j in range(len(FIELDS)):
        x = 0.795 + j * 0.055
        top.plot(
            [x, x + 0.041],
            [0.94, 0.94],
            lw=3.1,
            color=INK if idx == j else "#63707e",
            solid_capstyle="round",
        )
    label(0.949, 0.885, "N ↑   E ←", 14, INK, align="right")
    rim = [pe.Stroke(linewidth=6, foreground="#031122", alpha=0.86), pe.Normal()]
    for i, (color, cat, u, v, pos) in enumerate(
        [(CYAN, "FASHI DR2", xx[0], yy[0], p), (GOLD, "ALFALFA", xx[1], yy[1], q)]
    ):
        start = 90 if i == 0 else -90
        top.add_patch(
            Arc(
                (u, v),
                0.059,
                0.059,
                theta1=start + 6,
                theta2=start + 174,
                lw=3.1,
                color=color,
                path_effects=rim,
            )
        )
        sign = -1 if i == 0 else 1
        top.plot(
            [u + sign * 0.021, u + sign * 0.041],
            [v, v],
            c=color,
            lw=2.7,
            path_effects=rim,
        )
        line = 0.121 - 0.071 * i
        top.scatter([0.061], [line], s=106, c=color)
        label(0.09, line, cat, 17.8, color, "bold")
        for coord, val in zip([0.592, 0.94], [f"{pos[0]:.5f}°", f"{pos[1]:+.5f}°"]):
            label(coord, line, val, 18, INK, "normal", "right", "DejaVu Sans Mono")
    top.plot([0.94 - bar, 0.94], [0.255] * 2, lw=2.4, c=INK)
    label(0.94 - bar / 2, 0.279, "1′", 14, INK, align="center")
    for x, s in zip([0.052, 0.592, 0.94], ["RADIO CATALOG", "RA", "DEC"]):
        label(x, 0.196, s, 12.3, "#bccfe0", "bold", "left" if x < 0.1 else "right")
    top.plot([0.052, 0.94], [0.166, 0.166], lw=1, c="#b2bdd7", alpha=0.5)
    fig.canvas.draw()
    frame = Image.fromarray(np.asarray(fig.canvas.buffer_rgba())[:, :, :3].copy())
    plt.close(fig)
    return frame


def sky_frames(folder, rows):
    """Square, north-up optical fields. Skydex draws each radio crosshair."""
    for name, agc, width, url, digest, p, q in rows:
        w, rgb = optical(folder / f"{agc}.fits", url, digest)
        lo = (1024 - width) // 2
        assert 2 * lo + width == 1024
        x, y = w.all_world2pix([[float(p[0]), float(p[1])]], 0)[0]
        # Web pixels run from the top. FITS pixel 0 has its centre half a pixel in.
        u, v = (x + 0.5 - lo) / width, 1 - (y + 0.5 - lo) / width
        assert 0 < u < 1 and 0 < v < 1
        length = abs(w.pixel_scale_matrix[0, 0]) * 3600 * width
        print(
            name,
            "field width",
            round(length, 3),
            "arcsec, marker",
            round(u, 6),
            round(v, 6),
        )
        f = plt.figure(figsize=(5.12, 5.12), dpi=100)
        ax = f.add_axes([0, 0, 1, 1])
        ax.imshow(
            rgb[lo : lo + width, lo : lo + width],
            origin="lower",
            interpolation="lanczos",
            interpolation_stage="rgba",
        )
        ax.axis("off")
        f.canvas.draw()
        data = Image.fromarray(np.asarray(f.canvas.buffer_rgba())[:, :, :3].copy())
        data.save(name.lower().replace(" ", "") + ".webp", quality=93, method=6)
        plt.close(f)


def offsets(rows):
    """Radio positions relative to the listed optical counterparts, for mutual pairs."""
    import pandas as pd
    from astropy.coordinates import SkyCoord

    d = pd.read_csv(HERE / "results" / "fashi2_mutual.csv")
    t = d.loc[d.same & d.offset_to_OC.notna()].copy()
    assert len(d) == 28438 and d.same.sum() == 9079 and len(t) == 9001
    opt = SkyCoord(t.A_RAdeg_OC, t.A_DECdeg_OC, unit="deg")
    radio = SkyCoord(t.ra, t.dec, unit="deg")
    east, north = opt.spherical_offsets_to(radio)
    x, y = -east.arcsec, north.arcsec
    sep = opt.separation(radio).arcsec
    assert np.allclose(sep, t.offset_to_OC, atol=0.0001)
    outside = sep > 45
    assert outside.sum() == 562 and (sep > 90).sum() == 17
    fig = plt.figure(figsize=(9, 9), dpi=110, facecolor=NIGHT)

    def text(x, y, s, size, color=INK, bold=False, align="left"):
        fig.text(
            x,
            y,
            s,
            ha=align,
            va="center",
            color=color,
            weight="bold" if bold else "normal",
            fontsize=size,
        )

    text(0.055, 0.937, "Radio positions relative to starlight", 24, INK, True)
    text(
        0.057, 0.88, "9,001 pairs aligned on their optical counterparts", 16, "#b7cadc"
    )
    a = fig.add_axes([0.05, 0.153, 0.90, 0.683], facecolor=NIGHT)
    a.set(aspect="equal", xlim=(-115, 115), ylim=(-95, 95))
    a.axis("off")
    for r in [15, 30, 45, 60, 75, 90]:
        a.add_patch(
            plt.Circle(
                (0, 0), r, color="#445369", fill=False, lw=0.72, alpha=0.63, zorder=0
            )
        )
    for i in range(0, 180, 30):
        ang = np.deg2rad(i)
        a.plot(
            np.array([-90, 90]) * np.cos(ang),
            np.array([-90, 90]) * np.sin(ang),
            lw=0.68,
            color="#344359",
            alpha=0.66,
            zorder=0,
        )
    for sel, c, sz, alpha in [
        (~outside, CYAN, 10, 0.27),
        (outside & (sep <= 90), GOLD, 13, 0.8),
    ]:
        a.scatter(x[sel], y[sel], s=sz, c=c, edgecolors="none", alpha=alpha)
    a.add_patch(
        plt.Circle((0, 0), 45, fill=False, lw=1.35, color="#fcc88c", ls=(0, (3, 3)))
    )
    a.text(-104, 80, "N ↑   E ←", fontsize=12, color="#a8bfd2")
    a.text(-104, -82, "90″ radius", fontsize=12, color="#a8bfd2")
    a.plot(0, 0, marker="+", ms=12, mew=2.2, c=NIGHT, zorder=5)
    for row, (tx, ty) in zip(rows, [(68, 51), (48, 77), (61, -58)]):
        name, agc, _, _, _, _, _ = row
        (i,) = np.flatnonzero(
            (t.A_AGC == agc) & (t.fid == next(g[2] for g in FIELDS if g[0] == agc))
        )
        a.plot(x[i], y[i], "o", ms=10, mec=NIGHT, mfc="none", mew=4, zorder=5)
        a.plot(x[i], y[i], "o", ms=10, mec=INK, mfc="none", mew=1.8, zorder=6)
        ann = a.annotate(
            f"{name}\n{sep[i]:.1f}″",
            xy=(x[i], y[i]),
            xytext=(tx, ty),
            fontsize=13.5,
            weight="bold",
            ha="left",
            va="center",
            color=INK,
            arrowprops={"arrowstyle": "-", "color": INK, "shrinkB": 7, "lw": 1.3},
            bbox={"fc": NIGHT, "ec": "none", "alpha": 0.86, "pad": 2},
            zorder=4,
        )
        ann.arrow_patch.set_path_effects(
            [pe.Stroke(linewidth=3, foreground=NIGHT), pe.Normal()]
        )
    text(0.055, 0.111, "●  8,439 within 45″", 17, CYAN, True)
    text(0.945, 0.111, "●  562 beyond 45″", 17, GOLD, True, "right")
    text(
        0.055,
        0.051,
        "Counts include the 17 positions beyond the edge of the map.",
        13,
        "#adbed3",
    )
    fig.canvas.draw()
    panel = Image.fromarray(np.asarray(fig.canvas.buffer_rgba())[:, :, :3].copy())
    plt.close(fig)
    for quality in [92, 90, 88, 85, 82, 78, 74]:
        panel.save("radio-offsets.webp", quality=quality, method=6)
        if Path("radio-offsets.webp").stat().st_size < 149000:
            break
    else:
        raise ValueError("Check Skydex file size limit")


def main():
    table = Path(sys.argv[1]) if len(sys.argv) > 1 else HERE / "input"
    folder = Path(sys.argv[2]) if len(sys.argv) > 2 else table
    rows = check_catalogs(table)
    sky_frames(folder, rows)
    offsets(rows)
    frames = [draw(folder, i, row) for i, row in enumerate(rows)]
    dest = Path("shared-positions.webp")
    for quality in [87, 86, 84, 82, 80, 78, 76, 74, 70, 66, 62, 58, 54]:
        frames[0].save(
            dest,
            "WEBP",
            save_all=True,
            append_images=frames[1:],
            duration=3600,
            loop=0,
            quality=quality,
            method=5,
        )
        print(quality, dest.stat().st_size)
        if dest.stat().st_size < 149000:
            break
    else:
        raise ValueError("Check the Skydex size limit")


if __name__ == "__main__":
    main()
