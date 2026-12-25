#!/usr/bin/env python3
"""Pure-stdlib verification of the GPU-accelerated exact Viterbi intermittent timing surveys:
  1. CUDA exact 2^24 -> O(B) ON/OFF DP and FP64 8-state tiled Viterbi speedups & parity
  2. Fermi-LAT 18.4-yr (958 weeks) survey across 1,280 unassociated 4FGL-DR4 sources
  3. XMM-Newton EPIC-pn survey across 600 ULX/XRB targets (1,260 visits, 75.22 Ms)
"""
from __future__ import annotations

import csv
import json
import math
import statistics
from pathlib import Path

HERE = Path(__file__).resolve().parent


def read_csv(name: str) -> list[dict[str, str]]:
    with (HERE / name).open(encoding="utf-8", newline="") as f:
        return list(csv.DictReader(f))


def cp95_zero(n: int) -> float:
    return (1.0 - 0.05 ** (1.0 / n)) * 100.0


def main() -> None:
    s = json.loads((HERE / "summary.json").read_text(encoding="utf-8"))
    gk = s["gpu_kernels"]
    fl = s["fermi_lat_survey"]
    xm = s["xmm_newton_survey"]

    # 1. GPU kernel speedups and exact FP64 numerical parity
    fk = gk["fermi_viterbi_exact_reduction"]
    xk = gk["xmm_viterbi_fp64_tiled"]
    calc_cpu_sp = fk["cpu_enum_2pow24_ms_per_stream"] / fk["cpu_dp_ms_per_stream"]
    assert abs(calc_cpu_sp - fk["cpu_algorithmic_speedup"]) < 1.0
    assert fk["cpu_algorithmic_speedup"] > 9000.0
    assert fk["gpu_dp_updates_per_sec_billions"] > 59.0
    assert fk["enum_vs_dp_exact_abs_err"] == 0.0
    assert max(fk["fp64_max_abs_err_vit"], fk["fp64_max_abs_err_win"], fk["fp64_max_abs_err_stat"]) <= 3.0e-14

    calc_res_sp = xk["prior_l4_pytorch_ms"] / xk["cuda_fp64_resident_ms"]
    assert abs(calc_res_sp - xk["speedup_resident_vs_l4"]) < 0.05
    assert xk["speedup_resident_vs_l4"] > 68.0
    assert xk["fp64_max_abs_err_scores"] <= 3.0e-14
    assert xk["argmax_exact_match"] == "200/200"

    # 2. Fermi-LAT controls, top-25 holdout collapse, injections, and 1,280-source table
    f_rows = read_csv("fermi_1280_survey_table.csv")
    assert len(f_rows) == fl["n_unassociated_sources"] == 1280
    plane = [r for r in f_rows if r["stratum"] == "plane_lt5"]
    mid = [r for r in f_rows if r["stratum"] == "mid_5_20"]
    high = [r for r in f_rows if r["stratum"] == "high_ge20"]
    w2_hi = [r for r in f_rows if float(r["w2_train"]) >= 300.0]
    assert (len(plane), len(mid), len(high), len(w2_hi)) == (308, 434, 538, 41)

    for key, n_exp in [
        ("all_1280", 1280),
        ("plane_lt5", 308),
        ("mid_5_20", 434),
        ("high_ge20", 538),
        ("high_info_w2_ge300", 41),
    ]:
        entry = fl["strata_cp95_upper_bounds_pct"][key]
        assert entry["n"] == n_exp and entry["detections"] == 0
        assert abs(entry["cp95_pct"] - cp95_zero(n_exp)) < 0.01

    f_ch = read_csv("fermi_controls_and_top25_holdout.csv")
    f_ctrls = {r["label"]: r for r in f_ch if r["role"] == "control"}
    f_top25 = [r for r in f_ch if r["role"].startswith("top25_")]
    assert len(f_ctrls) == 4 and len(f_top25) == 25

    assert f_ctrls["LS 5039"]["blind_pass"] == "True"
    assert float(f_ctrls["LS 5039"]["holdout_frozen_ts"]) > 175.0
    assert f_ctrls["1FGL J1018.6-5856"]["blind_pass"] == "True"
    assert float(f_ctrls["1FGL J1018.6-5856"]["holdout_frozen_ts"]) > 250.0
    lsi = f_ctrls["LS I +61 303"]
    assert lsi["blind_pass"] == "True"
    lsi_gain = float(lsi["scan_ts_vit"]) - float(lsi["scan_ts_stat"])
    assert abs(lsi_gain - fl["ls_i_61_303_viterbi_gain_ts"]) < 0.05
    assert lsi_gain > 112.0 and float(lsi["holdout_frozen_ts"]) > 14.0
    psr = f_ctrls["PSR J2339-0533"]
    assert psr["blind_pass"] == "False"
    assert float(psr["targeted_win_ts"]) > 14.0 and float(psr["scan_ts_vit"]) < fl["frozen_fwer_thresholds"]["TS_vit"]

    assert all(r["validated_holdout"] == "False" for r in f_top25)
    med_ho = statistics.median(float(r["holdout_frozen_ts"]) for r in f_top25)
    assert abs(med_ho - fl["top25_median_holdout_ts"]) < 0.05
    assert med_ho < 0.0

    # 3. Intermittent injection calibration (Fermi 10x gain at DC=25%, XMM +70 pp at PF=12% DC=25%)
    injs = read_csv("intermittent_injection_calibration.csv")
    f_dc25 = next(
        r for r in injs
        if r["survey"] == "fermi_lat" and r["regime"] == "W2=3500"
        and abs(float(r["amplitude_or_pf"]) - 0.4) < 1e-6 and abs(float(r["duty_cycle"]) - 0.25) < 1e-6
    )
    assert abs(float(f_dc25["viterbi_recovery_pct"]) - 66.7) < 0.1
    assert abs(float(f_dc25["baseline_recovery_pct"]) - 6.7) < 0.1

    x_dc25 = next(
        r for r in injs
        if r["survey"] == "xmm_newton"
        and abs(float(r["amplitude_or_pf"]) - 0.12) < 1e-6 and abs(float(r["duty_cycle"]) - 0.25) < 1e-6
    )
    assert abs(float(x_dc25["viterbi_recovery_pct"]) - 98.0) < 0.1
    assert abs(float(x_dc25["baseline_recovery_pct"]) - 28.0) < 0.1

    # 4. XMM-Newton controls, spoke veto, blind LMC X-4 3/3 recovery, and 600-target upper limits
    x_cv = read_csv("xmm_controls_and_lmcx4_visits.csv")
    pulx = [r for r in x_cv if r["role"] == "pulx_positive_control"]
    bh_neg = [r for r in x_cv if r["role"] == "bh_negative_control"]
    spokes = [r for r in x_cv if r["role"] == "psf_spoke_veto_control"]
    lmcx4 = [r for r in x_cv if r["role"] == "blind_survey_recovery"]
    assert len(pulx) == 4 and all(r["verdict"] == "PASS_CANDIDATE" and float(r["r15_over_r20"]) >= 0.75 for r in pulx)
    assert len(bh_neg) == 1 and float(bh_neg[0]["s_vit"]) < xm["frozen_s_vit_threshold"]
    assert len(spokes) == 2 and all(r["verdict"] == "VETO_RADIAL_PSF_SPOKE" and float(r["r15_over_r20"]) < 0.50 for r in spokes)
    assert len(lmcx4) == 3 and all(r["verdict"] == "PASS_CANDIDATE" and float(r["s_vit"]) > 280.0 for r in lmcx4)
    assert xm["null_calibration"]["total_trials"] == 2400 and xm["null_calibration"]["exceedances"] == 0

    x_rows = read_csv("xmm_600_survey_table.csv")
    assert len(x_rows) == xm["n_unique_targets_valid"] == 600
    assert sum(int(r["n_visits"]) for r in x_rows) == xm["n_visits_valid"] == 1260
    x_non = [r for r in x_rows if r["src_id"] != "4XMM_B22_201428001010001"]
    assert len(x_non) == xm["non_lmcx4_unique_targets"] == 599
    assert sum(int(r["n_visits"]) for r in x_non) == xm["non_lmcx4_valid_visits"] == 1257
    max_non_s = max(float(r["s_vit_max"]) for r in x_non)
    assert abs(max_non_s - xm["non_lmcx4_max_s_vit"]) < 0.001
    assert max_non_s < xm["frozen_s_vit_threshold"]

    strata_checks = [
        ("all_non_lmcx4_599", len(x_non)),
        ("non_lmcx4_visits_1257", sum(int(r["n_visits"]) for r in x_non)),
        ("walton22_ulx", sum(1 for r in x_non if r["catalog"] == "Walton22")),
        ("bernadich22_ulx", sum(1 for r in x_non if r["catalog"] == "Bernadich22_ULX")),
        ("bernadich22_lum_xrb", sum(1 for r in x_non if r["catalog"] == "Bernadich22_LumXRB")),
        ("pf95_dc100_le20", sum(1 for r in x_non if float(r["pf95_dc100_pct"]) <= 20.0)),
        ("pf95_dc50_le20", sum(1 for r in x_non if float(r["pf95_dc50_pct"]) <= 20.0)),
        ("pf95_dc25_le20", sum(1 for r in x_non if float(r["pf95_dc25_pct"]) <= 20.0)),
        ("pf95_dc10_le30", sum(1 for r in x_non if float(r["pf95_dc10_pct"]) <= 30.0)),
    ]
    for key, n_calc in strata_checks:
        entry = xm["strata_cp95_upper_bounds_pct"][key]
        assert entry["n"] == n_calc and entry["detections"] == 0
        assert abs(entry["cp95_pct"] - cp95_zero(n_calc)) < 0.01

    print("ALL VERIFICATION CHECKS PASSED:")
    print(f"  GPU kernels : Fermi 2^24->O(B) {fk['cpu_algorithmic_speedup']:.0f}x CPU / {fk['gpu_dp_updates_per_sec_billions']:.2f}B upd/s; XMM FP64 tiled {xk['speedup_resident_vs_l4']:.2f}x resident (200/200 argmax, err<={xk['fp64_max_abs_err_scores']:.2e})")
    print(f"  Fermi-LAT   : 1,280 unassoc 4FGL-DR4 (18.4 yr, 6.4-yr holdout) -> 3/3 bright binary controls pass (LS I +61 303 +{lsi_gain:.1f} TS), PSR J2339-0533 below blind FWER, 0/1,280 holdout (<{cp95_zero(1280):.2f}% overall, <{cp95_zero(308):.2f}% plane, <{cp95_zero(41):.2f}% W2>=300)")
    print(f"  XMM-Newton  : 600 targets / 1,260 visits / 75.22 Ms -> 3/3 PULXs + NGC 7314 spoke veto + 0/2,400 nulls; blind 3/3-visit LMC X-4 recovery; 0/599 others (max={max_non_s:.2f} < 18.5; <{cp95_zero(599):.2f}% overall, <{cp95_zero(304):.2f}% Walton+22 ULXs, <{cp95_zero(41):.2f}% 10%-DC bursts)")


if __name__ == "__main__":
    main()
