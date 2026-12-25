#!/usr/bin/env python3
"""Recomputes the numbers quoted for 2MASS J22400676+2241074 from the tables in this folder. Standard library, a few seconds.

  python3 findings/code/j2240-2241-stretched-red-dwarf/verify.py
  python3 findings/code/j2240-2241-stretched-red-dwarf/verify.py --blind     also searches the WISE 3.4 micron data blindly (minutes)

Model for every band by itself, in percent of the light: a constant, two humps per lap that keep step with the orbit, and one
wave per lap on its own clock. The own clock runs faster than the orbit by df laps per day; df = 0 would be in step."""
import cmath
import csv
import math
import random
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
P, T0 = 0.14763802, 58500.01870          # days; a maximum of the double hump, MJD (TDB, at the Sun-Earth barycentre)
F = 1 / P
bad = 0


def table(name):
    return list(csv.DictReader(open(HERE / name, encoding="utf-8")))


def check(what, value, low, high, digits=1):
    global bad
    ok = low <= value <= high
    bad += not ok
    print(f"  {'ok  ' if ok else 'FAIL'} {what}: {value:.{digits}f}")


def solve(a, b):
    n = len(b)
    m = [r[:] + [float(i == j) for j in range(n)] + [b[i]] for i, r in enumerate(a)]
    for i in range(n):
        p = max(range(i, n), key=lambda k: abs(m[k][i]))
        m[i], m[p] = m[p], m[i]
        d = m[i][i]
        m[i] = [x / d for x in m[i]]
        for k in range(n):
            if k != i and m[k][i]:
                q = m[k][i]
                m[k] = [x - q * y for x, y in zip(m[k], m[i])]
    return [r[-1] for r in m], [r[n:2 * n] for r in m]


def fit(points, df):
    """points: (days, percent, error). Returns coefficients, their covariance and chi square."""
    rows = []
    for t, y, e in points:
        a, b = 4 * math.pi * F * (t - T0), 2 * math.pi * (F + df) * (t - T0)
        rows.append(((1.0, math.cos(a), math.sin(a), math.cos(b), math.sin(b)), y, 1 / e ** 2))
    n = 5
    A = [[sum(w * x[i] * x[j] for x, _, w in rows) for j in range(n)] for i in range(n)]
    B = [sum(w * x[i] * y for x, y, w in rows) for i in range(n)]
    c, cov = solve(A, B)
    chi = sum(w * (y - sum(p * q for p, q in zip(c, x))) ** 2 for x, y, w in rows)
    return c, cov, chi


def wave(c, cov, chi, n, i, per):
    s = max(1, chi / (n - 5))
    a = math.hypot(c[i], c[i + 1])
    e = math.sqrt(s * (cov[i][i] + cov[i + 1][i + 1]) / 2)
    return a, e, (math.atan2(c[i + 1], c[i]) / 2 / math.pi / per) % (1 / per), e / a / 2 / math.pi / per


def percent(rows):
    out = []
    for r in rows:
        k = 10 ** (-0.4 * (float(r["mag"]) - float(r["level"])))
        out.append((float(r["mjd_tdb"]), 100 * (k - 1), 92.1 * float(r["mag_err"])))
    return out


lc = table("light_curves.csv")
data = {b: percent([r for r in lc if r["band"] == b]) for b in ("g", "r", "i", "W1", "W2")}
STEP = [i * 1e-5 for i in range(-5, 51)]

print("1. Is the one-per-lap wave in step with the orbit? (df in laps per day; gain in chi square over df = 0)")
curve = {}
for b in ("g", "r", "W1", "W2"):
    x = [fit(data[b], d)[2] for d in STEP]
    s = min(x) / (len(data[b]) - 5)
    curve[b] = [v / s for v in x]
own = {}
for name, group, lo, hi, gain in (("ZTF g and r", ("g", "r"), 2.4, 2.8, 150), ("WISE 3.4 and 4.6 micron", ("W1", "W2"), 3.0, 3.4, 60)):
    tot = [sum(curve[b][i] for b in group) for i in range(len(STEP))]
    j = min(range(len(tot)), key=lambda i: tot[i])
    d = STEP[j]
    own[group[0]] = d
    check(f"{name}: df x 10000", d * 1e4, lo, hi, 2)
    check("     gain in chi square over a wave in step", tot[STEP.index(0.0)] - tot[j], gain, 1e9, 0)
    print(f"       = {d * 365.25:.3f} laps a year, once around in {1 / d / 365.25:.1f} years, {(P - 1 / (F + d)) * 86400:.2f} s per lap faster")

both = [sum(curve[b][i] for b in ("g", "r", "W1", "W2")) for i in range(len(STEP))]
alone = sum(min(sum(curve[b][i] for b in group) for i in range(len(STEP))) for group in (("g", "r"), ("W1", "W2")))
check("one common rate for ZTF and WISE fits worse by (chi square)", min(both) - alone, 8, 20, 0)

print("2. Size of both waves, percent of the light, half of peak to trough")
want = {"g": (4.2, 9.2), "r": (5.0, 2.6), "i": (4.1, 0.8), "W1": (3.7, 5.5), "W2": (1.3, 6.3)}   # as in the table of the entry
phase = {}
for b, pts in data.items():
    d = own["W1"] if b[0] == "W" else own["g"]
    c, cov, chi = fit(pts, d)
    h, w = wave(c, cov, chi, len(pts), 1, 2), wave(c, cov, chi, len(pts), 3, 1)
    phase[b] = (h[2], h[3])
    print(f"  {b:2s} n = {len(pts):4d}   two humps {h[0]:4.1f} +- {h[1]:.1f}, top at {(h[2] + .25) % .5 - .25:.3f} +- {h[3]:.3f} laps   one wave {w[0]:4.1f} +- {w[1]:.1f}")
    check(f"{b} two humps", h[0], want[b][0] - .051, want[b][0] + .051)
    check(f"{b} one wave", w[0], want[b][1] - .051, want[b][1] + .051)
off = (phase["W1"][0] - phase["r"][0] + .25) % .5 - .25
check("double hump, WISE 3.4 micron after ZTF r, laps", off, .025, .035, 3)
print(f"       its error {math.hypot(phase['W1'][1], phase['r'][1]):.3f}")

print("3. Top of the once-per-lap wave on the orbit, season by season -> season_phase.csv")
out = [["band", "year", "n", "size_percent", "size_err", "phase_laps", "phase_err"]]
for b, edges in (("g", [58150 + 365.25 * i for i in range(9)]), ("r", [58150 + 365.25 * i for i in range(9)]),
                 ("W1", [55300, 55600, 57450, 58150, 58750, 59450, 60000, 60600]), ("W2", [55300, 55600, 57450, 58150, 58750, 59450, 60000, 60600])):
    c0 = fit(data[b], own["W1"] if b[0] == "W" else own["g"])[0]
    s = curve[b] and min(fit(data[b], d)[2] for d in (2.6e-4, 3.2e-4)) / (len(data[b]) - 5)
    for lo, hi in zip(edges, edges[1:]):
        q = [(t, y - c0[1] * math.cos(4 * math.pi * F * (t - T0)) - c0[2] * math.sin(4 * math.pi * F * (t - T0)), e) for t, y, e in data[b] if lo <= t < hi]
        if len(q) < 25:
            continue
        X = [((1.0, math.cos(2 * math.pi * F * (t - T0)), math.sin(2 * math.pi * F * (t - T0))), y, 1 / e ** 2) for t, y, e in q]
        A = [[sum(w * x[i] * x[j] for x, _, w in X) for j in range(3)] for i in range(3)]
        c, cov = solve(A, [sum(w * x[i] * y for x, y, w in X) for i in range(3)])
        a, e = math.hypot(c[1], c[2]), math.sqrt(s * (cov[1][1] + cov[2][2]) / 2)
        year = 2018.0452 + (sum(t for t, _, _ in q) / len(q) - 58135.5) / 365.25
        out.append([b, f"{year:.2f}", len(q), f"{a:.1f}", f"{e:.1f}", f"{(math.atan2(c[2], c[1]) / 2 / math.pi) % 1:.3f}", f"{e / a / 2 / math.pi:.3f}"])
with open(HERE / "season_phase.csv", "w", encoding="utf-8", newline="") as f:
    csv.writer(f, lineterminator="\n").writerows(out)
g = {r[1][:4]: float(r[5]) for r in out[1:] if r[0] == "g"}
print("  g:", "  ".join(f"{y} {v:.2f}" for y, v in g.items()))
check("g, slide from the 2019 to the 2023 season, laps", g["2019"] - g["2023"], .3, .5, 2)
w = [(float(r[1]), float(r[5])) for r in out[1:] if r[0] == "W1"]
print("  3.4 micron:", "  ".join(f"{y:.1f} {v:.2f}" for y, v in w))

print("4. Comparison stars. Nine in WISE: largest once-per-lap wave and double hump")
stars = {}
for r in table("wise_comparison_stars.csv"):
    stars.setdefault((r["allwise"], r["band"]), []).append(r)
top = [0, 0]
for (name, b), rows in stars.items():
    pts = percent(rows)
    c, cov, chi = fit(pts, own["W1"])
    for k, (i, per) in enumerate(((3, 1), (1, 2))):
        a, e = wave(c, cov, chi, len(pts), i, per)[:2]
        top[k] = max(top[k], a / e)
print(f"  {len({k[0] for k in stars})} stars; largest wave {top[0]:.1f} sigma, largest double hump {top[1]:.1f} sigma")
check("largest wave in a comparison star, sigma", top[0], 0, 3)

z = table("ztf_comparison_stars.csv")
print(f"  ZTF, {len({r['star'] for r in z})} stars (results only): largest wave {max(float(r['one_wave_mag']) / float(r['one_wave_err']) for r in z):.1f} sigma, "
      f"largest double hump {max(float(r['two_humps_mag']) / float(r['two_humps_err']) for r in z):.1f} sigma")

print("5. The star and its room (Mann et al. 2015, 2019 for mass and size; Eggleton 1983 for the Roche lobe)")
col = {}
for r in table("colours.csv"):
    col.setdefault(r["band"], []).append((float(r["mag"]), float(r["mag_err"])))
dist = 1000 / (4.0223 + .0447)
mk = col["Ks"][0][0] - .017 - 5 * math.log10(dist / 10)
mass = 10 ** sum(c * (mk - 7.5) ** i for i, c in enumerate((-.642, -.208, -8.43e-4, 7.87e-3, 1.42e-4, -2.13e-4)))
size = 1.9515 - .3520 * mk + .01680 * mk ** 2


def apart(m, p=P):
    return 4.2083 * (m * p ** 2) ** (1 / 3)       # solar radii, solar masses, days


def lobe(q):
    x = q ** (1 / 3)
    return .49 * x * x / (.6 * x * x + math.log(1 + x))


check("distance, light-years", dist * 3.2616, 795, 810, 0)
check("mass, Sun = 1", mass, .20, .22, 2)
check("radius, Sun = 1", size, .23, .25, 2)
room = lobe(mass / .6) * apart(mass + .6)
check("room beside a 0.6-Sun companion at 3.54 h, radius", room, .31, .33, 2)
check("filled, percent", 100 * size / room, 73, 77, 0)
check("room at 1.77 h, radius (smaller than the star)", lobe(mass / .6) * apart(mass + .6, P / 2), .19, .21, 2)
mk2 = mk + 2.5 * math.log10(2)
m2 = 10 ** sum(c * (mk2 - 7.5) ** i for i, c in enumerate((-.642, -.208, -8.43e-4, 7.87e-3, 1.42e-4, -2.13e-4)))
check("twin red dwarfs sharing the light: each fills, percent", 100 * (1.9515 - .3520 * mk2 + .01680 * mk2 ** 2) / (lobe(1) * apart(2 * m2)), 57, 63, 0)

print("6. Extra ultraviolet and infrared light")
o = {r["colour"]: r for r in table("ordinary_red_dwarfs.csv")}
f = lambda k: float(o[k]["this_star"]) - float(o[k]["ordinary_median"])
check("u, times an ordinary red dwarf", 10 ** (-.4 * f("u-r")), 3.0, 3.7)
w2 = f("J-W1") + f("W1-W2")
check("4.6 micron, times ordinary", 10 ** (.4 * w2), 1.3, 1.6, 2)
check("12 micron, times ordinary", 10 ** (.4 * (w2 + f("W2-W3"))), 6, 10, 0)


def era(rows, lo, hi):
    v = sorted(float(r["mag"]) for r in rows if r["band"] == "W2" and lo <= float(r["mjd_tdb"]) < hi)
    n, m = len(v), sum(v) / len(v)
    return (v[(n - 1) // 2] + v[n // 2]) / 2, 1.25 * math.sqrt(sum((x - m) ** 2 for x in v) / n / n)


(a1, e1), (a2, e2), (a3, e3) = era(lc, 56700, 57950), era(lc, 58700, 59650), era(lc, 59650, 60600)
print(f"  4.6 micron: 2014-17 {a1:.2f} +- {e1:.2f}, 2019-21 {a2:.2f} +- {e2:.2f}, 2022-24 {a3:.2f} +- {e3:.2f} mag")
check("     brightening from 2014-17 to 2019-21, mag", a1 - a2, .25, .29, 2)
check("     its error", math.hypot(e1, e2), .025, .040, 2)
comp = [abs(era(rows, 56700, 57950)[0] - era(rows, 58700, 59650)[0]) for (_, b), rows in stars.items() if b == "W2"]
check("     largest change of a comparison star", max(comp), 0, .1, 2)


def disc(lam, temp):                                # light of a glowing sphere per unit frequency, relative
    return 1 / lam ** 3 / (math.exp(14388 / lam / temp) - 1)


def warm(ab, lam, radius):                          # temperature of a sphere of this radius giving this AB magnitude
    lo, hi = 2000., 60000.
    for _ in range(60):
        t = (lo + hi) / 2
        flux = math.pi * 2 * 6.626e-27 / (2.998e10) ** 2 * (2.998e14) ** 3 * disc(lam, t) * (radius * 6.957e10 / dist / 3.0857e18) ** 2
        lo, hi = (t, hi) if flux < 3.631e-20 * 10 ** (-.4 * ab) else (lo, t)
    return t


spot = lambda lam: disc(lam, 2800) / disc(lam, 3200) - 1
check("a dark patch that makes 5.5% at 3.4 micron makes this much in red light, percent", 5.5 * spot(.64) / spot(3.35), 12, 20, 0)
nuv = col["NUV"][0]
t6 = warm(nuv[0] - .4 - nuv[1], .227, .0125)
check("hottest 0.6-Sun white dwarf the near-ultraviolet allows (+1 sigma), K", t6, 7400, 8300, 0)
caught = .0125 ** 2 * (t6 / 5772) ** 4 * (.26 / apart(mass + .6)) ** 2 / 4
g_light = 4 * math.pi * (dist * 3.0857e18) ** 2 * 3.631e-20 * 10 ** (-.4 * (20.27 - .17)) * 2.998e14 * (1 / .415 - 1 / .55) / 3.828e33
check("swing of the g light / all light the red star can catch from it", 2 * .092 * g_light / caught, 2, 4)

if "--blind" in sys.argv:
    print("7. Blind search in the WISE 3.4 micron data alone, 1 to 30 laps per day, against 4 shuffles")
    pts = data["W1"]
    t = [p[0] - pts[0][0] for p in pts]
    w = [1 / (p[2] ** 2 + 16) for p in pts]
    step, n = 1 / (3 * max(t)), int(29 * 3 * max(t))

    def best(y):
        m = sum(a * b for a, b in zip(w, y)) / sum(w)
        z = [a * (b - m) * cmath.exp(2j * math.pi * x) for a, b, x in zip(w, y, t)]
        turn = [cmath.exp(2j * math.pi * step * x) for x in t]
        top = (0, 0)
        for k in range(n):
            s = abs(sum(z))
            if s > top[0]:
                top = (s, 1 + k * step)
            z = [a * b for a, b in zip(z, turn)]
        return top
    y = [p[1] for p in pts]
    real = best(y)
    rng, sh = random.Random(1), []
    for _ in range(4):
        q = y[:]
        rng.shuffle(q)
        sh.append(best(q)[0])
    check("strongest rhythm, days", 1 / real[1], .1476, .1477, 5)
    check("its strength over the best shuffle", real[0] / max(sh), 1.05, 9, 2)

print("All checks passed." if not bad else f"{bad} checks FAILED.")
sys.exit(bool(bad))
