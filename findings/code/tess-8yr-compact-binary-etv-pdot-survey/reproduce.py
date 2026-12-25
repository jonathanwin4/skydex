#!/usr/bin/env python3
"""Offline verifier for the 8-year TESS compact-binary eclipse-timing (ETV/Pdot) survey.

Zero external dependencies (Python 3 standard library only). Recomputes and asserts
every headline survey count, timing-calibration check, synthetic null-battery bound,
Applegate-vetoed sharp-eclipse ETV detection, spot/cycle-slip veto, and benchmark
Pdot 3-sigma upper limit directly from the committed derived tables.
"""

from __future__ import annotations

import csv
import json
import math
import pathlib
import statistics
from collections import Counter

HERE = pathlib.Path(__file__).resolve().parent


def load_csv(name: str) -> list[dict[str, str]]:
    with (HERE / name).open(encoding="utf-8", newline="") as f:
        return list(csv.DictReader(f))


def load_json(name: str) -> dict:
    return json.loads((HERE / name).read_text(encoding="utf-8"))


def main() -> int:
    rows = load_csv("survey_results.csv")
    null_rows = load_csv("null_battery.csv")
    triggers = load_json("vetoed_triggers_and_benchmarks.json")
    timing = load_json("timing_verification.json")

    # 1. Survey sample & verdict funnel
    n_observed = len(rows)
    timing_counts = Counter(r["timing_status"] for r in rows)
    verdict_counts = Counter(r["verdict"] for r in rows)
    modelled = [r for r in rows if r["verdict"] in ("NULL_LINEAR", "VETOED", "CANDIDATE")]
    n_modelled = len(modelled)
    n_candidates = verdict_counts.get("CANDIDATE", 0)
    n_vetoed = verdict_counts.get("VETOED", 0)
    n_null_linear = verdict_counts.get("NULL_LINEAR", 0)
    n_insuff = verdict_counts.get("INSUFFICIENT_EPOCHS", 0)
    n_no_timing = verdict_counts.get("NO_TIMING", 0)
    star_sectors_obs = sum(int(r["n_obs_sectors"]) for r in rows if r["n_obs_sectors"])
    star_sectors_timed = sum(int(r["n_sectors_timed"]) for r in rows if r["n_sectors_timed"])

    assert n_observed == 728, f"Expected 728 observed compact EBs, got {n_observed}"
    assert timing_counts["OK"] == 564, f"Expected 564 OK timings, got {timing_counts['OK']}"
    assert timing_counts["TOO_FEW_TIMINGS"] == 104
    assert timing_counts["SIGNAL_NOT_DETECTED"] == 60
    assert n_modelled == 215, f"Expected 215 modelled compact EBs, got {n_modelled}"
    assert n_null_linear == 209
    assert n_vetoed == 6
    assert n_candidates == 0, f"Expected 0 unvetoed candidates, got {n_candidates}"
    assert n_insuff == 349
    assert n_no_timing == 164
    assert star_sectors_obs == 4035
    assert star_sectors_timed == 3055

    # 2. TESS S1-S110 barycentric timing & FFI-SPOC cross-cadence calibration
    assert timing["cubes_indexed"] == 1760
    assert timing["cubes_expected"] == 1760
    assert timing["cubes_barycentric_verified_lt_2s"] == 1760
    assert "BTC_PIX1" in timing["barycentric_reference_keywords"]
    assert "BTC_PIX2" in timing["barycentric_reference_keywords"]
    assert all(c["bary_ref_resid_s"] < 2.0 for c in timing["preflight_cube_spotchecks"])
    assert all(row["within_2sigma"] for row in timing["ffi_minus_spoc_cross_cadence"])
    assert timing["targets_refitted_for_common_mode_offset"] == 0

    # 3. Synthetic linear null battery (0/996 false candidates)
    n_sim = len(null_rows)
    null_verdicts = Counter(r["verdict"] for r in null_rows)
    null_modelled = [r for r in null_rows if r["verdict"] in ("NULL_LINEAR", "VETOED", "CANDIDATE")]
    null_candidates = sum(1 for r in null_modelled if r["verdict"] == "CANDIDATE")
    null_vetoed = sum(1 for r in null_modelled if r["verdict"] == "VETOED")
    ul_95 = 1.0 - 0.05 ** (1.0 / len(null_modelled))
    expected_fp_upper = ul_95 * n_modelled

    assert n_sim == 1000
    assert len(null_modelled) == 996, f"Expected 996 modelled nulls, got {len(null_modelled)}"
    assert null_candidates == 0, f"Expected 0/996 null candidates, got {null_candidates}"
    assert null_vetoed == 2
    assert abs(ul_95 - 0.0030032445) < 1e-6

    # 4. Vetoed triggers: 3 sharp-eclipse Applegate-vetoed + 3 spot/cycle-slip killed
    by_name = {r["name"]: r for r in rows}
    applegate_vetoed = triggers["sharp_eclipse_applegate_vetoed"]
    spot_slip_vetoed = triggers["spot_and_cycle_slip_vetoed"]
    assert len(applegate_vetoed) == 3
    assert len(spot_slip_vetoed) == 3

    for sys_obj in applegate_vetoed:
        row = by_name[sys_obj["catalog_name"]]
        assert row["verdict"] == "VETOED"
        flags = set(row["flags"].split(";"))
        assert "APPLEGATE_NOT_EXCLUDED" in flags
        assert "SMOOTH_LIGHTCURVE_SPOT_DEGENERATE" not in flags
        assert "CYCLE_COUNT_AMBIGUOUS" not in flags
        nsig = abs(float(row["pdot"]) / float(row["sig_pdot"]))
        assert math.isclose(nsig, sys_obj["quadratic"]["nsig"], rel_tol=1e-4)

    j306 = applegate_vetoed[0]
    assert j306["catalog_name"] == "J306.2869+42.7907"
    assert abs(j306["quadratic"]["nsig"] - 16.686) < 0.05
    assert abs(j306["quadratic"]["dbic_quad"] - 32.579) < 0.05

    for sys_obj in spot_slip_vetoed:
        row = by_name[sys_obj["catalog_name"]]
        assert row["verdict"] == "VETOED"
        flags = set(row["flags"].split(";"))
        assert flags & {"SMOOTH_LIGHTCURVE_SPOT_DEGENERATE", "CYCLE_COUNT_AMBIGUOUS"}

    # 5. Benchmark Pdot 3-sigma upper limits (NULL_LINEAR systems)
    benchmarks = triggers["benchmark_null_limits"]
    assert len(benchmarks) == 4
    bench_limits = {}
    for sys_obj in benchmarks:
        row = by_name[sys_obj["catalog_name"]]
        assert row["verdict"] == "NULL_LINEAR"
        pdot = float(row["pdot"])
        sig_pdot = float(row["sig_pdot"])
        lim3 = 3.0 * sig_pdot
        assert math.isclose(lim3, sys_obj["quadratic"]["pdot_3sig_limit"], rel_tol=1e-5)
        bench_limits[sys_obj["name"]] = (pdot, sig_pdot, lim3)

    assert abs(bench_limits["AA Dor"][2] - 1.204e-12) < 1e-14
    assert abs(bench_limits["Gaia14aae"][2] - 5.853e-12) < 1e-14
    assert abs(bench_limits["HD 265435"][2] - 9.519e-12) < 1e-14
    assert abs(bench_limits["ZTF J2130+4420"][2] - 1.160e-11) < 1e-13

    med_timing_modelled = statistics.median(
        float(r["median_sig_s"]) for r in modelled if r["median_sig_s"]
    )

    print("=== TESS 8-Year Compact-Binary ETV / Pdot Survey Verification ===")
    print(f"Observed compact EBs        : {n_observed} ({star_sectors_obs} star-sectors; {star_sectors_timed} timed)")
    print(f"Timing OK / Modelled O-C    : {timing_counts['OK']} / {n_modelled} (median sigma_t = {med_timing_modelled:.2f} s)")
    print(f"Verdicts                    : {n_candidates} CANDIDATE, {n_vetoed} VETOED, {n_null_linear} NULL_LINEAR, {n_insuff} INSUFFICIENT_EPOCHS, {n_no_timing} NO_TIMING")
    print(f"Barycentric FFI cubes       : {timing['cubes_barycentric_verified_lt_2s']}/{timing['cubes_indexed']} S1-S110 cubes < 2 s after (BTC_PIX1, BTC_PIX2)")
    print(f"Synthetic linear null tests : {null_candidates}/{len(null_modelled)} false candidates (95% UL = {ul_95:.4%}/star; <= {expected_fp_upper:.2f} in 215 stars; {null_vetoed} cycle-slip vetoed)")
    print("\nGenuine sharp-eclipse Applegate-vetoed ETV systems (3):")
    for s in applegate_vetoed:
        q = s["quadratic"]
        ap = s["applegate"]
        print(
            f"  - {s['name']:<30} ({s['kind']:<6}) P={s['period_d']:.7f} d  "
            f"Pdot={q['pdot']:+.3e} +/- {q['sig_pdot']:.2e} ({q['nsig']:.1f} sigma, dBIC={q['dbic_quad']:.1f}, "
            f"pix={s['pixel_offset_arcsec']:.2f}\", Applegate dE/E_thin={ap['dE_thin']:.2f})"
        )
    print("\nSpot / cycle-slip vetoed triggers (3):")
    for s in spot_slip_vetoed:
        q = s["quadratic"]
        print(f"  - {s['name']:<30} ({s['kind']:<6}) Pdot={q['pdot']:+.2e}  flags={';'.join(s['flags'])}")
    print("\nBenchmark NULL_LINEAR Pdot 3-sigma limits (4):")
    for name, (pdot, sp, lim3) in bench_limits.items():
        print(f"  - {name:<16} Pdot = {pdot:+.3e} +/- {sp:.2e}  (3-sigma limit: {lim3:.2e} s/s)")
    print("\nALL CHECKS PASSED.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
