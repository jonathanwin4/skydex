"""Draws the two figures from the line tables, results.json and pysr_front.csv. Run reproduce.py first."""

import json
import sys
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
from matplotlib.ticker import FixedLocator, FuncFormatter, NullLocator

from lines import HERE, loss, ratios, read, sigma

OUT = Path(sys.argv[1]) if len(sys.argv) > 1 else HERE
INK, MUTED, GRID = "#191919", "#666666", "#e6e6e6"
COLOR = {"SDSS": "#257de0", "DESI": "#f47230", "JWST": "#00b894"}
MARK = {"SDSS": "o", "DESI": "s", "JWST": "D"}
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
a = R["constants"]["law: ln[R3 (a + 1/R2^2)]"]["value"][0]
N = {k: R[k]["galaxies"] for k in COLOR}
LABEL = {"SDSS": f"SDSS, unseen half ({N['SDSS']})", "DESI": f"DESI ({N['DESI']:,})", "JWST": f"JWST, z = 0.8–9.4 ({N['JWST']})"}


def style(ax, title):
    ax.set_title(title, pad=10, color=INK)
    ax.grid(color=GRID, lw=0.7)
    ax.set_axisbelow(True)


def ticks(axis, values, form="{:g}"):
    axis.set_major_locator(FixedLocator(values))
    axis.set_minor_locator(NullLocator())
    axis.set_major_formatter(FuncFormatter(lambda v, _: form.format(v)))


def points(ax, k, x, y, e, label=None):
    ax.errorbar(x, y, e, fmt=MARK[k], ms=7.5, color=COLOR[k], mec="white", mew=0.9, elinewidth=1.3, label=label, zorder=4)


# ---------------------------------------------------------------- figure 1
fig, ax = plt.subplots(2, 2, figsize=(11, 9.4))
p = ax[0, 0]
style(p, "A  Three surveys, one formula, one constant")
g = np.array([0.06, 0.75])
p.plot(g, g, color=INK, lw=1.8, zorder=3)
for k in ("DESI", "SDSS", "JWST"):
    q = B[(B.set == k) & (B.column == "model")]
    points(p, k, q.model / 10, q.A * q.model / 10, q.error * q.model / 10, LABEL[k])
p.set_xscale("log"), p.set_yscale("log")
p.set(xlabel="predicted  [O III] 4363 / [Ne III] 3869", ylabel="measured  (averages, no detection cut)", xlim=(0.065, 0.62), ylim=(0.055, 0.62))
ticks(p.xaxis, [0.1, 0.2, 0.3, 0.5]), ticks(p.yaxis, [0.1, 0.2, 0.3, 0.5])
p.text(0.40, 0.50, "equal", rotation=43, color=INK, fontsize=9.5, ha="center", va="center")
p.legend(loc="upper left", fontsize=9.3, handletextpad=0.2)

p = ax[0, 1]
style(p, "B  From nearby galaxies to redshift 9")
p.axhline(1, color=INK, lw=1.8, zorder=1)
for k in ("DESI", "SDSS", "JWST"):
    q = B[(B.set == k) & (B.column == "z")]
    x = np.sqrt((1 + q["from"]) * (1 + q["to"])) * {"SDSS": 0.985, "DESI": 1.015, "JWST": 1}[k]
    points(p, k, x, q.A, q.error)
p.set_xscale("log")
ticks(p.xaxis, [1, 1.5, 2, 3, 4, 6, 8, 10])
p.xaxis.set_major_formatter(FuncFormatter(lambda v, _: f"{v - 1:g}"))
p.set(xlabel="redshift", ylabel="measured / predicted", ylim=(0.6, 1.4), xlim=(0.97, 10.5))
p.annotate(
    "DESI also reads 11% lower than SDSS\nfor 437 galaxies seen by both",
    (1.16, 0.915),
    xytext=(1.35, 0.70),
    fontsize=9,
    color=MUTED,
    arrowprops=dict(arrowstyle="-", color="#aaaaaa", lw=0.8),
)

p = ax[1, 0]
style(p, "C  PySR: error against complexity")
front = pd.read_csv(HERE / "pysr_front.csv")
s = read("sdss")
sets = {
    "train": ratios(s[s.set == "train"].reset_index(drop=True)),
    "SDSS": ratios(s[s.set == "H1"].reset_index(drop=True)),
    "DESI": ratios(read("desi")),
    "JWST": ratios(read("jwst")),
}


def score(equation, d):
    names = {"R2": d.R2.values, "R3": d.R3.values, "log": np.log, "exp": np.exp, "sqrt": np.sqrt, "__builtins__": {}}
    with np.errstate(all="ignore"):
        m = np.nan_to_num(eval(equation, names) * np.ones(len(d)), nan=0.0, posinf=20, neginf=0)
    return loss(d.Y, m, sigma(d)).mean()


real = front[front.run == "R2,R3 seed 2"]
base = {k: score("1.1971496", d) for k, d in sets.items()}
p.plot(
    real.complexity,
    [score(e, sets["train"]) / base["train"] for e in real.equation],
    color="#9a9a9a",
    lw=1.8,
    marker="o",
    ms=4,
    label="training galaxies",
)
for k in COLOR:
    p.plot(
        real.complexity,
        [score(e, sets[k]) / base[k] for e in real.equation],
        color=COLOR[k],
        lw=1.8,
        marker=MARK[k],
        ms=5,
        mec="white",
        mew=0.6,
        label={"SDSS": "SDSS, unseen", "DESI": "DESI", "JWST": "JWST"}[k],
    )
q = front[front.run == "shuffled"]
p.plot(q.complexity, q.cost / q.cost.iloc[0], color=INK, lw=1.4, ls=(0, (4, 3)), label="training, shuffled")
p.axvline(10, color=INK, lw=0.9, ls=":", zorder=1)
p.annotate("the law", (10, 0.40), xytext=(5, 0), textcoords="offset points", fontsize=9.5, va="center")
p.set(xlabel="complexity (nodes in the equation)", ylabel="loss / loss of a constant", ylim=(0.36, 1.08), xlim=(0.5, 18.5))
p.legend(loc="upper right", fontsize=9, bbox_to_anchor=(1.0, 0.84))

p = ax[1, 1]
style(p, "D  Loss of each formula, relative to the law")
rows = [
    ("Gaussian process", "flexible model (no formula)"),
    ("quadratic in R2, R3", "quadratic, 6 constants"),
    ("law: ln[R3 (a + 1/R2^2)]", "this law, 1 constant"),
    ("a sqrt(R3/R2)", "√(R3/R2), 1 constant"),
    ("a / (R2 + b)", "[O II] only, 2 constants"),
    ("power law in R3/R2", "power law, 2 constants"),
    ("Perez-Diaz+26, refitted", "Pérez-Díaz+26, refitted (4)"),
    ("Pilyugin+06 eq. 14, refitted", "Pilyugin+06, refitted (4)"),
    ("constant", "constant"),
    ("Pilyugin+06 eq. 14, published", "Pilyugin+06, published"),
    ("Perez-Diaz+26, published, density rule", "Pérez-Díaz+26, density rule"),
    ("Perez-Diaz+26, published", "Pérez-Díaz+26, fixed density"),
]
p.axvline(1, color=INK, lw=1.8, zorder=1)
for k, dy in (("SDSS", -0.2), ("DESI", 0), ("JWST", 0.2)):
    L = R[k]["scores"]
    p.scatter(
        [L[r]["loss"] / L[rows[2][0]]["loss"] for r, _ in rows],
        np.arange(len(rows)) + dy,
        s=42,
        marker=MARK[k],
        color=COLOR[k],
        edgecolor="white",
        linewidth=0.7,
        zorder=3,
    )
p.set_xscale("log"), p.set_ylim(len(rows) - 0.5, -0.5), p.set_xlim(0.88, 22)
ticks(p.xaxis, [1, 1.5, 2, 3, 5, 10, 20])
p.set_yticks(range(len(rows)), [t for _, t in rows], fontsize=9.5)
p.set_xlabel("loss / loss of the law (left of the line is better)")
fig.tight_layout(w_pad=2.2, h_pad=2.2)
fig.savefig(OUT / "auroral_law.png", dpi=130)

# ---------------------------------------------------------------- figure 2
fig, ax = plt.subplots(2, 2, figsize=(11, 8.2), sharey=True)
for p, (col, title, label) in zip(
    ax.flat,
    (
        ("R2", "A  Against oxygen: [O II]", "R2 = [O II] 3727 / Hβ"),
        ("R3", "B  Against oxygen: [O III]", "R3 = [O III] 5007 / Hβ"),
        ("O32", "C  Against ionization", "R3 / R2"),
        ("N2", "D  Against nitrogen, which the law ignores", "[N II] 6584 / Hα"),
    ),
):
    style(p, title)
    p.axhline(1, color=INK, lw=1.8, zorder=1)
    for k in ("DESI", "SDSS", "JWST"):
        q = B[(B.set == k) & (B.column == col)]
        if col == "N2" and k == "JWST":
            continue
        points(p, k, {"SDSS": 0.985, "DESI": 1.0, "JWST": 1.015}[k] * q.x, q.A, q.error, LABEL[k])
    p.set_xlabel(label)
    p.set_ylim(0.6, 1.4)
    if col != "R3":
        p.set_xscale("log")
        ticks(p.xaxis, {"R2": [0.3, 0.5, 1, 2, 3], "O32": [1, 2, 5, 10, 20], "N2": [0.01, 0.02, 0.05, 0.1, 0.2]}[col])
for p in ax[:, 0]:
    p.set_ylabel("measured / predicted")
ax[0, 0].legend(loc="upper right", fontsize=9.3, handletextpad=0.2)
fig.tight_layout(w_pad=2.0, h_pad=2.0)
fig.savefig(OUT / "residuals.png", dpi=130)
