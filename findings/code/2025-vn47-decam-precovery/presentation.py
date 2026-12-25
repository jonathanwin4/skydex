"""After restoring the original inputs, run python3 presentation.py [--gif] from this directory."""

import hashlib
import sys
from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
from astropy.io import fits
from astropy.time import Time
from astropy.wcs import WCS
from matplotlib.colors import LinearSegmentedColormap
from matplotlib.patches import Arc
from PIL import Image
from scipy.ndimage import gaussian_filter, map_coordinates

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


name = "2025 VN47"
date = "3 Jul 2014"
camera = "Blanco / DECam"
stem = "vn47"
ref = pd.read_csv("manifest.csv").set_index("path")
red = pd.read_csv("red.csv")
d = red[(red.used) & red.nm.str.startswith("c4d_140703")].sort_values("mjd")
fit = pd.read_csv("fit.csv").query("night=='2014-07-03'").sort_values("mjd")
assert len(d) == len(fit) == 8 and np.allclose(d.mjd, fit.mjd, rtol=0, atol=1e-6)
mjd = d.mjd.to_numpy()
obsra = d.ra.to_numpy()
obsde = d.dec.to_numpy()
# In fit.csv the offsets are post-2016 prediction minus observed position.
pra = obsra + fit.post2016_east.to_numpy() / 3600 / np.cos(np.deg2rad(obsde))
pde = obsde + fit.post2016_north.to_numpy() / 3600


def pixels(row, world):
    p = "detectors/" + row.nm + ".fits"
    assert hashlib.sha256(Path(p).read_bytes()).hexdigest() == ref.loc[p, "sha256"]
    with fits.open(p) as h:
        hd = h[1]
        w = WCS(hd.header)
        offset = [row.dx, row.dy]
        xy = w.all_world2pix([[row.ra, row.dec]], 0)[0] + offset
        assert np.linalg.norm(xy - [row.cx, row.cy]) < 0.02
        return hd.data.astype(float), w.all_world2pix(world, 0) + offset


ra, dec = pra.mean(), pde.mean()
cs = np.cos(np.deg2rad(dec))
xp = (ra - pra) * cs * 3600
yp = (pde - dec) * 3600
xm = (ra - obsra) * cs * 3600
ym = (obsde - dec) * 3600
labels = [v[11:16] for v in Time(mjd + 30.0 / 86400, format="mjd", scale="utc").isot]
dist = np.hypot(xm[-1] - xm[0], ym[-1] - ym[0])
minutes = round((mjd[-1] - mjd[0]) * 1440)
print(name, labels, dist, minutes, "arcsec offset", max(np.hypot(xp - xm, yp - ym)))
side = 10.0
north, west = np.mgrid[0:512, 0:512]
north = (north - 255.5) * side / 512
west = (west - 255.5) * side / 512
world = np.c_[ra - west.ravel() / 3600 / cs, dec + north.ravel() / 3600]
cmap = LinearSegmentedColormap.from_list(
    "stars", ["#020611", "#0b142a", "#21334a", "#607f97", "#bbd8e4", "#fff9e6"]
)
frames = []
for j, row in enumerate(d.itertuples()):
    arr, pix = pixels(row, world)
    x, y = pix.T
    i0 = int(x.min()) - 40
    i1 = int(x.max()) + 41
    j0 = int(y.min()) - 40
    j1 = int(y.max()) + 41
    assert min(x.min(), y.min(), arr.shape[1] - x.max(), arr.shape[0] - y.max()) > 1
    i0 = max(i0, 0)
    j0 = max(j0, 0)
    patch = arr[j0:j1, i0:i1].copy()
    valid = np.isfinite(patch)
    patch[~valid] = np.nanmedian(patch)
    v = gaussian_filter(patch, 1.3) - gaussian_filter(patch, 10.0)
    v -= np.median(v)
    noise = 1.4826 * np.median(abs(v))
    grid = map_coordinates(v / noise, [y - j0, x - i0], order=1).reshape(west.shape)
    sky = cmap(np.clip((np.arcsinh(grid / 2.5) + 0.95) / 3.18, 0, 1), bytes=True)[
        :, :, :3
    ]
    Image.fromarray(sky[::-1]).save(f"vn47-{j + 1:02}.webp", quality=91, method=6)
    wx, ny = xp[j], yp[j]
    print(
        j + 1,
        labels[j],
        round(0.5 + wx / side, 6),
        round(0.5 - ny / side, 6),
        round(float(grid.max()), 1),
    )
    fig = plt.figure(figsize=(12, 6.72), facecolor=bg, dpi=88)
    textat(fig, 0.035, 0.919, name, 26, base, True)
    textat(fig, 0.035, 0.851, camera + "   ·   " + date, 16, dim)
    textat(fig, 0.526, 0.919, f"{dist:.2f}″ in {minutes} minutes", 23, base, True)
    textat(fig, 0.526, 0.851, "Candidate track    /    angular offsets", 16, dim)
    a = box(fig, [0.037, 0.174, 0.414, 0.616], bg)
    a.imshow(sky, extent=[-5, 5, -5, 5], origin="lower")
    for t in [45, 135, 225, 315]:
        a.add_patch(
            Arc(
                (wx, ny),
                2.18,
                2.18,
                theta1=t - 17,
                theta2=t + 17,
                lw=2.15,
                color=accent,
            )
        )
    a.plot([3.35, 4.35], [-4.35] * 2, lw=2.5, color=base)
    a.text(3.85, -4.03, "1″", ha="center", color=base, fontsize=13)
    a.text(-4.6, 4.19, "N ↑    E ←", fontsize=13, color=base, weight="bold")
    ax = box(fig, [0.526, 0.174, 0.424, 0.616])
    lim = 2.36
    ax.set(xlim=(-lim, lim), ylim=(-lim, lim), aspect="equal")
    for u in [-2, -1, 0, 1, 2]:
        ax.axhline(u, lw=1, color="#253955")
        ax.axvline(u, lw=1, color="#253955")
    ax.plot(xp, yp, "--", lw=1.8, color=accent, alpha=0.8)
    ax.scatter(xm, ym, s=65, facecolor=gold, edgecolor=bg, linewidth=0.5, zorder=5)
    ax.scatter(xp, yp, s=170, lw=1.9, facecolor="none", edgecolor=accent, zorder=6)
    ax.scatter([xm[j]], [ym[j]], s=1080, facecolor=gold, alpha=0.22, zorder=3)
    ax.scatter(
        [xm[j]], [ym[j]], s=740, lw=1.7, facecolor="none", edgecolor=gold, zorder=7
    )
    for k in (0, len(d) - 1):
        ax.text(
            xp[k] + 0.39,
            yp[k] + 0.23,
            labels[k],
            color=base,
            fontsize=14,
            weight="bold",
            ha="center",
        )
    ax.text(-2.12, -2.06, "1″ per square", color=dim, fontsize=14)
    textat(fig, 0.037, 0.107, labels[j] + " UTC", 18, base, True)
    textat(fig, 0.45, 0.107, f"{j + 1}  /  {len(d)}", 17, accent, True, "right")
    textat(fig, 0.037, 0.049, "Brackets mark the predicted position.", 14, accent)
    textat(fig, 0.526, 0.107, "○  Predicted", 16, accent, True)
    textat(fig, 0.753, 0.107, "●  Measured", 16, gold, True)
    textat(fig, 0.526, 0.049, "North up, east left in both views.", 14, dim)
    frames.append(capture(fig))
movie(stem + "-track", frames, [1120] + [730] * (len(d) - 2) + [1470])
