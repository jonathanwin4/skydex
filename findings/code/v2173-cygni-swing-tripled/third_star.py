#!/usr/bin/env python3
"""Do the dips of V2173 Cygni keep steady time? Tests for a third star with an orbit of months. Needs numpy; about 20 seconds.

  python3 findings/code/v2173-cygni-swing-tripled/third_star.py

1. Times of the dips from tess.csv, one for every five turns of the pair. Writes dip_times.csv.
2. An orbit around a third star (light needs time to cross it) against clocks without an orbit, and against rival periods.
3. The same after giving the sectors each other's offsets.
4. Other binaries, timed in the same way (control_dip_times.csv).
5. Does the pair move as this orbit demands? The velocities of Gaia DR4 (gaia_velocities.csv).
Times are BJD - 2440000. The mission's 2-minute light curves carry the correction for the star's own position (README, Clock of TESS)."""
import csv
import itertools
from pathlib import Path
import numpy as np

HERE = Path(__file__).resolve().parent
P, T0 = 0.6313384, 20381.694        # one turn of the pair in 2019-2024 (days) and a minimum
HALF, STEP = P / 2, 5 * P
BLOCK = {15: 0, 16: 0, 17: 0, 56: 1, 57: 1, 76: 2, 77: 2, 83: 3, 84: 3}      # sectors that follow each other
bad = 0


def table(name):
    return list(csv.DictReader(open(HERE / name, encoding="utf-8")))


def check(what, value, low, high, digits=1):
    global bad
    ok = low <= value <= high
    bad += not ok
    print(f"  {'ok  ' if ok else 'FAIL'} {what}: {value:.{digits}f}")


def solve(a, y, w=None):
    s = np.ones(len(y)) if w is None else np.sqrt(w)
    return np.linalg.lstsq(a * s[:, None], y * s, rcond=None)[0]


def left(a, y):
    """Scatter that a model leaves, corrected for its number of free values (seconds)."""
    r = y - a @ solve(a, y)
    return float(np.sqrt(r @ r / (len(y) - a.shape[1])))


def anomaly(m, e):
    m = np.mod(m + np.pi, 2 * np.pi) - np.pi
    x = m + e * np.sin(m)
    for _ in range(15):
        x = x - (x - e * np.sin(x) - m) / (1 - e * np.cos(x))
    return x


def orbit(t, p3, e, phase):
    x = anomaly(2 * np.pi * ((t - 20000) / p3 - phase), e)
    return np.column_stack([np.cos(x) - e, np.sqrt(1 - e * e) * np.sin(x)])


def steady(t):
    u = (t - 19700) / 1000
    return np.column_stack([np.ones(len(t)), u, u * u])


def curves(t, group, n):
    return np.hstack([np.where((group == g)[:, None], np.vander((t - t[group == g].mean()) / 13, n), 0) for g in np.unique(group)])


class Search:
    """Best orbit on a fixed grid of periods (40 to 200 days), eccentricities and phases, on top of a slowly drifting clock."""
    def __init__(self, t):
        self.q0, self.par, q = np.linalg.qr(steady(t))[0], [], []
        for f in np.arange(1 / 200, 1 / 40, 1 / 12000):
            for e in (0.0, 0.2, 0.4, 0.6):
                for h in np.arange(12) / 12 if e else [0.0]:
                    a = orbit(t, 1 / f, e, h)
                    q.append(np.linalg.qr(a - self.q0 @ (self.q0.T @ a))[0])
                    self.par.append((1 / f, e, h))
        self.q = np.array(q)

    def __call__(self, y):
        y = y - self.q0 @ (self.q0.T @ y)
        return y @ y - np.sum(np.einsum("gni,n->gi", self.q, y) ** 2, 1)


def refine(t, y, start):
    fit = lambda v: left(np.hstack([steady(t), orbit(t, *v)]), y)
    best = (fit(start), *start)
    for f in (1, 0.5, 0.25, 0.12, 0.06, 0.03, 0.015):
        for _ in range(3):
            best = min((fit((a, b, c)), a, b, c) for a in best[1] + f * np.array([-0.8, -0.4, 0, 0.4, 0.8])
                       for b in np.clip(best[2] + f * np.array([-0.2, 0, 0.2]), 0, 0.95) for c in best[3] + f * np.array([-0.06, -0.03, 0, 0.03, 0.06]))
    return best                                              # scatter for the linear values; three more are free


print("1. Times of the dips")
raw = [(int(r["sector"]), float(r["time"]), float(r["mag"])) for r in table("tess.csv")]
rows = []
for s in sorted({r[0] for r in raw}):
    t = np.array([r[1] for r in raw if r[0] == s])
    y = np.array([r[2] for r in raw if r[0] == s])
    for a in np.arange(t[0], t[-1], STEP):
        k = (t >= a) & (t < a + STEP)
        if k.sum() < 0.75 * STEP * 72:                       # 72 points a day
            continue
        x, u = 2 * np.pi * (t[k] - T0) / P, (t[k] - a) / STEP * 2 - 1
        A = np.array([np.ones(k.sum()), u, u * u] + [f(n * x) for n in (1, 2, 3, 4, 6, 8) for f in (np.cos, np.sin)]).T
        c = solve(A, y[k])
        rows.append((s, a + STEP / 2, np.arctan2(c[6], c[5]) / (2 * np.pi) * HALF * 86400))   # the wave is faintest here
sec, t, late = (np.array(v) for v in zip(*rows))
n = len(t)
print(f"       {n} times in {len(set(sec))} sectors")

print("2. Scatter left, per free point (seconds)")
error = left(curves(t, sec, 4), late)
check("measuring error: a curve for every sector (24 free values)", error, 1, 3)
check("slowly drifting clock (3 free values)", left(steady(t), late), 45, 70)
check("a straight line for each of 4 blocks (8 free values, no orbit)", left(curves(t, np.array([BLOCK[int(s)] for s in sec]), 2), late), 25, 45)
search = Search(t)
grid = search(late)
first = refine(t, late, search.par[int(grid.argmin())])
scale = np.sqrt((n - 5) / (n - 8))
rms, p3, e, phase = first
check("drifting clock + orbit (8 free values)", rms * scale, 1.5, 3.5)
check("its period (days)", p3, 85, 86.6)
check("its eccentricity", e, 0.3, 0.5, 2)
rival, seen = [], [p3]
for i in np.argsort(grid):
    if all(abs(1 / search.par[i][0] - 1 / q) > 1 / 2500 for q in seen):
        seen.append(search.par[i][0])
        rival.append(refine(t, late, search.par[i]))
        if len(rival) == 6:
            break
rival.sort()
check("best rival, scatter", rival[0][0] * scale, 8, 20)
print("       rivals: " + "; ".join(f"{q[1]:.0f} days ({q[0] * scale:.0f} s)" for q in rival))
c = solve(np.hstack([steady(t), orbit(t, p3, e, phase)]), late)
size = float(np.hypot(c[3], c[4]))
check("dips early and late by (seconds)", size, 90, 108, 0)
au = size / 499.005
f = au ** 3 / (p3 / 365.25) ** 2
speed = 2 * np.pi * au * 1.495979e8 / (p3 * 86400) / np.sqrt(1 - e * e)
print(f"       path of the pair along the line of sight: {au:.2f} times the Earth-Sun distance; velocity +- {speed:.0f} km/s")
for pair in (4, 7):
    m = min(np.arange(0.3, 9, 0.01), key=lambda q: abs(q ** 3 / (pair + q) ** 2 - f))
    turn = 4 / 3 * (pair + m) / m * p3 ** 2 / P / 365.25 * (1 - e * e) ** 1.5
    print(f"       pair of {pair} Suns: third star of at least {m:.1f} Suns; the pair's orbit would turn once in {turn:.0f} years or more")
with open(HERE / "dip_times.csv", "w", newline="") as h:
    o = csv.writer(h, lineterminator="\n")
    o.writerow(["sector", "time", "seconds_late", "orbit_fit"])
    for s, a, v, q in zip(sec, t, late - steady(t) @ c[:3], orbit(t, p3, e, phase) @ c[3:]):
        o.writerow([s, f"{a:.2f}", f"{v:.1f}", f"{q:.1f}"])

print("3. Sector offsets shuffled, all 719 other orders")
names = sorted(set(sec))
mean = {s: late[sec == s].mean() for s in names}
best = []
for order in itertools.permutations(names):
    if list(order) != names:
        z = late.copy()
        for s, q in zip(names, order):
            z[sec == s] += mean[q] - mean[s]
        best.append(search(z).min())
real = np.sqrt(grid.min() / (n - 8))
check("orders that an orbit fits as well as the true one (same grid)", float(np.sum(np.sqrt(np.array(best) / (n - 8)) <= real)), 0, 0, 0)
print(f"       true order {real:.1f} s; the 719 others: lowest {np.sqrt(min(best) / (n - 8)):.1f}, middle {np.sqrt(np.median(best) / (n - 8)):.0f} s")

print("4. Other binaries: how much does the clock bend inside runs of consecutive sectors? (No sector offset can cause this)")
stars = {}
for r in table("control_dip_times.csv"):
    stars.setdefault(r["tic"], []).append((int(r["sector"]), float(r["time"]), float(r["seconds_late"])))
stars["V2173 Cyg"] = list(zip(sec, t, late))
ratio = {}
for name, v in stars.items():
    s, a, y = (np.array(q) for q in zip(*v))
    err, bend = left(curves(a, s, 3), y), left(curves(a, np.array([BLOCK[int(q)] for q in s]), 2), y)
    ratio[name] = bend / err
    print(f"       {name}: around straight lines {bend:.1f} s, measuring error {err:.1f} s, ratio {bend / err:.1f}")
own = ratio.pop("V2173 Cyg")
check("V2173 Cygni, ratio", own, 6, 25)
check(f"largest ratio among {len(ratio)} others", max(ratio.values()), 0.8, 5)

print("5. Velocities of Gaia DR4, 2014-2020")
g = table("gaia_velocities.csv")
tg, y, er = (np.array([float(r[k]) for r in g]) for k in ("time", "km_s", "error"))
want = (orbit(tg + 0.01, p3, e, phase) - orbit(tg - 0.01, p3, e, phase)) @ c[3:] / 0.02 / 86400 * 299792.458
x = 2 * np.pi * (tg - T0) / 0.6313364
A = np.array([np.ones(len(tg)), np.cos(x), np.sin(x), np.cos(2 * x), np.sin(2 * x), want]).T
w, keep = 1 / (er ** 2 + 9), np.ones(len(tg), bool)
for _ in range(6):
    b = solve(A[keep], y[keep], w[keep])
    r = y - A @ b
    keep = abs(r) < 4 * 1.4826 * np.median(abs(r[keep]))
err = np.sqrt(np.linalg.inv((A[keep] * w[keep][:, None]).T @ A[keep])[5, 5] * np.sum(w[keep] * r[keep] ** 2) / (keep.sum() - 6))
check("share of the expected motion that the velocities show", float(b[5]), -0.12, 0.12, 2)
check("its error", float(err), 0, 0.06, 2)
print("ALL OK" if not bad else f"{bad} FAILED")
raise SystemExit(bool(bad))
