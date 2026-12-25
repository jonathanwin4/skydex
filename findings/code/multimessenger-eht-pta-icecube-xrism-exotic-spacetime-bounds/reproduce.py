#!/usr/bin/env python3
"""
Pure-stdlib verification script for the multi-messenger exotic-spacetime archival survey:
  1. EHT VLBI (M87* 2017+2018 & Sgr A* 2017): closure-space interior ring & Simpson-Visser
     black-bounce throat bounds, positive controls, GLT jackknife, and injection recovery.
  2. Multi-PTA (NANOGrav 15-yr + EPTA DR2): binary orbital Shapiro positive controls,
     signed tail symmetry, candidate audit, and calibrated 90% CL flyby rate / density bounds.
  3. IceCube 10-yr + Pierre Auger SD Open Data: split-track timing audit, sub-second pair
     nulls, Galactic NFW/Einasto halo anisotropy bounds, and 10^21-10^25 g PBH->WH lifetimes.
  4. XRISM/Resolve (6 BHs vs 6 NS controls): 55Fe energy-scale control, blind redshifted
     ECO surface-line EW bounds, de-blended Fe Kalpha red wings, and injection recovery.

Uses Python standard library only.
"""
from __future__ import annotations

import csv
import json
from pathlib import Path

HERE = Path(__file__).resolve().parent


def verify_eht(summary: dict) -> None:
    eht = summary["eht_vlbi_closure"]
    ds = eht["datasets"]
    raw_vis = sum(ds[k]["n_raw_vis"] for k in ("m87_2017", "m87_2018", "sgra_2017"))
    m87_cp = ds["m87_2017"]["n_cp"] + ds["m87_2018"]["n_cp"]
    m87_lca = ds["m87_2017"]["n_lca"] + ds["m87_2018"]["n_lca"]
    sgra_cp = ds["sgra_2017"]["n_cp"]
    sgra_lca = ds["sgra_2017"]["n_lca"]
    total_closures = m87_cp + m87_lca + sgra_cp + sgra_lca

    assert raw_vis == 157319, f"Expected 157,319 raw visibilities, got {raw_vis}"
    assert m87_cp == 588 and m87_lca == 147
    assert sgra_cp == 211 and sgra_lca == 64
    assert total_closures == 1010
    assert eht["fourier_dft_pa_unit_test_deg"] == 0.0

    pc = eht["positive_controls"]
    assert abs(pc["m87_2017_d_uas"] - 44.00) < 0.02
    assert abs(pc["m87_2018_d_uas"] - 44.99) < 0.02
    assert abs(pc["m87_2018_casa_d_uas"] - 45.05) < 0.02
    assert abs(pc["m87_pa_shift_m1_deg"] - 47.9) < 0.1
    assert abs(pc["sgra_2017_d_uas"] - 58.32) < 0.02

    prof = eht["interior_ring_profiles"]
    max_dc = max(prof[q]["m87_joint"]["dchi2"] for q in prof)
    assert abs(max_dc - eht["max_joint_dchi2"]) < 1e-3 and abs(max_dc - 1.872) < 0.01
    for q_str in ("0.25", "0.35", "0.45", "0.55", "0.65"):
        ul = prof[q_str]["m87_joint"]["ul95_1s"]
        assert 0.001 <= ul <= 0.021, f"Unexpected joint UL95 at q={q_str}: {ul}"
    for q_str in ("0.25", "0.35", "0.45", "0.55"):
        ratio = prof[q_str]["m87_joint_nogl"]["ul95_1s"] / prof[q_str]["m87_joint"]["ul95_1s"]
        assert 2.0 <= ratio <= 5.0, f"Unexpected GLT leverage ratio at q={q_str}: {ratio:.2f}"

    sv = eht["simpson_visser"]
    assert abs(sv["a0_over_M_ul95_1s"] - 4.57) < 0.02
    assert abs(sv["a0_over_M_ul95_2s"] - 4.74) < 0.02

    inj = list(csv.DictReader((HERE / "eht_injection_recovery.csv").open(encoding="utf-8")))
    assert len(inj) == eht["injection_recovery_cells"] == 42
    by_qf = {(float(r["q"]), float(r["f_in_true"])): float(r["det_eff_3sigma"]) for r in inj}
    assert by_qf[(0.45, 0.02)] == 0.0 and by_qf[(0.55, 0.02)] == 0.0 and by_qf[(0.65, 0.02)] == 0.0
    assert by_qf[(0.25, 0.05)] >= 0.93 and by_qf[(0.25, 0.08)] == 1.0
    assert by_qf[(0.35, 0.05)] >= 0.93 and by_qf[(0.35, 0.12)] == 1.0
    assert by_qf[(0.45, 0.18)] == 1.0 and by_qf[(0.55, 0.25)] == 1.0
    assert by_qf[(0.65, 0.25)] <= 0.50

    print(
        f"[OK] EHT VLBI: {raw_vis:,} visibilities -> {total_closures:,} closures, "
        f"M87* PA shift +{pc['m87_pa_shift_m1_deg']:.1f} deg, max joint dchi2={max_dc:.2f}, "
        f"f_in<0.1%-2.0% (q=0.25-0.65), Simpson-Visser a0/M<{sv['a0_over_M_ul95_1s']:.2f}."
    )


def verify_pta(summary: dict) -> None:
    pta = summary["multi_pta_shapiro_ellis"]
    cat = pta["catalog_summary"]
    assert cat["n_nanograv15"] == 64 and cat["n_epta_dr2"] == 16
    assert cat["n_total_datasets"] == 80 and cat["n_unique_msps"] == 69
    assert cat["n_overlap_msps"] == 11
    assert abs(cat["total_unique_psr_yr"] - 699.02) < 0.05

    ctrls = {c["psr"]: c for c in pta["positive_control_binary_shapiro"]}
    assert len(ctrls) == 3
    assert ctrls["J1614-2230"]["sign_correct"] and abs(ctrls["J1614-2230"]["z_signed"] - 538.1) < 0.5
    assert ctrls["J1909-3744"]["sign_correct"] and abs(ctrls["J1909-3744"]["z_signed"] - 636.5) < 0.5
    assert ctrls["J0740+6620"]["sign_correct"] and abs(ctrls["J0740+6620"]["z_signed"] - 151.7) < 0.5

    ts = pta["tail_symmetry"]
    assert ts["shapiro_trials"] == 18136 and ts["ellis_trials"] == 23075
    assert abs(ts["shapiro_ks_p"] - 0.9794) < 0.002
    assert abs(ts["ellis_ks_p"] - 0.6953) < 0.002
    sc = pta["survivor_counts"]
    assert sc["shapiro_neg_all_gates_gt5"] == 2 and sc["shapiro_pos_all_gates_gt5"] == 0
    neg_surv = [c for c in pta["top_shapiro_candidates"] if c["passes_all_gates"] and c["z"] < 0]
    assert len(neg_surv) == 2
    assert all(c["array"] == "EPTA_DR2" and not c["has_dual_band"] for c in neg_surv)

    rows = list(csv.DictReader((HERE / "pta_injection_recovery.csv").open(encoding="utf-8")))
    assert len(rows) == pta["injection_recovery_cells"] == 42
    by_ta = {(float(r["tau_days"]), float(r["amp_us"])): r for r in rows}

    ul_n_neg = 5.3223
    exposure = cat["total_unique_psr_yr"]
    r30 = by_ta[(30.0, 2.5)]
    rate30_check = ul_n_neg / (exposure * float(r30["eff_neg_shapiro"]))
    assert abs(rate30_check - float(r30["rate_ul90_neg_per_psryr"])) < 2e-4
    assert abs(float(r30["rate_ul90_neg_per_psryr"]) - 0.01038) < 1e-4

    r730 = by_ta[(730.0, 5.0)]
    assert abs(float(r730["rate_ul90_neg_per_psryr"]) - 0.02698) < 1e-4
    assert abs(float(r730["n_local_ul90_neg_pc3"]) - 133.33) < 0.5
    assert abs(float(by_ta[(30.0, 5.0)]["rate_ul90_ellis_per_psryr"]) - 0.02526) < 1e-4
    assert abs(float(by_ta[(365.0, 5.0)]["rate_ul90_ellis_per_psryr"]) - 0.03484) < 1e-4

    print(
        f"[OK] Multi-PTA: {cat['n_unique_msps']} MSPs ({exposure:.1f} psr-yr), "
        f"controls +538.1s/+636.5s/+151.7s, KS p={ts['shapiro_ks_p']:.3f}, "
        f"neg-mass rate <0.0104-0.0270 psr^-1 yr^-1, n0<133 pc^-3."
    )


def verify_icecube_auger(summary: dict) -> None:
    ic = summary["icecube_auger_pbh_bounce"]
    cat = ic["icecube_catalog"]
    assert cat["n_events_clean"] == 1134450
    assert abs(cat["livetime_years"] - 9.7957) < 0.001

    mult = ic["icecube_multiplets"]
    assert mult["n_exact_dt0_split_tracks_3deg"] == 14
    assert mult["n_he_pairs_1s_3deg"] == 0
    dt0_pairs = [p for p in mult["pair_details_dt1s_3deg"] if p["dt_sec"] == 0.0]
    assert len(dt0_pairs) == 14
    assert all(max(p["logE1"], p["logE2"]) < 4.0 for p in dt0_pairs)

    win = {w["window"]: w for w in mult["window_summary"]}
    assert win["0.001s<dt<=0.1s (no split)"]["obs_pairs"] == 0
    assert win["0.001s<dt<=1.0s (no split)"]["obs_pairs"] == 5
    assert abs(win["0.001s<dt<=1.0s (no split)"]["p_emp"] - 0.318) < 0.005
    assert abs(win["CTRL dt<=1.0s, 3-6deg"]["p_emp"] - 0.334) < 0.005
    assert abs(win["CTRL dt<=10.0s, 3-6deg"]["p_emp"] - 0.514) < 0.005

    ic100 = ic["icecube_halo"]["E_ge_100TeV"]
    assert ic100["n_events"] == 194909 and abs(ic100["nfw"]["z_dfactor"] - (-0.072)) < 0.005
    aug3 = ic["auger_halo"]["E_ge_3.16EeV"]
    assert aug3["n_events"] == 13079 and abs(aug3["nfw"]["z_dfactor"] - (-2.043)) < 0.005
    aug8 = ic["auger_halo"]["E_ge_8EeV"]
    assert abs(aug8["ra_dipole"]["amp_r"] - 0.0584) < 0.001
    assert abs(aug8["ra_dipole"]["phase_ra_deg"] - 144.3) < 0.5
    assert abs(ic["pbh_bounce_bounds_meta"]["auger_10pct_halo_flux_ul95_cm2_s_sr"] - 5.469e-20) < 1e-22

    rows = list(csv.DictReader((HERE / "icecube_auger_pbh_bounce_bounds.csv").open(encoding="utf-8")))
    assert len(rows) == 9
    by_m = {float(r["mass_g"]): r for r in rows}
    r23 = by_m[1e23]
    assert abs(float(r23["tau_diffuse_95cl_yr"]) - 1.454e19) < 0.02e19
    assert abs(float(r23["tau_multiplet_90cl_yr"]) - 5.169e20) < 0.05e20
    assert abs(float(r23["tau_multiplet_he10tev_90cl_yr"]) - 1.322e21) < 0.02e21

    print(
        f"[OK] IceCube+Auger: {cat['n_events_clean']:,} tracks ({cat['livetime_years']:.3f} yr) + "
        f"{ic['auger_catalog']['n_2021_sd_total']:,} Auger SD, 0 HE pairs (<=1 s), "
        f"NFW Z={ic100['nfw']['z_dfactor']:+.2f}/{aug3['nfw']['z_dfactor']:+.2f}, "
        f"tau_WH(1e23 g)>{float(r23['tau_diffuse_95cl_yr']):.2e} yr (diffuse) / "
        f">{float(r23['tau_multiplet_he10tev_90cl_yr']):.2e} yr (HE pairs)."
    )


def verify_xrism(summary: dict) -> None:
    xr = summary["xrism_resolve_eco_lines"]
    cal = xr["calibration_control_55Fe"]
    assert abs(cal["Mn_Ka1_fit_ev"] - 5898.134) < 0.01
    assert abs(cal["Mn_Ka1_delta_ev"]) < 1.0

    targets = xr["targets"]
    bhs = [t for t in targets if t["class"].startswith("BH_")]
    nss = [t for t in targets if t["class"] == "NS_CTRL"]
    assert len(bhs) == 6 and len(nss) == 6
    bh_exp = sum(t["exposure_ks"] for t in bhs)
    ns_exp = sum(t["exposure_ks"] for t in nss)
    assert abs(bh_exp - 571.79) < 0.5
    assert abs(ns_exp - 308.47) < 0.5

    narrow_surv = [(t["name"], s) for t in targets for s in t["survivors_gt48"] if s["sig_ev"] <= 5.0]
    assert len(narrow_surv) == 0 == xr["narrow_unidentified_survivors_gt48"]
    assert xr["ns_control_lines_gt48"] == 0

    by_name = {t["name"]: t for t in targets}
    assert abs(by_name["Cygnus X-1"]["median_ew_ul95_2p5ev"] - 0.272) < 0.005
    assert abs(by_name["4U 1630-472"]["median_ew_ul95_2p5ev"] - 0.423) < 0.005
    assert abs(by_name["NGC 4151"]["median_ew_ul95_2p5ev"] - 0.795) < 0.005
    assert abs(by_name["GRS 1915+105"]["median_ew_ul95_2p5ev"] - 0.958) < 0.005
    assert abs(by_name["MCG-6-30-15"]["median_ew_ul95_2p5ev"] - 1.210) < 0.005
    assert abs(by_name["M87"]["median_ew_ul95_2p5ev"] - 2.653) < 0.005
    assert abs(by_name["MCG-6-30-15"]["fe_k_redwing"]["ew_redwing_42_62_ev"] - 133.7) < 0.5
    assert abs(by_name["NGC 4151"]["fe_k_redwing"]["ew_redwing_42_62_ev"] - 217.2) < 0.5

    inj = list(csv.DictReader((HERE / "xrism_eco_line_injections.csv").open(encoding="utf-8")))
    assert len(inj) == xr["injection_recovery_cells"] == 70
    low_ew = [float(r["eff_4p8sigma"]) for r in inj if float(r["ew_true_ev"]) in (0.3, 0.6)]
    assert len(low_ew) == 20 and all(v == 0.0 for v in low_ew)
    cyg_ge2 = [float(r["eff_4p8sigma"]) for r in inj if r["sample"] == "BH_XRB_CygX1" and float(r["ew_true_ev"]) >= 2.0]
    agn_ge8 = [float(r["eff_4p8sigma"]) for r in inj if r["sample"] == "BH_AGN_MCG_NGC" and float(r["ew_true_ev"]) >= 8.0]
    assert len(cyg_ge2) == 20 and all(v == 1.0 for v in cyg_ge2)
    assert len(agn_ge8) == 10 and all(v == 1.0 for v in agn_ge8)

    print(
        f"[OK] XRISM/Resolve: 6 BHs ({bh_exp:.1f} ks) vs 6 NS ({ns_exp:.1f} ks), "
        f"55Fe dE={cal['Mn_Ka1_delta_ev']:+.2f} eV, 0 narrow ECO lines, "
        f"local 95% CL EW<0.27/0.42/0.80 eV; 0% blind rec at <=0.6 eV, 100% rec >=2.0 eV (Cyg X-1) / >=8.0 eV (AGN)."
    )


def main() -> None:
    summary = json.loads((HERE / "survey_summary.json").read_text(encoding="utf-8"))
    verify_eht(summary)
    verify_pta(summary)
    verify_icecube_auger(summary)
    verify_xrism(summary)
    print("ALL 4 MULTI-MESSENGER ARCHIVAL CHECKS PASSED.")


if __name__ == "__main__":
    main()
