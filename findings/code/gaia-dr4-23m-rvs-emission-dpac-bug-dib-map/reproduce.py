#!/usr/bin/env python3
"""Offline deterministic verification script for the Gaia DR4 22.92M-spectrum
RVS tensor-core archival survey (emission-line accretors, documented inv_rv
rv_invalid_reason bitmask audit, 14%-sky 2D 8620 A DIB map, and HVS/SB2 audit).

Uses Python standard library only; reads the committed CSV/JSON tables in this
directory and verifies all headline counts, rates, and 2026-12-23 erratum checks.
"""

from __future__ import annotations

import csv
import json
import math
import statistics
from pathlib import Path

HERE = Path(__file__).resolve().parent


def load_csv(name: str) -> list[dict[str, str]]:
    with (HERE / name).open(newline="", encoding="utf-8") as fh:
        return list(csv.DictReader(fh))


def pctile(vals: list[float], q: float) -> float:
    s = sorted(vals)
    pos = (len(s) - 1) * (q / 100.0)
    lo = int(math.floor(pos))
    hi = int(math.ceil(pos))
    if lo == hi:
        return s[lo]
    return s[lo] + (pos - lo) * (s[hi] - s[lo])


def main() -> int:
    summary = json.loads((HERE / "survey_summary.json").read_text(encoding="utf-8"))
    em_top30 = load_csv("emission_accretors_top30.csv")
    dpac_missed = load_csv("dpac_missed_emission_accretors.csv")
    hvs_150 = load_csv("forensic_hvs_audit_top150.csv")
    sb2_30 = load_csv("forensic_sb2_top30.csv")
    dib_hpx = load_csv("dib_8620_healpix32_map.csv")
    dib_tomo = load_csv("dib_8620_parallax_tomography.csv")

    # 1. Sweep & null calibration checks
    sw = summary["sweep"]
    bm = summary["benchmark_and_parity"]
    nl = summary["real_null_controls"]
    assert sw["n_spectra_total"] == 22_915_372
    assert sw["n_parquet_files_streamed"] == 589
    assert nl["n_clean_null_spectra"] == 505_381
    assert nl["emission_flip_nulls"] == 3
    assert nl["sb2_flip_nulls"] == 0
    em_fdr_pct = 100.0 * nl["emission_flip_nulls"] / nl["n_clean_null_spectra"]
    assert abs(em_fdr_pct - 0.00059) < 1e-5

    print("=== 1. SWEEP, PARITY & REAL-DATA NULL CALIBRATION ===")
    print(
        f"  Spectra swept: {sw['n_spectra_total']:,} ({sw['n_parquet_files_streamed']} files, "
        f"{sw['total_gb_streamed']:.2f} GB; {sw['n_spectra_clean']:,} clean, "
        f"{sw['n_spectra_inv_rv_clean']:,} clean inv_rv=True)"
    )
    print(
        f"  GPU parity & throughput: med|dSNR|={bm['fp64_vs_gpu_median_abs_dsnr']:.2e}, "
        f"p95={bm['fp64_vs_gpu_p95_abs_dsnr']:.2e} | {bm['gpu_core_spec_per_s']:,.1f} spec/s core "
        f"({bm['speedup_over_1core_cpu_fp64']:,.1f}x vs 1-core CPU FP64)"
    )
    print(
        f"  Real nulls (N={nl['n_clean_null_spectra']:,}): "
        f"Emission flip={nl['emission_flip_nulls']} ({em_fdr_pct:.5f}%), "
        f"SB2 flip={nl['sb2_flip_nulls']} (0.00000%)"
    )

    # 2. Documented Gaia DR4 RVS inv_rv bitmask verification (Erratum 2026-12-23)
    assert len(em_top30) == 30
    missed_from_top30 = [r for r in em_top30 if r["dpac_missed_bug"] == "True"]
    confirmed_from_top30 = [r for r in em_top30 if r["dpac_missed_bug"] == "False"]
    assert len(missed_from_top30) == len(dpac_missed) == 7
    assert len(confirmed_from_top30) == 23

    # Verify bit 2^24 (emission-line flag) causality in rv_invalid_reason:
    # all 23 DPAC-flagged emitters carry bit 2^24 (16777224); all 7 missed lack it
    assert {int(r["rv_invalid_reason"]) for r in confirmed_from_top30} == {16777224}
    assert all((int(r["rv_invalid_reason"]) & (1 << 24)) == 0 for r in missed_from_top30)
    assert {int(r["rv_invalid_reason"]) for r in missed_from_top30} == {1048576, 8388608, 8388616}

    # Verify strict opposite-sign anti-correlation between dpac_rv_single_kms and em_v_kms
    n_anti = 0
    for r in dpac_missed:
        rv_s = float(r["dpac_rv_single_kms"])
        em_v = float(r["em_v_kms"])
        assert float(r["dpac_fraction_emission_lines"]) == 0.0
        assert r["gaia_rv_kms"] == ""
        assert rv_s * em_v < 0.0, f"Expected opposite sign for {r['source_id']}"
        n_anti += 1
    assert n_anti == 7

    print("\n=== 2. EMISSION ACCRETORS & DOCUMENTED inv_rv BITMASK AUDIT ===")
    print(
        f"  Total above-continuum emitters: {summary['channels']['emission_accretors']['total_detections']} "
        f"| Top-30 DPAC bit 2^24 set: {len(confirmed_from_top30)}/30 ({100*len(confirmed_from_top30)/30:.1f}%) "
        f"| DPAC fraction_emission_lines=0.0 (no bit 2^24): {len(dpac_missed)}/30 ({100*len(dpac_missed)/30:.1f}%)"
    )
    print(f"  Opposite-sign check (em_v_kms * dpac_rv_single_kms < 0): {n_anti}/7 PASS")
    for r in dpac_missed:
        print(
            f"    Gaia DR4 {r['source_id']}: G={r['phot_g_mean_mag']}, "
            f"rv_single={float(r['dpac_rv_single_kms']):+7.2f} km/s, "
            f"em_v={float(r['em_v_kms']):+7.2f} km/s, peak={r['peak_norm_flux']}x, "
            f"DPAC_em={r['dpac_fraction_emission_lines']}"
        )

    # 3. HVS / D^6 WD and Pass-2 SB2 forensic audits
    assert len(hvs_150) == 150
    n_em_val = sum(1 for r in hvs_150 if r["forensic_class"] == "double_peaked_emission_valley")
    n_weak = sum(1 for r in hvs_150 if r["forensic_class"] == "weak_paschen_or_continuum_ripple")
    assert n_em_val == 120 and n_weak == 30

    cool_sb2 = [r for r in sb2_30 if r["forensic_class"] == "cool_star_wide_split_sb2_candidate"]
    af_blends = [r for r in sb2_30 if r["forensic_class"] == "af_star_ca2_pa15_blend"]
    assert len(cool_sb2) == 1 and cool_sb2[0]["source_id"] == "4399927741139830144"
    assert float(cool_sb2[0]["bp_rp"]) > 1.0 and abs(float(cool_sb2[0]["dv_kms"])) > 120.0

    print("\n=== 3. CALIBRATED HVS NULL & SB2 FORENSIC AUDIT ===")
    print(
        f"  HVS top-150 visual audit: {n_em_val}/150 double-peaked emission valleys, "
        f"{n_weak}/150 weak Pa/continuum ripples, 0 new bright (G_RVS < 14.5) HVS/D^6 WDs"
    )
    for c in summary["channels"]["hvs_and_d6_wd"]["real_controls"]:
        print(f"    Real control {c['name']} ({c['source_id']}): inv_rv={c['invalid_radial_velocity']}, med_SNR_pix={c['med_snr_pix']}")
    print(
        f"  SB2 top-30 forensic split: {len(af_blends)} A/F-star Ca II+Pa15 blends, "
        f"1 cool-star wide-split survivor (Gaia DR4 {cool_sb2[0]['source_id']}, "
        f"G={cool_sb2[0]['phot_g_mean_mag']}, BP-RP={cool_sb2[0]['bp_rp']}, dv={cool_sb2[0]['dv_kms']} km/s, SNR2={cool_sb2[0]['sb2_snr']})"
    )

    # 4. 14.01%-sky 2D 8620 A DIB map & unreported-null verification (Erratum 2026-12-23)
    assert len(dib_hpx) == 1722
    sky_cov_pct = 100.0 * len(dib_hpx) / 12288.0
    assert abs(sky_cov_pct - 14.01) < 0.02
    assert summary["channels"]["dib_8620_allsky_3d"]["n_warm_stars"] == 1_069_737
    total_warm_stars = sum(int(r["n_stars"]) for r in dib_hpx)
    assert total_warm_stars == 1_069_727  # +10 stars in sparse <5-star pixels = 1,069,737 total

    low_b_raw = [float(r["ew_raw_mA"]) for r in dib_hpx if abs(float(r["b_deg"])) < 10.0]
    low_b_exc = [float(r["ew_excess_mA"]) for r in dib_hpx if abs(float(r["b_deg"])) < 10.0]
    b2_exc = [float(r["ew_excess_mA"]) for r in dib_hpx if 2.0 <= abs(float(r["b_deg"])) < 4.0]
    mid_b_raw = [float(r["ew_raw_mA"]) for r in dib_hpx if 15.0 <= abs(float(r["b_deg"])) < 35.0]
    hi_b_raw = [float(r["ew_raw_mA"]) for r in dib_hpx if abs(float(r["b_deg"])) >= 45.0]
    hi35_exc = [float(r["ew_excess_mA"]) for r in dib_hpx if abs(float(r["b_deg"])) >= 35.0]
    hi35_std = statistics.stdev(hi35_exc)
    assert abs(hi35_std - 6.76) < 0.05

    assert len(low_b_raw) == 484
    assert len(mid_b_raw) == 470
    assert len(hi_b_raw) == 413
    assert len(dib_tomo) == 107

    dists = [float(r["dist_kpc"]) for r in dib_tomo]
    ews = [float(r["dib_ew_mA"]) for r in dib_tomo]
    md, me = statistics.mean(dists), statistics.mean(ews)
    r_dist_ew = sum((a - md) * (b - me) for a, b in zip(dists, ews)) / math.sqrt(
        sum((a - md) ** 2 for a in dists) * sum((b - me) ** 2 for b in ews)
    )
    assert abs(r_dist_ew - 0.052) < 0.005
    assert nl["dib_inv_nulls_snr65"] == 458 and nl["hvs_flip_nulls"] == 2284
    dib_null_rate = nl["dib_inv_nulls_snr65"] / nl["n_clean_null_spectra"]
    dib_real_rate = 4829 / total_warm_stars
    dib_implied_fp_pct = 100.0 * dib_null_rate / dib_real_rate
    assert 19.0 < dib_implied_fp_pct < 21.0

    assert abs(statistics.median(hi_b_raw) - 109.38) < 0.05
    assert abs(statistics.median(low_b_raw) - 156.70) < 0.05
    assert abs(statistics.median(b2_exc) - 63.35) < 0.10
    assert abs(statistics.median(hi35_exc)) < 1.5

    print("\n=== 4. 14.0%-SKY 2D 8620 A DIB MAP & NULL DISCLOSURES ===")
    print(f"  Warm stars accumulated: {total_warm_stars:,} across {len(dib_hpx):,}/12,288 HEALPix nside=32 pixels ({sky_cov_pct:.2f}% sky)")
    print(
        f"  |b|<10 deg (N={len(low_b_raw)}): med raw={statistics.median(low_b_raw):.2f} mA, "
        f"med excess={statistics.median(low_b_exc):+.2f} mA, p90 excess={pctile(low_b_exc, 90):+.2f} mA"
    )
    print(f"  2<=|b|<4 deg peak med excess={statistics.median(b2_exc):+.2f} mA, max pixel excess={max(low_b_exc):+.2f} mA")
    print(f"  15<=|b|<35 deg (N={len(mid_b_raw)}): med raw={statistics.median(mid_b_raw):.2f} mA")
    print(
        f"  |b|>=45 deg floor (N={len(hi_b_raw)}): {statistics.median(hi_b_raw):.2f} mA | "
        f"|b|>=35 deg med excess={statistics.median(hi35_exc):+.2f} mA, std={hi35_std:.2f} mA"
    )
    print(f"  Parallax sightlines: N={len(dib_tomo)} (plx/err>3, d=[{min(dists):.2f}, {max(dists):.2f}] kpc, r(dist,EW)={r_dist_ew:+.3f})")
    print(f"  Disclosed nulls: dib_inv_nulls_snr65={nl['dib_inv_nulls_snr65']} (~{dib_implied_fp_pct:.1f}% implied FP), hvs_flip_nulls={nl['hvs_flip_nulls']:,}")
    print("\nALL CHECKS PASSED.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
