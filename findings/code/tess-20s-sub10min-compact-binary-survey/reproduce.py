#!/usr/bin/env python3
"""Offline verification of TESS 20-second sub-10-minute compact-binary survey tables."""
from __future__ import annotations

import csv
import json
import math
from pathlib import Path

HERE = Path(__file__).resolve().parent


def load_csv(name: str) -> list[dict[str, str]]:
    with (HERE / name).open(encoding="utf-8", newline="") as fh:
        return list(csv.DictReader(fh))


def main() -> int:
    summary = json.loads((HERE / "summary.json").read_text(encoding="utf-8"))
    tier1 = load_csv("tier1_discoveries.csv")
    controls = load_csv("controls_and_nulls.csv")
    ledger = load_csv("published_and_killed.csv")

    cov = summary["coverage"]
    cls_sum = sum(cov["primary_class_counts"].values())
    assert cls_sum == cov["selected_compact_tics"] == 22390, f"Class sum mismatch: {cls_sum}"
    assert cov["swept_stars"] == 22389
    assert cov["swept_lcs"] == 51274

    pil = summary["pilot_validation"]
    rec_controls = [r for r in controls if r["status"] == "RECOVERED"]
    below_controls = [r for r in controls if r["status"] == "BELOW_LIMIT"]
    assert len(controls) == pil["real_controls_total"] == 19
    assert len(rec_controls) == pil["real_controls_recovered"] == 15
    assert len(below_controls) == pil["real_controls_below_flux_or_quiescent"] == 4
    assert pil["synthetic_injections_recovered"] == 19 and pil["synthetic_injections_total"] == 20
    assert pil["time_shuffled_fp_sub15m"] == 0 and pil["time_shuffled_fp_15_30m"] == 0

    fun = summary["vetting_funnel"]
    assert fun["raw_triggers_sub15m"] + fun["raw_triggers_15_30m"] == fun["raw_triggers_total"] == 599
    assert sum(fun["stage1_removed_breakdown"].values()) == fun["stage1_removed_total"] == 228
    assert fun["raw_triggers_total"] - fun["stage1_removed_total"] == fun["stage1_passed"] == 371
    assert fun["stage2_uncataloged"] + fun["stage2_known_cataloged"] + fun["stage2_controls"] == 371
    assert fun["stage3a_tpf_clean"] + fun["stage3a_killed_total"] == fun["stage2_uncataloged"] == 97

    unpub = [r for r in tier1 if r["novelty_status"] == "UNPUBLISHED_TIER1"]
    credited = [r for r in tier1 if r["novelty_status"] == "PRIOR_SKYDEX_CREDITED"]
    assert len(unpub) == fun["tier1_flagship_unpublished"] == 11
    assert len(credited) == fun["stage3b_prior_skydex_credited"] == 1
    assert credited[0]["name"] == "LSPM J2310+2652"
    for r in tier1:
        assert float(r["tpf_offset_px"]) < 0.70, f"Unexpected TPF offset for {r['name']}"
        assert float(r["r_coh"]) >= 0.89, f"Unexpected coherence for {r['name']}"

    pub_rows = [r for r in ledger if r["category"].startswith("PUBLISHED_2020_2026")]
    kill_rows = [r for r in ledger if r["category"] == "STAGE3A_TPF_KILL"]
    assert len(pub_rows) == fun["stage3b_published_missing_from_vsx"] == 24
    assert len(kill_rows) == fun["stage3a_killed_total"] == 27

    lim = summary["completeness_and_limits"]
    n_wd_sdb = cov["primary_class_counts"]["WD"] + cov["primary_class_counts"]["HOT_SDB"]
    assert n_wd_sdb == lim["n_swept_wd_plus_sdb"] == 20841
    n95 = -math.log(0.05)
    ul_all = n95 / n_wd_sdb
    ul_wd = n95 / lim["n_swept_wd_only"]
    ul_2p5 = n95 / (n_wd_sdb * lim["sample_weighted_completeness_ge2p5pct"])
    assert math.isclose(ul_all, lim["upper_limit_95cl_ge5pct_all_compact"], rel_tol=1e-4)
    assert math.isclose(ul_wd, lim["upper_limit_95cl_ge5pct_wd_only"], rel_tol=1e-4)
    assert math.isclose(ul_2p5, lim["upper_limit_95cl_ge2p5pct_all_compact"], rel_tol=1e-4)

    print("TESS 20-second sub-10-minute compact-binary survey verification PASSED:")
    print(f"  Swept: {cov['swept_stars']:,}/{cov['selected_compact_tics']:,} compact stars ({cov['swept_lcs']:,} LCs, S{cov['sector_min']}-S{cov['sector_max']})")
    print(f"  Controls: {len(rec_controls)}/{pil['real_controls_detectable']} detectable real, {pil['synthetic_injections_recovered']}/{pil['synthetic_injections_total']} synth, 0/{pil['time_shuffled_nulls_total']} null FP")
    print(f"  Survivors: {len(unpub)} unpublished Tier-1 + {len(credited)} credited prior Skydex recovery ({credited[0]['name']})")
    print(f"  Audit ledger: {len(pub_rows)} unindexed 2020-2026 published + {len(kill_rows)} Stage-3A TPF/coherence kills")
    print(f"  95% CL upper limits (P<=10m): <{ul_all:.2e} (>=5%, WDs+sdBs), <{ul_wd:.2e} (>=5%, WDs), <{ul_2p5:.2e} (>=2.5%, WDs+sdBs)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
