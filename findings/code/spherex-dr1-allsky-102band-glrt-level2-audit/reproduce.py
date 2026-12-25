#!/usr/bin/env python3
"""Independent verification script for the SPHEREx DR1 all-sky 102-band GLRT survey and Level-2 audit.

Loads the compact benchmark, all-sky sweep, and native Level-2 two-pass vetting tables
in this directory and independently verifies every summary statistic, injection/null gate,
naive vs. positive-core A/B forensic confirmation yield, and confirmed catalog count.
"""
from __future__ import annotations

import collections
import csv
import json
import pathlib
import sys

HERE = pathlib.Path(__file__).resolve().parent


def load_csv(name: str) -> list[dict[str, str]]:
    with (HERE / name).open("r", encoding="utf-8", newline="") as f:
        return list(csv.DictReader(f))


def main() -> int:
    bench = json.loads((HERE / "benchmark_gate_report.json").read_text(encoding="utf-8"))
    allsky = json.loads((HERE / "allsky_sweep_summary.json").read_text(encoding="utf-8"))
    naive_rows = load_csv("naive_level2_vetted_catalog.csv")
    pos_rows = load_csv("poscore_level2_vetted_catalog.csv")

    # 1. Exact FP64 parity & throughput benchmarks
    par = bench["gate1a_parity"]
    spd = bench["gate1a_speedup"]
    assert par["n_pixels_tested"] == 4096
    assert par["n_scores_tested"] == 4096 * 512 == 2097152
    assert par["best_max_rel_err"] < 1.0e-4, par["best_max_rel_err"]
    assert par["raw_max_rel_err_gt1"] < 5.0e-4, par["raw_max_rel_err_gt1"]
    assert par["rob_max_rel_err_gt1"] < 4.0e-4, par["rob_max_rel_err_gt1"]
    assert par["pass_parity_1e3"] is True

    calc_speedup_numba = spd["gpu_pixels_per_sec"] / spd["numba_compiled_1c_pix_per_sec"]
    calc_speedup_scipy = spd["gpu_pixels_per_sec"] / spd["scipy_fortran_nnls_64tpl_pix_per_sec"]
    calc_speedup_numpy = spd["gpu_pixels_per_sec"] / spd["numpy_fp64_exact_pix_per_sec"]
    assert abs(calc_speedup_numba - 1654.6) < 0.5, calc_speedup_numba
    assert abs(calc_speedup_scipy - 9488.0) < 1.0, calc_speedup_scipy
    assert abs(calc_speedup_numpy - 8504.2) < 1.0, calc_speedup_numpy

    # 2. Synthetic injection recovery & null calibration
    inj = bench["gate1b_injections"]
    assert abs(inj["ELG_LINE"]["rec_frac_8p5"] - 0.9267) < 1e-4
    assert abs(inj["TY_DWARF"]["rec_frac_8p5"] - 0.9833) < 1e-4
    assert abs(inj["ICE_CO2"]["rec_frac_8p5"] - 0.9567) < 1e-4

    nul = bench["gate1b_nulls"]
    assert nul["step_stress_total"] == 12000 and nul["step_stress_gt7p5"] == 0
    assert nul["step_stress_fp_rate_pct"] == 0.0
    calc_shuf = 100.0 * nul["shuffled_gt8p5"] / nul["shuffled_pix_total"]
    calc_val_null = 100.0 * nul["null_tpl_gt8p5_pt"] / nul["real_pix_total"]
    assert abs(calc_shuf - 0.008708) < 1e-5, calc_shuf
    assert abs(calc_val_null - 0.026395) < 1e-5, calc_val_null

    # Blind positive controls
    ctrls = bench["gate1c_controls"]
    n_ctrl_rec = sum(1 for v in ctrls.values() if v["recovered_gt7p5"])
    assert len(ctrls) == 13 and n_ctrl_rec == 10, (len(ctrls), n_ctrl_rec)

    # 3. All-sky DR1 sweep completeness & empirical null rate
    assert allsky["n_tiles_ok"] == 12288
    assert allsky["sky_coverage_pct"] == 100.0
    assert allsky["total_pixels_scanned"] == 12288 * 512 * 512 == 3221225472
    assert allsky["total_valid_pixels"] == 3116316141
    assert abs(allsky["mean_gpu_ms_per_tile_dual"] - 282.0) < 0.5
    dual_gpu_min = allsky["n_tiles_ok"] * allsky["mean_gpu_ms_per_tile_dual"] / 60000.0
    assert abs(dual_gpu_min - 57.75) < 0.2
    calc_allsky_null_pct = 100.0 * allsky["allsky_null_pix_gt8p5"] / allsky["total_valid_pixels"]
    assert abs(calc_allsky_null_pct - 0.016513) < 1e-5, calc_allsky_null_pct

    # 4. Native Level-2 two-pass A/B forensic audit counts
    naive_blind = [r for r in naive_rows if not r["cand_id"].startswith("CTRL_")]
    naive_ctrl = [r for r in naive_rows if r["cand_id"].startswith("CTRL_")]
    assert len(naive_blind) == 48 and len(naive_ctrl) == 3
    assert len(pos_rows) == 44
    total_vetted = len(naive_blind) + len(naive_ctrl) + len(pos_rows)
    assert total_vetted == 95

    c_naive = collections.Counter(r["l2_verdict"] for r in naive_blind)
    c_ctrl = collections.Counter(r["l2_verdict"] for r in naive_ctrl)
    c_pos = collections.Counter(r["l2_verdict"] for r in pos_rows)

    assert c_naive["REJECTED_CUBE_OR_NOISE"] == 41
    assert c_naive["GOLD_2PASS_CONFIRMED"] == 4
    assert c_naive["SILVER_2PASS_CONFIRMED"] == 3
    assert c_naive["BRONZE_COMBINED"] == 0

    assert c_pos["REJECTED_CUBE_OR_NOISE"] == 31
    assert c_pos["GOLD_2PASS_CONFIRMED"] == 4
    assert c_pos["SILVER_2PASS_CONFIRMED"] == 6
    assert c_pos["BRONZE_COMBINED"] == 3

    naive_rej_pct = 100.0 * c_naive["REJECTED_CUBE_OR_NOISE"] / len(naive_blind)
    naive_conf_pct = 100.0 * (len(naive_blind) - c_naive["REJECTED_CUBE_OR_NOISE"]) / len(naive_blind)
    pos_rej_pct = 100.0 * c_pos["REJECTED_CUBE_OR_NOISE"] / len(pos_rows)
    pos_conf_pct = 100.0 * (len(pos_rows) - c_pos["REJECTED_CUBE_OR_NOISE"]) / len(pos_rows)
    yield_ratio = pos_conf_pct / naive_conf_pct

    tot_gold = c_naive["GOLD_2PASS_CONFIRMED"] + c_pos["GOLD_2PASS_CONFIRMED"] + c_ctrl["GOLD_2PASS_CONFIRMED"]
    tot_silver = c_naive["SILVER_2PASS_CONFIRMED"] + c_pos["SILVER_2PASS_CONFIRMED"] + c_ctrl["SILVER_2PASS_CONFIRMED"]
    tot_bronze = c_naive["BRONZE_COMBINED"] + c_pos["BRONZE_COMBINED"] + c_ctrl["BRONZE_COMBINED"]
    tot_rej = c_naive["REJECTED_CUBE_OR_NOISE"] + c_pos["REJECTED_CUBE_OR_NOISE"] + c_ctrl["REJECTED_CUBE_OR_NOISE"]
    assert (tot_gold, tot_silver, tot_bronze, tot_rej) == (9, 9, 4, 73)

    # Erratum (2026-12-23): check strict two-pass same-template rule (p1>=3, p2>=3, r12>0)
    # All 8 blind Gold rows pass; 6 Silver rows lack positive same-template 2-pass confirmation
    blind_all = naive_blind + pos_rows
    gold_blind = [r for r in blind_all if r["l2_verdict"] == "GOLD_2PASS_CONFIRMED"]
    silver_blind = [r for r in blind_all if r["l2_verdict"] == "SILVER_2PASS_CONFIRMED"]
    assert len(gold_blind) == 8
    assert all(
        float(r["l2_glrt_p1_same"]) >= 3.0 and float(r["l2_glrt_p2_same"]) >= 3.0 and float(r["l2_p12_corr"]) > 0.0
        for r in gold_blind
    )
    silver_caveat_ids = sorted(
        r["cand_id"] for r in silver_blind
        if float(r["l2_glrt_p1_same"]) <= 0.0 or float(r["l2_glrt_p2_same"]) <= 0.0 or float(r["l2_p12_corr"]) <= 0.0
    )
    assert silver_caveat_ids == ["SPX_N_026", "SPX_N_041", "SPX_P_003", "SPX_P_016", "SPX_P_025", "SPX_P_029"]

    # Verify every blind row belongs strictly to the persistent/rejected verdict set (zero single-pass transients)
    allowed_verdicts = {"GOLD_2PASS_CONFIRMED", "SILVER_2PASS_CONFIRMED", "BRONZE_COMBINED", "REJECTED_CUBE_OR_NOISE"}
    n_transient = sum(1 for r in (naive_blind + pos_rows) if r["l2_verdict"] not in allowed_verdicts)
    assert n_transient == 0

    print("SPHEREx DR1 All-Sky 102-Band GLRT & Native Level-2 Audit — Verification Summary")
    print("=" * 78)
    print(f"FP64 Parity (2,097,152 scores) : best={par['best_max_rel_err']:.2e}, raw={par['raw_max_rel_err_gt1']:.2e}, rob={par['rob_max_rel_err_gt1']:.2e}")
    print(f"GPU Timing (NVIDIA L4)         : 19.6 ms/tile single-mode bench ({calc_speedup_numba:,.1f}x Numba) | {allsky['mean_gpu_ms_per_tile_dual']:.1f} ms/tile dual-mode prod ({dual_gpu_min:.1f} min GPU, {allsky['total_gpu_hours_L4']:.2f} GPU-hr e2e)")
    print(f"Synthetic Injections (8.5s)    : ELG={inj['ELG_LINE']['rec_frac_8p5']*100:.2f}%, TY={inj['TY_DWARF']['rec_frac_8p5']*100:.2f}%, ICE={inj['ICE_CO2']['rec_frac_8p5']*100:.2f}%")
    print(f"Null Calibration (8.5s)        : step=0.0000% (max={nul['step_stress_max_glrt']:.4f}s), shuf={calc_shuf:.4f}%, val={calc_val_null:.4f}%, allsky={calc_allsky_null_pct:.4f}%")
    print(f"Blind Positive Controls        : {n_ctrl_rec}/{len(ctrls)} recovered >= 7.5s")
    print(f"All-Sky Sweep                  : {allsky['n_tiles_ok']:,}/12,288 tiles ({allsky['sky_coverage_pct']:.1f}%), {allsky['total_pixels_scanned']:,} pix ({allsky['total_valid_pixels']:,} valid)")
    print(f"Naive Top-GLRT Level-2 Audit   : {c_naive['REJECTED_CUBE_OR_NOISE']}/{len(naive_blind)} ({naive_rej_pct:.1f}%) rejected; {len(naive_blind)-c_naive['REJECTED_CUBE_OR_NOISE']}/{len(naive_blind)} ({naive_conf_pct:.1f}%) raw tier pass (4G, 3S*)")
    print(f"Positive-Core Level-2 Audit    : {c_pos['REJECTED_CUBE_OR_NOISE']}/{len(pos_rows)} ({pos_rej_pct:.1f}%) rejected; {len(pos_rows)-c_pos['REJECTED_CUBE_OR_NOISE']}/{len(pos_rows)} ({pos_conf_pct:.1f}%) raw tier pass (4G, 6S*, 3B; {yield_ratio:.2f}x yield)")
    print(f"Strict 2-Pass Caveat (Erratum) : 8/8 blind Gold pass (p1>=3, p2>=3, r12>0); 6/9 Silver lack strict 2-pass ({', '.join(silver_caveat_ids)})")
    print(f"Combined Level-2 Totals (N=95) : {tot_gold} Gold, {tot_silver} Silver*, {tot_bronze} Bronze, {tot_rej} Rejected; {n_transient} single-pass transients")
    print("ALL ASSERTIONS PASSED.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
