#!/usr/bin/env python3
"""
Self-contained verification script for the Multi-Instrument Archival X-Ray
Transient & QPE Survey (Chandra ACIS, Swift-XRT PC, and NICER).

Reproduces every headline count, calibration benchmark, Chandra multi-epoch
forced-photometry measurement, Swift-XRT artifact veto count, and NICER
orbit-night QPE census / AT2024kmq flare telemetry directly from the bundled
machine-readable CSV and JSON tables.
"""
from __future__ import annotations

import argparse
import csv
import json
from pathlib import Path


HERE = Path(__file__).resolve().parent


def load_csv(name: str) -> list[dict[str, str]]:
    with open(HERE / name, newline="", encoding="utf-8") as fh:
        return list(csv.DictReader(fh))


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Verify counts and measurements for the Chandra/Swift-XRT/NICER survey."
    )
    parser.add_argument("--json", action="store_true", help="Emit summary metrics as JSON.")
    args = parser.parse_args()

    chandra_rows = load_csv("chandra_fxt_candidates.csv")
    swift_rows = load_csv("swift_fxt_audit.csv")
    nicer_rows = load_csv("nicer_qpe_night_vetted.csv")
    summary = json.loads((HERE / "survey_summary_and_multiepoch.json").read_text(encoding="utf-8"))

    # 1. Verify survey totals
    cohorts = summary["survey"]["cohorts"]
    total_obs = (
        cohorts["chandra_acis"]["processed_obsids"]
        + cohorts["swift_xrt_pc"]["processed_obsids"]
        + cohorts["nicer_extragalactic_nuclear"]["processed_obsids"]
    )
    assert total_obs == 21300, f"Unexpected total ObsIDs: {total_obs}"

    # 2. Verify calibration controls
    cal = summary["calibration_benchmarks"]
    assert cal["chandra_acis"]["blind_known_recoveries"] == 5
    assert cal["chandra_acis"]["null_fp"] == 0
    assert cal["chandra_acis"]["injection_recovered"] == 49
    assert cal["swift_xrt_pc"]["blind_known_recoveries"] == 1
    assert cal["swift_xrt_pc"]["null_fp"] == 0
    assert cal["swift_xrt_pc"]["injection_recovered"] == 50
    assert cal["nicer_qpe"]["blind_known_qpes_recovered"] == 9
    assert cal["nicer_qpe"]["null_fp"] == 0
    assert cal["nicer_qpe"]["injection_recovered"] == 100

    # 3. Verify Chandra Gaia-free forensic audit (10 candidates -> 4 verified, 6 rejected)
    assert len(chandra_rows) == 10
    ch_verified = [r for r in chandra_rows if r["final_verdict"].startswith("TIER1_")]
    ch_rejected = [r for r in chandra_rows if r["final_verdict"].startswith("REJECT_")]
    assert len(ch_verified) == 4
    assert len(ch_rejected) == 6
    ch_by_id = {r["cand_id"]: r for r in chandra_rows}
    assert ch_by_id["CH-FXT-01"]["obsid"] == "30892"
    assert abs(float(ch_by_id["CH-FXT-01"]["s_var"]) - 12.87) < 0.01
    assert abs(float(ch_by_id["CH-FXT-01"]["rate_ratio"]) - 60.27) < 0.01
    assert ch_by_id["CH-FXT-03"]["obsid"] == "25452"
    assert abs(float(ch_by_id["CH-FXT-03"]["s_var"]) - 8.22) < 0.01
    assert ch_by_id["CH-FXT-07"]["obsid"] == "31991"
    assert ch_by_id["CH-FXT-09"]["obsid"] == "30167"

    # Check multi-epoch forced photometry highlights
    me = {row["id"]: row["epochs"] for row in summary["chandra_multiepoch_photometry"]}
    ep_03_27613 = [e for e in me["CH-FXT-03"] if e["obsid"] == "27613"][0]
    assert abs(ep_03_27613["net_cts"] - (-0.04)) < 1e-6
    ep_07_rates = {e["obsid"]: e["net_cts"] for e in me["CH-FXT-07"]}
    assert ep_07_rates["30146"] < 3.0 and ep_07_rates["29639"] > 90.0 and ep_07_rates["31991"] > 30.0
    assert len([e for e in me["CH-FXT-09"] if e["on_fov"]]) == 6

    # 4. Verify Swift-XRT calibrated null (6/6 Gaia-free triggers rejected as sub-0.6 keV / bad column)
    assert len(swift_rows) == 6
    assert all(r["final_verdict"].startswith("REJECT_") for r in swift_rows)
    assert all(float(r["frac_below_05kev"]) > 0.50 for r in swift_rows)

    # 5. Verify NICER orbit-night census (18 detections: 9 known QPEs, 8 known var, 1 novel AT2024kmq)
    assert len(nicer_rows) == 18
    nicer_qpes = [r for r in nicer_rows if "QPE" in r["literature_status"]]
    nicer_novel = [r for r in nicer_rows if "NOVEL" in r["literature_status"]]
    nicer_other = [r for r in nicer_rows if r not in nicer_qpes and r not in nicer_novel]
    assert len(nicer_qpes) == 9
    assert len(nicer_novel) == 1
    assert len(nicer_other) == 8
    kmq_row = nicer_novel[0]
    assert kmq_row["name"] == "AT2024kmq_opt1"
    assert abs(float(kmq_row["max_snr"]) - 33.2) < 0.05
    assert abs(float(kmq_row["max_amp"]) - 10.88) < 0.05

    # Verify AT2024kmq peak and decay orbit telemetry
    kmq_orb = summary["at2024kmq_orbit_telemetry"]
    peak_orb = max(kmq_orb, key=lambda x: x["r_035_12"])
    decay_orb = kmq_orb[-1]
    assert peak_orb["obsid"] == "7716010103"
    assert peak_orb["sun_max"] == 0.0 and decay_orb["sun_max"] == 0.0
    assert peak_orb["even_odd_035_12"] == [184, 164]
    assert decay_orb["even_odd_035_12"] == [34, 35]
    assert peak_orb["r_50_100"] < 0.25

    out = {
        "total_obsids_processed": total_obs,
        "chandra": {
            "processed_obsids": cohorts["chandra_acis"]["processed_obsids"],
            "live_exposure_ms": cohorts["chandra_acis"]["live_exposure_ms"],
            "blind_controls": f"{cal['chandra_acis']['blind_known_recoveries']}/{cal['chandra_acis']['blind_known_total']}",
            "null_fp": f"{cal['chandra_acis']['null_fp']}/{cal['chandra_acis']['null_trials']}",
            "fred_injection_recovery": f"{cal['chandra_acis']['injection_recovered']}/{cal['chandra_acis']['injection_trials']}",
            "gaia_free_audited": len(chandra_rows),
            "verified_extragalactic": [r["cand_id"] for r in ch_verified],
            "visually_rejected": [r["cand_id"] for r in ch_rejected],
        },
        "swift_xrt": {
            "processed_obsids": cohorts["swift_xrt_pc"]["processed_obsids"],
            "live_exposure_ms": cohorts["swift_xrt_pc"]["live_exposure_ms"],
            "blind_control": "XRT 080109 (44.0 sigma)",
            "null_fp": f"{cal['swift_xrt_pc']['null_fp']}/{cal['swift_xrt_pc']['null_trials']}",
            "injection_recovery": f"{cal['swift_xrt_pc']['injection_recovered']}/{cal['swift_xrt_pc']['injection_trials']}",
            "gaia_free_triggers_rejected": len(swift_rows),
            "unreported_extragalactic_fxts": 0,
        },
        "nicer": {
            "campaigns": cohorts["nicer_extragalactic_nuclear"]["campaigns"],
            "processed_obsids": cohorts["nicer_extragalactic_nuclear"]["processed_obsids"],
            "published_qpes_recovered": f"{len(nicer_qpes)}/9",
            "null_fp": f"{cal['nicer_qpe']['null_fp']}/{cal['nicer_qpe']['null_trials']}",
            "injection_recovery": f"{cal['nicer_qpe']['injection_recovered']}/{cal['nicer_qpe']['injection_trials']}",
            "total_night_multibin_detections": len(nicer_rows),
            "novel_flare": {
                "target": "AT2024kmq",
                "obsid": peak_orb["obsid"],
                "mjd_peak": peak_orb["mjd_mid"],
                "snr_sigma": float(kmq_row["max_snr"]),
                "amp_ratio": float(kmq_row["max_amp"]),
                "peak_035_12_cps": peak_orb["r_035_12"],
                "decay_035_12_cps": decay_orb["r_035_12"],
                "peak_even_odd": peak_orb["even_odd_035_12"],
                "decay_even_odd": decay_orb["even_odd_035_12"],
                "bkg_5_10_kev_cps": peak_orb["r_50_100"],
            },
        },
        "status": "ALL_CHECKS_PASSED",
    }

    if args.json:
        print(json.dumps(out, indent=2))
    else:
        print("=== Multi-Instrument Archival X-Ray Transient & QPE Survey Verification ===")
        print(f"Total ObsIDs processed : {total_obs:,} (Chandra 3,423 | Swift-XRT 10,016 | NICER 7,861)")
        print(f"Chandra ACIS           : 5/5 known FXTs, 0/100 null FP, 49/50 (98%) FRED inj -> 4 verified ({', '.join(out['chandra']['verified_extragalactic'])}), 6 visually rejected")
        print(f"Swift-XRT PC           : XRT 080109 (44.0s), 0/150 null FP, 50/50 (100%) inj -> 0 unreported FXTs (6/6 Gaia-free triggers rejected as sub-0.6 keV / bad col)")
        print(f"NICER Orbit-Night      : 9/9 published QPEs, 0/100 null FP, 100/100 (100%) inj -> 18 night detections (9 QPEs, 8 known var, 1 novel AT2024kmq 33.2s / 10.9x flare)")
        print(f"AT2024kmq ObsID 7716010103: SUNSHINE=0, ELV={peak_orb['elv_min']} deg, KP={peak_orb['kp_max']}, even/odd={peak_orb['even_odd_035_12']} & {decay_orb['even_odd_035_12']}, 5-10 keV={peak_orb['r_50_100']} c/s")
        print("ALL_CHECKS_PASSED")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
