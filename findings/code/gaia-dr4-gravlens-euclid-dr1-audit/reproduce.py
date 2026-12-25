#!/usr/bin/env python3
"""Reproducible verification script for the Euclid DR1 0.16-arcsec audit of Gaia DR4 GravLens.

Verifies every published count, contamination rate, binomial 95% Wilson confidence interval,
and visual-audit tally directly from summary.json and vetted_48_systems.csv using the Python
standard library only.
"""
from __future__ import annotations

import csv
import json
import math
from collections import Counter
from pathlib import Path

HERE = Path(__file__).resolve().parent
CONTAM_CLASSES = (
    "SINGLE_OR_ARTIFACT",
    "TIGHT_BLENDED_EXTENDED",
    "STAR_GALAXY_PROJECTION",
    "GALACTIC_BINARY_STAR",
    "GALAXY_MERGER_OR_HII",
)
CAND_CLASSES = (
    "SILVER_QSO_PAIR_OR_LENS",
    "GOLD_LENSED_QSO_CAND",
)


def wilson_95(k: int, n: int) -> tuple[float, float]:
    """95% Wilson score interval (z = 1.959964) as percentages."""
    z = 1.959963984540054
    p = k / n
    denom = 1.0 + z * z / n
    center = (p + z * z / (2.0 * n)) / denom
    half = (z / denom) * math.sqrt(p * (1.0 - p) / n + z * z / (4.0 * n * n))
    return 100.0 * (center - half), 100.0 * (center + half)


def verify_distribution(label: str, counts: dict[str, int], expected_total: int) -> dict[str, float]:
    total = sum(counts.values())
    assert total == expected_total, f"{label}: total {total} != {expected_total}"
    contam = sum(counts.get(k, 0) for k in CONTAM_CLASSES)
    cands = sum(counts.get(k, 0) for k in CAND_CLASSES)
    assert contam + cands == total, f"{label}: class partition mismatch"
    lo, hi = wilson_95(contam, total)
    print(f"\n[{label}] N = {total:,}")
    for cls in CONTAM_CLASSES + CAND_CLASSES:
        n_cls = counts.get(cls, 0)
        print(f"  {cls:<26s}: {n_cls:6,d} ({100.0 * n_cls / total:5.1f}%)")
    print(f"  {'NON_LENS_CONTAMINANTS':<26s}: {contam:6,d} ({100.0 * contam / total:5.2f}%, 95% CI [{lo:.2f}%, {hi:.2f}%])")
    print(f"  {'GOLD_PLUS_SILVER':<26s}: {cands:6,d} ({100.0 * cands / total:5.2f}%)")
    return {
        "total": total,
        "contam": contam,
        "contam_pct": 100.0 * contam / total,
        "cand_pct": 100.0 * cands / total,
    }


def main() -> int:
    summary = json.loads((HERE / "summary.json").read_text(encoding="utf-8"))
    with (HERE / "vetted_48_systems.csv").open(newline="", encoding="utf-8") as fh:
        rows = list(csv.DictReader(fh))

    stream = summary["gaia_dr4_gravlens_stream"]
    mb = stream["multi_component_breakdown_in_moc"]
    assert sum(mb.values()) == stream["multi_component_systems_in_moc"] == 52259
    assert stream["single_component_systems_in_moc"] + stream["multi_component_systems_in_moc"] == stream["systems_in_moc"] == 249858

    audit = summary["euclid_crossmatch_audit"]
    all_stats = verify_distribution("All Multi-Component Systems", audit["class_counts_all_multi"], 50745)
    hs_stats = verify_distribution("High-Confidence HESIOD >= 0.70", audit["class_counts_hesiod_ge_070"], 715)

    assert round(all_stats["contam_pct"], 1) == 92.6
    assert round(hs_stats["contam_pct"], 1) == 85.9
    assert round(all_stats["cand_pct"], 1) == 7.4
    assert round(hs_stats["cand_pct"], 1) == 14.1

    assert len(rows) == 48, f"Expected 48 visually audited cutouts, found {len(rows)}"
    verdicts = Counter(r["visual_verdict"] for r in rows)
    print("\n[Visual Audit Breakdown (N = 48)]")
    for k, v in sorted(verdicts.items()):
        print(f"  {k:<32s}: {v:2d}")

    unlisted = [r for r in rows if r["visual_verdict"] in ("CANDIDATE_LENSED_QSO_UNLISTED", "CANDIDATE_LENSED_QSO_UNLISTED_GOLD")]
    known_rec = [r for r in rows if r["visual_verdict"] == "KNOWN_LENS_BLIND_RECOVERY"]
    eclipse_ctrl = [r for r in rows if r["visual_verdict"] == "CONFIRMED_ECLIPSE_CONTROL"]
    rej_wide = [r for r in rows if r["visual_verdict"] == "REJECTED_WIDE_STAR_PROJECTION"]
    rej_streak = [r for r in rows if r["visual_verdict"] == "REJECTED_STREAK_ARTIFACT"]

    assert len(eclipse_ctrl) == 8
    assert len(known_rec) == 6  # 5 unique systems (WGD J0405-3308 has 2 Gaia GravLens entries)
    assert len(unlisted) == 6
    assert len(rej_wide) == 19
    assert len(rej_streak) == 1
    assert verdicts["CONFIRMED_CONTAMINANT_BINARY"] == 4
    assert verdicts["CONFIRMED_CONTAMINANT_MERGER"] == 4

    # Verify calibration caveats: 0/8 ECLIPSE controls in GOLD/SILVER (7/8 at 1.17"-6.31"),
    # 6/6 known DES/Lemon rows in SILVER, 18/20 GOLD_NEW rejected, and 1,671,210 MOC outlier rows
    assert stream["outlier_rows_in_moc"] == 1671210
    assert audit["n_eclipse_overlap_within_5arcsec"] == 27
    ecl_recalled = [r for r in eclipse_ctrl if r["euc_class"] in CAND_CLASSES]
    ecl_resolved = [r for r in eclipse_ctrl if float(r["max_sep_arcsec"]) >= 1.17]
    assert len(ecl_recalled) == 0, f"Unexpected ECLIPSE recall: {ecl_recalled}"
    assert len(ecl_resolved) == 7
    assert all(r["euc_class"] == "SILVER_QSO_PAIR_OR_LENS" for r in known_rec)
    gold_new = [r for r in rows if r["selection_group"] == "GOLD_NEW"]
    gold_new_rej = [r for r in gold_new if r["visual_verdict"].startswith("REJECTED_")]
    assert len(gold_new) == 20 and len(gold_new_rej) == 18
    print(
        f"\n[Calibration Caveats Verified]\n"
        f"  ECLIPSE controls recalled in GOLD/SILVER: {len(ecl_recalled)}/{len(eclipse_ctrl)} "
        f"({len(ecl_resolved)}/8 at sep 1.17\"-6.31\") -> 92.6% / 85.9% are uncalibrated upper limits\n"
        f"  Top GOLD_NEW rejected visually: {len(gold_new_rej)}/{len(gold_new)} | "
        f"DES/Lemon rows in SILVER: {len(known_rec)}/6 | MOC GravLensOutlier rows: {stream['outlier_rows_in_moc']:,}"
    )

    gold_unlisted = [r for r in unlisted if r["visual_verdict"] == "CANDIDATE_LENSED_QSO_UNLISTED_GOLD"]
    assert len(gold_unlisted) == 1
    assert gold_unlisted[0]["name"] == "DR4Gaia020347.313-492702.74"
    assert abs(float(gold_unlisted[0]["euc_deflector_vh"]) - 2.172) < 1e-3

    # Verify DES J0526-3933 is explicitly credited as KNOWN_LENS_BLIND_RECOVERY
    j0526 = [r for r in rows if r["name"] == "DR4Gaia052611.325-393346.45"]
    assert len(j0526) == 1 and j0526[0]["visual_verdict"] == "KNOWN_LENS_BLIND_RECOVERY"

    print("\n[6 Unlisted Visually Vetted Lensed-Quasar Candidates]")
    for r in unlisted:
        print(
            f"  {r['name']}  ({float(r['ra_mean']):9.5f}, {float(r['dec_mean']):+9.5f})  "
            f"N={r['n_comp_table']}  sep={float(r['max_sep_arcsec']):.2f}\"  "
            f"HESIOD={float(r['hesiod_max']):.3f}  {r['visual_verdict']}"
        )

    print("\nALL ASSERTIONS PASSED.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
