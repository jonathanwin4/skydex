#!/usr/bin/env python3
"""Recomputes the numbers quoted for V377 Andromedae from the tables in this folder (standard library only, about 20 seconds)."""
import csv, math, os, statistics as st
HERE = os.path.dirname(os.path.abspath(__file__))
P, T0 = 4.0634699, 18790.94043          # clock of the main eclipse, 2019 to 2024 (BJD - 2440000)
bad = []


def rows(name):
    with open(os.path.join(HERE, name)) as f:
        return list(csv.DictReader(f))


def check(text, value, want, tol):
    ok = abs(value - want) <= tol
    print(f"{'ok  ' if ok else 'FAIL'} {text}: {value:.4f} (quoted {want} +- {tol})")
    if not ok:
        bad.append(text)


def place(t):
    return ((t - T0) / P) % 1


def away(q, c):
    """distance in days between place q and place c"""
    return ((q - c + 0.5) % 1 - 0.5) * P


def dip(x, half, k=1.5):
    """round-bottomed eclipse of depth 1 and half width `half` (days); k = 2 suits the grazing second eclipse of 1991"""
    u = abs(x) / half
    return (1 - u ** k) ** 1.5 if u < 1 else 0.0


def fit(xs, ys, ws):
    """weighted straight fit y = a*x + b; returns a, error of a, b, chi2"""
    s = sum(ws); mx = sum(w * x for w, x in zip(ws, xs)) / s; my = sum(w * y for w, y in zip(ws, ys)) / s
    sxx = sum(w * (x - mx) ** 2 for w, x in zip(ws, xs))
    if sxx < 1e-9:
        return 0.0, 9.0, my, sum(w * (y - my) ** 2 for w, y in zip(ws, ys))
    a = sum(w * (x - mx) * (y - my) for w, x, y in zip(ws, xs, ys)) / sxx; b = my - a * mx
    return a, 1 / math.sqrt(sxx), b, sum(w * (y - a * x - b) ** 2 for w, x, y in zip(ws, xs, ys))


def robust(xs, ys, es):
    w0 = [1 / e ** 2 for e in es]; w = w0[:]
    for _ in range(8):
        a, ea, b, _c = fit(xs, ys, w)
        w = [v / (1 + ((y - a * x - b) / (2.5 * e)) ** 2) for v, x, y, e in zip(w0, xs, ys, es)]
    return a, ea


# 1. TESS: both eclipses at both dates, against a straight line through the light on either side
tess = [(int(r["sector"]), float(r["bjd_minus_2440000"]), float(r["relative_mag"])) for r in rows("tess.csv")]
want = {18: (0.246, 0.020, 0.6644), 85: (0.249, 0.014, 0.6477)}
centre = {}
for sec, (dm, ds, ps) in want.items():
    d = [(t, m) for s, t, m in tess if s == sec]
    for name, c, depth in (("main", 0.0, dm), ("second", ps, ds)):
        best = None; level = []
        for shift in [k * 0.002 for k in range(-20, 21)]:       # find the middle: the two sides must mirror
            lo = [m for t, m in d if -0.075 < away(place(t), c) - shift < -0.03]; hi = [m for t, m in d if 0.03 < away(place(t), c) - shift < 0.075]
            v = abs(st.mean(lo) - st.mean(hi))
            if best is None or v < best[0]:
                best = (v, shift)
        c2 = c + best[1] / P; out = [(away(place(t), c2), m) for t, m in d if 0.11 < abs(away(place(t), c2)) < 0.21]
        a, _e, b, _c = fit([x for x, _ in out], [m for _, m in out], [1.0] * len(out))
        mid = st.median(m for t, m in d if abs(away(place(t), c2)) < 0.012); centre[sec, name] = c2
        check(f"TESS sector {sec}, {name} eclipse, depth (mag)", mid - b, depth, 0.0015)
    check(f"TESS sector {sec}, place of the second eclipse", centre[sec, "second"] - centre[sec, "main"], ps, 0.0008)

# 2. Hipparcos: depth and place of the second eclipse, points one by one
hip = [(float(r["bjd_minus_2440000"]), float(r["hp_mag"]), float(r["error_mag"])) for r in rows("hipparcos.csv") if int(r["quality_flag"]) <= 2]
med = st.median(m for _, m, _ in hip); near = [(place(t), m - med, e) for t, m, e in hip if abs(away(place(t), 0.737)) < 0.5]
best = min(((fit([dip(away(q, c), 0.127, 2) for q, _, _ in near], [m for _, m, _ in near], [1 / (e * e + 0.004 ** 2) for _, _, e in near]), c) for c in [0.70 + 0.0005 * k for k in range(160)]), key=lambda z: z[0][3])
(a, ea, _b, chi), c = best
print("Hipparcos points inside the second eclipse:")
inside = [(t, m, e) for t, m, e in hip if abs(away(place(t), c)) < 0.12]
for t, m, e in sorted(inside, key=lambda z: place(z[0])):
    print(f"   {t:.4f}  place {place(t):.4f}  dimming {m - med:+.4f} +- {e:.3f}")
check("Hipparcos, points in the second eclipse", len(inside), 12, 0); check("Hipparcos, separate eclipses", len({round((t - T0) / P - c) for t, _, _ in inside}), 5, 0)
check("Hipparcos, depth (mag)", a, 0.074, 0.003); print(f"     error of the depth {ea:.4f}"); check("Hipparcos, place", c, 0.737, 0.0015)
w = [1 / (e * e + 0.004 ** 2) for _, _, e in hip]
free = fit([dip(away(place(t), c), 0.127, 2) for t, _, _ in hip], [m for _, m, _ in hip], w)[3]
shallow = min(sum(v * (m - 0.014 * dip(away(place(t), q), 0.1) - z) ** 2 for v, (t, m, _) in zip(w, hip)) for q in [0.6 + 0.005 * k for k in range(61)] for z in [med + 0.001 * j for j in range(-3, 10)])
print(f"     chi2 of {len(hip)} points: free eclipse {free:.0f}, today's shallow eclipse at its best place {shallow:.0f}")
if shallow - free < 150:
    bad.append("shallow eclipse excluded")
gap = min(abs(away(place(t), 0.001)) for t, _, _ in hip); check("Hipparcos, nearest point to a main eclipse (d; the eclipse lasts +- 0.1 d)", gap, 0.132, 0.003)

# 3. Hipparcos alone: best period between 1.5 and 6 days (box search)
top = (0, 0); ws = [1 / (e * e + 0.004 ** 2) for _, _, e in hip]; mean = sum(v * m for v, (_, m, _) in zip(ws, hip)) / sum(ws)
f = 1 / 6.0
while f < 1 / 1.5:
    z = sorted(((t * f) % 1, v, v * (m - mean)) for v, (t, m, _) in zip(ws, hip)); z += [(q + 1, v, y) for q, v, y in z]; n = len(hip); j = 0; sw = sy = 0.0
    for i in range(n):
        while j < i + n and z[j][0] <= z[i][0] + 0.05:
            sw += z[j][1]; sy += z[j][2]; j += 1
        if j - i >= 5 and sy > 0 and sy * sy / sw > top[0]:
            top = (sy * sy / sw, 1 / f)
        sw -= z[i][1]; sy -= z[i][2]
    f += 4e-5
check("Hipparcos alone, best period (d)", top[1], 4.0636, 0.002)

# 4. Tycho, the star mapper on the same satellite
val = []
for b in ("bt", "vt"):
    d = [(place(float(r["bjd_minus_2440000"])), float(r[b + "_mag"]), float(r[b + "_error"])) for r in rows("tycho.csv") if r[b + "_mag"] and r[b + "_error"]]; m0 = st.median(m for _, m, _ in d); d = [x for x in d if abs(x[1] - m0) < 0.6]
    val.append(robust([dip(away(q, c), 0.127, 2) for q, _, _ in d], [m - m0 for _, m, _ in d], [math.hypot(e, 0.02) for _, _, e in d]))
check("Tycho, depth (mag)", sum(v / e ** 2 for v, e in val) / sum(1 / e ** 2 for _, e in val), 0.09, 0.03)

# 5. Harvard plates: depth at the places of the turning orbit; days from each eclipse are in the table
pl = [(2000 + (float(r["bjd_minus_2440000"]) - 11545) / 365.25, float(r["relative_mag"]), float(r["scatter_mag"]), float(r["days_from_main_eclipse"]), float(r["days_from_second_eclipse"])) for r in rows("plates.csv")]
for lo, hi, dm, hm, ds, hs in ((1888, 1924, 0.04, 0.129, 0.20, 0.108), (1924, 1938, 0.12, 0.126, 0.11, 0.113), (1938, 1955, 0.14, 0.121, 0.19, 0.118)):
    d = [r for r in pl if lo <= r[0] < hi]
    for name, k, want_, h in (("main", 3, dm, hm), ("second", 4, ds, hs)):
        near = [r for r in d if abs(r[k]) < 0.9]; v, e = robust([dip(r[k], h) for r in near], [r[1] for r in near], [r[2] for r in near])
        check(f"Harvard {lo}-{hi}, {name} eclipse (mag)", v, want_, 0.012); print(f"     formal error {e:.3f}, plates in the eclipse {sum(abs(r[k]) < 0.8 * h for r in near)}")

# 5b. Gaia DR4, blue band: main eclipse in 2017 on the TESS clock; nothing left in 2015 at the place of the 1990s
ga = [(float(r["bjd_minus_2440000"]), float(r["bp_mag"])) for r in rows("gaia.csv")]
check("Gaia BP, middle of the main eclipse in February 2017 (mag)", max(m for t, m in ga if abs(away(place(t), 0.0004)) < 0.01), 0.250, 0.005)
old = [m for t, m in ga if abs(away(place(t), 0.737)) < 0.09]; check("Gaia BP, July 2015, inside the old place of the second eclipse (mag)", st.mean(old), 0.001, 0.003); print(f"     {len(old)} measurements")

# 6. The turning orbit: what TESS alone predicts for 1991, and what comes next
model = rows("turning_model.csv")


def at(col, y):
    a, b = max((r for r in model if float(r["year"]) <= y), key=lambda r: float(r["year"])), min((r for r in model if float(r["year"]) > y), key=lambda r: float(r["year"])); ya, yb = float(a["year"]), float(b["year"])
    return float(a[col]) + (float(b[col]) - float(a[col])) * (y - ya) / (yb - ya)


check("TESS alone, second eclipse in 1991.2: depth", at("tess_only_second_depth", 1991.2), 0.071, 0.002); check("TESS alone, second eclipse in 1991.2: place", at("tess_only_place_second", 1991.2), 0.737, 0.002)
check("model, second eclipse in 2035", at("all_second_depth", 2035), 0.006, 0.001); check("model, second eclipse in 2060", at("all_second_depth", 2060), 0.000, 0.0006); check("model, second eclipse in 2090", at("all_second_depth", 2090), 0.009, 0.001)
par = {r["quantity"]: float(r["all_data"]) for r in rows("fit_parameters.csv")}; rate = par["turning rate (deg per year)"]; check("one full turn (years)", 360 / rate, 450, 10)
ang = par["angle of the long axis on 2019-11-15 (deg)"]; check("axis across the line of sight, eclipses equal (year)", 2019.87 - ang / rate, 1950, 3); check("next time equal (year)", 2019.87 + (180 - ang) / rate, 2173, 5)
r1 = par["size of the star hidden at the main eclipse (in mean distances)"]; r2 = r1 * par["size of the other star relative to it"]; e_ = par["ovalness (eccentricity)"]; far = (1 + e_) * math.cos(math.radians(par["tilt of the orbit (deg)"]))
print(f"     around 2061 the two discs pass at {far:.4f} mean distances; their radii add up to {r1 + r2:.4f}")

# 7. The companion at 0.3 arcsec cannot be the star that is eclipsed (Gaia DR4: G = 7.564 and 9.722)
share = 1 / (1 + 10 ** (0.4 * (9.722 - 7.564))); check("light of the companion (share)", share, 0.12, 0.005); check("light lost in the main eclipse (share)", 1 - 10 ** (-0.4 * 0.246), 0.20, 0.01)
print("ALL CHECKS PASSED" if not bad else "FAILED: " + "; ".join(bad))
raise SystemExit(bool(bad))
