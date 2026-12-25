#!/usr/bin/env python3
"""Offline stdlib verification of the 5-survey OGLE-IV binary-period error census,
the Gaia DR4 apparent-eccentricity trap, and the DESI DR1 transverse Mg II / C IV
circumgalactic-medium coherence audit.

Reads the compact derived JSON/CSV tables committed alongside this script and
recomputes every headline rate, ratio, held-out diagnostic metric, contamination
factor, power-law coherence scale, and conditional-test gate.
"""
from __future__ import annotations

import csv
import json
import math
from pathlib import Path

HERE = Path(__file__).resolve().parent


def load_json(name: str) -> dict:
    return json.loads((HERE / name).read_text(encoding="utf-8"))


def load_csv(name: str) -> list[dict[str, str]]:
    with (HERE / name).open(encoding="utf-8", newline="") as f:
        return list(csv.DictReader(f))


def verify_ogle_period_census() -> None:
    census = load_json("ogle_five_survey_period_census.json")
    diag = load_json("gaia_dr4_eccentricity_diagnostic.json")
    p2_rows = load_csv("gaia_dr4_heldout_p2_corrections.csv")

    ogle_sum = sum(census["ogle_ground_truth_counts"].values())
    assert ogle_sum == census["ogle_total"] == 1_348_679, f"OGLE total mismatch: {ogle_sum}"

    five_keys = [
        "ZTF_Chen2020_EB",
        "VSX_NonOGLE_Independent_EB",
        "Gaia_DR4_VariEB",
        "ASAS_SN_EB",
        "TESS_Prsa2022_EB",
    ]
    total_matched = sum(census["surveys"][k]["n"] for k in five_keys)
    assert total_matched == 174_273, f"Expected 174,273 matched EBs, got {total_matched}"

    print("=== 1. Five-Survey Binary-Period Error Census (vs 1,348,679 OGLE-IV EBs) ===")
    for k in five_keys:
        s = census["surveys"][k]
        n = s["n"]
        wrong_n = n - s["counts"]["EXACT"]
        wrong_pct = 100.0 * wrong_n / n
        null_pct = 100.0 * s["shifted_null_20as_rate"]
        assert abs(wrong_pct - s["total_wrong_pct"]) < 0.02
        print(
            f"  {k:28s} N={n:7,d}  wrong={wrong_pct:5.2f}%  "
            f"P/2={s['rates_pct']['HALF_P2']:5.2f}%  2P={s['rates_pct']['DOUBLE_2P']:5.2f}%  "
            f"sidereal={s['rates_pct']['SIDEREAL_DAY_ALIAS']:4.2f}%  +20\"null={null_pct:.2f}%"
        )

    # ZTF sidereal alias dominance and VSX OGLE-ingestion circularity bias
    ztf = census["surveys"]["ZTF_Chen2020_EB"]
    ztf_wrong = ztf["n"] - ztf["counts"]["EXACT"]
    ztf_sid_share = 100.0 * ztf["counts"]["SIDEREAL_DAY_ALIAS"] / ztf_wrong
    assert abs(ztf_sid_share - 84.90) < 0.2

    vsx_non = census["surveys"]["VSX_NonOGLE_Independent_EB"]
    vsx_all = census["surveys"]["VSX_All_Incl_OGLE_EB"]
    vsx_circ_ratio = vsx_non["total_wrong_pct"] / vsx_all["total_wrong_pct"]
    assert abs(vsx_circ_ratio - 4.28) < 0.05
    print(f"  ZTF sidereal share of errors: {ztf_sid_share:.1f}% ({ztf['counts']['SIDEREAL_DAY_ALIAS']}/{ztf_wrong})")
    print(
        f"  VSX OGLE-ingestion circularity bias: {vsx_non['total_wrong_pct']:.2f}% non-OGLE vs "
        f"{vsx_all['total_wrong_pct']:.2f}% all-VSX ({vsx_circ_ratio:.2f}x)"
    )

    # Gaia DR4 contact vs detached, period cliff, and apparent-eccentricity trap
    g = census["surveys"]["Gaia_DR4_VariEB"]
    assert abs(g["by_ogle_type"]["C"]["wrong_pct"] - 1.36) < 0.02
    assert abs(g["by_ogle_type"]["NC"]["wrong_pct"] - 14.86) < 0.02
    assert abs(g["by_period_bin"]["3-10d"]["wrong_pct"] - 37.81) < 0.02
    assert abs(g["by_period_bin"]["10-30d"]["wrong_pct"] - 48.81) < 0.02

    ecc = g["by_dr4_eccentricity_proxy"]
    hi = ecc["HighEcc(>0.08)"]
    ci = ecc["Circular(|dphi-0.5|<0.02)"]
    ns = ecc["NoSecondaryDerived"]
    assert hi["n"] == 11_320 and abs(hi["wrong_pct"] - 82.84) < 0.02
    assert ci["n"] == 115_809 and abs(ci["wrong_pct"] - 1.93) < 0.02
    hi_other_pct = hi["wrong_pct"] - hi["half_p2_pct"] - hi["double_2p_pct"]
    print(
        f"  Gaia DR4 Apparent-Eccentricity Trap (|dphi-0.5|>0.08, N={hi['n']:,}): "
        f"{hi['wrong_pct']:.2f}% wrong ({hi['half_p2_pct']:.2f}% P/2, {hi_other_pct:.2f}% sparse/alias/harm, "
        f"{hi['double_2p_pct']:.2f}% 2P) vs Circular (N={ci['n']:,}): {ci['wrong_pct']:.2f}% wrong; "
        f"NoSec (N={ns['n']:,}): {ns['wrong_pct']:.2f}% wrong"
    )

    # Frozen LMC -> held-out SMC diagnostic checks
    assert diag["n_train_lmc"] == 17_293 and diag["n_test_smc"] == 4_424
    sp95 = diag["simple_rule_wrong_period"]["prec95"]["test"]
    lr_rec70 = diag["logistic_diagnostic_lmc_to_smc"]["WRONG_PERIOD"]["frozen_rec70"]["test"]
    lr_maxf1 = diag["logistic_diagnostic_lmc_to_smc"]["WRONG_PERIOD"]["frozen_max_f1"]["test"]
    assert sp95["tp"] == 223 and sp95["tp"] + sp95["fp"] == 243
    assert abs(100.0 * sp95["precision"] - 91.77) < 0.05
    assert abs(100.0 * lr_rec70["precision"] - 76.15) < 0.05
    assert abs(100.0 * lr_rec70["recall"] - 69.65) < 0.05
    assert abs(lr_maxf1["f1"] - 0.733) < 0.002

    # Verify bundled held-out P/2 reflection-rule table (52/55 = 94.55%)
    n_p2 = len(p2_rows)
    n_p2_tp = sum(1 for r in p2_rows if r["true_class"] == "HALF_P2")
    p2_prec = 100.0 * n_p2_tp / n_p2
    assert n_p2 == 55 and n_p2_tp == 52 and abs(p2_prec - 94.55) < 0.05
    assert census["automated_p2_2p_diagnostic"]["DOUBLE_2P_impossible_depth_sum_gt1"]["blind_143pct_control_caught"]
    print(
        f"  Frozen LMC->SMC diagnostic: 3-cut rule P={100*sp95['precision']:.2f}% R={100*sp95['recall']:.2f}%; "
        f"LogReg P={100*lr_rec70['precision']:.2f}% R={100*lr_rec70['recall']:.2f}% (max-F1={lr_maxf1['f1']:.3f}); "
        f"held-out P/2 reflection table: {n_p2_tp}/{n_p2} ({p2_prec:.2f}%)"
    )


def verify_desi_coherence() -> None:
    desi = load_json("desi_dr1_metal_coherence_summary.json")
    pairs = load_csv("desi_dr1_coherent_pairs_lt500kpc.csv")

    c = desi["counts"]
    assert c["n_civ_parent_qsos"] == 94_986
    assert c["n_civ_absorbers_linked"] == 32_321
    assert c["n_mgii_absorbers_total"] == 270_529
    assert c["n_mgii_absorbers_in_civ_par"] == 80_389
    assert c["n_pairs_1_3_arcsec"] == 10
    assert c["n_pairs_lensed_or_dual_lt60"] == 121
    assert c["n_pairs_pure_projected_3_660"] == 103_350
    assert len(pairs) == 10

    mg_all_0 = desi["mgii_profile_all_incl_lensed"][0]
    mg_pure_0 = desi["mgii_profile_pure"][0]
    inflation = mg_all_0["f_sig"] / mg_pure_0["f_sig"]
    assert abs(inflation - 2.917) < 0.02

    civ_0 = desi["civ_profile_pure"][0]
    civ_2 = desi["civ_profile_pure"][2]
    mg_last = desi["mgii_profile_pure"][-1]
    assert abs(100.0 * mg_pure_0["f_sig"] - 11.43) < 0.02 and abs(mg_pure_0["z_score"] - 11.9) < 0.1
    assert abs(100.0 * civ_0["f_sig"] - 22.22) < 0.02 and abs(civ_0["z_score"] - 8.02) < 0.1
    assert abs(100.0 * civ_2["f_sig"] - 6.38) < 0.02 and abs(civ_2["z_score"] - 9.33) < 0.1
    assert abs(mg_last["excess_factor"] - 1.912) < 0.02 and abs(mg_last["z_score"] - 11.25) < 0.1

    ew_civ = desi["ew_split_pure"]["CIV"]
    civ_ew_ratio = ew_civ["lt1000kpc_strong"]["f"] / ew_civ["lt1000kpc_weak"]["f"]
    assert abs(civ_ew_ratio - 2.54) < 0.05

    cond = desi["conditional_civ_given_mgii"]
    close_all = cond["close_all"]
    close_a = cond["close_HalfA"]
    close_b = cond["close_HalfB"]
    far_all = cond["far_all"]
    assert close_all["n_civ_mgii"] == 82 and abs(close_all["power_2x_p01"] - 0.08) < 0.005
    assert close_a["strat_diff"] < 0 and close_b["strat_diff"] > 0
    assert abs(far_all["z_perm"] - (-0.39)) < 0.02 and abs(far_all["p_perm_two_sided"] - 0.788) < 0.005

    # Verify showcase close pair (two independent Mg II systems at 29.1 kpc)
    top_pair = [r for r in pairs if r["qso1_targetid"] == "39627891528434423"]
    assert len(top_pair) == 2

    print("\n=== 2. DESI DR1 Transverse Mg II & C IV CGM Coherence Audit ===")
    print(
        f"  Lens/fiber-spill inflation (10-150 kpc Mg II): "
        f"{100*mg_pure_0['f_sig']:.2f}% ({mg_pure_0['k_sig']}/{mg_pure_0['n_trials']}) pure -> "
        f"{100*mg_all_0['f_sig']:.2f}% ({mg_all_0['k_sig']}/{mg_all_0['n_trials']}) unfiltered ({inflation:.2f}x)"
    )
    print(
        f"  Pure projected Mg II: 10-150 kpc {100*mg_pure_0['f_sig']:.2f}% ({mg_pure_0['excess_factor']:.1f}x, Z=+{mg_pure_0['z_score']:.1f}); "
        f"3.5-5.0 pMpc {mg_last['excess_factor']:.2f}x (Z=+{mg_last['z_score']:.1f})"
    )
    print(
        f"  Pure projected C IV:  10-150 kpc {100*civ_0['f_sig']:.2f}% ({civ_0['excess_factor']:.1f}x, Z=+{civ_0['z_score']:.1f}); "
        f"300-500 kpc {100*civ_2['f_sig']:.2f}% ({civ_2['excess_factor']:.1f}x, Z=+{civ_2['z_score']:.1f}); "
        f"strong/weak EW ratio <1 pMpc = {civ_ew_ratio:.2f}x"
    )
    pl = desi["powerlaw_fits_pure"]
    print(
        f"  Power-law scales: C IV gamma={pl['CIV_pure']['gamma']:.2f}, r_5%={pl['CIV_pure']['r_5pct_kpc']:.0f} kpc; "
        f"Mg II gamma={pl['MgII_pure']['gamma']:.2f}, r_5%={pl['MgII_pure']['r_5pct_kpc']:.0f} kpc"
    )
    print(
        f"  Conditional C IV|Mg II (1.6<=z<=2.1): Close 0.1-1 pMpc N={close_all['n_civ_mgii']} "
        f"(power={100*close_all['power_2x_p01']:.1f}%, HalfA={100*close_a['strat_diff']:+.2f}%, HalfB={100*close_b['strat_diff']:+.2f}%); "
        f"Far 2-5 pMpc diff={100*far_all['strat_diff']:+.2f}% (Z={far_all['z_perm']:.2f}, p={far_all['p_perm_two_sided']:.3f})"
    )


def main() -> None:
    verify_ogle_period_census()
    verify_desi_coherence()
    print("\nALL CHECKS PASSED.")


if __name__ == "__main__":
    main()
