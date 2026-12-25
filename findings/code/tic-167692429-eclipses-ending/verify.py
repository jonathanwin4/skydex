"""Recomputes the numbers quoted in the entry on TIC 167692429 from the tables in this folder. Standard library only, a few seconds."""
import csv, os
from statistics import mean, stdev
D = os.path.dirname(os.path.abspath(__file__))
def rd(n): return list(csv.DictReader(open(os.path.join(D, n))))
def f(s): return float(s) if s not in ("", None) else None
def yr(m): return 2000 + (m - 51544.5) / 365.25
bad = 0
def check(text, value, low, high):
    global bad
    ok = low <= value <= high
    bad += not ok
    print(("ok   " if ok else "FAIL ") + f"{text}: {value:.4f}  (expected {low} to {high})")

E, L, A = rd("tess_eclipses.csv"), rd("tess_light_curve.csv"), rd("atlas_images.csv")
print(f"TESS: {len(E)} eclipses, {sum(e['eclipse'] == 'main' for e in E)} main and {sum(e['eclipse'] == 'second' for e in E)} second")
check("number of eclipses", len(E), 158, 158)

print("\n1. Depths per season (SPOC light curves; QLP in brackets)")
seasons = [("Aug 2018 to Apr 2019", 2018.5, 2019.33), ("May to Jul 2019", 2019.36, 2019.6), ("Jul 2020 to Jun 2021", 2020.4, 2021.5), ("Jan to Aug 2023", 2023, 2023.7), ("Dec 2024 to Apr 2025", 2024.95, 2025.3), ("Jun and Jul 2025", 2025.4, 2025.6), ("29 Aug 2025", 2025.62, 2025.7), ("Sep to Nov 2025", 2025.7, 2025.87), ("Nov and Dec 2025", 2025.87, 2026.0)]
R = {}
for name, a, b in seasons:
    for w in ("main", "second"):
        v = [f(e["depth_mag"]) for e in E if e["eclipse"] == w and a < float(e["year"]) < b and e["depth_mag"]]
        q = [f(e["depth_qlp_mag"]) for e in E if e["eclipse"] == w and a < float(e["year"]) < b and e["depth_qlp_mag"]]
        if v:
            R[name, w] = v
            print(f"   {name:21s} {w:6s} n {len(v):2d}  first {v[0]:.4f}  last {v[-1]:.4f}  range {min(v):.4f} to {max(v):.4f}" + (f"  [{min(q):.4f} to {max(q):.4f}]" if q else ""))
check("main, 2018/19, lowest", min(R["Aug 2018 to Apr 2019", "main"]), .225, .235)
check("main, 2018/19, highest", max(R["Aug 2018 to Apr 2019", "main"]), .255, .265)
check("main, mid 2019, lowest", min(R["May to Jul 2019", "main"]), .340, .350)
check("main, mid 2019, highest", max(R["May to Jul 2019", "main"]), .365, .375)
check("main, 2020/21, highest", max(R["Jul 2020 to Jun 2021", "main"]), .525, .535)
check("main, 2020/21, lowest", min(R["Jul 2020 to Jun 2021", "main"]), .505, .515)
check("main, 2023, first", R["Jan to Aug 2023", "main"][0], .300, .310)
check("main, 2023, last", R["Jan to Aug 2023", "main"][-1], .265, .275)
check("main, Dec 2024", R["Dec 2024 to Apr 2025", "main"][0], .085, .090)
check("main, 7 Apr 2025", R["Dec 2024 to Apr 2025", "main"][-1], .075, .080)
check("main, 29 Aug 2025", R["29 Aug 2025", "main"][0], .043, .045)
check("main, 19 Sep 2025", R["Sep to Nov 2025", "main"][0], .0325, .0335)
check("main, 30 Dec 2025", R["Nov and Dec 2025", "main"][-1], .0225, .0245)
last = [e for e in E if e["eclipse"] == "main"][-1]
check("QLP value of that eclipse", f(last["depth_qlp_mag"]), .0200, .0215)
for n, lo, hi in (("Aug 2018 to Apr 2019", .11, .16), ("May to Jul 2019", .25, .265), ("Jul 2020 to Jun 2021", .435, .47), ("Jan to Aug 2023", .16, .20)):
    v = R[n, "second"]
    check(f"second, {n}, lowest", min(v), lo, hi); check(f"second, {n}, highest", max(v), lo, hi)

print("\n2. The same depths straight from the light curve (mean within 0.35 h of the middle)")
G = {}
for r in L:
    G.setdefault((r["eclipse"], r["mjd_mid"]), []).append((float(r["hours_from_mid"]), float(r["fainter_mag"])))
dif = []
for e in E:
    p = G.get((e["eclipse"], str(float(e["mjd_bary"]))))
    if not p or not e["depth_mag"]: continue
    m = [y for x, y in p if abs(x) < .35]
    if len(m) >= 2: dif.append((mean(m) / f(e["depth_mag"]) - 1, e["eclipse"], e["mjd_bary"]))
check(f"mean ratio light curve / fit minus 1, {len(dif)} eclipses", mean(d[0] for d in dif), -.03, .03)
check("largest difference", max(abs(d[0]) for d in dif), 0, .06)

print("\n3. The second eclipse fades out in TESS (mean of the 2.4 h around its place, mag)")
Z = rd("tess_second_eclipse_2025.csv")
for s, lo, hi in ((("87",), .0009, .0013), (("88",), .0005, .0009), (("89",), .0004, .0006), (("90",), -.0002, .0004), (("93", "94", "95"), -.0004, .0004), (("96", "97"), -.0004, .0004), (("98",), -.0006, .0002)):
    v = [float(r["fainter_mag"]) for r in Z if r["photometry"] == "SPOC" and r["sector"] in s]
    e = [float(r["empty_places_95pct_mag"]) for r in Z if r["photometry"] == "SPOC" and r["sector"] in s]
    check(f"sector {'+'.join(s)}, n {len(v)}, 95% of empty places below {max(e):.4f}", mean(v), lo, hi)

print("\n4. ATLAS")
clock = {r["eclipse"]: r for r in rd("atlas_clock.csv")}
H = {}
for g in clock:
    q = [r for r in A if r["eclipse"] == g]; i = [r for r in q if r["in_eclipse"] == "1"]; o = [r for r in q if r["in_eclipse"] == "0"]
    v = [f(r["fainter_mag"]) for r in i if r["fainter_mag"]]; u = [f(r["fainter_mag"]) for r in o if r["fainter_mag"]]
    nights = {}
    for r in o:
        if r["fainter_mag"]: nights.setdefault(round(float(r["mjd_bary"])), []).append(f(r["fainter_mag"]))
    N = [mean(x) for x in nights.values()]
    nb = [mean([f(r[k]) for r in i if r[k]]) if any(r[k] for r in i) else None for k in ("neighbour_G10.57_mag", "neighbour_G11.24_mag")]
    H[g] = dict(v=v, u=u, N=N, nb=nb, m=mean(v), se=stdev(v) / len(v) ** .5)
    h = [float(r["hours_from_mid"]) for r in i]
    print(f"   {g:14s} MJD {float(i[0]['mjd_bary']):.2f} ({yr(float(i[0]['mjd_bary'])):.2f}), {min(h):+.1f} to {max(h):+.1f} h: {mean(v):.4f} +- {H[g]['se']:.4f}, images {[round(x, 3) for x in v]}, steady nights {[round(x, 4) for x in N]}, neighbours {[None if x is None else round(x, 4) for x in nb]}")
check("second, 17 Jan 2022", H["59597_second"]["m"], .375, .385)
check("second, 28 Jan 2022", H["59607_second"]["m"], .365, .375)
check("second, 21 Aug 2022, deepest image", max(H["59812_second"]["v"]), .32, .33)
check("main, 17 Jan 2023, deepest image", max(H["59962_main"]["v"]), .29, .30)
check("second, 11 Feb 2023", H["59987_second"]["m"], .19, .196)
check("main, 12 Feb 2024, deepest image", max(H["60352_main"]["v"]), .105, .115)
check("second, 20 Dec 2024", H["60664_second"]["m"], -.005, .005)
check("second, 2 Mar 2025", H["60736_second"]["m"], -.005, .005)
a, b = H["61060_main_A"], H["61060_main_B"]
check("main, 20 Jan 2026, first pointing", a["m"], .025, .033)
check("   its faintest steady image of 28", max(a["u"]), 0, .010)
check("   its faintest image in eclipse is still fainter than that: smallest dimming", min(a["v"]), .015, .05)
check("   its steady nights, largest", max(abs(x) for x in a["N"]), 0, .004)
check("   overexposed neighbours, largest", max(abs(x) for x in a["nb"]), 0, .006)
check("main, 20 Jan 2026, second pointing", b["m"], .020, .030)
check("   its steady nights, largest", max(abs(x) for x in b["N"]), 0, .021)
q = [(r["image"][:8], int(r["pixels_to_detector_edge"].split()[0]), f(r["fainter_mag"]), r["in_eclipse"] == "1") for r in rd("atlas_steady_nights_2026.csv")]
c = [r for r in q if r[1] >= 200 and not r[3]]
n = [mean(x[2] for x in c if x[0] == k) for k in sorted({x[0] for x in c})]
print(f"   steady images of 2026 chosen by date only: {sum(not r[3] for r in q)}, away from the detector's edge {len(c)}")
check("   their nights", len(n), 28, 28)
check("   images away from the edge", len(c), 103, 103)
check("   the faintest of them", max(r[2] for r in c), 0, .0199)
check("   nightly means, scatter", stdev(n), .002, .004)
check("   nightly means, faintest", max(n), 0, .004)
check("   20 Jan 2026 in the same photometry, first pointing", mean(r[2] for r in q if r[3] and r[1] >= 200), .027, .032)
check("   20 Jan 2026 in the same photometry, second pointing", mean(r[2] for r in q if r[3] and r[1] < 200), .019, .025)
s = [(f(r["fainter_mag"]), f(r["tess_same_minute_mag"])) for r in A if r["tess_same_minute_mag"]]
print("   11 Feb 2023, ATLAS and TESS at the same minutes:", s)
check("   mean difference ATLAS minus TESS", mean(x - y for x, y in s), -.005, .005)
check("   largest difference", max(abs(x - y) for x, y in s), 0, .011)

print("\n5. Against the forecast (tops of the eclipses drawn in Figure 11, joined by straight lines)")
F = [(float(r["year"]), float(r["depth_mag"])) for r in rd("forecast_2020.csv")]
T = [(float(r["year"]), float(r["depth_mag"])) for r in rd("forecast_2020.csv") if r["top"] == "1"]
def env(t):
    for (p, x), (q, y) in zip(T, T[1:]):
        if p <= t <= q: return x + (y - x) * (t - p) / (q - p)
def when(d, t):
    c = [p + (d - x) / (y - x) * (q - p) for (p, x), (q, y) in zip(T, T[1:]) if x > y and y <= d <= x]
    return min(c, key=lambda z: abs(z - t)) if c else None
late = []
for e in E:
    t = float(e["year"])
    if e["eclipse"] == "main" and e["depth_mag"] and t > 2020:
        d = f(e["depth_mag"]); w = when(d, t); late.append((t, d, env(t), d / env(t), None if w is None else (w - t) * 12))
for a1, b1, n in ((2020, 2022, "2020/21"), (2023, 2024, "2023"), (2024.9, 2025.3, "Dec 2024 to Apr 2025"), (2025.4, 2025.6, "Jun and Jul 2025"), (2025.6, 2025.87, "Aug to Nov 2025"), (2025.87, 2026.01, "Nov and Dec 2025")):
    q = [x for x in late if a1 < x[0] < b1]
    print(f"   {n:21s} measured {q[0][1]:.3f} to {q[-1][1]:.3f}, forecast {q[0][2]:.3f} to {q[-1][2]:.3f}, ratio {min(x[3] for x in q):.2f} to {max(x[3] for x in q):.2f}" + ("" if n == "2020/21" else f", forecast reaches the measured depth {min(x[4] for x in q):+.1f} to {max(x[4] for x in q):+.1f} months from the date"))
q = [x for x in late if 2023 < x[0]]
check("falling part: largest distance in time (months)", max(abs(x[4]) for x in q), 0, 4.6)
check("Dec 2024 to Apr 2025: smallest ratio", min(x[3] for x in late if 2024.9 < x[0] < 2025.3), .95, 1.05)
check("Dec 2024 to Apr 2025: largest ratio", max(x[3] for x in late if 2024.9 < x[0] < 2025.3), .95, 1.06)
check("2020/21 and 2023: smallest ratio", min(x[3] for x in late if x[0] < 2024), .85, .90)
check("2020/21 and 2023: largest ratio", max(x[3] for x in late if x[0] < 2024), 1.10, 1.15)
check("July 2025: ratio at its largest", max(x[3] for x in late if 2025.4 < x[0] < 2025.6), 1.3, 1.45)
check("forecast for 20 Jan 2026", env(yr(61060.2)), .023, .026)
check("highest point of the forecast", max(y for _, y in T), .585, .60)
check("last eclipse drawn (year)", max(x for x, _ in F), 2026.5, 2026.56)
check("second eclipse as drawn, April 2023", max(y for x, y in F if 2023.25 < x < 2023.35 and y < .22), .175, .185)
check("   TESS at that time", mean(f(e["depth_mag"]) for e in E if e["eclipse"] == "second" and 2023.25 < float(e["year"]) < 2023.35 and e["depth_mag"]), .172, .182)
check("second eclipse as drawn, November and December 2024", max(y for x, y in F if 2024.83 < x < 2024.98 and y < .02), 0, .0099)

print("\n6. Clock and Gaia DR4")
m = [float(e["mjd_bary"]) for e in E if e["eclipse"] == "main" and float(e["mjd_bary"]) > 60600]
check("period 26 Dec 2024 to 30 Dec 2025 (d)", (m[-1] - m[0]) / round((m[-1] - m[0]) / 10.262), 10.2615, 10.2625)
g = {(r["solution"], r["quantity"]): (f(r["value"]), f(r["error"])) for r in rd("gaia_dr4_values.csv") if r["solution"]}
check("orbit of the third star in Gaia DR4 (d)", g["Orbital", "period"][0], 328.9, 329.2)
check("   its error", g["Orbital", "period"][1], 1.0, 1.1)
check("   its eccentricity (0.56 in the paper of 2020)", g["Orbital", "eccentricity"][0], .58, .60)
print("\nALL FINE" if not bad else f"\n{bad} CHECKS FAILED")
raise SystemExit(bool(bad))
