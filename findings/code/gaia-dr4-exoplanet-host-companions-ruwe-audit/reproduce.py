#!/usr/bin/env python3
"""Offline pure-stdlib verification of the Gaia DR4 exoplanet-host companion
census, Roman WFI F146 empirical calibration, sub-arcsecond RUWE audit, and
transiting-planet radius dilution catalog.

Run from the repository root:
    python3 findings/code/gaia-dr4-exoplanet-host-companions-ruwe-audit/reproduce.py
"""
from __future__ import annotations

import csv
import json
import math
from pathlib import Path

HERE = Path(__file__).resolve().parent


def main() -> None:
    summary = json.loads((HERE / "summary.json").read_text(encoding="utf-8"))
    dil_rows = list(csv.DictReader((HERE / "diluted_transiting_planets.csv").open(encoding="utf-8")))
    host_rows = list(csv.DictReader((HERE / "dr4_flagged_exoplanet_hosts.csv").open(encoding="utf-8")))

    # --- Stage 1: Roman WFI F146 ground-truth calibration ---
    s1 = summary["stage1_roman_calibration"]
    bm = s1["benchmark_0p5_1p5_dmag3"]
    assert bm["n"] == 70
    dr4_res_pct = 100.0 * bm["rec_either_res"] / bm["n"]
    dr3_res_pct = 100.0 * bm["rec_dr3_known"] / bm["n"]
    dr4_any_pct = 100.0 * bm["rec_any_dr4"] / bm["n"]
    assert bm["rec_either_res"] == 57 and bm["rec_dr3_known"] == 44 and bm["rec_any_dr4"] == 65

    emp = s1["empirical_indicator_calibration"]
    assert emp["RUWE>1.4"]["sub1_pos_n"] == 118 and emp["RUWE>1.4"]["iso_ctrl_n"] == 398
    assert emp["RUWE>1.4"]["sub1_pos_hit"] == 12 and emp["RUWE>1.4"]["iso_ctrl_hit"] == 34
    assert emp["GaiaSourceEnv"]["sub1_pos_hit"] == 40 and emp["GaiaSourceEnv"]["iso_ctrl_hit"] == 19
    assert emp["Any_NSS"]["sub1_pos_hit"] == 37 and emp["Any_NSS"]["iso_ctrl_hit"] == 48
    assert emp["IPD_mp>=2_or_ha>0.1"]["sub1_pos_hit"] == 56 and emp["IPD_mp>=2_or_ha>0.1"]["iso_ctrl_hit"] == 78

    print("=== Stage 1: Roman WFI F146 Empirical Calibration ===")
    print(f"Hosts matched in DR4: {s1['n_matched_dr4']} / {s1['n_pos_hosts'] + s1['n_iso_controls']} "
          f"({s1['n_pos_hosts']} Roman-companion hosts + {s1['n_iso_controls']} isolated controls)")
    print(f"Benchmark (0.5\"-1.5\", dF146 < 3.0, N={bm['n']}):")
    print(f"  DR4 resolved: {bm['rec_either_res']}/{bm['n']} ({dr4_res_pct:.1f}%) "
          f"vs DR3 {bm['rec_dr3_known']}/{bm['n']} ({dr3_res_pct:.1f}%)")
    print(f"  DR4 any indicator: {bm['rec_any_dr4']}/{bm['n']} ({dr4_any_pct:.1f}%)")
    print(f"  GaiaSourceEnvironment sep residual vs Roman: "
          f"{s1['astrometry_env_med_dsep_arcsec']:+.4f}\" +/- {s1['astrometry_env_mad_dsep_arcsec']:.4f}\" (median/MAD)")
    print("Sub-1\" indicator power (Roman <1.0\" N=118 vs Isolated Roman controls N=398):")
    for key in ["GaiaSourceEnv", "Any_NSS", "IPD_mp>=2_or_ha>0.1", "Any_DR4_unres", "RUWE>1.25", "RUWE>1.4"]:
        e = emp[key]
        print(f"  {key:20s}: TPR={e['tpr_sub1']*100:5.1f}% ({e['sub1_pos_hit']:2d}/{e['sub1_pos_n']}) "
              f"vs FPR={e['fpr_iso']*100:5.2f}% ({e['iso_ctrl_hit']:3d}/{e['iso_ctrl_n']}) -> LR={e['likelihood_ratio']:.2f}x")

    # --- Stage 2: All-sky exoplanet-host census ---
    s2 = summary["stage2_all_exoplanets"]
    c_conf = s2["conf_summary_counts"]
    c_koi = s2["koi_summary_counts"]
    c_toi = s2["toi_summary_counts"]
    total_hosts = c_conf["matched_dr4"] + c_koi["matched"] + c_toi["matched"]
    assert total_hosts == 13671
    assert len(host_rows) == c_conf["flag_any_indicator"] == 2698
    assert c_conf["flag_new_dr4_res_not_in_dr3"] == 528
    assert c_conf["flag_new_dr4_res_in_snum1"] == 458

    # Independently recompute dilution statistics from CSV
    assert len(dil_rows) == 950
    for r in dil_rows:
        x_prim = float(r["x_prim_lt4"])
        rp_pub = float(r["pl_rade_pub"])
        rp_prim = float(r["rp_if_prim"])
        assert abs(rp_prim - rp_pub * x_prim) <= max(0.015, 0.002 * rp_prim), f"Radius mismatch on {r['pl_name']}"

    n_ge5 = sum(1 for r in dil_rows if float(r["pct_inflate_prim"]) >= 5.0)
    n_ge10 = sum(1 for r in dil_rows if float(r["pct_inflate_prim"]) >= 10.0)
    novel_all = [r for r in dil_rows if r["novel_dr4_snum1"] == "True"]
    novel_ge5_all = [r for r in novel_all if float(r["pct_inflate_prim"]) >= 5.0]
    novel_52 = [r for r in novel_ge5_all if 0.0 <= float(r["comp_dmag_g"]) <= 2.5]
    novel_52_ge10 = [r for r in novel_52 if float(r["pct_inflate_prim"]) >= 10.0]
    novel_52_hosts = sorted(set(r["hostname"] for r in novel_52))
    novel_52_lt15 = sum(1 for r in novel_52 if float(r["comp_sep_arcsec"]) <= 1.5)
    novel_52_cpm = sum(1 for r in novel_52 if r["comp_cpm"] == "BOUND_CPM")
    novel_52_reg = sum(1 for r in novel_52 if r["regime_pub"] != r["regime_if_prim"])
    novel_all_reg = sum(1 for r in novel_all if r["regime_pub"] != r["regime_if_prim"])
    novel_eb_ge16 = sum(1 for r in novel_all if float(r["rp_if_comp_ms"]) >= 16.0)
    novel_eb_cross = sum(
        1 for r in novel_all
        if float(r["pl_rade_pub"]) < 16.0 and float(r["rp_if_comp_ms"]) >= 16.0
    )
    novel_out_g13 = sum(
        1 for r in novel_ge5_all if r["outside_g13_250mas"] == "True"
    )

    assert n_ge5 == 187 and n_ge10 == 133
    assert len(novel_all) == 220 and len(novel_ge5_all) == 54
    assert len(novel_52) == 52 and len(novel_52_hosts) == 45
    assert len(novel_52_ge10) == 45
    assert novel_52_lt15 == 52 and novel_52_cpm == 46
    assert novel_52_reg == 12 and novel_all_reg == 13
    assert novel_eb_ge16 == 80 and novel_eb_cross == 70
    assert novel_out_g13 == 50

    # Verify provenance partition of the 52 clean novel diluted planets
    prov = summary["provenance_audit_52_clean_novel"]
    furlan_h = set(prov["furlan2017_table8_matched_hosts"])
    wds_h = set(prov["wds_only_matched_hosts"])
    uncat_h = set(prov["strictly_uncatalogued_hosts"])
    assert not (furlan_h & wds_h) and not (furlan_h & uncat_h) and not (wds_h & uncat_h)
    assert (furlan_h | wds_h | uncat_h) == set(novel_52_hosts)

    n_furlan_p = sum(1 for r in novel_52 if r["hostname"] in furlan_h)
    n_wds_p = sum(1 for r in novel_52 if r["hostname"] in wds_h)
    n_uncat_p = sum(1 for r in novel_52 if r["hostname"] in uncat_h)
    n_uncat_cpm = sum(1 for r in novel_52 if r["hostname"] in uncat_h and r["comp_cpm"] == "BOUND_CPM")
    assert n_furlan_p == 35 and n_wds_p == 6 and n_uncat_p == 11 and n_uncat_cpm == 11

    print("\n=== Stage 2: All-Sky Exoplanet-Host Census ===")
    print(f"Matched unique hosts: {total_hosts:,} "
          f"(Confirmed={c_conf['matched_dr4']:,}, KOI={c_koi['matched']:,}, TOI={c_toi['matched']:,})")
    print(f"Confirmed hosts with new DR4 <4\" companions absent from DR3: "
          f"{c_conf['flag_new_dr4_res_not_in_dr3']} ({c_conf['flag_new_dr4_res_in_snum1']} with sy_snum=1)")
    print(f"Shifted +30\" RA null (N=500): "
          f"{s2['shifted_null_30as']['any_source_lt1p5']}/500 ({s2['shifted_null_30as']['frac_lt1p5']*100:.1f}%) <1.5\", "
          f"{s2['shifted_null_30as']['any_source_lt4']}/500 ({s2['shifted_null_30as']['frac_lt4']*100:.1f}%) <4.0\"")
    print(f"Diluted confirmed transiting planets (<4\"): {len(dil_rows)} "
          f"(>=5%: {n_ge5}; >=10%: {n_ge10})")
    print(f"Clean novel DR4-resolved (sy_snum=1, not in DR3, 0<=dG<=2.5, >=5%): "
          f"{len(novel_52)} planets across {len(novel_52_hosts)} hosts "
          f"(>=10%: {len(novel_52_ge10)}; sep<=1.5\": {novel_52_lt15}/52; BOUND_CPM: {novel_52_cpm}/52 = {100*novel_52_cpm/52:.1f}%)")
    print(f"  External AO/WDS provenance partition of the 52 planets (45 hosts):")
    print(f"    Matched in Furlan+2017 Table 8 (yet sy_snum=1, not in DR3): {n_furlan_p} planets ({len(furlan_h)} hosts)")
    print(f"    Matched in WDS only (yet sy_snum=1, not in DR3):            {n_wds_p} planets ({len(wds_h)} hosts)")
    print(f"    Absent from DR3, NEA sy_snum, Furlan+2017, WDS & Skydex:    {n_uncat_p} planets ({len(uncat_h)} hosts; {n_uncat_cpm}/{n_uncat_p} BOUND_CPM)")
    print(f"  Regime shifts on primary: {novel_52_reg} (among 52 clean; {novel_all_reg} among all 54 incl. 2 dG<0 hosts)")
    print(f"  Companion-orbit BD/EB (>=16 R_earth): {novel_eb_ge16} total ({novel_eb_cross} crossing from <16 R_earth)")
    print("\nALL ASSERTIONS PASSED.")


if __name__ == "__main__":
    main()
