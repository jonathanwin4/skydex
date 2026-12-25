#!/usr/bin/env python3
"""Recomputes the numbers of the entry from the tables in this folder. Standard library only, a few seconds."""
import csv, math, os, sys
from statistics import median

HERE = os.path.dirname(os.path.abspath(__file__))
def table(name):
    with open(os.path.join(HERE, name), newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))
bad = 0
def check(text, ok):
    global bad
    bad += not ok
    print(("ok    " if ok else "WRONG ") + text)
near = lambda x, y, d: abs(x - y) <= d
C = 299792.458
def vac(a):
    """wavelength in air to vacuum, angstrom"""
    s = (1e4 / a) ** 2
    return a * (1 + 8.336624212083e-5 + 0.02408926869968 / (130.1065924522 - s) + 1.599740894897e-4 / (38.92568793293 - s))

# ---- 1. Gaia alone
STAR = "1527951898500731776"; G = {}; everything = 0
for r in table("gaia_g.csv"):
    everything += r["gaia_dr4_source_id"] == STAR
    if r["used"] == "yes": G.setdefault(r["gaia_dr4_source_id"], []).append((float(r["year"]), float(r["G_mag"])))
def gaia(s, a, b): return median(m for y, m in G[s] if a < y < b)
hi, lo = gaia(STAR, 2015.6, 2015.7), gaia(STAR, 2019.3, 2020)
ch = {s: gaia(s, 2019.3, 2020) - gaia(s, 2015.6, 2015.7) for s in G if s != STAR}
print(f"  Gaia: G {hi:.2f} in August 2015, {lo:.2f} from spring 2019; neighbours " + ", ".join(f"{v:+.3f}" for v in ch.values()))
check("Gaia alone: G 18.72 (August 2015) to 19.24 (2019), 0.51 mag fainter; 131 measurements", near(hi, 18.72, .006) and near(lo, 19.24, .006) and near(lo - hi, .51, .006) and everything == 131)
check("six neighbours change by at most 0.02 mag in Gaia", len(ch) == 6 and max(map(abs, ch.values())) < .02)

# ---- 2. ZTF alone
Z = {}
for r in table("ztf_star.csv"): Z.setdefault((r["band"], int(float(r["year"]))), []).append(float(r["mag"]))
z = {k: median(v) for k, v in Z.items()}
print("  ZTF yearly medians:", {b: {y: round(m, 2) for (c, y), m in sorted(z.items()) if c == b} for b in "gri"})
check("ZTF alone: g 19.44 in 2019, 19.09 in 2022 (0.35 mag brighter), 19.23 in 2024", near(z["g", 2019], 19.44, .006) and near(z["g", 2022], 19.09, .006) and near(z["g", 2019] - z["g", 2022], .35, .006) and near(z["g", 2024], 19.23, .006))
check("ZTF r: 0.24 mag brighter from 2019 to 2022", near(z["r", 2019] - z["r", 2022], .24, .006))
check("ZTF also sees the end of the fading: g 0.14 and r 0.07 mag fainter from 2018 to 2019", near(z["g", 2019] - z["g", 2018], .14, .006) and near(z["r", 2019] - z["r", 2018], .07, .006))
N = {}
for r in table("ztf_neighbours.csv"): N.setdefault((r["gaia_dr3_source_id"], r["band"]), {})[int(r["calendar_year"])] = float(r["median_mag"])
nc = [v[2022] - v[2019] for v in N.values()]
print("  neighbours, 2019 to 2022:", ", ".join(f"{v:+.3f}" for v in nc))
check("the same six neighbours change by at most 0.05 mag between 2019 and 2022 in ZTF g and r", len(nc) == 12 and max(map(abs, nc)) < .05)
gr = {y: z["g", y] - z["r", y] for y in (2019, 2021, 2022)}
check("redder when faint: g minus r 0.38 in 2019, 0.26 in 2021 and 2022", near(gr[2019], .38, .006) and near(gr[2021], .26, .006) and near(gr[2022], .26, .006))
ratio = (z["r", 2019] - z["r", 2022]) / (z["g", 2019] - z["g", 2022])
check("change in r over change in g 0.68; thinning dust would give 2.285/3.303 = 0.69 (Schlafly & Finkbeiner 2011)", near(ratio, .68, .02) and near(2.285 / 3.303, .69, .005))

# ---- 3. The DESI spectrum of 13 May 2022
S = {}
for r in table("desi_spectrum_2022.csv"):
    if r["error"]: S.setdefault(r["arm"], []).append((float(r["wavelength_vacuum_A"]), float(r["flux_1e-17_erg_s_cm2_A"]), float(r["error"])))
V0 = 330.0
def fit(P):
    """weighted straight line"""
    w = [1 / e ** 2 for _, _, e in P]; s = sum(w); a = sum(p[0] * q for p, q in zip(P, w)) / s; b = sum(p[1] * q for p, q in zip(P, w)) / s
    k = sum(q * (p[0] - a) * (p[1] - b) for p, q in zip(P, w)) / sum(q * (p[0] - a) ** 2 for p, q in zip(P, w))
    return lambda x: b + k * (x - a)
def width(air, arm, half, wd=(12, 60)):
    """equivalent width in angstrom (emission positive), its error, and the speed of the line's centre; half = half window in km/s"""
    l0 = vac(air) * (1 + V0 / C); P = [p for p in S[arm] if wd[0] < abs(p[0] - l0) < wd[1]]; f = fit(P)
    for _ in range(3): P = [p for p in P if abs(p[1] - f(p[0])) < 3 * p[2]]; f = fit(P)
    T = [p for p in S[arm] if abs((p[0] / vac(air) - 1) * C - V0) < half]; c = sum(f(p[0]) for p in T) / len(T)
    F = [(p[0], max(p[1] - f(p[0]), 0)) for p in T]; v = (sum(x * y for x, y in F) / max(sum(y for _, y in F), 1e-9) / vac(air) - 1) * C
    return .8 * sum(p[1] - f(p[0]) for p in T) / c, .8 * math.sqrt(sum(p[2] ** 2 for p in T)) / c, v
HA = vac(6562.80); l0 = HA * (1 + V0 / C); R = S["R"]; f = fit([p for p in R if 70 < abs(p[0] - l0) < 150])
ew = lambda h: .8 * sum(p[1] / f(p[0]) - 1 for p in R if abs(p[0] - l0) < h)
top = max((p for p in R if abs(p[0] - l0) < 10), key=lambda p: p[1])
print(f"  H alpha: {ew(9):.0f} A within 0.9 nm, {ew(40):.0f} A within 4 nm, peak {top[1] / f(top[0]):.0f} times the starlight at {top[0]:.1f} A")
check("H alpha: equivalent width 15 nm (12.5 nm within 0.9 nm of the line), peak 25 times the starlight", near(ew(40), 154, 3) and near(ew(9), 125, 2) and near(top[1] / f(top[0]), 25, 1))
wing = [p for p in R if 15 < abs(p[0] - l0) < 25]
check("broad wings: still 1.3 to 2.5 times the starlight 1.5 to 2.5 nm from the line on the red side, above it on the blue side", all(p[1] / f(p[0]) > 1.2 for p in wing if 15 < p[0] - l0 < 22) and sum(p[1] / f(p[0]) - 1 for p in wing if p[0] < l0) > 0)
dip = min((p for p in R if 100 < (p[0] / HA - 1) * C < 260), key=lambda p: p[1]); side = max((p for p in R if dip[0] - 3 < p[0] < dip[0]), key=lambda p: p[1])
vd = (dip[0] / HA - 1) * C - (top[0] / HA - 1) * C; print(f"  notch at {vd:.0f} km/s from the peak, {(side[1] - dip[1]) / math.hypot(side[2], dip[2]):.0f} sigma below the blue shoulder")
check("a notch on the blue side of H alpha, about 150 km/s from the peak", -165 < vd < -125 and (side[1] - dip[1]) / math.hypot(side[2], dip[2]) > 8)
FE = {4583.83: "B", 4923.92: "B", 5169.03: "B", 5197.57: "B", 5275.99: "B", 5316.61: "B", 5534.83: "B", 6247.56: "R", 6456.38: "R"}
fe = {l: width(l, a, 110) for l, a in FE.items()}; print("  ionised iron:", ", ".join(f"{l / 10:.1f} nm {w[0]:.1f} +- {w[1]:.1f} A" for l, w in fe.items()))
check("nine lines of ionised iron, each 3 sigma or more", len(fe) == 9 and all(w[0] >= 2.99 * w[1] for w in fe.values()))
hb, he, he7 = width(4861.33, "B", 300), width(5875.62, "R", 180), width(7065.19, "R", 180)
ca = [width(l, "Z", 250) for l in (8498.02, 8542.09, 8662.14)]; fc = [width(l, "R", 180) for l in (7291.47, 7323.89)]
o1, fe2, o3, he2, n2 = width(6300.30, "R", 110), width(7155.16, "R", 110), width(5006.84, "B", 110), width(4685.7, "B", 180), width(5754.59, "R", 110)
print(f"  H beta {hb[0]:.1f}; He I 587.6 {he[0]:.1f} +- {he[1]:.1f}, 706.5 {he7[0]:.1f}; Ca II {', '.join(f'{w[0]:.1f}' for w in ca)}; [Ca II] {', '.join(f'{w[0]:.1f} +- {w[1]:.1f}' for w in fc)}; [O I] {o1[0]:.2f} +- {o1[1]:.2f}; [Fe II] 715.5 {fe2[0]:.2f} +- {fe2[1]:.2f}; [O III] {o3[0]:.2f} +- {o3[1]:.2f}; He II {he2[0]:.2f} +- {he2[1]:.2f}; [N II] 575.5 {n2[0]:.2f} +- {n2[1]:.2f} A")
check("neutral helium in emission (0.44 nm at 587.6 nm)", near(he[0], 4.4, .3) and he[0] > 10 * he[1])
check("calcium: the triplet near 860 nm in strong emission (0.8 to 1.1 nm each), forbidden pair near 730 nm above 4 sigma", all(7.5 < w[0] < 11.5 for w in ca) and all(w[0] > 4 * w[1] for w in fc))
check("neutral oxygen at 630 nm at most weak (0.07 +- 0.02 nm)", near(o1[0], .7, .1) and near(o1[1], .2, .02))
check("no forbidden iron at 715.5 nm, no doubly ionised oxygen at 500.7 nm, no ionised helium at 468.6 nm (each under 2 sigma)", all(w[0] < 2 * w[1] for w in (fe2, o3, he2)))
def total(shift):
    """weighted mean width of 19 lines of [Fe II], measured at the star's speed plus shift"""
    a = [width(l * (1 + shift / C), "R" if l > 7000 else "B", 110) for l in (4243.97, 4276.83, 4287.39, 4359.33, 4413.78, 4452.10, 4774.72, 4814.53, 4889.62, 4905.34, 5111.63, 5158.78, 5220.06, 5261.62, 5273.35, 5333.65, 5376.45, 7155.16, 7452.54)]
    return sum(x[0] / x[1] ** 2 for x in a) / sum(1 / x[1] ** 2 for x in a)
off = [total(s) for s in list(range(-1700, -400, 100)) + list(range(500, 1700, 100))]; mo = sum(off) / len(off); so = math.sqrt(sum((x - mo) ** 2 for x in off) / len(off))
print(f"  19 lines of [Fe II] added up: {total(0):.2f} A; the same at {len(off)} other speeds: mean {mo:.2f}, scatter {so:.2f} A")
check("forbidden iron is not seen in the sum of 19 lines either", total(0) - mo < 2 * so and near(total(0), .1, .1) and near(so, .1, .05))
v = [hb[2], he7[2]] + [w[2] for w in ca] + [(top[0] / HA - 1) * C] + [fe[l][2] for l in (5169.03, 5316.61, 6456.38)]; print("  speeds:", ", ".join(f"{x:.0f}" for x in v))
check("speed about +320 km/s: nine strong lines have a median of 322 and all lie between 310 and 342 (M94: +308)", near(median(v), 322, 1.5) and min(v) > 309 and max(v) < 343)

# ---- 4. One line, three readings
line = HA * (1 + V0 / C); lya, oiii = line / 1215.67 - 1, line / vac(5006.84) - 1
print(f"  line at {line:.1f} A: read as Lyman alpha z = {lya:.3f}, as [O III] 500.7 z = {oiii:.4f}")
check("read as Lyman alpha: redshift 4.41 (Gaia DR3 gives 4.366, 5 nm short of the line)", near(lya, 4.41, .005) and near((1 + 4.3657804) * 1215.67, 6523, 1) and near(line - (1 + 4.3657804) * 1215.67, 49, 3))
mg = line / 2799.1 - 1
check(f"read as ionised magnesium at 279.9 nm: redshift {mg:.3f} (Gaia DR4 gives 1.348)", near(mg, 1.348, .0005) and near(mg, 1.3476322, .0005))
check("read as [O III] 500.7 nm: redshift 0.3122 (DESI's pipeline gives 0.3123)", near(oiii, .3122, .0001) and near(oiii, .3122810, .0002))
K = table("known_luminous_blue_variables.csv"); q = [float(r["gaia_dr3_redshift_qsoc"]) for r in K if r["gaia_dr3_redshift_qsoc"]]
check("Gaia DR3 gives 9 of 13 known luminous blue variables a quasar redshift: 7 near 4.36 (Lyman alpha), 2 near 1.34 (magnesium at 280 nm)", len(K) == 13 and len(q) == 9 and sum(4.33 < x < 4.40 for x in q) == 7 and sum(1.33 < x < 1.35 for x in q) == 2 and near(vac(6562.8) / 2799.1 - 1, 1.345, .003))

# ---- 5. Light, infrared, Hubble, other candidates
AG = .0185 * .86 * 3.1 * .86; M = hi - 28.31 - AG; L = 10 ** (.4 * (4.74 - M)); print(f"  absolute magnitude {M:.2f} (G, bright), {lo - 28.31 - AG:.2f} (faint); {L:.2g} Suns without bolometric correction; distance {10 ** (28.31 / 5 - 5):.2f} million parsecs")
check("absolute magnitude -9.6 at its brightest, about 500,000 Suns or more, 4.6 million parsecs (15 million light years)", near(M, -9.63, .03) and 5e5 < L < 6e5 and near(10 ** (28.31 / 5 - 5), 4.6, .02) and near(10 ** (28.31 / 5 - 5) * 3.2616, 15, .1))
I = table("infrared.csv"); sp = {(r["note"][:8], float(r["band_um"])): float(r["flux_microjansky"]) for r in I if r["source"].startswith("Spitzer")}
r1, r2 = sp["circle 1", 8.0] / sp["circle 1", 3.6], sp["circle 2", 8.0] / sp["circle 2", 3.6]; rj, ff = (3.6 / 8) ** 2, (3.6 / 8) ** .6
print(f"  8.0 over 3.6 micron: {r1:.2f} and {r2:.2f}; bare hot star {rj:.2f}, ionised wind {ff:.2f}")
check("Spitzer: 1.2 to 1.4 times brighter at 8 than at 3.6 micron; a bare star would fall to 0.2, a glowing wind to 0.6", near(r1, 1.2, .04) and near(r2, 1.4, .03) and near(rj, .2, .01) and near(ff, .62, .01))
kh = {float(r["band_um"]): float(r["flux_microjansky"]) for r in I if "Khan" in r["source"]}; print(f"  second Spitzer catalogue (star image fitted): 8.0 over 3.6 micron {kh[8.0] / kh[3.6]:.2f}, 24 over 8 micron {kh[24.0] / kh[8.0]:.2f}")
check("the second Spitzer catalogue agrees (1.1), and 24 micron is fainter than 8: warm dust, not cool", near(kh[8.0] / kh[3.6], 1.12, .03) and kh[24.0] < .8 * kh[8.0])
Q = {r["list"][:8]: float(r["redshift"]) for r in table("quasar_lists.csv") if r["redshift"]}
check("quasar lists give redshifts from 1.3 to 4.4", near(Q["Quaia, S"], 1.9, .03) and near(Q["Gaia DR3"], 4.3658, .0001) and near(Q["Gaia DR4"], 1.3476, .0001) and near(Q["CatNorth"], 2.71, .01) and near(Q["DESI DR1"], .3123, .0001) and near(min(q for k, q in Q.items() if k[:4] != "DESI"), 1.3, .05))
H = table("hubble_2005.csv"); w, w1, w2 = (float(r["width_F814W_arcsec"]) for r in H)
check("Hubble 2005: a point 0.12 arcsec wide (2.6 parsecs at most), as sharp as the foreground star 9 arcsec away", H[0]["source"] == "star" and H[1]["source"].startswith("foreground star") and w <= w1 and near(w, .115, .003) and near(w / 206265 * 4.59e6, 2.6, .1))
check("the part of the light that varies: at least 37 per cent, about 200,000 Suns", near(1 - 10 ** (-.4 * (lo - hi)), .37, .01) and near(L * (1 - 10 ** (-.4 * (lo - hi))), 2.1e5, 1e4))
def sep(a, d): return math.hypot((a - 192.69100) * math.cos(math.radians(41.069)), d - 41.06898) * 3600
P = table("published_candidates.csv"); s = [sep(float(r["ra_deg"]), float(r["dec_deg"])) for r in P]; print("  published candidates in M94 at", ", ".join(f"{x:.0f}" for x in s), "arcsec")
check("the three published candidates of M94 are other stars, 170 arcsec or more away", len(s) == 3 and min(s) > 170)
# ---- 6. The same numbers stand in the text of the entry
ENTRY = os.path.join(HERE, "..", "..", "m94-massive-star-listed-as-quasar.md")
if os.path.exists(ENTRY):
    text = open(ENTRY, encoding="utf-8").read()
    QUOTED = ["0.51 mag fainter from 2015 to 2019", "0.35 mag brighter by 2022", "about +320 km/s", "redshift 4.37 (DR3) and 1.35 (DR4), DESI as a galaxy at 0.31", "from G 18.72 (August 2015) to 19.24 (2019)", "131 measurements; six neighbours stay within 0.02 mag",
              "from g 19.44 (2019) to 19.09 (2022); 19.23 in 2024", "stay within 0.05 mag", "equivalent width 15 nm, peak 25 times the starlight", "nine lines, 310 to 342", "absolute magnitude -9.6, about 500,000 Suns or more", "4.6 million parsecs", "15 million light years", "with redshifts from 1.3 to 4.4",
              "redshift 4.41 | Gaia DR3, most likely (gives 4.366)", "redshift 1.348 | Gaia DR4 (gives 1.348)", "redshift 0.3122 | DESI's pipeline (gives 0.3123)", "from magnitude 18.72 (August 2015) to 19.24 (2019)", "from 19.44 (2019) to 19.09 (2022)", "within 0.02 mag in Gaia and 0.05 in ZTF",
              "peaks at 25 times the starlight", "near +320 km/s, and M94 recedes at 308", "of 13 known luminous blue variables we looked up, nine carry", "absolute magnitude -9.6 at its brightest, about 500,000 Suns", "it alone gives at least 37% of the light, some 200,000 Suns", "may hide within 2.6 parsecs", "about 150 km/s", "at least 170 arcsec away",
              "0.51 mag, from G 18.72", "0.35 mag, from g 19.44", "iron and calcium at about +320 km/s", "about +320 km/s (nine lines, 310 to 342)", "M94: +308 km/s", "4.366 (Gaia DR3, quasar), 1.348 (Gaia DR4, quasar), 0.3123 (DESI, galaxy)",
              "0.5 mag fading and recovery, H alpha 15 nm wide in equivalent width", "The line at 657 nm, read as", "strong line at 657 nm", "a neighbour 46 arcsec away", "Lyman alpha (121.6 nm)", "magnesium (279.9 nm)", "oxygen (500.7 nm)", "calcium at 730 nm", "oxygen at 630 nm"]
    lost = [q for q in QUOTED if q not in text]; [print("  not in the entry:", q) for q in lost]
    check(f"all {len(QUOTED)} quoted passages stand in the entry with these numbers", not lost)
print("ALL OK" if not bad else f"{bad} WRONG"); sys.exit(bad > 0)
