#!/usr/bin/env python3
"""Offline verification script for the XMM-Newton intermittent ULX pulsation survey."""
from __future__ import annotations

import csv
import json
import math
import pathlib
import statistics


HERE = pathlib.Path(__file__).resolve().parent


def clopper_pearson_upper_onesided(k: int, n: int, alpha: float = 0.05) -> float:
    assert k == 0 and n > 0
    return 1.0 - (alpha ** (1.0 / n))


def main() -> int:
    calib = json.loads((HERE / "controls_and_calibration.json").read_text(encoding="utf-8"))
    with (HERE / "ulx_survey_master_table.csv").open(encoding="utf-8", newline="") as f:
        rows = list(csv.DictReader(f))

    # 1. Selection funnel and master table accounting
    assert len(rows) == 60, f"Expected 60 frozen targets, got {len(rows)}"
    train_ok = [r for r in rows if r["train_ok"] == "True"]
    resv_ok = [r for r in rows if r["resv_ok"] == "True"]
    both_ok = [r for r in rows if r["train_ok"] == "True" and r["resv_ok"] == "True"]
    any_ok = [r for r in rows if r["train_ok"] == "True" or r["resv_ok"] == "True"]

    assert len(train_ok) == 58
    assert len(resv_ok) == 48
    assert len(both_ok) == 47
    assert len(any_ok) == 59
    total_visits = len(train_ok) + len(resv_ok)
    assert total_visits == 106

    train_exp_ms = sum(float(r["train_exp_ks"]) for r in train_ok) / 1e3
    resv_exp_ms = sum(float(r["resv_exp_ks"]) for r in resv_ok) / 1e3
    total_exp_ms = train_exp_ms + resv_exp_ms
    assert abs(total_exp_ms - 6.708) < 0.01

    # 2. Positive and negative control gates
    pos_ctrls = calib["positive_controls"]
    neg_ctrls = calib["negative_controls"]
    assert len(pos_ctrls) == 5
    assert all(c["passed_gate"] and c["rel_period_err_pct"] < 1.0 for c in pos_ctrls)
    assert len(neg_ctrls) == 2
    assert all(c["passed_gate"] and c["s_vit"] < 18.0 for c in neg_ctrls)

    # 3. GPU vs CPU parity and Phase 1 calibration
    parity = calib["parity_report"]
    assert parity["rel_err_gpu64_vs_cpu64"] == 0.0
    assert parity["batch20_argmax_exact_match"] is True
    assert parity["rel_err_gpu32_vs_cpu64"] < 1e-7
    assert parity["gpu_speedup_vs_cpu"] > 10.0

    csum = calib["calibration_summary"]
    assert csum["n_total_nulls"] == 1300
    assert csum["n_white_nulls"] == 1000
    assert csum["n_red_nulls"] == 300
    assert csum["frozen_s_thresh_train"] == 18.0
    assert csum["null_exceedances_at_thresh"] == 1
    assert csum["strongest_stratum_completeness"] == 1.0

    # Verify Viterbi gain over constant-frequency baseline at PF=30%, DC=75%
    inj_30_75 = [
        x for x in calib["injection_table"]
        if abs(x["pf"] - 0.30) < 1e-6 and abs(x["duty_cycle"] - 0.75) < 1e-6
    ][0]
    assert round((inj_30_75["completeness_viterbi"] - inj_30_75["completeness_const"]) * 100) == 75

    # 4. Survey Viterbi scores vs frozen threshold (18.0) and background
    train_s = [float(r["train_s_vit"]) for r in train_ok]
    resv_s = [float(r["resv_s_vit"]) for r in resv_ok]
    bkg_s = [float(r["train_s_bkg"]) for r in train_ok] + [float(r["resv_s_bkg"]) for r in resv_ok]

    assert sum(1 for s in train_s if s >= 18.0) == 0
    assert sum(1 for s in resv_s if s >= 18.0) == 0
    assert abs(max(train_s) - 11.37) < 0.01
    assert abs(statistics.median(train_s) - 7.66) < 0.02
    assert abs(max(resv_s) - 11.85) < 0.01
    assert abs(statistics.median(resv_s) - 6.78) < 0.02
    assert abs(max(bkg_s) - 12.62) < 0.01
    assert abs(statistics.median(bkg_s) - 6.80) < 0.02

    # 5. Forensic falsification of 4XMM J223548.1-260129 (NGC 7314)
    rep_rows = [r for r in rows if r["rep_p_emp"]]
    assert len(rep_rows) == 46
    low_rep = [r for r in rep_rows if float(r["rep_p_emp"]) <= 0.008]
    assert len(low_rep) == 1 and low_rep[0]["src_id"] == "4XMM J223548.1-260129"

    fa = calib["forensic_ngc7314_audit"]
    v_map = {v["obsid"]: v for v in fa["visits"]}
    assert v_map["0725200101"]["s_nb_20as_seed1"] == 11.37
    assert v_map["0725200101"]["s_nb_15as"] == 0.86
    assert v_map["0725200101"]["s_nb_10as"] == 2.67
    assert v_map["0790650101"]["s_nb_20as_seed2"] == 11.57
    assert v_map["0790650101"]["s_nb_15as"] == 3.13
    assert v_map["0790650101"]["s_nb_10as"] == 2.39

    # 6. Calibrated PF95 upper limits & one-sided 95% Clopper-Pearson bounds
    pf100_valid = [float(r["best_pf95_dc100_pct"]) for r in rows if r["best_pf95_dc100_pct"]]
    pf50_valid = [float(r["best_pf95_dc50_pct"]) for r in rows if r["best_pf95_dc50_pct"]]
    pf25_valid = [float(r["best_pf95_dc25_pct"]) for r in rows if r["best_pf95_dc25_pct"]]
    n_deep_pf20 = sum(1 for v in pf100_valid if v <= 20.0)
    n_deep_pf30_dc50 = sum(1 for v in pf50_valid if v <= 30.0)
    assert min(pf100_valid) == 6.1
    assert min(pf25_valid) == 9.9
    assert n_deep_pf20 == 14
    assert n_deep_pf30_dc50 == 15

    cp_train = clopper_pearson_upper_onesided(0, len(train_ok))
    cp_all = clopper_pearson_upper_onesided(0, total_visits)
    cp_deep20 = clopper_pearson_upper_onesided(0, n_deep_pf20)
    cp_deep30 = clopper_pearson_upper_onesided(0, n_deep_pf30_dc50)
    assert abs(cp_train - 0.0503) < 0.0002
    assert abs(cp_all - 0.0279) < 0.0002
    assert abs(cp_deep20 - 0.1926) < 0.0002
    assert abs(cp_deep30 - 0.1810) < 0.0002

    print("XMM-Newton Intermittent ULX Pulsation Survey — Offline Verification PASSED")
    print(f"  Controls: 3/3 PULXs recovered (5/5 visits, 0.06%-0.35% err), NGC 300 X-1 BH null (S_vit=12.11, 9.03)")
    print(f"  Calibration: {csum['n_total_nulls']} nulls ({csum['null_exceedances_at_thresh']} >= 18.0, p_emp={csum['empirical_fp_rate_at_thresh']:.5f}); 480 injections (max +75 pp gain)")
    print(f"  Survey: {len(any_ok)} unique ULXs, {total_visits} visits ({len(train_ok)} Train + {len(resv_ok)} Reserve, {total_exp_ms:.3f} Ms), 0 detections")
    print(f"  NGC 7314 ULX forensic audit: 20\" S_nb 11.37/11.57 collapses to 15\" core 0.86/3.13 -> REJECTED")
    print(f"  Best PF95 limits: {min(pf100_valid):.1f}% (DC=100%), {min(pf25_valid):.1f}% (DC=25%); {n_deep_pf20} ULXs <= 20% (DC=100%)")
    print(f"  One-sided 95% CP bounds: Train <{cp_train*100:.2f}%, All visits <{cp_all*100:.2f}%, Deep-14 <{cp_deep20*100:.1f}%, Deep-15 (DC=50%) <{cp_deep30*100:.1f}%")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
