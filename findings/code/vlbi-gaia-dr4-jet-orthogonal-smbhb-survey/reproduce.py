#!/usr/bin/env python3
"""Pure-stdlib verification of the 25-year VLBI (rfc_2026d) x Gaia DR4 x DESI DR1
jet-orthogonal SMBHB survey and 66-month optical jet-knot proper-motion excess.

Recomputes all population summary statistics, positive-control metrics, proper-motion
decomposition counts, vetted candidate gate checks, and 20-year SDSS->DESI velocity-shift
diagnostics directly from the attached derived tables.
"""
from __future__ import annotations

import csv
import json
import math
import statistics
from pathlib import Path

HERE = Path(__file__).resolve().parent


def percentile(sorted_vals: list[float], q: float) -> float:
    """Linear-interpolation percentile matching numpy.percentile."""
    n = len(sorted_vals)
    pos = (q / 100.0) * (n - 1)
    lo = int(math.floor(pos))
    hi = int(math.ceil(pos))
    if lo == hi:
        return sorted_vals[lo]
    frac = pos - lo
    return sorted_vals[lo] * (1.0 - frac) + sorted_vals[hi] * frac


def main() -> None:
    summary = json.loads((HERE / "summary.json").read_text(encoding="utf-8"))
    with (HERE / "jet_orthogonal_smbhb_candidates.csv").open(encoding="utf-8", newline="") as fh:
        cands = list(csv.DictReader(fh))
    with (HERE / "sdss_desi_20yr_radio_qso_shifts.csv").open(encoding="utf-8", newline="") as fh:
        spec_rows = list(csv.DictReader(fh))

    pa = summary["plot_arrays"]
    pc = summary["positive_control_parallel_excess"]

    # 1. Verify positive control: parallel optical-jet offset excess (N = 4,199)
    d_par = [float(x) for x in pa["d_par_mas"]]
    d_perp = [float(x) for x in pa["d_perp_mas"]]
    z_par = [float(x) for x in pa["z_par"]]
    z_perp = [float(x) for x in pa["z_perp"]]
    dpa_sig = [float(x) for x in pa["dpa_sig_deg"]]

    n_clean = len(d_par)
    assert n_clean == 4199 == pc["n_clean_pop"], f"Unexpected N_clean: {n_clean}"

    abs_par = sorted(abs(x) for x in d_par)
    abs_perp = sorted(abs(x) for x in d_perp)
    med_abs_par = statistics.median(abs_par)
    med_abs_perp = statistics.median(abs_perp)
    p90_abs_par = percentile(abs_par, 90.0)
    p90_abs_perp = percentile(abs_perp, 90.0)
    med_signed_par = statistics.median(d_par)
    med_signed_perp = statistics.median(d_perp)

    assert abs(med_abs_par - 0.386) < 0.002, med_abs_par
    assert abs(med_abs_perp - 0.265) < 0.002, med_abs_perp
    assert abs(p90_abs_par - 2.151) < 0.005, p90_abs_par
    assert abs(p90_abs_perp - 1.230) < 0.005, p90_abs_perp
    assert abs(med_signed_par - 0.081) < 0.002, med_signed_par
    assert abs(med_signed_perp - (-0.007)) < 0.002, med_signed_perp

    sig_idx = [i for i in range(n_clean) if math.hypot(z_par[i], z_perp[i]) > 3.0]
    assert len(sig_idx) == 842 == len(dpa_sig) == pc["n_sig_offset_gt3s"]
    n_par_dom = sum(1 for i in sig_idx if abs(d_par[i]) > abs(d_perp[i]))
    n_perp_dom = len(sig_idx) - n_par_dom
    n_down = sum(1 for a in dpa_sig if abs(a) < 30.0)
    n_up = sum(1 for a in dpa_sig if abs(a) > 150.0)
    n_orth_band = sum(1 for a in dpa_sig if 60.0 < abs(a) < 120.0)
    down_up_ratio = n_down / n_up

    assert n_par_dom == 701 and n_perp_dom == 141
    assert n_down == 430 and n_up == 162 and n_orth_band == 86
    assert abs(down_up_ratio - 2.654) < 0.002

    # 2. Verify Gaia DR4 66-month proper-motion parallel excess (N = 4,196) & downstream/upstream symmetry
    zm_par = [float(x) for x in pa["z_mu_par"]]
    zm_perp = [float(x) for x in pa["z_mu_perp"]]
    assert len(zm_par) == 4196 == pc["pm_n_clean"]
    n_pm_par_gt3 = sum(1 for x in zm_par if abs(x) > 3.0)
    n_pm_par_down = sum(1 for x in zm_par if x > 3.0)
    n_pm_par_up = sum(1 for x in zm_par if x < -3.0)
    n_pm_perp_gt3 = sum(1 for x in zm_perp if abs(x) > 3.0)
    assert n_pm_par_gt3 == 122 and n_pm_perp_gt3 == 41
    assert n_pm_par_down == 58 and n_pm_par_up == 64

    # 3. Verify Gaia DR4 auxiliary counts (honest null NSS reporting)
    aux = summary["gaia_aux_counts"]
    assert aux["vari_agn"] == 3524
    assert aux["nss_two_body"] == 0 and aux["nss_accel"] == 0 and aux["nss_resolved_pair"] == 0

    # 4. Verify all 23 vetted jet-orthogonal SMBHB candidates & strict gate compliance
    assert len(cands) == 23 == summary["n_orth_candidates_total"]
    n_pos = sum(int(r["flag_pos_orth"]) for r in cands)
    n_pm = sum(int(r["flag_pm_orth"]) for r in cands)
    n_nss = sum(int(r["flag_nss"]) for r in cands)
    assert n_pos == 18 and n_pm == 5 and n_nss == 0

    for r in cands:
        assert int(r["has_close_nb_lt3p5"]) == 0, f"Neighbor failed for {r['rfc_name']}"
        assert float(r["pa_jet_err"]) <= 12.0, f"PA err failed for {r['rfc_name']}"
        if int(r["flag_pos_orth"]) == 1:
            assert abs(float(r["z_perp"])) >= 5.0
            assert abs(float(r["d_perp_mas"])) >= 0.8
            assert abs(float(r["d_perp_mas"])) >= 2.0 * abs(float(r["d_par_mas"]))
            assert 65.0 <= abs(float(r["dpa_off_jet_deg"])) <= 115.0
            assert float(r["offset_mas"]) <= 30.0
        if int(r["flag_pm_orth"]) == 1:
            assert abs(float(r["z_mu_perp"])) >= 4.0
            assert abs(float(r["mu_perp"])) >= 0.5
            assert abs(float(r["mu_perp"])) >= 1.8 * abs(float(r["mu_par"]))

    j1022 = next(r for r in cands if r["rfc_name"] == "J1022-1037")
    assert j1022["gaia_dr4_id"] == "3767469724922500352"
    assert abs(float(j1022["z_mu_perp"]) - 6.729) < 0.002
    assert abs(float(j1022["z_par"]) - 13.94) < 0.05
    assert abs(float(j1022["z_perp"]) - 1.60) < 0.05
    assert abs(float(j1022["neowise_best_P_yr"]) - 8.0) < 0.01
    assert abs(float(j1022["neowise_p_drw"]) - 0.003) < 0.0005
    neowise_tested = [r for r in cands if r["neowise_best_P_yr"] != ""]
    n_edge_8yr = sum(1 for r in neowise_tested if abs(float(r["neowise_best_P_yr"]) - 8.0) < 0.01)
    p_global = 1.0 - (1.0 - float(j1022["neowise_p_drw"])) ** len(neowise_tested)
    assert len(neowise_tested) == 22 and n_edge_8yr == 4 and abs(p_global - 0.064) < 0.005

    # 5. Verify 110 SDSS->DESI (3.20-21.81 yr) radio QSOs and exact Z_perp coverage
    assert len(spec_rows) == 110 == summary["n_sdss_desi_20yr"]
    n_with_zperp = sum(1 for r in spec_rows if r["z_perp"] != "")
    dt_vals = [float(r["dt_obs_yr"]) for r in spec_rows]
    high_dv = [r for r in spec_rows if abs(float(r["dv_kms"])) > 350.0]
    high_dv_zperp = [r for r in high_dv if r["z_perp"] != ""]
    simult_orth = [r for r in high_dv_zperp if abs(float(r["z_perp"])) > 3.0]
    assert n_with_zperp == 68
    assert abs(min(dt_vals) - 3.20) < 0.02 and abs(max(dt_vals) - 21.81) < 0.02
    assert len(high_dv) == 7 and len(high_dv_zperp) == 4 and len(simult_orth) == 0

    print("=== 25-Year VLBI (rfc_2026d) x Gaia DR4 x DESI DR1 Survey Verification ===")
    print(f"Catalog funnel: {summary['n_rfc_2026d']:,} RFC -> {summary['n_plavin_clean']:,} clean jet-PA, "
          f"{summary['n_rfc_desi_qmass']:,} DESI QSOs -> {summary['n_gaia_dr4_matched']:,} Gaia DR4 (<0.5\") -> "
          f"{n_clean:,} isolated clean jet-PA AGN")
    print(f"Positive control (N={n_clean:,}): median |d_par|={med_abs_par:.3f} mas vs |d_perp|={med_abs_perp:.3f} mas "
          f"(P90: {p90_abs_par:.3f} vs {p90_abs_perp:.3f} mas; signed: {med_signed_par:+.3f} vs {med_signed_perp:+.3f} mas)")
    print(f"Significant >3s offsets (N={len(sig_idx)}): {n_par_dom} ({100*n_par_dom/len(sig_idx):.2f}%) parallel-dom vs "
          f"{n_perp_dom} ({100*n_perp_dom/len(sig_idx):.2f}%) orthogonal-dom; "
          f"Down(<30 deg)/Up(>150 deg) = {n_down}/{n_up} = {down_up_ratio:.3f}x; Orth(60-120 deg) = {n_orth_band}")
    print(f"Gaia DR4 66-mo PM (N={len(zm_par):,}): {n_pm_par_gt3} with |Z(mu_par)|>3 ({n_pm_par_down} down / {n_pm_par_up} up, symmetric axial varstrometry jitter) vs {n_pm_perp_gt3} with |Z(mu_perp)|>3 "
          f"({n_pm_par_gt3/n_pm_perp_gt3:.2f}x parallel excess; Wilcoxon p={pc['pm_wilcoxon_abs_par_gt_perp_p']:.4f})")
    print(f"Gaia DR4 aux: {aux['vari_agn']:,} VariAgn ({100*aux['vari_agn']/summary['n_gaia_dr4_matched']:.1f}%), "
          f"0 NssTwoBodyOrbit / 0 NssAccelerationAstro / 0 NssResolvedPair")
    print(f"Vetted jet-orthogonal candidates: {len(cands)} total ({n_pos} pos-orth, {n_pm} PM-orth, {n_nss} NSS)")
    print(f"Lead multi-wavelength hit: RFC J1022-1037 (Gaia DR4 {j1022['gaia_dr4_id']}): "
          f"Z_mu_perp={float(j1022['z_mu_perp']):+.3f}, z_par={float(j1022['z_par']):+.2f}, z_perp={float(j1022['z_perp']):+.2f}, "
          f"P_NEOWISE={float(j1022['neowise_best_P_yr']):.2f} yr (grid edge; {n_edge_8yr}/{len(neowise_tested)} at 8.0 yr), "
          f"p_DRW={float(j1022['neowise_p_drw']):.4f} (p_global={p_global:.3f})")
    print(f"SDSS->DESI multi-epoch radio QSOs: N={len(spec_rows)} (dt={min(dt_vals):.2f}-{max(dt_vals):.2f} yr, {n_with_zperp}/110 w/ Z_perp), "
          f"{len(high_dv)} with |dv|>350 km/s ({len(high_dv_zperp)}/7 w/ Z_perp, {len(simult_orth)}/4 confirmed)")
    print("ALL CHECKS PASSED.")


if __name__ == "__main__":
    main()
