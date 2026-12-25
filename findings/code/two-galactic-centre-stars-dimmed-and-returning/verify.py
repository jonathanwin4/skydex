"""Recomputes the numbers quoted in the entry from the tables next to this file. Standard library only, a few seconds.

Star 1 is VIRAC2 13513688002714, star 2 is VIRAC2 13521881026985. Every brightness is relative to other stars in the same image.
Exit code 0 only if all quoted values are reproduced.   python3 verify.py"""
import csv, math, sys
from pathlib import Path
from statistics import median

HERE = Path(__file__).resolve().parent
bad = 0
LAW = 1.84            # dust near the Galactic Centre: A(H)/A(Ks), Nogueras-Lara et al. 2020


def rows(name):
    with open(HERE / name, newline="") as f:
        return list(csv.DictReader(f))


def check(label, value, lo, hi, unit=""):
    global bad
    ok = lo <= value <= hi
    bad += not ok
    print(f"{'ok  ' if ok else 'FAIL'} {label}: {value:.2f}{unit}  (expected {lo} to {hi})")
    return value


def mad(v):
    m = median(v)
    return 1.48 * median(abs(x - m) for x in v)


def line(x, y):
    """Straight line: slope and value at 0."""
    mx, my = sum(x) / len(x), sum(y) / len(y)
    b = sum((a - mx) * (c - my) for a, c in zip(x, y)) / sum((a - mx) ** 2 for a in x)
    return b, my - b * mx


def clipped(pairs, at, clip=3.0):
    """Straight line with outliers removed: value at `at`, scatter, slope, number of stars, error of the slope."""
    q = list(pairs)
    for _ in range(12):
        mx, my = sum(x for x, _ in q) / len(q), sum(y for _, y in q) / len(q)
        sxx = sum((x - mx) ** 2 for x, _ in q)
        b = sum((x - mx) * (y - my) for x, y in q) / sxx
        s = mad([y - my - b * (x - mx) for x, y in q])
        q = [(x, y) for x, y in pairs if abs(y - my - b * (x - mx)) < clip * s]
    return my + b * (at - mx), s, b, len(q), s / sxx ** 0.5


mag = lambda f: -2.5 * math.log10(f)
lost = lambda d: 100 * (1 - 10 ** (-0.4 * d))
num = lambda s: float(s) if s else math.nan
VISTA = [{**r, "year": 2000 + (float(r["mjd"]) - 51544.5) / 365.25, "m": float(r["mag"]), "blur": float(r["seeing_arcsec"])} for r in rows("vista_points.csv")]
LC = {}               # what the light curve in light_curves.csv must contain


def star1():
    T = {r["star_id"]: {k: num(v) for k, v in r.items() if k != "star_id"} for r in rows("star1_neighbours.csv")}
    S, N = T["STAR"], T["NEIGHBOUR"]
    U = [t for k, t in T.items() if k not in ("STAR", "NEIGHBOUR")]
    H0, K0 = S["vlt_H"], S["vlt_Ks"]
    hk0 = H0 - K0
    print(f"{len(U)} neighbours; the star in the VLT survey: H {H0:.2f}, Ks {K0:.2f}")
    hk = lambda t: t["vlt_H"] - t["vlt_Ks"]
    jw = lambda t: t["jwst_f212n_20sep"] - t["jwst_f480m_20sep"]
    J, R8, R19 = "jwst_f212n_20sep", "roman_f213_8oct", "roman_f213_19oct"
    near, slope = [], {}

    def pairs(x, y):
        return [(a, b) for a, b in ((x(t), y(t)) for t in U) if a == a and b == b]

    def on_vlt(col, band):
        z, s, b, n, _ = clipped(pairs(hk, lambda t: t[band] - t[col]), hk0)
        zn = clipped(pairs(hk, lambda t: t[band] - t[col]), hk(N))[0]
        plain = median(b for _, b in pairs(hk, lambda t: t[band] - t[col]))
        print(f"     {col} on the VLT scale: {n} stars, scatter {s:.2f}, slope with colour {b:+.3f}; neighbour star {N[col] + zn:.2f} (VLT {N[band]:.2f}); without the colour term the star has {S[col] + plain:.2f}")
        slope[col] = b
        if band == "vlt_Ks":
            near.append(N[col] + zn - N[band])
            check("     the colour term changes the star by", z - plain, -0.08, 0.08, " mag")
        return S[col] + z

    webb = check("JWST, 20 September, Ks scale", on_vlt(J, "vlt_Ks"), 16.6, 16.8)
    k8 = [check("Roman, 8 October, combined image, Ks scale", on_vlt(R8, "vlt_Ks"), 15.5, 15.65)]
    k19 = [check("Roman, 19 October, combined image, Ks scale", on_vlt(R19, "vlt_Ks"), 15.2, 15.4)]
    h12 = [check("Roman, 12 October, combined image, H scale", on_vlt("roman_f158_12oct", "vlt_H"), 18.25, 18.5)]

    E = {}            # Roman's single exposures
    for r in rows("star1_roman_exposures.csv"):
        E.setdefault((r["filter"], r["start"], r["exposure"], r["detector"]), {})[r["star_id"]] = float(r["mag_ab"])
    for key, m in sorted(E.items()):
        band = {"F213": "vlt_Ks", "F158": "vlt_H"}.get(key[0])
        if not band:
            continue
        z, s, b, n, _ = clipped([(hk(T[i]), T[i][band] - v) for i, v in m.items() if i not in ("STAR", "NEIGHBOUR") and T[i]["vlt_H"] == T[i]["vlt_H"]], hk0)
        v = m["STAR"] + z
        print(f"     {key[0]} {key[1]} exposure {key[2]} {key[3]}: {n} stars, scatter {s:.2f}, star {v:.2f}, neighbour star {m['NEIGHBOUR'] + z:.2f}")
        (h12 if band == "vlt_H" else k8 if "10-08" in key[1] else k19).append(v)
    K8 = check("Roman, 8 October, mean", sum(k8) / len(k8), 15.5, 15.7)
    K19 = check("Roman, 19 October, mean", sum(k19) / len(k19), 15.2, 15.4)
    H12 = check("Roman, 12 October at 1.6 µm, mean", sum(h12) / len(h12), 18.2, 18.5)
    check("close neighbour, largest distance from its VLT level at 2.1 µm", max(map(abs, near)), 0, 0.15, " mag")
    deep = check("loss at 2.1 µm in September", webb - K0, 2.0, 2.15, " mag")
    check("share of the light lost in September", lost(deep), 84, 87, " %")
    l8 = check("loss at 2.1 µm on 8 October", K8 - K0, 0.85, 1.05, " mag")
    l19 = check("loss at 2.1 µm on 19 October", K19 - K0, 0.6, 0.8, " mag")
    lh = check("loss at 1.6 µm on 12 October", H12 - H0, 0.9, 1.3, " mag")
    gain = check("rise from 20 September to 8 October", webb - K8, 1.0, 1.2, " mag")
    check("rise from 20 September to 19 October", webb - K19, 1.3, 1.5, " mag")
    like = [t["vlt_Ks"] - t[R8] for t in U if 13.6 < t["vlt_Ks"] < 15.6 and t[R8] == t[R8]]
    m = median(like)
    print(f"     neighbours of similar VLT brightness: {len(like)}, fainter in Roman by 0.9 mag or more: {sum(x - m <= -0.9 for x in like)}")

    def change(a, b):
        d = {i: E[b][i] - E[a][i] for i in E[a] if i in E[b]}
        o = [v for i, v in d.items() if i not in ("STAR", "NEIGHBOUR") and T[i][J] < 17.7]
        m = median(o)
        print(f"     {a[0]} {a[1][:10]} exposure {a[2]} to {b[1][:10]} exposure {b[2]}: {len(o)} stars, scatter {mad(o):.3f}; star {d['STAR'] - m:+.2f}, neighbour star {d['NEIGHBOUR'] - m:+.2f}")
        f = lambda key, i, z=0.0: 10 ** (-0.4 * (E[key][i] - z))
        grow = f(b, "STAR", m) + f(b, "NEIGHBOUR", m) - f(a, "STAR") - f(a, "NEIGHBOUR")      # light gained by both stars together
        check("     rise of the star if the neighbour was steady", 2.5 * math.log10(1 + grow / f(a, "STAR")), 0.0, 0.3, " mag")
        return d["STAR"] - m

    late = [k for k in E if k[1] > "2026-10-15"]
    for f, days in (("F213", "8 to 19"), ("F184", "7 to 20")):
        for v in [change(a, b) for b in late if b[0] == f for a in sorted(E) if a[0] == f and a[1] < "2026-10-15"]:
            check(f"Roman alone, {days} October ({f})", -v, 0.15, 0.35, " mag")

    # do the filters F212N (JWST) and F213 (Roman) differ for red stars?
    for name, x, at in (("H-Ks before the dip", hk, hk0), ("H-Ks with September's dust added", hk, hk0 + (LAW - 1) * deep), ("2.1 minus 4.8 µm in September", jw, jw(S))):
        p = pairs(x, lambda t: t[R8] - t[J])
        v, s, b, n, eb = clipped(p, at)
        mid = clipped(p, median(a for a, _ in p))[0]
        check(f"filter effect at the star's {name} ({at:.2f}; {n} stars, slope {b:+.3f} ± {eb:.3f})", v - mid, -0.08, 0.08, " mag")
    filter_slope = b

    X = {}            # JWST's six single exposures
    for r in rows("star1_jwst_exposures.csv"):
        if r["flux"]:
            X.setdefault((r["filter"], int(r["exposure"])), {})[r["star_id"]] = float(r["flux"])
    for f in ("F212N", "F480M"):
        for e in range(1, 7):
            a, b = X[(f, 0)], X[(f, e)]
            if "STAR" not in b:
                print(f"     {f} exposure {e}: bad pixels at the star, not used")
                continue
            o = [mag(b[i] / a[i]) for i in b if i in a and i not in ("STAR", "NEIGHBOUR")]
            check(f"{f} exposure {e}, star against the combined image ({len(o)} stars, scatter {mad(o):.3f})", mag(b["STAR"] / a["STAR"]) - median(o), -0.05, 0.05, " mag")

    # colours and dust
    e = LAW - 1
    n48, s48, b48, c48, _ = clipped(pairs(hk, jw), hk0)
    n18, s18, b18, c18, _ = clipped(pairs(hk, lambda t: t["roman_f184_7oct"] - t[R8]), hk0)
    print(f"     normal colours for H-Ks {hk0:.2f}: 2.1 minus 4.8 µm {n48:.2f} (scatter {s48:.2f}, {c48} stars), 1.8 minus 2.1 µm {n18:.2f} (scatter {s18:.2f}, {c18} stars)")
    red48 = check("September: 2.1 minus 4.8 µm redder than normal by", jw(S) - n48, 1.2, 1.45, " mag")
    check("     expected from the dust", b48 * e * deep, 1.1, 1.3, " mag")
    now, now2 = S["roman_f184_7oct"] - S[R8], S["roman_f184_20oct"] - S[R19]
    check("7 and 8 October: 1.8 minus 2.1 µm redder than normal by", now - n18, 0.2, 0.3, " mag")
    check("     expected from the dust", b18 * e * l8, 0.28, 0.4, " mag")
    n18b = clipped(pairs(hk, lambda t: t["roman_f184_20oct"] - t[R19]), hk0)[0]
    check("19 and 20 October: 1.8 minus 2.1 µm redder than normal by", now2 - n18b, 0.2, 0.35, " mag")
    check("     expected from the dust", b18 * e * l19, 0.2, 0.3, " mag")
    p, sp, bp, np_, _ = clipped(pairs(jw, lambda t: t["roman_f184_7oct"] - t[R8]), jw(S))
    check(f"7 and 8 October: bluer than September's colour predicts by ({np_} stars, scatter {sp:.2f})", p - now, 0.4, 0.6, " mag")
    check("     expected from clearing dust", b18 * e * gain, 0.36, 0.5, " mag")
    red = [t for t in U if jw(t) > 2.6 and t["roman_f184_7oct"] == t["roman_f184_7oct"] and t[R8] == t[R8]]
    print(f"     but only {len(red)} neighbours are redder than 2.6 between 2.1 and 4.8 µm, and their 1.8 minus 2.1 µm colours run from {min(t['roman_f184_7oct'] - t[R8] for t in red):.1f} to {max(t['roman_f184_7oct'] - t[R8] for t in red):.1f}")
    tw = [t for t in U if abs(hk(t) - hk0) < 0.3 and jw(t) == jw(t)]
    print(f"     {len(tw)} neighbours had the star's former H-Ks within 0.3; {sum(jw(t) >= 3 for t in tw)} of them are as red as 3.0 between 2.1 and 4.8 µm (the star: {jw(S):.2f})")
    k12 = K8 + (K19 - K8) * 4.2 / 10.9 - K0
    check("loss at 1.6 µm divided by loss at 2.1 µm, 12 October", lh / k12, 1.0, 1.6)
    check("loss at 1.6 µm expected from dust, 12 October", LAW * k12, 1.45, 1.6, " mag")

    # VISTA: star and neighbour together
    V = [x for x in VISTA if x["star"] == "1" and x["band"] == "Ks"]
    sharp = [x for x in V if x["blur"] <= 0.8]
    yr = {y: round(median(x["m"] for x in sharp if int(x["year"]) == y), 2) for y in sorted({int(x["year"]) for x in sharp})}
    print(f"VISTA: {len(V)} points, {len(sharp)} on nights of 0.8 arcsec or sharper; yearly medians {yr}")
    v = check("median, sharp nights", median(x["m"] for x in sharp), 14.3, 14.45)
    check("median, nights blurred to 1 arcsec or more", median(x["m"] for x in V if x["blur"] >= 1), 14.15, 14.25)
    both = mag(10 ** (-0.4 * K0) + 10 ** (-0.4 * N["vlt_Ks"]))
    check("the two stars added up, VLT", both, 14.15, 14.25)
    check("our star alone on sharp nights, if VISTA counts all the neighbour's light", mag(10 ** (-0.4 * v) - 10 ** (-0.4 * N["vlt_Ks"])), 14.8, 14.95)
    may = [x for x in sharp if 2018.39 < x["year"] < 2018.41]
    norm = median(x["m"] for x in V if x["year"] > 2017.4)
    for x in may:
        check(f"26 May 2018: fainter than usual by (neighbours {x['neighbours']}, scatter {x['neighbours_scatter']}, as faint: {x['neighbours_fainter_by_0p28']})", x["m"] - norm - float(x["neighbours_offset"]), 0.25, 0.4, " mag")
    d = sum(x["m"] for x in may) / len(may) - norm
    share = 10 ** (-0.4 * K0) / (10 ** (-0.4 * K0) + 10 ** (-0.4 * N["vlt_Ks"]))
    check("     if this was our star alone, it was fainter by", mag(1 - (1 - 10 ** (-0.4 * d)) / share), 0.4, 0.7, " mag")

    # brightness before the dip, corrected for dust
    ak = (hk0 - 0.25) / e
    check("dust in front before the dip, at Ks", ak, 2.6, 3.0, " mag")
    mk = check("absolute Ks at 8.2 kpc", K0 - ak - 5 * math.log10(820), -2.9, -2.5)
    mira = check("Mira of 100 days (Whitelock et al. 2008), brighter by", mk - (-3.51 * (2 - 2.38) - 7.25), 2.9, 3.5, " mag")
    LC.update({("1", "VLT", "Ks"): K0, ("1", "VLT", "H"): H0, ("1", "JWST", "2026-09-20"): webb, ("1", "Roman", "2026-10-08"): K8, ("1", "Roman", "2026-10-19"): K19, ("1", "Roman", "2026-10-12"): H12})
    return dict(K0=K0, deep=deep, webb=webb, k8=K8, gain=gain, red48=red48, slope48=b48, normal48=n48, hk0=hk0, filter_slope=filter_slope,
                k19=K19, loss_h=lh, dust_h=LAW * k12, mira=mira, slope=(slope[J], slope[R8]), apart=S["nearest_arcsec"])


def star2():
    im = {}
    for r in rows("star2_measurements.csv"):
        im.setdefault((r["filter"], r["date"]), {})[r["star_id"]] = r
    F = lambda key, s="STAR": float(im[key][s]["flux"])
    first = next(iter(im.values()))["STAR"]
    H0, K0 = float(first["gns_H"]), float(first["gns_Ks"])         # GALACTICNUCLEUS, the star before the dimming
    near0 = float(next(iter(im.values()))["NEIGHBOUR"]["gns_Ks"])
    print(f"the star in the VLT survey: H {H0:.2f}, Ks {K0:.2f}")

    v = [x for x in VISTA if x["star"] == "2"]                     # VISTA: star and its close neighbour together
    ks = [x for x in v if x["band"] == "Ks"]
    print(f"VISTA: {len(ks)} Ks points, {min(x['year'] for x in ks):.1f} to {max(x['year'] for x in ks):.1f}, range {min(x['m'] for x in ks):.2f} to {max(x['m'] for x in ks):.2f}")
    check("full spread", max(x["m"] for x in ks) - min(x["m"] for x in ks), 0.65, 0.72, " mag")
    sharp, blurred = [x for x in ks if x["blur"] <= 0.75], [x for x in ks if x["blur"] >= 0.95]
    check(f"median on sharp nights ({len(sharp)} points)", median(x["m"] for x in sharp), 13.35, 13.45)
    check(f"median on blurred nights ({len(blurred)} points)", median(x["m"] for x in blurred), 12.95, 13.05)
    yr = {y: median(x["m"] for x in sharp if int(x["year"]) == y) for y in sorted({int(x["year"]) for x in sharp})}
    print("     yearly medians, sharp nights:", {y: round(m, 2) for y, m in yr.items()})
    check("faintest minus brightest sharp year", max(yr.values()) - min(yr.values()), 0.2, 0.3, " mag")
    check("VISTA H, March 2019", median(x["m"] for x in v if x["band"] == "H" and x["year"] > 2019), 16.1, 16.2)
    check("VISTA H, all years, median", median(x["m"] for x in v if x["band"] == "H"), 16.0, 16.1)

    def scale(key, band, faint=17.6):
        z = []
        for s, r in im[key].items():
            if s in ("STAR", "NEIGHBOUR") or not r["gns_H"] or not r["gns_Ks"] or float(r["nearest_arcsec"]) <= 0.25:
                continue
            h, k = float(r["gns_H"]), float(r["gns_Ks"])
            if r["flux_err"] and float(r["flux"]) < 15 * float(r["flux_err"]):
                continue
            if (h if band == "H" else k) < (faint if band == "H" else 16.0):
                z.append(((h if band == "H" else k) - mag(float(r["flux"])), h - k))
        return median(a for a, _ in z), mad([a for a, _ in z]), z

    got, near, own, Z = {}, [], {}, {}
    for key, lo, hi in ((("F212N", "2024-08-13T18:09"), 13.3, 13.55), (("F212N", "2026-09-19T15:16"), 15.45, 15.65), (("F212N", "2026-09-20T21:20"), 15.5, 15.7),
                        (("F213", "2026-09-30T03:51"), 15.0, 15.2), (("F213", "2026-10-08T02:01"), 14.65, 14.8), (("F213", "2026-10-19T22:43"), 14.65, 14.8)):
        m, s, z = scale(key, "Ks")
        got[key] = check(f"{key[0]} {key[1][:10]} on the Ks scale ({len(z)} stars, scatter {s:.2f})", m + mag(F(key)), lo, hi)
        near.append(m + mag(F(key, "NEIGHBOUR")) - near0)
        b, a = line([x[1] for x in z], [x[0] for x in z])
        own[key], Z[key] = check("     a colour term would change the star by", a + b * (H0 - K0) - m, -0.2, 0.05, " mag"), z
    check("close neighbour, largest distance from its VLT level at 2.1 µm", max(map(abs, near)), 0, 0.15, " mag")

    def change(a, b):
        """Change between two images in the same filter, against the same stars."""
        d = [mag(float(im[b][s]["flux"]) / float(r["flux"])) for s, r in im[a].items() if s in im[b] and s not in ("STAR", "NEIGHBOUR") and float(r["nearest_arcsec"]) > 0.2
             and all(not x["flux_err"] or float(x["flux"]) > 15 * float(x["flux_err"]) for x in (r, im[b][s]))]
        m = median(d)
        star, close = mag(F(b) / F(a)) - m, mag(F(b, "NEIGHBOUR") / F(a, "NEIGHBOUR")) - m
        print(f"     {a[0]} {a[1][:10]} to {b[1][:10]}: star {star:+.3f}, {len(d)} stars scatter {mad(d):.3f}, largest {max(abs(x - m) for x in d):.2f}; star 0.37 arcsec away {close:+.3f}")
        return star, close

    j24, j19, j20 = ("F212N", "2024-08-13T18:09"), ("F212N", "2026-09-19T15:16"), ("F212N", "2026-09-20T21:20")
    r30, r08, r19 = ("F213", "2026-09-30T03:51"), ("F213", "2026-10-08T02:01"), ("F213", "2026-10-19T22:43")
    check("JWST, August 2024 to 19 September 2026", change(j24, j19)[0], 2.05, 2.2, " mag")
    deep = check("JWST, August 2024 to 20 September 2026", change(j24, j20)[0], 2.1, 2.25, " mag")
    check("share of the light lost", lost(deep), 85, 88, " %")
    dvlt = check("loss on 20 September against the VLT survey", got[j20] - K0, 2.05, 2.2, " mag")
    check("share of the light lost against the VLT survey", lost(dvlt), 84, 88, " %")
    change(j19, j20)
    gain = check("rise from 20 September (JWST) to 8 October (Roman)", got[j20] - got[r08], 0.9, 1.0, " mag")
    check("rise from 20 September (JWST) to 30 September (Roman)", got[j20] - got[r30], 0.45, 0.65, " mag")
    check("loss on 30 September", got[r30] - K0, 1.5, 1.7, " mag")
    rise = change(r30, r08)
    check("Roman alone, rise from 30 September to 8 October", -rise[0], 0.36, 0.44, " mag")
    check("the same for the star 0.37 arcsec away", rise[1], -0.06, 0.06, " mag")
    c = [(float(r["gns_H"]) - float(r["gns_Ks"]), mag(float(im[r08][s]["flux"]) / float(r["flux"]))) for s, r in im[r30].items() if s in im[r08] and s not in ("STAR", "NEIGHBOUR") and r["gns_H"] and r["gns_Ks"]
         and float(r["nearest_arcsec"]) > 0.2 and all(float(x["flux"]) > 15 * float(x["flux_err"]) for x in (r, im[r08][s]))]
    check(f"does the change of {len(c)} neighbours depend on their colour", line([x[0] for x in c], [x[1] for x in c])[0], -0.05, 0.05, " mag per mag")
    check("Roman, 8 to 19 October", change(r08, r19)[0], -0.06, 0.06, " mag")
    check("Roman F184, 7 to 20 October", change(("F184", "2026-10-07T23:32"), ("F184", "2026-10-20T00:42"))[0], 0.0, 0.1, " mag")

    # do the filters F212N (JWST) and F213 (Roman) differ for red stars?
    p = [(mag(float(im[j20][s]["flux"]) / float(im[("F480M", j20[1])][s]["flux"])), mag(float(im[r30][s]["flux"]) / float(im[j20][s]["flux"])))
         for s in im[r30] if s in im[j20] and s in im[("F480M", j20[1])] and s not in ("STAR", "NEIGHBOUR") and float(im[r30][s]["nearest_arcsec"]) > 0.2 and float(im[r30][s]["flux"]) > 15 * float(im[r30][s]["flux_err"])]
    m = median(b for _, b in p)
    p = [x for x in p if abs(x[1] - m) < 0.25]
    b, a = line([x[0] for x in p], [x[1] for x in p])
    sc = (sum((y - a - b * x) ** 2 for x, y in p) / (len(p) - 2)) ** 0.5
    eb = sc / sum((x - sum(q[0] for q in p) / len(p)) ** 2 for x, _ in p) ** 0.5
    extra = mag(F(j20) / F(("F480M", j20[1]))) - median(x[0] for x in p)
    print(f"     F213 minus F212N changes by {b:+.3f} ± {eb:.3f} mag per magnitude of colour ({len(p)} stars); the star is {extra:.2f} mag redder than their median")
    check("largest filter effect for the star (2 sigma)", (abs(b) + 2 * eb) * extra, 0.0, 0.25, " mag")

    # colour in the dip
    lost_k = check("loss at 2.1 µm in October", median([got[r08], got[r19]]) - K0, 1.1, 1.25, " mag")
    check("loss at 1.6 µm expected from dust, 12 October", LAW * lost_k, 2.1, 2.3, " mag")
    f158, seen = ("F158", "2026-10-12T07:21"), []
    for faint in (17.6, 18.5, 19.5):                               # three choices of neighbours; the entry says 2.2 ± 0.2 mag, ratio 1.8 ± 0.2
        m, s, z = scale(f158, "H", faint)
        b, a = line([x[1] for x in z], [x[0] for x in z])
        for how, zero in (("median", m), ("at the star's former colour", a + b * (H0 - K0))):
            h = zero + mag(F(f158))
            seen.append(h)
            check(f"loss at 1.6 µm in October, {len(z)} stars, scatter {s:.2f}, {how} (H {h:.2f})", h - H0, 2.0, 2.4, " mag")
            check("     its ratio to the loss at 2.1 µm", (h - H0) / lost_k, 1.6, 2.0)
    for d in ("2026-10-07T23:32", "2026-10-20T00:42"):             # F184 lies between H and Ks: scale for the star's former colour
        m, s, z = scale(("F184", d), "Ks")
        b, a = line([x[1] for x in z], [x[0] for x in z])
        check(f"loss in F184, {d[:10]}", a + b * (H0 - K0) + mag(F(("F184", d))) - K0, 1.5, 1.8, " mag")
    slope = math.log(LAW) / math.log(2.15 / 1.65)                  # dust law as a power law through its H to Ks ratio
    check("the same from the dust law at 1.85 µm", lost_k * (2.15 / 1.85) ** slope, 1.6, 1.75, " mag")
    q = [(float(r["gns_H"]) - float(r["gns_Ks"]), float(r["jwst_f212n"]) - float(r["jwst_f480m"])) for r in rows("star2_colour_stars.csv")]
    for _ in range(4):
        b, a = line([x[0] for x in q], [x[1] for x in q])
        d = [y - a - b * x for x, y in q]
        w = mad(d)
        q = [x for x, e in zip(q, d) if abs(e) < 3 * w]
    red = [y for x, y in q if 2.6 < x < 3.1]
    print(f"     2.1 minus 4.8 µm colour from H-Ks: {b:.2f} (H-Ks) + {a:.2f}, {len(q)} stars, scatter {mad([y - a - b * x for x, y in q]):.2f}; {len(red)} stars as red as ours: median {median(red):.2f}")
    normal = check("colour expected from H-Ks before the dimming", a + b * (H0 - K0), 2.0, 2.2)
    table, seen48 = [{k: float(v) for k, v in r.items()} for r in rows("star2_colour_stars.csv")], {}
    for filt, column in (("F212N", "jwst_f212n"), ("F480M", "jwst_f480m")):      # the star on 20 September 2026 in the units of star2_colour_stars.csv, through the stars in both tables
        d = [x[column] - mag(float(r["flux"])) for s, r in im[(filt, j20[1])].items() if s not in ("STAR", "NEIGHBOUR") for x in table
             if math.hypot(x["dE_arcsec"] - float(r["dE_arcsec"]), x["dN_arcsec"] - float(r["dN_arcsec"])) < 0.08]
        seen48[filt] = median(d) + mag(F((filt, j20[1])))
        print(f"     {filt}, 20 September: {seen48[filt]:.2f} from {len(d)} common stars, scatter {mad(d):.3f}")
    now = check("colour in the dip", seen48["F212N"] - seen48["F480M"], 3.55, 3.7)
    red48 = check("September: 2.1 minus 4.8 µm redder than normal by", now - normal, 1.35, 1.6, " mag")
    check("estimated loss at 4.8 µm in September", deep - red48, 0.5, 0.85, " mag")

    mo, t = rows("star2_motion.csv"), 2.105                        # the same star?
    dif = [(r["hubble_name"], float(r["jwst_moved_E_mas"]) - t * float(r["hubble_pmE_masyr"]), float(r["jwst_moved_N_mas"]) - t * float(r["hubble_pmN_masyr"])) for r in mo]
    o = [x for x in dif if x[0] != "Q0003641"]
    me, mn = median(x[1] for x in o), median(x[2] for x in o)
    st = [x for x in dif if x[0] == "Q0003641"][0]
    print(f"     {len(o)} stars with Hubble motions: scatter {mad([x[1] for x in o]):.1f} and {mad([x[2] for x in o]):.1f} milliarcsec")
    check("star against its Hubble motion, 2024 to 2026", math.hypot(st[1] - me, st[2] - mn), 0, 3, " milliarcsec")

    ak = (H0 - K0 - 0.25) / (LAW - 1)                              # brightness before the dip, corrected for dust
    check("dust in front before the dimming, at Ks", ak, 2.9, 3.2, " mag")
    mk = check("absolute Ks at 8.2 kpc", K0 - ak - 5 * math.log10(820), -4.3, -3.9)
    mira = check("Mira of 100 days (Whitelock et al. 2008), brighter by", mk - (-3.51 * (2 - 2.38) - 7.25), 1.6, 2.2, " mag")
    LC.update({("2", "VLT", "Ks"): K0, ("2", "VLT", "H"): H0, ("2", "JWST", "2024-08-13"): got[j24], ("2", "JWST", "2026-09-19"): got[j19], ("2", "JWST", "2026-09-20"): got[j20],
               ("2", "Roman", "2026-09-30"): got[r30], ("2", "Roman", "2026-10-08"): got[r08], ("2", "Roman", "2026-10-19"): got[r19], ("2", "Roman", "2026-10-12"): median(seen)})
    return dict(K0=K0, deep=deep, webb=got[j20], k8=got[r08], gain=gain, red48=red48, slope48=b, normal48=normal, hk0=H0 - K0, colour=now,
                k24=got[j24], k30=got[r30], k19=got[r19], rise=-rise[0], dust_h=LAW * lost_k, mira=mira, gain_own=gain + own[j20] - own[r08], Z=(Z[j20], Z[r08]), apart=float(first["nearest_arcsec"]))


def pair(a, b):
    ra1, de1, ra2, de2 = 266.47359, -28.76572, 266.57235, -28.83002
    apart = check("distance between the two stars", 60 * math.hypot((ra2 - ra1) * math.cos(math.radians(28.798)), de2 - de1), 6.4, 6.6, " arcmin")
    check("difference in depth in September", b["webb"] - b["K0"] - a["deep"], -0.15, 0.15, " mag")
    check("difference in the rise from 20 September to 8 October", a["gain"] - b["gain"], 0.0, 0.3, " mag")
    shift = [median(m - k * c for m, c in z) + k * b["hk0"] - median(m for m, _ in z) for z, k in zip(b["Z"], a["slope"])]
    check("star 2's rise with the colour slopes measured around star 1", b["gain"] + shift[0] - shift[1], 0.9, 1.0, " mag")
    check("star 2's rise with a colour line through its own few neighbours", b["gain_own"], 0.75, 0.9, " mag")
    dust = []
    for n, s in (("star 1", a), ("star 2", b)):
        for who, sl in (("star 1's", a["slope48"]), ("star 2's", b["slope48"])):
            dust.append(check(f"{n}: 2.1 minus 4.8 µm reddening expected from dust of September's depth, slope of {who} neighbours", sl * (LAW - 1) * s["deep"], 0.95, 1.25, " mag"))
    check("star 2's normal 2.1 minus 4.8 µm colour from star 1's neighbours", a["normal48"] + a["slope48"] * (b["hk0"] - a["hk0"]), 2.1, 2.25)
    check("filter effect for star 2 with the slope measured around star 1", a["filter_slope"] * (b["colour"] - 1.5), -0.1, 0.0, " mag")
    n = 0
    for r in rows("light_curves.csv"):
        key = (r["star"], r["telescope"], r["band"] if r["telescope"] == "VLT" else r["date"])
        n += 1
        check(f"light_curves.csv, star {key[0]}, {key[1]}, {key[2]}: table minus measurement", float(r["mag"]) - LC.pop(key), -0.006, 0.006, " mag")
        if r["percent_of_former_light"]:
            check("     percent of the former light", float(r["percent_of_former_light"]) - 10 ** (0.4 * ((a if key[0] == "1" else b)["K0"] - float(r["mag"]))) * 100, -1, 1, " %")
    check("rows of light_curves.csv missing", len(LC), 0, 0)
    text(a, b, apart, dust)


def text(a, b, apart, dust):
    """Does the entry quote these numbers? Builds each phrase from the values computed above and looks for it in the entry, if that lies in its usual place."""
    global bad
    entry = HERE.parents[1] / f"{HERE.name}.md"
    if not entry.is_file():
        print("the entry is not here: its text was not tested")
        return
    words = entry.read_text(encoding="utf-8")
    da, db = a["webb"] - a["K0"], b["webb"] - b["K0"]             # losses in September
    left = lambda m, s: 100 * 10 ** (-0.4 * (m - s["K0"]))
    for phrase in (
            f"both were about {da:.1f} mag fainter", f"both were about {db:.1f} mag below normal", f"({lost(da):.0f} and {lost(db):.0f}% of the light gone)",
            f"still {a['k8'] - a['K0']:.1f} and {b['k8'] - b['K0']:.1f} mag fainter in Roman's of 8 October",
            f"Ks {a['K0']:.1f} before; {a['webb']:.1f} on 20 September, {a['k8']:.1f} on 8 October, {a['k19']:.1f} on 19 October 2026",
            f"Ks {b['K0']:.1f} before; {b['webb']:.1f} on 20 September, {b['k30']:.1f} on 30 September, {b['k8']:.1f} on 8 and 19 October 2026",
            f"{left(a['webb'], a):.0f} and {left(b['webb'], b):.0f}% (JWST), then {left(a['k8'], a):.0f} and {left(b['k8'], b):.0f}% (Roman, 8 October)",
            f"| Before 2019, ESO's Very Large Telescope | {a['K0']:.1f} | {b['K0']:.1f} |", f"| August 2024, JWST | not observed | {b['k24']:.1f} |",
            f"| 20 September 2026, JWST | {a['webb']:.1f} | {b['webb']:.1f} |", f"| 30 September, Roman | between detectors | {b['k30']:.1f} |",
            f"| 8 October, Roman | {a['k8']:.1f} | {b['k8']:.1f} |", f"| 19 October, Roman | {a['k19']:.1f} | {b['k19']:.1f} |",
            f"star 1 had gained {a['gain']:.1f} mag and star 2 {(b['gain'] + b['gain_own']) / 2:.1f} (± 0.1",
            f"by {a['red48']:.2f} and {b['red48']:.1f} mag (± 0.2)", f"dust should give {min(dust):.1f} to {max(dust):.1f}",
            f"{b['rise']:.2f} ± 0.04 mag from 30 September to 8 October", f"Lost at 1.6 µm: {a['loss_h']:.1f} ± 0.2 and 2.2 ± 0.2 mag",
            f"should give {a['dust_h']:.1f} and {b['dust_h']:.1f} (± 0.2)", "star 2 had lost 2.2 mag on 12 October", "only 0.1 to 0.3 mag after 8 October", "both neighbours stayed within 0.15 mag", "only about 15% of their former",
            f"star 1 had lost {a['loss_h']:.1f}, less than the {a['dust_h']:.1f} expected (all ± 0.2)",
            f"{a['mira']:.0f} and {b['mira']:.0f} mag too faint for Miras", f"the {a['k19'] - a['K0']:.1f} mag still missing on 19 October",
            f"star 2, {apart:.1f} arcminutes away", f"{a['apart']:.2f} or {b['apart']:.2f} arcseconds away; both"):
        ok = phrase in words
        bad += not ok
        print(f"{'ok  ' if ok else 'FAIL'} in the entry: {phrase}")


if __name__ == "__main__":
    print("== STAR 1: VIRAC2 13513688002714")
    one = star1()
    print("\n== STAR 2: VIRAC2 13521881026985")
    two = star2()
    print("\n== THE PAIR")
    pair(one, two)
    print("ALL OK" if not bad else f"{bad} FAILED")
    sys.exit(bool(bad))
