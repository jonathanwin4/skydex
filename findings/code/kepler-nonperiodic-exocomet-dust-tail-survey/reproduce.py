#!/usr/bin/env python3
"""Offline verification script for the Kepler nonperiodic exocomet dust-tail survey."""
from __future__ import annotations

import csv
import json
import math
import pathlib


HERE = pathlib.Path(__file__).resolve().parent


def binomial_upper_tail(k: int, n: int, p: float = 0.5) -> float:
    return sum(math.comb(n, i) * (p ** i) * ((1.0 - p) ** (n - i)) for i in range(k, n + 1))


def clopper_pearson_upper_twosided(k: int, n: int, alpha: float = 0.05) -> float:
    assert k == 0 and n > 0
    return 1.0 - ((alpha / 2.0) ** (1.0 / n))


def main() -> int:
    p1 = json.loads((HERE / "phase1_calibration_summary.json").read_text(encoding="utf-8"))
    p2 = json.loads((HERE / "phase2_sweep_summary.json").read_text(encoding="utf-8"))
    p3b = json.loads((HERE / "phase3b_pixel_forensics.json").read_text(encoding="utf-8"))
    with (HERE / "survivor_forensics_26.csv").open(encoding="utf-8", newline="") as f:
        forensics = list(csv.DictReader(f))

    # 1. Phase 1 mandatory controls and GPU/CPU parity
    gs = p1["gate_summary"]
    assert gs["ALL_MANDATORY_GATES_PASS"] is True
    assert gs["kic_3542116_recovered"] is True
    assert gs["kic_3542116_blind_q1_9_to_q10_17"] == "SURVIVOR"
    assert gs["kic_11084727_recovered"] is True
    assert gs["kic_12557548_periodic_veto_triggered"] is True

    c1255 = p1["controls"]["12557548"]["strict_period_check"]
    assert abs(c1255["bls_sde"] - 106.38) < 0.1
    assert abs(c1255["bls_period_d"] - 0.65355) < 1e-4

    pb = p1["parity_benchmark"]
    assert pb["n_quarter_template_examples"] == 1008
    assert pb["max_rel_err_chi2_unit_floor"] < 1e-9
    assert pb["max_argmax_cell_diff"] == 0
    assert abs(pb["gpu_speedup_vs_4core_cpu"] - 25.08) < 0.1

    # 2. 1,000 paired pre-detrending injections & 999 full-family nulls
    inj = p1["injection_completeness_1000"]
    assert sum(x["n_trials"] for x in inj) == 1000
    inj_map = {x["depth_ppm"]: x for x in inj}
    assert abs(inj_map[1500]["quiet_covered_pair_rate"] - 0.84) < 0.005
    assert abs(inj_map[2000]["quiet_covered_pair_rate"] - 0.8182) < 0.005
    assert abs(inj_map[1500]["pair_recurrence_rate"] - 0.4371) < 0.005
    assert abs(inj_map[2000]["pair_recurrence_rate"] - 0.4431) < 0.005

    nc = p1["null_calibration"]
    assert nc["null_999_exceedances"] == 3
    assert abs(nc["null_999_fwer"] - 0.004) < 1e-6
    assert nc["negative_controls_36_hosts"]["rev_dip_survivors"] == 0
    assert nc["negative_controls_36_hosts"]["inv_rev_survivors"] == 0

    # 3. 4,000-star blind sweep & polarity test
    assert p2["n_attempted"] == 4000
    assert p2["n_eligible"] == 3825
    assert p2["n_insufficient_baseline"] == 175
    assert p2["total_file_errors"] == 0
    assert p2["n_fwd_survivors"] == 25
    assert p2["n_rev_neg_survivors"] == 21
    assert p2["n_inv_rev_neg_survivors"] == 35
    assert p2["n_fwd_periodic_rejects"] == 49

    z_pol = (25 - 21) / math.sqrt(25 + 21)
    p_pol = binomial_upper_tail(25, 46, 0.5)
    assert abs(z_pol - 0.59) < 0.01
    assert abs(p_pol - 0.33) < 0.01

    # 4. Complete forensic disposition (1 positive control + 25 forward survivors)
    assert len(forensics) == 26
    ctrls = [r for r in forensics if r["is_control"] == "True"]
    cands = [r for r in forensics if r["is_control"] == "False"]
    assert len(ctrls) == 1 and int(ctrls[0]["kic"]) == 3542116
    assert len(cands) == 25
    assert all(r["verdict"].startswith("REJECTED:") for r in cands)
    assert len(p2["global_sync_spacecraft_epochs_bkjd"]) == 6
    assert len(p3b) == 13

    # 5. Clopper-Pearson two-sided 95% upper bounds (0 / 3,825)
    cp_raw = clopper_pearson_upper_twosided(0, p2["n_eligible"])
    cp_quiet_1500_2000 = cp_raw / inj_map[2000]["quiet_covered_pair_rate"]
    cp_all_1500 = cp_raw / inj_map[1500]["pair_recurrence_rate"]
    assert abs(cp_raw * 100.0 - 0.096) < 0.002
    assert cp_quiet_1500_2000 * 100.0 < 0.12
    assert abs(cp_all_1500 * 100.0 - 0.221) < 0.005

    print("Kepler Nonperiodic Exocomet Dust-Tail Survey — Offline Verification PASSED")
    print(f"  Controls: KIC 3542116 (SURVIVOR), KIC 11084727 (recovered), KIC 12557548 (periodic veto SDE={c1255['bls_sde']:.1f})")
    print(f"  Calibration: 1,000 injections (quiet cov>=85%: 84.0% at 1500 ppm, 81.8% at 2000 ppm); 999 nulls (3/999, FWER={nc['null_999_fwer']:.3f})")
    print(f"  Blind sweep: {p2['n_eligible']}/{p2['n_attempted']} eligible; 25 fwd vs 21 rev (z=+{z_pol:.2f}, p={p_pol:.2f}) vs 35 inv-rev")
    print(f"  Forensics: 25/25 forward survivors rejected (0 unpublished candidates); 6 global sync spacecraft epochs identified")
    print(f"  Two-sided 95% CP bounds: raw <{cp_raw*100:.3f}%, quiet 1500-2000 ppm <{cp_quiet_1500_2000*100:.2f}%, all-host <{cp_all_1500*100:.2f}%")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
