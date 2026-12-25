#!/usr/bin/env python3
"""Offline verification of the 30-cluster HST HUGS UV-excess companion survey tables."""
from __future__ import annotations

import csv
import json
import pathlib

HERE = pathlib.Path(__file__).resolve().parent


def main() -> None:
    s = json.loads((HERE / "summary.json").read_text(encoding="utf-8"))
    agg = s["aggregate_30_clusters"]

    clusters = list(csv.DictReader((HERE / "cluster_veto_summary.csv").open(encoding="utf-8")))
    assert len(clusters) == agg["n_clusters"] == 30

    for col in (
        "n_total_stars",
        "n_valid_5band_both",
        "n_pmem_ge_90",
        "n_on_opt_ms_both",
        "n_raw_naive_single_pop_m1",
        "n_after_mpop_veto_m1",
        "n_after_dual_method_mpop",
        "n_after_quality_and_meth_agree",
        "n_final_after_blend_veto",
    ):
        tot = sum(int(r[col]) for r in clusters)
        assert tot == agg[col], f"Sum mismatch on {col}: {tot} != {agg[col]}"

    null_sum = round(sum(float(r["expected_blends_null"]) for r in clusters), 2)
    assert abs(null_sum - agg["sum_expected_blends_null"]) < 0.01
    assert abs(null_sum - 3.84) < 0.01

    mpop_attr = 1.0 - agg["n_after_mpop_veto_m1"] / agg["n_raw_naive_single_pop_m1"]
    dual_attr = 1.0 - agg["n_after_dual_method_mpop"] / agg["n_after_mpop_veto_m1"]
    qual_attr = 1.0 - agg["n_final_after_blend_veto"] / agg["n_after_dual_method_mpop"]
    tot_attr = 1.0 - agg["n_final_after_blend_veto"] / agg["n_raw_naive_single_pop_m1"]
    assert abs(mpop_attr - 0.5253) < 0.0005
    assert abs(dual_attr - 0.8186) < 0.0005
    assert abs(qual_attr - 0.9541) < 0.0005
    assert abs(tot_attr - 0.9961) < 0.0005

    cands = list(csv.DictReader((HERE / "candidates_ranked.csv").open(encoding="utf-8")))
    assert len(cands) == agg["n_final_after_blend_veto"] == 5
    xray_quiet = [c for c in cands if c["classification"] == "NEW_XRAY_QUIET_CANDIDATE"]
    xray_adj = [c for c in cands if c["classification"] == "KNOWN_XRAY_NEARBY"]
    assert len(xray_quiet) == 4
    assert len(xray_adj) == 1

    by_id = {f"{c['cluster'].upper()} {c['id']}": c for c in cands}
    assert abs(float(by_id["NGC0104 R0140243"]["d275_m1"]) - 4.037) < 0.01
    assert abs(float(by_id["NGC0104 R0140243"]["z275_m1"]) - 26.6) < 0.1
    assert abs(float(by_id["NGC6121 R0000466"]["gaia_dr3_ruwe"]) - 1.955) < 0.005
    assert by_id["NGC6121 R0000466"]["gaia_dr3_id"] == "6045465089612714112"

    ci = list(csv.DictReader((HERE / "controls_and_injections.csv").open(encoding="utf-8")))
    ctrls = [r for r in ci if r["kind"] == "47tuc_active_control"]
    assert len(ctrls) == 3
    assert all(float(r["sep_registered_arcsec"]) < 0.10 for r in ctrls)

    print(
        f"OK: 30 HUGS clusters ({agg['n_total_stars']:,} stars -> {agg['n_on_opt_ms_both']:,} MS) | "
        f"Veto funnel: {agg['n_raw_naive_single_pop_m1']} -> {agg['n_after_mpop_veto_m1']} -> "
        f"{agg['n_after_dual_method_mpop']} -> {agg['n_final_after_blend_veto']} ({100*tot_attr:.2f}% attrition)"
    )
    print(f"OK: {len(xray_quiet)} X-ray-quiet + {len(xray_adj)} Chandra-adjacent = 5 observed vs {null_sum:.2f} expected chance blends")
    print("OK: 3/3 47 Tuc active controls recovered within <0.10 arcsec; NGC6121 R0000466 Gaia RUWE=1.955 verified")


if __name__ == "__main__":
    main()
