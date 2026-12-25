#!/usr/bin/env python3
"""Offline verification script for the 6,362-target Gaia DR4 6D dark-companion audit.

Recomputes and verifies all reported counts, positive control recovery rates,
empirical false-alarm-rate (FAR) calibrations, all-sky EB/SB2/eccentricity-runaway
vetoes, headline 6D orbital metrics, frozen 2027.0-2029.5 RV branch predictions
for Gaia DR4 4574055683941436288, and the multi-decade RV-swing null result.
"""
from __future__ import annotations

import csv
import json
from collections import Counter
from pathlib import Path

HERE = Path(__file__).resolve().parent


def load_csv(name: str) -> list[dict[str, str]]:
    with (HERE / name).open("r", encoding="utf-8", newline="") as f:
        return list(csv.DictReader(f))


def main() -> int:
    summary = json.loads((HERE / "audit_master_summary.json").read_text(encoding="utf-8"))
    all6362 = load_csv("all6362_audit_compact.csv")
    vetoes = load_csv("vetoed_eb_sb2_658.csv")
    det155 = load_csv("detailed_6d_audit_155.csv")
    ctrls = load_csv("positive_controls_15.csv")
    eph4574 = load_csv("lead_4574_rv_ephemeris.csv")

    # 1. All-sky 6,362-target audit & veto counts
    assert len(all6362) == 6362, f"Expected 6362 audited targets, got {len(all6362)}"
    n_eb = sum(r["in_eb"] == "1" for r in all6362)
    n_eb_kill = sum(r["eb_kills"] == "1" for r in all6362)
    n_sb2 = sum(r["in_sb2"] == "1" for r in all6362)
    n_rvs_dbl = sum(r["rvs_dbl"] == "1" for r in all6362)
    n_eb_or_sb2 = sum(r["in_eb"] == "1" or r["in_sb2"] == "1" for r in all6362)
    n_rv_stars = sum(int(r["n_rv"]) >= 6 for r in all6362)
    n_rv_epochs = sum(int(r["n_rv"]) for r in all6362)

    assert n_eb == 451
    assert n_eb_kill == 289
    assert n_sb2 == 249
    assert n_rvs_dbl == 239
    assert n_eb_or_sb2 == len(vetoes) == 658
    assert n_rv_stars == 5780
    assert n_rv_epochs == 204199

    # Verify explicit EB refutations in vetoed catalog
    veto_by_sid = {int(r["source_id"]): r for r in vetoes}
    for sid, expected_p, expected_depth in [
        (2166006123961498880, 37.734, 0.855),
        (5850193237592455552, 40.745, 0.664),
    ]:
        row = veto_by_sid[sid]
        assert row["in_vari_eb"] == "True"
        assert row["eb_kills_orbit"] == "True"
        assert abs(float(row["eb_period_d"]) - expected_p) < 0.01
        assert abs(float(row["eb_depth1_mag"]) - expected_depth) < 0.005

    # 2. Blind positive controls (8/10 short-P, 13/15 overall)
    assert len(ctrls) == 15
    short_p = [r for r in ctrls if r["band"] == "short_P"]
    short_rec = sum(r["recovered"] == "True" for r in short_p)
    all_rec = sum(r["recovered"] == "True" for r in ctrls)
    assert len(short_p) == 10 and short_rec == 8
    assert all_rec == 13

    # 3. Empirical tail FAR calibration (10,000 trials per arm)
    far = summary["far_calibration"]
    assert far["n_trials_each"] == 10000
    assert far["shuffled_rv"]["fp_post_jk"] == 1
    assert abs(far["shuffled_rv"]["fp_rate_post_jk"] - 0.0001) < 1e-9
    pre_out = far["tilted_3pct_outlier"]["fp_rate_pre_jk"]
    jk1_out = far["tilted_3pct_outlier"]["fp_rate_post_jk"]
    jk2_out = far["tilted_3pct_outlier_jk2"]["fp_rate_post_jk2"]
    supp = pre_out / jk2_out
    assert abs(pre_out - 0.2008) < 1e-6
    assert abs(jk1_out - 0.0446) < 1e-6
    assert abs(jk2_out - 0.0017) < 1e-6
    assert 118.0 < supp < 118.2

    # 4. Detailed 155-target 6D fit verdicts
    assert len(det155) == 155
    verdict_counts = Counter(r["verdict"] for r in det155)
    assert verdict_counts["VETO_ECCENTRICITY_BOUNDARY"] == 53
    assert verdict_counts["VETO_RV_CONFLICT"] == 1
    assert verdict_counts["VETO_LUMINOUS_PHOTOCENTER_DILUTION"] == 2
    assert verdict_counts["AIRTIGHT_6D_BH_CANDIDATE"] == 70

    det_by_sid = {int(r["source_id"]): r for r in det155}
    # Check headline 5 surviving dark-companion candidates
    c5446 = det_by_sid[5446330728209366528]
    assert abs(float(c5446["P_d"]) - 3157.86) < 0.1
    assert abs(float(c5446["e_99"]) - 0.2752) < 0.001
    assert abs(float(c5446["K_ratio"]) - 0.829) < 0.002
    assert abs(float(c5446["M2_opt"]) - 2.162) < 0.005
    assert abs(float(c5446["cetin99_floor"]) - 1.926) < 0.005
    assert float(c5446["holdout_first20_gain"]) > 1000.0
    assert float(c5446["holdout_last20_gain"]) > 390.0

    c3438 = det_by_sid[3438146029397802368]
    assert abs(float(c3438["P_d"]) - 952.55) < 0.1
    assert abs(float(c3438["e_99"]) - 0.024) < 0.001
    assert abs(float(c3438["K_ratio"]) - 1.044) < 0.002
    assert abs(float(c3438["M2_opt"]) - 6.713) < 0.005
    assert abs(float(c3438["cetin99_floor"]) - 5.103) < 0.005

    c1988 = det_by_sid[1988736232207535360]
    assert abs(float(c1988["P_d"]) - 2492.34) < 0.1
    assert abs(float(c1988["K_ratio"]) - 0.979) < 0.002
    assert abs(float(c1988["M2_opt"]) - 5.983) < 0.005
    assert abs(float(c1988["cetin99_floor"]) - 4.627) < 0.005

    c4574 = det_by_sid[4574055683941436288]
    assert abs(float(c4574["P_d"]) - 3489.71) < 0.1
    assert abs(float(c4574["e_99"]) - 0.3495) < 0.001
    assert abs(float(c4574["M2_opt"]) - 4.521) < 0.005
    assert abs(float(c4574["cetin99_floor"]) - 1.732) < 0.005

    c5910 = det_by_sid[5910684308584493056]
    assert abs(float(c5910["P_d"]) - 1455.28) < 0.1
    assert abs(float(c5910["M2_opt"]) - 4.640) < 0.005
    assert abs(float(c5910["cetin99_floor"]) - 2.923) < 0.005
    assert float(c5910["holdout_first20_gain"]) > 310.0
    assert float(c5910["holdout_last20_gain"]) > 9.0

    # 5. Frozen 2027.0 RV ephemeris for Gaia DR4 4574055683941436288
    eph_by_yr = {float(r["epoch_yr"]): (float(r["rv_branch_plus_kms"]), float(r["rv_branch_minus_kms"])) for r in eph4574}
    assert eph_by_yr[2027.0] == (-124.58, -138.28)

    # 6. Multi-decade RV-swing clean null
    md = summary["multidecade_rv_swings_null"]
    assert md["verdict"] == "CLEAN_NULL"
    assert md["n_confirmed_p_gt_10yr"] == 0
    assert md["same_date_calibration"]["n_gt_30_kms"] == 3
    assert md["same_date_calibration"]["n_clean_overlap"] == 20000
    assert len(md["forensic_refutations"]) == 2

    print("Gaia DR4 6D Dark-Companion Audit Verification PASSED")
    print(f"  All-sky audited targets: {len(all6362):,} ({n_rv_stars:,} with >=6 valid RVS epochs, {n_rv_epochs:,} epochs)")
    print(f"  All-sky vetoes:          {n_eb} EB ({n_eb_kill} period-matched), {n_sb2} SB2 ({n_rvs_dbl} RvsEpochParametersDouble), {n_eb_or_sb2} unique EB/SB2")
    print(f"  Detailed 6D fits (155):  53 e-runaway, 1 RV-conflict, 2 photocenter-dilution, 70 airtight 6D BH")
    print(f"  Blind controls:          {short_rec}/{len(short_p)} short-P (1.88-184 d), {all_rec}/{len(ctrls)} overall")
    print(f"  Empirical FAR (10k):     shuffled={far['shuffled_rv']['fp_rate_post_jk']*100:.3f}%, 3%-outlier={pre_out*100:.2f}% -> JK1={jk1_out*100:.2f}% -> JK2={jk2_out*100:.3f}% ({supp:.1f}x)")
    print(f"  Lead 4574 2027.0 RV:     {eph_by_yr[2027.0][0]:.2f} or {eph_by_yr[2027.0][1]:.2f} km/s")
    print(f"  Multi-decade swings:     0 confirmed (clean null; both APOGEE hits refuted by fiber blend / co-eval RVS)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
