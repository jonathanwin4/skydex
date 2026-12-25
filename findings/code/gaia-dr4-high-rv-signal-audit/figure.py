"""Create the figure from the same comparison rows used for the tables."""

from reproduce import HERE, read, rate
import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

b = read()
z = b[b.score <= 0.05]
ink = "#172e43"
warm = "#c95229"
cold = "#13757e"
fig, (a, c) = plt.subplots(
    1, 2, figsize=(11, 5.45), gridspec_kw={"width_ratios": [1.32, 1]}
)
fig.subplots_adjust(top=0.76, left=0.095, right=0.97, bottom=0.19, wspace=0.30)
fig.text(
    0.055,
    0.9,
    "Checking extreme Gaia radial velocities",
    size=22,
    weight="bold",
    color=ink,
)
fig.text(
    0.055,
    0.833,
    "337 stars with |Gaia RV| > 400 km/s and outlier score ≤ 0.05  •  APOGEE, GALAH and LAMOST",
    color="#47596b",
    size=12,
)
for ax in [a, c]:
    ax.spines[["top", "right"]].set_visible(False)
    ax.spines[["left", "bottom"]].set_color("#aab8c1")
    ax.tick_params(labelsize=11, colors=ink, length=3)
    ax.set_axisbelow(True)
a.grid(axis="y", color="#d8e1e6", lw=0.65)
a.axhline(100, ls="--", color=ink, lw=0.85)
a.axvline(3, ls="--", color=ink, lw=0.85)
for col, sub in [(cold, z[~z.discrepant]), (warm, z[z.discrepant])]:
    a.scatter(sub.sn, sub.gap, s=30, color=col, alpha=0.84, edgecolor="white", lw=0.55)
a.set_xscale("log")
a.set_ylim(-40, 1130)
a.set_xticks([0.5, 1, 3, 10, 30, 100], ["0.5", "1", "3", "10", "30", "100"])
a.set_xlim(0.18, max(120, 1.12 * z.sn.max()))
a.set_xlabel("Gaia expected signal-to-noise ratio", color=ink, size=12, labelpad=8)
a.set_ylabel("Absolute RV difference (km/s)", color=ink, size=12, labelpad=8)
a.text(4, 146, "100 km/s threshold", color=ink, size=10)
c.grid(axis="x", color="#d8e1e6", lw=0.65)
c.set_xlim(-0.02, 1.03)
c.set_ylim(-0.4, 7.55)
for k, title, y in [
    (0, "Initial sample", 7.05),
    (1, "Held-out stars", 4.55),
    (2, "Additional stars", 2.05),
]:
    c.text(0, y, title, color=ink, size=12, fontweight="bold")
    d = z[z.hold == k]
    for l, w, clr in [(y - 0.62, d[d.sn <= 3], warm), (y - 1.5, d[d.sn > 3], cold)]:
        n, m, lo, hi = rate(w)
        p = m / n
        c.plot([lo, hi], [l, l], color=clr, lw=3, solid_capstyle="round")
        c.scatter(p, l, s=80, zorder=2, color=clr, edgecolor="white", lw=1)
        c.text(
            0.34 if p > 0.5 else 0.58,
            l,
            f"{m} / {n}",
            ha="center",
            va="center",
            size=12,
            color=clr,
            weight="bold",
        )
c.set_yticks([6.43, 5.55, 3.93, 3.05, 1.43, 0.55], ["S/N ≤ 3", "S/N > 3"] * 3)
c.set_xticks([0, 0.25, 0.5, 0.75, 1], ["0%", "25%", "50%", "75%", "100%"])
c.set_xlabel("Fraction differing by >100 km/s", color=ink, size=12, labelpad=8)
fig.text(
    0.055,
    0.038,
    "Intervals show 95% Wilson counting uncertainty. The outlier score is a ranking statistic.",
    size=10,
    color="#47596b",
)
f = HERE.parents[1] / "assets" / HERE.name / "figure.png"
f.parent.mkdir(parents=True, exist_ok=True)
fig.savefig(f, dpi=115)
