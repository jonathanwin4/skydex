"""Draw the figure. Usage: python3 figure.py [cutout_folder].

Uses radiolib.py and style.py from the companion follow-up on NGC 3621 in this repository.
"""

import csv
import sys
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
sys.path.append(str(HERE.parents[2] / "ngc-3621-hsc-44261340-fade/code/vlass-radio-alma-co-and-2008-limits"))
from astropy.time import Time
from matplotlib.patches import Rectangle

from models import NAMES, luminosity, supernovae
from radiolib import fetch
from style import BLUE, DIVERGE, GOLD, GREEN, INK, MUTED, ORANGE, bar, plt, save, sky_panel, vlass_stack

folder = sys.argv[1] if len(sys.argv) > 1 else "cutouts"
fetch(folder, ["v11", "v12", "v13"])


def table(name):
    return list(csv.DictReader((HERE / name).open()))


rms = np.array([float(r["rms_uJy"]) for r in table("photometry.csv")])
weight = rms ** -2 / np.sum(rms ** -2)
fig = plt.figure(figsize=(15.6, 12.3))
top = fig.add_gridspec(1, 3, left=0.035, right=0.985, top=0.855, bottom=0.475, wspace=0.2, width_ratios=(1, 0.92, 1.12))
low = fig.add_gridspec(1, 2, left=0.06, right=0.985, top=0.385, bottom=0.095, wspace=0.13, width_ratios=(2.1, 1))
fig.text(0.035, 0.948, "HSC 85058936 in NGC 7250: no radio source and no bright outburst found", size=24, weight="bold")
fig.text(0.035, 0.915, "The map is 24″ wide with north up and east left. Ticks mark the star. The white ellipse shows the beam.",
         size=14, color=MUTED)

ax = fig.add_subplot(top[0])
image, (x, y, shape) = vlass_stack(folder, 1, weight)
bar(fig, ax, sky_panel(ax, image, DIVERGE, -300, 300, "VLASS 3 GHz, three visits stacked", "+20 ± 81 µJy/beam"), "µJy/beam")
ax.contourf(x - 9.2, y - 9.2, shape, levels=[0.5, 1.1], colors=[INK])
ax.set(xlim=(-12, 12), ylim=(-12, 12))

# Distances across the gap, measured from the edge of the right chip.
ax = fig.add_subplot(top[1])
ax.add_patch(Rectangle((-30, -10), 9.6, 20, fc="#16233c", ec=BLUE, lw=1.5))
ax.add_patch(Rectangle((0, -10), 10, 20, fc="#16233c", ec=BLUE, lw=1.5))
ax.text(-25.2, 7.6, "Left chip", ha="center")
ax.text(5, 7.6, "Right chip", ha="center")
ax.text(-10.2, 7.6, "Gap", ha="center", color=MUTED)
ax.scatter([-10.5], [0], s=900, color=GOLD, alpha=0.25, lw=0)
ax.scatter([-10.5], [0], s=170, color=GOLD)
ax.text(-10.5, 2.6, "10th-mag star", ha="center")
ax.scatter([-1.7], [0], s=130, marker="o", fc="none", ec=INK, lw=2.2)
ax.annotate("HSC 85058936\n1.2–1.9″ off the chip", (-1.9, -0.7), (-10.2, -5.4), ha="center", va="center",
            arrowprops={"arrowstyle": "-", "color": MUTED})
ax.set(xlim=(-30, 10), ylim=(-10, 10), yticks=[], xticks=[-30, -20, -10, 0, 10],
       title="Subaru FOCAS, 31 July 2014", xlabel="Distance from the right chip edge (arcsec)\nDiagram from the R and I fits")
ax.spines[["left", "bottom"]].set_visible(False)

ax = fig.add_subplot(top[2])
t = np.linspace(3, 11, 200)
for name, curve, color, (tx, ty) in zip(NAMES, supernovae(t), (ORANGE, GOLD, GREEN, BLUE),
                                        ((4.2, 1.6e29), (4.2, 2.6e27), (7.0, 4.6e26), (4.2, 1.35e24))):
    ax.semilogy(t, curve, color=color)
    ax.text(tx, ty, name, va="bottom")
for d, style, dy in ((19.8, (0, (5, 3)), 1), (13.7, (0, (1.5, 2)), 1)):
    y0 = luminosity(243.9, d)
    ax.axhline(y0, color=INK, ls=style)
    ax.text(3.2, y0 * 0.88, f"VLASS 3σ at {d} Mpc", va="top", weight="bold")
ax.set(xlim=(3, 11), ylim=(1e23, 2e30), title="Would a supernova show at 3 GHz?", xlabel="Years since explosion",
       ylabel="Luminosity (erg s$^{-1}$ Hz$^{-1}$)")
ax.grid(axis="y")

ax = fig.add_subplot(low[0])
ext = {k: 0.153 * v for k, v in {"i": 1.682, "z": 1.322, "y": 1.087, "ip": 1.698, "rp": 2.285}.items()}
ps1 = [r for r in table("ps1_limits.csv") if r["status"] == "ok" and float(r["snr"]) < 5 and r["mag_90pct_injection_recovery"] != "nan"]
lco = table("lco_limits.csv")


def points(rows, key, bands):
    rows = [r for r in rows if r["filter"] in bands]
    when = [Time(float(r[key]), format="mjd").jyear if key == "mjd" else Time(r[key]).jyear for r in rows]
    return when, [float(r["mag_90pct_injection_recovery"]) - 31.48 - ext[r["filter"]] for r in rows]


for rows, key, bands, color, label in ((ps1, "mjd", "iz", BLUE, "Pan-STARRS1 i and z"), (ps1, "mjd", "y", GOLD, "Pan-STARRS1 y"),
                                       (lco, "date", ("ip", "rp"), ORANGE, "LCOGT i and r")):
    ax.scatter(*points(rows, key, bands), s=95, marker="v", color=color, ec="#0b111f", lw=0.8, label=label, zorder=3)
hst = Time(["2013-09-28", "2013-10-20", "2013-12-11", "2015-10-11"]).jyear
ax.scatter(hst, [-7.4] * 4, marker="D", s=50, color=INK, zorder=3)
ax.text(2013.6, -7.4, "Hubble dates. The star was near M = −7.4 in 2013.", ha="right", va="center")
ax.axhspan(-19.0, -15.5, color=INK, alpha=0.07, lw=0)
ax.text(2009.05, -17.9, "Most core-collapse supernovae at peak", va="center")
ax.axhspan(-14.0, -10.0, xmin=0, xmax=1, color=GREEN, alpha=0.13, lw=0)
ax.text(2009.05, -11.4, "Range of luminous red novae and similar red transients", va="center")
ax.set(xlim=(2009, 2016), ylim=(-6.3, -20), title="Each triangle: a new source brighter than this would have been seen",
       xlabel="Year", ylabel="Absolute magnitude at 19.8 Mpc")
ax.legend(loc="upper right", ncol=3, bbox_to_anchor=(1.0, 0.845), handletextpad=0.2, columnspacing=1.2)
ax.grid(axis="y")

ax = fig.add_subplot(low[1])
for y0, lo, hi, d, src in ((1, 4.70, 4.86, "19.8 Mpc", "near the Cepheid distance"), (0, 4.38, 4.54, "13.7 Mpc", "Tully–Fisher")):
    ax.plot([lo, hi], [y0, y0], color=BLUE if y0 else ORANGE, lw=13, solid_capstyle="round")
    ax.text(4.25, y0 + 0.2, f"{d}, {src}", va="bottom")
    ax.text((lo + hi) / 2, y0 - 0.19, f"{lo:.2f} to {hi:.2f}", ha="center", va="top", weight="bold")
ax.set(xlim=(4.22, 5.0), ylim=(-0.6, 1.6), yticks=[], title="Distance changes the luminosity 2.1×",
       xlabel="log L/L☉ of the star in 2013")
ax.spines["left"].set_visible(False)
ax.grid(axis="x")
fig.text(0.035, 0.022, "Triangles are 90% recovery limits for injected stars. Two Pan-STARRS1 frames with a diffraction spike are left out. Supernova curves extrapolate published fits.",
         size=12, color=MUTED)
save(fig, HERE.parents[1] / "assets" / HERE.name / "vlass_focas_ngc7250.webp")
