#!/usr/bin/env python3
"""Offline verification script for the Fermi-LAT state-dependent orbital clock survey."""
from __future__ import annotations

import csv
import json
import pathlib
import statistics


HERE = pathlib.Path(__file__).resolve().parent


def clopper_pearson_upper_twosided(k: int, n: int, alpha: float = 0.05) -> float:
    assert k == 0 and n > 0
    return 1.0 - ((alpha / 2.0) ** (1.0 / n))


def clopper_pearson_upper_onesided(k: int, n: int, alpha: float = 0.05) -> float:
    assert k == 0 and n > 0
    return 1.0 - (alpha ** (1.0 / n))


def main() -> int:
    calib = json.loads((HERE / "controls_and_calibration.json").read_text(encoding="utf-8"))
    adeq = json.loads((HERE / "binary_adequacy_injections.json").read_text(encoding="utf-8"))
    deep = json.loads((HERE / "deep_checks_15.json").read_text(encoding="utf-8"))
    with (HERE / "survey_128_targets.csv").open(encoding="utf-8", newline="") as f:
        targets = list(csv.DictReader(f))

    # 1. GPU Taylor-FFT vs exact FP64 CPU oracle parity
    pr = calib["parity_report"]
    assert pr["n_examples"] == 996
    assert pr["passed_1e5_contract"] is True
    assert pr["max_rel_err_dts_diff"] < 5e-9
    assert pr["argmax_exact_match"] is True
    assert pr["speedup_vs_direct_cpu"] > 8400.0

    # 2. Mandatory positive controls (3/3 gamma-ray binaries)
    ctrls = {c["label"]: c for c in calib["controls"]}
    assert len(ctrls) == 3
    assert all(c["passed_1bin_gate"] for c in ctrls.values())

    lsi = ctrls["LS I +61 303"]["exact_refit_and_holdout"]
    assert abs(lsi["ts_exact_two_state"] - 48.01) < 0.02
    assert abs(lsi["dts_exact_vs_stat"] - 20.11) < 0.02
    assert abs(lsi["dphi_H_minus_L_cycles"] - (-0.431)) < 0.002
    assert abs(lsi["ts_holdout_two_state"] - 18.71) < 0.02
    assert abs(lsi["dts_holdout_two_vs_stat"] - 7.91) < 0.02

    j1018 = ctrls["1FGL J1018.6-5856"]["exact_refit_and_holdout"]
    assert abs(j1018["ts_exact_two_state"] - 294.63) < 0.05
    assert abs(j1018["ts_holdout_two_state"] - 87.77) < 0.05

    # 3. Null calibration (999 block-resampled + 501 red-noise + 128 steady + 32 displaced)
    nc = calib["null_calibration"]
    assert nc["n_block_resampled_128src_families"] == 999
    assert nc["n_parametric_rednoise_128src_families"] == 501
    assert nc["thresh_ts_two_fwer008"] == 100.72
    assert nc["thresh_dts_diff_fwer008"] == 85.78
    assert nc["thresh_ts_stat_fwer008"] == 60.68
    assert nc["steady_clock_128_null"]["n_exceed_fwer008"] == 0
    assert nc["displaced_32_plane_nulls"]["n_exceed_ts_two_fwer008"] == 0
    assert nc["displaced_32_plane_nulls"]["n_exceed_dts_fwer008"] == 0

    # 4. Synthetic phase-switching injection completeness
    assert calib["injection_calibration"]["n_total_injections"] == 1008
    adeq_trials = sum(x["n_trials"] for x in adeq["adequately_sampled_binary_grid"])
    assert adeq_trials == 672
    assert adeq["strongest_adequately_sampled_check"]["rec_two_state_fwer008"] == 0.857
    top_unassoc_flip = [
        x for x in adeq["adequately_sampled_binary_grid"]
        if x["stratum"] == "top_unassoc_4FGL_J1823.3-1340_W2_834"
        and x["pf"] == 0.6 and x["dphi"] == 0.5
    ][0]
    assert abs(top_unassoc_flip["rec_two_state_fwer008"] - 0.571) < 0.005
    assert abs(top_unassoc_flip["rec_stationary_fwer008"] - 0.036) < 0.005

    # 5. Full 128-target Galactic-plane scan & zero-free-parameter holdout check
    assert len(targets) == 128
    n_both_ho = sum(1 for r in targets if r["both_states_holdout"] == "True")
    assert n_both_ho == 122

    ts_two = [float(r["ts_two_max"]) for r in targets]
    dts = [float(r["dts_max"]) for r in targets]
    ts_stat = [float(r["ts_stat_max"]) for r in targets]
    assert sum(1 for x in ts_two if x >= nc["thresh_ts_two_fwer008"]) == 0
    assert sum(1 for x in dts if x >= nc["thresh_dts_diff_fwer008"]) == 0
    assert sum(1 for x in ts_stat if x >= nc["thresh_ts_stat_fwer008"]) == 0
    assert abs(max(ts_two) - 73.31) < 0.02
    assert abs(max(dts) - 63.71) < 0.02
    assert abs(max(ts_stat) - 43.57) < 0.02

    cnts = deep["counts"]
    assert cnts["validated_state_dependent_clocks"] == 0
    assert cnts["validated_stationary_clocks"] == 0
    assert len(deep["deep_checks"]) == 15

    top10_ho = [
        dc["peaks"][dc["primary_tag"]]["refit_and_holdout"]["ts_holdout_two_state"]
        for dc in deep["deep_checks"][:10]
    ]
    med_top10_ho = statistics.median(top10_ho)
    assert abs(med_top10_ho - (-7.5675)) < 0.01
    all15_ho = [
        dc["peaks"][dc["primary_tag"]]["refit_and_holdout"]["ts_holdout_two_state"]
        for dc in deep["deep_checks"]
    ]
    assert abs(statistics.median(all15_ho) - (-5.645)) < 0.01
    assert all(not dc["validated_state_clock"] and not dc["validated_stationary_clock"] for dc in deep["deep_checks"])

    cp2 = clopper_pearson_upper_twosided(0, len(targets))
    cp1 = clopper_pearson_upper_onesided(0, len(targets))
    assert abs(cp2 * 100.0 - 2.84) < 0.02
    assert abs(cp1 * 100.0 - 2.31) < 0.02

    print("Fermi-LAT State-Dependent Orbital Clock Survey — Offline Verification PASSED")
    print(f"  Controls: 3/3 binaries recovered (<=0.11 ind. bin); LS I +61 303 dphi=-0.431 holdout TS=+18.71, dTS=+7.91")
    print(f"  Calibration: 999 block + 501 red-noise families -> FWER p<=0.008 gates TS2={nc['thresh_ts_two_fwer008']}, dTS={nc['thresh_dts_diff_fwer008']}, TS_stat={nc['thresh_ts_stat_fwer008']}")
    print(f"  Injections: 1,680 total; binary stratum 85.7% at pf=60%, dphi=0.5; top unassoc 57.1% two-state vs 3.6% stationary")
    print(f"  128-target scan: 0/128 exceed FWER gates (max TS2={max(ts_two):.2f}, dTS={max(dts):.2f}, TS_stat={max(ts_stat):.2f}); {n_both_ho}/128 holdout-eligible")
    print(f"  Deep-checked top 10 holdout median TS_two = {med_top10_ho:+.2f}; 0 validated clocks; 95% CP bound <{cp2*100:.2f}% (two-sided) / <{cp1*100:.2f}% (one-sided)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
