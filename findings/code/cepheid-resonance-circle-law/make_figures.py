"""Draws the two figures from velocity_z2.csv, light_z2.csv, results.json, poles.csv and pysr_front.csv."""
import json
import sys
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

HERE = Path(__file__).resolve().parent
OUT = Path(sys.argv[1]) if len(sys.argv) > 1 else HERE
INK, MUTED, GRID = "#191919", "#666666", "#e6e6e6"
BLUE, ORANGE, AQUA = "#257de0", "#f47230", "#00b894"
plt.rcParams.update({"font.family": "DejaVu Sans", "font.size": 10.5, "text.color": INK, "axes.labelcolor": MUTED,
                     "xtick.color": MUTED, "ytick.color": MUTED, "axes.edgecolor": "#c9c9c9", "axes.linewidth": 0.8,
                     "axes.spines.top": False, "axes.spines.right": False, "axes.titlesize": 11.5,
                     "axes.titleweight": "bold", "axes.titlelocation": "left", "legend.frameon": False})


def style(ax, title):
    ax.set_title(title, pad=10, color=INK)
    ax.grid(color=GRID, lw=0.7)
    ax.set_axisbelow(True)


R = json.loads((HERE / "results.json").read_text())
L = R["velocity law, Hocde+24"]
x0, k, a = (complex(L[f"Re {n}"][0], L[f"Im {n}"][0]) for n in ("x0", "k", "a"))
v = pd.read_csv(HERE / "velocity_z2.csv")
v["x"] = np.log10(v.P)
v["w"] = v.re + 1j * v.im - a * v.A1          # what is left for the resonance term
train = v[v.set == "hocde24"]
new = v[(v.set == "veloce") & ~v.also_in_hocde24]
dots = dict(s=30, edgecolor="white", linewidth=0.7)
LT, LN = f"used for the fit ({len(train)} stars)", f"never used ({len(new)} stars, VELOCE)"

# ---------------------------------------------------------------- figure 1
fig, ax = plt.subplots(2, 2, figsize=(11, 9.6))
p = ax[0, 0]
style(p, "A  The second harmonic runs round a circle")
grid = np.linspace(0.3, 1.9, 1500)
c = k / (grid - x0)
p.plot(c.real, c.imag, color=INK, lw=2, zorder=3)
p.scatter(train.w.map(np.real), train.w.map(np.imag), color=BLUE, label=LT, zorder=2, **dots)
p.scatter(new.w.map(np.real), new.w.map(np.imag), color=ORANGE, label=LN, zorder=2.5, **dots)
for P, dx, dy, ha in ((5, -10, 8, "right"), (7, -12, -2, "right"), (8, -12, -6, "right"), (9, 0, -20, "center"), (10, 13, -7, "left"),
                      (11, 13, -2, "left"), (14, 12, 6, "left")):
    t = k / (np.log10(P) - x0)
    p.plot(t.real, t.imag, "o", ms=6.5, color=INK, mec="white", mew=1.2, zorder=4)
    p.annotate(f"{P} d", (t.real, t.imag), xytext=(dx, dy), textcoords="offset points", ha=ha, fontsize=10, weight="bold", zorder=5,
               bbox=dict(boxstyle="round,pad=0.12", fc="white", ec="none", alpha=0.85))
p.set(xlabel="real part of  z$_2$ − a A$_1$", ylabel="imaginary part of  z$_2$ − a A$_1$", xlim=(-0.47, 0.47), ylim=(-0.72, 0.22))
p.set_aspect("equal")
p.legend(loc="upper left", fontsize=9, handletextpad=0.3, borderaxespad=0.1)

p = ax[0, 1]
style(p, "B  Its size peaks at the resonance, 8.9 days")
p.scatter(train.P, train.w.abs(), color=BLUE, label=LT, zorder=2, **dots)
p.scatter(new.P, new.w.abs(), color=ORANGE, label=LN, zorder=2.5, **dots)
p.plot(10**grid, np.abs(c), color=INK, lw=2, zorder=3)
p.annotate("the law", (10**0.99, abs(k / (0.99 - x0))), xytext=(26, 14), textcoords="offset points", fontsize=10, weight="bold",
           arrowprops=dict(arrowstyle="-", color=MUTED, lw=0.8))
p.set_xscale("log")
p.set_xticks([3, 5, 8, 10, 15, 20, 30], ["3", "5", "8", "10", "15", "20", "30"])
p.minorticks_off()
p.set(xlabel="pulsation period (days)", ylabel="size of  z$_2$ − a A$_1$", xlim=(2.4, 36), ylim=(0, 0.75))

p = ax[1, 0]
style(p, "C  PySR stops gaining once it has the pole")
f = pd.read_csv(HERE / "pysr_front.csv")
real = f[f.run == "velocity, seed 3"]
null = f[f.run == "velocity, periods shuffled"]
p.plot(null.complexity, null.loss, "-o", color=ORANGE, lw=2, ms=7, mec="white")
p.plot(real.complexity, real.loss, "-o", color=BLUE, lw=2, ms=7, mec="white")
t = real[real.complexity == 9].iloc[0]
p.annotate("this law, 6 constants:\nk/(log P − x$_0$) + a A$_1$", (9, t.loss), xytext=(8.6, 0.017), fontsize=10, weight="bold", ha="left",
           arrowprops=dict(arrowstyle="-", color=MUTED, lw=0.8))
p.annotate("periods shuffled", (13.2, 0.163), fontsize=10)
p.annotate("real periods", (13.2, 0.068), fontsize=10)
p.set(xlabel="complexity of the formula (PySR units)", ylabel="mean error on the 154 stars", xlim=(0, 18), ylim=(0, 0.2))

p = ax[1, 1]
style(p, "D  Error on stars never used in the fit")
rows = [("held-out velocity: train Hocde+24, test unseen VELOCE", "velocity\nVELOCE"),
        ("held-out light: train LMC odd, test LMC even", "light\nLMC"),
        ("held-out light: train LMC odd, test SMC", "light\nSMC"),
        ("held-out light: train LMC odd, test Milky Way", "light\nMilky Way")]
sets = [("one polynomial, degree 5 (Tanvir+05 form)", ORANGE, "one polynomial (14–16 constants)"),
        ("two quadratics split at 10 d (Yoachim+09 form)", AQUA, "two polynomials split at 10 d (14–16)"),
        ("law", BLUE, "this law (6 for velocity, 10 for light)")]
for i, (key, _) in enumerate(rows):
    e = [R[key][s]["E"] for s, *_ in sets]
    for j, ((s, col, lab), val) in enumerate(zip(sets, e)):
        y = i + 0.17 * (j - 1)
        p.plot([0.05, val], [y, y], color="#dcdcdc", lw=1.4, zorder=1)
        p.scatter(val, y, s=80, color=col, edgecolor="white", linewidth=1.3, zorder=3, label=lab if i == 0 else None)
p.set_yticks(range(4), [f"{n}\n({R[key]['stars']:,} stars)" for key, n in rows], color=INK)
p.set(xlabel="typical error in z$_2$ (smaller is better)", xlim=(0.05, 0.155), ylim=(3.6, -1.45))
p.legend(loc="upper left", fontsize=9, handletextpad=0.3, borderaxespad=0.1)
p.grid(axis="y", visible=False)
fig.tight_layout(h_pad=2.2, w_pad=2.2)
fig.savefig(OUT / "circle_law.png", dpi=125)

# ---------------------------------------------------------------- figure 2
fig, ax = plt.subplots(1, 2, figsize=(11, 4.9))
p = ax[0]
style(p, "A  Held-out residuals grow near 10 days")
res = new.w - k / (new.x - x0)
p.axhline(0, color=INK, lw=1.2)
p.scatter(new.P, res.map(np.real), color=BLUE, label="real part", **dots)
p.scatter(new.P, res.map(np.imag), color=ORANGE, label="imaginary part", **dots)
p.set_xscale("log")
p.set_xticks([3, 5, 8, 10, 15, 20, 30], ["3", "5", "8", "10", "15", "20", "30"])
p.minorticks_off()
p.set(xlabel="pulsation period (days)", ylabel="measured − predicted z$_2$ (61 VELOCE stars)", ylim=(-0.42, 0.42), xlim=(2.4, 36))
p.legend(loc="upper left", fontsize=9, ncol=2, handletextpad=0.3, borderaxespad=0.1)
p = ax[1]
style(p, "B  Resonance period in each sample")
t = pd.read_csv(HERE / "poles.csv")
col = {"light": BLUE, "velocity": ORANGE, "other": AQUA}
for i, r in t.iterrows():
    lo, hi = 10 ** (r.re - 1.96 * r.re_sd), 10 ** (r.re + 1.96 * r.re_sd)
    p.plot([lo, hi], [i, i], color=col[r.kind], lw=2.2)
    p.scatter(10**r.re, i, s=70, color=col[r.kind], edgecolor="white", linewidth=1.2, zorder=3)
    p.annotate(f"{-r.im:.2f}", (15.1, i), va="center", ha="center", fontsize=9.5, color=INK, annotation_clip=False)
p.annotate("half-width\n(dex)", (15.1, -0.62), ha="center", va="bottom", fontsize=9, color=MUTED, annotation_clip=False)
p.axvspan(10, 12, color="#f0f0f0", zorder=0)
p.annotate("usual “centre”\n10–12 d", (11, 7.55), ha="center", va="center", fontsize=9, color=MUTED)
p.set_yticks(range(len(t)), t["sample"], color=INK)
p.set(xlabel="resonance period (days), 95% interval", xlim=(6.8, 14.2), ylim=(len(t) - 0.4, -0.7))
p.grid(axis="y", visible=False)
fig.tight_layout(w_pad=2)
fig.savefig(OUT / "residuals_and_poles.png", dpi=125, bbox_inches="tight")
