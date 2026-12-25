#!/usr/bin/env python3
"""Recomputes the numbers quoted for V2173 Cygni from the tables in this folder. Standard library, about a minute.

  python3 findings/code/v2173-cygni-swing-tripled/verify.py

Swing = height of the 7.6-hour wave (twice its amplitude), measured the same way in every data set. One turn of the pair is 15.15 hours
(0.63134 d) and shows this wave twice. Times are BJD - 2440000. Writes wave_height.csv, minimum_times.csv and tilt_model.csv."""
import csv
import math
import random
from pathlib import Path

HERE = Path(__file__).resolve().parent
P, T0 = 0.6313364, 20381.694          # one turn (days) and a minimum, from Gaia and TESS, 2014-2024
bad = 0
random.seed(4)


def table(name):
    return list(csv.DictReader(open(HERE / name, encoding="utf-8")))


def check(what, value, low, high, digits=4):
    global bad
    ok = low <= value <= high
    bad += not ok
    print(f"  {'ok  ' if ok else 'FAIL'} {what}: {value:.{digits}f}")


def median(v):
    v = sorted(v)
    return (v[(len(v) - 1) // 2] + v[len(v) // 2]) / 2


def solve(rows, y, w):
    """Weighted least squares."""
    n = len(rows[0])
    a = [[0.0] * (n + 1) for _ in range(n)]
    for r, v, u in zip(rows, y, w):
        for i in range(n):
            ri = r[i] * u
            for j in range(i, n):
                a[i][j] += ri * r[j]
            a[i][n] += ri * v
    for i in range(n):
        for j in range(i):
            a[i][j] = a[j][i]
    for i in range(n):
        k = max(range(i, n), key=lambda q: abs(a[q][i]))
        a[i], a[k] = a[k], a[i]
        for q in range(n):
            if q != i:
                f = a[q][i] / a[i][i]
                if f:
                    a[q] = [x - f * z for x, z in zip(a[q], a[i])]
    return [a[i][n] / a[i][i] for i in range(n)]


def waves(t, n, period=P):
    x = 2 * math.pi * ((t - T0) / period)
    return [1.0] + [f(k * x) for k in range(1, n + 1) for f in (math.cos, math.sin)]


def fit(t, y, w, n, period=P, clip=4.0):
    """Waves of period, period/2, ... with clipping. Returns coefficients and the indices kept."""
    rows = [waves(x, n, period) for x in t]
    keep = list(range(len(t)))
    for _ in range(4):
        c = solve([rows[i] for i in keep], [y[i] for i in keep], [w[i] for i in keep])
        r = [v - sum(a * b for a, b in zip(q, c)) for q, v in zip(rows, y)]
        s = 1.4826 * median([abs(r[i]) for i in keep])
        keep = [i for i in range(len(t)) if abs(r[i]) < clip * max(s, 0.8 / math.sqrt(w[i]))]
    return c, keep, rows


def height(c, k=2):
    return 2 * math.hypot(c[2 * k - 1], c[2 * k])


def groups(t, gap=0.6):
    g, out = [], []
    for i, x in enumerate(t):
        if g and x - t[g[-1]] > gap:
            out.append(g)
            g = []
        g.append(i)
    return out + [g]


def spread(v):
    m = sum(v) / len(v)
    return math.sqrt(sum((x - m) ** 2 for x in v) / (len(v) - 1))


def early(mid, a, b, period=P):
    """Minutes by which the 7.6-hour wave comes late (+) or early (-) against the clock, near a given time. a, b: its cosine and sine parts."""
    x = math.atan2(b, a) / (2 * math.pi)                    # the wave is faintest where 2 (t - T0) / period = x
    half = period / 2
    n = round((mid - T0) / half - x)
    t = T0 + (n + x) * half
    k = round((t - T0) / (P / 2))
    return t, (t - T0 - k * P / 2) * 1440


year = lambda t: 2019 + (t - 18484.5) / 365.25
sizes, times = [], []

print("Hipparcos, 1989-1993")
ph = 0.631356
r = [x for x in table("hipparcos.csv") if int(x["flag"]) <= 2]
t = [float(x["time"]) for x in r]
y = [float(x["hp_mag"]) for x in r]
w = [1 / (float(x["error"]) ** 2 + 0.004 ** 2) for x in r]
c, keep, rows = fit(t, y, w, 4, ph)
g = [[i for i in v if i in set(keep)] for v in groups(t)]
g = [v for v in g if v]
b = []
for _ in range(300):
    k = [i for _ in g for i in random.choice(g)]
    b.append(height(solve([rows[i] for i in k], [y[i] for i in k], [w[i] for i in k])))
check("swing", height(c), 0.040, 0.044)
check("error (visits redrawn)", spread(b), 0.0012, 0.0025)
print(f"       {len(keep)} measurements on {len(g)} visits")
sizes.append(["Hipparcos", 1989.8, 1993.0, 1991.2, height(c), 0.002, "this work"])
hc = c
for lo, hi in ((7800, 8150), (8150, 8400), (8400, 8800), (8800, 9100)):
    k = [i for i in keep if lo <= t[i] < hi]
    d = solve([[1.0, rows[i][3], rows[i][4]] for i in k], [y[i] for i in k], [w[i] for i in k])
    mid = sum(t[i] for i in k) / len(k)
    e = [1.0 / math.sqrt(sum(w[i] for i in k) / 2 / 1.5) / math.hypot(d[1], d[2]) / (2 * math.pi) * P / 2 * 1440]
    tm, oc = early(mid, d[1], d[2], ph)
    times.append(["Hipparcos", tm, oc, e[0]])

print("Tycho, the star mapper of the same satellite, on the clock of Hipparcos")
r = [x for x in table("tycho.csv") if int(x["flag"]) & 7 == 0]
t = [float(x["time"]) for x in r]
mb, mv = median([float(x["bt_mag"]) for x in r]), median([float(x["vt_mag"]) for x in r])
y = [(float(x["bt_mag"]) - mb + float(x["vt_mag"]) - mv) / 2 for x in r]
w = [4 / (float(x["bt_error"]) ** 2 + float(x["vt_error"]) ** 2) for x in r]
q = math.hypot(hc[3], hc[4])
u = [(a[3] * hc[3] + a[4] * hc[4]) / q for a in (waves(x, 2, ph) for x in t)]
f = lambda k: 2 * solve([[1.0, u[i]] for i in k], [y[i] for i in k], [w[i] for i in k])[1]
g = groups(t)
b = [f([i for _ in g for i in random.choice(g)]) for _ in range(500)]
check("swing, blue and yellow together", f(range(len(t))), 0.034, 0.045)
check("error", spread(b), 0.004, 0.008)
sizes.append(["Tycho", 1989.8, 1993.0, 1991.2, f(range(len(t))), 0.006, "this work"])

print("Published: October 2000 and 2001-2004")
p = table("published.csv")
apt = 2 * float([x for x in p if "APT" in x["telescope"]][0]["amplitude_mag"])
mer = {x["passband"]: 2 * float(x["amplitude_mag"]) for x in p if x["telescope"] == "Mercator"}
check("robotic telescope in Arizona", apt, 0.0599, 0.0601)
check("Mercator, V", mer["Geneva V"], 0.069, 0.0695)
check("Mercator, largest over smallest swing in seven colours", max(mer.values()) / min(mer.values()), 1.0, 1.03, 3)
sizes.append(["Wolfgang-Amadeus (APT)", 2000.77, 2000.77, 2000.77, apt, 0.002, "Kallinger et al. 2002; no error given there, 0.002 assumed"])
sizes.append(["Mercator", 2001.4, 2004.8, 2002.9, mer["Geneva V"], 0.0012, "De Cat et al. 2007"])
for yr in (2001.9, 2003.9):
    x = 1544.5 + (yr - 2000) * 365.25                       # their sine: faintest where f t + phase = 1/4, t = JD - 2450000
    n = round(3.16780 * x + 0.483 - 0.25)
    tm = (n + 0.25 - 0.483) / 3.16780 + 10000 + 64.2 / 86400
    k = round((tm - T0) / (P / 2))
    times.append(["Mercator", tm, (tm - T0 - k * P / 2) * 1440, 7.0])

print("TESS, 2019-2024")
r = table("tess.csv")
tess = {}
for s in ("16", "57", "76", "77", "83", "84"):
    t = [float(x["time"]) for x in r if x["sector"] == s]
    y = [float(x["mag"]) for x in r if x["sector"] == s]
    c, keep, rows = fit(t, y, [4e5] * len(t), 8)
    curve = [sum(a * b for a, b in zip(waves(T0 + P * i / 500, 8), c)) for i in range(500)]
    mid = sum(t) / len(t)
    tess[s] = (year(mid), height(c), height(c, 4) / height(c), max(curve) - min(curve), c)
    sizes.append([f"TESS sector {s}", year(min(t)), year(max(t)), year(mid), height(c), 0.003, "this work"])
    tm, oc = early(mid, c[3], c[4])
    times.append([f"TESS sector {s}", tm, oc, 1.0])
    print(f"       {year(mid):.2f}: swing {height(c):.4f}, brightest to faintest {max(curve) - min(curve):.4f}, quarter wave to half wave {height(c, 4) / height(c):.3f}")
check("2019", tess["16"][1], 0.119, 0.122)
check("2022", tess["57"][1], 0.126, 0.129)
check("March 2024", (tess["76"][1] + tess["77"][1]) / 2, 0.130, 0.132)
check("September and October 2024", (tess["83"][1] + tess["84"][1]) / 2, 0.131, 0.134)
check("growth 2019 to autumn 2024 (%)", 100 * ((tess["83"][1] + tess["84"][1]) / 2 / tess["16"][1] - 1), 8, 12, 1)
check("sharper shape: quarter wave to half wave, 2019", tess["16"][2], 0.18, 0.20, 3)
check("the same, October 2024", tess["84"][2], 0.205, 0.22, 3)
ctl = {}
for x in table("control_stars.csv"):
    ctl.setdefault(x["tic"], []).append((int(x["sector"]), float(x["full_swing_mag"])))
rise = [100 * (max(v)[1] / dict(v)[16] - 1) for v in ctl.values()]
check("four other binaries, smallest rise 2019 to 2024 (%)", min(rise), 0, 4, 1)
check("four other binaries, largest rise (%)", max(rise), 0, 4, 1)

print("Gaia, 2014-2020: the shape seen by TESS in October 2024, scaled")
c84 = tess["84"][4]
shape = lambda t, d: sum(a * b for a, b in zip(waves(t - d, 8)[1:], c84[1:])) / tess["84"][1]
r = [x for x in table("gaia.csv") if 6.3 < float(x["g_mag"]) < 6.7]
t = [float(x["time"]) for x in r]
y = [float(x["g_mag"]) for x in r]


def gaia(k, d):
    k = list(k)
    for _ in range(4):
        c = solve([[1.0, shape(t[i], d)] for i in k], [y[i] for i in k], [1.0] * len(k))
        z = [abs(y[i] - c[0] - c[1] * shape(t[i], d)) for i in k]
        s = 1.4826 * median(z)
        k = [i for i, v in zip(k, z) if v < 4 * s]
    return c, k, s


g = []
for lo, hi in ((2014, 2017.4), (2017.4, 2021)):
    k = [i for i in range(len(t)) if lo <= year(t[i]) < hi]
    d = min((x / 1440 for x in range(-20, 21, 2)), key=lambda q: gaia(k, q)[2])
    c, k, s = gaia(k, d)
    v = [[k[i] for i in q] for q in groups([t[i] for i in k])]
    b = []
    for _ in range(300):
        q = [i for _ in v for i in random.choice(v)]
        b.append(solve([[1.0, shape(t[i], d)] for i in q], [y[i] for i in q], [1.0] * len(q))[1])
    mid = sum(year(t[i]) for i in k) / len(k)
    g.append((mid, c[1], spread(b)))
    print(f"       {mid:.1f}: {c[1]:.4f} +- {spread(b):.4f} ({len(k)} measurements)")
    sizes.append(["Gaia", year(t[k[0]]), year(t[k[-1]]), mid, c[1], 0.002, "this work"])
check("2014 to 2017", g[0][1], 0.106, 0.112)
check("2017 to 2020", g[1][1], 0.114, 0.120)
check("growth inside Gaia, in standard errors", (g[1][1] - g[0][1]) / math.hypot(g[0][2], g[1][2]), 2, 6, 1)
for lo, hi in ((2014, 2015.3), (2015.3, 2016.6), (2016.6, 2018), (2018, 2019.3), (2019.3, 2021)):
    k = [i for i in range(len(t)) if lo <= year(t[i]) < hi]
    c, k, _ = gaia(k, 0.0)
    e = solve([waves(t[i], 2) for i in k], [y[i] for i in k], [1.0] * len(k))
    tm, oc = early(sum(t[i] for i in k) / len(k), e[3], e[4])
    times.append(["Gaia", tm, oc, 3.0])

now = (tess["83"][1] + tess["84"][1]) / 2
print("Then and now")
check("swing 2024 over swing 1991", now / sizes[0][4], 2.9, 3.4, 2)
check("extra light needed to hide today's swing in 1991 (times the pair)", now / sizes[0][4] - 1, 1.9, 2.4, 2)
check("the star would have been brighter by (mag)", 2.5 * math.log10(now / sizes[0][4]), 1.1, 1.4, 2)
check("average brightness, Gaia G minus Hipparcos Hp (mag)", sum(y) / len(y) - hc[0], 0.0, 0.1, 3)

print("Tilt: swing = K sin^2(tilt), tilt growing steadily")
d = [(s[3], s[4], max(s[5], 0.0018)) for s in sizes]
best = None
grid = []
for i in range(300, 40 * 20):
    i0 = i / 20
    for j in range(30, 200):
        rate = j / 100
        z = [math.sin(math.radians(i0 + rate * (a - 1991.2))) ** 2 for a, _, _ in d]
        k = sum(q * v / e ** 2 for q, (_, v, e) in zip(z, d)) / sum(q * q / e ** 2 for q, (_, _, e) in zip(z, d))
        x = sum(((k * q - v) / e) ** 2 for q, (_, v, e) in zip(z, d))
        grid.append((x, i0, rate, k))
best = min(grid)
ok = [q for q in grid if q[0] < best[0] + 1]
check("tilt in 1991 (degrees)", best[1], 23, 29, 1)
check("degrees a year", best[2], 0.65, 1.0, 2)
check("tilt in 2024.8", best[1] + best[2] * 33.6, 48, 60, 1)
check("chi-square for %d swings and 3 free numbers" % len(d), best[0], 0, 16, 1)
print(f"       allowed: {min(q[2] for q in ok):.2f} to {max(q[2] for q in ok):.2f} degrees a year")
near = min((q for q in grid if abs(q[1] + q[2] * 26.2 - 57) < 0.05))
check("degrees a year if the tilt was 57 in 2017 (Gaia DR4)", near[2], 0.95, 1.2, 2)
check("then in 1991", near[1], 27, 31, 1)
check("and in 2024.8", near[1] + near[2] * 33.6, 62, 68, 1)
print(f"       70 degrees reached in {1991.2 + (70 - near[1]) / near[2]:.0f} or {1991.2 + (70 - best[1]) / best[2]:.0f}")

print("Clock")
times.sort(key=lambda q: q[1])
for n, tm, oc, e in times:
    print(f"       {year(tm):.1f} {n}: {oc:+.0f} min (+- {e:.0f})")
h = [q for q in times if q[0] == "Hipparcos"]
check("1990 against the clock of 2014-2024 (minutes)", h[0][2], -200, -155, 0)
check("late 1992", h[-1][2], -150, -115, 0)
check("largest offset since 2001 (minutes)", max(abs(q[2]) for q in times if year(q[1]) > 2001), 0, 25, 0)

with open(HERE / "wave_height.csv", "w", newline="") as f:
    o = csv.writer(f, lineterminator="\n")
    o.writerow(["telescope", "first_year", "last_year", "middle", "swing_mag", "error_mag", "source"])
    for s in sorted(sizes, key=lambda q: q[3]):
        o.writerow([s[0], f"{s[1]:.1f}", f"{s[2]:.1f}", f"{s[3]:.2f}", f"{s[4]:.4f}", s[5], s[6]])
with open(HERE / "minimum_times.csv", "w", newline="") as f:
    o = csv.writer(f, lineterminator="\n")
    o.writerow(["telescope", "year", "time", "minutes_late", "error_minutes"])
    for n, tm, oc, e in times:
        o.writerow([n, f"{year(tm):.2f}", f"{tm:.4f}", f"{oc:.1f}", f"{e:.0f}"])
with open(HERE / "tilt_model.csv", "w", newline="") as f:
    o = csv.writer(f, lineterminator="\n")
    o.writerow(["year", "tilt_best_fit", "swing_best_fit", "tilt_with_gaia", "swing_with_gaia"])
    for yr in range(1988, 2041, 2):
        a, b = best[1] + best[2] * (yr - 1991.2), near[1] + near[2] * (yr - 1991.2)
        o.writerow([yr, f"{a:.1f}", f"{best[3] * math.sin(math.radians(a)) ** 2:.4f}", f"{b:.1f}", f"{near[3] * math.sin(math.radians(b)) ** 2:.4f}"])
print("ALL OK" if not bad else f"{bad} FAILED")
raise SystemExit(bool(bad))
