#!/usr/bin/env python3
"""Recomputes the quoted numbers for WR 124-2, WR 123-3 and WR 48-8 from the tables in this folder.
Standard library only; takes about half a minute. Exit code 0 when every check passes."""
import csv, math, os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
T0 = 58500.0
P = {"WR 124-2": 1.200239, "WR 123-3": 4.096257, "WR 48-8": 1.644394}
bad = []


def table(name):
    with open(os.path.join(HERE, name), newline="") as f:
        return list(csv.DictReader(f))


def check(text, value, target, tol):
    ok = abs(value - target) <= tol
    print(f"{'ok  ' if ok else 'FAIL'} {text}: {value:.5g} (quoted {target}, allowed {tol})")
    if not ok:
        bad.append(text)


def solve(A, b):
    n = len(b)
    M = [row[:] + [v] for row, v in zip(A, b)]
    for i in range(n):
        p = max(range(i, n), key=lambda r: abs(M[r][i]))
        M[i], M[p] = M[p], M[i]
        for r in range(n):
            if r != i:
                k = M[r][i] / M[i][i]
                M[r] = [x - k * y for x, y in zip(M[r], M[i])]
    return [M[i][n] / M[i][i] for i in range(n)]


def design(t, freqs):
    row = [1.0]
    for f in freqs:
        x = 2 * math.pi * f * (t - T0)
        row += [math.cos(x), math.sin(x)]
    return row


def fit(d, freqs):
    """Weighted least squares; returns coefficients, their errors and the residuals."""
    X = [design(t, freqs) for t, y, w in d]
    n = len(X[0])
    A = [[sum(w * x[i] * x[j] for x, (t, y, w) in zip(X, d)) for j in range(n)] for i in range(n)]
    c = solve(A, [sum(w * x[i] * y for x, (t, y, w) in zip(X, d)) for i in range(n)])
    r = [y - sum(a * b for a, b in zip(x, c)) for x, (t, y, w) in zip(X, d)]
    s2 = sum(w * v * v for v, (t, y, w) in zip(r, d)) / (len(d) - n)
    e = [math.sqrt(s2 * solve(A, [1.0 if k == i else 0.0 for k in range(n)])[i]) for i in range(n)]
    return c, e, r


def scan(d, f0, f1, over=4):
    """Share of the variance removed by one sine wave, for every frequency from f0 to f1."""
    sw = sum(w for t, y, w in d)
    m = sum(w * y for t, y, w in d) / sw
    yy = sum(w * (y - m) ** 2 for t, y, w in d)
    span = max(t for t, y, w in d) - min(t for t, y, w in d)
    step, out, f = 1 / (over * span), [], f0
    D = [(2 * math.pi * (t - T0), w * (y - m), w) for t, y, w in d]
    cos, sin = math.cos, math.sin
    while f < f1:
        C = S = YC = YS = CC = CS = 0.0
        for x, wy, w in D:
            c, s = cos(f * x), sin(f * x)
            C += w * c; S += w * s; YC += wy * c; YS += wy * s; CC += w * c * c; CS += w * c * s
        SS = sw - CC
        CC -= C * C / sw; SS -= S * S / sw; CS -= C * S / sw
        out.append(((YC * YC * SS + YS * YS * CC - 2 * YC * YS * CS) / (CC * SS - CS * CS) / yy, f))
        f += step
    return out


data = {}
for r in table("light_curves.csv"):
    data.setdefault((r["star"], r["data"]), []).append((float(r["mjd_tdb"]), float(r["flux"]), 1 / (float(r["flux_error"]) ** 2 + 0.02 ** 2), r["set"]))
series = {k: [x[:3] for x in v] for k, v in data.items()}

print("1. Blind searches")
for star in P:
    top = max(scan(series[star, "Gaia G"], 0.05, 3))
    check(f"{star}, Gaia alone, best period (d)", 1 / top[1], P[star], 0.0015)
top = max(scan(series["WR 124-2", "ZTF i"], 0.05, 6, 8))
check("WR 124-2, ZTF alone, best period (d)", 1 / top[1], 1.2002, 0.003)
one = [x[:3] for x in data["WR 123-3", "ZTF r"] if x[3] == "1"]
top = max(scan(one, 0.15, 0.9))
check("WR 123-3, ZTF alone, best period from 1.1 to 6.7 d (d)", 1 / top[1], 4.096, 0.002)
top = max(scan(series["WR 48-8", "ASAS-SN V"], 0.15, 1.5))
check("WR 48-8, ASAS-SN V alone, best period from 0.7 to 6.7 d (d)", 1 / top[1], 1.6444, 0.001)
for r in table("tess_sectors.csv"):
    check(f"WR 48-8, TESS sector {r['sector']} alone, best period (d)", float(r["best_period_d"]), 1.644, 0.007)

print("2. Strength and timing of the main wave")
quoted = {("WR 124-2", "Gaia G"): 16.1, ("WR 124-2", "ZTF i"): 15.2, ("WR 123-3", "Gaia G"): 12.5, ("WR 123-3", "ZTF r"): 14.5,
          ("WR 48-8", "Gaia G"): 14.0, ("WR 48-8", "ASAS-SN V"): 3.6, ("WR 48-8", "ASAS-SN g"): 3.2, ("WR 48-8", "TESS"): 1.34,
          ("WR 124-2", "Gaia RP"): 14.7, ("WR 123-3", "Gaia RP"): 13.0, ("WR 48-8", "Gaia BP"): 13.4, ("WR 48-8", "Gaia RP"): 14.0}
phase = {}
for (star, name), q in quoted.items():
    c, e, _ = fit(series[star, name], [1 / P[star]])
    check(f"{star}, {name}, half amplitude (% of mean light)", 100 * math.hypot(c[1], c[2]), q, 0.6 if q > 5 else 0.15)
    phase[star, name] = (math.atan2(c[2], c[1]) / 2 / math.pi) % 1
for star, name in quoted:
    d = (phase[star, name] - phase[star, "Gaia G"] + 0.5) % 1 - 0.5
    check(f"{star}, {name}, shift against Gaia (cycles of the main wave)", d, 0.0, 0.03)

print("3. Twice the period")
for star in P:
    f = 1 / P[star]
    d = series[star, "Gaia G"]
    _, _, res = fit(d, [f, 2 * f, 3 * f])
    pg = scan([(t, r, w) for (t, y, w), r in zip(d, res)], 0.05, 1.6)
    check(f"{star}, Gaia, strongest period left after removing the main wave (d)", 1 / max(pg)[1], 2 * P[star], 0.012)
    nxt = max(x for x in pg if abs(x[1] - f / 2) > 0.002)
    check(f"{star}, Gaia, next strongest ({1 / nxt[1]:.3f} d), strength relative to it", nxt[0] / max(pg)[0], {"WR 124-2": 0.89, "WR 123-3": 0.64, "WR 48-8": 0.40}[star], 0.06)
for star, name, q, tol in (("WR 124-2", "Gaia G", 2.7, 0.2), ("WR 123-3", "Gaia G", 5.5, 0.2), ("WR 48-8", "Gaia G", 3.4, 0.2),
                           ("WR 124-2", "ZTF i", 2.1, 0.3), ("WR 123-3", "ZTF r", 4.0, 0.4), ("WR 48-8", "TESS", 0.21, 0.03)):
    f = 1 / P[star]
    c, e, _ = fit(series[star, name], [f, 2 * f, f / 2, 1.5 * f])
    a = math.hypot(c[5], c[6])
    check(f"{star}, {name}, half amplitude at twice the period (% of mean light)", 100 * a, q, tol)
    print(f"       {a / ((e[5] + e[6]) / 2):.1f} standard errors; time of maximum {(math.atan2(c[6], c[5]) / 2 / math.pi) % 1:.3f} of the double cycle")
for star, q, deep, shallow in (("WR 124-2", 35, 22, 14), ("WR 123-3", 35, 23, 13), ("WR 48-8", 32, 18, 12.5)):
    g = 1 / (2 * P[star])
    d = series[star, "Gaia G"]
    c, _, _ = fit(d, [g, 2 * g, 3 * g, 4 * g])
    m = sum(w * y for t, y, w in d) / sum(w for t, y, w in d)
    v = [sum(a * b for a, b in zip(design(T0 + 2 * P[star] * i / 1000, [g, 2 * g, 3 * g, 4 * g]), c)) - m for i in range(1000)]
    lows = sorted(v[i] for i in range(1000) if v[i] < v[i - 1] and v[i] <= v[(i + 1) % 1000])
    check(f"{star}, Gaia, full range (% of mean light)", 100 * (max(v) - min(v)), q, 1)
    check(f"{star}, Gaia, deep dip (% below the mean)", -100 * lows[0], deep, 0.6)
    check(f"{star}, Gaia, shallow dip (% below the mean)", -100 * lows[1], shallow, 0.6)

for name, d, q in (("Gaia G", series["WR 123-3", "Gaia G"], 4.0965), ("ZTF r", one, 4.0964)):
    best = None
    for i in range(-30, 31):
        g = 1 / (2 * P["WR 123-3"]) + i * 1e-6
        r = fit(d, [g, 2 * g, 3 * g, 4 * g])[2]
        chi = sum(w * v * v for v, (t, y, w) in zip(r, d))
        best = min(best or (chi, g), (chi, g))
    check(f"WR 123-3, {name} alone, period from the full shape of the double cycle (d)", 0.5 / best[1], q, 0.0002)

print("4. Which star varies in the crowded field of WR 48-8")
nb = table("neighbours_wr48-8.csv")
others = [r for r in nb if not r["source_id"] == "5862502338987197312"]
check("stars tested besides WR 48-8", len(others), 54, 0)
strong = [r for r in others if float(r["share_of_random_periods_as_high"]) < 0.005]
check("of these, stars that show the 1.644 d wave", len(strong), 0, 0)
near = [r for r in nb if r["source_id"] == "5862502338987201408"][0]
check("WR 48-9, half amplitude at 1.644 d (%)", float(near["half_amplitude_at_1.644_d_pct"]), 0.28, 0.01)
E9 = table("tess_sectors.csv")
for k, q in (("signal_east_of_star_arcsec", -2.3), ("signal_north_of_star_arcsec", -2.3)):
    v = [float(r[k]) for r in E9]
    check("TESS, mean " + k.replace("_", " "), sum(v) / len(v), q, 0.1)

print("\nALL CHECKS PASS" if not bad else "\nFAILED: " + "; ".join(bad))
sys.exit(bool(bad))
