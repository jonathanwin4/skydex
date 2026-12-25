"""Light curve of V627 Peg in August 1905 from Harvard DASCH DR7 plates, with the known
1942 superoutburst as a control at the same scale. Reads plates.csv beside this file.

Run from the repository root:
    python3 findings/code/v627-peg-1905-superoutburst/figure.py
Writes findings/assets/v627-peg-1905-superoutburst/lightcurve.webp
"""
import csv
import io
import os

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from PIL import Image

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "..", "..", "assets", "v627-peg-1905-superoutburst", "lightcurve.webp")
T0 = {"1905": 17058.0, "1942": 30694.0}   # MJD of 1905-08-01.0 and 1942-12-01.0
C_APASS, C_ATLAS, C_LIM, C_FLAG = "#257de0", "#f47230", "#666666", "#191919"
YLIM = (13.6, 8.6)
SPAN = 52.0


def f(s):
    return float(s) if s else None


with open(os.path.join(HERE, "plates.csv"), newline="") as fh:
    rows = list(csv.DictReader(fh))

plt.rcParams.update({"font.size": 8.5, "axes.edgecolor": "#999999", "axes.labelcolor": "#191919",
                     "xtick.color": "#444444", "ytick.color": "#444444"})
fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(9.0, 4.4), dpi=100, sharey=True,
                               gridspec_kw={"width_ratios": [SPAN, 22.0], "wspace": 0.06})

for ax, year, roles, xlim in ((ax1, "1905", ("det", "nondet"), (-1, SPAN - 1)), (ax2, "1942", ("control1942",), (-4, 18))):
    for r in rows:
        if r["role"] not in roles:
            continue
        x = float(r["mjd"]) - T0[year]
        if r["role"] == "nondet":
            lim = max(v for v in (f(r["lim_apass"]), f(r["lim_atlas"])) if v is not None)
            ax.annotate("", xy=(x, lim + 0.45), xytext=(x, lim), arrowprops=dict(arrowstyle="-|>", color=C_LIM, lw=1.2))
            ax.plot([x - 0.5, x + 0.5], [lim, lim], color=C_LIM, lw=1.5)
            right = x > 45
            ax.text(x - 0.8 if right else x + 0.8, lim, r["plate"], ha="right" if right else "left", va="center", fontsize=7, color=C_LIM)
            continue
        flagged = r["role"] == "det" and r["use_in_fit"] == "0"
        a, t = f(r["mag_apass"]), f(r["mag_atlas"])
        ax.plot([x, x], [a, t], color="#bbbbbb", lw=1, zorder=1)
        if flagged:
            ax.plot(x, a, marker="s", ms=8, mfc=C_FLAG, mec=C_FLAG, ls="none", zorder=3)
            ax.plot(x, t, marker="s", ms=8, mfc="white", mec=C_FLAG, mew=1.6, ls="none", zorder=3)
            ax.text(x + 0.7, min(a, t) - 0.05, "%s\nrejected in\nAPASS fit" % r["plate"], fontsize=7, color=C_FLAG, va="bottom")
        else:
            ax.plot(x, a, marker="o", ms=8, mfc=C_APASS, mec="white", mew=1, ls="none", zorder=3)
            ax.plot(x, t, marker="o", ms=8, mfc="white", mec=C_ATLAS, mew=1.8, ls="none", zorder=3)
    ax.set_xlim(*xlim)
    ax.set_ylim(*YLIM)
    ax.grid(axis="y", color="#e6e6e6", lw=0.8)
    for s in ("top", "right"):
        ax.spines[s].set_visible(False)

ax1.set_xlabel("days since 1905 Aug 1.0 UT")
ax2.set_xlabel("days since 1942 Dec 1.0 UT")
ax1.set_ylabel("magnitude (DASCH magcal_magdep)")
ax1.set_title("1905: outburst on the plates", loc="left", fontsize=10, color="#191919")
ax2.set_title("1942: known outburst (control)", loc="left", fontsize=10, color="#191919")
ax2.tick_params(axis="y", left=False)

h = [plt.Line2D([], [], marker="o", ms=8, mfc=C_APASS, mec="white", ls="none", label="APASS calibration"),
     plt.Line2D([], [], marker="o", ms=8, mfc="white", mec=C_ATLAS, mew=1.8, ls="none", label="ATLAS calibration"),
     plt.Line2D([], [], marker="s", ms=8, mfc=C_FLAG, mec=C_FLAG, ls="none", label="flagged plate (filled APASS / open ATLAS)"),
     plt.Line2D([], [], marker="v", ms=7, color=C_LIM, ls="none", label="not seen: plate limit")]
fig.legend(handles=h, loc="lower center", ncol=4, frameon=False, fontsize=7.5, bbox_to_anchor=(0.5, 0.0))
fig.suptitle("V627 Peg (WZ Sge-type dwarf nova) on Harvard DASCH DR7 plates", x=0.07, ha="left", fontsize=11, color="#191919")
fig.subplots_adjust(left=0.07, right=0.99, top=0.86, bottom=0.2)

buf = io.BytesIO()
fig.savefig(buf, format="png", dpi=100)
os.makedirs(os.path.dirname(OUT), exist_ok=True)
Image.open(buf).convert("RGB").save(OUT, "WEBP", quality=88, method=6)
print("wrote", os.path.normpath(OUT), os.path.getsize(OUT), "bytes")
