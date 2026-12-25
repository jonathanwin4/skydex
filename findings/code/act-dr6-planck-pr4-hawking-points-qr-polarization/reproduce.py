#!/usr/bin/env python3
"""
Self-contained verification script for the ACT DR6.02 x Planck PR4
Conformal Cyclic Cosmology Hawking-Point & Recombination Q_r Polarization study.

Uses only the Python standard library to recompute and assert:
  1. Real-sky CMB peak Q_r positive calibration controls & curl-mode U_r nulls
  2. Frozen-coordinate multi-frequency achromaticity residuals & slope correlations
  3. First recombination radial E-mode (Q_r) Hartlap-corrected 12-bin covariance tests
  4. 1,000-simulation LCDM extreme-value & hot-cold parity nulls
  5. Blind multi-scale (5'-4 deg, 9,266 deg^2) injection-calibrated 95% CL bounds
"""
from __future__ import annotations

import csv
import json
import math
from pathlib import Path

HERE = Path(__file__).resolve().parent


def mean(xs: list[float]) -> float:
    return sum(xs) / len(xs)


def std_sample(xs: list[float]) -> float:
    m = mean(xs)
    return math.sqrt(sum((x - m) ** 2 for x in xs) / (len(xs) - 1))


def rms(xs: list[float]) -> float:
    return math.sqrt(sum(x * x for x in xs) / len(xs))


def pearson_r(xs: list[float], ys: list[float]) -> float:
    mx, my = mean(xs), mean(ys)
    num = sum((x - mx) * (y - my) for x, y in zip(xs, ys))
    den = math.sqrt(sum((x - mx) ** 2 for x in xs) * sum((y - my) ** 2 for y in ys))
    return num / den


def quad_form(vec: list[float], mat: list[list[float]], vec2: list[float]) -> float:
    total = 0.0
    for i, vi in enumerate(vec):
        row = mat[i]
        s = 0.0
        for j, vj in enumerate(vec2):
            s += row[j] * vj
        total += vi * s
    return total


def chi2_sf_even_df(chi2_val: float, df: int) -> float:
    """Exact upper-tail chi-square survival function for even degrees of freedom."""
    assert df % 2 == 0 and df > 0
    k = df // 2
    x = 0.5 * chi2_val
    term = 1.0
    poly = 1.0
    for m in range(1, k):
        term *= x / m
        poly += term
    return math.exp(-x) * poly


def eval_qr_covariance(block: dict) -> dict:
    d = block["obs_uK"]
    t = block["lcdm_template_uK"]
    invC = block["invC_lcdm_hartlap"]
    invC_r = block["invC_rand_hartlap"]
    df = block["n_bins"]

    diff = [di - ti for di, ti in zip(d, t)]
    chi2_lcdm = quad_form(diff, invC, diff)
    chi2_unpol = quad_form(d, invC, d)
    chi2_unpol_rand = quad_form(d, invC_r, d)

    denom = quad_form(t, invC, t)
    A_hat = quad_form(t, invC, d) / denom
    A_err = 1.0 / math.sqrt(denom)
    snr_unpol = A_hat / A_err
    z_lcdm = (A_hat - 1.0) / A_err
    dchi2 = chi2_unpol - chi2_lcdm

    return {
        "A_hat": A_hat,
        "A_err": A_err,
        "snr_unpol": snr_unpol,
        "z_lcdm": z_lcdm,
        "chi2_lcdm": chi2_lcdm,
        "p_lcdm": chi2_sf_even_df(chi2_lcdm, df),
        "chi2_unpol": chi2_unpol,
        "p_unpol": chi2_sf_even_df(chi2_unpol, df),
        "chi2_unpol_rand": chi2_unpol_rand,
        "delta_chi2": dchi2,
    }


def main() -> None:
    data = json.loads((HERE / "cmb_hawking_verification_data.json").read_text(encoding="utf-8"))

    # ------------------------------------------------------------------
    # 1. Real-sky CMB peak Q_r positive calibration controls
    # ------------------------------------------------------------------
    ctrl = data["positive_controls"]
    print("=== 1. Real-Sky CMB Peak Q_r Positive Calibration Controls ===")
    for key in [
        "planck_hot_t200",
        "planck_cold_t200",
        "act_hot_t200",
        "act_cold_t200",
        "act_hot_t150",
        "act_cold_t150",
        "act_hot_f090_t150",
        "act_hot_f150_t150",
    ]:
        c = ctrl[key]
        print(
            f"  {key:18s} | N={c['n_peaks']:4d} | Qr_in={c['Qr_inner_0p4_0p8_uK']:+.3f} uK | "
            f"Qr_out={c['Qr_outer_1p0_1p5_uK']:+.3f} uK | Qr SNR={c['Qr_ring_contrast_snr']:+6.1f}s | "
            f"Ur SNR={c['Ur_ring_contrast_snr']:+5.2f}s"
        )
    assert abs(ctrl["planck_hot_t200"]["Qr_ring_contrast_snr"] - (-17.702)) < 0.05
    assert abs(ctrl["planck_cold_t200"]["Qr_ring_contrast_snr"] - 19.379) < 0.05
    assert abs(ctrl["act_hot_t200"]["Qr_ring_contrast_snr"] - (-16.355)) < 0.05
    assert abs(ctrl["act_cold_t200"]["Qr_ring_contrast_snr"] - 15.857) < 0.05
    assert abs(ctrl["act_hot_t150"]["Qr_ring_contrast_snr"] - (-20.713)) < 0.05
    assert abs(ctrl["act_hot_f090_t150"]["Qr_ring_contrast_snr"] - (-20.7)) < 0.1
    assert abs(ctrl["act_hot_f150_t150"]["Qr_ring_contrast_snr"] - (-17.6)) < 0.1
    for key in ctrl:
        if "Ur_ring_contrast_snr" in ctrl[key]:
            assert abs(ctrl[key]["Ur_ring_contrast_snr"]) < 2.0

    # ------------------------------------------------------------------
    # 2. Frozen-coordinate catalog & multi-frequency achromaticity
    # ------------------------------------------------------------------
    print("\n=== 2. Frozen-Coordinate Multi-Frequency Achromaticity (N=18 total, N=10 dedup ACT) ===")
    with (HERE / "hawking_points_multifreq_table.csv").open(encoding="utf-8", newline="") as f:
        hp_rows = list(csv.DictReader(f))
    assert len(hp_rows) == 18

    dedup_all = [r for r in hp_rows if r["dedup"] == "True"]
    dedup_act = [r for r in hp_rows if r["dedup"] == "True" and r["in_act"] == "True"]
    assert len(dedup_all) == 17
    assert len(dedup_act) == 10

    hp01 = hp_rows[0]
    assert hp01["id"] == "HP01"
    assert abs(float(hp01["p143_s02"]) - (-0.01465)) < 1e-4
    assert abs(float(hp01["p070_s02"]) - (-0.01432)) < 1e-4
    assert abs(float(hp01["p143_rhdiff_s02"])) < 5e-5

    r_f090 = pearson_r([float(r["act90_s02"]) for r in dedup_act], [float(r["p143_tf90_s02"]) for r in dedup_act])
    r_f150 = pearson_r([float(r["act150_s02"]) for r in dedup_act], [float(r["p143_tf150_s02"]) for r in dedup_act])
    print(f"  ACT vs Planck*T_l slope correlation: f090 r={r_f090:.3f}, f150 r={r_f150:.3f}")
    assert abs(r_f090 - 0.825) < 0.002

    for col, label, exp_m, exp_sem in [
        ("eq_diff_150_90_uK", "ACT f150 - f090", -5.00, 2.07),
        ("eq_diff_220_150_uK", "ACT f220 - f150", +0.24, 16.55),
        ("eq_diff_dn_uK", "ACT f150 day+night - night", -1.61, 2.12),
        ("eq_diff_act150_p143_uK", "ACT f150 - Planck 143", -4.27, 3.01),
    ]:
        vals = [float(r[col]) for r in dedup_act]
        m = mean(vals)
        sem = std_sample(vals) / math.sqrt(len(vals))
        print(f"  {label:28s}: {m:+6.2f} +/- {sem:5.2f} uK (RMS={rms(vals):5.2f} uK)")
        assert abs(m - exp_m) < 0.05 and abs(sem - exp_sem) < 0.05

    # ------------------------------------------------------------------
    # 3. First recombination radial E-mode (Q_r) covariance tests
    # ------------------------------------------------------------------
    print("\n=== 3. Recombination Radial E-Mode (Q_r & U_r) Covariance Tests (12 bins) ===")
    qr_cov = data["qr_polarization_covariance"]
    results_qr = {}
    for key in ["planck_17hp_qr", "planck_17hp_ur_null", "act_10hp_qr", "act_10hp_ur_null", "planck_10hp_qr"]:
        res = eval_qr_covariance(qr_cov[key])
        results_qr[key] = res
        print(
            f"  {key:20s} | A={res['A_hat']:+.2f} +/- {res['A_err']:.2f} "
            f"(vs 0: {res['snr_unpol']:+.2f}s; vs LCDM: {res['z_lcdm']:+.2f}s) | "
            f"chi2_LCDM={res['chi2_lcdm']:5.2f}/12 (p={res['p_lcdm']:.3f}) | "
            f"chi2_unpol={res['chi2_unpol']:5.2f}/12 (p={res['p_unpol']:.4f}) | dChi2={res['delta_chi2']:+.2f}"
        )

    assert abs(results_qr["planck_17hp_qr"]["A_hat"] - 0.793) < 0.005
    assert abs(results_qr["planck_17hp_qr"]["snr_unpol"] - 4.795) < 0.01
    assert abs(results_qr["planck_17hp_qr"]["chi2_lcdm"] - 7.85) < 0.02
    assert abs(results_qr["planck_17hp_qr"]["p_lcdm"] - 0.797) < 0.005
    assert abs(results_qr["planck_17hp_qr"]["delta_chi2"] - 21.43) < 0.05
    assert abs(results_qr["act_10hp_qr"]["A_hat"] - 0.588) < 0.005
    assert abs(results_qr["act_10hp_qr"]["snr_unpol"] - 2.585) < 0.01
    assert abs(results_qr["act_10hp_ur_null"]["A_hat"]) < 0.01
    assert abs(results_qr["act_10hp_ur_null"]["chi2_unpol"] - 1.66) < 0.02
    assert abs(results_qr["planck_10hp_qr"]["A_hat"] - 0.562) < 0.005

    profs = qr_cov["act_vs_planck_0p1deg_24bin_profiles"]
    r_qr_ap = pearson_r(profs["act_10hp_qr_uK"], profs["planck_10hp_qr_uK"])
    print(f"  ACT vs Planck Q_r profile correlation across 10 shared HPs (0.2-2.6 deg): r = {r_qr_ap:+.3f}")
    assert abs(r_qr_ap - 0.591) < 0.002

    # ------------------------------------------------------------------
    # 4. 1,000-sim LCDM extreme-value & hot-cold parity null
    # ------------------------------------------------------------------
    print("\n=== 4. 1,000-Sim LCDM Extreme-Value & Hot-Cold Parity Null ===")
    ev = data["extreme_value_lcdm_1000mc"]
    print(
        f"  Planck steepest HOT: {ev['planck_steepest_hot']['obs_norm_sigma']:+.3f}s (p={ev['planck_steepest_hot']['p_value']:.3f}) | "
        f"COLD: {ev['planck_steepest_cold']['obs_norm_sigma']:+.3f}s (p={ev['planck_steepest_cold']['p_value']:.3f})"
    )
    print(
        f"  ACT    steepest HOT: {ev['act_steepest_hot']['obs_norm_sigma']:+.3f}s (p={ev['act_steepest_hot']['p_value']:.3f}) | "
        f"COLD: {ev['act_steepest_cold']['obs_norm_sigma']:+.3f}s (p={ev['act_steepest_cold']['p_value']:.3f})"
    )
    assert abs(ev["planck_steepest_hot"]["p_value"] - 0.207) < 0.002
    assert abs(ev["act_steepest_hot"]["p_value"] - 0.251) < 0.002
    assert abs(ev["planck_steepest_cold"]["obs_norm_sigma"]) > abs(ev["planck_steepest_hot"]["obs_norm_sigma"])
    assert abs(ev["act_steepest_cold"]["obs_norm_sigma"]) > abs(ev["act_steepest_hot"]["obs_norm_sigma"])
    assert abs(ev["act_hot_cold_top10_asym_K_per_rad"]["z_score"] - (-0.748)) < 0.01

    # ------------------------------------------------------------------
    # 5. Blind multi-scale search (15'-4 deg nominal; 5' withheld)
    # ------------------------------------------------------------------
    print("\n=== 5. Blind Multi-Scale Search (9,266.4 deg^2) & Nominal 95% CL Bounds ===")
    bm = data["blind_multiscale_search"]
    area_deg2 = bm["area_deg2"]
    f_sky = bm["f_sky"]
    with (HERE / "multiscale_bounds.csv").open(encoding="utf-8", newline="") as f:
        b_rows = list(csv.DictReader(f))
    assert len(b_rows) == 36

    bounds_500 = []
    bounds_500_uncapped = []
    for r in b_rows:
        fwhm = float(r["fwhm_arcmin"])
        amp = float(r["amp_uK"])
        eff = float(r["efficiency_5sig"])
        n_hot = int(r["n_hot_5sig_achrom"])
        n_cold = int(r["n_cold_5sig_achrom"])
        assert n_hot <= n_cold  # zero hot-over-cold excess at every scale
        if r["N_fullsky_95CL"] != "nan":
            key = f"{int(fwhm)}arcmin"
            ul_ev = bm["scales"][key]["poisson_ul95_events"]
            recomp_n95 = ul_ev / eff / f_sky
            recomp_sig95 = ul_ev / eff / area_deg2
            assert abs(recomp_n95 - float(r["N_fullsky_95CL"])) < 0.05
            assert abs(recomp_sig95 - float(r["sigma_95CL_per_deg2"])) < 1e-6
            if amp == 500.0:
                bounds_500.append((fwhm, eff, recomp_n95, recomp_sig95))
                if fwhm >= 15.0:
                    bounds_500_uncapped.append((fwhm, eff, recomp_n95, recomp_sig95))

    for fwhm, eff, n95, sig95 in bounds_500:
        tag = " [WITHHELD: max_peaks=60 cap]" if fwhm == 5.0 else " [nominal]"
        print(f"  +500 uK | FWHM={fwhm:5.0f}' | eff={eff*100:5.1f}% | N_HP,95 <= {n95:5.2f} | Sigma_95 <= {sig95:.2e} deg^-2{tag}")
    assert abs(min(x[1] for x in bounds_500) - 0.705) < 1e-4
    assert abs(max(x[1] for x in bounds_500) - 1.000) < 1e-4
    assert abs(min(x[2] for x in bounds_500) - 13.34) < 0.02
    assert abs(max(x[2] for x in bounds_500) - 22.35) < 0.02
    assert abs(max(x[2] for x in bounds_500_uncapped) - 22.00) < 0.02

    print("\nALL VERIFICATION ASSERTIONS PASSED.")


if __name__ == "__main__":
    main()
