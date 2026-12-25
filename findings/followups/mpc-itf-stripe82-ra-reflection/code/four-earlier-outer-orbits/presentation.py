"""After rerun.py, run python3 presentation.py [--gif] in the code directory."""

import sys
from pathlib import Path

sys.path.insert(0, str(Path.cwd()))
import numpy as np
import pandas as pd
from astropy.io import fits
from astropy.wcs import WCS
from cfht import cal, rawgaia
from matplotlib import pyplot as plt
from matplotlib.colors import LinearSegmentedColormap
from matplotlib.patches import Arc
from PIL import Image
from scipy.ndimage import gaussian_filter, map_coordinates

df = pd.read_csv("megacam.csv")
df = (
    df[(df.object == "2014TK115") & df.utc.str.startswith("2004-09-12")]
    .sort_values("mjd")
    .copy()
)
df["t"] = df.mjd
assert len(df) == 4
ra, dec = df.RA_pred.mean(), df.DE_pred.mean()
cs = np.cos(np.deg2rad(dec))
# Plot in arcsec west and north, same grid in every exposure
north, west = np.mgrid[-8:8:360j, -12:12:540j]
cmap = LinearSegmentedColormap.from_list(
    "sky", ["#040611", "#0f182c", "#253848", "#597380", "#b9d0d4", "#fffdf3"]
)
bg = "#060c18"
base = "#eff6fa"
accent = "#64ecdb"
dim = "#acbfd5"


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


gold = "#ffba61"
xobs = (ra - df.ra_obs.to_numpy()) * cs * 3600
yobs = (df.dec_obs.to_numpy() - dec) * 3600
xp = (ra - df.RA_pred.to_numpy()) * cs * 3600
yp = (df.DE_pred.to_numpy() - dec) * 3600
dist = np.hypot(xobs[-1] - xobs[0], yobs[-1] - yobs[0])
minutes = round((df.mjd.iloc[-1] - df.mjd.iloc[0]) * 1440)
assert np.hypot(xobs - xp, yobs - yp).max() < 0.30
import hashlib

checks = pd.read_csv("cfmanifest.csv").set_index(["object", "image"])
frames = []
for i, r in enumerate(df.itertuples()):
    p = Path("additional/2014TK115_" + r.image[:-3])
    assert (
        hashlib.sha256(p.read_bytes()).hexdigest()
        == checks.loc[(r.object, r.image), "sha256"]
    )
    with fits.open("additional/2014TK115_" + r.image[:-3]) as h:
        d = h[int(r.HDU)]
        w = WCS(d.header)
        xy = w.all_world2pix([[r.RA_pred, r.DE_pred]], 0)[0]
        shift, _, width, _, _, lin = cal(r, rawgaia(r.ref), w, d.data, *xy)
        assert np.linalg.norm(xy + shift - [r.x, r.y]) < 0.02
        pix = w.all_world2pix(
            np.c_[ra - west.ravel() / 3600 / cs, dec + north.ravel() / 3600], 0
        )
        pix += (pix - xy) @ lin + shift
        x, y = pix.T
        im = d.data.astype(float)
        ok = np.isfinite(im) & (im > 0) & (im < 60000)
        im[~ok] = np.median(im[ok])
        # Modest seeing-scale smoothing and local background subtraction
        v = gaussian_filter(im, 1.6) - gaussian_filter(im, 13)
        patch = v[:200, int(r.x) - 140 : int(r.x) + 140]
        sky = np.median(patch)
        noise = 1.4826 * np.median(abs(patch - sky))
        grid = map_coordinates((v - sky) / noise, [y, x], order=1, cval=np.nan).reshape(
            west.shape
        )
        print(
            r.image,
            "edge fraction",
            np.isnan(grid).mean(),
            np.nanpercentile(grid, [0, 50, 95, 100]),
        )
        wx = (ra - r.RA_pred) * cs * 3600
        ny = (r.DE_pred - dec) * 3600
        fig = plt.figure(figsize=(12, 6.75), facecolor=bg, dpi=100)
        textat(fig, 0.035, 0.924, "2014 TK115", 27, base, True)
        textat(
            fig,
            0.035,
            0.853,
            "CFHT / MegaCam    ·    12 Sep 2004    ·    110 s",
            15,
            dim,
        )
        textat(fig, 0.535, 0.924, f"{dist:.1f}″ in {minutes} minutes", 25, base, True)
        textat(
            fig,
            0.535,
            0.853,
            "Candidate track    /    west and north in arcsec",
            15,
            dim,
        )
        ax = fig.add_axes([0.035, 0.208, 0.448, 0.597])
        ax.imshow(
            np.arcsinh(grid / 2.3),
            extent=(-12, 12, -8, 8),
            origin="lower",
            vmin=-0.87,
            vmax=2.25,
            cmap=cmap,
        )
        ax.set_xlim(-10, 10)
        ax.set_ylim(-7.5, 7.5)
        ax.axis("off")
        for a in [45, 135, 225, 315]:
            ax.add_patch(
                Arc(
                    (wx, ny),
                    2.8,
                    2.8,
                    theta1=a - 20,
                    theta2=a + 20,
                    color=accent,
                    lw=2.1,
                )
            )
        ax.plot([7, 9], [-6.55] * 2, color=base, lw=2.5)
        ax.text(8, -6.1, "2″", color=base, fontsize=13, ha="center")
        ax.text(-9.35, 6.2, "N ↑    E ←", color=base, fontsize=13, weight="bold")
        p = box(fig, [0.535, 0.208, 0.43, 0.597])
        p.set(xlim=(-5, 5), ylim=(-3.905, 3.905))
        for j in [-4, -2, 0, 2, 4]:
            p.axvline(j, lw=0.85, color="#263b55")
            p.text(
                j, -3.5, str(j).replace("-", "−"), ha="center", color=dim, fontsize=12
            )
        for j in [-2, 0, 2]:
            p.axhline(j, lw=0.85, color="#263b55")
            p.text(-4.85, j + 0.12, str(j).replace("-", "−"), color=dim, fontsize=12)
        p.plot(xp, yp, ls=(0, (3, 3)), color=accent, lw=1.5)
        p.scatter(xobs, yobs, color=gold, s=62, zorder=3)
        p.scatter(
            xp, yp, facecolors="none", edgecolors=accent, s=170, lw=1.65, zorder=4
        )
        p.scatter([xobs[i]], [yobs[i]], color=gold, alpha=0.19, s=1250, zorder=2)
        p.scatter(
            [xobs[i]],
            [yobs[i]],
            edgecolors=gold,
            facecolors="none",
            s=780,
            lw=1.5,
            zorder=5,
        )
        for j in range(4):
            p.text(
                xp[j],
                yp[j] + 0.72,
                df.iloc[j].utc[11:16],
                ha="center",
                fontsize=13,
                color=base if i == j else dim,
                weight="bold" if i == j else "normal",
            )
        textat(fig, 0.035, 0.128, r.utc[11:] + " UTC", 18, base, True)
        textat(fig, 0.483, 0.128, f"{i + 1}  /  4", 16, accent, True, "right")
        for j in range(4):
            box(
                fig,
                [0.236 + 0.048 * j, 0.125, 0.040, 0.008],
                accent if i == j else "#31445e",
            )
        textat(
            fig,
            0.035,
            0.061,
            "Brackets mark the prediction from later data.",
            14,
            accent,
        )
        textat(fig, 0.535, 0.128, "○  Predicted", 16, accent, True)
        textat(fig, 0.762, 0.128, "●  Measured", 16, gold, True)
        textat(fig, 0.535, 0.061, "Both panels have north up and east left.", 14, dim)
        frames.append(capture(fig))
movie("tk115-track", frames, [1200, 950, 950, 1550])


# Fixed osculating elements, Kepler motion for orientation only.
def project(r, E):
    p, node, inc = np.deg2rad([r.w, r.Om, r.inc])
    x = r.a * (np.cos(E) - r.e)
    y = r.a * np.sqrt(1 - r.e**2) * np.sin(E)
    X = x * np.cos(p) - y * np.sin(p)
    Y = (x * np.sin(p) + y * np.cos(p)) * np.cos(inc)
    return np.array(
        [X * np.cos(node) - Y * np.sin(node), X * np.sin(node) + Y * np.cos(node)]
    )


def at_year(r, year):
    dt = (pd.Timestamp(year, 7, 1) - pd.Timestamp(r.epoch)).days
    m = np.deg2rad(r.M + r.n * dt)
    E = m
    for _ in range(9):
        E -= (E - r.e * np.sin(E) - m) / (1 - r.e * np.cos(E))
    assert abs(E - r.e * np.sin(E) - m) < 1e-9
    return project(r, E)


cat = pd.read_csv("MPCORB.csv").set_index("packed")
# Proposed and published arc lengths, in years, rounded as in the article.
examples = [
    ("K14TB5K", "2014 TK115", 21.43, 12.08, accent),
    ("q9823", "2010 PP81", 22.43, 15.33, gold),
    ("s3734", "2014 OL394", 16.13, 11.41, "#db9dfa"),
    ("K10VP3E", "2010 VE253", 21.65, 16.49, "#7eaeff"),
]
frames = []
for year in range(2004, 2027, 2):
    fig = plt.figure(figsize=(12, 6.75), facecolor=bg, dpi=90)
    textat(fig, 0.037, 0.922, "Four outer Solar System orbits", 23, base, True)
    textat(fig, 0.037, 0.855, "Model positions on 1 July", 15, dim)
    textat(fig, 0.462, 0.855, str(year), 19, accent, True, "right")
    a = box(fig, [0.036, 0.055, 0.422, 0.75], bg)
    a.set_aspect("equal")
    a.set(xlim=(-75, 55), ylim=(-64, 66))
    theta = np.linspace(0, 2 * np.pi, 500)
    for radius in [15, 30, 45, 60]:
        a.plot(
            radius * np.cos(theta),
            radius * np.sin(theta),
            color="#23324b",
            lw=1,
            ls=(0, (3, 4)),
        )
    a.plot(0, 0, marker="o", ms=10, color="#fff0b0")
    a.text(0, -6, "Sun", color=base, ha="center", fontsize=12)
    textat(fig, 0.535, 0.923, "Years of observations", 23, base, True)
    textat(fig, 0.535, 0.855, "Proposed extension", 15, accent)
    textat(fig, 0.949, 0.855, "MPC record", 15, dim, False, "right")
    for k, (key, name, total, existing, c) in enumerate(examples):
        r = cat.loc[key]
        assert name in r["name"]
        a.plot(*project(r, theta), lw=1.7, color=c, alpha=0.82)
        x, y = at_year(r, year)
        for size, opacity in [(22, 0.1), (15, 0.16), (8, 0.97)]:
            a.plot(x, y, "o", ms=size, color=c, alpha=opacity, mew=0)
        ty = 0.753 - k * 0.157
        textat(fig, 0.535, ty, name, 16, c, True)
        textat(
            fig,
            0.95,
            ty,
            f"{existing:.2f}  →  {total:.2f} yr",
            15,
            base,
            False,
            "right",
        )
        s = 0.409 / 23
        box(fig, [0.535, ty - 0.061, (total - existing) * s, 0.025], c)
        box(
            fig,
            [0.535 + (total - existing) * s + 0.003, ty - 0.061, existing * s, 0.025],
            "#7a92ae",
        )
    a.plot([-71, -51], [-55, -55], color=base, lw=2)
    a.text(-61, -51, "20 au", fontsize=12, color=base, ha="center")
    textat(fig, 0.535, 0.145, "View from ecliptic north   ·   fixed elements", 14, dim)
    textat(fig, 0.535, 0.082, "Earlier dates await confirmation.", 14, base)
    frames.append(capture(fig))
movie("four-orbits", frames, [1200] + [400] * 10 + [1300])
