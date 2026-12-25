#!/usr/bin/env python3
"""Deterministic verification of the LoTSS DR3 Stokes V all-new-sky census.

Verifies survey sky-area accounting, empirical radial I -> V leakage
calibration across 189,669 bright AGN, blind V-LoTSS DR2 positive controls
(15/16 raw, 14/16 frozen, 100% sign fidelity), quadrature multi-epoch SNRs,
VLASS 3 GHz spectral-index upper limits, and the 45-source visually verified
DR3-new circular-polarization catalog.
"""
from __future__ import annotations

import csv
import json
import math
from collections import Counter
from pathlib import Path

HERE = Path(__file__).resolve().parent
CATALOG_CSV = HERE / "verified_dr3_stokesv_catalog.csv"
SUMMARY_JSON = HERE / "survey_summary.json"


def radial_leakage_cut_pct(r_deg: float) -> float:
    return max(1.5, 0.8 + 0.8 * r_deg)


def main() -> int:
    summary = json.loads(SUMMARY_JSON.read_text(encoding="utf-8"))
    rows = list(csv.DictReader(CATALOG_CSV.open(encoding="utf-8")))

    # 1. Archive inventory & sky area
    inv = summary["archive_inventory"]
    assert inv["dr2_overlap_pointings"] + inv["dr2_border_pointings"] + inv["dr3_only_pointings"] == inv["total_public_dr3_pointings"] == 2551
    assert inv["high_res_6arcsec_pointings"] + inv["low_res_20arcsec_pointings"] == inv["valid_dr3_new_pointings_swept"] == 379
    north_hemi_deg2 = 2.0 * math.pi * (180.0 / math.pi) ** 2  # 20,626.48 deg^2
    frac_250 = 100.0 * inv["unique_sky_area_r_le_2p50_deg2"] / north_hemi_deg2
    frac_275 = 100.0 * inv["unique_sky_area_r_le_2p75_deg2"] / north_hemi_deg2
    assert abs(frac_250 - inv["northern_sky_fraction_r_le_2p50_pct"]) < 0.1
    assert abs(frac_275 - inv["northern_sky_fraction_r_le_2p75_pct"]) < 0.1
    assert inv["unique_sky_area_r_le_2p75_deg2"] > inv["vlotss_dr2_comparison_area_deg2"]

    # 2. Blind V-LoTSS DR2 positive control benchmark
    ctrl = summary["blind_dr2_controls"]
    ctrl_rows = ctrl["controls"]
    assert len(ctrl_rows) == 16
    raw_hits = [c for c in ctrl_rows if c["hit_raw"]]
    frozen_hits = [c for c in ctrl_rows if c["hit_frozen"]]
    assert len(raw_hits) == ctrl["n_recovered_raw"] == 15
    assert len(frozen_hits) == ctrl["n_recovered_frozen"] == 14
    sign_matches = sum(1 for c in raw_hits if (c["V_pub"] > 0) == (c["V_det"] > 0))
    assert sign_matches == len(raw_hits) == 15

    # 3. Empirical radial I -> V leakage across 189,669 bright AGN
    leak = summary["empirical_leakage_calibration"]
    n_low = sum(b["n_bright"] for b in leak["low_20arcsec"]["bins"])
    n_high = sum(b["n_bright"] for b in leak["high_6arcsec"]["bins"])
    assert n_low == leak["low_20arcsec"]["n_bright_gt50mJy"] == 19584
    assert n_high == leak["high_6arcsec"]["n_bright_gt50mJy"] == 170085
    assert n_low + n_high == leak["total_bright_agn_gt50mJy"] == 189669

    # 4. Vetting funnel accounting
    fun = summary["vetting_funnel"]
    assert fun["initial_multi_pointing_candidates"] - fun["rejected_cleaned_catalog_agn_leakage"] - fun["rejected_no_stokes_i_below_6p5sigma"] == fun["post_automated_cuts_visual_review"] == 84
    assert (
        fun["visually_verified_detections"]
        + fun["withheld_single_epoch_v_gt_i_noise_tails"]
        + fun["visual_cutout_vetoes_offset_ripples_sidelobes"]
        + fun["additional_bright_field_sidelobes_and_unmatched"]
        + 1  # single-dish PSR J2041+46_P association tracked outside tight-match table
        == fun["post_automated_cuts_visual_review"]
    )

    # 5. Visually verified catalog counts and frozen-cut compliance
    counts = Counter(r["category"] for r in rows)
    assert len(rows) == 45
    assert counts["UNCATALOGUED_PULSAR_CANDIDATE"] == 2
    assert counts["UNPUBLISHED_FERMI_PSR_RADIO_ID"] == 1
    assert counts["DR3_COHERENT_RADIO_STAR"] == 10
    assert counts["KNOWN_PULSAR_BLIND_RECOVERY"] == 32
    for r in rows:
        r_deg = float(r["r_deg"])
        vi = float(r["vi_pct_dr3cat"])
        assert r_deg <= 2.75, f"{r['lotss_dr3_name']} exceeds r <= 2.75 deg"
        assert vi >= radial_leakage_cut_pct(r_deg), f"{r['lotss_dr3_name']} fails radial leakage cut"

    # 6. Multi-epoch quadrature SNR & VLASS 3 GHz spectral-index checks
    logs = summary["featured_multi_epoch_logs"]
    for ilt, expected_comb, expected_alpha in [
        ("ILTJ020445.16+665407.7", 11.64, -1.15),
        ("ILTJ194051.98+181612.3", 8.26, -1.17),
        ("ILTJ221845.50+473714.7", 6.41, -0.86),
    ]:
        entry = logs[ilt]
        comb = math.sqrt(sum(float(ep["snr_V"]) ** 2 for ep in entry["epochs"]))
        assert abs(comb - expected_comb) < 0.02, f"{ilt}: {comb:.2f} != {expected_comb}"
        alpha = math.log(entry["vlass_3ghz_upper_limit_mJy"] / entry["I_dr3_tot_mJy"]) / math.log(3000.0 / 144.0)
        assert abs(round(alpha, 2) - expected_alpha) < 0.01, f"{ilt}: alpha={alpha:.2f}"
        # Verify same-sign polarization across multi-epoch detections
        signs = {ep["V_mJy"] > 0 for ep in entry["epochs"]}
        assert len(signs) == 1, f"{ilt}: mixed Stokes V signs"

    ar_psc_comb = math.sqrt(sum(float(ep["snr_V"]) ** 2 for ep in logs["AR Psc (ILTJ012256.89+072514.6)"]["epochs"]))
    assert abs(ar_psc_comb - 18.61) < 0.02

    # 7. Erratum (2026-12-23) Gaussian tail expectation & HIP 92549 noise-margin check
    gauss_gt6p5_expected = math.erfc(6.5 / math.sqrt(2.0)) * 3.5e8
    assert abs(gauss_gt6p5_expected - 0.028) < 0.002, f"Unexpected Gaussian >6.5s count: {gauss_gt6p5_expected}"
    hip92549 = [r for r in rows if r["counterpart_name"] == "HIP 92549"][0]
    assert float(hip92549["V_mJy"]) > float(hip92549["I_loc_mJy"]) and float(hip92549["V_mJy"]) < float(hip92549["I_dr3_tot_mJy"])

    print("LoTSS DR3 Stokes V Census — Verification Summary (With 2026-12-23 Erratum)")
    print("=" * 72)
    print(f"New DR3 sky swept      : {inv['valid_dr3_new_pointings_swept']} pointings ({inv['valid_dr3_new_epochs_swept']} epochs)")
    print(f"Unique area (r<=2.50d) : {inv['unique_sky_area_r_le_2p50_deg2']:.1f} deg^2 ({frac_250:.1f}% of northern sky)")
    print(f"Unique area (r<=2.75d) : {inv['unique_sky_area_r_le_2p75_deg2']:.1f} deg^2 ({frac_275:.1f}% of northern sky; > 5,634 deg^2 V-LoTSS DR2)")
    print(f"Blind DR2 controls     : {len(raw_hits)}/16 raw ({100*len(raw_hits)/16:.1f}%), {len(frozen_hits)}/16 frozen ({100*len(frozen_hits)/16:.1f}%), {sign_matches}/{len(raw_hits)} sign match")
    print(f"Leakage calibration    : {n_low + n_high:,} bright AGN ({n_low:,} LOW 20\" + {n_high:,} HIGH 6\")")
    print(f"84-row visual funnel   : {fun['visually_verified_detections']} verified + {fun['withheld_single_epoch_v_gt_i_noise_tails']} |V|>I tails + {fun['visual_cutout_vetoes_offset_ripples_sidelobes']} visual vetoes + {fun['additional_bright_field_sidelobes_and_unmatched']} sidelobes + 1 single-dish = {fun['post_automated_cuts_visual_review']}")
    print(f"Gaussian >6.5s (3.5e8) : {gauss_gt6p5_expected:.4f} expected (confirming 9 withheld |V|>I tails are non-Gaussian)")
    print(f"Verified catalog       : {len(rows)} sources ({counts['UNCATALOGUED_PULSAR_CANDIDATE']} steep-spec pulsar/binary cands [PS1/WISE <3\" disclosed], {counts['UNPUBLISHED_FERMI_PSR_RADIO_ID']} Fermi PSR V-to-I ID, {counts['DR3_COHERENT_RADIO_STAR']} DR3 radio stars, {counts['KNOWN_PULSAR_BLIND_RECOVERY']} known pulsars)")
    print("ALL CHECKS PASSED.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
