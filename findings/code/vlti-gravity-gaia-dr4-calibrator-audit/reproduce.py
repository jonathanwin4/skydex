#!/usr/bin/env python3
"""Pure-stdlib verification of the deduplicated 9.16-year ESO VLTI/GRAVITY
x Gaia DR4 calibrator multiplicity audit (377 entries / 361 unique sources).
"""
from __future__ import annotations

import csv
import json
from collections import Counter
from pathlib import Path

HERE = Path(__file__).resolve().parent


def main() -> None:
    census = list(csv.DictReader((HERE / "gravity_calibrators_census_1905.csv").open(encoding="utf-8")))
    flagged = list(csv.DictReader((HERE / "contaminated_calibrators_377.csv").open(encoding="utf-8")))
    oif = list(csv.DictReader((HERE / "oifits_screening_43.csv").open(encoding="utf-8")))
    summary = json.loads((HERE / "summary.json").read_text(encoding="utf-8"))

    # 1. Census totals & unique Gaia DR4 source deduplication
    assert len(census) == 1905
    assert sum(int(r["n_std_files"]) for r in census) == 5679
    matched = [r for r in census if int(r["gaia_matched"]) == 1]
    assert len(matched) == 1863
    uniq_matched = {r["gaia_dr4_source_id"] for r in matched}
    assert len(uniq_matched) == 1805
    assert abs(summary["archive_census"]["std_span_yr"] - 9.16) < 0.02

    # 2. Deduplicated 377 entries / 361 unique sources (70 Vir removed, AF Lep annotated)
    assert len(flagged) == 377
    assert all(r["gaia_dr4_source_id"] != "3740176925743994752" for r in flagged), "70 Vir must be excluded"
    af_lep = [r for r in flagged if r["hd"] == "HD 35850"]
    assert len(af_lep) == 1 and "AF Lep" in af_lep[0]["note"]

    uniq_flagged = {r["gaia_dr4_source_id"] for r in flagged}
    unlisted_entries = [r for r in flagged if int(r["in_badcal"]) == 0]
    uniq_unlisted = {r["gaia_dr4_source_id"] for r in unlisted_entries}
    assert len(uniq_flagged) == 361
    assert len(unlisted_entries) == 367
    assert len(uniq_unlisted) == 351

    # Evidence class breakdown (47 alternative/poorly-constrained/scan-angle orbit entries)
    cls_entries = Counter(r["evidence_class"] for r in flagged)
    assert cls_entries == {"orbit": 155, "orbit_alternative": 47, "acceleration": 129, "resolved": 46}

    # Linked science pairings vs distinct science files
    hd = summary["high_confidence_deduplicated"]
    assert sum(int(r["n_linked_sci_files"]) for r in flagged) == hd["calibrator_sci_links_sum"] == 3898
    assert hd["distinct_sci_files_linked"] == 2990
    assert hd["distinct_sci_files_unlisted"] == 2881
    assert hd["distinct_sci_files_only_flagged_cals"] == 953

    # RUWE state by source & entry
    by_src = {}
    for r in flagged:
        by_src.setdefault(r["gaia_dr4_source_id"], r)
    ruwe_src = Counter("null" if not r["ruwe"] else ("high" if float(r["ruwe"]) > 1.4 else "low") for r in by_src.values())
    assert ruwe_src == {"null": 277, "low": 51, "high": 33}

    # 3. BadCal positive controls vs base rate
    bc = summary["badcal_positive_controls"]
    assert bc["high_listed"] == [10, 20] and bc["high_other"] == [367, 1843]
    assert bc["any_listed"] == [17, 20] and bc["any_other"] == [1150, 1843]
    base_any_rate = (17 + 1150) / 1863.0
    assert abs(base_any_rate - 0.6264) < 0.001

    # 4. OIFITS2 verification including BH3 4th-epoch caveat and HR 6819 4.28 deg
    oi_counts = Counter(r["oi_class"] for r in oif)
    assert len(oif) == 43 and oi_counts == {"BINARY_OR_ASYM_DETECTED": 22, "MARGINAL_ASYM": 12, "POINT_SOURCE_CLEAN": 9}
    bh3_rows = [r for r in oif if r["target"] == "LS_II_+14___13"]
    assert len(bh3_rows) == 4
    bh3_asym = [r for r in bh3_rows if r["oi_class"] == "BINARY_OR_ASYM_DETECTED"]
    assert len(bh3_asym) == 1 and abs(float(bh3_asym[0]["cp_p95_deg"]) - 171.47) < 0.05
    hr6819_min = min(float(r["cp_p95_deg"]) for r in oif if r["target"] == "HR_6819")
    assert abs(hr6819_min - 4.28) < 0.05

    print("PASS: All deduplicated 9.16-yr ESO VLTI/GRAVITY x Gaia DR4 audit assertions verified.")
    print(f"  Census: {len(census):,} entries -> {len(matched):,} matched ({len(uniq_matched):,} unique Gaia DR4 IDs), span = {summary['archive_census']['std_span_yr']:.2f} yr")
    print(f"  Tabulated: {len(flagged)} entries / {len(uniq_flagged)} unique sources ({len(unlisted_entries)} entries / {len(uniq_unlisted)} unique unlisted; 70 Vir excluded, AF Lep noted)")
    print(f"  Orbits: {cls_entries['orbit']} confirmed + {cls_entries['orbit_alternative']} alt/poor/scan-angle | {cls_entries['acceleration']} accel | {cls_entries['resolved']} resolved")
    print(f"  Science files: {hd['calibrator_sci_links_sum']:,} links -> {hd['distinct_sci_files_linked']:,} distinct SCI ({hd['distinct_sci_files_unlisted']:,} unlisted; {hd['distinct_sci_files_only_flagged_cals']:,} only-flagged)")
    print(f"  BadCal controls: 10/20 high-tier (vs 19.9% other, p={bc['high_fisher_p']:.4f}) | 17/20 any-tier (vs {100*base_any_rate:.1f}% base, Fisher p={bc['any_fisher_p']:.4f})")
    print(f"  OIFITS2 (N=43): 22 asym, 12 marginal (HR 6819 min {hr6819_min:.2f} deg), 9 clean; BH3 4th epoch = {float(bh3_asym[0]['cp_p95_deg']):.2f} deg (BINARY_OR_ASYM_DETECTED)")


if __name__ == "__main__":
    main()
