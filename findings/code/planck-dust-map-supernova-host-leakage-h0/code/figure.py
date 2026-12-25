"""Reddening assigned to the Milky Way around two calibrators, in the map SH0ES uses and in Planck tau353."""
import sys

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
from astropy import units as u
from astropy.coordinates import SkyCoord
from matplotlib.colors import LinearSegmentedColormap

from hosts import pantheon
from maps import sample

INK, MUTED = "#191919", "#666666"
BLUE = LinearSegmentedColormap.from_list("blue", ["#ffffff", "#cce3fd", "#9dc8f7", "#6aabf1", "#338ced", "#2370cd", "#1757ac", "#0e3d7e"])
HALF, TOP = 45.0, 0.15  # arcmin, mag
plt.rcParams.update({"font.family": ["Helvetica", "Arial", "DejaVu Sans"], "text.color": INK})
sn = pantheon().drop_duplicates("CID").set_index("CID")
grid = np.linspace(-HALF, HALF, 181)
dx, dy = np.meshgrid(grid, grid)
# Skydex crops pictures to a frame between 1.04 and 1.13 wide: keep this shape and a 2% margin.
fig, axes = plt.subplots(2, 2, figsize=(7.8, 7.2), dpi=130)
for row, (cid, host) in zip(axes, (("2011fe", "Messier 101"), ("2012fr", "NGC 1365"))):
    centre = SkyCoord(sn.RA[cid], sn.DEC[cid], unit="deg")
    p = centre.spherical_offsets_by(dx * u.arcmin, dy * u.arcmin).galactic
    for ax, (name, title) in zip(row, (("sfd", "SFD map, used for H0"), ("p13tau", "Planck 2013 \u03c4353 map"))):
        z = sample(name, p.l.deg, p.b.deg)
        im = ax.pcolormesh(dx, dy, z, cmap=BLUE, vmin=0, vmax=TOP, shading="auto", rasterized=True)
        ax.plot(0, 0, "o", ms=11, mfc="none", mec="white", mew=3.4)
        ax.plot(0, 0, "o", ms=11, mfc="none", mec=INK, mew=1.4)
        ax.text(0.04, 0.05, f"at the supernova: {z[90, 90]:.3f}", transform=ax.transAxes, fontsize=11.5,
                bbox=dict(fc="white", ec="none", alpha=0.9, pad=3))
        ax.set(xlim=(HALF, -HALF), ylim=(-HALF, HALF), xticks=[], yticks=[], aspect="equal")
        for side in ax.spines.values():
            side.set(color="#c2c2c2", linewidth=0.8)
        if cid == "2011fe":
            ax.text(0.04, 0.955, title, transform=ax.transAxes, va="top", fontsize=14, weight="bold",
                    bbox=dict(fc="white", ec="none", alpha=0.9, pad=3))
    row[0].set_ylabel(f"SN {cid} in {host}", fontsize=13, color=INK, labelpad=8)
axes[1, 0].plot([40, 10], [38, 38], color=INK, lw=1.5)
axes[1, 0].text(25, 34.5, "30 arcmin", ha="center", va="top", fontsize=10.5, color=MUTED)
fig.subplots_adjust(left=0.065, right=0.875, top=0.939, bottom=0.061, wspace=0.03, hspace=0.03)
bar = fig.colorbar(im, cax=fig.add_axes([0.887, 0.2, 0.016, 0.6]), ticks=[0, 0.05, 0.1, 0.15], extend="max")
bar.outline.set_visible(False)
bar.ax.tick_params(labelsize=10.5, colors=MUTED, length=0)
fig.text(0.965, 0.5, "E(B\u2212V) blamed on Milky Way dust (mag)", rotation=90, ha="center", va="center", fontsize=11, color=MUTED)
fig.savefig(sys.argv[1], pil_kwargs={"quality": 88})
