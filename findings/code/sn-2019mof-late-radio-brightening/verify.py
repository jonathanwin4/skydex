#!/usr/bin/env python3
"""Recomputes the numbers of the entry from the shipped tables. Standard library only.
Run from the repository root: python3 -I -B findings/code/sn-2019mof-late-radio-brightening/verify.py"""
import csv, json, math, os, re, statistics as st
H = os.path.dirname(os.path.abspath(__file__))
rd = lambda f: list(csv.DictReader(open(os.path.join(H, f), encoding="utf-8")))
M = json.load(open(os.path.join(H, "measurements.json"), encoding="utf-8"))
bad = []
def check(name, got, want, tol):
    ok = abs(got - want) <= tol
    print(f"{'ok  ' if ok else 'FAIL'} {name}: {got:.4g} (entry {want:g})")
    if not ok: bad.append(name)
def mad(a):
    m = st.median(a); return 1.4826 * st.median([abs(x - m) for x in a])
def wmean(v):   # [(value, error)]
    w = [1 / e**2 for _, e in v]; return sum(x * k for (x, _), k in zip(v, w)) / sum(w), sum(w)**-.5
P = {r["image"]: r for r in rd("radio_photometry.csv")}
F = {k: (float(r["flux_mjy"]), float(r["err_mjy"])) for k, r in P.items()}

print("# noise of each image from beam fits at blank positions")
B = {}
for r in rd("blank_fits.csv"): B.setdefault(r["image"], []).append(float(r["flux_mjy"]))
for k in P: check(f"{k} noise", mad(B[k]), F[k][1], 0.002)

print("# VLASS epochs, mean of two visits")
V = {e: wmean([F[e + "_T03t01"], F[e + "_T04t01"]]) for e in ("1.2", "2.2", "3.2")}
for e, f, s in (("1.2", 0.46, 0.16), ("2.2", 3.69, 0.14), ("3.2", 4.57, 0.16)):
    check(f"VLASS {e} flux", V[e][0], f, 0.006); check(f"VLASS {e} error", V[e][1], s, 0.006)
d = V["3.2"][0] - V["1.2"][0]; s = math.hypot(V["3.2"][1], V["1.2"][1]); check("3 GHz rise 2019-2024", d, 4.11, 0.01); check("  its error", s, 0.23, 0.006); check("  in noise units", d / s, 18, 0.5)
x, y = F["1.2_T03t01"], F["1.2_T04t01"]; check("July 2019 visits differ, in sigma", abs(x[0] - y[0]) / math.hypot(x[1], y[1]), 2.4, 0.05)
check("3-sigma upper value before discovery", V["1.2"][0] + 3 * V["1.2"][1], 0.94, 0.02)
a, b = F["A1367_2020"], F["A1367_2024"]; d = b[0] - a[0]; s = math.hypot(a[1], b[1]); check("1367 MHz rise", d, 3.27, 0.01); check("  its error", s, 0.31, 0.006); check("  in noise units", d / s, 10.4, 0.1)
r = b[0] / a[0]; check("1367 MHz ratio", r, 5.0, 0.05); check("  its error", r * math.hypot(a[1] / a[0], b[1] / b[0]), 1.4, 0.05)
check("RACS 888 MHz 2020 limit, 3 sigma", 3 * F["A888_2020"][1], 1.3, 0.02)

print("# flux scale of the field")
Q = {}
for r in rd("field_flux_pairs.csv"): Q.setdefault((r["image_1"], r["image_2"]), []).append(float(r["flux_2_mjy"]) / float(r["flux_1_mjy"]))
x = Q[("A1367_2020", "A1367_2024")]; check("1367 MHz pairs", len(x), 24, 0); check("  median ratio", st.median(x), 1.02, 0.006); check("  scatter", mad(x), 0.055, 0.002)
for k, x in Q.items():
    if "T0" in k[0]: print(f"     VLASS {k[0]} to {k[1]}: n {len(x)}, median {st.median(x):.3f}, scatter {mad(x):.3f}")
check("VLASS largest departure of a median from 1", max(abs(st.median(x) - 1) for k, x in Q.items() if "T0" in k[0]), 0.06, 0.005)

print("# distance and luminosity")
C = M["cosmology"]; z = C["z"]; n = 2000; h = z / n
E = lambda q: 1 / math.sqrt(C["Om"] * (1 + q)**3 + 1 - C["Om"])
DL = 299792.458 / C["H0"] * (1 + z) * h / 3 * (E(0) + E(z) + 4 * sum(E((2*i - 1) * h) for i in range(1, n//2 + 1)) + 2 * sum(E(2*i * h) for i in range(1, n//2)))
A = 4 * math.pi * (DL * 3.0856776e24)**2; kpc = DL / (1 + z)**2 * 1e3 * math.pi / 648000
check("luminosity distance, Mpc", DL, 119, 0.5); check("kpc per arcsec", kpc, 0.55, 0.005)
L = lambda s: A * s * 1e-26 / (1 + z)
check("L(3 GHz) 2024 / 1e28", L(V["3.2"][0]) / 1e28, 7.5, 0.1)
pub = M["published_3ghz_luminosities"]; check("ratio to SN 2012ap", L(V["3.2"][0]) / pub["SN 2012ap (Ic-BL)"], 7.5, 0.2); check("ratio to PTF11qcj", L(V["3.2"][0]) / pub["PTF11qcj (Ic-BL)"], 0.67, 0.02)

print("# spectra: noise and flux-scale errors added in quadrature")
sv, sa = M["radio_flux_scale"]["vlass_scale_error"], M["radio_flux_scale"]["askap_scale_error"]
def alpha(lo, nl, el, hi, nh, eh): return math.log(hi[0] / lo[0]) / math.log(nh / nl), math.hypot(math.hypot(hi[1] / hi[0], eh), math.hypot(lo[1] / lo[0], el)) / math.log(nh / nl)
for nm, t, w, e in (("2022, 1.66 to 3 GHz", alpha(F["A1655_2022"], 1.65549, sa, V["2.2"], 3, sv), 0.4, 0.25), ("2022, 0.89 to 1.66 GHz", alpha(F["A888_2022"], .887491, sa, F["A1655_2022"], 1.65549, sa), 2.0, 0.5), ("2024, 1.37 to 3 GHz", alpha(F["A1367_2024"], 1.36749, sa, V["3.2"], 3, sv), 0.14, 0.15)):
    check(f"spectral index {nm}", t[0], w, 0.06); check("  its error", t[1], e, 0.06)
check("0.86-0.89 GHz growth 2022 to 2026", F["A855_2026"][0] / F["A888_2022"][0], 3.3, 0.05)

print("# positions, arcsec from the supernova")
G = M["positions_icrs"]; sN, sR = G["supernova_decam"], G["supernova_reported"]; cd = math.cos(math.radians(sN["dec"]))
check("reported position to ours", math.hypot((sN["ra"] - sR["ra"]) * cd, sN["dec"] - sR["dec"]) * 3600, 0.21, 0.01)
def mean_off(keys, common):
    o = []
    for ax in "en":
        m, e = wmean([(float(P[k][f"off_{ax}_arcsec"]), math.hypot(float(P[k][f"fit_err_{ax}"]), float(P[k][f"tie_err_{ax}"]))) for k in keys]); o.append((m, math.hypot(e, common)))
    return o
v = mean_off(["2.2_T03t01", "2.2_T04t01", "3.2_T03t01", "3.2_T04t01"], G["vlass_common_error_arcsec"]); k = mean_off(["A1655_2022", "A943_2024", "A1367_2024", "A855_2026"], 0)
for nm, (e_, n_), w in (("VLASS", v, (0.05, 0.06, 0.11, 0.06)), ("ASKAP", k, (-0.03, 0.15, 0.03, 0.15))):
    check(f"{nm} east", e_[0], w[0], 0.006); check("  error", e_[1], w[1], 0.006); check(f"{nm} north", n_[0], w[2], 0.006); check("  error", n_[1], w[3], 0.006)
def sep(p, t): return math.hypot(p[0][0] - t["off_e"], p[1][0] - t["off_n"]), math.hypot(p[1][1], t["err_n"])
for nm, t, w in (("photocentre", G["host_photocentre"], (0.65, 0.07, 0.73, 0.15)), ("brightest part", G["host_brightest_part"], (0.42, 0.11, 0.49, 0.18))):
    a, b = sep(v, t), sep(k, t); check(f"VLASS to host {nm}", a[0], w[0], 0.012); check("  error", a[1], w[1], 0.006); check(f"ASKAP to host {nm}", b[0], w[2], 0.012); check("  error", b[1], w[3], 0.012); print(f"     {a[0]/a[1]:.1f} and {b[0]/b[1]:.1f} standard errors")
T = {}
for r in rd("frame_ties.csv"):
    if r["used"] == "1": T.setdefault(r["image"], []).append((float(r["radio_minus_optical_e"]), float(r["radio_minus_optical_n"])))
for i, r in P.items():
    if i in T: check(f"{i} frame shift", math.hypot(st.median([q[0] for q in T[i]]) - float(r["frame_shift_e_arcsec"]), st.median([q[1] for q in T[i]]) - float(r["frame_shift_n_arcsec"])), 0, 0.002)

print("# host galaxy")
S = M["host_spectrum"]; g = lambda a, b: math.log10(S[a][0] / S[b][0])
check("log [O III]/Hbeta", g("OIII5007", "Hbeta"), 0.59, 0.01); check("  error", math.hypot(S["OIII5007"][1] / S["OIII5007"][0], S["Hbeta"][1] / S["Hbeta"][0]) / math.log(10), 0.07, 0.006)
nii = (S["NII6583"][0] + 3 * S["NII6583"][1]) / S["Halpha"][0]; check("[N II]/Halpha, 3-sigma upper value", nii, 0.16, 0.006)
print(f"     star-forming limit (Kewley 2006, eq. 1) of log [O III]/Hbeta: {0.61/(math.log10(nii) - 0.05) + 1.3:.2f} at that value, {0.61/(g('NII6583','Halpha') - 0.05) + 1.3:.2f} at the measured [N II]")
print(f"     [S II]/Halpha: log = {g('SII6716_6731','Halpha'):.2f}; star-forming limit there (eq. 2): {0.72/(g('SII6716_6731','Halpha') - 0.32) + 1.30:.2f}")
I = M["infrared"]["catwise2020"]; check("W1-W2", I["w1"][0] - I["w2"][0], 0.18, 0.01); check("  error", math.hypot(I["w1"][1], I["w2"][1]), 0.13, 0.006)
for b, w in (("W1", 3.85), ("W2", 4.09)):
    q = [(float(r["flux_nmgy"]), float(r["err_nmgy"])) for r in rd("wise_light_curve.csv") if r["band"] == b]; m = wmean(q)[0]; check(f"{b} reduced chi2, {len(q)} visits", sum(((f - m) / e)**2 for f, e in q) / (len(q) - 1), w, 0.05)
q = [(float(r["flux_nmgy"]), float(r["err_nmgy"]), float(r["mjd"])) for r in rd("wise_light_curve.csv") if r["band"] == "W1"]
pre, post = wmean([x[:2] for x in q if x[2] < 58699.6]), wmean([x[:2] for x in q if x[2] > 58699.6]); print(f"     W1 before {pre[0]:.1f} +- {pre[1]:.1f}, after {post[0]:.1f} +- {post[1]:.1f} nMgy")
X = M["xray_before_explosion"]; lx = A * X["counts_limit_95"] / (X["exposure_ks"] * 1e3 * X["fraction_of_time_on_a_chip"]) * X["flux_per_count_rate"]; check("X-ray limit / 1e40 erg/s", lx / 1e40, 2, 0.15)

print("# star formation of the host")
U = M["star_formation"]; f = 3.631e-20 * 10**(-0.4 * U["fuv_mag_ab"][0]); sfr = 4.42e-44 * A * f * 2.99792458e18 / U["fuv_wavelength_angstrom"]
s14 = sfr / 6.35e-29 / A * 1e26; ha = 5.37e-42 * A * S["Halpha"][0] * 1e-16
check("star formation rate, solar masses per year", sfr, 0.05, 0.006); check("expected 1.4 GHz flux, mJy", s14, 0.05, 0.006); print(f"     H-alpha in the 1 arcsec slit alone: {ha:.3f} solar masses per year")
a = F["A1367_2020"]; print(f"     December 2020 flux is {(a[0] - s14) / a[1]:.1f} noise units above that")

print("# size if synchrotron self-absorption sets the turnover")
day = float(P["3.2_T03t01"]["day"]); R = lambda nu: 8.8e15 * (V["3.2"][0] / 1e3)**(9/19) * DL**(18/19) * (5 / nu)
for nu, w, b in ((3.0, 1.0, 0.021), (1.4, 2.3, 0.047)): check(f"radius for a peak at {nu} GHz, 1e17 cm", R(nu) / 1e17, w, 0.06); check("  mean speed / c", R(nu) / (day * 86400 * 2.99792458e10), b, 0.002)

print("# chance alignment")
c = M["chance_alignment"]; p = c["vlass_sources_above_3p5mjy_per_deg2"] / 3600**2 * math.pi * c["radius_arcsec"]**2; check("chance per position / 1e-7", p * 1e7, 4, 0.5); check("times positions searched", p * c["positions_searched"], 0.004, 0.001)

print("# plot points of the entry")
md = os.path.join(H, "..", "..", os.path.basename(H) + ".md")
if os.path.isfile(md):
    t = open(md, encoding="utf-8").read(); pts = [tuple(map(float, x)) for x in re.findall(r"\[(-?[\d.]+), (-?[\d.]+), ([\d.]+)\]", t)]
    miss = [q for q in pts if not any(abs(q[0] - float(r["day"])) < 0.6 and abs(q[1] - float(r["flux_mjy"])) < 0.006 and abs(q[2] - float(r["err_mjy"])) < 0.006 for r in P.values())]
    check("points in the plot", len(pts), len(P), 0); check("points not in the table", len(miss), 0, 0)
print("ALL CHECKS PASS" if not bad else "FAILED: " + "; ".join(bad)); raise SystemExit(1 if bad else 0)
