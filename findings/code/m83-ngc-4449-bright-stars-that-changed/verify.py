#!/usr/bin/env python3
"""Recomputes the numbers of the entry from the tables in this folder. Standard library only, about a second."""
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
def mag(ratio): return -2.5 * math.log10(ratio)

# ---- 1. changes: star minus the median of steady neighbours in the same two images (positive = fainter later)
nb = {}
for r in table("neighbours.csv"): nb.setdefault(r["pair"], []).append(mag(float(r["flux_2"]) / float(r["flux_1"])))
ch = {}
for r in table("changes.csv"):
    q = nb[r["pair"]]; use = list(q)
    for _ in range(8):
        m = median(use); s = max(1.48 * median(abs(x - m) for x in use), .02); use = [x for x in q if abs(x - m) < 4 * s]
    m = median(use); d = mag(float(r["flux_2"]) / float(r["flux_1"])) - m; ch[r["pair"]] = d
    print(f"  {r['pair']:32s} {r['kind']:18s} {d:+.2f} mag, neighbours scatter {s:.2f} (n = {len(use)})")
    check(f"{r['pair']} agrees with changes.csv", abs(d - float(r["fainter_mag"])) < .03)
g = lambda k: ch[k]
check("star 1: 1.5 mag fainter at 1.15 and 1.5 um, 2009 to 2023", abs(g("star1_F110W_2009_F115W_2023") - 1.5) < .06 and abs(g("star1_F160W_2009_F150W_2023") - 1.5) < .06)
check("star 1: lost almost three quarters of that light", .70 < 1 - 10 ** (-.4 * g("star1_F110W_2009_F115W_2023")) < .76)
check("star 1: 0.2 mag fainter in Hubble's images of 2016 than in 2009", abs(g("star1_F814W_2009_F814W_2016") - .2) < .05 and abs(g("star1_F555W_2009_F555W_2016") - .2) < .05)
check("star 2: 1.3 mag fainter at 0.8 um, 2004 to 2016, Hubble alone", abs(g("star2_F814W_2004_F814W_2016") - 1.3) < .05)
check("star 2: 1.1 mag fainter at 1.5 um, 2009 to 2023", abs(g("star2_F160W_2009_F150W_2023") - 1.1) < .06)
check("star 2: far redder between 1.5 and 4.4 um than its neighbours (warm dust)", g("star2_F150W_2023_F444W_2023") < -1.5)
check("star 1: not redder there than its neighbours by more than 2 sigma", g("star1_F150W_2023_F444W_2023") > -2 * .28)
check("star 3: brighter by a factor of about ten or more at 0.8 um in 2005 than in 1998", 10 ** (-.4 * g("star3_F814W_1998_F814W_2005")) > 10)
check("star 3: 1.1 mag fainter at 1.5 um, 2019 to 2023", abs(g("star3_F160W_2019_F150W_2023") - 1.1) < .06)
check("star 3: about 1 mag brighter at 2.5 um in 2024 than at 2.0 and 3.0 um in 2023", -1.3 < g("star3_F200W_2023_F250M_2024") < -.9 and -1.3 < g("star3_F300M_2023_F250M_2024") < -.9)
check("star 4: 1.7 mag brighter at 0.8 um, 2000 to 2016, almost fivefold", abs(g("star4_F814W_2000_F814W_2016") + 1.7) < .05)
check("star 4: 0.9 to 1.0 mag brighter in blue and green light, unchanged at 0.34 um, 2009 to 2016", -1.05 < g("star4_F555W_2009_F555W_2016") < -.85 and -1.05 < g("star4_F438W_2009_F438W_2016") < -.85 and abs(g("star4_F336W_2009_F336W_2016")) < .1)
check("star 4: 1.3 mag fainter in the ultraviolet, 2023 to 2026", abs(g("star4_F275W_2023_F275W_2026") - 1.3) < .06)
check("star 4: near infrared in 2023 as in 2009", abs(g("star4_F110W_2009_F115W_2023")) < .2 and abs(g("star4_F160W_2009_F150W_2023")) < .2)

# ---- 2. star 3 at 1.5 um, May 2023 to May 2024 (JWST alone, same filter)
t = table("star3_1p5um_2023_2024.csv"); s = float(t[0]["flux_2024_over_2023"]); v = [float(r["flux_2024_over_2023"]) for r in t[1:]]
d = mag(s / median(v)); w = [mag(x / median(v)) for x in v]; sd = 1.48 * median(abs(x) for x in w)
print(f"  star 3 at 1.5 um, 2023 to 2024: {d:+.2f} mag, {len(v)} neighbours scatter {sd:.2f}, largest brightening among them {min(w):+.2f}")
check("star 3: about 1 mag brighter in 2024, more than any of the 30 neighbours", -1.2 < d < -.85 and min(w) > -.5 and len(v) == 30)

# ---- 3. Gaia light curve of star 4
V = []                                    # one value per visit: points within a day of each other are not independent
for r in table("star4_gaia.csv"):
    if not r["g_mag"]: continue
    p = (float(r["mjd"]), float(r["year"]), float(r["g_mag"]))
    if V and p[0] - V[-1][-1][0] < 1: V[-1].append(p)
    else: V.append([p])
G = [(v[0][1], median(x[2] for x in v)) for v in V]
def yr(y):
    x = [m for t, m in G if int(t) == y]; m = median(x); return m, 1.25 * 1.48 * median(abs(a - m) for a in x) / math.sqrt(len(x)), len(x)
for y in range(2014, 2020): print("  Gaia G, %d: %.2f +- %.2f (%d visits)" % ((y,) + yr(y)))
a, b = yr(2016), yr(2019); d = b[0] - a[0]; e = math.hypot(a[1], b[1])
check(f"star 4: Gaia sees it fade by {d:.2f} +- {e:.2f} mag from 2016 to 2019 (0.3 +- 0.1 in the text)", abs(d - .3) < .05 and e < .15 and d > 2 * e)
f = {(r["date"], r["filter"]): float(r["flux_uJy"]) for r in table("brightness.csv") if r["star"] == "4"}
most = f["2023-03-06", "F115W"] * (1.154 / .803) ** 2     # the most light at 0.8 um that even the hottest star could have had in 2023
check("star 4: in 2023 at least 0.6 mag fainter at 0.8 um than in 2016 (JWST at 1.15 um against Hubble; limit %.2f)" % mag(most / f["2016-01-21", "F814W"]), mag(1.1 * most / f["2016-01-21", "F814W"]) > .6)

# ---- 4. places and widths
P = table("positions.csv"); far = 0
for st in "1234":
    p = [r for r in P if r["star"] == st and r["filter"] in ("F814W", "F115W", "F150W") and r["year"] not in ("1998", "2000")]
    m = max(math.hypot(float(x["east_mas"]) - float(y["east_mas"]), float(x["north_mas"]) - float(y["north_mas"])) for x in p for y in p); far = max(far, m)
    print(f"  star {st}: places at 0.8, 1.15 and 1.5 um agree within {m:.0f} milliarcsec; widths over neighbours:", " ".join("%.2f" % (float(r["width_arcsec"]) / float(r["neighbour_width_median"])) for r in p))
check("all four stay in place within 0.01 arcsec", far < 10.5)
check("all four look as narrow as single stars: none is wider than the widest tenth of its neighbours", all(float(r["width_arcsec"]) <= 1.02 * float(r["neighbour_width_90pct"]) for r in P))

# ---- 5. bands: brightness in a narrow filter against its surroundings, star minus neighbours
I = table("colour_indices.csv")
def index(st, name):
    x = [r for r in I if r["star"] == st and r["index"].startswith(name)]; s = [float(r["value_mag"]) for r in x if r["object"] == "star"][0]; n = [float(r["value_mag"]) for r in x if r["object"] == "neighbour"]; m = median(n); return s - m, 1.48 * median(abs(a - m) for a in n), max(n) - m, len(n)
for st, nm in (("3", "1.87"), ("3", "3.0"), ("4", "1.87"), ("4", "H-alpha")): print("  star %s, %s um: %+.2f mag, neighbours scatter %.2f, largest %+.2f, n = %d" % ((st, nm) + index(st, nm)))
x, y, z = index("3", "1.87"), index("3", "3.0"), index("4", "1.87")
check("star 3: dips of 0.6 and 0.4 mag at 1.9 and 3 um that none of 18 neighbours shows", abs(x[0] - .6) < .03 and abs(y[0] - .4) < .03 and x[2] < .2 and y[2] < .2 and x[3] == y[3] == 18)
check("star 4: 0.65 mag too bright at 1.87 um (hydrogen), 6 times the scatter", abs(z[0] + .65) < .04 and z[0] < -5 * z[1])

# ---- 6. power output (rough): sum over the measured colours plus a hot-body tail, corrected for dust in the Milky Way only
B = table("brightness.csv"); stars = {r["star"]: r for r in table("stars.csv")}
PIV = dict(F275W=.271, F336W=.336, F435W=.433, F438W=.433, F555W=.531, F814W=.803, F110W=1.153, F160W=1.537, F115W=1.154, F150W=1.501, F200W=1.989, F300M=2.989, F335M=3.362, F444W=4.402)
XL = [.27, .336, .433, .531, .80, 1.15, 1.5, 2.0, 3, 4.4]; YL = [2.0, 1.65, 1.33, 1.04, .59, .30, .20, .13, .07, .05]
def interp(l):
    for i in range(len(XL) - 1):
        if XL[i] <= l <= XL[i + 1]: return YL[i] + (YL[i + 1] - YL[i]) * (l - XL[i]) / (XL[i + 1] - XL[i])
    return YL[0] if l < XL[0] else YL[-1]
def power(st, dates, filters):
    D = float(stars[st]["distance_mpc"]) * 3.0857e24; av = float(stars[st]["foreground_A_V"]); p = {}
    for r in B:
        if r["star"] == st and r["date"] in dates and r["filter"] in filters and r["AB_mag"]: p[PIV[r["filter"]]] = float(r["flux_uJy"])
    p = sorted((l, f * 10 ** (.4 * av * interp(l)) * 1e-29 * 2.998e14 / l) for l, f in p.items())
    tot = sum((b[1] + a[1]) / 2 * math.log(b[0] / a[0]) for a, b in zip(p, p[1:])) + p[-1][1] / 3
    return tot * 4 * math.pi * D * D / 3.828e33
OPT = ("F336W", "F435W", "F438W", "F555W", "F814W", "F110W", "F160W"); NIR = ("F115W", "F150W", "F200W", "F300M", "F335M", "F444W")
L1 = power("1", ("2009-08-26",), OPT); L1b = power("1", ("2023-03-06",), NIR); L2 = power("2", ("2009-08-26",), OPT); L3 = power("3", ("2005-11-10", "2019-04-04"), OPT); L3b = power("3", ("2023-05-17",), NIR); L4a = power("4", ("2009-08-26",), OPT); L4 = power("4", ("2016-01-21",), OPT)
print("  power in Suns: star 1 %.0f (2009), %.0f (2023); star 2 %.0f (2009); star 3 %.0f (2005 and 2019), %.0f (2023); star 4 %.0f (2009), %.0f (2016)" % (L1, L1b, L2, L3, L3b, L4a, L4))
check("stars 1 to 3 shone with roughly 30,000 to 40,000 Suns, star 4 with at least 200,000 in 2016", all(28000 < x < 42000 for x in (L1, L2, L3)) and 2e5 < L4 < 2.7e5)

# ---- 7. warm dust at star 1: a black body of temperature T that gives off the lost power
def bb(L, T, l):
    n = math.pi ** 4 / 15; x = 14388 / (l * T); D = 4.8 * 3.0857e24
    return x ** 4 / (math.exp(x) - 1) / n * L * 3.828e33 / (4 * math.pi * D * D) / (2.998e14 / l) * 1e29
lost = L1 * (1 - 10 ** (-.4 * 1.47)); m = [r for r in B if r["star"] == "1" and r["filter"] == "F560W"][0]; lim = float(m["flux_uJy"]) + 3 * float(m["noise_uJy"])
for T in (250, 300, 350, 400, 600): print(f"  dust at {T} K giving off {lost:.0f} Suns: {bb(lost, T, 5.6):.0f} microjansky at 5.6 um; upper limit {lim:.0f}")
check("star 1: dust at 350 K or hotter would have been seen at 5.6 um, dust at 300 K would not", all(bb(lost, T, 5.6) > lim for T in range(350, 801, 50)) and bb(lost, 300, 5.6) < lim)
r = {x["filter"]: float(x["flux_uJy"]) for x in B if x["star"] == "2" and x["date"] == "2023-03-06"}
check("star 2: its light rises steadily from 2 to 7.7 um in 2023", r["F200W"] < r["F300M"] < r["F335M"] < r["F444W"] < r["F560W"] < r["F770W"])

# ---- 8. the search
c = json.load(open(os.path.join(HERE, "search_counts.json")))["galaxies"]
m, n = c["M83"], c["NGC 4449"]
check("4,683 stars compared in M83 and 3,733 in NGC 4449", m["stars_compared"] == 4683 and n["stars_compared"] == 3733 and all(x["judged_by_stars_of_like_colour"] + x["judged_by_the_limit_for_hot_stars"] == x["stars_compared"] for x in (m, n)))
check("96% and 99.8% of the good Hubble stars brighter than 22.5 mag compared", all(abs(100 * x["of_these_compared"] / x["good_bright_hubble_stars_in_jwst_image"] - p) < 0.05 and x["percent_of_bright_stars_compared"] == p and x["bright_limit_F814W_AB"] == 22.5 for x, p in ((m, 95.7), (n, 99.8))))
check("erased stars flagged: 97% with like colours; 69% (M83) and 93% (NGC 4449) with the limit for hot stars", [x["erased_stars_flagged_percent"][k] for k in ("like_colour", "limit_for_hot_stars") for x in (m, n)] == [97, 97, 69, 93])
print("all checks passed" if not bad else f"{bad} checks failed"); sys.exit(bool(bad))
