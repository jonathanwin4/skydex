#!/usr/bin/env python3
"""Draws the entry's figure from the tables beside this file (needs numpy and matplotlib).

  python3 make_figure.py out.png
"""
import csv
import sys
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

HERE = Path(__file__).resolve().parent
INK, GREY, BLUE, ORANGE, AQUA = "#191919", "#666666", "#257de0", "#f47230", "#00b894"
PERIOD, T0, PEAK = 1.359817, 57936.875, 0.522


def table(name):
    with open(HERE / name, newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))


def col(rows, key):
    return np.array([float(r[key]) for r in rows])


plt.rcParams.update({"font.family": "sans-serif", "font.sans-serif": ["Helvetica Neue", "Arial", "DejaVu Sans"], "font.size": 15,
                     "axes.edgecolor": "#cfcfcf", "xtick.color": GREY, "ytick.color": GREY, "axes.labelcolor": GREY, "text.color": INK})
fig = plt.figure(figsize=(9.6, 11.2), dpi=150, facecolor="white")
gs = fig.add_gridspec(2, 2, width_ratios=[1.75, 1], height_ratios=[1.75, 1], hspace=0.36, wspace=0.24,
                      left=0.115, right=0.975, top=0.885, bottom=0.07)
a = fig.add_subplot(gs[0, 0])
b = fig.add_subplot(gs[0, 1])


def averaged(speeds=(0, 37.5, 120)):
    """The three calcium lines in three exposures, each divided by its smooth background, averaged in steps of 15 km/s.
    Background: a cubic through the best model star 110 to 330 km/s either side of the line, the same for data and curves."""
    groups, grid = {}, np.arange(-300, 301, 2.0)
    for r in table("spectrum.csv"):
        if r["used"] == "1":
            groups.setdefault((r["exposure"], r["line"]), []).append(r)
    edges = np.arange(-307.5, 308, 15)
    num, den, total, curve = np.zeros(len(edges) - 1), np.zeros(len(edges) - 1), 0.0, {v: 0.0 for v in speeds}
    for rows in groups.values():
        v0, f, e = col(rows, "speed_kms"), col(rows, "flux"), col(rows, "error")
        s = v0 - 1011
        u = (v0 - (v0.max() + v0.min()) / 2) / ((v0.max() - v0.min()) / 2)
        fit = {}
        for v in speeds:
            A = np.vander(u, 3) * col(rows, f"model_{v}")[:, None]
            fit[v] = A @ np.linalg.lstsq(A / e[:, None], f / e, rcond=None)[0]
        side = (abs(s) > 110) & (abs(s) < 330)
        base = np.polyval(np.polyfit(s[side] / 100, fit[37.5][side], 3), s / 100)
        w = (base / e) ** 2
        num += np.histogram(s, edges, weights=w * f / base)[0]
        den += np.histogram(s, edges, weights=w)[0]
        total += np.median(w)
        for v in speeds:
            curve[v] = curve[v] + np.median(w) * np.interp(grid, s, fit[v] / base)
    return (edges[1:] + edges[:-1]) / 2, num / den, den ** -0.5, grid, {v: c / total for v, c in curve.items()}


points, curves = table("line_points.csv"), table("line_curves.csv")
x = col(curves, "speed_kms")
px, py, pe, cx, cy = averaged()
for v, c, w in ((0, AQUA, 2.4), (120, ORANGE, 2.4), (37.5, BLUE, 3.4)):
    a.plot(cx, cy[v], color=c, lw=w, zorder=3, solid_capstyle="round")
b.plot(x, col(curves, "ACGru_15"), color=BLUE, lw=3.0, zorder=3, solid_capstyle="round")
for ax, p in ((a, (px, py, pe)), (b, (col(points, "speed_kms"), col(points, "brightness"), col(points, "error")))):
    ax.errorbar(*p, fmt="o", ms=6.5, color=INK, ecolor="#9c9c9c", elinewidth=1.3, zorder=5)
    ax.set_xlabel("Speed (km/s)", fontsize=13.5)
    ax.grid(axis="y", color="#ececec", lw=0.9)
    ax.set_axisbelow(True)
a.set_xlim(-215, 215)
b.set_xlim(-140, 140)
b.set_xticks([-100, 0, 100])
a.set_ylim(0.785, 1.055)
a.set_yticks([0.80, 0.85, 0.90, 0.95, 1.00])
b.set_ylim(0.36, 1.10)
b.set_yticks([0.4, 0.6, 0.8, 1.0])
a.set_ylabel("Brightness (1 = beside the line)")
a.set_title("S5-HVS1, average of three lines", loc="left", fontsize=17, fontweight="bold")
b.set_title("AC Gru, control star,\nsame exposures", loc="left", fontsize=15, fontweight="bold")
for ax, items in ((a, ((BLUE, "38 km/s: best match"), (AQUA, "0 km/s: no spin"), (ORANGE, "120 km/s: too fast"), (None, "measured"))),
                  (b, ((BLUE, "15 km/s"),))):
    for k, (c, text) in enumerate(items):
        lo, hi = ax.get_ylim()
        y = lo + (hi - lo) * ((0.245 if ax is a else 0.05) - 0.062 * k)
        x0 = ax.get_xlim()[0] + 10
        if c:
            ax.plot([x0, x0 + 24], [y, y], color=c, lw=3.4, solid_capstyle="round")
        else:
            ax.plot([x0 + 12], [y], "o", color=INK, ms=6.5)
        ax.text(x0 + 31, y, text, va="center", fontsize=14.5)

d = fig.add_subplot(gs[1, :])
N = 8
gaia = [r for r in table("gaia_points.csv") if r["used"] == "1"]
tess = table("tess_points.csv")
hours = PERIOD * 24
grid = np.linspace(0, 2, 400)


def bins(t, y, w):
    ph = ((t - T0) / PERIOD - PEAK + 0.5) % 1
    k = np.floor(ph * N).astype(int)
    m = np.array([np.sum((w * y)[k == i]) / np.sum(w[k == i]) for i in range(N)])
    e = np.array([np.sqrt(np.sum((w * (y - m[i]))[k == i] ** 2)) / np.sum(w[k == i]) for i in range(N)])
    return (np.arange(N) + 0.5) / N, m, e


def scan_free(rows, jitter):
    """Gaia light with the four scan-angle terms fitted together with the cycle and removed, and the fitted cycle."""
    rows = [r for r in rows if r["scan_angle_rad"]]
    t, y, e, s = (col(rows, k) for k in ("mjd", "flux_pct", "error_pct", "scan_angle_rad"))
    p, w = 2 * np.pi * (t - T0) / PERIOD, 1 / (e ** 2 + jitter ** 2)
    A = np.column_stack([np.cos(p), np.sin(p), np.ones(len(t))] + [f(h * s) for h in (2, 4) for f in (np.cos, np.sin)])
    q = np.linalg.lstsq(A * np.sqrt(w)[:, None], y * np.sqrt(w), rcond=None)[0]
    return t, y - A[:, 2:] @ q[2:], w, np.hypot(q[0], q[1]), np.arctan2(q[1], q[0]) / 2 / np.pi % 1


gt, gy, gw, gamp, gph = scan_free(gaia, 0.27)
print(f"Gaia wave {gamp:.3f} %, phase {gph:.3f}")
sets = ((gt, gy, gw, BLUE, gamp, gph, -0.012),
        (col(tess, "mjd"), col(tess, "flux_pct"), np.ones(len(tess)), ORANGE, 0.215, 0.493, 0.012))
for t, y, w, c, amp, ph0, dx in sets:
    f, m, e = bins(t, y, w)
    d.plot(grid * hours, amp * np.cos(2 * np.pi * (grid - 0.5 - (ph0 - PEAK))), color=c, lw=2.4, zorder=2)
    for s in (0, 1):
        d.errorbar((f + s + dx) * hours, m, e, fmt="o", ms=7, color=c, ecolor=c, elinewidth=1.4, mec="white", mew=1, zorder=4)
d.axhline(0, color="#dddddd", lw=1, zorder=0)
d.set_xlim(0, 2 * hours)
d.set_ylim(-0.72, 0.80)
d.set_xlabel("Hours (the same 32.6-hour cycle drawn twice)", fontsize=13.5)
d.set_ylabel("Light (%)")
d.set_title("Its light repeats every 1.36 days", loc="left", fontsize=17, fontweight="bold")
for k, (c, text) in enumerate(((BLUE, "Gaia"), (ORANGE, "TESS"))):
    d.plot([24.5 + 10.5 * k], [0.67], "o", ms=9, color=c, mec="white")
    d.text(25.7 + 10.5 * k, 0.67, text, va="center", fontsize=14.5)
for ax in (a, b, d):
    ax.spines[["top", "right"]].set_visible(False)
    ax.tick_params(length=0)
fig.text(0.03, 0.965, "The star our galaxy’s black hole threw out seems to turn slowly", fontsize=19.5, fontweight="bold", ha="left")
fig.text(0.03, 0.936, "The faster a star turns, the wider its calcium lines get", fontsize=15.5, color=GREY, ha="left")
fig.savefig(sys.argv[1] if len(sys.argv) > 1 else "figure.png", facecolor="white")
