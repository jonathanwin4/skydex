#!/usr/bin/env python3
"""Recomputes the numbers of the entry from the tables in this folder. Standard library only, about a second."""
import csv, math, os, sys
from statistics import median

HERE = os.path.dirname(os.path.abspath(__file__))
def table(name):
    with open(os.path.join(HERE, name), newline="") as f:
        return list(csv.DictReader(f))
bad = 0
def check(text, ok):
    global bad
    bad += not ok
    print(("ok    " if ok else "WRONG ") + text)
def mag(bright, faint): return 2.5 * math.log10(bright / faint)
def spread(v): m = median(v); return 1.48 * median(abs(x - m) for x in v)

# ---- 1. 1.5 micron, Hubble 2018 against Webb 2026, same sharpness, field stars of like colour
R = table("field_stars_2018_2026.csv"); star = R[0]; field = [r for r in R if r["name"] == "field star"]
d = lambda r, k: mag(float(r["hubble_f160w_2018_uJy"]), float(r[k]))
v = [d(r, "webb_f150w_2026_uJy") for r in field]; m = median(v); fade = d(star, "webb_f150w_2026_uJy") - m
print(f"  1.5 micron, 2018 to 2026: {fade:.2f} mag, factor {10 ** (.4 * fade):.1f}; {len(v)} field stars scatter by {spread(v):.2f}, largest fade {max(v) - m:.2f} mag")
check("2.2 +- 0.1 mag, more than sevenfold, 192 field stars, none of them faded by more than 0.5 mag", abs(fade - 2.2) < .05 and 10 ** (.4 * fade) > 7 and len(v) == 192 and max(v) - m < .5 and spread(v) < .1)
A = [r for r in table("hubble_webb_apertures.csv") if r["webb_filter"] == "F150W"]; a = [float(r["mag_fainter_like_colour"]) for r in A]
check("every aperture from 0.21 to 0.51 arcsec gives 2.1 to 2.3 mag, so centre and halo of the star agree", 2.1 < min(a) and max(a) < 2.31 and len(a) == 12)

# ---- 2. Webb alone, 2023 to 2026 near 2 micron
R = table("field_stars_webb_2023_2026.csv"); k = lambda r: mag(float(r["webb_f200w_2023_uJy"]), float(r["webb_f187n_2026_uJy"]))
v = [k(r) for r in R[1:]]; w = [k(r) for r in R[1:] if float(r["webb_f200w_2023_uJy"]) > 5]; f1, f2 = k(R[0]) - median(v), k(R[0]) - median(w)
print(f"  Webb alone, 2023 to 2026: {f1:.2f} mag against {len(v)} field stars (scatter {spread(v):.2f}), {f2:.2f} against the {len(w)} brighter ones")
check("Webb alone: 1.1 +- 0.1 mag near 2 micron, 273 field stars, none faded by more than 0.6 mag", 1.05 < f2 < f1 < 1.2 and len(v) == 273 and max(v) - median(v) < .6)

# ---- 3. the Blanco Telescope alone, 0.8 micron
B = table("blanco_i.csv"); g = lambda a, b, c="DECam (Blanco)": [float(r["mag_fainter_than_Hubble_F814W_2014"]) for r in B if a <= r["date"] <= b and r["camera"] == c]
s19, s21, s22, s25 = g("2019-08", "2019-09"), g("2021-08", "2021-09"), g("2022-10", "2022-11"), g("2025-11", "2026-01")
fall = median(s25) - median(s19); print("  DECam, magnitudes below January 2014:", median(s19), median(s21), round(median(s22), 2), round(median(s25), 2), f"; 2019 to 2025 {fall:.2f} mag, factor {10 ** (.4 * fall):.2f}")
check("DECam alone: 1.05 mag from August 2019 to the end of 2025, most of it after October 2022", abs(fall - 1.05) < .03 and median(s25) - median(s22) > .6 * fall)
check("ten exposures of November and December 2025 agree within 0.13 mag, field stars stay within 0.06 mag of zero", len(s25) == 10 and max(s25) - min(s25) < .13 and all(abs(float(r["field_median_mag"])) < .06 for r in B))
r1, r2 = (median(s22) - median(s19)) / 3.17, (median(s25) - median(s22)) / 3.1; print(f"  pace: {r1:.2f} mag a year until 2022, {r2:.2f} after")
check("the pace more than doubled after 2022", r2 > 2 * r1)
check("December 2004 as bright as January 2014 within 0.1 mag", all(abs(x) < .1 for x in g("2004-12", "2005-01", "Mosaic II (Blanco)")))

# ---- 4. Gaia
G = [(float(r["year"]), float(r["G_mag"])) for r in table("gaia_g.csv")]; q = lambda a, b: median(x for y, x in G if a < y < b)
p = [q(2015.0, 2015.45), q(2016.8, 2017.0), q(2018.2, 2018.35), q(2019.4, 2019.95), q(2017.95, 2018.1)]; print("  Gaia G in early 2015, late 2016, spring 2018, late 2019 and around January 2018:", [round(x, 2) for x in p])
check("half a magnitude down to the end of 2016, 0.8 to 1 mag up by spring 2018, half a magnitude down by late 2019", .45 < p[1] - p[0] < .65 and .75 < p[1] - p[2] < 1.1 and .35 < p[3] - p[2] < .65)

# ---- 5. 3.6 micron
S = [(float(r["year"]), float(r["star_uJy"]), float(r["field_scatter_uJy"])) for r in table("spitzer_3p6um.csv")]; b = {(r["date"], r["filter"]): float(r["flux_uJy"]) for r in table("brightness.csv") if r["flux_uJy"]}
pk = S[6][1]; now = b[("2026-11-03", "F360M")]; print(f"  3.6 micron: {S[0][1]:.0f} (2004), {pk:.0f} (2018), {S[-1][1]:.0f} (2019), {now:.0f} (2026) microjansky; {mag(pk, now):.2f} mag since 2018")
check("nearly doubled from 2004 to 2018, little change to October 2019, 0.8 mag fainter in 2026, back at the level of 2004", 1.7 < pk / S[0][1] < 2 and S[-1][1] / pk > .9 and abs(mag(pk, now) - .8) < .05 and abs(now - S[0][1]) < S[0][2])

# ---- 6. warm dust
W = [float(r["star_2026_11_08_uJy"]) / float(r["star_2023_07_17_uJy"]) for r in table("warm_dust_10um.csv")]
check("10 micron: 2026 over 2023 is 0.96 to 0.98, the same within 5%", all(.95 < x < 1.0 for x in W))

# ---- 7. Euclid
E = table("euclid_2023.csv"); e = {x: median(float(r["mag_fainter_like_colour"]) for r in E if r["euclid_band"] == x) for x in "HY"}; print("  Euclid, December 2023:", e)
check("Euclid: 0.95 +- 0.1 mag fainter in H, 1.1 +- 0.1 in Y", abs(e["H"] - .95) < .05 and abs(e["Y"] - 1.14) < .05)

# ---- 8. temperature and light, 3.6 million parsecs
def bb(T, l): return l ** -3 / (math.exp(14388 / (l * T)) - 1)
def fit(p):
    best = None
    for T in range(1000, 6001, 10):
        z = [math.log(f / bb(T, l)) for l, f in p]; c = sum(z) / len(z); s = math.sqrt(sum((x - c) ** 2 for x in z) / len(z))
        if best is None or s < best[1]: best = (T, s)
    return best
T18 = fit([(1.153, b[("2018-01-15", "F110W")]), (1.537, b[("2018-01-15", "F160W")]), (3.55, pk)]); T26 = fit([(1.501, b[("2026-11-04", "F150W")]), (1.874, b[("2026-11-03", "F187N")]), (2.996, b[("2026-11-04", "F300M")]), (3.62, now)])
print("  black body through 1.1 to 3.6 micron: 2018", T18, " 2026", T26)
check("the light of early 2018 fits a surface near 3,200 K within 5%", 3000 < T18[0] < 3400 and T18[1] < .05)
def suns(p, D=3.6):
    p = sorted(p); t = 0
    for (l1, f1), (l2, f2) in zip(p, p[1:]):                       # straight lines in log(nu F) against log(wavelength)
        y1, y2 = f1 / l1, f2 / l2; h = math.log(l2 / l1); t += h * ((y2 - y1) / math.log(y2 / y1) if abs(y2 / y1 - 1) > 1e-9 else y1)
    return t * 2.998e14 * 1e-32 * 4 * math.pi * (D * 3.0857e22) ** 2 / 3.828e26
dust = [(7.64, 80), (9.95, 175), (11.31, 165), (20.8, 190)]; I = b[("2014-01-18", "F814W")]
L18 = suns([(.433, 2.6), (.531, 13.0), (.803, I), (1.153, b[("2018-01-15", "F110W")]), (1.537, b[("2018-01-15", "F160W")]), (3.55, pk)] + dust)
L26 = suns([(.803, I * 10 ** (-.4 * median(s25))), (1.501, b[("2026-11-04", "F150W")]), (1.874, b[("2026-11-03", "F187N")]), (2.996, 79), (3.62, now)] + dust)
print(f"  light sent our way: about {L18 / 1e3:.0f},000 Suns near 2018, about {L26 / 1e3:.0f},000 now")
check("roughly 330,000 Suns before, under a third of that now", 3.1e5 < L18 < 3.8e5 and L26 < L18 / 3)
r = [(x * 278 * L18 ** .25 / 250) ** 2 / 173.1 for x in (1, 2)]; print(f"  dust at 250 K sits {r[0]:.0f} to {r[1]:.0f} light-days from such a star (black grains; grains twice as hot as black ones)")
check("dust warm enough for 10 micron light sits within light-weeks", r[1] < 21)

# ---- 9. dust in front: average interstellar dust (Cardelli et al. 1989)
def ext(l):
    x = 1 / l
    if x < 1.1: return .574 * x ** 1.61 - .527 * x ** 1.61 / 3.1
    y = x - 1.82; a = 1 + .17699 * y - .50447 * y ** 2 - .02427 * y ** 3 + .72085 * y ** 4 + .01979 * y ** 5 - .77530 * y ** 6 + .32999 * y ** 7; c = 1.41338 * y + 2.28305 * y ** 2 + 1.07233 * y ** 3 - 5.38434 * y ** 4 - .62251 * y ** 5 + 5.30260 * y ** 6 - 2.09002 * y ** 7
    return a + c / 3.1
want = e["H"] * ext(.8) / ext(1.77); seen = .8 + q(2014.7, 2015.45) - p[4]
print(f"  visible light by December 2023: fine dust would take {want:.1f} mag, seen {seen:.1f}; share of the 1.5 micron fading at 3.6 micron {mag(pk, now) / fade:.2f}")
check("fine dust would have dimmed visible light about three times as much (in magnitudes) as seen", 2.3 < want / seen < 3.7)

# ---- 10. motion
M = table("motion.csv")[0]; yr = float(M["years"]); pm = [float(M["east_mas"]) / yr, float(M["north_mas"]) / yr]; er = [float(M["neighbour_scatter_east_mas"]) / yr, float(M["neighbour_scatter_north_mas"]) / yr]
print("  motion in mas a year: %.2f +- %.2f east, %.2f +- %.2f north, %s neighbours, %.1f years" % (pm[0], er[0], pm[1], er[1], M["neighbours"], yr))
check("no motion beyond twice the scatter of the neighbours", all(abs(x) < 2 * y for x, y in zip(pm, er)))

print("all checks passed" if not bad else f"{bad} checks failed"); sys.exit(bool(bad))
