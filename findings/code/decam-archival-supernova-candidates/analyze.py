#!/usr/bin/env python3
"""Every measured number quoted in the entry, from catalog.csv and photometry.csv in this folder. Standard library only."""
import csv, math, os, statistics as st
from collections import Counter, defaultdict

HERE = os.path.dirname(os.path.abspath(__file__))
rows = lambda n: list(csv.DictReader(open(os.path.join(HERE, n), encoding="utf-8")))
mag = lambda f: 22.5 - 2.5 * math.log10(f)
CAT = {r["light"]: r for r in rows("catalog.csv")}
PHOT = defaultdict(list)
for r in rows("photometry.csv"):
    PHOT[r["light"]].append((float(r["mjd"]), r["telescope"], r["filter"], float(r["flux_nmgy"]), float(r["flux_err_nmgy"]), r["use"]))
SAMPLE = [k for k, r in CAT.items() if r["counted"] == "yes"]


def nights(mjds):
    m = sorted(mjds)
    return (1 + sum(b - a > 0.5 for a, b in zip(m, m[1:]))) if m else 0


def dist_mod(z, h0=70.0, om=0.3, n=2000):
    g = lambda x: 1 / math.sqrt(om * (1 + x) ** 3 + 1 - om)
    s = sum((g(z * k / n) + g(z * (k + 1) / n)) / 2 * z / n for k in range(n))
    return 5 * math.log10((1 + z) * 299792.458 / h0 * s * 1e5)


# 1. the sample
print(f"lights measured: {len(CAT)}; counted: {len(SAMPLE)}; grades: {dict(Counter(r['grade'] for r in CAT.values()))}")
col = lambda name: [float(CAT[k][name]) for k in SAMPLE]
rng = lambda name, d: f"{min(col(name)):.{d}f} to {max(col(name)):.{d}f}, median {st.median(col(name)):.{d}f}"
print("nights seen:", rng("nights_clearly_seen", 0))
print("days covered:", rng("days_covered", 1))
print("brightest magnitude:", rng("brightest_mag", 2))
print("first seen, by year:", dict(sorted(Counter(CAT[k]["first_seen"][-4:] for k in SAMPLE).items())))
print("nights checked in other seasons:", rng("other_year_nights_checked", 0))
tel = {k: CAT[k]["other_telescopes"] for k in SAMPLE if CAT[k]["other_telescopes"]}
print(f"seen by another telescope: {len(tel)}; of these by Gaia: {sum('Gaia' in v for v in tel.values())}")
print("at the centre of a faint galaxy:", sum(CAT[k]["at_centre_of_faint_galaxy"] == "yes" for k in SAMPLE))
print("neighbour galaxy with a measured redshift:", [(k, CAT[k]["host_measured_redshift"]) for k in SAMPLE if CAT[k]["host_measured_redshift"]])

# 2. nights counted again from the photometry
bad = []
for k in SAMPLE:
    n = nights([p[0] for p in PHOT[k] if p[5] != "other season" and p[3] > (5 if p[1] == "DECam" else 4) * p[4]])
    if n != int(float(CAT[k]["nights_clearly_seen"])):
        bad.append((k, n, CAT[k]["nights_clearly_seen"]))
print(f"nights recounted from photometry.csv: {len(SAMPLE) - len(bad)} of {len(SAMPLE)} agree; differ: {bad}")

# 3. false alarms: the same positions in every other observing season
for label, lights in (("all measured lights", list(CAT)), ("counted sample", SAMPLE)):
    win = hit = hi = lo = 0
    pulls = []
    for k in lights:
        season = defaultdict(list)
        for p in PHOT[k]:
            if p[5] == "other season":
                season[math.floor((p[0] - 56474) / 365.25)].append(p)   # a season runs from 1 July
                s = p[3] / p[4]
                pulls.append(s)
                hi += s > 5
                lo += s < -5
        for q in season.values():
            if nights([p[0] for p in q]) >= 2:
                win += 1
                hit += nights([p[0] for p in q if p[3] > 5 * p[4]]) >= 2
    pulls.sort()
    n = len(pulls)
    half = (pulls[int(0.8413 * n)] - pulls[int(0.1587 * n)]) / 2
    print(f"{label}: {n} other-season measurements, scatter {half:.2f} sigma, {hi} above +5, {lo} below -5")
    print(f"  light-seasons with two or more nights: {win}; with two or more nights above 5 sigma: {hit}" + (f"; 95% upper limit {100 * (1 - 0.05 ** (1 / win)):.2f}%" if not hit else ""))

# 4. the lead
P = sorted(PHOT["9-4"])
ev = [p for p in P if p[5] != "other season"]
det = [p for p in ev if p[3] > (5 if p[1] == "DECam" else 4) * p[4]]
print(f"\nlead {CAT['9-4']['name']}: {nights([p[0] for p in det])} nights, {det[-1][0] - det[0][0]:.1f} days, telescopes {sorted({p[1] for p in det})}")
for b in "griz":
    m = max((p for p in det if p[2] == b), key=lambda p: p[3])
    print(f"  brightest {b} = {mag(m[3]):.2f} +/- {1.0857 * m[4] / m[3]:.2f}, MJD {m[0]:.2f}, {m[1]}")
for p in det:
    if p[2] == "G":
        print(f"  Gaia G = {mag(p[3]):.2f} +/- {1.0857 * p[4] / p[3]:.2f}, MJD {p[0]:.2f}")
r = [p for p in ev if p[2] == "r" and p[0] < det[0][0]][-1]
print(f"  last blank r: MJD {r[0]:.2f}, 3-sigma limit {mag(max(r[3], 0) + 3 * r[4]):.2f}; first detection MJD {det[0][0]:.2f}, {det[0][2]} = {mag(det[0][3]):.2f}")
print(f"  last detection: MJD {det[-1][0]:.2f}, {det[-1][2]} = {mag(det[-1][3]):.2f}")
R = max(p[3] for p in det if p[2] == "r")
other = [p[3] for p in P if p[5] == "other season"]
print(f"  other seasons: {len(other)} exposures, {min(other):+.2f} to {max(other):+.2f} nanomaggies ({100 * max(other) / R:.0f}% of the r peak at most)")
for z in (0.34, 0.37, 0.41):
    print(f"  absolute r at z = {z}: {mag(R) - 2.165 * 0.0294 - dist_mod(z):.1f} (no K-correction)")

# 5. distances and likely kinds (SPHEREx spectra of the neighbour galaxies; see distance_and_kind.py for the method)
Z = {CAT[k]["dgb_name"]: float(CAT[k]["galaxy_redshift_spherex"]) for k in SAMPLE if CAT[k]["galaxy_redshift_spherex"]}
print(f"\nclear galaxy redshifts: {len(Z)}, from {min(Z.values())} to {max(Z.values())}; furthest {max(Z, key=Z.get)}")
print("likely kinds:", dict(Counter(CAT[k]["likely_kind"] for k in SAMPLE if CAT[k]["likely_kind"])))
L = rows("lead_comparison.csv")
near = [r for r in L if float(r["misfit_25_points"]) < 25 and abs(float(r["offset_mag"])) < 0.5]
print(f"superluminous supernovae compared with the lead: {len(L)}; close in shape and within 0.5 mag: {[(r['supernova'], r['misfit_25_points'], r['offset_mag']) for r in near]}")

# 6. temperature of the lead at z = 0.37: black-body fits to groups of nights (6% added error, Milky Way dust removed)
WAVE, DUST = {"g": 4810.0, "r": 6420.0, "i": 7820.0, "z": 9260.0}, {"g": 3.237, "r": 2.176, "i": 1.595, "z": 1.217}
def planck(lam, T):
    return 1 / (lam ** 3 * (math.exp(1.4388e8 / (lam * T)) - 1))
for lo, hi in ((56924, 56925), (56930, 56931), (56990.5, 57000.6), (57002, 57008.5)):
    d = [(WAVE[p[2]] / 1.37, p[3] * 10 ** (0.4 * DUST[p[2]] * 0.0294), p) for p in det if lo < p[0] < hi and p[2] in WAVE]
    best = None
    for T in range(4000, 40001, 50):
        m = [planck(w, T) for w, _, _ in d]
        w2 = [1 / (p[4] ** 2 + (0.06 * f) ** 2) for _, f, p in d]
        A = sum(x * f * w for x, (_, f, _), w in zip(m, d, w2)) / sum(x * x * w for x, w in zip(m, w2))
        s = sum((f - A * x) ** 2 * w for x, (_, f, _), w in zip(m, d, w2))
        best = min(best or (s, T), (s, T))
    print(f"  MJD {lo} to {hi}: {len(d)} measurements, about {best[1]} K")

# 7. camera places (a faulty pixel stays at one place on the camera; a real light does not)
P = rows("camera_places.csv")
print(f"lights found at two or more places on the camera: {sum(int(r['distinct_camera_places']) >= 2 for r in P)} of {len(P)}")
print("  only one DECam night above 5 sigma (each also seen by another telescope):", [r["dgb_name"] for r in P if int(r["decam_nights"]) < 2])

# 8. WISE 3.4 micron flux of the lead and its galaxy together, each season against its own quiet years
W = [(float(r["mjd"]), float(r["flux_uJy"])) for r in rows("lead_wise.csv") if r["band"] == "W1"]
season = lambda m: (m - 55216) % 365.25 < 100
quiet = {s: [f for m, f in W if season(m) == s and (m < 56904 or m > 58500)] for s in (True, False)}
late = [f - sum(quiet[season(m)]) / len(quiet[season(m)]) for m, f in W if 56960 < m < 58500]
print(f"W1 excess, 2015 to early 2018: {sum(late) / len(late):.0f} uJy (scatter of 81 similar sources: 7 uJy)")
