"""Recomputes the numbers quoted in the entry from the tables next to this file. Standard library only, a few seconds.

Exit code 0 only if all quoted values are reproduced."""
import csv, math, sys
from pathlib import Path
from statistics import median, mean, pstdev

HERE = Path(__file__).resolve().parent
STAR_ID = "13521881016575"
bad = 0


def rows(name):
    with open(HERE / name, newline="") as f:
        return list(csv.DictReader(f))


def num(x):
    return float(x) if x not in ("", None) else None


def check(label, value, lo, hi):
    global bad
    ok = lo <= value <= hi
    bad += not ok
    print(f"{'ok  ' if ok else 'FAIL'} {label}: {value:.3f}  (expected {lo} to {hi})")
    return value


def mad(v):
    m = median(v)
    return 1.48 * median(abs(x - m) for x in v)


mag = lambda f: -2.5 * math.log10(f)
year = lambda mjd: 2000 + (mjd - 51544.5) / 365.25

print("1. VISTA, 2010 to 2019")
lc = [(r["band"], year(float(r["mjd"])), float(r["mag"]), float(r["seeing_arcsec"])) for r in rows("vista_points.csv")]
ks = [(y, m, s) for b, y, m, s in lc if b == "Ks"]
check("number of Ks points", len(ks), 239, 239)
check("median, all nights", median(m for _, m, _ in ks), 12.74, 12.76)
check("brightest point, all nights", min(m for _, m, _ in ks), 12.46, 12.48)
faintest = check("faintest point, all nights", max(m for _, m, _ in ks), 12.84, 12.86)
sharp = [(y, m) for y, m, s in ks if s < 0.8]
brightest = check("brightest point, sharp nights (below 0.8 arcsec)", min(m for _, m in sharp), 12.56, 12.58)
yearly = {}
for y, m in sharp:
    yearly.setdefault(int(y), []).append(m)
print("     yearly medians, sharp nights:", {y: round(median(v), 2) for y, v in sorted(yearly.items())})
check("yearly median 2014", median(yearly[2014]), 12.79, 12.81)
check("yearly median 2018", median(yearly[2018]), 12.60, 12.61)
for b, lo, hi in (("J", -0.15, -0.08), ("H", -0.15, -0.08)):
    v = [(y, m) for q, y, m, _ in lc if q == b]
    check(f"{b}, change 2010 to 2019", median(m for y, m in v if int(y) == 2019) - median(m for y, m in v if int(y) == 2010), lo, hi)

print("2. JWST, 2.1 micron, star and VISTA stars within 1 arcminute")
vs = rows("jwst_vista_stars.csv")
star = next(r for r in vs if r["virac2_id"] == STAR_ID)
others = [r for r in vs if r["virac2_id"] != STAR_ID]
OLD, NEW = "jwst_f212n_2024_08_13", ("jwst_f212n_2026_09_19", "jwst_f212n_2026_09_20")
level = {}
for c in (OLD,) + NEW:
    d = [float(r["vista_Ks"]) - num(r[c]) for r in others if num(r[c]) is not None and r["alone"] == "1" and 12.6 <= float(r["vista_Ks"]) <= 14.7]
    m = median(d)
    d = [x for x in d if abs(x - m) < 0.5]
    level[c] = num(star[c]) + median(d)
    print(f"     {c}: {level[c]:.2f} on the VISTA Ks scale ({len(d)} stars, scatter {mad(d):.2f})")
check("August 2024, VISTA scale", level[OLD], 12.0, 12.06)
check("19 September 2026, VISTA scale", level[NEW[0]], 13.36, 13.42)
check("20 September 2026, VISTA scale", level[NEW[1]], 13.34, 13.40)
catalogue = []
for c in NEW:
    ch = [num(r[c]) - num(r[OLD]) for r in others if num(r[c]) is not None and num(r[OLD]) is not None and float(r["vista_Ks"]) <= 13.4]
    check(f"{c}: median change of {len(ch)} VISTA stars of Ks 11.9 to 13.4", median(ch), -0.01, 0.01)
    print(f"     their scatter: {mad(ch):.2f}")
    ch = [num(r[c]) - num(r[OLD]) for r in others if num(r[c]) is not None and num(r[OLD]) is not None and 12.6 <= num(r[OLD]) < 13.2]
    check(f"     median change of the {len(ch)} stars as bright as the star was in 2024", median(ch), -0.04, 0.04)
    catalogue.append(num(star[c]) - num(star[OLD]))
    check("change of the star, catalogue magnitudes", catalogue[-1], 1.32, 1.37)

print("3. JWST, exposure by exposure")
ex = {}
for r in rows("jwst_exposures.csv"):
    ex.setdefault(r["exposure"], {})[r["star_id"]] = (float(r["flux"]), float(r["ring_flux"]), r["detector"])


def changes(k):
    ref = {}
    for e, s in ex.items():
        if e.startswith("jw02045"):
            for i, v in s.items():
                ref.setdefault(i, []).append(mag(v[k]))
    ref = {i: median(v) for i, v in ref.items()}
    return {e: mag(s["STAR"][k]) - ref["STAR"] - median(mag(v[k]) - ref[i] for i, v in s.items() if i != "STAR" and i in ref) for e, s in ex.items()}


c = changes(0)
old = [v for e, v in c.items() if e.startswith("jw02045")]
new = [v for e, v in c.items() if e.startswith("jw10678")]
check("exposures in 2024", len(old), 12, 12)
check("exposures in 2026", len(new), 9, 9)
check("largest departure among the 2024 exposures", max(abs(x) for x in old), 0, 0.012)
check("smallest change of the star", min(new), 1.29, 1.32)
check("largest change of the star", max(new), 1.30, 1.33)
for d in ("NRCB1", "NRCA2"):
    check(f"change with detector {d}", median(v for e, v in c.items() if ex[e]["STAR"][2] == d and e.startswith("jw10678")), 1.30, 1.32)
w = changes(1)
check("change in the ring around the core", median(v for e, v in w.items() if e.startswith("jw10678")), 1.25, 1.34)
drop = mean([median(new)] + catalogue)
check("change of the star, mean of the methods", drop, 1.32, 1.34)
check("factor", 10 ** (0.4 * drop), 3.35, 3.45)

print("4. JWST raw reads: the drop is there before any pixel saturates")
raw = rows("jwst_raw_reads.csv")
a = [r for r in raw if r["exposure"].startswith("jw02045")]
b = [r for r in raw if r["exposure"].startswith("jw10678")]
check("2024: highest value of the brightest pixel at the second read (limit about 60000)", max(float(r["brightest_pixel_read2"]) for r in a), 38000, 44000)
SCALE = {"NRCB2": 40.827, "NRCB1": 41.351, "NRCA2": 43.495}
first = lambda q: median(float(r["star_flux_read1to2"]) * SCALE[r["detector"]] for r in q)
check("change from the first read interval alone (not corrected for the detector's slight non-linearity)", -2.5 * math.log10(first(b) / first(a)), 1.22, 1.33)

print("5. Roman against the Very Large Telescope (GALACTICNUCLEUS)")
rs = {}
for r in rows("roman_stars.csv"):
    rs.setdefault((r["filter"], r["date"][:10]), []).append(r)
res = {}
for (f, d), q in sorted(rs.items()):
    band = {"F129": "vlt_J", "F158": "vlt_H", "F184": "vlt_H", "F213": "vlt_Ks"}[f]
    lim = {"vlt_J": 20.5, "vlt_H": 18.5, "vlt_Ks": 16.5}[band]
    s = next(r for r in q if r["star"] == "1")
    hk = float(s["vlt_H"]) - float(s["vlt_Ks"])
    z = [(float(r["vlt_H"]) - float(r["vlt_Ks"]) - hk, float(r[band]) - mag(float(r["flux"]))) for r in q if r["star"] == "0" and num(r[band]) is not None and float(r[band]) < lim]
    for _ in range(4):
        m = median(v for _, v in z)
        sg = mad([v for _, v in z])
        z = [(x, v) for x, v in z if abs(v - m) < max(3.5 * sg, 0.15)]
    mx, my = mean(x for x, _ in z), mean(v for _, v in z)
    slope = sum((x - mx) * (v - my) for x, v in z) / sum((x - mx) ** 2 for x, _ in z)
    zero = my - slope * mx
    sc = mad([v - zero - slope * x for x, v in z])
    now = mag(float(s["flux"])) + zero
    res[(f, d)] = (now, now - float(s[band]))
    print(f"     {f} {d}: {now:.2f} on the {band[4:]} scale, change {now - float(s[band]):+.2f} +- {sc:.2f} ({len(z)} stars, damaged pixels in the core: {s['missing_pixels']})")
check("F213, 30 September", res[("F213", "2026-09-30")][0], 13.33, 13.43)
check("F213, 8 October", res[("F213", "2026-10-08")][0], 13.33, 13.44)
check("F213, 8 October, below the faintest VISTA point", res[("F213", "2026-10-08")][0] - faintest, 0.45, 0.60)
check("change in Ks", res[("F213", "2026-10-08")][1], 0.48, 0.60)
check("change in H (F158)", res[("F158", "2026-10-12")][1], 0.39, 0.50)
check("change in H (F184, 7 October)", res[("F184", "2026-10-07")][1], 0.38, 0.55)
check("change in H (F184, 20 October)", res[("F184", "2026-10-20")][1], 0.42, 0.60)
check("change in J (F129)", res[("F129", "2026-10-12")][1], 0.42, 0.58)
print(f"     ordinary Galactic Centre dust for the same Ks change would give H {0.55 * 1.84:.1f} and J {0.55 * 1.84 * 1.87:.1f}")

print("6. Longer wavelengths, against stars of known colour")
lw = rows("jwst_colours.csv")
s = next(r for r in lw if r["star"] == "1")


def expected(y, n=5):
    """straight line of y(row) against H-Ks for stars standing alone; returns star minus line, scatter, number"""
    z = [(float(r["vlt_H"]) - float(r["vlt_Ks"]), y(r)) for r in lw if r["star"] == "0" and num(r["vlt_H"]) and float(r["vlt_Ks"]) < 15.2 and float(r["nearest_arcsec"]) > 0.3 and y(r) is not None]
    z = [q for q in z if 0.8 <= q[0] <= 3]
    keep = z
    for _ in range(n):
        mx, my = mean(q[0] for q in keep), mean(q[1] for q in keep)
        k = sum((q[0] - mx) * (q[1] - my) for q in keep) / sum((q[0] - mx) ** 2 for q in keep)
        e = lambda q: q[1] - my - k * (q[0] - mx)
        sg = mad([e(q) for q in keep])
        keep = [q for q in keep if abs(e(q)) < 3.5 * max(sg, 0.05)]
    return y(s) - my - k * (float(s["vlt_H"]) - float(s["vlt_Ks"]) - mx), sg, len(keep)


diff = lambda a, b: (lambda r: num(r[a]) - num(r[b]) if num(r[a]) is not None and num(r[b]) is not None else None)
for lab, a, b, lo, hi in (("2.1 micron 2024 against the VLT, brighter by", "vlt_Ks", "f212n_2024", 0.70, 0.82), ("3.2 micron 2024 against the VLT, brighter by", "vlt_Ks", "f323n_2024", 1.10, 1.32), ("3.2 against 2.1 micron, 2024, brighter by", "f212n_2024", "f323n_2024", 0.38, 0.54), ("4.8 against 2.1 micron, 2026, brighter by", "f212n_2026", "f480m_2026", 0.40, 0.56)):
    v, sg, n = expected(diff(a, b))
    check(lab, v, lo, hi)
    print(f"     scatter {sg:.2f}, {n} stars")

print("7. Could an emission line inside the JWST filter do it?")
width = 274  # angstrom, effective width of F212N
need = check("line strength needed for the drop (angstrom)", (10 ** (0.4 * drop) - 1) * width, 600, 700)
check("times the measured Paschen-alpha line (34 angstrom, Dong et al. 2012)", need / 34.0, 17, 21)

print("ALL OK" if not bad else f"{bad} values not reproduced")
sys.exit(1 if bad else 0)
