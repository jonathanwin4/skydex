"""Draw the figure. Usage: python3 figure.py [cutout_folder]. Needs matplotlib and Pillow as well."""

import csv
import sys
from pathlib import Path

import numpy as np

from models import NAMES, luminosity, shell, supernovae, temperature
from radiolib import TARGET, beam, fetch, read, sample
from style import (BLUE, DIVERGE, GLOW, GOLD, GREEN, INK, MUTED, ORANGE, bar, ellipse, plt, save, sky_grid, sky_panel,
                   vlass_stack)

HERE = Path(__file__).resolve().parent
folder = sys.argv[1] if len(sys.argv) > 1 else "cutouts"
fetch(folder, ["v01", "v02", "v03", "broad_mom0", "cont0"])
rms = np.array([float(r["rms_uJy"]) for r in csv.DictReader((HERE / "photometry.csv").open())][:3])
weight = rms ** -2 / np.sum(rms ** -2)

fig = plt.figure(figsize=(15.6, 12.3))
top = fig.add_gridspec(1, 3, left=0.035, right=0.985, top=0.855, bottom=0.475, wspace=0.09)
low = fig.add_gridspec(1, 3, left=0.055, right=0.985, top=0.385, bottom=0.095, wspace=0.24)
fig.text(0.035, 0.948, "HSC 44261340 in NGC 3621: no radio source and little CO at the star", size=24, weight="bold")
fig.text(0.035, 0.915, "Maps are 24″ wide with north up and east left. Ticks mark the star. White ellipses show the beam.",
         size=14, color=MUTED)

ax = fig.add_subplot(top[0])
image, (x, y, shape) = vlass_stack(folder, 0, weight)
bar(fig, ax, sky_panel(ax, image, DIVERGE, -300, 300, "VLASS 3 GHz, three visits stacked", "−37 ± 81 µJy/beam"), "µJy/beam")
ax.contourf(x - 9.4, y - 9.2, shape, levels=[0.5, 1.1], colors=[INK])
ax.set(xlim=(-12, 12), ylim=(-12, 12))

ax = fig.add_subplot(top[1])
a, h, w = read(folder, "broad_mom0")
bar(fig, ax, sky_panel(ax, sample(a, w, sky_grid(0), 1).reshape(181, 181), GLOW, 0, 8, "PHANGS-ALMA CO(2–1)",
                       "0.05 ± 0.53 K km/s"), "K km/s")
ellipse(ax, *beam(h))

ax = fig.add_subplot(top[2])
a, h, w = read(folder, "cont0")
bar(fig, ax, sky_panel(ax, 1e6 * sample(a, w, sky_grid(0)).reshape(181, 181), DIVERGE, -350, 350,
                       "ALMA 1.3 mm continuum", "−56 ± 97 µJy/beam"), "µJy/beam")
ellipse(ax, *beam(h))

ax = fig.add_subplot(low[0])
rows = list(csv.DictReader((HERE / "co21_spectrum.csv").open()))
v, k = (np.array([float(r[c]) for r in rows]) for c in ("offset_kms", "baseline_sub_K"))
edge = np.arange(-300, 301, 10)
mean = [1000 * k[(v >= a) & (v < a + 10)].mean() for a in edge[:-1]]
ax.axhline(0, color=MUTED, lw=1)
ax.stairs(mean, edge, color=BLUE, lw=2)
need = 1000 * 6.08 * np.sqrt(4 * np.log(2) / np.pi) / 15 * np.exp(-4 * np.log(2) * (np.linspace(-60, 60, 241) / 15) ** 2)
ax.plot(np.linspace(-60, 60, 241), need, color=GOLD, ls=(0, (4, 2)))
ax.text(22, 330, "Line needed if CO gas\nsupplied A$_V$ = 2 mag\n(15 km/s wide)", va="center")
ax.text(-290, 55, "Measured at the star", va="bottom")
ax.set(xlim=(-300, 300), ylim=(-90, 420), title="CO(2–1) spectrum at the star", xlabel="Velocity offset (km/s)",
       ylabel="Brightness (mK)")
ax.grid(axis="y")

ax = fig.add_subplot(low[1])
t = np.linspace(9, 21, 200)
for name, curve, color, at in zip(NAMES, supernovae(t), (ORANGE, GOLD, GREEN, BLUE), (3.9e28, 1.6e27, 1.5e26, 5.4e23)):
    ax.semilogy(t, curve, color=color)
    ax.text({"1993J-like (IIb)": 12.1}.get(name, 9.3), at, name, va="bottom", fontsize=11.5)
limit = luminosity(242.1, 6.64)
ax.axhline(limit, color=INK, ls=(0, (5, 3)))
ax.text(9.3, limit * 0.8, "VLASS 3σ stack: 1.28 × 10²⁵", va="top", weight="bold")
ax.fill_between([9, 21], limit, 1e30, color=INK, alpha=0.05, lw=0)
ax.set(xlim=(9, 21), ylim=(1e23, 1e30), title="Would a supernova show at 3 GHz?", xlabel="Years since explosion",
       ylabel="Luminosity (erg s$^{-1}$ Hz$^{-1}$)")
ax.grid(axis="y")

ax = fig.add_subplot(low[2])
wave = np.geomspace(5, 200, 300)
for beta, color in ((0, BLUE), (1, GREEN), (1.5, GOLD)):
    temp = temperature(8.2, beta, 5e4)
    ax.loglog(wave, shell(wave, temp, beta, 5e4), color=color, label=f"{temp:.0f} K, β = {beta}")
ax.errorbar([7.7, 21], [8.2, 24.2], yerr=[1.5, 3.3], fmt="o", color=INK, ms=9, capsize=4, zorder=5)
ax.annotate("Webb F770W\n8.2 ± 1.5", (7.7, 8.2), (9.4, 6.6), va="center")
ax.annotate("Webb F2100W\n24.2 ± 3.3", (21, 24.2), (24, 20), va="center")
ax.annotate("", (21, 172), (21, 31), arrowprops={"arrowstyle": "<->", "color": MUTED})
ax.text(22.5, 50, "8× too bright", va="center")
ax.legend(loc="lower left", bbox_to_anchor=(0.2, -0.01), title="Shell of 50,000 L☉", fontsize=11, title_fontsize=11.5, alignment="left")
ax.set(xlim=(5, 200), ylim=(0.3, 600), xticks=[5, 10, 20, 50, 100, 200], xticklabels=[5, 10, 20, 50, 100, 200],
       yticks=[1, 10, 100], yticklabels=[1, 10, 100], title="A closed 150–200 K shell misses 21 µm", xlabel="Wavelength (µm)", ylabel="Flux density (µJy)")
ax.minorticks_off()
ax.grid(axis="y")
fig.text(0.035, 0.022, "Supernova curves extrapolate published radio fits and are examples, not a full population. Spectrum in 10 km/s bins.",
         size=12, color=MUTED)
save(fig, HERE.parents[1] / "assets" / HERE.name / "vlass_alma_ngc3621.webp")
