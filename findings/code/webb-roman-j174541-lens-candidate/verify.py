"""Recomputes the numbers quoted in the entry from the tables next to this file. Standard library only, under a minute.

stars.csv: the star (first row) and its comparison stars. VLT columns are catalogue magnitudes (June and July 2015).
Webb, Roman and Hubble columns are instrumental magnitudes with an arbitrary zero point: only differences between stars count.
Exit code 0 only if all quoted values are reproduced."""
import csv, math, sys
from pathlib import Path
from statistics import median

HERE = Path(__file__).resolve().parent
bad = 0


def rows(name):
    with open(HERE / name, newline="") as f:
        return list(csv.DictReader(f))


def num(r, k):
    try:
        return float(r[k])
    except (TypeError, ValueError):
        return math.nan


def check(label, value, lo, hi):
    global bad
    ok = lo <= value <= hi
    bad += not ok
    print(f"{'ok  ' if ok else 'FAIL'} {label}: {value:.3f}  (expected {lo} to {hi})")
    return value


S = rows("stars.csv")
COLS = [c for c in S[0] if c not in ("star", "ra_deg", "dec_deg")]
V = {c: [num(r, c) for r in S] for c in COLS}
N = len(S)
HK = [h - k for h, k in zip(V["vlt_H"], V["vlt_Ks"])]


def change(now, ref, colour=HK, floor=0.05):
    """now minus ref for every star, minus a straight line in colour fitted to the comparison stars (3-sigma clipping).
    Returns the star's value, the scatter of the comparison stars, their number and all residuals."""
    y = [a - b for a, b in zip(V[now], V[ref])]
    x = [c - colour[0] for c in colour]
    use0 = [i for i in range(1, N) if y[i] == y[i] and x[i] == x[i]]
    use = use0
    for _ in range(15):
        n, sx, sy = len(use), sum(x[i] for i in use), sum(y[i] for i in use)
        sxx, sxy = sum(x[i] ** 2 for i in use), sum(x[i] * y[i] for i in use)
        b = (n * sxy - sx * sy) / (n * sxx - sx * sx)
        a = (sy - b * sx) / n
        z = [y[i] - a - b * x[i] for i in range(N)]
        s = 1.48 * median(abs(z[i]) for i in use)
        use = [i for i in use0 if abs(z[i]) < max(3 * s, floor)]
    return z[0], s, len(use), z, set(use)


# 1. brightness against normal, in magnitudes (minus = brighter); normal is the VLT level of June and July 2015
BAND = [  # column, VLT band, day of September 2026, expected change
    ("webb_2p1_09_19", "vlt_Ks", 19.54, -0.942), ("webb_4p8_09_19", "vlt_Ks", 19.54, -1.005),
    ("webb_2p1_09_20a", "vlt_Ks", 20.75, -0.989), ("webb_4p8_09_20a", "vlt_Ks", 20.75, -0.947),
    ("webb_2p1_09_20b", "vlt_Ks", 20.79, -0.945), ("webb_4p8_09_20b", "vlt_Ks", 20.79, -0.930),
    ("roman_1p8_10_07", "vlt_H", 37.98, -0.372), ("roman_2p1_10_08", "vlt_Ks", 38.09, -0.372),
    ("roman_1p3_10_12", "vlt_J", 42.21, -0.272), ("roman_1p6_10_12", "vlt_H", 42.31, -0.296),
    ("roman_2p1_10_19", "vlt_Ks", 49.95, -0.177), ("roman_1p8_10_20", "vlt_H", 50.03, -0.181)]
C = {}
for col, ref, day, want in BAND:
    C[col] = change(col, ref)
    d, s, n = C[col][:3]
    check(f"{col}: {10 ** (-0.4 * d):.2f} +- {10 ** (-0.4 * d) * s / 1.0857:.2f} times normal, {n} comparison stars, error {s:.3f}; change", d, round(want - 0.012, 3), round(want + 0.012, 3))
sep = check("2.1 micron, mean of the three Webb visits, times normal", 10 ** (-0.4 * sum(C[c][0] for c in ("webb_2p1_09_19", "webb_2p1_09_20a", "webb_2p1_09_20b")) / 3), 2.35, 2.50)
check("4.8 micron, the same (normal level inferred from the star's H-Ks colour)", 10 ** (-0.4 * sum(C[c][0] for c in ("webb_4p8_09_19", "webb_4p8_09_20a", "webb_4p8_09_20b")) / 3), 2.35, 2.50)

# 2. normal level from other telescopes
h, hs, hn = change("hst_1p90_2008_04_19", "vlt_H")[:3]
check(f"Hubble 1.9 micron, 19 April 2008, against the VLT, +- {hs:.2f}, {hn} stars", h, -0.06, 0.0)
r, rs, rn = change("roman_1p8_10_07", "hst_1p90_2008_04_19")[:3]
check(f"Roman 1.8 micron, 7 October, against Hubble 2008, +- {rs:.2f}, {rn} stars", r, -0.36, -0.30)
ks = [num(x, "mag") for x in rows("vista.csv") if x["band"] == "Ks"]
check("VISTA images in Ks", len(ks), 220, 220)
check("VISTA median Ks", median(ks), 15.00, 15.03)
yr = {}
for x in rows("vista.csv"):
    if x["band"] == "Ks":
        yr.setdefault(int(2000 + (num(x, "mjd") - 51544.5) / 365.25), []).append(x)
for y in sorted(yr):
    print(f"     VISTA {y}: {len(yr[y]):3d} images, median {median(num(x, 'mag') for x in yr[y]):.2f}")
check("brightest yearly median", min(median(num(x, "mag") for x in q) for q in yr.values()), 14.89, 14.92)
check("faintest yearly median", max(median(num(x, "mag") for x in q) for q in yr.values()), 15.03, 15.05)
night = {}
for q in yr.values():
    for x in q:
        night.setdefault(int(num(x, "mjd") + 0.5), []).append(num(x, "mag"))
check("brightest night in ten years, against the VLT level", min(median(q) for q in night.values()) - V["vlt_Ks"][0], -0.40, -0.30)
pair = sorted(q[0] - q[1] for d, q in night.items() if len(q) == 2 and 58200 < d < 58400)
check("2018: typical difference of two images half a minute apart", median(abs(p) for p in pair), 0.2, 0.33)
good = [num(x, "mag") for x in yr[2018] if num(x, "seeing_arcsec") < 0.8]
check(f"2018: median of the {len(good)} sharper images (seeing below 0.8 arcsec)", median(good), 14.9, 15.05)

# regular variation in VISTA: best sine wave for every period from 10 to 1,000 days
kr = [(num(x, "mjd") - 56900, num(x, "mag")) for x in rows("vista.csv") if x["band"] == "Ks"]
km = median(m for _, m in kr)
kr = [(t, max(-0.3, min(0.3, m - km))) for t, m in kr]
top = (0, 0)
for i in range(3300):
    w = 2 * math.pi * (0.001 + 0.03e-3 * i)
    c, s = [math.cos(w * t) for t, _ in kr], [math.sin(w * t) for t, _ in kr]
    n = len(kr)
    m = [[n, sum(c), sum(s)], [sum(c), sum(a * a for a in c), sum(a * b for a, b in zip(c, s))], [sum(s), sum(a * b for a, b in zip(c, s)), sum(a * a for a in s)]]
    v = [sum(y for _, y in kr), sum(a * y for a, (_, y) in zip(c, kr)), sum(a * y for a, (_, y) in zip(s, kr))]
    det = lambda q: q[0][0] * (q[1][1] * q[2][2] - q[1][2] * q[2][1]) - q[0][1] * (q[1][0] * q[2][2] - q[1][2] * q[2][0]) + q[0][2] * (q[1][0] * q[2][1] - q[1][1] * q[2][0])
    D = det(m)
    p = [det([[v[r] if k == j else m[r][k] for k in range(3)] for r in range(3)]) / D for j in range(3)]
    gain = p[0] * v[0] + p[1] * v[1] + p[2] * v[2]
    top = max(top, (gain, math.hypot(p[1], p[2]), 2 * math.pi / w))
check(f"VISTA: amplitude of the best sine wave (period {top[2]:.0f} d), mag", top[1], 0.0, 0.05)

# 3. colour of the change: two wavelengths of the same night or neighbouring nights
def colour(a, b, lo, hi):
    za, zb = C[a], C[b]
    both = za[4] & zb[4]
    d = [za[3][i] - zb[3][i] for i in both]
    s = 1.48 * median(abs(v - median(d)) for v in d)
    check(f"{a} minus {b}, +- {s:.3f} from {len(both)} stars", za[0] - zb[0], lo, hi)
    return za[0] - zb[0], s


colour("webb_4p8_09_19", "webb_2p1_09_19", -0.08, -0.05)
colour("webb_4p8_09_20a", "webb_2p1_09_20a", 0.03, 0.06)
colour("webb_4p8_09_20b", "webb_2p1_09_20b", 0.0, 0.03)
k18 = colour("roman_1p8_10_07", "roman_2p1_10_08", -0.02, 0.02)
k13 = colour("roman_1p3_10_12", "roman_1p6_10_12", 0.01, 0.04)
colour("roman_1p8_10_20", "roman_2p1_10_19", -0.02, 0.02)
# thinning dust: extinction ratios A_J/A_H = 1.87, A_H/A_Ks = 1.84 (Nogueras-Lara et al. 2020, A&A 641, A141)
index = math.log(1.84) / math.log(2.15 / 1.65)
d18 = C["roman_2p1_10_08"][0] * ((2.13 / 1.84) ** index - 1)
d13 = C["roman_1p6_10_12"][0] * 0.87
check("dust would change the 1.8 minus 2.1 micron colour by", d18, -0.17, -0.12)
check("dust would change the 1.3 minus 1.6 micron colour by", d13, -0.28, -0.24)
check("dust excluded at (sigma), both together", math.hypot((k18[0] - d18) / k18[1], (k13[0] - d13) / k13[1]), 4.0, 5.5)

# 4. Roman alone: the fading between 7/8 and 19/20 October
CR = [a - b for a, b in zip(V["roman_1p8_10_20"], V["roman_2p1_10_19"])]
f21 = change("roman_2p1_10_08", "roman_2p1_10_19", CR)
f18 = change("roman_1p8_10_07", "roman_1p8_10_20", CR)
check(f"Roman alone, 2.1 micron, faded by, +- {f21[1]:.3f}", -f21[0], 0.17, 0.22)
check(f"Roman alone, 1.8 micron, faded by, +- {f18[1]:.3f}", -f18[0], 0.17, 0.22)
both = f21[4] & f18[4]
check(f"difference of the two, +- {1.48 * median(abs(f21[3][i] - f18[3][i]) for i in both):.3f}", f21[0] - f18[0], -0.03, 0.03)

# 5. an ordinary star: J-H against stars of the same H-Ks; dereddened brightness
near = [V["vlt_J"][i] - V["vlt_H"][i] for i in range(1, N) if abs(HK[i] - HK[0]) < 0.05 and V["vlt_J"][i] == V["vlt_J"][i]]
check(f"J-H of the star {V['vlt_J'][0] - V['vlt_H'][0]:.2f}; median of {len(near)} stars of the same H-Ks", median(near), 3.45, 3.65)
aks = (HK[0] - 0.1) / 0.84
check("extinction in Ks for an intrinsic H-Ks of 0.1", aks, 1.8, 2.0)
check("absolute Ks at 8.2 kpc (red clump giants: about -1.6)", V["vlt_Ks"][0] - aks - 5 * math.log10(820), -1.7, -1.3)

# 6. simple lens (point lens, point star, no other light), normal level fixed: 12 points, 3 free values
A = lambda u2: (u2 + 2) / math.sqrt(u2 * (u2 + 4))
P = [(day, C[col][0], C[col][1]) for col, _, day, _ in BAND]
fits = []
for i in range(56):
    te = 10 * 7 ** (i / 55)
    for j in range(80):
        u0 = 0.05 + 0.00625 * j
        for k in range(110):
            t0 = -20 + 0.5 * k
            fits.append((sum(((y + 2.5 * math.log10(A(u0 * u0 + ((t - t0) / te) ** 2))) / e) ** 2 for t, y, e in P), t0, te, A(u0 * u0)))
best = min(fits)
ok = [f for f in fits if f[0] < best[0] + 4]
print(f"     best lens: chi2 {best[0]:.2f} for 9 degrees of freedom, peak on day {best[1]:.1f} of September, timescale {best[2]:.0f} d, peak {best[3]:.1f} times normal")
check("chi2 of the best lens", best[0], 0.6, 0.95)
check("earliest peak allowed (chi2 + 4), day of September", min(f[1] for f in ok), 0, 3)
check("latest peak allowed", max(f[1] for f in ok), 23, 26)
check("shortest timescale allowed, days", min(f[2] for f in ok), 16, 18)
check("longest timescale allowed, days", max(f[2] for f in ok), 39, 43)
check("smallest peak allowed, times normal", min(f[3] for f in ok), 2.2, 2.45)
# exponential fall of the extra light
ex = min((sum(((y + 2.5 * math.log10(1 + a / 100 * math.exp(-(t - 19) / (d / 4)))) / e) ** 2 for t, y, e in P), a / 100, d / 4) for a in range(100, 200, 2) for d in range(30, 100))
print(f"     exponential: extra light falls by a factor e in {ex[2]:.1f} days")
check("chi2 of the best exponential, 10 degrees of freedom", ex[0], 0.9, 1.3)

# 7. how unusual the change is, and the fading without the VLT
WEBB = ("webb_2p1_09_19", "webb_2p1_09_20a", "webb_2p1_09_20b", "webb_4p8_09_19", "webb_4p8_09_20a", "webb_4p8_09_20b")
check("comparison stars as much too bright in any Webb image", sum(C[c][3][i] <= C[c][0] for c in WEBB for i in range(1, N)), 0, 0)
W = [change(c, "roman_2p1_10_19", CR) for c in WEBB[:3]]
check(f"Webb to Roman of 19 October without the VLT, 2.1 micron, faded by, +- {median(w[1] for w in W):.2f}", -sum(w[0] for w in W) / 3, 0.76, 0.80)
two = [(f21[3][i], f18[3][i]) for i in range(1, N) if f21[3][i] == f21[3][i] and f18[3][i] == f18[3][i]]
check("comparison stars with both Roman fadings", len(two), 1533, 1533)
check("of these, faded by 0.19 mag or more in both", sum(a <= -0.19 and b <= -0.19 for a, b in two), 8, 8)

# 8. extra light on an unchanged star of 4,800 K behind the same dust (black bodies, photons)
B = lambda T, l: l ** -4 / (math.exp(14388 / (l * T)) - 1)
r = lambda T: B(T, 4.81) / B(T, 2.12)
more = lambda T: 2.5 * math.log10((1 + 1.43 * r(T) / r(4800)) / 2.43)
check("extra light of 2,500 K: 4.8 micron brightens more than 2.1 micron by, mag", more(2500), 0.33, 0.41)
check("extra light of 3,000 K", more(3000), 0.2, 0.26)
x = 10 ** (-0.4 * C["roman_1p6_10_12"][0]) - 1
check("hot extra light, J-H 0.55 bluer than the giant: 1.3 against 1.6 micron, mag", 2.5 * math.log10((1 + x * 10 ** (0.4 * 0.55)) / (1 + x)), 0.13, 0.17)

# 9. lenses expected in the search of 253,724 stars: random lenses seen on the dates of the images, with the recovery measured on planted curves
# (simplified: every star is taken to have an image on every date, which makes the numbers slightly too high)
import random
rng, n, seen, strong = random.Random(1), 100000, 0.0, 0.0
for _ in range(n):
    u0, te, t0 = rng.uniform(0.02, 1), 20 * math.exp(rng.gauss(0, 0.75)), rng.uniform(-10, 60)
    m = [2.5 * math.log10(A(u0 ** 2 + ((t - t0) / te) ** 2)) for t in (rng.uniform(10, 20), 37.0, 41.3, 50.0)]
    c = max(m) - min(m)
    got = 0 if c < 0.3 else 0.51 if c < 0.5 else 0.91 if c < 0.75 else 0.95 if c < 1 else 0.90
    seen += got / n
    strong += got * (max(m) >= 0.95) / n
check("share of lenses found", seen, 0.42, 0.50)
check("share found and at least 0.95 mag above normal on a date", strong, 0.19, 0.25)
b, te = 3 - 0.05, 20 * math.exp(0.75 ** 2 / 2)
tau = (1.75e-6 * math.exp(0.34 * b), 1.84e-6 * math.exp(0.44 * b))  # share of stars inside the Einstein radius
rate = (16.08e-6 * math.exp(0.44 * b), 18.74e-6 * math.exp(0.53 * b))  # events per star and year
print(f"     optical depth {tau[0] * 1e6:.1f} and {tau[1] * 1e6:.1f} in a million; {rate[0] * 1e5:.1f} and {rate[1] * 1e5:.1f} events a year among 100,000 stars")
per = [2 / math.pi * t / te * 70 for t in tau] + [g * 70 / 365.25 for g in rate]
check("lenses found, lowest of four estimates", 253724 * min(per) * 0.98 * seen, 0.8, 1.1)
check("lenses found, highest", 253724 * max(per) * 0.98 * seen, 1.8, 2.2)
check("lenses this strong found, lowest", 253724 * min(per) * 0.98 * strong, 0.37, 0.48)
check("lenses this strong found, highest", 253724 * max(per) * 0.98 * strong, 0.8, 1.0)

print("all quoted values reproduced" if not bad else f"{bad} values not reproduced")
sys.exit(bool(bad))
