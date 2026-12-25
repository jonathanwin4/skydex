#!/usr/bin/env python3
"""Deterministic verification script for the ZTF DR24 HATS 30.24M-star compact-object survey."""
from __future__ import annotations

import csv
import json
from pathlib import Path
import sys

HERE = Path(__file__).resolve().parent


def load_json(name: str) -> dict:
    return json.loads((HERE / name).read_text(encoding="utf-8"))


def load_csv(name: str) -> list[dict[str, str]]:
    with (HERE / name).open(encoding="utf-8", newline="") as fh:
        return list(csv.DictReader(fh))


def main() -> int:
    summary = load_json("survey_summary.json")
    epochs = load_json("eclipsing_wd_epochs.json")
    tier1 = load_csv("tier1_discoveries.csv")
    controls = load_csv("blind_controls_and_rediscoveries.csv")

    prod = summary["production_sweep"]
    n_compact = prod["targeted_northern_gaia_compact"]["clean_stars_swept"]
    n_w1 = prod["broad_hats_wave1"]["clean_stars_swept"]
    n_w2 = prod["broad_hats_wave2"]["clean_stars_swept"]
    n_broad = n_w1 + n_w2
    n_total = n_compact + n_broad

    assert n_compact == 267_309, f"Unexpected compact count: {n_compact}"
    assert n_broad == 29_973_843, f"Unexpected broad count: {n_broad}"
    assert n_total == 30_241_152, f"Unexpected total count: {n_total}"
    assert prod["totals"]["total_clean_stars_swept"] == n_total
    assert prod["targeted_northern_gaia_compact"]["partitions_scanned"] == 12_364
    assert prod["targeted_northern_gaia_compact"]["extract_errors"] == 0
    assert prod["broad_hats_wave1"]["partitions"] + prod["broad_hats_wave2"]["partitions"] == 320

    # Verify trigger totals match wave sums across every channel
    for key in ("ch1_dwd", "ch2a_bls", "ch2b_debris", "ch3_slb", "ch4_vanish"):
        s = (
            prod["targeted_northern_gaia_compact"]["raw_triggers"][key]
            + prod["broad_hats_wave1"]["raw_triggers"][key]
            + prod["broad_hats_wave2"]["raw_triggers"][key]
        )
        assert s == prod["totals"]["raw_triggers"][key], f"Mismatch for {key}: {s}"

    # Verify calibrated time-shuffled null gate (<0.1% on all 7 statistics)
    null_cal = summary["calibrated_time_shuffled_null"]
    n_null = null_cal["n_real_ztf_stars"]
    assert n_null == 14_939
    assert len(null_cal["channels"]) == 7
    max_fp = 0.0
    for ch in null_cal["channels"]:
        calc_rate = ch["n_fp"] / n_null
        assert abs(calc_rate - ch["fp_rate"]) < 1e-6, f"FP mismatch for {ch['stat']}"
        assert calc_rate < null_cal["gate_max_fp_rate"], f"Null gate failed: {ch['stat']}"
        max_fp = max(max_fp, calc_rate)

    # Verify synthetic injection recovery rates
    for inj in summary["synthetic_injections"]:
        calc = inj["recovered"] / inj["tested"]
        assert abs(calc - inj["rate"]) < 1e-3, f"Injection mismatch: {inj['signal_class']}"

    # Verify archived 12-row catalog integrity (Erratum 2026-12-23: ZTF J1529+2928 is
    # published spotted WD SDSS J152934.98+292801.9, Kilic et al. 2015 arXiv:1511.07320 -> 11 candidates)
    assert len(tier1) == 12, f"Expected 12 archived rows, got {len(tier1)}"
    desigs = [r["designation"] for r in tier1]
    assert len(set(desigs)) == 12, "Duplicate designations in tier1_discoveries.csv"
    known_reclassified = [r for r in tier1 if r["gaia_dr3_source_id"] == "1273456463234876288"]
    assert len(known_reclassified) == 1 and known_reclassified[0]["designation"] == "ZTF J1529+2928"
    remaining_candidates = [r for r in tier1 if r["gaia_dr3_source_id"] != "1273456463234876288"]
    assert len(remaining_candidates) == 11
    for r in tier1:
        ra = float(r["ra_deg"])
        dec = float(r["dec_deg"])
        assert 0.0 <= ra <= 360.0 and -30.0 <= dec <= 90.0, f"Invalid coords for {r['designation']}"
        assert int(r["n_ztf_clean"]) >= 1000, f"Low epoch count for {r['designation']}"

    # Verify blind controls & rediscoveries
    blind_ctrls = [r for r in controls if r["role"] == "blind_control"]
    redisc = [r for r in controls if r["role"] == "blind_rediscovery"]
    assert len(blind_ctrls) == 14
    assert sum(1 for r in blind_ctrls if r["verdict"] == "PASS") == 10
    assert len(redisc) == 2

    # Verify deeply eclipsing WD epoch sums
    for wd in epochs["deeply_eclipsing_white_dwarfs"]:
        assert len(wd["eclipse_nights"]) == wd["n_dip_nights"]
        assert sum(n["n_pts"] for n in wd["eclipse_nights"]) == wd["n_deep_epochs"]

    print(f"Total clean multi-band stars swept: {n_total:,} ({n_compact:,} compact + {n_broad:,} broad)")
    print(f"Calibrated time-shuffled null ({n_null:,} stars): max FP rate = {max_fp * 100:.4f}% (<0.10% gate)")
    print(f"Blind controls: {sum(1 for r in blind_ctrls if r['verdict'] == 'PASS')}/14 PASS, 2 PARTIAL, 2 DIAGNOSED; {len(redisc)} landmark blind rediscoveries + SDSS J1529+2928 (Kilic+2015)")
    print(f"Remaining photometric candidates: {len(remaining_candidates)} (plus 1 reclassified known spotted WD in archived 12-row CSV)")
    print("ALL CHECKS PASSED")
    return 0


if __name__ == "__main__":
    sys.exit(main())
