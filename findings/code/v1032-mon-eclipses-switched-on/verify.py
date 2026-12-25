"""Recomputes the numbers of the V1032 Mon entry from the tables in this folder. Python standard library only.
Writes depth_per_era.csv. Times are heliocentric or barycentric, as MJD (JD minus 2400000.5)."""
import csv, math, random
from pathlib import Path

HERE = Path(__file__).resolve().parent
P, T0 = 3.7323517, 53456.7548          # days; middle of a main eclipse
SECOND = 0.6865                        # phase of the second eclipse
SHAPE = {1: (2.75, 1.6), 2: (2.4, 1.6)}  # half length in hours and roundness, for plates, ASAS-3 and Gaia


def table(name):
    with open(HERE / name) as f:
        return list(csv.DictReader(f))


def median(v):
    v = sorted(v); n = len(v)
    return (v[n // 2] if n % 2 else (v[n // 2 - 1] + v[n // 2]) / 2) if n else float("nan")


def spread(v):
    m = median(v); return 1.48 * median([abs(x - m) for x in v])


def hours(t, phase=0.0, period=P):
    p = (t - T0) / period - phase
    return (p - round(p)) * period * 24


def dip(h, half, n):
    return max(1 - (h / half) ** 2, 0) ** n


def fit(m, e, s):
    """Depth (and its formal error) of a dip of fixed shape s; outliers are weighted down."""
    w = [1 / x ** 2 for x in e]; d = b = 0; q = 1
    for _ in range(12):
        S = sum(w); Sx = sum(a * c for a, c in zip(w, s)); Sxx = sum(a * c * c for a, c in zip(w, s))
        Sy = sum(a * c for a, c in zip(w, m)); Sxy = sum(a * c * y for a, c, y in zip(w, s, m)); q = S * Sxx - Sx * Sx
        if q <= 1e-9: return float("nan"), float("nan")
        d = (S * Sxy - Sx * Sy) / q; b = (Sy - d * Sx) / S
        w = [1 / x ** 2 / (1 + ((y - b - d * c) / x / 2.5) ** 2) for x, y, c in zip(e, m, s)]
    return d, math.sqrt(S / q)


OUT, FAIL = [], []


def check(label, value, low, high):
    ok = low <= value <= high; print(f"  {'ok  ' if ok else 'FAIL'} {label}: {value:.3f}")
    if not ok: FAIL.append(label)


# ---------------------------------------------------------------- plates at the predicted times
print("PLATES at the predicted times. Depth in mag; error = scatter at 150 other times of the orbit;")
print("limit = 95% limit from planted eclipses, clock free to be 1.5 hours off either way; a measured value below zero counts as zero")
PL = [(float(r["mjd"]), float(r["year"]), float(r["dimming_mag"]), float(r["error_mag"])) for r in table("plates.csv")]
ERAS = [(1885, 1912), (1912, 1926), (1926, 1934), (1934, 1943), (1943, 1955), (1885, 1926), (1926, 1955), (1885, 1955), (1960, 1973), (1973, 1990)]
random.seed(4); RES = {}
for lo, hi in ERAS:
    x = [r for r in PL if lo <= r[1] < hi]; t = [r[0] for r in x]; c = median([r[2] for r in x]); m = [r[2] - c for r in x]; e = [r[3] for r in x]
    empty = [u for u in (random.random() for _ in range(400)) if min(abs(u), abs(u - 1), abs(u - SECOND)) > .07][:150]
    for k in (1, 2):
        ph = 0 if k == 1 else SECOND; sh = lambda u, dx=0.0: [dip(hours(v, u) - dx, *SHAPE[k]) for v in t]
        s = sh(ph); d, _ = fit(m, e, s); other = [(u, sh(u)) for u in empty]; other = [(u, z) for u, z in other if sum(q > .3 for q in z) >= 1]
        blank = [fit(m, e, z)[0] for _, z in other]; err = spread(blank); top = max([0.0] + [fit(m, e, sh(ph, dx))[0] for dx in (-1.5, -1, -.5, 0, .5, 1, 1.5)]); limit = float("nan")
        for D in [.02 * j for j in range(1, 50)]:
            deeper = [fit([a + D * q for a, q in zip(m, z)], e, z)[0] > top for _, z in other[:60]]
            if sum(deeper) >= .95 * len(deeper): limit = D; break
        near = [v for v, q in zip(t, s) if q > .3]; ecl = len({round((v - T0) / P - ph) for v in near})
        RES[lo, hi, k] = (d, err, limit); OUT.append(["plates", f"{lo}-{hi - 1}", "main" if k == 1 else "second", f"{d:.3f}", f"{err:.3f}", f"{limit:.2f}", len(near), ecl])
        print(f"  {lo}-{hi - 1} {'main  ' if k == 1 else 'second'} {d:+.3f} +- {err:.3f}  limit {limit:.2f}  plates near the middle {len(near)}, eclipses {ecl}, all plates {len(t)}")
check("deepest main eclipse still possible, worst of the five eras before 1955", max(RES[a, b, 1][2] for a, b in ERAS[:5]), 0, .20)
check("same, second eclipse", max(RES[a, b, 2][2] for a, b in ERAS[:5]), 0, .24)

# ---------------------------------------------------------------- plates at any time
print("PLATES at any time of the orbit: change of the fit penalty when one eclipse per orbit is assumed,")
print("best case over all phases and periods within 100 parts per million. More than 15 = excluded")
cap = lambda r: min(6.25 * math.log1p(r * r / 6.25), 13.0)
ANY = {}
for lo, hi in ERAS[:5] + [(1885, 1955)]:
    x = [r for r in PL if lo <= r[1] < hi]; t = [r[0] for r in x]; c = median([r[2] for r in x]); mid = median(t); st = sorted(t); span = st[-len(t) // 100 - 1] - st[len(t) // 100]
    NB = 200; bins = [k for k in range(-7, 8) if dip(k / NB * P * 24, *SHAPE[1]) > .03]; shp = [dip(k / NB * P * 24, *SHAPE[1]) for k in bins]
    n = math.ceil(1e-4 * span / P / .025); freq = [1 / P + j * .025 / span for j in range(-n, n + 1)]; row = {}
    for D in ([.10, .15, .20] if (lo, hi) == (1885, 1955) else [.15, .25, .35, .40, .45, .50, .55, .60, .65]):
        pen = [[cap((r[2] - c - D * s) / r[3]) - cap((r[2] - c) / r[3]) for s in shp] for r in x]; best = 1e9
        for f in freq:
            G = [0.0] * NB
            for v, p in zip(t, pen):
                b = int((((v - mid) * f) % 1) * NB)
                for k, q in zip(bins, p): G[(b - k) % NB] += q
            best = min(best, min(G))
        row[D] = best
    ref = min(0, min(row.values())); ANY[lo, hi] = max([0] + [D for D, v in row.items() if v - ref <= 15]); print(f"  {lo}-{hi - 1}", {f"{D:.2f}": round(v - ref) for D, v in row.items()}, "deepest step allowed", ANY[lo, hi])
check("one steady clock, 1885-1954, deepest step allowed", ANY[1885, 1955], 0, .15)
check("era by era, deepest step allowed in four of the five", sorted(ANY[q] for q in ERAS[:5])[3], 0, .45)
check("1926-1933 alone, deepest step allowed", ANY[1926, 1934], 0, .60)

# ---------------------------------------------------------------- sharp and coarse plates apart
print("SHARP AND COARSE PLATES apart, at the predicted times. Sharp = finer than 400 arcsec per mm.")
print("'seen' = highest value with the clock up to 1.5 hours off; 'today' = where 95% of planted eclipses of today's blue depth (0.30 and 0.26 mag) come out deeper")
SHARP = set("b i mc mf md rl bm rh rb".split()); R2 = random.Random(7); KIND = [r["series"] for r in table("plates.csv")]
for lo, hi in ((1885, 1926), (1926, 1955), (1885, 1955)):
    for kind in ("sharp", "coarse"):
        x = [r for r, q in zip(PL, KIND) if lo <= r[1] < hi and abs(r[2]) < 1.5 and (q in SHARP) == (kind == "sharp")]; t = [r[0] for r in x]; c = median([r[2] for r in x]); m = [r[2] - c for r in x]; e = [r[3] for r in x]
        for k, today in ((1, .30), (2, .26)):
            ph = 0 if k == 1 else SECOND; sh = lambda u, dx=0.0: [dip(hours(v, u) - dx, *SHAPE[k]) for v in t]; s = sh(ph); near = sum(q > .3 for q in s); d = fit(m, e, s)[0]; top = max(fit(m, e, sh(ph, dx))[0] for dx in (-1.5, -1, -.5, 0, .5, 1, 1.5)); deep, blank = [], []
            while len(deep) < 100:
                u = R2.random()
                if min(abs(u), abs(u - 1), abs(u - SECOND)) < .07: continue
                z = sh(u)
                if max(2, .5 * near) <= sum(q > .3 for q in z) <= 1.6 * near + 1: deep.append(fit([a + today * q for a, q in zip(m, z)], e, z)[0]); blank.append(fit(m, e, z)[0])
            deep.sort(); verdict = "excluded" if top < deep[5] else "not decided"
            print(f"  {lo}-{hi - 1} {kind:6s} {'main  ' if k == 1 else 'second'} {d:+.3f} +- {math.hypot(spread(blank), .04):.3f}  seen {top:+.2f}  today {deep[5]:.2f}  {verdict}; plates near the middle {near}, all plates {len(t)}")
            if (lo, kind, k) != (1885, "sharp", 2) or hi == 1955: check(f"{lo}-{hi - 1} {kind}, seen minus today", top - deep[5], -1, 0)

# ---------------------------------------------------------------- no clock at all
print("PLATES without any clock, Harvard 1885-1954")
x = [r for r in PL if r[1] < 1955 and r[3] < .2]; c = median([r[2] for r in x]); m = [r[2] - c for r in x]
dim, bright = sum(v > .35 for v in m), sum(v < -.35 for v in m); random.seed(3); sims = []
for _ in range(200):
    n = 0
    for v in m:
        u = random.random(); y = abs(v) * random.choice((1, -1)) + .45 * dip(((u + .5) % 1 - .5) * P * 24, *SHAPE[1]) + .40 * dip(((u - SECOND + .5) % 1 - .5) * P * 24, *SHAPE[2]); n += y > .35
    sims.append(n)
sims.sort(); print(f"  {len(m)} plates: {dim} dimmer than normal by 0.35 mag, {bright} brighter by as much; two eclipses of 0.45 and 0.40 mag would give {sims[5]} to {sims[-6]} dim ones")
check("dim plates seen, compared with the fewest expected", dim / sims[5], 0, .95)

# ---------------------------------------------------------------- ASAS-3
print("ASAS-3 (V)")
AS = [(float(r["mjd"]), float(r["year"]), float(r["dimming_mag"])) for r in table("asas3.csv")]
sd = spread([r[2] for r in AS if abs(hours(r[0])) > 4 and abs(hours(r[0], SECOND)) > 4])
for lo, hi in ((2000, 2002.6), (2002.6, 2006.6), (2006.6, 2010), (2000, 2010)):
    x = [r for r in AS if lo <= r[1] < hi and abs(r[2]) < 1.5]
    for k in (1, 2):
        s = [dip(hours(r[0], 0 if k == 1 else SECOND), *SHAPE[k]) for r in x]; d, er = fit([r[2] for r in x], [sd] * len(x), s); OUT.append(["ASAS-3", f"{lo}-{hi}", "main" if k == 1 else "second", f"{d:.3f}", f"{er:.3f}", "", sum(q > .3 for q in s), ""])
        RES["A", lo, hi, k] = (d, er); print(f"  {lo}-{hi} {'main  ' if k == 1 else 'second'} {d:.3f} +- {er:.3f}")
for k in (1, 2): print(f"  points within half an hour of the {'main' if k == 1 else 'second'} eclipse:", [(r[1], round(r[2], 2)) for r in AS if abs(hours(r[0], 0 if k == 1 else SECOND)) < .5])

# ---------------------------------------------------------------- Gaia
print("GAIA DR4 epoch photometry (G), points within 2.5 hours of an eclipse: year, hours from the middle, dimming, dimming scaled to the middle")
for r in table("gaia.csv"):
    for k in (1, 2):
        h = hours(float(r["mjd"]), 0 if k == 1 else SECOND)
        if abs(h) < 2.0:
            v = float(r["dimming_mag"]); d = v / dip(h, *SHAPE[k]); print(f"  {'main  ' if k == 1 else 'second'} {r['year']} {h:+.2f} h  {v:.3f}  {d:.3f}")
            if abs(h) < 1.0: OUT.append(["Gaia", r["year"], "main" if k == 1 else "second", f"{d:.3f}", "0.02" if abs(h) > .5 else "0.01", "", 1, 1]); RES["G", r["year"], k] = d
check("second eclipse, May 2015 minus November 2018", RES["G", "2015.41", 2] - RES["G", "2018.9", 2], .05, .09)

# ---------------------------------------------------------------- TESS
print("TESS: depth, wide-aperture depth, length at a tenth of the depth, minutes from the clock")
TE = {}
for r in table("tess.csv"): TE.setdefault((int(r["sector"]), int(r["eclipse"])), []).append((float(r["hours_from_middle"]), float(r["dimming_mag"]), float(r["dimming_wide_aperture_mag"])))


def line(h, y, mid, half, n, keep=None):
    s = [dip(a - mid, half, n) for a in h]; N = len(h); mx, my = sum(s) / N, sum(y) / N; vx = sum((a - mx) ** 2 for a in s); d = sum((a - mx) * (b - my) for a, b in zip(s, y)) / vx
    b0 = my - d * mx; r = [b - b0 - d * a for a, b in zip(s, y)]; return sum(min(v * v, 2.5e-4) for v in r), d, r


for (sec, k), v in sorted(TE.items()):
    v = [r for r in v if abs(r[1]) < 1]; h, y, yw = zip(*v); p, step = [0.0, 2.7, 1.6], [.2, .2, .2]; best = line(h, y, *p)
    while max(step) > .002:
        moved = False
        for j in range(3):
            for sg in (1, -1):
                q = list(p); q[j] += sg * step[j]
                if q[1] < 1.5 or q[2] < .3: continue
                z = line(h, y, *q)
                if z[0] < best[0]: best, p, moved = z, q, True
        if not moved: step = [a / 2 for a in step]
    length = 2 * p[1] * math.sqrt(1 - .1 ** (1 / p[2])); wide = line(h, yw, *p)[1]; TE[sec, k] = (best[1], length); err = max(.03 * best[1], .003)
    OUT.append(["TESS", f"sector {sec}", "main" if k == 1 else "second", f"{best[1]:.3f}", f"{err:.3f}", "", len(h), ""]); print(f"  sector {sec:3d} {'main  ' if k == 1 else 'second'} depth {best[1]:.3f}  wide {wide:.3f}  length {length:.2f} h  {p[0] * 60:+.1f} min  scatter {spread(best[2]):.4f}")
check("TESS main eclipse, 2026 depth over 2018 depth", TE[111, 1][0] / TE[6, 1][0], .57, .63)
check("TESS second eclipse, same", TE[111, 2][0] / TE[6, 2][0], .68, .75)
check("TESS main eclipse, shortening in minutes", (TE[6, 1][1] - TE[111, 1][1]) * 60, 10, 24)
check("TESS second eclipse, shortening in minutes", (TE[6, 2][1] - TE[111, 2][1]) * 60, 6, 18)

# ---------------------------------------------------------------- clock
print("CLOCK: minutes late against period 3.7323517 d")
late = [(1440 / 24 * hours(float(r["mjd"]), 0 if r["eclipse"] == "main" else SECOND), r) for r in table("eclipse_times.csv")]
print("  " + ", ".join(f"{v:+.0f}" for v, _ in late)); check("largest deviation in minutes", max(abs(v) for v, _ in late), 0, 15)

# ---------------------------------------------------------------- tipping model
print("TIPPING MODEL: angle from edge-on for each data set against one steady rate")
tl = table("tilt_per_dataset.csv"); a = [r for r in tl if r["limit_only"] == "no"]; best = (1e9,)
for i in range(200, 460, 2):
    k = i / 1000
    for j in range(20000, 20160): 
        c = j / 10; z = sum((((abs(float(r["year"]) - c) * k) - float(r["degrees_from_edge_on"])) / float(r["error_deg"])) ** 2 for r in a)
        if z < best[0]: best = (z, k, c)
z, k, c = best; print(f"  best: {k:.2f} deg per year, edge-on in {c:.0f}; chi-square {z:.1f} for {len(a)} data sets")
for r in tl: print(f"  {r['dataset']:24s} {r['year']}  measured {r['degrees_from_edge_on']:>5s}{' or more' if r['limit_only'] == 'yes' else ''}  model {abs(float(r['year']) - c) * k:.1f}")
check("tipping rate, degrees per year", k, .28, .40)

with open(HERE / "depth_per_era.csv", "w", newline="") as f:
    w = csv.writer(f); w.writerow("data years eclipse depth_mag error_mag limit95_mag points_near_middle eclipses_covered".split()); w.writerows(OUT)
print("ALL CHECKS PASSED" if not FAIL else f"FAILED: {FAIL}")
raise SystemExit(bool(FAIL))
