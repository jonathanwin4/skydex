#!/usr/bin/env python3
"""
Offline pure-stdlib reproduction & verification script for:
  tyche-2026-roman-pid1043-strong-lens-null
Verifies all area totals, blind positive/negative controls, 19 Stage-1 finalists,
bright-star diffraction-spike vetoes, 60 real-sky SIE+shear injections, and
calibrated Poisson 95% CL upper bounds from frozen JSON/CSV evidence.
"""
import csv
import json
import math
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))


def main():
    audit = json.load(open(os.path.join(HERE, "audit_summary.json"), encoding="utf-8"))
    b = audit["bounds"]
    st2 = audit["stage2"]

    with open(os.path.join(HERE, "stage2_finalists_19.csv"), encoding="utf-8") as f:
        fin_csv = list(csv.DictReader(f))
    with open(os.path.join(HERE, "injection_recovery_60.csv"), encoding="utf-8") as f:
        inj_csv = list(csv.DictReader(f))

    # 1. Footprint & sample checks
    assert b["n_skycells"] == 43, f"Expected 43 skycells, got {b['n_skycells']}"
    assert b["n_lrg_screened"] == 557, f"Expected 557 LRGs, got {b['n_lrg_screened']}"
    assert abs(b["area_dedup_core_deg2"] - 0.20961) < 1e-4
    assert abs(b["area_raw_filled_deg2"] - 0.24765) < 1e-4
    assert len(fin_csv) == 19, f"Expected 19 finalists, got {len(fin_csv)}"
    assert len(inj_csv) == 60, f"Expected 60 injections, got {len(inj_csv)}"

    # 2. Blind positive control recovery (POS_1023_J143800)
    pos = {x["tid"]: x for x in st2["positive_controls"]}
    j1438 = pos["POS_1023_J143800"]
    assert j1438["dbic_lens_vs_best"] >= 15.0
    assert j1438["cv_dchi2_lens_vs_best"] >= 20.0
    assert j1438["opp_parity"] is True
    assert j1438["phantom_veto"] is False

    # 3. Negative controls: 0 / 30 false positives
    neg = st2["negative_controls"]
    assert len(neg) == 30
    n_neg_fp = sum(1 for x in neg if x["passes_strict_lens"])
    assert n_neg_fp == 0, f"Expected 0 negative FPs, got {n_neg_fp}"

    # 4. Stage-2 finalists & bright-star diffraction-spike veto
    fins = st2["finalists"]
    assert len(fins) == 19
    n_auto_pass = sum(1 for x in fins if x["passes_strict_lens"])
    n_spike_veto = sum(1 for x in fins if x["bright_star_veto"])
    n_final_surv = sum(1 for x in fins if x["passes_final_gate"])
    assert n_auto_pass == 1, f"Expected 1 auto-pass before spike veto (P1043_0165), got {n_auto_pass}"
    assert n_spike_veto == 12, f"Expected 12 spike-vetoed finalists, got {n_spike_veto}"
    assert n_final_surv == 0, f"Expected 0 final survivors, got {n_final_surv}"

    p165 = [x for x in fins if x["tid"] == "P1043_0165"][0]
    assert p165["passes_strict_lens"] is True
    assert p165["bright_star_veto"] is True
    assert p165["outer_max_snr_f062"] > 50000.0
    assert p165["passes_final_gate"] is False

    # 5. Recompute injection completeness from injection_recovery_60.csv
    n_rec = sum(1 for r in inj_csv if r["recovered"] == "True")
    comp_all = n_rec / len(inj_csv)
    assert abs(comp_all - b["completeness_overall"]) < 1e-3

    rec_25 = [r["recovered"] == "True" for r in inj_csv if int(float(r["peak_snr_target"])) == 25]
    comp_25 = sum(rec_25) / len(rec_25)
    assert abs(comp_25 - b["completeness_snr25"]) < 1e-3

    # 6. Recompute exact Poisson 95% CL upper bounds
    lam95 = -math.log(0.05)
    s95_all = lam95 / (b["area_dedup_core_deg2"] * comp_all)
    s95_25 = lam95 / (b["area_dedup_core_deg2"] * comp_25)
    f95_all = 100.0 * lam95 / (b["n_lrg_screened"] * comp_all)
    f95_25 = 100.0 * lam95 / (b["n_lrg_screened"] * comp_25)
    assert abs(s95_all - b["sigma95_overall_dedup_deg2"]) < 0.05
    assert abs(s95_25 - b["sigma95_snr25_dedup_deg2"]) < 0.05
    assert abs(f95_all - b["frac95_per_lrg_overall_pct"]) < 0.005
    assert abs(f95_25 - b["frac95_per_lrg_snr25_pct"]) < 0.005

    print("PASS: tyche-2026-roman-pid1043-strong-lens-null")
    print(f"  Footprint : {b['n_skycells']} eight-band skycells ({b['area_dedup_core_deg2']:.5f} deg^2 dedup core / {b['area_raw_filled_deg2']:.5f} deg^2 filled)")
    print(f"  Deflectors: {b['n_lrg_screened']} massive red LRGs -> {len(fins)} Stage-1 finalists -> {n_auto_pass} auto-pass (P1043_0165, spike-vetoed) -> {n_final_surv} vetted lenses")
    print(f"  Controls  : POS_1023_J143800 RECOVERED (dBIC={j1438['dbic_lens_vs_best']:+.1f}, CV={j1438['cv_dchi2_lens_vs_best']:+.1f}, opp_parity=True); Neg={n_neg_fp}/{len(neg)} FP")
    print(f"  Injections: {n_rec}/{len(inj_csv)} ({100*comp_all:.1f}% overall; {100*comp_25:.1f}% at 25 sigma)")
    print(f"  95% CL UL : Sigma_95 < {s95_all:.2f} deg^-2 overall (< {s95_25:.2f} deg^-2 at 25 sigma); < {f95_all:.3f}% (< {f95_25:.3f}%) per LRG")
    return 0


if __name__ == "__main__":
    sys.exit(main())
