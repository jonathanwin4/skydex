"""Draws the two figures from results.json, pysr_front.csv and the galaxy tables.

Usage: python3 make_figures.py [FOLDER] [OUT_DIR]     FOLDER: full tables; without it the attached samples are used"""

import json
import sys
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
from matplotlib.ticker import FixedLocator, FuncFormatter, NullLocator

from dustlaw import FROZEN, law

HERE = Path(__file__).resolve().parent
FULL = Path(sys.argv[1]) if len(sys.argv) > 1 else None
OUT = Path(sys.argv[2]) if len(sys.argv) > 2 else HERE
INK, MUTED, GRID = "#191919", "#666666", "#e6e6e6"
COLOR = {"SDSS": "#257de0", "DESI": "#f47230", "DESI first": "#f47230"}
STEPS = ["#8fc0f4", "#257de0", "#0b3f80"]  # light to dark: little to much nitrogen
plt.rcParams.update(
    {
        "font.family": "DejaVu Sans",
        "font.size": 10.5,
        "text.color": INK,
        "axes.labelcolor": MUTED,
        "xtick.color": MUTED,
        "ytick.color": MUTED,
        "axes.edgecolor": "#c9c9c9",
        "axes.linewidth": 0.8,
        "axes.spines.top": False,
        "axes.spines.right": False,
        "axes.titlesize": 11.5,
        "axes.titleweight": "bold",
        "axes.titlelocation": "left",
        "legend.frameon": False,
    }
)
R = json.loads((HERE / "results.json").read_text())
B = pd.DataFrame(R["bins"])


def read(name):
    return pd.read_csv(FULL / f"{name}.csv" if FULL else HERE / f"{name}_sample.csv")


def style(p, title):
    p.set_title(title, pad=9)
    p.grid(color=GRID, lw=0.8)
    p.set_axisbelow(True)
    p.tick_params(length=3, color="#c9c9c9")


def ratio_axis(axis, values):
    axis.set_major_locator(FixedLocator(np.log10(values)))
    axis.set_major_formatter(FuncFormatter(lambda v, _: f"{10**v:.1f}"))
    axis.set_minor_locator(NullLocator())


def medians(p, x, y, edges, least, **kw):
    g = pd.cut(x, edges)
    q = pd.DataFrame({"x": x, "y": y}).groupby(g, observed=True).agg(x=("x", "median"), y=("y", "median"), n=("y", "size"))
    q = q[q.n >= least]
    p.scatter(q.x, q.y, edgecolor="white", linewidth=0.8, zorder=3, **kw)


sdss, desi = read("sdss_test"), read("desi_test")
least = 25 if FULL else 6
fig = plt.figure(figsize=(11, 9.4), layout="constrained")
ax = np.array([f.subplots(1, 2) for f in fig.subfigures(2, 1, hspace=0.05)])

p = ax[0, 0]
style(p, "A  The law and 58,396 unseen SDSS galaxies")
x = np.linspace(-0.3, 0.2, 200)
for (lo, hi), color, at in zip(((0, 6), (10, 15), (25, 60)), STEPS, (0.1, 0.16, 0.16)):
    t = sdss[(sdss.w_n2 >= lo) & (sdss.w_n2 < hi)]
    mid = t.w_n2.median()
    y = law(FROZEN, pd.DataFrame({"c": x, "w_n2": mid}))
    k = x <= at
    p.plot(x[k], y[k], color=color, lw=2)
    medians(p, t.c, t.d, np.arange(-0.3, 0.2, 0.035), least, color=color, s=42, label=f"[N II] width {mid:.0f} Å")
p.axhline(np.log10(2.86), color=INK, lw=0.9, ls=":")
p.text(0.2, np.log10(2.86) - 0.008, "no dust: 2.86", ha="right", va="top", fontsize=9.3, color=MUTED)
ratio_axis(p.yaxis, [3, 4, 5, 6, 7, 8])
p.set(xlim=(-0.31, 0.2), ylim=(np.log10(2.6), np.log10(8.4)), xlabel="colour c = log F(6563 Å)/F(4861 Å), redder to the right", ylabel="Hα/Hβ (more dust upwards)")
p.legend(loc="upper left", fontsize=9.3, handletextpad=0.2, title="median of unseen galaxies; lines: the law", title_fontsize=9.3, alignment="left")

p = ax[0, 1]
style(p, "B  Predicted and measured, two surveys")
p.plot([0.4, 0.99], [0.4, 0.99], color=INK, lw=1.4, zorder=1)
for name, t, marker in (("SDSS", sdss, "o"), ("DESI", desi, "s")):
    m = law(FROZEN, t)
    medians(p, m, t.d, np.arange(0.46, 0.92, 0.03), least * 4 if name == "DESI" else least, color=COLOR[name], s=46, marker=marker, label=f"{name}, {R['scores'][name]['galaxies']:,} unseen galaxies")
ratio_axis(p.xaxis, [3, 4, 5, 6, 7, 8]), ratio_axis(p.yaxis, [3, 4, 5, 6, 7, 8])
lim = (np.log10(2.75), np.log10(8.9))
p.set(xlim=lim, ylim=lim, xlabel="Hα/Hβ predicted by the law", ylabel="Hα/Hβ measured (median)")
p.legend(loc="upper left", fontsize=9.3, handletextpad=0.2)

p = ax[1, 0]
style(p, "C  PySR: error against complexity")
F = pd.read_csv(HERE / "pysr_front.csv")
for kind, color, ls, label in (("two inputs", "#257de0", "-", "colour and [N II] width"), ("many inputs", "#f47230", "-", "six or seven inputs offered"), ("shuffled", INK, (0, (4, 3)), "shuffled inputs")):
    q = F[F.kind == kind].groupby("complexity").loss.min().cummin()
    p.plot(q.index, q / F[F.complexity == 1].loss.mean(), color=color, ls=ls, lw=2, label=label)
p.annotate("colour alone:\nc + 0.66", (3, 0.405), xytext=(5, 0.58), fontsize=9.3, color=MUTED, arrowprops={"arrowstyle": "-", "color": "#b5b5b5"})
p.annotate("nitrogen enters", (9, 0.33), xytext=(9.2, 0.47), fontsize=9.3, color=MUTED, arrowprops={"arrowstyle": "-", "color": "#b5b5b5"})
p.xaxis.set_major_locator(FixedLocator([1, 3, 6, 9, 12, 15, 18]))
p.set(xlabel="complexity (nodes in the equation)", ylabel="loss / loss of a constant", ylim=(0.25, 1.08), xlim=(0.5, 18.5))
p.legend(loc="center right", fontsize=9.3, bbox_to_anchor=(1.0, 0.72))

p = ax[1, 1]
style(p, "D  Error of each formula, relative to the law")
rows = [
    ("No formula: trees with eight inputs", "no formula, 8 inputs"),
    ("No formula: trees with the same two inputs", "no formula, same 2 inputs"),
    ("This law", "this law"),
    ("Colour only", "colour only"),
    ("Stasinska & Sodre 2001 (two equivalent widths)", "Stasińska & Sodré 2001"),
    ("Koyama+ 2015 (Halpha/ultraviolet, mass)", "Koyama+ 2015 (ultraviolet)"),
    ("Maheson+ 2024, weights free", "Maheson+ 2024 (mass, metals)"),
    ("Garn & Best 2010 (mass)", "Garn & Best 2010 (mass)"),
    ("Xiao+ 2012 (Halpha luminosity, metallicity, tilt)", "Xiao+ 2012 (Hα luminosity)"),
    ("Maheson+ 2024, as published", "Maheson+ 2024, as published"),
]
p.axvline(1, color=INK, lw=1.8, zorder=1)
uv = R["scores"]["SDSS with GALEX ultraviolet"]["table"]
for name, key, dy, marker in (("SDSS", "SDSS", -0.14, "o"), ("DESI", "DESI, one offset per formula", 0.14, "s")):
    s = R["scores"][key]["table"]
    pts = [(s[r]["rms"] / s["This law"]["rms"], i) for i, (r, _) in enumerate(rows) if r in s]
    if name == "SDSS":
        i = [r for r, _ in rows].index("Koyama+ 2015 (Halpha/ultraviolet, mass)")
        pts.append((uv[rows[i][0]]["rms"] / uv["This law"]["rms"], i))
    p.scatter([a for a, _ in pts], [i + dy for _, i in pts], s=46, marker=marker, color=COLOR[name], edgecolor="white", linewidth=0.8, zorder=3, label=name)
p.set(ylim=(len(rows) - 0.5, -0.5), xlim=(0.86, 1.88), xlabel="rms error / that of the law (left of the line is better)")
p.set_yticks(range(len(rows)), [b for _, b in rows], fontsize=9.5)
p.legend(loc="lower left", fontsize=9.3, handletextpad=0.2, bbox_to_anchor=(0.62, 0.62))
fig.get_layout_engine().set(w_pad=0.12, h_pad=0.12)
fig.savefig(OUT / "dust_law.png", dpi=130)

fig, ax = plt.subplots(2, 2, figsize=(11, 8.2), sharey=True)
for p, (col, title, label) in zip(
    ax.flat,
    (
        ("c", "A  Against colour", "colour c"),
        ("w_n2", "B  Against nitrogen", "[N II] 6584 equivalent width (Å)"),
        ("mass", "C  Against stellar mass, which the law ignores", "log stellar mass (Suns)"),
        ("z", "D  Against redshift: the law stops at 0.2", "redshift"),
    ),
):
    style(p, title)
    p.axhline(0, color=INK, lw=1.8, zorder=1)
    for name, marker in ((("DESI first", "D"),) if col == "z" else ()) + (("SDSS", "o"), ("DESI", "s")):
        q = B[(B.set == name) & (B.column == col)]
        face = "white" if name == "DESI first" else COLOR[name]
        label2 = {"SDSS": "SDSS", "DESI": "DESI", "DESI first": "DESI, first set (to z = 0.3)"}[name]
        p.errorbar(q.x, q["median"], q.error, fmt=marker, ms=11 if face == "white" else 7, color=COLOR[name], mfc=face, mec=COLOR[name] if face == "white" else "white", mew=1.2, elinewidth=1.2, label=label2, zorder=3)
    p.set_xlabel(label)
    p.set_ylim(-0.08, 0.12)
    if col == "w_n2":
        p.set_xscale("log")
        p.xaxis.set_major_locator(FixedLocator([3, 5, 10, 20, 30]))
        p.xaxis.set_major_formatter(FuncFormatter(lambda v, _: f"{v:g}"))
        p.xaxis.set_minor_locator(NullLocator())
    if col == "mass":
        p.xaxis.set_major_locator(FixedLocator([8, 9, 10, 11]))
        p.xaxis.set_major_formatter(FuncFormatter(lambda v, _: f"{v:.0f}"))
    if col == "z":
        p.axvspan(0.2, 0.3, color="#f2f2f2", zorder=0)
        p.text(0.25, -0.071, "outside the law's range", ha="center", fontsize=9.3, color=MUTED)
        p.set_xlim(0.02, 0.3)
        p.legend(loc="upper left", fontsize=9.3, handletextpad=0.2)
for p in ax[:, 0]:
    p.set_ylabel("measured minus predicted log(Hα/Hβ)")
ax[0, 0].legend(loc="upper left", fontsize=9.3, handletextpad=0.2)
fig.tight_layout(w_pad=2.0, h_pad=2.0)
fig.savefig(OUT / "residuals.png", dpi=130)
