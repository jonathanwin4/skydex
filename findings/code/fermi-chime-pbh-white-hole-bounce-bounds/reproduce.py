#!/usr/bin/env python3
"""Verify all pre-registered multi-messenger PBH-to-white-hole bounce bounds
across Fermi-GBM, Fermi-LAT, and CHIME/FRB Catalog 2.

Run from the repository root:
    python3 findings/code/fermi-chime-pbh-white-hole-bounce-bounds/reproduce.py
"""
from __future__ import annotations

import csv
import json
import math
import pathlib

HERE = pathlib.Path(__file__).resolve().parent

C_CGS = 2.99792458e10           # cm/s
KPC_CM = 3.0856775814913673e21  # cm/kpc
CHIME_BW_HZ = 4.0e8             # 400 MHz CHIME/FRB observing band
JY_MS_TO_ERG_CM2 = 1.0e-26 * CHIME_BW_HZ  # 1 Jy ms across 400 MHz = 4e-18 erg/cm^2


def load_csv(name: str) -> list[dict[str, str]]:
    with open(HERE / name, newline="", encoding="utf-8") as fh:
        return list(csv.DictReader(fh))


def hawking_lifetime_yr(mass_g: float) -> float:
    return 2.7e18 * (mass_g / 1.0e17) ** 3


def horizon_reach_kpc(mass_g: float, eps_gamma: float, s_thr_erg_cm2: float) -> float:
    e_gamma = eps_gamma * mass_g * (C_CGS**2)
    return math.sqrt(e_gamma / (4.0 * math.pi * s_thr_erg_cm2)) / KPC_CM


def find_row(rows: list[dict[str, str]], **cond: str) -> dict[str, str]:
    matches = [r for r in rows if all(r.get(k) == v for k, v in cond.items())]
    assert len(matches) == 1, f"Expected 1 match for {cond}, got {len(matches)}"
    return matches[0]


def verify_gbm(summary: dict) -> None:
    gbm = summary["fermi_gbm"]
    cd = summary["fermi_gbm_const_dec_check"]
    assert summary["protocol"]["pre_registered_manifest_sha256"] == (
        "4b1cd330b77f24c7d8107e9865deb305ac69cc96dfd881e34d436de2f1bc7cd5"
    )
    assert gbm["counts"]["total_gbm_grbs"] == 4443
    assert gbm["counts"]["short_t90_le_2s"] == 750
    assert gbm["counts"]["long_t90_gt_2s"] == 3692
    assert gbm["counts"]["short_magnetar_vetoed"] == 743
    assert gbm["counts"]["strict_agnostic_total"] == 3761
    assert abs(gbm["t_obs_yr"] - 18.4236418) < 1e-4

    # Spacecraft +Z boresight systematic catch on 3,692 long GRBs
    chi2_info = gbm["exposure_validation"]["long2_chi2_vs_E_phys"]
    assert abs(chi2_info["chi2"] - 18.312767) < 1e-4 and chi2_info["dof"] == 9
    assert abs(chi2_info["p"] - 0.031713) < 1e-4
    # Split-half long-GRB controls under E_emp and const-dec controls all null
    assert max(c["ts"] for c in gbm["split_half_long_controls"]) < 2.80
    assert max(c["long"]["ts"] for c in cd) < 2.60

    # Multipole null on 750 short GRBs
    mp = gbm["multipoles"]["short_all_E_phys"]
    assert abs(mp["dipole_exp_corr"] - (-0.0063)) < 1e-4
    assert abs(mp["p_dipole_excess"] - 0.6141) < 1e-4
    assert abs(mp["quadrupole_exp_corr"] - 0.0180) < 1e-4

    # Halo fits CSV verification
    fits = load_csv("gbm_halo_fits.csv")
    expected_nfw_emp = {"10.0": 0.0380, "30.0": 0.0744, "100.0": 0.1460}
    expected_nfw_phys = {"10.0": 0.0416, "30.0": 0.0837, "100.0": 0.1662}
    for rk, val in expected_nfw_emp.items():
        r = find_row(fits, exposure="E_emp", profile="nfw", r_max_kpc=rk, subsample="short_all")
        assert abs(float(r["f90_bayes"]) - val) < 1e-4 and float(r["ts"]) < 0.30
    for rk, val in expected_nfw_phys.items():
        r = find_row(fits, exposure="E_phys", profile="nfw", r_max_kpc=rk, subsample="short_all")
        assert abs(float(r["f90_bayes"]) - val) < 1e-4 and float(r["ts"]) < 0.50

    # 500-trial injection recovery calibration
    inj = load_csv("gbm_injection_recovery.csv")
    assert len(inj) == 16 and all(int(r["n_trials"]) == 500 for r in inj)
    bias_10_30 = [abs(float(r["bias_free"])) for r in inj if float(r["r_max_kpc"]) <= 30.0]
    assert max(bias_10_30) <= 0.00605, f"Bias exceeded 0.60%: {max(bias_10_30)}"
    covs = [float(r["cov_90_bayes"]) for r in inj]
    assert min(covs) >= 0.87 and max(covs) <= 1.00

    # PBH -> white-hole quantum-tunnelling lifetime bounds + physics formulas
    lt = load_csv("gbm_lifetime_bounds.csv")
    nfw1 = [
        r for r in lt
        if r["profile"] == "nfw"
        and abs(float(r["fluence_thr_erg_cm2"]) - 1e-7) < 1e-12
        and abs(float(r["epsilon_gamma"]) - 1.0) < 1e-9
    ]
    assert len(nfw1) == 26
    for r in nfw1:
        m = float(r["mass_g"])
        reach_calc = horizon_reach_kpc(m, 1.0, 1e-7)
        assert abs(reach_calc / float(r["reach_kpc"]) - 1.0) < 1e-6
        assert abs(hawking_lifetime_yr(m) / float(r["tau_hawking_yr"]) - 1.0) < 1e-6
        assert abs(float(r["tau90_rho030_yr"]) / float(r["tau90_halo_yr"]) - 0.75) < 1e-6

    by_mass = {round(math.log10(float(r["mass_g"])), 2): float(r["tau90_halo_yr"]) for r in nfw1}
    assert abs(by_mass[17.0] / 9.930e23 - 1.0) < 1e-3
    assert abs(by_mass[18.0] / 1.766e25 - 1.0) < 1e-3
    assert abs(by_mass[19.0] / 8.505e24 - 1.0) < 1e-3
    assert abs(by_mass[20.0] / 1.359e24 - 1.0) < 1e-3

    # Log-log crossover where tau90_halo == tau_hawking
    m_lo, t_lo, h_lo = 1.0e19, by_mass[19.0], hawking_lifetime_yr(1.0e19)
    r_hi = [r for r in nfw1 if abs(math.log10(float(r["mass_g"])) - 19.2) < 1e-3][0]
    m_hi, t_hi, h_hi = float(r_hi["mass_g"]), float(r_hi["tau90_halo_yr"]), float(r_hi["tau_hawking_yr"])
    d_lo = math.log10(t_lo / h_lo)
    d_hi = math.log10(t_hi / h_hi)
    m_cross = 10.0 ** (19.0 + 0.2 * d_lo / (d_lo - d_hi))
    assert 1.30e19 < m_cross < 1.45e19, f"Unexpected Hawking crossover mass: {m_cross:.3e}"


def verify_lat(summary: dict) -> None:
    lat = summary["fermi_lat"]
    assert lat["counts"]["2flgc_short"] == 21
    assert lat["counts"]["2flgc_lle_short"] == 24
    assert lat["counts"]["2flgc_long"] == 210
    assert lat["counts"]["2fav_unassoc_1flare_b10"] == 47
    assert lat["counts"]["2fav_assoc_b10"] == 385
    assert abs(lat["t_obs_2flgc_yr"] - 13.7699) < 1e-3
    assert abs(lat["t_obs_ext_yr"] - 18.1933) < 1e-3

    fits = load_csv("lat_halo_fits.csv")
    r21 = find_row(fits, profile="nfw", r_max_kpc="30.0", sample="2flgc_short")
    r24 = find_row(fits, profile="nfw", r_max_kpc="30.0", sample="2flgc_lle_short")
    r47 = find_row(fits, profile="nfw", r_max_kpc="30.0", sample="2fav_unassoc_1flare")
    assert abs(float(r21["f90_bayes"]) - 0.4639) < 1e-3 and float(r21["ts"]) == 0.0
    assert abs(float(r24["f90_bayes"]) - 0.3676) < 1e-3 and float(r24["ts"]) == 0.0
    assert abs(float(r47["f90_bayes"]) - 0.5733) < 1e-3 and abs(float(r47["ts"]) - 0.259) < 1e-3

    lt = load_csv("lat_lifetime_bounds.csv")
    lat1 = [r for r in lt if abs(float(r["epsilon_gev"]) - 1.0) < 1e-9]
    by_m = {round(math.log10(float(r["mass_g"])), 2): float(r["tau90_lat_halo_yr"]) for r in lat1}
    assert abs(by_m[15.0] / 7.628e21 - 1.0) < 1e-3
    assert abs(by_m[16.0] / 2.412e22 - 1.0) < 1e-3
    assert abs(by_m[17.0] / 7.975e22 - 1.0) < 1e-3
    assert abs(by_m[18.0] / 2.605e23 - 1.0) < 1e-3
    assert abs(by_m[19.0] / 2.518e24 - 1.0) < 1e-3


def verify_chime(summary: dict) -> None:
    ch = summary["chime_frb_cat2"]
    assert ch["counts"]["unique_bursts"] == 4539
    assert ch["counts"]["all_nonrep"] == 3558
    assert ch["counts"]["clean_nonrep"] == 3258
    assert ch["counts"]["clean_rep_unique_sources"] == 81
    assert ch["dispersion_verification_max_err_s"] < 0.09

    # BRV spectral flattening test vs repeater negative control
    slopes = load_csv("chime_brv_slopes.csv")
    assert len(slopes) == 4
    t2 = find_row(slopes, tier="T2_interior_405_795")
    assert int(t2["n_nr"]) == 2396 and int(t2["n_rp_bursts"]) == 505
    assert abs(float(t2["beta_nr"]) - 0.0900) < 1e-3
    assert abs(float(t2["delta_beta_nr_minus_rp"]) - (-0.0250)) < 1e-3
    assert abs(float(t2["delta_beta_err"]) - 0.0658) < 1e-3
    assert abs(float(t2["z_score_diff"]) - (-0.380)) < 1e-2
    assert all(abs(float(r["z_score_diff"])) < 0.50 for r in slopes)

    # 50,000-burst bandpass + nu^-4 scattering forward simulation
    sims = load_csv("chime_brv_forward_sim.csv")
    std_scat = find_row(sims, scenario="Null_Std_med_Bandpass+Scat")
    assert abs(float(std_scat["beta_T2_interior"]) - (-0.0582)) < 1e-3
    assert abs(float(std_scat["beta_T3_contained"]) - 0.0336) < 1e-3

    # MW halo & M31 declination-conditioned null
    hfits = load_csv("chime_halo_fits.csv")
    for rk, val in (("10.0", 0.0453), ("30.0", 0.0545), ("100.0", 0.0917)):
        r = find_row(hfits, target="MW_nfw", r_max_kpc=rk, sample="clean_nonrep_all")
        assert abs(float(r["f90_bayes"]) - val) < 1e-4 and float(r["ts"]) == 0.0
    m31 = ch["m31_anisotropy"][0]
    assert m31["sample"] == "clean_nonrep_all" and m31["n_events"] == 3258
    assert abs(m31["f90_bayes"] - 0.008454) < 1e-4 and m31["ts"] == 0.0
    assert m31["apertures"]["ap_10deg"]["n_on"] == 44
    assert abs(m31["apertures"]["ap_10deg"]["n_exp_exact_dec"] - 52.0206) < 1e-2

    # CHIME Cat 2 x Fermi-GBM & LAT coincidence + exact Poisson E_gamma / E_radio curve
    coinc = ch["coincidence_summary"]
    for win in ("pm_1s", "pm_10s", "pm_100s"):
        assert coinc[win]["gbm_grb_spatial_3sig"] == 0
        assert coinc[win]["lat_grb_spatial_3sig"] == 0
    assert coinc["pm_100s"]["gbm_grb_temporal"] == 10
    assert coinc["pm_100s"]["gbm_trig_all_spatial_3sig"] == 1
    c_rows = load_csv("chime_gbm_coincidences_100s.csv")
    assert len(c_rows) == 18
    spat = [r for r in c_rows if r["spatial_3sigma"] == "True"]
    assert len(spat) == 1 and spat[0]["fermi_name"] == "TGF200122398"

    eg = ch["e_gamma_e_radio_bounds"]
    n_eff_gbm = eg["n_eff_gbm_visible"]
    n_eff_lat = eg["n_eff_lat_visible"]
    assert abs(n_eff_gbm - 2314.774) < 1e-2
    assert abs(n_eff_lat - 1051.037) < 1e-2

    f90_calc = -math.log(0.10) / n_eff_gbm
    f95_calc = -math.log(0.05) / n_eff_gbm
    assert abs(f90_calc / coinc["pm_100s"]["f_gamma_frb_90cl"] - 1.0) < 1e-5
    assert abs(f95_calc / coinc["pm_100s"]["f_gamma_frb_95cl"] - 1.0) < 1e-5
    assert abs(f90_calc * 100.0 - 0.09947) < 1e-4

    # Independently recompute median E_gamma / E_radio and fluence-cut curve
    s_gamma = eg["s_gamma_thr_erg_cm2"]
    ratio_med = s_gamma / (eg["median_fluence_jy_ms"] * JY_MS_TO_ERG_CM2)
    assert abs(ratio_med / eg["e_gamma_over_e_radio_median_frb"] - 1.0) < 1e-9
    for pt in eg["fluence_cut_curve"]:
        r_calc = s_gamma / (pt["radio_fluence_cut_jy_ms"] * JY_MS_TO_ERG_CM2)
        f_calc = -math.log(0.10) / pt["n_eff_gbm_visible"]
        assert abs(r_calc / pt["max_e_gamma_over_e_radio"] - 1.0) < 1e-9
        assert abs(f_calc / pt["f_counterpart_90cl"] - 1.0) < 1e-5


def main() -> int:
    summary = json.loads((HERE / "summary_results.json").read_text(encoding="utf-8"))
    verify_gbm(summary)
    print("[PASS] Fermi-GBM (18.42 yr, 750 short GRBs): halo bounds, +Z boresight control, 500-trial injections, and PBH->WH lifetime bounds verified")
    verify_lat(summary)
    print("[PASS] Fermi-LAT (13.77-18.19 yr, 2FLGC/LLE/2FAV): GeV halo nulls and lifetime extension to 10^15 g verified")
    verify_chime(summary)
    print("[PASS] CHIME/FRB Cat 2 (3,558 non-repeaters): BRV selection-mirage proof, MW/M31 nulls, and CHIME x Fermi coincidence/E_gamma/E_radio bounds verified")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
