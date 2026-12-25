"""Run python3 presentation.py [--gif] in this directory.
Use Python 3.12, NumPy, pandas, Matplotlib, Pillow, Astropy, SciPy and requests.
"""

import hashlib
import sys
from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
from astropy.io import fits
from astropy.wcs import WCS
from matplotlib.patches import Arc
from PIL import Image
from scipy.ndimage import gaussian_filter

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


def colorfield(path):
    data, h = fits.getdata(path, header=True)
    w = WCS(h, naxis=2)
    assert data.shape == (3, 512, 512) and h["BANDS"] == "grz"
    assert w.pixel_scale_matrix[0, 0] < 0 < w.pixel_scale_matrix[1, 1]
    assert (
        max(abs(w.pixel_scale_matrix[0, 1]), abs(w.pixel_scale_matrix[1, 0])) < 1.0e-10
    )
    g, r, z = [
        gaussian_filter(np.nan_to_num(b - np.nanmedian(b)) * k, 0.90)
        for b, k in zip(data, [2.07, 1.13, 0.67])
    ]
    rgb = np.stack([z, 0.8 * r + 0.1 * (g + z), g], axis=-1)
    lev = np.maximum(0.0001, rgb.mean(axis=-1, keepdims=True))
    rgb = rgb * np.arcsinh(18 * lev) / lev / np.arcsinh(18 * 2.25)
    return Image.fromarray(
        (255 * np.clip(rgb[::-1] + [0.024, 0.037, 0.068], 0, 1)).astype("uint8")
    ), w


import requests


def download(name):
    url, digest = fields[name]
    p = Path(name + ".fits")
    if not p.exists():
        r = requests.get(url, timeout=90)
        r.raise_for_status()
        assert hashlib.sha256(r.content).hexdigest() == digest
        p.write_bytes(r.content)
    assert hashlib.sha256(p.read_bytes()).hexdigest() == digest
    return p


fields = {
    "agc102879": (
        "https://www.legacysurvey.org/viewer/fits-cutout?ra=12.35042&dec=31.90611&pixscale=0.52&layer=ls-dr10&size=512&bands=grz",
        "84796b4118cf4e9f95d6bc722ff8fb5b0e68942863e3d4ef332301790ec74c30",
    ),
    "agc337038": (
        "https://www.legacysurvey.org/viewer/fits-cutout?ra=350.07458&dec=16.21722&pixscale=0.52&layer=ls-dr10&size=512&bands=grz",
        "227bd3cc7f35f800e8ff0666898db3c5d7993700b16704f30756621efeaeb72c",
    ),
    "agc323116": (
        "https://www.legacysurvey.org/viewer/fits-cutout?ra=340.29999&dec=33.51722&pixscale=0.52&layer=ls-dr10&size=512&bands=grz",
        "97802c4f21aecb7b671078499a52d53d52ecf2ef8a94d0639650feac4351a20a",
    ),
    "agc749022": (
        "https://www.legacysurvey.org/viewer/fits-cutout?ra=328.28&dec=15.35806&pixscale=0.52&layer=ls-dr10&size=512&bands=grz",
        "e5af210e601fc7386ca1411ec6c67c2bea600e1bde68a56e22d2763e7eeb25cf",
    ),
}
table = pd.read_csv("audit_sample.csv")
x = table[table.Q == 0].set_index("pair").sort_index()
c = table[table.Q == -1].set_index("pair").sort_index()
assert x.index.equals(c.index) and len(x) == len(c) == 142
labels = ["Both matched", "Control only", "Candidate only", "Neither matched"]
cases = [(1, 1), (0, 1), (1, 0), (0, 0)]
groups = [x[(x.fid.notna() == u) & (c.fid.notna() == v)] for u, v in cases]
counts = list(map(len, groups))
assert counts == [53, 66, 3, 20]
frames = []
for i, g in enumerate(groups):
    a = g.sort_values(["snr", "agc"], ascending=[False, True]).iloc[0]
    agc = int(a.agc)
    name = "agc" + str(agc)
    field, w = colorfield(download(name))
    x0, y0 = w.all_world2pix([[a.ra, a.dec]], 0)[0]
    assert np.hypot(x0 - 255.5, y0 - 255.5) < 0.001
    fig = plt.figure(figsize=(12, 6.55), facecolor=bg, dpi=90)
    textat(fig, 0.039, 0.918, "AGC " + str(agc), 24, base, True)
    textat(fig, 0.039, 0.836, "ALFALFA candidate     /     optical field", 15, dim)
    ax = box(fig, [0.038, 0.164, 0.406, 0.625])
    ax.imshow(field, extent=[-133.12, 133.12, -133.12, 133.12])
    for deg in [45, 135, 225, 315]:
        ax.add_patch(
            Arc((0, 0), 42, 42, theta1=deg - 19, theta2=deg + 19, color=accent, lw=1.8)
        )
    ax.plot([-115, -55], [-116, -116], color=base, lw=2)
    ax.text(-85, -106, "1′", ha="center", color=base, fontsize=14)
    textat(fig, 0.038, 0.099, "Brackets mark the radio position.", 15, accent, True)
    textat(
        fig, 0.038, 0.047, "Legacy Surveys DR10    ·    north up, east left", 13, dim
    )
    textat(fig, 0.498, 0.918, "Which pairs match FAST?", 22, base, True)
    textat(fig, 0.498, 0.836, "142 pairs    /    FASHI DR2 catalog matches", 15, dim)
    for j, (label, n) in enumerate(zip(labels, counts)):
        y = 0.723 - 0.132 * j
        col = accent if i == j else dim
        textat(fig, 0.498, y, label, 15, col, i == j)
        textat(fig, 0.947, y, str(n), 17, col, True, "right")
        box(fig, [0.498, y - 0.06, 0.444, 0.027], "#18283f")
        box(
            fig,
            [0.498, y - 0.06, 0.444 * n / 70, 0.027],
            accent if i == j else "#527493",
        )
    textat(fig, 0.498, 0.195, "Matched candidates", 15, dim)
    textat(fig, 0.947, 0.195, f"{x.fid.count()}  /  142", 17, base, True, "right")
    textat(fig, 0.498, 0.126, "Matched controls", 15, dim)
    textat(fig, 0.947, 0.126, f"{c.fid.count()}  /  142", 17, base, True, "right")
    textat(fig, 0.498, 0.047, "A missing match does not rule out real gas.", 13, dim)
    print(labels[i], agc)
    frames.append(capture(fig))
movie("radio-pairs", frames, [2400] * 4)
