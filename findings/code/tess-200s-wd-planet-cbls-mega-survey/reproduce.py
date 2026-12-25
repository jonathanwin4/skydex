#!/usr/bin/env python3
"""Offline verification script for the All-Sky TESS 200s FFI White Dwarf Giant-Planet
and Compact Binary Survey (Sectors 56-110).

Verifies all headline survey counts, positive/negative validation controls,
Poisson 95% CL occurrence-rate upper limits, Tier-1 compact-binary forensics,
and Tier-2 single-dip caveats using only the Python standard library and the
derived data tables in this directory.
"""
from __future__ import annotations

import csv
import json
import math
from pathlib import Path

HERE = Path(__file__).resolve().parent
POISSON_95_ZERO = -math.log(0.05)  # 2.995732273553991
POISSON_95_ONE = 4.743864518390588  # upper 95% CL for k=1 (gamma quantile)


def load_csv(name: str) -> list[dict[str, str]]:
    with (HERE / name).open(encoding="utf-8", newline="") as f:
        return list(csv.DictReader(f))


def main() -> int:
    summary = json.loads((HERE / "survey_summary.json").read_text(encoding="utf-8"))
    occ_rows = load_csv("occurrence_limits.csv")
    t1_rows = load_csv("tier1_compact_binaries.csv")
    t2_rows = load_csv("tier2_caveated_candidates.csv")

    # 1. Verify survey footprint & RA-wedge shard totals
    st = summary["survey_totals"]
    shards = st["ra_wedge_shards"]
    assert len(shards) == 8, f"Expected 8 RA-wedge shards, got {len(shards)}"
    assert st["n_catalog_total"] == st["n_wd_catalog"] + st["n_sdb_catalog"] + st["n_controls_embedded"]
    assert st["n_catalog_total"] == 291195
    assert st["n_stars_analyzed"] == 265739
    assert st["n_wd_analyzed"] == 231719
    assert st["n_sdb_analyzed"] == 34013
    assert st["n_lcs_analyzed"] == 561462
    assert st["n_stars_analyzed"] == st["n_wd_analyzed"] + st["n_sdb_analyzed"] + st["n_controls_embedded"]
    assert sum(s["stars"] for s in shards) == st["n_stars_analyzed"]
    assert sum(s["wds"] for s in shards) == st["n_wd_analyzed"]
    assert sum(s["sdbs"] for s in shards) == st["n_sdb_analyzed"]
    assert sum(s["lcs"] for s in shards) == st["n_lcs_analyzed"]
    assert sum(st["wd_g_hist"].values()) == st["n_wd_analyzed"]

    wd_years_calc = sum(st["wd_g_days"].values()) / 365.25
    assert abs(wd_years_calc - 35562.5) < 0.1, f"WD-years mismatch: {wd_years_calc:.2f}"

    # 2. Verify vetting funnel arithmetic
    vf = summary["vetting_funnel"]
    assert sum(s["raw_trig"] for s in shards) == vf["raw_gpu_triggers"] == 69026
    assert vf["raw_gpu_triggers"] - vf["killed_5x5_offpixel"] == sum(s["kept_trig"] for s in shards) == 28295
    assert sum(vf["mode_counts"].values()) == vf["unique_kept_triggers"] == 28288
    assert vf["unique_kept_triggers"] + vf["n_embedded_blind_controls"] == 28295
    stage1_total = (
        vf["stage1_cbls_narrow_wd"]
        + vf["stage1_cbls_other"]
        + vf["stage1_single_dip"]
        + vf["stage1_nufft_2_24h"]
    )
    assert stage1_total == 2738
    assert vf["stage2_screened"] == vf["stage2_vsx_120_blends_killed"] + vf["stage2_known_variables"] + vf["stage2_uncataloged"] == 240
    assert vf["post_audit_tier1_count"] == len(t1_rows) == 6
    assert vf["post_audit_tier2_count"] == len(t2_rows) == 11
    assert vf["post_audit_tier1_count"] + vf["post_audit_tier2_count"] + vf["post_audit_rejected_count"] == vf["stage3_4_finalists_audited"] == 46

    # 3. Verify validation gates (WD 1856+534 b, eclipsing controls, injections, negatives)
    gates = summary["validation_gates"]
    wd1856 = gates["wd1856_blind_recovery"]
    s56 = next(x for x in wd1856["sectors"] if x["sector"] == 56)
    s59 = next(x for x in wd1856["sectors"] if x["sector"] == 59)
    s73 = next(x for x in wd1856["sectors"] if x["sector"] == 73)
    assert s56["bls_recovered"] and s59["bls_recovered"] and s73["bls_recovered"]
    assert abs(s56["bls_p_d"] - 1.4079405) * 86400.0 < 2.0
    assert wd1856["dilution_corrected_depth_pct"] == 55.6

    val_ctrl = gates["validation_controls"]
    n_rec_val = sum(1 for c in val_ctrl if c["recovered"])
    assert len(val_ctrl) == 14 and n_rec_val == 13, f"Expected 13/14 validation controls, got {n_rec_val}/{len(val_ctrl)}"
    live_ctrl = gates["live_blind_controls"]
    assert len(live_ctrl) == 7 and all(c["in_core_2x2"] for c in live_ctrl)

    inj = gates["injections"]
    assert inj["n_recovered_exp10"] == 29 and inj["n_detectable_exp10"] == 31
    assert inj["g_le_175"] == [4, 4]
    neg = gates["negative_controls"]
    assert neg["n_total"] == 50
    assert neg["fp_bls_9"] == 0 and neg["fp_nufft_22"] == 0 and neg["fp_sd_65"] == 0

    # 4. Recompute Poisson 95% CL occurrence-rate upper limits from first principles
    assert len(occ_rows) == 5
    occ_by_bin: dict[str, tuple[float, float]] = {}
    for row in occ_rows:
        neff = float(row["n_eff_transiting_probed"])
        n_known = int(row["n_known_in_bin"])
        ul_new = 100.0 * POISSON_95_ZERO / neff
        ul_tot = 100.0 * (POISSON_95_ONE if n_known == 1 else POISSON_95_ZERO) / neff
        assert abs(ul_new - float(row["ul95_new_pct"])) <= 0.002, f"UL_new mismatch in {row['period_bin']}"
        assert abs(ul_tot - float(row["ul95_total_pct"])) <= 0.002, f"UL_tot mismatch in {row['period_bin']}"
        occ_by_bin[row["period_bin"]] = (ul_new, ul_tot)

    # 5. Verify all 6 Tier-1 compact-binary forensic gates
    t1_tics = [r["tic_id"] for r in t1_rows]
    expected_t1 = {"415341431", "168168120", "124573902", "144370604", "72177745", "339420479"}
    assert set(t1_tics) == expected_t1
    for r in t1_rows:
        assert float(r["med_offset_arcsec"]) <= 4.6
        assert float(r["min_frac_tgt"]) >= 0.86
        assert float(r["max_ctrl_snr"]) <= 3.2
        assert float(r["max_sky_snr"]) <= 1.3
        assert float(r["max_oc_glob_cyc"]) <= 0.042
        assert float(r["baseline_yr"]) >= 2.0

    # 6. Verify TIC 189585273 Tier-2 single-dip caveat
    t189 = next(r for r in t2_rows if r["tic_id"] == "189585273")
    assert t189["det_mode"] == "SINGLE_DIP"
    assert int(t189["n_sectors_detected"]) == 1
    assert float(t189["sd_snr"]) == 13.86
    assert float(t189["max_ctrl_snr"]) == 24.74

    # Print crisp verification summary
    print("=== TESS 200s WD Giant-Planet & Compact Binary Survey Verification ===")
    print(f"Catalog targets:        {st['n_catalog_total']:,} ({st['n_wd_catalog']:,} WDs + {st['n_sdb_catalog']:,} sdBs + {st['n_controls_embedded']} controls)")
    print(f"Analyzed (S56-S110):    {st['n_stars_analyzed']:,} unique stars ({st['n_wd_analyzed']:,} WDs + {st['n_sdb_analyzed']:,} sdBs + {st['n_controls_embedded']} controls)")
    print(f"Light curves / baseline:{st['n_lcs_analyzed']:,} LCs | {wd_years_calc:,.1f} WD-years across {len(shards)} RA wedges")
    print(f"WD 1856+534 b recovery: S56 P={s56['bls_p_d']:.6f} d (err {s56['p_err_s']:.2f} s, BLS {s56['bls_snr']:.1f} sigma), S59 {s59['bls_snr']:.1f} sigma, S73 {s73['bls_snr']:.1f} sigma, unblended depth {wd1856['dilution_corrected_depth_pct']:.1f}%")
    print(f"Validation controls:    {n_rec_val}/13 TESS-detectable (+1 grazing DWD below noise) | {len(live_ctrl)}/7 live blind | {inj['n_recovered_exp10']}/{inj['n_detectable_exp10']} (93.5%) detectable injections | 0/{neg['n_total']} shuffled FPs")
    print("95% CL Occurrence-Rate Upper Limits (1.0 R_J, 56% depth, 0.60 M_sun WD):")
    for row in occ_rows:
        pbin = row["period_bin"]
        ul_new, ul_tot = occ_by_bin[pbin]
        print(f"  {pbin:20s} N_eff={float(row['n_eff_transiting_probed']):7.1f}  UL95(new)<{ul_new:.3f}%  UL95(incl. WD 1856)<{ul_tot:.3f}%")
    print(f"Tier-1 compact binaries ({len(t1_rows)} vetted):")
    for r in t1_rows:
        print(f"  TIC {r['tic_id']:10s} ({r['locus']:12s}) P={float(r['p_glob_hr']):6.3f} hr  off={float(r['med_offset_arcsec']):.2f}\"  O-C={float(r['max_oc_glob_cyc']):.4f} cyc  [{r['classification']}]")
    print(f"Tier-2 caveated targets:{len(t2_rows)} (incl. single-dip TIC 189585273: S110 -61.7%, sd_snr={t189['sd_snr']}, max_ctrl_snr={t189['max_ctrl_snr']})")
    print("ALL CHECKS PASSED.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
