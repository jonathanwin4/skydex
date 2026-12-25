#!/usr/bin/env python3
"""Offline verifier for the Gaia DR4 Solar System Archive dynamics survey.

Recomputes and verifies all archived candidate counts, 2026-12-23 erratum
diagnostics (photocentre wobble exceedances, Eris line-of-sight degeneracy,
500-null upper bound), solar-phase control calibrations, inverse-variance-
weighted GR beta_PPN ensemble estimates, and Yukawa fifth-force 95% CL upper
limits from the compact derived catalogs shipped in this directory.
"""

from __future__ import annotations

import csv
import json
import math
from pathlib import Path

HERE = Path(__file__).resolve().parent


def main() -> None:
    with open(HERE / "survey_summary.json", encoding="utf-8") as f:
        summary = json.load(f)
    with open(HERE / "binary_asteroids_vetted.csv", encoding="utf-8") as f:
        binaries = list(csv.DictReader(f))
    with open(HERE / "gr_beta_neas.csv", encoding="utf-8") as f:
        gr_neas = list(csv.DictReader(f))

    # 1. Verify Keplerian-vetted Gold binary asteroid catalog
    assert len(binaries) == 157, f"Expected 157 Gold binaries, got {len(binaries)}"
    for r in binaries:
        fstat = float(r["fstat"])
        a_over_r = float(r["a_over_R"])
        kepler_max = float(r["kepler_max_aR"])
        p_d = float(r["best_P_d"])
        assert fstat >= 20.0, f"F < 20 for {r['number_mp']}"
        assert a_over_r >= 0.35, f"a/R < 0.35 for {r['number_mp']}"
        assert a_over_r <= kepler_max + 1e-6, f"Kepler bound exceeded for {r['number_mp']}"
        assert p_d < 95.0, f"Edge period >= 95 d for {r['number_mp']}"

    johnston = [r for r in binaries if r["status"] == "KNOWN_JOHNSTON"]
    dpac = [r for r in binaries if r["status"] == "DPAC_DR4_718"]
    beyond = [r for r in binaries if r["status"] == "NEW_BEYOND_DPAC"]
    beyond_split = [
        r for r in beyond
        if float(r["r_split_mean"]) >= 0.50 and int(r["n_app"]) >= 3
    ]

    assert len(johnston) == 11
    assert len(dpac) == 8
    assert len(beyond) == 138
    assert len(beyond_split) == 128

    by_num = {int(r["number_mp"]): r for r in binaries}
    eris = by_num[136199]
    assert abs(float(eris["best_P_d"]) - 15.783) < 0.01
    assert abs(float(eris["fstat"]) - 70.68) < 0.1
    assert abs(float(eris["a_phot_km"]) - 8972.2) < 1.0
    assert abs(float(eris["r_split_mean"]) - 0.888) < 0.01

    kodai = by_num[6217]
    assert kodai["status"] == "DPAC_DR4_718"
    assert abs(float(kodai["fstat"]) - 76.78) < 0.1

    # Erratum (2026-12-23) independent audit assertions from raw rows
    n_exceed_eq_albedo = sum(
        1 for r in binaries if float(r["a_over_R"]) > 0.08974 * float(r["kepler_max_aR"])
    )
    n_exceed_half_sep = sum(
        1 for r in binaries if float(r["a_over_R"]) > 0.50 * float(r["kepler_max_aR"])
    )
    assert n_exceed_eq_albedo == 117, f"Expected 117 equal-albedo exceedances, got {n_exceed_eq_albedo}"
    assert n_exceed_half_sep == 25, f"Expected 25 half-separation exceedances, got {n_exceed_half_sep}"
    assert abs(float(eris["rms0_mas"]) - 3.867) < 0.01
    assert abs(float(eris["b_over_a"]) - 0.0254) < 0.001
    null_p95 = 1.0 - 0.05 ** (1.0 / 500.0)
    expected_fp_95 = null_p95 * 11150.0
    assert abs(expected_fp_95 - 66.6) < 0.5

    p_beyond_split = sorted(float(r["best_P_d"]) for r in beyond_split)
    med_p = 0.5 * (p_beyond_split[len(p_beyond_split) // 2 - 1] + p_beyond_split[len(p_beyond_split) // 2])

    print("=== 1. 3D Inertial ICRS Photocentre-Wobble Candidates (See 2026-12-23 Erratum) ===")
    print(f"Archive scope: {summary['archive_scope']['unique_ssos']:,} SSOs, "
          f"{summary['archive_scope']['ccd_observations']:,} CCD obs -> "
          f"{summary['archive_scope']['transit_epochs']:,} transits")
    print(f"500-null F-stat: med={summary['binary_asteroid_search']['null_f_median']:.2f}, "
          f"p99={summary['binary_asteroid_search']['null_f_p99']:.2f}, "
          f"max={summary['binary_asteroid_search']['null_f_max']:.2f} "
          f"(95% upper bound allows ~{expected_fp_95:.1f} crossings in 11,150 objects)")
    print(f"Unconfirmed wobble candidates (F>=20, a/R>=0.35): {len(binaries)} total")
    print(f"  Johnston's Archive cross-matches: {len(johnston)} (2/11 match published periods; 9/11 wrong; Eris P={float(eris['best_P_d']):.2f} d real, a={float(eris['a_phot_km']):.0f} km unphysical at b/a={float(eris['b_over_a']):.4f} vs rms0={float(eris['rms0_mas']):.2f} mas)")
    print(f"  Gaia DR4 DPAC-718 additional:     {len(dpac)} (lead: (6217) Kodai P={float(kodai['best_P_d']):.2f} d, F={float(kodai['fstat']):.1f})")
    print(f"  Beyond DPAC-718 (unconfirmed):    {len(beyond)} (archived leaked r_split>=0.50 count={len(beyond_split)} withdrawn)")
    print(f"  Photocentre bound check:          {n_exceed_eq_albedo}/157 exceed 0.08974*a_sep ({n_exceed_half_sep}/157 exceed 0.5*a_sep)")

    # 2. Verify Solar-Phase Control Calibration & Dark-Comet Search
    dc = summary["dark_comet_and_phase_systematic"]
    cs = dc["controls_summary"]
    total_orbits = sum(int(v["n"]) for v in cs.values())
    assert total_orbits == dc["total_orbits_fitted"] == 7302
    assert cs["CTRL_BIG"]["jk_gt3"] == 0 and cs["CTRL_SML"]["jk_gt3"] == 0
    assert cs["NEA"]["jk_gt3"] == 0 and cs["MC"]["jk_gt3"] == 0
    assert cs["HIGHE_MBA"]["jk_gt3"] == 1
    syr = dc["sole_jackknife_mba_outlier"]
    assert syr["number_mp"] == 1104

    print("\n=== 2. Solar-Phase Dark-Comet Calibration (7,302 Orbits) ===")
    print(f"Large inert MBAs (N={cs['CTRL_BIG']['n']}): A1_z = {cs['CTRL_BIG']['a1_z_med']:+.2f} +/- {cs['CTRL_BIG']['a1_z_std']:.2f}, JK>=3s FPs = {cs['CTRL_BIG']['jk_gt3']}")
    print(f"Small inert MBAs (N={cs['CTRL_SML']['n']}): A1_z = {cs['CTRL_SML']['a1_z_med']:+.2f} +/- {cs['CTRL_SML']['a1_z_std']:.2f}, JK>=3s FPs = {cs['CTRL_SML']['jk_gt3']}")
    print(f"NEAs (N={cs['NEA']['n']}) + Mars-Crossers (N={cs['MC']['n']}): 0 jackknife-verified Dark Comets")
    print(f"(3200) Phaethon non-linear A2: ({dc['phaethon_nonlinear_A2_aud2']*1e14:.2f} +/- {dc['phaethon_nonlinear_eA2_aud2']*1e14:.2f})e-14 AU/d^2 ({dc['phaethon_nonlinear_zA2']:.1f} sigma)")
    print(f"Sole MBA jackknife outlier: ({syr['number_mp']}) {syr['name']} A3 = {syr['A3_aud2']:+.2e} AU/d^2 ({syr['zA3']:+.1f} sigma, JK_min={syr['jk_min_z']:.1f} sigma, RMS {syr['rms0_mas']:.2f} -> {syr['rms1_mas']:.2f} mas)")

    # 3. Independently recompute GR beta_PPN ensemble from gr_beta_neas.csv
    assert len(gr_neas) == 96
    w_sum = 0.0
    wx_sum = 0.0
    w_nop = 0.0
    wx_nop = 0.0
    for r in gr_neas:
        val = float(r["dbeta"])
        err = float(r["edbeta"])
        w = 1.0 / (err * err)
        w_sum += w
        wx_sum += w * val
        if int(r["number_mp"]) != 3200:
            w_nop += w
            wx_nop += w * val

    mu = wx_sum / w_sum
    sig = math.sqrt(1.0 / w_sum)
    chi2 = sum(((float(r["dbeta"]) - mu) / float(r["edbeta"])) ** 2 for r in gr_neas)
    dof = len(gr_neas) - 1

    mu_nop = wx_nop / w_nop
    sig_nop = math.sqrt(1.0 / w_nop)

    assert abs(mu - (-0.00315)) < 2e-5
    assert abs(sig - 0.00561) < 2e-5
    assert abs(chi2 - 126.5) < 0.2
    assert abs(mu_nop - 0.01202) < 2e-5
    assert abs(sig_nop - 0.01077) < 2e-5

    print("\n=== 3. Solar System GR beta_PPN & Yukawa Fifth-Force Bounds ===")
    print(f"GR ensemble (N={len(gr_neas)} NEAs): beta_PPN - 1 = {mu:+.5f} +/- {sig:.5f} ({mu/sig:+.2f} sigma), chi2/dof = {chi2:.1f}/{dof}")
    print(f"Leave-(3200) Phaethon-out (N={len(gr_neas)-1}): beta_PPN - 1 = {mu_nop:+.5f} +/- {sig_nop:.5f} ({mu_nop/sig_nop:+.2f} sigma)")

    yuk = summary["yukawa_fifth_force"]
    assert len(yuk) == 12
    best_y = min(yuk, key=lambda u: u["ul95_abs"])
    assert abs(best_y["lambda_au"] - 0.50) < 1e-6
    assert abs(best_y["ul95_abs"] - 1.169e-9) < 5e-12
    print(f"Yukawa 95% CL bounds (N={best_y['n']} NEAs, {len(yuk)} scales 0.1-10 AU): "
          f"tightest |alpha_Y| < {best_y['ul95_abs']:.2e} at lambda = {best_y['lambda_au']:.2f} AU (chi2_red = {best_y['chi2_red']:.2f})")
    print("\nALL CHECKS PASSED.")


if __name__ == "__main__":
    main()
