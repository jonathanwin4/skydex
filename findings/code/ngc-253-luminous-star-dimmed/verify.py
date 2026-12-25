#!/usr/bin/env python3
"""Recomputes the numbers of the entry from the tables in this folder. Standard library only, under a second."""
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
def mag(ratio): return 2.5 * math.log10(ratio)
def between(l1, f1, l2, f2, l):          # straight line in log(flux) against log(wavelength)
    return f1 * (l / l1) ** (math.log(f2 / f1) / math.log(l2 / l1))

B = {(r["date"], r["filter"]): (float(r["pivot_um"]), float(r["flux_uJy"]), float(r["error_uJy"])) for r in table("brightness.csv")}
for r in table("brightness.csv"): check(f"AB magnitude of {r['date']} {r['filter']}", abs(23.9 - 2.5 * math.log10(float(r["flux_uJy"])) - float(r["AB_mag"])) < .006)
b = lambda d, f: B[(d, f)]
D98, D98b, D11, D14, D23, D23b, D23c = "1998-08-12", "1998-09-10", "2011-09-03", "2014-10-18", "2023-11-03", "2023-12-04", "2023-11-13"

# ---- 1. 2011 to 2023 at 1.64 um, Hubble against JWST on one scale
R = table("fade_f164n.csv"); f = {}
for r in R: f.setdefault(r["jwst_date"], []).append(mag(float(r["hubble_2011_flux"]) / float(r["jwst_flux_star_fit"])))
every = [mag(float(r["hubble_2011_flux"]) / float(r[k])) for r in R for k in r if k.startswith("jwst_flux")]
print("  2011 to 2023 at 1.64 um:", {k: round(median(v), 2) for k, v in f.items()}, "mag; all ways of measuring %.2f to %.2f" % (min(every), max(every)))
nb = sorted(-mag(max(1 + float(r["extra_flux_in_hubble_2011"]) / float(r["jwst_2023_flux"]), .05)) for r in table("field_stars_f164n.csv"))
m = median(nb); s = 1.48 * median(abs(x - m) for x in nb)
print(f"  {len(nb)} field stars measured alike: median {m:+.2f}, scatter {s:.2f}, largest fade {-nb[0]:.2f} mag")
check("1.9 +- 0.2 mag fainter, 2011 to 2023", all(abs(median(v) - 1.9) < .1 for v in f.values()) and 1.7 < min(every) and max(every) < 2.05 and s < .2)
check("the field stars show no such change (median within 0.05 mag, none fades by more than 0.4 mag)", abs(m) < .05 and -nb[0] < .405 and len(nb) == 60)
check("JWST's two dates agree within 0.1 mag", abs(median(f[D23]) - median(f[D23b])) < .1)

# ---- 2. 1998 to 2011
n = [r for r in table("nicmos_1998.csv") if r["filter"] == "F160W"]; x = [float(r["star_1998_over_star_2011_F160W_counts"]) for r in n]
check("the two frames of August 1998 agree within 2%, at more than 80 times the scatter at empty places", abs(x[0] / x[1] - 1) < .02 and min(x) / .054 > 80)
f98 = between(*b(D98, "F160W")[:2], *b(D98b, "F190N")[:2], 1.645); f11 = b(D11, "F164N")[1]; f23 = b(D23, "F164N")[1]
d1, d2 = mag(f98 / f11), mag(f11 / f23); print(f"  1.64 um: {f98:.0f} (1998, from 1.60 and 1.90 um), {f11:.0f} (2011), {f23:.0f} (2023) microjansky; {d1:.2f} + {d2:.2f} = {d1 + d2:.2f} mag, factor {f98 / f23:.0f}")
check("1.2 mag fainter from 1998 to 2011, Hubble alone, about threefold", abs(d1 - 1.2) < .05 and 2.8 < f98 / f11 < 3.2)
check("3.1 mag in all, about 17-fold", abs(d1 + d2 - 3.1) < .08 and 16 < f98 / f23 < 18.5)
check("the star stayed in place: 1998 within 0.25 arcsec, 2011 to 2023 within 0.01 arcsec", max(float(r["offset_from_place_arcsec"]) for r in table("nicmos_1998.csv")) < .25 and max(math.hypot(float(p["east_mas"]) - float(q["east_mas"]), float(p["north_mas"]) - float(q["north_mas"])) for p in table("places_and_widths.csv") for q in table("places_and_widths.csv")) <= 10)

# ---- 3. 2011 to 2014 near 1.3 um, Hubble alone
c = table("change_2011_2014.csv"); same = [float(r["fainter_mag"]) for r in c if r["filter_2014"] == "F128N"]; oth = [float(r["fainter_mag"]) for r in c if r["filter_2014"] == "F130N"]
print("  2011 to 2014:", same, "in the same filter;", oth, "against the neighbouring filter")
check("about 1 mag fainter by 2014 in the same filter (0.75 to 1.3 by method)", .7 < min(same) and max(same) < 1.3 and abs(sum(same) / len(same) - 1.05) < .1)
e = table("exposures_2011_2014.csv"); v = [float(r["star_e_per_s"]) for r in e if r["filter"] == "F164N"]
check("the three 1.64 um exposures of 2011 agree within 4%, far from saturation", max(v) / min(v) < 1.04 and max(float(r["peak_electrons"]) for r in e if r["filter"] == "F164N") < 20000 and max(float(r["peak_electrons"]) for r in e) < 70000)

# ---- 4. emission lines
w1, w2 = b(D11, "F110W")[:2], b(D11, "F160W")[:2]
for flt in ("F128N", "F164N"):
    l, y, dy = b(D11, flt); p = between(*w1, *w2, l); print(f"  2011 {flt}: measured {y} +- {dy}, straight line through the wide filters {p:.0f} microjansky, excess {100 * (y / p - 1):.0f}%")
    check(f"2011 {flt}: excess over the continuum below a quarter", y / p < 1.25)
check("even if a quarter of the 1.64 um light of 2011 were iron light, the star itself faded by 1.5 mag or more", mag(.75 * f11 / f23) > 1.5)
h = {(r["filter"], r["aperture_arcsec"]): float(r["flux_uJy"]) for r in table("hydrogen_1998.csv")}
check("1998: on hydrogen's 1.87 um line the star is no more than 5% brighter than beside it", h[("F187N", "0.4")] / h[("F190N", "0.4")] < 1.05 and h[("F187N", "0.6")] / h[("F190N", "0.6")] < 1.05)

# ---- 5. dust
f19 = between(*b(D23, "F164N")[:2], *b(D23, "F212N")[:2], 1.9004); a16, a19 = d1 + d2, mag(b(D98b, "F190N")[1] / f19)
CCM = lambda l: .574 * l ** -1.61 - .527 * l ** -1.61 / 3.1; print(f"  1998 to 2023: {a16:.1f} mag at 1.64 um, {a19:.1f} mag at 1.90 um (2023 interpolated); ratio {a16 / a19:.2f}, interstellar dust {CCM(1.645) / CCM(1.9004):.2f}; visible light {a16 / CCM(1.645):.0f} mag")
check("3.1 mag at 1.64 and 2.4 to 2.5 mag at 1.9 um, the ratio of ordinary dust within 5%", 2.35 < a19 < 2.55 and abs(a16 / a19 / (CCM(1.645) / CCM(1.9004)) - 1) < .06)
check("about 17 mag of extra dust in visible light, if dust alone did it", 16 < a16 / CCM(1.645) < 18.5)

# ---- 6. power (3.5 million parsecs)
def power(p):
    p = sorted((l, y * 1e-29 * 2.998e14 / l) for l, y in p); t = 0
    for (l, y), (k, z) in zip(p, p[1:]): t += (z - y) / math.log(z / y) * math.log(k / l) if abs(z / y - 1) > 1e-9 else y * math.log(k / l)
    return t * 4 * math.pi * (3.5 * 3.0857e24) ** 2 / 3.828e33
now = [b(D23c, "F140M")[:2]] + [b(D23, k)[:2] for k in ("F164N", "F212N", "F250M", "F335M")] + [b(D23c, k)[:2] for k in ("F360M", "F560W", "F770W", "F1130W")] + [b("2024-11-09", k)[:2] for k in ("F1500W", "F1800W")]
L = power(now); near98 = power([b(D98, "F160W")[:2], b(D98b, "F190N")[:2]]); near23 = power([(1.6042, between(*b(D23c, "F140M")[:2], *b(D23, "F164N")[:2], 1.6042)), b(D23, "F164N")[:2], (1.9004, f19)])
print(f"  1.4 to 18 um in 2023 and 2024: {L:.0f} Suns; 1.6 to 1.9 um: {near98:.0f} (1998), {near23:.0f} (2023) Suns")
check("roughly a million Suns between 1.4 and 18 um", 8e5 < L < 1.05e6)
s98 = math.log(b(D98b, "F190N")[1] / b(D98, "F160W")[1]) / math.log(1.9004 / 1.6042); grid = [1.0 * 1.02 ** i for i in range(41)]; lost = power([(l, b(D98, "F160W")[1] * (l / 1.6042) ** s98) for l in grid]) - power([(l, b(D23, "F164N")[1] * (l / 1.6445) ** (math.log(220 / 27.8) / math.log(2.1213 / 1.6445))) for l in grid])
print(f"  light lost between 1.0 and 2.2 um from 1998 to 2023, straight lines continued: {lost:.0f} Suns, {100 * lost / L:.0f}% of the present glow"); check("the lost light is about a quarter of the glow", .2 < lost / L < .3)
x = [math.log(b(*k)[1]) for k in ((D23, "F335M"), (D23c, "F360M"), (D23c, "F560W"), (D23c, "F770W"), (D23c, "F1130W"))]; w = [b(*k)[0] for k in ((D23, "F335M"), (D23c, "F360M"), (D23c, "F560W"), (D23c, "F770W"), (D23c, "F1130W"))]
def miss(T): y = [a - math.log(l ** -3 / (math.exp(14388 / (l * T)) - 1)) for a, l in zip(x, w)]; q = sum(y) / len(y); return sum((a - q) ** 2 for a in y)
T = min(range(300, 1500, 10), key=miss); print(f"  best single temperature, 3.4 to 11 um: {T} K"); check("dust near 700 K", 620 < T < 780)
def spitzer(name): return [float(r["flux_mJy"]) for r in table(name)]
sp, s4 = spitzer("spitzer_3p6um.csv"), spitzer("spitzer_4p5um.csv")
check(f"Spitzer 3.6 um: {100 * (1 - sp[1] / sp[0]):.0f}% less light in 2015 than in 2006, about 40%, and still faint in 2016", .36 < 1 - sp[1] / sp[0] < .44 and sp[2] < .7 * sp[0])
check(f"Spitzer 4.5 um: {100 * (1 - s4[1] / s4[0]):.0f}% less light in 2015 than in 2006, half or a little more, and still faint in 2016", .48 < 1 - s4[1] / s4[0] < .56 and s4[2] < .6 * s4[0])

# ---- 7. 1998 against 2011 for field stars; what the colours allow
g = [[float(r[k]) for k in ("ratio_1998_to_2011_frame1", "ratio_1998_to_2011_frame2") if r[k]] for r in table("field_stars_1998.csv")]; star, g = sum(g[0]) / 2, [sum(v) / len(v) for v in g[1:]]
q = [mag(v) for v in g]; m = median(q); s = 1.48 * median(abs(v - m) for v in q); print(f"  {len(g)} field stars 1998 against 2011: median {m:+.2f} mag, scatter {s:.2f}, extremes {min(g):.2f} and {max(g):.2f}; the star {star:.1f}")
check("86 field stars constant within about 0.1 mag from 1998 to 2011, none changes by more than a third, the star fourfold in this filter", len(g) == 86 and abs(m) < .02 and s < .12 and min(g) > .67 and max(g) < 1.33 and star > 4)
def planck(l, T): return l ** -3 / (math.exp(14388 / (l * T)) - 1)
def fit(p, f):                           # best scale of f for points (wavelength, flux, error), and its misfit
    a = sum(y * f(l) / e ** 2 for l, y, e in p) / sum((f(l) / e) ** 2 for l, y, e in p); return a, sum(((y - a * f(l)) / e) ** 2 for l, y, e in p)
def suns(a, T): return a * sum((planck(l, T) / l + planck(l * 1.01, T) / (l * 1.01)) / 2 * .01 for l in (.02 * 1.01 ** i for i in range(1100))) * 1e-29 * 2.998e14 * 4 * math.pi * (3.5 * 3.0857e24) ** 2 / 3.828e33
p98 = [b(D98, "F160W"), b(D98b, "F190N")]; p11 = [b(D11, k) for k in ("F110W", "F128N", "F160W", "F164N")]
T98, T11 = (min(range(600, 2000, 10), key=lambda T: fit(p, lambda l: planck(l, T))[1]) for p in (p98, p11)); x11 = fit(p11, lambda l: planck(l, T11))[1]
print(f"  as glowing dust: {T98} K in 1998, {T11} K in 2011 (misfit {x11:.1f} for four points)"); check("the near-infrared colours fit dust near 1,100 K in 1998 and 950 K in 2011", 1050 < T98 < 1160 and 900 < T11 < 1010 and x11 < 5)
A = min((i / 2 for i in range(100)), key=lambda A: fit(p98, lambda l: planck(l, 3500) * 10 ** (-.4 * A * CCM(l)))[1]); need = suns(fit(p98, lambda l: planck(l, 3500) * 10 ** (-.4 * A * CCM(l)))[0], 3500)
print(f"  as a star of 3,500 K behind {A:.0f} mag of visible dust it would need {need / 1e6:.0f} million Suns in 1998"); check("a star seen through dust would have needed several million Suns or more in 1998", need > 4e6)
cool = [mag(planck(l, 1110) / planck(l, 700) * (700 / 1110) ** 4) for l in (1.645, 1.9004)]; print(f"  dust of constant power cooling from 1,110 to 700 K fades by {cool[0]:.1f} and {cool[1]:.1f} mag at 1.64 and 1.90 um"); check("cooling dust gives the same two fadings within 0.2 mag", abs(cool[0] - a16) < .2 and abs(cool[1] - a19) < .2)
f14 = between(*b(D11, "F128N")[:2], *b(D11, "F160W")[:2], 1.4053); check("from 2011 to 2023 about 3 mag fainter at 1.4 um (2011 interpolated)", abs(mag(f14 / b(D23c, "F140M")[1]) - 3) < .15)
P = {r["image"]: r for r in table("places_and_widths.csv")}
check("in JWST's sharpest images as narrow as the narrowest tenth of the field stars", all(float(P[k]["width_mas"]) < 1.02 * float(P[k]["field_width_10pct_mas"]) for k in ("JWST F164N", "JWST F212N", "JWST F140M")))
print("all checks passed" if not bad else f"{bad} checks failed"); sys.exit(bool(bad))
