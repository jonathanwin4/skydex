#!/usr/bin/env python3
"""Reproduces every rate quoted in the entry from the CSV files beside it. Needs numpy and astropy. Writes results.json and verdicts.csv."""
import csv, json, os
import numpy as np
from astropy.coordinates import SkyCoord, get_body_barycentric
from astropy.time import Time
from astropy.utils import iers
iers.conf.auto_download = False

HERE = os.path.dirname(os.path.abspath(__file__))
rows = lambda name: list(csv.DictReader(open(os.path.join(HERE, name))))
MS_PER_YR = 3.15576e10          # milliseconds in a Julian year
DAY = 86400.0
FLOOR = 5.0                     # s, added in quadrature when all space data are used
SKY = {"WASP-80 b": (303.16737, -2.14440), "WASP-17 b": (239.96188, -28.06158)}


def light_travel_and_clock(planet, bjd):
    """Seconds: Earth-to-barycentre light travel time, and TDB minus UTC, on that date."""
    n = SkyCoord(*SKY[planet], unit="deg").cartesian.xyz.value
    t = Time(bjd, format="jd", scale="tdb")
    ltt = float(n @ get_body_barycentric("earth", t).xyz.to_value("AU")) * 499.004784
    return ltt, ((t.tdb.jd1 - t.utc.jd1) + (t.tdb.jd2 - t.utc.jd2)) * DAY


def rate(E, T, e, floor=0.0):
    """Quadratic-ephemeris fit. Returns rate, scaled error, unscaled error (ms/yr), chi2 linear, chi2 quadratic, n."""
    E, T = np.asarray(E, float), np.asarray(T, float)
    e = np.hypot(np.asarray(e, float), floor / DAY)
    E0 = np.round(np.average(E, weights=e**-2)); T0 = T[np.argmin(abs(E - E0))]
    s = np.ptp(E)
    if len(E) < 4 or len(set(E)) < 3 or len({round(t * 24) for t in T}) < 4:
        return None
    x = (E - E0) / s; y = (T - T0) / e; chi = []
    for deg in (1, 2):
        A = np.vander(x, deg + 1, increasing=True) / e[:, None]
        C = np.linalg.inv(A.T @ A); p = C @ (A.T @ y); chi.append(float(np.sum((y - A @ p) ** 2)))
        if deg == 1: P = p[1] / s
    k = 2 / s**2 / P * MS_PER_YR; sig = k * C[2, 2] ** 0.5
    return dict(rate=k * p[2], err=sig * max(1, chi[1] / (len(E) - 3)) ** 0.5, err_unscaled=sig,
                chi2_linear=chi[0], chi2_quadratic=chi[1], n=len(E))


space = {}
for r in rows("space_times.csv"):
    space.setdefault(r["planet"], []).append(r)
lit = {}
for r in rows("literature_times.csv"):
    lit.setdefault(r["planet"], []).append((int(r["epoch"]), float(r["bjd_tdb_as_listed"]), float(r["err_d"]), r["source_bibcode"]))
sp = lambda p, tmax=9e9, only=None: [(int(r["epoch"]), float(r["bjd_tdb"]), float(r["err_d"]), r["source"]) for r in space[p]
                                     if float(r["bjd_tdb"]) < tmax and (only is None or r["source"].startswith(only))]
fit = lambda L, floor=0.0: rate(*list(zip(*L))[:3], floor)
out = {}

# 1. Every claim against space-telescope times only (rule fixed before the light curves were fitted)
UNRELIABLE = {"TOI-2337 b": "second code puts one sector 20 min away; not counted"}
verdicts = []
for c in rows("claims.csv"):
    f = fit(sp(c["planet"]), FLOOR); q, sq = float(c["rate_ms_yr"]), float(c["err_ms_yr"]); v, note, loo = "not testable", "", ""
    if f:
        s, ss = f["rate"], f["err"]; d = abs(s - q) / np.hypot(ss, sq)
        v = "undecided"
        if d > 3 and abs(s) < 3 * ss: v = "contradicted"
        elif d < 3 and abs(s) > 3 * ss and s * q > 0: v = "same sign and size"
        L = sp(c["planet"]); w = []
        for i in range(len(L)):
            g = fit(L[:i] + L[i + 1:], FLOOR)
            if g: w.append(abs(g["rate"] - q) / np.hypot(g["err"], sq))
        loo = "%.1f" % min(w) if w else ""
        if c["planet"] in UNRELIABLE: v, note = "undecided", UNRELIABLE[c["planet"]]
        if c["planet"] == "TrES-5 b": note = "space baseline only 3 years; not independent confirmation"
        if c["planet"] == "HAT-P-7 b": note = "a real drift, caused by a third star (Yang, Su & Winn 2025)"
    verdicts.append([c["planet"], c["paper"], q, sq] + (["%.2f" % f["rate"], "%.2f" % f["err"], f["n"], "%.1f" % d] if f else ["", "", len(sp(c["planet"])), ""]) + [loo, v, note])
with open(os.path.join(HERE, "verdicts.csv"), "w") as h:
    w = csv.writer(h, lineterminator="\n")
    w.writerow("planet,paper,claimed,claimed_err,space_only,space_only_err,n_space_times,sigma_apart,sigma_apart_worst_leave_one_out,verdict,note".split(","))
    w.writerows(verdicts)
out["claims_tested"] = len(verdicts); out["verdict_counts"] = {k: sum(v[9] == k for v in verdicts) for k in {v[9] for v in verdicts}}
out["space_only"] = {p: fit(sp(p), FLOOR) for p in space if fit(sp(p), FLOOR)}

# 2. WASP-80 b: four listed times come from a paper that used UTC; one lacks the light travel time
p = "WASP-80 b"; ERA = 2460230.0     # end of the TESS data used by the 2024 claim
utc = lambda x: "551A..80T" in x[3]
sed = lambda x: abs(x[1] - 2456459.80958) < 3e-5
add = lambda x, s: (x[0], x[1] + s / DAY) + x[2:]
fix_utc = lambda x: add(x, light_travel_and_clock(p, x[1])[1]) if utc(x) else x
fix_ltt = lambda x: add(x, light_travel_and_clock(p, x[1])[0]) if sed(x) else x
base = [x for x in lit[p] if not sed(x)]
out[p] = {
    "claim_list_as_published": fit(base + sp(p, ERA, "TESS")),
    "claim_list_utc_fixed": fit([fix_utc(x) for x in base] + sp(p, ERA, "TESS")),
    "all_times_as_published": fit(lit[p] + sp(p), FLOOR),
    "all_times_both_fixed": fit([fix_ltt(fix_utc(x)) for x in lit[p]] + sp(p), FLOOR),
    "n_utc_times": sum(map(utc, lit[p])),
    "utc_to_tdb_s": light_travel_and_clock(p, 2456125.41751)[1],
    "light_travel_time_2013_06_16_s": light_travel_and_clock(p, 2456459.80958)[0],
}
# the same three transits, re-fitted from their light curves by Wang et al. 2021 (2021ApJS..255...15W)
D = [((y[1] - x[1]) * DAY, np.hypot(x[2], y[2]) * DAY) for x in base if utc(x) for y in base if "255...15W" in y[3] and x[0] == y[0] and "562A" in x[3]]
d, s = map(np.array, zip(*D)); w = s**-2
out[p]["refit_minus_listed_s"] = [[round(a, 1), round(b, 1)] for a, b in D]
out[p]["refit_minus_listed_mean_s"] = [float(np.sum(w * d) / w.sum()), float(w.sum() ** -0.5)]
five = [x for x in lit[p] if x[3].strip().endswith("562A.126M")]
w = np.array([x[2] for x in five]) ** -2.0; m = np.sum(w * np.array([x[1] - 2456459 for x in five])) / w.sum() + 2456459
one = [x for x in lit[p] if sed(x)][0]
out[p]["sedaghati_minus_mancini_s"] = (one[1] - m) * DAY

# 3. WASP-17 b: one time
p = "WASP-17 b"; ben = lambda x: abs(x[1] - 2454559.18608) < 1e-4
ltt, clk = light_travel_and_clock(p, 2454559.18608)
O = [x for x in lit[p] if not ben(x)] + sp(p)
E, T, e = map(np.array, list(zip(*O))[:3]); e = np.hypot(e, FLOOR / DAY); c = np.polyfit(E, T - T[0], 1, w=1 / e); b = [x for x in lit[p] if ben(x)][0]
out[p] = {
    "claim_list_as_published": fit(lit[p] + sp(p, ERA, "TESS")),
    "claim_list_without_it": fit([x for x in lit[p] if not ben(x)] + sp(p, ERA, "TESS")),
    "claim_list_light_travel_removed": fit([add(x, -ltt) if ben(x) else x for x in lit[p]] + sp(p, ERA, "TESS")),
    "all_times_light_travel_removed": fit([add(x, -ltt) if ben(x) else x for x in lit[p]] + sp(p), FLOOR),
    "bento_time_minus_line_s": (b[1] - T[0] - np.polyval(c, b[0])) * DAY, "light_travel_time_s": ltt, "tdb_minus_utc_s": clk}
near = [x for x in lit[p] if "2108A" in x[3]][0]; P = c[0]
out[p]["bento_minus_anderson2011_s"] = [(b[1] - near[1] - P * (b[0] - near[0])) * DAY, np.hypot(b[2], near[2]) * DAY]

# 4. HATS-6 b: the published ephemeris (Wu et al. 2026, their Table 5) against later transits
p = "HATS-6 b"; t0, P0, dP = 2458469.3112296, 3.325260402, 230.5 / MS_PER_YR
S = [(int(r["epoch"]), float(r["bjd_tdb"]), float(r["err_d"])) for r in rows("hats6_single_transits.csv")]
late = [x for x in S if x[1] > 2461000]; n = [round((x[1] - t0) / P0) for x in late]
d = np.array([(x[1] - (t0 + P0 * k + 0.5 * P0 * dP * k * k)) * DAY for x, k in zip(late, n)]); w = np.array([x[2] * DAY for x in late]) ** -2.0
J = [x[:3] for x in sp(p) if x[3] == "JWST"]; W = [x[:3] for x in lit[p] if x[3] == "IW22 TESS"]
out[p] = {
    "late_transits_n": len(late), "observed_minus_published_quadratic_s": float(np.sum(d * w) / w.sum()), "err_s": float(w.sum() ** -0.5),
    "tess_to_2021_plus_jwst": fit(W + J), "plus_our_2025_2026_transits": fit(W + J + [x for x in S if x[1] > 2460400]),
    "space_only_all_sectors": fit(sp(p), FLOOR)}

# 5. WASP-45 b and WASP-46 b: one table
for p in ("WASP-45 b", "WASP-46 b"):
    out[p] = {"all_times": fit(lit[p] + sp(p, ERA, "TESS")), "without_ciceri2016_table": fit([x for x in lit[p] if x[3].strip() != "2016MNRAS.456..990C"] + sp(p, ERA, "TESS"))}

# 6. Second timing code
out["second_code"] = {}
for p, R in space.items():
    if any(r["second_code_bjd_tdb"] for r in R):
        L = [(int(r["second_code_epoch"] or r["epoch"]), float(r["second_code_bjd_tdb"] or r["bjd_tdb"]), float(r["second_code_err_d"] or r["err_d"])) for r in R]
        out["second_code"][p] = fit(L, FLOOR)

json.dump(out, open(os.path.join(HERE, "results.json"), "w"), indent=1, default=float)
show = lambda f: "%8.1f +- %.1f (unscaled %.1f)  chi2 %.0f -> %.0f  n=%d" % (f["rate"], f["err"], f["err_unscaled"], f["chi2_linear"], f["chi2_quadratic"], f["n"])
for p in ("WASP-80 b", "WASP-17 b", "HATS-6 b", "WASP-45 b", "WASP-46 b"):
    print("\n" + p)
    for k, v in out[p].items(): print("  %-36s" % k, show(v) if isinstance(v, dict) else v)
print("\n", out["claims_tested"], "claims:", out["verdict_counts"])
for v in verdicts:
    if v[9] == "contradicted": print("  contradicted: %-11s %-9s claimed %8.1f +- %5.1f, space only %s +- %s, %s sigma (worst leave-one-out %s)" % (*v[:6], v[7], v[8]))
print("\nsecond code:"); [print("  %-11s" % p, show(f)) for p, f in out["second_code"].items() if f]
