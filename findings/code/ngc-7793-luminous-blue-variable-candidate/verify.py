#!/usr/bin/env python3
"""Recomputes the numbers of the entry from the tables in this folder. Standard library only, about a second."""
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
def spread(v): m = median(v); return 1.48 * median(abs(x - m) for x in v)
def line(x, y, w=None):
    """straight line by least squares"""
    n, a, b = len(x), sum(x) / len(x), sum(y) / len(y); k = sum((p - a) * (q - b) for p, q in zip(x, y)) / sum((p - a) ** 2 for p in x)
    return lambda t: b + k * (t - a)

# ---- 1. Gaia alone
G = {}
for r in table("gaia_g.csv"): G.setdefault(r["gaia_dr4_source_id"], []).append((float(r["year"]), float(r["G_mag"])))
def gaia(s, a, b): return median(m for y, m in G[s] if a < y < b)
STAR = "2313979674432419712"; ch = {s: gaia(s, 2018.25, 2020) - gaia(s, 2014, 2015.2) for s in G}; others = [v for s, v in ch.items() if s != STAR]
print(f"  Gaia: G {gaia(STAR, 2014, 2015.2):.2f} (late 2014) to {gaia(STAR, 2018.25, 2020):.2f} (from spring 2018), {ch[STAR]:.2f} mag; 13 neighbours change by {median(others):.2f}, at most {max(map(abs, others)):.2f}")
check("Gaia alone: 1.1 mag from late 2014 to spring 2018, 87 measurements; 13 neighbours stay within 0.22 mag", abs(ch[STAR] - 1.1) < .05 and len(G[STAR]) == 87 and len(others) == 13 and max(map(abs, others)) < .22)
g16 = min(G[STAR], key=lambda p: abs(p[0] - 2016.41))[1] - gaia(STAR, 2014, 2015.2)

# ---- 2. Hubble alone, Webb alone: the star against field stars of like colour
R = table("hubble_webb_stars.csv"); K = list(R[0])[4:]
def V(r, k): c = next(c for c in K if c.startswith(k)); return float(r[c]) if r[c] else math.nan
def fade(a, b, c1, c2, w):
    c0 = V(R[0], c1) - V(R[0], c2); q = [V(r, b) - V(r, a) for r in R[1:] if abs(V(r, c1) - V(r, c2) - c0) < w]; q = [x for x in q if x == x]
    return V(R[0], b) - V(R[0], a) - median(q), spread(q), len(q), max(abs(x - median(q)) for x in q)
show = lambda t, x: print(f"  {t}: {x[0]:+.2f} mag (field stars scatter by {x[1]:.2f}, {x[2]} of like colour, largest {x[3]:.2f})")
h1, h2 = fade("F153M", "F160W", "F110W", "F160W", .3), fade("F127M", "F110W", "F110W", "F160W", .3); show("Hubble 2011 to 2018, 1.5 micron", h1); show("Hubble 2011 to 2018, 1.2 micron", h2)
check("Hubble alone: 1.3 +- 0.1 mag at 1.5 micron from May 2011 to January 2018, the same near 1.2 micron", abs(h1[0] - 1.33) < .05 and abs(h2[0] - 1.33) < .05 and h1[1] <= .1 and h1[3] < .25)
W1, W2, W4 = fade("F200W", "F150W", "F150W", "F300M", .2), fade("F200W", "F300M", "F150W", "F300M", .2), fade("F444W", "F360M", "F150W", "F300M", .2); show("Webb 2023 to 2026, 2.0 to 1.5 micron", W1); show("Webb 2023 to 2026, 2.0 to 3.0 micron", W2); show("Webb 2023 to 2026, 4.4 to 3.6 micron", W4)
W3 = fade("F200W", "F150W", "F110W", "F160W", .2); show("Webb 2023 to 2026, 2.0 to 1.5 micron, compared by the colours of 2018", W3)
check("Webb alone: 1.0 to 1.5 mag fainter from October 2023 to November 2026, depending on the filters and colours compared (no filter was used on both dates)", all(.95 < x[0] < 1.5 for x in (W1, W2, W3, W4)) and W1[2] == 33 and max(W1[3], W2[3]) < .4)
back = fade("F153M", "F200W", "F110W", "F160W", .2); low = fade("F153M", "F150W", "F110W", "F160W", .3); last = fade("F160W", "F150W", "F110W", "F160W", .2); show("2011 Hubble to 2023 Webb", back); show("2011 Hubble to 2026 Webb", low); show("2018 Hubble to 2026 Webb", last)
check("Webb in October 2023: back at the level of 2011 within 0.12 mag; November 2026: 1.5 +- 0.1 mag below it, slightly fainter than in 2018", abs(back[0]) < .12 and abs(low[0] - 1.5) < .06 and .1 < last[0] < .25)
o = [fade("F435W_2003", "F438W_2014", "F555W_2014", "F814W_2014", .25), fade("F555W_2003", "F555W_2014", "F555W_2014", "F814W_2014", .25), fade("F814W_2003", "F814W_2014", "F555W_2014", "F814W_2014", .25), fade("F555W_2014", "F547M_2014", "F555W_2014", "F814W_2014", .25), fade("F555W_2014", "F547M_2015", "F555W_2014", "F814W_2014", .25)]
check("bright phase: 0.12 to 0.16 mag fainter in January 2014 than in December 2003, no change to January 2015", all(.1 < x[0] < .18 for x in o[:3]) and all(abs(x[0]) < .03 for x in o[3:]))
L = table("legus_catalogue.csv"); d = lambda i, k: float(L[i + 1][k]) - float(L[i][k]); print(f"  public LEGUS catalogue, 2003 to 2014: star {d(0, 'F555W_vega'):+.2f} and {d(0, 'F814W_vega'):+.2f}, comparison star {d(2, 'F555W_vega'):+.2f} and {d(2, 'F814W_vega'):+.2f} mag")

# ---- 3. DECam alone
D = [r for r in table("decam.csv") if r["used"] == "yes"]; q = lambda y, b: [float(r["mag_fainter_than_Hubble_January_2014"]) for r in D if r["date"].startswith(y) and r["band"] in b]
N = table("decam_i_neighbours.csv"); date = [k for k in N[0] if k[:2] == "20"]; val = lambda r, y: [float(r[k]) for k in date if k.startswith(y) and r[k]]
step = lambda r, a, b: median(val(r, b)) - median(val(r, a)) if val(r, a) and val(r, b) else None
s = {(a, b): (step(N[0], a, b), [x for x in (step(r, a, b) for r in N[1:]) if x is not None]) for a, b in (("2021", "2022"), ("2022", "2025"))}
up, down = [s[k][0] - median(s[k][1]) for k in s]; print(f"  DECam at 0.8 micron: August 2021 to October 2022 {up:+.2f}, October 2022 to end of 2025 {down:+.2f} mag; neighbours at most {max(abs(x - median(s[k][1])) for k in s for x in s[k][1]):.2f}")
check("DECam alone: 0.85 +- 0.1 mag fainter from October 2022 to November and December 2025 (five nights at 0.8 micron, r 0.76), brighter by about 0.5 from August 2021 to October 2022", abs(down - .85) < .06 and abs(up + .5) < .07 and len(q("2025", "i")) == 5 and abs(median(q("2025", "r")) - median(q("2022", "r")) - .76) < .05)
check("the ten or so neighbours in the same DECam images stay within 0.2 mag", all(abs(x - median(s[k][1])) < .2 for k in s for x in s[k][1]))
check("below the level of 2014: 0.85 mag in August 2021, 0.3 to 0.4 in October 2022, 1.1 to 1.25 at the end of 2025", abs(q("2021", "i")[0] - .85) < .02 and .28 < min(q("2022", "gri")) and max(q("2022", "gri")) < .4 and 1.05 < min(q("2025", "ri")) and max(q("2025", "ri")) < 1.26)

# ---- 4. Euclid
E = table("euclid_2023.csv"); e = lambda t: [float(r["mag_fainter_than_field_stars_of_like_colour"]) for r in E if r["comparison"].startswith(t)]
print("  Euclid, December 2023: visible against 2014", e("VIS Dec 2023 minus Hubble 2014"), "| H against 2018", e("H 2023 minus F160W"), "| H against 2011", e("H 2023 minus F153M"))
check("Euclid: visible light as in 2014 within 0.05 mag, infrared as in 2011 within 0.1, 1.25 mag brighter than in January 2018", all(abs(x) < .05 for x in e("VIS Dec 2023 minus Hubble 2014")) and all(abs(x) < .1 for x in e("H 2023 minus F153M")) and all(abs(x + 1.25) < .05 for x in e("H 2023 minus F160W") + e("Y 2023 minus F110W")))

# ---- 5. H alpha in Hubble's images of 2014 and 2015: F657N against F547M, bright line-free field stars define zero
FW = 123.8  # width of the F657N filter in angstrom at the wavelength of the line
def ha(a, b):
    P = [(V(r, "F555W_2014") - V(r, "F814W_2014"), V(r, a) - V(r, b)) for r in R if V(r, "F814W_2014") < 21.6]; P = [p for p in P if p[0] == p[0] and p[1] == p[1]]; star, F = P[0], P[1:]; use = F
    for _ in range(12):
        f = line(*zip(*use)); res = [y - f(x) for x, y in use]; sd = max(spread(res), .02); use = [p for p in F if -3 * sd < p[1] - f(p[0]) < 2 * sd]
    ex = star[1] - f(star[0]); return (10 ** (.4 * ex) - 1) * FW, 10 ** (.4 * ex) * FW * .921 * math.hypot(sd, .02), len(use)
w14, w15 = ha("F547M_2014", "F657N_2014"), ha("F547M_2015", "F657N_2015"); print(f"  H alpha width in Hubble's images: {w14[0]:.0f} +- {w14[1]:.0f} A (7 December 2014), {w15[0]:.0f} +- {w15[1]:.0f} A (8 January 2015), {w14[2]} and {w15[2]} line-free stars")
hub = (w14[0] + w15[0]) / 2
check("H alpha 36 +- 7 A (3.6 nm) in the bright phase", abs(hub - 36) < 3.5)

# ---- 6. MUSE spectrum of 31 May 2016
S = [(float(r["wavelength_air_A"]), float(r["flux_1e-20_cgs_per_A"])) for r in table("muse_spectrum_2016.csv") if r["flux_1e-20_cgs_per_A"]]; C, Z = 299792.458, 1 + 250 / 299792.458
MASK = [(6536, 6592), (6294, 6306), (4850, 4872), (4918, 4930), (5010, 5026), (5154, 5177), (5228, 5241), (5257, 5266), (5270, 5282), (5311, 5323), (5359, 5367)]
def width(l0, half, wd=(12, 60), mask=True):
    """equivalent width (A, emission positive), its error and the speed of the line's centre"""
    l = l0 * Z; skip = [(a * Z, b * Z) for a, b in MASK if not a <= l0 <= b] if mask else []
    P = [(x, y) for x, y in S if wd[0] < abs(x - l) < wd[1] and not any(a < x < b for a, b in skip)]
    for _ in range(4): f = line(*zip(*P)); sd = spread([y - f(x) for x, y in P]); P = [p for p in P if abs(p[1] - f(p[0])) < 3 * sd]
    sd = math.sqrt(sum((y - f(x)) ** 2 for x, y in P) / len(P)); T = [(x, y / f(x) - 1) for x, y in S if abs(x - l) <= half]; ew = 1.25 * sum(t for _, t in T)
    return ew, sd / f(l) * 1.25 * math.sqrt(len(T) * (1 + len(T) / len(P))), (sum(x * t for x, t in T) / sum(t for _, t in T) / l0 - 1) * C, max(t for _, t in T) + 1
H8, H20, H40 = [width(6562.8, h, (45, 120), False) for h in (8, 20, 40)]; print(f"  H alpha, MUSE: {H8[0]:.0f} A within 0.8 nm of the line, {H20[0]:.0f} within 2 nm, {H40[0]:.0f} within 4 nm; peak {H8[3]:.0f} times the starlight")
check("H alpha about 120 A (12 nm) in May 2016, peak 20 times the starlight", 113 < H20[0] < 125 and 118 < H40[0] < 130 and 19 < H8[3] < 21)
check("H alpha width 3.3 times that of the bright phase; with the light down by 0.4 to 0.5 mag the line itself about twice as strong", 3 < H20[0] / hub < 3.7 and 1.9 < H20[0] / hub * 10 ** (-.4 * .5) and H20[0] / hub * 10 ** (-.4 * g16) < 2.7)
FE = {5018.43: 6, 4923.92: 5, 5169.03: 5, 5197.57: 5, 5275.99: 5, 5316.61: 6, 6247.56: 5, 6456.38: 5}; fe = {l: width(l, h) for l, h in FE.items()}; print("  ionised iron:", ", ".join(f"{l / 10:.1f} nm {w[0]:.1f} +- {w[1]:.1f} A at {w[2]:.0f} km/s" for l, w in fe.items()))
v = [w[2] for w in fe.values()]
check("eight lines of ionised iron, each at least 4 sigma, all between 210 and 285 km/s", len(fe) == 8 and all(w[0] > 4 * w[1] for w in fe.values()) and 210 < min(v) and max(v) < 285)
hb, o3, o1, he, ca = width(4861.33, 10), width(5006.84, 4), width(6300.3, 5), width(5875.62, 6), width(7291.47, 5); print(f"  H beta {hb[0]:.1f} +- {hb[1]:.1f} at {hb[2]:.0f} km/s; [O III] {o3[0]:.1f} +- {o3[1]:.1f}; [O I] {o1[0]:.1f} +- {o1[1]:.1f}; He I {he[0]:.1f} +- {he[1]:.1f}; [Ca II] {ca[0]:.1f} +- {ca[1]:.1f} A")
check("H beta at the speed of the galaxy; no line of [O III], [O I] or helium (below 3 sigma, under 1 A)", 230 < hb[2] < 270 and all(abs(x[0]) < 3 * x[1] and abs(x[0]) < 1 for x in (o3, o1, he)))
check("a redshift of 4.39 would need Lyman alpha at 655 nm and no H beta or iron at the galaxy's speed: ruled out", abs(1215.67 * 5.39 / 10 - 655.2) < .5 and hb[0] > 20 * hb[1])

# ---- 7. ultraviolet: opposite to visible light
uv = fade("F218W_2021", "F218W_2022", "F555W_2014", "F814W_2014", 99); show("Hubble 0.22 micron, January 2021 to April 2022", uv)
U = table("ultraviolet_model.csv"); k = "observed_F218W_flux_2021-01-07"; m = [2.5 * math.log10(float(r[k]) / float(r["predicted_F218W_flux_2014"])) for r in U]; print("  ultraviolet of January 2021 brighter than the star models that fit 2014, by", [round(x, 2) for x in m], "mag for eight amounts of dust")
check("ultraviolet fell by 0.33 +- 0.07 mag while visible light rose by 0.5; in January 2021 it was 0.5 to 1.1 mag brighter than the colours of 2014 allow", abs(uv[0] - .33) < .02 and uv[1] <= .075 and uv[2] > 25 and .45 < min(m) and max(m) < 1.1)

# ---- 8. light
B = table("bright_and_faint_state.csv"); pc = 3.6e6 * 3.0857e18
P = sorted((float(r["pivot_wavelength_A"]), 10 ** (-.4 * (float(r["AB_mag_total"]) + 48.6)) * 2.99792458e18 / float(r["pivot_wavelength_A"]) ** 2) for r in B if r["date"] < "2015" and r["filter"] != "F547M")
Lsun = sum((b[0] - a[0]) * (a[1] + b[1]) / 2 for a, b in zip(P, P[1:])) * 4 * math.pi * pc ** 2 / 3.828e33; MV = 18.82 - 5 * math.log10(3.6e5) - .05
print(f"  bright phase: {Lsun:.3g} Suns between 0.27 and 1.53 micron at 3.6 million parsecs; M_V {MV:.1f}, faint {MV + 1.1:.1f}")
check("bright phase about 300,000 Suns between 0.27 and 1.5 micron, no dust corrected; absolute magnitude -9.0", 2.7e5 < Lsun < 3.4e5 and abs(MV + 9.0) < .1)

# ---- 9. dust would dim the infrared less than visible light
jan18 = median(m for y, m in G[STAR] if 2017.85 < y < 2018.1) - gaia(STAR, 2014, 2015.2)
check(f"January 2018: 1.33 mag at 1.5 micron against {jan18:.2f} in visible light, the reverse of dust", h1[0] > jan18 + .2)
d15 = (.574 - .527 / 3.1) * 1.53 ** -1.61 / .85  # Cardelli et al. 1989 with R = 3.1; the light of such a star loses about 0.85 of A_V in Gaia's G band
check(f"dust that takes 1.0 mag in Gaia's band takes only about {d15:.2f} at 1.5 micron", .2 < d15 < .3)
MI = [r for r in table("mid_infrared.csv") if r["filter"] == "F2100W"]; check("21 micron point within 0.07 arcsec of the star on both dates, 300 and 337 microjansky", len(MI) == 2 and all(float(r["offset_from_star_arcsec"]) < .07 and 295 < float(r["microjansky"]) < 340 for r in MI))

# ---- 10. the candidate of Wofford et al. 2020
CM = table("candidate_match.csv"); c = [[float(r[k]) for k in ("M_V_F555W", "F438W_minus_F555W", "F555W_minus_F814W")] for r in CM]; col = [float(r["F547M_minus_F657N"]) for r in CM[:2]]
check("brightest unnamed point of their figures equals our star's catalogue entry within 0.002 mag in three numbers and 0.02 in the H alpha colour; the nearest other star is 0.2 off", abs(col[0] - col[1]) < .021 and all(abs(a - b) < .0025 for a, b in zip(c[0], c[1])) and max(abs(a - b) for a, b in zip(c[0], c[2])) > .2)
print("ALL OK" if not bad else f"{bad} WRONG"); sys.exit(bool(bad))
