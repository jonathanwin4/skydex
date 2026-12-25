"""Recomputes the numbers quoted in the entry from the tables next to this file. Standard library only, a few seconds.

Every brightness is relative to other stars in the same image. Exit code 0 only if all quoted values are reproduced."""
import csv, math, sys
from pathlib import Path
from statistics import median

HERE = Path(__file__).resolve().parent
STAR = "13538264018360"
bad = 0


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


mag = lambda f: -2.5 * math.log10(f)

# 1. VISTA, 2010 to 2019
lc = {}
for r in rows("vista_points.csv"):
    y = int(2000 + (float(r["mjd"]) - 51544.5) / 365.25)
    lc.setdefault((r["virac2_id"], r["band"]), []).append((y, float(r["mag"])))
ks = lc[(STAR, "Ks")]
before = median(m for _, m in ks)
yearly = {y: median(m for a, m in ks if a == y) for y in sorted({a for a, _ in ks})}
print("VISTA Ks, yearly medians:", {y: round(m, 2) for y, m in yearly.items()})
check("VISTA Ks, median of all nights", before, 13.12, 13.18)
check("VISTA Ks, brightest year to 2018", min(m for y, m in yearly.items() if y < 2019), 13.0, 13.1)
check("VISTA Ks, faintest year to 2018", max(m for y, m in yearly.items() if y < 2019), 13.25, 13.35)
check("VISTA Ks, March 2019", yearly[2019], 13.48, 13.55)
other = sorted({k[0] for k in lc if k[0] != STAR})


def change(i, band, y0, y1):
    d = lc.get((i, band), [])
    a, b = [m for y, m in d if y == y0], [m for y, m in d if y == y1]
    return median(b) - median(a) if a and b else None


for band, y0 in (("Ks", 2012), ("H", 2010)):
    c = [x for i in other if (x := change(i, band, y0, 2019)) is not None]
    print(f"     {band} change {y0} to 2019: star {change(STAR, band, y0, 2019):+.2f}; {len(c)} neighbours, median {median(c):+.2f}, scatter {mad(c):.2f}, largest {max(c):+.2f}")

# 2. brightness in the space images
img = {r["image"]: r for r in rows("space_measurements.csv")}
cmp_ = {}
for r in rows("comparison_stars.csv"):
    if float(r["flux"]) > 5 * float(r["flux_err"]):
        cmp_.setdefault(r["image"], {})[r["virac2_id"]] = (float(r["flux"]), float(r["vista_H"]), float(r["vista_Ks"]))
flux = lambda im: float(img[im]["flux"])


def zero(im, band):
    z = [(h if band == "H" else k) - mag(f) for f, h, k in cmp_[im].values() if 12.6 <= k <= 14.6]
    m = median(z)
    z = [x for x in z if abs(x - m) < 0.7]
    return median(z), mad(z), len(z)


F213 = {"30 Sep": "v02002001007006", "8 Oct a": "v03009001001018", "8 Oct b": "v03009001001019", "19 Oct": "v05011001001019"}
got = {}
for d, im in F213.items():
    z, s, n = zero(im, "Ks")
    got[d] = z + mag(flux(im))
    print(f"     Roman F213 {d}: {got[d]:.2f} on the VISTA Ks scale ({n} comparison stars, scatter {s:.2f})")
check("Roman F213, 30 September", got["30 Sep"], 17.6, 17.8)
late = median([got["8 Oct a"], got["8 Oct b"], got["19 Oct"]])
check("Roman F213, 8 and 19 October", late, 18.0, 18.2)
check("fade from the VISTA median to October 2026", late - before, 4.8, 5.1, " mag")
check("the same as a factor", 10 ** (0.4 * (late - before)), 80, 105)
z, s, n = zero("v04007001001019", "H")
# noise only: an added star of 10 flux units comes back as 8.2, so the limit is 3 x 1.63 + 1.8 flux units
check("Roman F158 limit on the VISTA H scale, noise only", z + mag(3 * float(img["v04007001001019"]["flux_err"]) + 1.8), 22.5, 22.9)
# with unlisted faint stars: 95% of 40 other places give at most 10.6 flux units; the entry says "about 22"
check("Roman F158 limit with unlisted faint stars", z + mag(10.6), 22.0, 22.4)
z, s, n = zero("jw09257-o001_t001_nircam_clear-f212n", "Ks")
j = check("JWST F212N, September 2025", z + mag(flux("jw09257-o001_t001_nircam_clear-f212n")), 16.8, 17.0)
check("fade from the VISTA median to September 2025", j - before, 3.6, 3.9, " mag")
check("the same as a factor", 10 ** (0.4 * (j - before)), 27, 36)

# 3. JWST to Roman, against stars as faint as the star is now
fn = rows("faint_neighbours.csv")
for im in list(F213.values())[1:]:
    d = [mag(float(r[im]) / float(r["jwst_f212n"])) for r in fn if r["jwst_f212n"] and r[im] and 1000 < float(r["jwst_f212n"]) < 12000 and float(r[im]) > 5 * float(r["e" + im])]
    t = mag(flux(im) / flux("jw09257-o001_t001_nircam_clear-f212n")) - median(d)
    check(f"further fade since September 2025, {im} ({len(d)} faint neighbours, scatter {mad(d):.2f}, largest {max(d) - median(d):+.2f})", t, 1.2, 1.4, " mag")

# 4. are the centres of bright stars burnt out?
z = zero("v03009001001019", "Ks")[0]
d = sorted(z + mag(f) - k for f, h, k in cmp_["v03009001001019"].values() if 12.6 <= k <= 13.7)
print(f"     {len(d)} stars of Ks 12.6 to 13.7 in Roman F213: {sum(abs(x) < 0.35 for x in d)} within 0.35 mag of VISTA, median {median(d):+.2f}, largest fades {[round(x, 2) for x in d[-3:]]}")
check("share of them within 0.35 mag", sum(abs(x) < 0.35 for x in d) / len(d), 0.8, 1.0)

# 5. change in one filter between epochs, relative to comparison stars
def relative(new, ref):
    c = [mag(cmp_[new][i][0] / cmp_[ref][i][0]) for i in cmp_[new] if i in cmp_[ref] and cmp_[new][i][2] < 14.6]
    return mag(flux(new) / flux(ref)) - median(c), mad(c), len(c)


r = relative("hst_13049_01", "hst_12182_49")
check(f"Hubble F153M, 2011 to 2014 ({r[2]} stars, scatter {r[1]:.2f})", r[0], 0.08, 0.18, " mag")
for flt, a, b, lo, hi in (("F560W, April to August 2024", "jw03571-o004_t004_miri_f560w", "jw02491-o012_t003_miri_f560w", -0.8, -0.6),
                          ("F560W, April 2024 to April 2025", "jw01266-o010_t004_miri_f560w", "jw02491-o012_t003_miri_f560w", -1.3, -1.1),
                          ("F770W, April 2024 to April 2025", "jw01266-o010_t004_miri_f770w", "jw02491-o012_t003_miri_f770w", -1.9, -1.6)):
    r = relative(a, b)
    check(f"JWST {flt} ({r[2]} stars, scatter {r[1]:.2f})", r[0], lo, hi, " mag")

# 6. colour in JWST
c = [(float(r["f212n"]) - float(r["f480m"]), r["role"]) for r in rows("jwst_colours.csv")]
n = [x for x, role in c if role == "neighbour"]
print(f"     2.1 minus 4.8 micron colour: {len(n)} neighbours, median {median(n):.2f}, largest {max(n):.2f}")
check("the same for the star", [x for x, role in c if role == "star"][0], 4.6, 4.9, " mag")

# 7. position
off = [math.hypot(float(r["star_minus_predicted_E_arcsec"]), float(r["star_minus_predicted_N_arcsec"])) for r in img.values() if r["star_detected"] == "yes"]
check(f"largest distance from the predicted place, {len(off)} images", max(off), 0, 0.045, " arcsec")
ra, de, ra0, de0 = map(math.radians, (266.45102, -29.01709, 266.4168166, -29.0078248))
check("distance from Sgr A*", math.degrees(math.hypot((ra - ra0) * math.cos(de), de - de0)) * 60, 1.8, 1.95, " arcmin")
check("absolute Ks for 8.2 kpc and 2.9 mag of foreground dust", before - 2.9 - 5 * math.log10(820), -4.5, -4.1)

print("ALL OK" if not bad else f"{bad} FAILED")
sys.exit(bool(bad))
