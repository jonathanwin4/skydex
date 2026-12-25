#!/usr/bin/env python3
"""Every measured number quoted in the entry, from the tables in this folder. Standard library only."""
import csv, math, os, statistics as st
from collections import Counter, defaultdict

HERE = os.path.dirname(os.path.abspath(__file__))
rows = lambda n: list(csv.DictReader(open(os.path.join(HERE, n), encoding="utf-8")))
mag = lambda f: 22.5 - 2.5 * math.log10(f)
CAT = {r["light"]: r for r in rows("catalog.csv")}
PHOT = defaultdict(list)
for n in ("photometry_counted.csv", "photometry_not_counted.csv"):
    for r in rows(n):
        PHOT[r["light"]].append((float(r["mjd"]), r["telescope"], r["filter"], float(r["flux_nmgy"]), float(r["flux_err_nmgy"]), r["use"]))
SAMPLE = [k for k, r in CAT.items() if r["counted"] == "yes"]
NEW = [k for k, r in CAT.items() if "listed with DGB01" not in r["reason"]]


def nights(mjds):
    m = sorted(mjds)
    return (1 + sum(b - a > 0.5 for a, b in zip(m, m[1:]))) if m else 0


def dist_mod(z, h0=70.0, om=0.3, n=2000):
    g = lambda x: 1 / math.sqrt(om * (1 + x) ** 3 + 1 - om)
    s = sum((g(z * k / n) + g(z * (k + 1) / n)) / 2 * z / n for k in range(n))
    return 5 * math.log10((1 + z) * 299792.458 / h0 * s * 1e5)


# 1. the sample
print(f"lights in the catalogue: {len(CAT)}; new here: {len(NEW)}; listed with DGB01 before: {len(CAT) - len(NEW)}")
print(f"counted: {len(SAMPLE)}; not counted: {len(CAT) - len(SAMPLE)}; grades of the new ones: {dict(Counter(CAT[k]['grade'] for k in NEW))}")
col = lambda name: [float(CAT[k][name]) for k in SAMPLE]
rng = lambda name, d: f"{min(col(name)):.{d}f} to {max(col(name)):.{d}f}, median {st.median(col(name)):.{d}f}"
print("nights seen:", rng("nights_clearly_seen", 0))
print("days covered:", rng("days_covered", 1))
print("brightest magnitude:", rng("brightest_mag", 2))
print("first seen, by year:", dict(sorted(Counter(CAT[k]["first_seen"][-4:] for k in SAMPLE).items())))
print("nights checked in other seasons:", rng("other_year_nights_checked", 0))
tel = {k: CAT[k]["other_telescopes"] for k in SAMPLE if CAT[k]["other_telescopes"]}
print(f"seen by another telescope: {len(tel)}; Gaia {sum('Gaia' in v for v in tel.values())}, Pan-STARRS {sum('Pan-STARRS' in v for v in tel.values())}, VST {sum('VST' in v for v in tel.values())}, SkyMapper {sum('SkyMapper' in v for v in tel.values())}")
O = [r for r in rows("other_telescope_photos.csv") if r["dgb_name"] == "DGB02-188" and r["counted_as_sighting"] == "yes"]
print(f"DGB02-188 in SkyMapper: {len({int(float(r['mjd'])) for r in O})} nights, {O[0]['date']} to {O[-1]['date']}; green light {[(r['date'], r['mag'], r['mag_err']) for r in O if r['filter'] == 'g']}")
pz = {CAT[k]["dgb_name"]: CAT[k]["host_published_redshift"] for k in SAMPLE if CAT[k]["host_published_redshift"]}
print("neighbour galaxies with a published redshift:", pz)
print("at the centre of a faint galaxy:", dict(Counter(CAT[k]["at_centre_of_faint_galaxy"] for k in SAMPLE)))
print("closest standard shape:", dict(Counter(CAT[k]["best_match"] for k in SAMPLE)))

# 2. nights counted again from the photometry
bad = []
for k in SAMPLE:
    n = nights([p[0] for p in PHOT[k] if p[5] != "other season" and p[3] > (5 if p[1] == "DECam" else 4) * p[4]])
    if n != int(CAT[k]["nights_clearly_seen"]):
        bad.append((k, n, CAT[k]["nights_clearly_seen"]))
print(f"nights recounted from the photometry: {len(SAMPLE) - len(bad)} of {len(SAMPLE)} agree; differ: {bad}")

# 3. false alarms: the same positions in every other observing season
for label, lights in (("all new lights", NEW), ("counted sample", SAMPLE)):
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
LEAD = next(k for k in SAMPLE if CAT[k]["dgb_name"] == "DGB02-009")
P = sorted(PHOT[LEAD])
det = [p for p in P if p[5] != "other season" and p[3] > 5 * p[4]]
print(f"\nlead {CAT[LEAD]['name']}: {nights([p[0] for p in det])} nights, {det[-1][0] - det[0][0]:.1f} days, {len(det)} detections; photos before the first: {sum(p[0] < det[0][0] for p in P)}")
Z = float(CAT[LEAD]["host_published_redshift"])
MU = dist_mod(Z)
print(f"  distance modulus {MU:.2f} at z = {Z}; {CAT[LEAD]['host_offset_arcsec']} arcsec = {float(CAT[LEAD]['host_offset_arcsec']) / 206265 * 10 ** (MU / 5 + 1) / 1e3 / (1 + Z) ** 2:.1f} kpc")
for p in det:
    m = mag(p[3])
    print(f"  day {p[0] - det[0][0]:5.1f} {p[2]} = {m:.2f} +/- {1.0857 * p[4] / p[3]:.2f}, absolute {m - MU:.1f} (no dust or K-correction), {m - MU + 2.5 * math.log10(1 + Z):.1f} (stretched only)")
later = [p for p in P if p[5] == "other season"]
print(f"  other years: {len(later)} exposures, {nights([p[0] for p in later])} nights, MJD {later[0][0]:.0f} to {later[-1][0]:.0f}, largest {max(p[3] / p[4] for p in later):.1f} sigma")

# 5. how each supernova kind fits the lead
for how in ("fixed at the galaxy's redshift", "free"):
    print(f"  misfit by kind, distance {how} (chi-squared, measurements, redshift, peak):", [(r["kind"], r["chi2"], r["n"], r["z"], r["peak_abs_mag_B"]) for r in rows("lead_shapes.csv") if r["distance"] == how])
V = defaultdict(list)
for r in rows("gaia_visits.csv"):
    V[r["dgb_name"]].append(float(r["mjd"]))
gap = {}
for k in SAMPLE:
    n = CAT[k]["dgb_name"]
    if n in V:
        a, b = float(CAT[k]["window_mjd_start"]), float(CAT[k]["window_mjd_end"])
        gap[n] = min(max(a - x, x - b, 0) for x in V[n])
print(f"Gaia: {len(V)} lights, {sum(map(len, V.values()))} measurements; days between a Gaia visit and our own nights: {sum(g == 0 for g in gap.values())} overlap, others {sorted((round(g), n) for n, g in gap.items() if g)}")

# 6. camera places (a faulty pixel stays at one place on the camera; a real light does not)
P = rows("camera_places.csv")
print(f"lights found at two or more places on the camera: {sum(int(r['distinct_camera_places']) >= 2 for r in P)} of {len(P)}; fewest DECam nights {min(int(r['decam_nights']) for r in P)}")

# 7. distances of the neighbour galaxies, and the true brightness if that galaxy is home
D = rows("galaxy_distances.csv")
U = [r for r in D if r["adopted_redshift"]]
f = lambda r, k: float(r[k])
print(f"\ngalaxies measured with SPHEREx: {len(D)}; with a distance: {len(U)} ({sum(r['spherex_result'] == 'clear' for r in U)} clear SPHEREx results, {sum(bool(r['published_redshift']) for r in U)} published redshifts)")
z = [f(r, "adopted_redshift") for r in U]
print(f"redshifts {min(z):.2f} to {max(z):.2f}, median {st.median(z):.2f}; expected chance alignments among them: {sum(f(r, 'chance_alignment') for r in U):.1f}")
ctl = [(r["dgb_name"], f(r, "spherex_redshift"), f(r, "published_redshift")) for r in D if r["published_redshift"]]
print("SPHEREx against published redshifts:", [(a, b, c, round((b - c) / (1 + c), 3)) for a, b, c in ctl])
print("kind at the galaxy's distance:", dict(Counter(r["kind_at_galaxy_distance"] for r in U)))
worst = max(abs(f(r, "brightest_mag") - dist_mod(f(r, "adopted_redshift")) - f(r, "dust_mag") - f(r, "absolute_mag")) for r in U)
print(f"absolute magnitudes recomputed: largest difference {worst:.2f}")
for n in ("DGB02-001", "DGB02-009", "DGB02-055", "DGB02-086", "DGB02-215", "DGB02-251"):
    r = next(q for q in U if q["dgb_name"] == n)
    print(f"  {n}: z {r['adopted_redshift']} +/- {r['adopted_error']}, M_{r['filter']} {r['absolute_mag']} ({r['absolute_mag_faint']} to {r['absolute_mag_bright']}), {r['kind_at_galaxy_distance']}, fit probability {r['best_fit_probability']}")

# 8. is the faint source under a light the light itself, left in the stacked survey images?
C = [r for r in rows("core_sources.csv")]
S = [float(r["share_from_light"]) for r in C if r["share_from_light"] != "not compared"]
print(f"faint sources under a light: {len(C)}; compared: {len(S)}; the light's own average explains half or more of the source: {sum(s >= 0.5 for s in S)}")
