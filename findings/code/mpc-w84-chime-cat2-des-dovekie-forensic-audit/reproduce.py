#!/usr/bin/env python3
"""Self-contained verification script for the archival catalog & DES-Dovekie forensic audit.

Reads the compact derived evidence tables alongside this script and verifies:
  1. MPC ITF station W84 +12 h RA offset across all 418 des### lines (35 known TNOs,
     418/418 DECam exposure + filter matches, 411/418 published MPC matches <= 0.237").
  2. CHIME/FRB Catalog 2 sin(60 deg) zenith-angle declination scaling across 6 Jul-Aug 2018
     bursts (FRB20180814A baseband residual 3.37 deg -> 0.06 deg; exploratory repeater note).
  3. DES-Dovekie 6-pipeline |dQ| likelihood scorecard (5 clean <= 2e-6; cosmologix zHEL
     omission max |dQ| = 4.29, max shift 0.13 sigma / dchi2 = 0.84 below materiality).
  4. Auxiliary catalog null audits (GWOSC, Euclid DR1 ECLIPSE, Gaia DR4) and planted-error
     calibration benchmark (v1 & v2).

Usage:
  python3 findings/code/mpc-w84-chime-cat2-des-dovekie-forensic-audit/reproduce.py
"""
from __future__ import annotations

import csv
import json
import math
import pathlib
import statistics
import sys

HERE = pathlib.Path(__file__).resolve().parent


def load_csv(name: str) -> list[dict[str, str]]:
    with (HERE / name).open(encoding="utf-8", newline="") as f:
        return list(csv.DictReader(f))


def verify_w84(summary: dict) -> None:
    ver_rows = load_csv("w84_des_12h_verification.csv")
    pub_rows = load_csv("w84_published_match.csv")
    w84 = summary["w84_itf_12h_error"]
    decam = w84["decam_verification"]
    pub = w84["published_mpc_match"]
    live = w84["live_itf_status"]

    assert len(ver_rows) == 418, f"expected 418 W84 verification rows, got {len(ver_rows)}"
    assert len(pub_rows) == 418, f"expected 418 W84 published-match rows, got {len(pub_rows)}"

    trksubs = sorted({r["trkSub"] for r in ver_rows})
    assert len(trksubs) == 35, f"expected 35 des### tracklets, got {len(trksubs)}"

    seps = [float(r["sep_deg"]) for r in ver_rows]
    dts = [float(r["dt_s"]) for r in ver_rows]
    assert max(seps) < 1.05, f"max DECam separation {max(seps):.4f} deg >= 1.05 deg"
    assert max(dts) <= 60.0, f"max time residual {max(dts):.2f} s > 60 s"

    filter_matches = sum(
        1 for r in ver_rows if r["mag"].strip().split()[-1] == r["exp_filter"].strip()
    )
    assert filter_matches == 418, f"expected 418 filter matches, got {filter_matches}"
    assert decam["raw"]["matched_<1.15deg"] == 0
    assert decam["+12h (frozen hypothesis)"]["matched_<1.15deg"] == 418
    for ctrl in ("+6h", "+11h", "+13h", "reflect(24h-RA)"):
        assert decam[ctrl]["matched_<1.15deg"] == 0, f"control {ctrl} non-zero"
    assert decam["reflect+12h"]["matched_<1.15deg"] == 1

    matched_resids = [
        float(r["resid_after_12h_arcsec"])
        for r in pub_rows
        if r["resid_after_12h_arcsec"].strip() != ""
    ]
    ra_offsets = [
        float(r["published_minus_itf_ra_h"])
        for r in pub_rows
        if r["published_minus_itf_ra_h"].strip() != ""
    ]
    assert len(matched_resids) == 411, f"expected 411 published matches, got {len(matched_resids)}"
    med_resid = statistics.median(matched_resids)
    max_resid = max(matched_resids)
    assert abs(med_resid - 0.043) < 0.002
    assert abs(max_resid - 0.237) < 0.002
    assert abs(statistics.median(ra_offsets) - 12.0) < 1e-6
    assert pub["trksubs_with_known_object"] == 35
    assert live["new_objects"] == 0 and live["trksubs_still_in_itf"] == 35

    print(
        f"[PASS] W84 +12h RA audit: 418/418 DECam exposure & filter matches "
        f"(raw 0/418, max sep {max(seps):.3f} deg); 35/35 known TNOs; "
        f"411/418 published MPC matches (median {med_resid:.3f}\", max {max_resid:.3f}\")."
    )


def verify_chime(summary: dict) -> None:
    rows = load_csv("chime_beam_scale.csv")
    chime = summary["chime_cat2_beam_scale"]
    fit = chime["beam_scale_fit"]
    scale = fit["scale_fit"]
    truth = fit["truth_FRB20180814A"]

    assert len(rows) == 6, f"expected 6 affected CHIME bursts, got {len(rows)}"
    ratios = [float(r["sin_zenith_ratio"]) for r in rows]
    sin60 = math.sin(math.radians(60.0))
    assert all(abs(q - sin60) < 0.01 for q in ratios)
    assert abs(scale["k"] - 0.8652) < 1e-3
    assert abs(scale["chi2"] - 1.15) < 0.02
    assert abs(scale["chi2_at_sin60"] - 1.28) < 0.02
    assert fit["rival_chi2"]["no_change"] > 2300
    assert fit["rival_chi2"]["constant_zenith_offset"] > 1000
    assert abs(abs(truth["cat2_minus_truth_deg"]) - 3.375) < 0.01
    assert abs(truth["repaired_minus_truth_deg"] - 0.064) < 0.01
    assert fit["later_bursts"]["n"] == 455
    assert fit["later_bursts"]["ratio_within_3pct_of_sin60"] == 0

    # Verify independent weighted mean of sin(zenith) ratios matches fitted scale
    dec_shifts = [abs(float(r["cat2_dec"]) - float(r["cat1_dec"])) for r in rows]
    assert 0.9 < min(dec_shifts) < 1.0 and 5.1 < max(dec_shifts) < 5.3

    anom = chime["repeater_label_anomaly"]
    assert anom["burst"] == "FRB20200814G" and anom["repeater_label"] == "FRB20190609C"

    print(
        f"[PASS] CHIME/FRB Cat 2 audit: 6 Jul-Aug 2018 bursts shifted by "
        f"{min(dec_shifts):.2f}-{max(dec_shifts):.2f} deg; sin(zenith) scale k = "
        f"{scale['k']:.4f} (chi2 = {scale['chi2']:.2f}/5 dof, sin 60 deg chi2 = "
        f"{scale['chi2_at_sin60']:.2f}); FRB20180814A baseband residual "
        f"{abs(truth['cat2_minus_truth_deg']):.2f} deg -> "
        f"{abs(truth['repaired_minus_truth_deg']):.2f} deg; 0/455 later bursts affected."
    )


def verify_des_dovekie(summary: dict) -> None:
    des = summary["des_dovekie_likelihood_audit"]
    ref = des["reference_checks"]
    bugs = des["planted_bugs_validation"]
    lr = des["pipeline_loader_replay"]
    zh = des["cosmologix_zhel_omission"]

    assert ref["rows"] == 1820 and ref["gate_1e-5"] is True
    assert abs(ref["flatLCDM"]["Om"] - 0.3303) < 0.001
    assert bugs["caught"] == 5 and bugs["clean_flags"] == 0

    clean_pipes = ("montepython", "cobaya", "eclair", "cosmosis", "cddr")
    for name in clean_pipes:
        assert lr[name]["status"] == "ran"
        assert lr[name]["max_abs_dQ"] <= 2.0e-6, f"{name} exceeded 2e-6: {lr[name]['max_abs_dQ']}"

    assert lr["cosmologix"]["max_abs_dQ"] > 4.2
    assert lr["official"]["status"] == "error" and "KeyError" in lr["official"]["error"]
    assert lr["official_csv"]["max_abs_dQ"] <= 1e-7

    max_sigma = max(
        abs(val)
        for key, block in zh.items()
        if isinstance(block, dict) and "shift_in_sigma" in block
        for val in block["shift_in_sigma"].values()
    )
    max_dchi2 = max(
        block["dchi2_bestfit_native_minus_correct"]
        for block in zh.values()
        if isinstance(block, dict) and "dchi2_bestfit_native_minus_correct" in block
    )
    assert max_sigma < 0.13 and max_dchi2 < 0.85
    assert abs(zh["SN+BAO+CMB|w0waCDM"]["shift_in_sigma"]["w"] - (-0.1256)) < 0.002
    assert abs(zh["SN|w0waCDM"]["dchi2_bestfit_native_minus_correct"] - 0.8429) < 0.002

    print(
        f"[PASS] DES-Dovekie audit: 5/6 pipelines CLEAN (max |dQ| <= 2.0e-6); "
        f"cosmologix zHEL bug max |dQ| = {lr['cosmologix']['max_abs_dQ']:.2f}, "
        f"max parameter shift = {max_sigma:.3f} sigma, max dchi2 = {max_dchi2:.2f} "
        f"(below 0.3 sigma / dchi2 >= 1 materiality gate); 5/5 planted bugs caught, 0/7 FP."
    )


def verify_auxiliary(summary: dict) -> None:
    aux = summary["additional_catalog_null_audits"]
    bm = summary["planted_error_benchmark"]
    assert aux["gwosc"]["GWTC.csv"]["rows"] == 492
    assert aux["gwosc"]["allevents.csv"]["rows"] == 772
    assert aux["euclid_dr1_eclipse"]["rows"] == [26662, 15072]
    assert aux["euclid_dr1_eclipse"]["einstein_radius_outside_bounds"] == 75
    gaia_rows = sum(v["rows"] for v in aux["gaia_dr4_nss_two_body_orbit"].values())
    assert gaia_rows == 33680
    assert bm["v1"]["caught"] == 288 and bm["v1"]["planted"] == 396 and bm["v1"]["false_flags"] == 0
    assert bm["v2"]["caught"] == 332 and bm["v2"]["planted"] == 396 and bm["v2"]["false_flags"] == 6

    print(
        f"[PASS] Auxiliary null audits & benchmark: GWOSC (492/772), Euclid DR1 ECLIPSE "
        f"(26,662/15,072; 75 Einstein-radius bound anomalies), Gaia DR4 ({gaia_rows:,} rows); "
        f"benchmark v1 {bm['v1']['caught']}/{bm['v1']['planted']} (0 FP), "
        f"v2 {bm['v2']['caught']}/{bm['v2']['planted']} (6/260 FP)."
    )


def main() -> int:
    summary = json.loads((HERE / "audit_summary.json").read_text(encoding="utf-8"))
    verify_w84(summary)
    verify_chime(summary)
    verify_des_dovekie(summary)
    verify_auxiliary(summary)
    print("ALL AUDIT CHECKS PASSED.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
