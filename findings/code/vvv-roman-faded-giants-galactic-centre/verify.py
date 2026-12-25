#!/usr/bin/env python3
"""Recomputes the numbers of the entry from the tables in this folder. Standard library only, a few seconds."""
import csv, json, math, os, sys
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

stars = {r["star"]: r for r in table("stars.csv")}
counted = [s for s, r in stars.items() if r["status"] == "counted"]
own_entry = [s for s, r in stars.items() if r["status"].startswith("own entry")]
left_out = [s for s, r in stars.items() if r["status"].startswith("left out")]

# ---------------------------------------------------------------- fades
# fade = brightness in the Roman image, on the VISTA scale set by steady neighbours in the same strip, minus VISTA Ks.
# Three measurements: all light within 0.4 arcsec, all light within 0.8 arcsec (a VISTA-sized circle),
# and the star's own light (core of 0.14 arcsec minus the light right around it).
rows = table("fluxes.csv")
images = {}
for r in rows:
    d = images.setdefault((r["star"], r["filter"], r["date"]), {"star": None, "neighbour": [], "set_aside": []})
    v = {k: float(r[k]) for k in ("Ks", "H_minus_Ks", "flux_0p4", "flux_0p8", "flux_own")}
    if r["role"] == "star": d["star"] = v
    else: d[r["role"]].append(v)   # set_aside: not used for the scale, because the Roman catalogue is 0.9 mag or more off
APS = ("flux_0p4", "flux_0p8", "flux_own")
def mad(x, m): return 1.48 * median(abs(a - m) for a in x)
def slope(filt, ap):
    """colour term: magnitude offset against H-Ks, all strips together, each strip centred on its own mean"""
    H, Z = [], []
    for (s, f, d), im in images.items():
        if f != filt or len(im["neighbour"]) < 8: continue
        h = [n["H_minus_Ks"] for n in im["neighbour"]]; m = [n["Ks"] + 2.5 * math.log10(n[ap]) for n in im["neighbour"]]
        hm = sum(h) / len(h); mm = sum(m) / len(m); sxx = sum((a - hm) ** 2 for a in h)
        b = sum((a - hm) * (c - mm) for a, c in zip(h, m)) / sxx; e = [c - mm - b * (a - hm) for a, c in zip(h, m)]
        lim = 3 * mad(e, 0) + .02; keep = [k for k in range(len(h)) if abs(e[k]) < lim]
        hk = sum(h[k] for k in keep) / len(keep); mk = sum(m[k] for k in keep) / len(keep)
        H += [h[k] - hk for k in keep]; Z += [m[k] - mk for k in keep]
    b = 0; use = list(range(len(H)))
    for _ in range(5):
        x = sum(H[k] for k in use) / len(use); y = sum(Z[k] for k in use) / len(use)
        b = sum((H[k] - x) * (Z[k] - y) for k in use) / sum((H[k] - x) ** 2 for k in use); a = y - b * x
        e = [Z[k] - a - b * H[k] for k in range(len(H))]; lim = 3 * 1.48 * median(abs(e[k]) for k in use); use = [k for k in range(len(H)) if abs(e[k]) < lim]
    return b
SL = {(f, ap): slope(f, ap) for f in ("F213", "F184", "F158") for ap in APS}
print("colour terms:", {f: round(SL[f, "flux_0p4"], 2) for f in ("F213", "F184", "F158")})
def fade(key, ap):
    im = images.get(key)
    if not im: return None
    b = SL[key[1], ap]; s = im["star"]
    z = [n["Ks"] + 2.5 * math.log10(n[ap]) - b * n["H_minus_Ks"] for n in im["neighbour"]]
    zp = median(z); lim = 4 * mad(z, zp) + .01; z = [a for a in z if abs(a - zp) < lim]; zp = median(z); sg = mad(z, zp)
    zero = zp + b * s["H_minus_Ks"] - s["Ks"]
    if s[ap] <= 0: return (None, sg, zero)
    return (zero - 2.5 * math.log10(s[ap]), sg, zero)
D213, D213B, D184, D184B, D158 = ("F213", "2026-10-08"), ("F213", "2026-10-19"), ("F184", "2026-10-07"), ("F184", "2026-10-20"), ("F158", "2026-10-12")
F = {(s, k, ap): fade((s,) + k, ap) for s in stars for k in (D213, D213B, D184, D184B, D158) for ap in APS}
def val(s, k, ap="flux_0p4"):
    x = F[s, k, ap]; return None if x is None else x[0]

out = [["star", "filter", "date", "fade_0p4", "neighbour_scatter", "fade_0p8", "fade_own_light"]]
for s in stars:
    for k in (D213, D213B, D184, D184B, D158):
        if F[s, k, "flux_0p4"]: out.append([s, k[0], k[1]] + ["" if x is None else f"{x:.3f}" for x in (val(s, k), F[s, k, "flux_0p4"][1], val(s, k, "flux_0p8"), val(s, k, "flux_own"))])
if "--write" in sys.argv:
    with open(os.path.join(HERE, "fades.csv"), "w", newline="") as f: csv.writer(f, lineterminator="\n").writerows(out)
with open(os.path.join(HERE, "fades.csv"), newline="") as f: check("fades.csv equals this computation", list(csv.reader(f)) == [[str(x) for x in r] for r in out])

# ---------------------------------------------------------------- counts
C = json.load(open(os.path.join(HERE, "search_counts.json")))
check(f"{C['steady_stars']} steady stars, {C['candidates']} candidates, {len(left_out)} with much light from neighbours, {C['not_counted_below_1p3_mag_from_faintest_vista_year']} too close to their faintest VISTA year (README), {len(own_entry)} with its own entry, {len(counted)} here", (len(left_out), len(own_entry), len(counted)) == (3, 1, 18) and C["candidates"] == len(stars) + C["not_counted_below_1p3_mag_from_faintest_vista_year"] == 28)
year = {}
for r in table("vista_yearly.csv"):
    if r["filter"] == "Ks": year.setdefault(r["star"], []).append(float(r["median_mag"]))
below = {s: float(stars[s]["Ks"]) + val(s, D213) - max(year[s]) for s in stars}
ok = [s for s in stars if below[s] >= 1.3 and val(s, D213) >= 1.3 and val(s, D213, "flux_0p8") >= 1.3 and val(s, D184) >= 1.3]
check("rule (2.1 um fade >= 1.3 mag in the small and in the VISTA-sized circle, >= 1.3 mag at 1.8 um, >= 1.3 mag below the faintest VISTA year) gives the same 19", len(ok) == 19 and sorted(ok) == sorted(counted + own_entry))
print("      below the faintest VISTA year: 18 stars", round(min(below[s] for s in counted), 2), "to", round(max(below[s] for s in counted), 2), "mag")
a = [val(s, D213) for s in counted]; b = [val(s, D184) for s in counted]; w = [val(s, D213, "flux_0p8") for s in counted]
check(f"2.1 um fades on 8 October {min(a):.2f} to {max(a):.2f} mag, factors {10**(.4*min(a)):.1f} to {10**(.4*max(a)):.0f}", (round(min(a), 1), round(max(a), 1)) == (1.4, 4.0))
check(f"1.8 um fades on 7 October {min(b):.2f} to {max(b):.2f} mag", (round(min(b), 1), round(max(b), 1)) == (1.8, 4.5))
check(f"all light in a VISTA-sized circle: at least {min(w):.2f} mag fainter at 2.1 um", round(min(w), 1) == 1.5)
n2 = [s for s in counted if val(s, D213B) is not None]; check(f"second 2.1 um date for {len(n2)} stars, smallest fade {min(val(s, D213B) for s in n2):.2f}", len(n2) == 17)
ks = [float(stars[s]["Ks"]) for s in counted]; rg = [float(stars[s]["vista_range_mag"]) for s in counted]
check(f"VISTA Ks before {min(ks):.2f} to {max(ks):.2f}, middle 90% within {max(rg):.2f} mag", max(rg) < .351 and round(min(ks), 1) == 12.0 and round(max(ks), 1) == 14.5)
ang = max(math.hypot(float(stars[s]["l"]), float(stars[s]["b"])) for s in counted); check(f"largest distance from l = b = 0: {ang:.2f} degrees", round(ang, 1) == 1.1)
u = [s for s in counted if stars[s]["ukirt_K"]]; v = [s for s in counted if stars[s]["vlt_Ks"]]
du = [abs(float(stars[s]["ukirt_K"]) - float(stars[s]["Ks"])) for s in u]; dv = [abs(float(stars[s]["vlt_Ks"]) - float(stars[s]["Ks"])) for s in v]
check(f"seen before by UKIRT {len(u)} (within {max(du):.2f} mag of VISTA), by the VLT {len(v)} (within {max(dv):.2f}), by one or both {len(set(u) | set(v))}", (len(u), len(v), len(set(u) | set(v))) == (17, 9, 18) and max(du) < .5 and max(dv) < .2)
lp = [s for s in counted if stars[s]["vivace_class"] == "LPV"]; check(f"{len(lp)} listed as long-period variables in VIVACE, {sum(bool(stars[s]['spicy']) for s in counted)} in SPICY, {sum(bool(stars[s]['twomass']) for s in counted)} in 2MASS", (len(lp), sum(bool(stars[s]["spicy"]) for s in counted), sum(bool(stars[s]["twomass"]) for s in counted)) == (12, 1, 3))
late = {s: float(stars[s]["vista_last_change_mag"]) for s in counted}; lt = {s: x for s, x in late.items() if x >= .2}; check(f"already fainter by 0.2 mag or more in VISTA's last months: {lt}", len(lt) == 3 and max(lt.values()) < .35)

# ---------------------------------------------------------------- change within 11 to 13 days, measured against the same neighbours
def change(s, k1, k2):
    A, B = images.get((s,) + k1), images.get((s,) + k2)
    if not A or not B: return None
    X = {(n["Ks"], n["H_minus_Ks"]): n["flux_0p4"] for n in A["neighbour"]}; Y = {(n["Ks"], n["H_minus_Ks"]): n["flux_0p4"] for n in B["neighbour"]}
    d = [-2.5 * math.log10(Y[q] / X[q]) for q in X if q in Y]; m = median(d)
    return -2.5 * math.log10(B["star"]["flux_0p4"] / A["star"]["flux_0p4"]) - m, len(d), mad(d, m)
ch = {s: (change(s, D213, D213B), change(s, D184, D184B)) for s in counted}
big = {s: c for s, c in ch.items() if c[0] and c[1] and abs(c[0][0]) >= .4 and abs(c[1][0]) >= .4}
for s, c in ch.items():
    if c[0] and c[1] and abs(c[0][0]) >= .15 and abs(c[1][0]) >= .15: print(f"      {s} changed by {c[0][0]:+.2f} mag at 2.1 um and {c[1][0]:+.2f} at 1.8 um ({c[0][1]} and {c[1][1]} neighbours, scatter {c[0][2]:.2f})")
check("three stars changed by 0.4 mag or more in both filters", sorted(big) == ["13452255008487", "13505493012659", "13587408000034"])

# ---------------------------------------------------------------- dust
BAND = {"F158": (1.380, 1.774), "F184": (1.683, 2.000), "F213": (1.950, 2.300)}
def light(band, A, alpha):
    a, b = BAND[band]; n = 400; t = 0
    for k in range(n):
        x = a + (b - a) * (k + .5) / n; t += x ** -3 * 10 ** (-.4 * A * (x / 2.16) ** -alpha)
    return -2.5 * math.log10(t)
def ratio(b1, alpha, A0, dA): return (light(b1, A0 + dA, alpha) - light(b1, A0, alpha)) / (light("F213", A0 + dA, alpha) - light("F213", A0, alpha))
P = {b: [ratio(b, 2.23, A0, dA) for A0 in (2, 3, 5) for dA in (1.5, 2.5)] for b in ("F184", "F158")}
print("      dust (index 2.23) predicts F184/F213", [round(x, 2) for x in (min(P["F184"]), max(P["F184"]))], "and F158/F213", [round(x, 2) for x in (min(P["F158"]), max(P["F158"]))])
check("predicted ratios 1.35 and 1.78", abs(sum(P["F184"]) / 6 - 1.35) < .015 and abs(sum(P["F158"]) / 6 - 1.78) < .02)
def err(s, k): return math.hypot(F[s, k, "flux_own"][1], .04)
fits, no, colourless = [], [], {}
for s in counted:
    red = .05 * max(0, float(stars[s]["H_minus_Ks"]) - 2); z = []; txt = []; grey = None
    for x, y in ((D184, D213), (D184B, D213B)):
        p, q = val(s, x, "flux_own"), val(s, y, "flux_own")
        if p is None or q is None: continue
        z.append((p - 1.35 * q) / math.sqrt(err(s, x) ** 2 + (1.35 * err(s, y)) ** 2 + red ** 2)); txt.append(f"F184/F213 {p / q:.2f} ({z[-1]:+.1f} sigma)")
    if F[s, D158, "flux_own"]:
        p, _, zero = F[s, D158, "flux_own"]; q1, q2 = val(s, D213, "flux_own"), val(s, D213B, "flux_own"); q = q1 if q2 is None else q1 + (q2 - q1) * 4 / 11
        drift = 0 if q2 is None else .25 * abs(q2 - q1); e = math.sqrt(err(s, D158) ** 2 + (1.78 * err(s, D213)) ** 2 + (2.2 * red) ** 2 + drift ** 2)
        if images[(s,) + D158]["star"]["flux_own"] < 12:   # about three times the noise of this small aperture
            lim = zero - 2.5 * math.log10(12); txt.append(f"F158/F213 above {lim / q:.2f} (too faint to measure)"); z.append(max(0, (lim - 1.78 * q) / e))
        else: z.append((p - 1.78 * q) / e); txt.append(f"F158/F213 {p / q:.2f} ({z[-1]:+.1f} sigma)")
        grey = (min(p, zero - 2.5 * math.log10(12)) - q) / math.sqrt(err(s, D158) ** 2 + err(s, D213) ** 2 + (2.2 * red) ** 2 + drift ** 2)
    colourless[s] = grey; (fits if all(abs(a) <= 2 for a in z) else no).append(s); print("     ", s, "fits dust  " if s in fits else "does not   ", "; ".join(txt), "" if grey is None else f"; colourless excluded at {grey:.1f} sigma")
check(f"{len(fits)} of {len(counted)} fit dust within 2 sigma", len(fits) == 16)
check("the two others: " + ", ".join(no), sorted(no) == ["13538264002560", "13562838001258"])
check(f"for each of the 16 equal fades at 1.6 and 2.1 um are excluded by at least {min(colourless[s] for s in fits):.1f} sigma", round(min(colourless[s] for s in fits), 1) == 2.6)

# ---------------------------------------------------------------- do burnt-out centres make steady stars look faded?
faint = {}
for (s, f, d), im in images.items():
    if f != "F213": continue
    b = SL[f, "flux_0p4"]; zp = median(n["Ks"] + 2.5 * math.log10(n["flux_0p4"]) - b * n["H_minus_Ks"] for n in im["neighbour"])
    for n in im["neighbour"] + im["set_aside"]:
        if 12.4 <= n["Ks"] < 13.5: faint.setdefault((n["Ks"], n["H_minus_Ks"]), []).append(zp + b * n["H_minus_Ks"] - 2.5 * math.log10(n["flux_0p4"]) - n["Ks"])
x = sorted(max(q) for q in faint.values()); check(f"steady stars of Ks 12.4 to 13.5 in the same images: {sum(round(q, 1) <= .4 for q in x)} of {len(x)} at most 0.4 mag too faint, median {median(x):.2f}, the worst three {', '.join(f'{q:.2f}' for q in x[-3:])}", sum(round(q, 1) <= .4 for q in x) == 223 and len(x) == 225 and x[-1] < 1.3)

# ---------------------------------------------------------------- controls
B = table("brighter_stars.csv"); m = [r for r in B if r["change_without_core"]]; x = [float(r["change_without_core"]) for r in m]
check(f"{len(B)} stars looked at least 1.2 mag brighter; {len(m)} measured; every one has 1 to 6 spoiled pixels in its core; without the core they change by {min(x):+.2f} to {max(x):+.2f} mag", len(B) == 44 and len(m) == 41 and min(int(r["spoiled_pixels"]) for r in m) >= 1 and max(abs(a) for a in x) < .25)
p = [r for r in table("planted.csv") if r["kind"] == "faded star" and float(r["planted_fade"]) >= 1.4]; n = sum(int(r["passed_catalogue_step"]) for r in p); t = [r for r in p if r["image_step"]]; f = sum(r["image_step"] == "found" for r in t)
check(f"planted fades of 1.4 mag or more: {n} of {len(p)} pass the catalogue step, {f} of {len(t)} tried the image step; together {100 * n / len(p) * f / len(t):.0f}%", (n, len(p), f, len(t)) == (429, 463, 50, 53))
e = [r for r in table("planted.csv") if r["kind"] == "empty place"]; print(f"      stars planted at empty places: {sum(int(r['passed_catalogue_step']) for r in e)} of {len(e)} pass the catalogue step; image step", {k: sum(r['image_step'] == k for r in e) for k in ("found", "rejected as blend", "missing pixels")})
q = {(int(r["star"]), r["filter"], r["date"]): math.hypot(float(r["offset_x_mas"]), float(r["offset_y_mas"])) for r in table("positions.csv")}
d = [q[int(s), "F213", "2026-10-08"] for s in counted]; check(f"position in Roman within {max(d):.0f} mas of the VISTA position plus proper motion", max(d) < 60)
for r in table("hubble_jwst.csv"): print("     ", r["star"], r["telescope"], r["filter"], r["date"], "fainter by", r["fainter_by_mag"], "+-", r["scatter_of_neighbours"])
print("ALL OK" if not bad else f"{bad} PROBLEMS"); sys.exit(bool(bad))
