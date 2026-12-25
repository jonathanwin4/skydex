#!/usr/bin/env python3
"""Recomputes the numbers of the SN 2021kos entry from the tables in this folder. Standard library only."""
import csv
import json
import math
import statistics as st
from pathlib import Path

HERE = Path(__file__).resolve().parent
M = json.loads((HERE / "measurements.json").read_text())
FAIL = []


def rows(name):
    with open(HERE / name, newline="") as f:
        return list(csv.DictReader(f))


def check(label, value, expected, tol):
    ok = abs(value - expected) <= tol
    if not ok:
        FAIL.append(label)
    print(f"{'ok  ' if ok else 'FAIL'} {label}: {value:.4g} (entry {expected:g})")


def mad(x):
    m = st.median(x)
    return 1.4826 * st.median([abs(v - m) for v in x])


def wmean(pairs):
    w = [1 / e ** 2 for _, e in pairs]
    return sum(v * k for (v, _), k in zip(pairs, w)) / sum(w), sum(w) ** -0.5


# 1. VLASS: noise from 500 blank positions per epoch, then before against after
ctl, V = rows("vlass_controls.csv"), {}
for r in rows("vlass_epochs.csv"):
    s = mad([float(c["flux"]) for c in ctl if c["epoch"] == r["epoch"] and c["image"] == r["image"]])
    check(f"VLASS {r['epoch']} {r['image']} noise (mJy)", s, float(r["sigma"]), 0.002)
    V[r["epoch"], r["image"]] = (float(r["flux"]), s)
    print(f"     {r['start_utc'][:10]} day {r['day']}: {float(r['flux']):.2f} +- {s:.2f} mJy, S/N {float(r['flux'])/s:.1f}")
before, after = wmean([V["1.1", "ql"], V["2.1", "ql"]]), wmean([V["3.1", "ql"], V["4.1", "ql"]])
change = (after[0] - before[0], math.hypot(before[1], after[1]))
R = M["results"]
check("VLASS before (mJy)", before[0], R["vlass_before_mjy"][0], 0.005)
check("VLASS after (mJy)", after[0], R["vlass_after_mjy"][0], 0.005)
check("VLASS after, S/N", after[0] / after[1], 7.4, 0.1)
check("VLASS change (mJy)", change[0], R["vlass_change_mjy"][0], 0.005)
check("VLASS change, S/N", change[0] / change[1], 4.3, 0.1)
steady = M["host"]["vla_1.39_GHz_march_2011"]["brightest_component_mjy_beam"][0]
index = math.log(after[0] / steady) / math.log(3.0 / 1.39)
check("spectral index a steady source would need between 1.39 and 3 GHz", index, 1.8, 0.05)

check("changes this large expected by chance among all objects measured", M["objects_measured_in_vlass"] * M["vlass_empirical_chance"]["value"], 1.2, 0.1)

# 2. ASKAP 888 MHz: reference epochs against October 2024 to June 2026, 18.5 arcsec beam
A = rows("askap_888_epochs.csv")
E = [r for r in A if r["excess18"]]
ref = [(float(r["excess18"]), float(r["err18"])) for r in E if r["reference_epoch"] == "True"]
late = [r for r in E if 60599 < float(r["mjd"]) < 61200]
high = [(float(r["excess18"]), float(r["err18"])) for r in late]
chi2 = lambda p: sum(((v - wmean(p)[0]) / e) ** 2 for v, e in p)
print(f"     reference epochs {len(ref)}, chi2 {chi2(ref):.1f} for {len(ref)-1} dof; later epochs {len(high)}, chi2 {chi2(high):.1f} for {len(high)-1} dof")
check("888 MHz, chi2 of the later epochs", chi2(high), 26.4, 0.3)
check("888 MHz, mean rise from single epochs (mJy)", wmean(high)[0], R["askap_888_rise_mjy"], 0.05)
check("888 MHz, rise over its error", R["askap_888_rise_mjy"] / M["askap_888_mean_excess_error_mjy"]["value"], 13.8, 0.2)
extra = math.sqrt(max(0, st.variance([v for v, _ in high]) - st.fmean([e * e for _, e in high])))
check("888 MHz, scatter beyond the errors (mJy)", extra, 0.41, 0.02)
first = min(float(r["mjd"]) for r in late)
seen = next(float(r["mjd"]) for r in rows("vlass_epochs.csv") if r["epoch"] == "3.1" and r["image"] == "ql")
check("months from the first VLASS detection to the 888 MHz rise", (first - seen) / 30.44, 21, 0.5)
q = M["askap_1367"]
check("1367 MHz rise (mJy)", q["flux_mjy"][1] - q["flux_mjy"][0], q["difference_mjy"], 0.01)
tot = math.hypot(q["noise_mjy"], q["flux_scale_error_mjy"])
check("1367 MHz, error with flux scales (mJy)", tot, 0.37, 0.01)
check("1367 MHz, rise over that error", q["difference_mjy"] / tot, 4.7, 0.1)

# 3. field source of 6.5 mJy in the same images: does it change at the same time?
N = [r for r in rows("neighbours.csv") if r["telescope"] == "ASKAP" and int(r["MHz"]) < 1000 and float(r["flux_mJy"]) < 10]
when = {r["scan"]: float(r["mjd"]) for r in A}
a = [float(r["flux_mJy"]) for r in N if when[r["image"]] < 60600]
b = [float(r["flux_mJy"]) for r in N if 60600 <= when[r["image"]] < 61200]
d, e = st.fmean(b) - st.fmean(a), math.hypot(st.stdev(a) / len(a) ** .5, st.stdev(b) / len(b) ** .5)
print(f"     6.5 mJy field source over the same two periods: change {d:+.2f} +- {e:.2f} mJy")
check("same, in units of its error (steady if below 3)", abs(d) / e, 0, 3)


# 4. positions of the change: Gaussian of known width fitted to the difference images
def locate(name, fwhm, radius, background=True):
    pts = [(float(r["dE"]), float(r["dN"]), float(r["mJy_beam"])) for r in rows(name)]
    pts = [p for p in pts if math.hypot(p[0], p[1]) < radius]
    s2 = 2 * (fwhm / 2.35482) ** 2
    zz = [p[2] for p in pts]
    n, sz, szz = len(zz), sum(zz), sum(z * z for z in zz)

    def cost(x, y):
        g = [math.exp(-((p[0] - x) ** 2 + (p[1] - y) ** 2) / s2) for p in pts]
        sg, sgg, sgz = sum(g), sum(k * k for k in g), sum(k * z for k, z in zip(g, zz))
        if background:
            amp = (n * sgz - sg * sz) / (n * sgg - sg * sg)
            bg = (sz - amp * sg) / n
        else:
            amp, bg = sgz / sgg, 0.0
        return szz - amp * sgz - bg * sz, amp

    x = y = 0.0
    for step in (2.0, 0.5, 0.1, 0.02):
        _, x, y = min((cost(x + i * step, y + j * step)[0], x + i * step, y + j * step) for i in range(-5, 6) for j in range(-5, 6))
    return x, y, cost(x, y)[1]


sn, nu = M["positions_deg_icrs"]["supernova"], M["positions_deg_icrs"]["nucleus"]
nE = (nu["ra"] - sn["ra"]) * 3600 * math.cos(math.radians(sn["dec"]))
nN = (nu["dec"] - sn["dec"]) * 3600
check("nucleus from supernova (arcsec)", math.hypot(nE, nN), 7.6, 0.05)
kpc = math.hypot(nE, nN) / 206265 * M["distance_mpc"]["value"] * 1000
check("same, projected (kpc)", kpc, 1.1, 0.05)
pe = M["askap_position_errors_arcsec"]
s_v = M["vlass_beam_common_arcsec"] / 2.35482 / 7.4
for lab, f, w, rad, err, want in (("VLASS 3 GHz", "vlass_after.csv", 3.15, 3.2, (s_v, s_v), (0.4, 8.0)),
                                  ("ASKAP 888 MHz", "askap_888_difference.csv", 18.5, 14.8, (pe["888_MHz"]["east"], pe["888_MHz"]["north"]), (1.3, 6.4)),
                                  ("ASKAP 1367 MHz", "askap_1367_difference.csv", 12.6, 10.1, (pe["1367_MHz"]["east"], pe["1367_MHz"]["north"]), (1.3, 7.8))):
    x, y, amp = locate(f, w, rad, background=lab.startswith("ASKAP"))
    print(f"     {lab}: {x:+.2f} +- {err[0]:.2f} E, {y:+.2f} +- {err[1]:.2f} N arcsec, amplitude {amp:.2f} mJy/beam")
    check(f"{lab}, distance from the supernova (arcsec)", math.hypot(x, y), want[0], 0.12)
    check(f"{lab}, distance from the nucleus (arcsec)", math.hypot(x - nE, y - nN), want[1], 0.12)
    print(f"     chi2 (2 dof): supernova {(x/err[0])**2+(y/err[1])**2:.1f}, nucleus {((x-nE)/err[0])**2+((y-nN)/err[1])**2:.0f}")

last = next(r for r in A if r["scan"] == "SB88807")
check("27 September 2026 image, change with free background (mJy)", float(last["excess25"]), M["image_of_2026-09-27_mjy"]["with_free_background"][0], 0.01)
aug = next(r for r in E if r["scan"] == "SB87149")
check("1 August 2026, change (mJy)", float(aug["excess18"]), 0.6, 0.05)

# 5. luminosity and spectrum
area = 4 * math.pi * (M["distance_mpc"]["value"] * 3.0857e24) ** 2
L = lambda mjy: area * mjy * 1e-26
check("3 GHz luminosity, November 2025 (1e26 erg/s/Hz)", L(V["4.1", "ql"][0]) / 1e26, R["luminosity_3_GHz_nov_2025"] / 1e26, 0.05)
check("888 MHz luminosity of the rise (1e27 erg/s/Hz)", L(R["askap_888_rise_mjy"]) / 1e27, 1.9, 0.06)
near = wmean([(float(r["excess18"]), float(r["err18"])) for r in E if r["scan"] in ("SB77954", "SB80116")])
f3, s3 = V["4.1", "ql"]
lev = math.log(3.0 / 0.8875)
check("spectral index 0.89 to 3 GHz, late 2025", math.log(f3 / near[0]) / lev, -0.6, 0.05)
print(f"     error {math.hypot(s3 / f3, near[1] / near[0]) / lev:.2f}")
add = M["excess_at_888_MHz_in_2022_to_2024_over_2020_mjy"]["with_free_background"][0]
check("same, if the 2022 to 2024 level already held supernova flux", math.log(f3 / (near[0] + add)) / lev, -1.0, 0.05)

print("ALL CHECKS PASSED" if not FAIL else "FAILED: " + "; ".join(FAIL))
raise SystemExit(1 if FAIL else 0)
