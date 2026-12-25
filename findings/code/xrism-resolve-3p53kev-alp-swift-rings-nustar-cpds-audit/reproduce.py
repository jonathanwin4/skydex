#!/usr/bin/env python3
"""
Offline verification script for the multi-mission archival X-ray survey:
  1. XRISM/Resolve 34.86 Ms (343 ObsIDs): 3-frame 3.5311 keV dark-matter line test
     and 5 eV axion-like particle (ALP) spectral ripple search across 8 galaxy clusters.
  2. Swift-XRT (180 sightlines): expanding dust-scattering echo ring tomography,
     positive/negative control calibration, and low-latitude incidence upper limit.
  3. NuSTAR (805 ObsIDs, 1,000 FPMA+FPMB CPDS): slow-pulsar census, shuffled-time
     false-positive audit, and 7-epoch orbital-decay harmonic verification of Circinus_r1.

Uses Python standard library only.
"""
from __future__ import annotations

import csv
import json
import math
from pathlib import Path

HERE = Path(__file__).resolve().parent


def ols_slope(xs: list[float], ys: list[float]) -> float:
    n = len(xs)
    mx = sum(xs) / n
    my = sum(ys) / n
    num = sum((x - mx) * (y - my) for x, y in zip(xs, ys))
    den = sum((x - mx) ** 2 for x in xs)
    return num / den


def verify_xrism(summary: dict) -> None:
    rows = list(csv.DictReader((HERE / "xrism_obs_summary.csv").open(encoding="utf-8")))
    ok = [r for r in rows if r["status"] == "OK"]
    total_exp_ms = sum(float(r["exposure"]) for r in ok) / 1e6

    xr = summary["xrism_resolve"]
    assert len(rows) == 498, f"Expected 498 XRISM catalog rows, got {len(rows)}"
    assert len(ok) == 343 == xr["n_valid_obs"], f"Expected 343 valid XRISM ObsIDs, got {len(ok)}"
    assert abs(total_exp_ms - 34.8567) < 0.005, f"XRISM exposure mismatch: {total_exp_ms:.4f} Ms"

    # Positive controls: 55Fe calibration pixel and Perseus bright atomic lines (<1.3 eV)
    for key in ("Mn_Ka1_5898.75", "Mn_Ka2_5887.65", "Mn_Kb_6490.45"):
        assert abs(xr["cal_controls"][key]["delta_ev"]) < 0.5, f"55Fe control drift on {key}"
    for key in ("S_XVI_Lya", "Ar_XVII_Hea_w", "Ca_XIX_Hea_w", "Fe_XXV_z", "Fe_XXV_w", "Fe_XXVI_Lya1"):
        assert abs(xr["atomic_controls_perseus"][key]["delta_ev"]) < 1.3, f"Perseus line drift on {key}"

    # 3-frame 3.5311 keV null checks
    hs_det = xr["halo_samples"]["HALO_SERENDIPITOUS_DET"]
    hs_gsr = xr["halo_samples"]["HALO_SERENDIPITOUS_GSR"]
    hu_gsr = xr["halo_samples"]["HALO_ULTRACLEAN_GSR"]
    cl = xr["cluster_results"]
    assert hs_det["n_obs"] == 110 and abs(hs_det["total_exp_ms"] - 16.004) < 0.01
    assert abs(hs_det["z_3531_dm"] - 0.02) < 0.01
    assert abs(hs_gsr["z_3531_dm"] - 0.07) < 0.01
    assert hu_gsr["n_obs"] == 77 and abs(hu_gsr["total_exp_ms"] - 11.055) < 0.01
    assert abs(hu_gsr["z_3531_dm"] - 0.09) < 0.01
    assert abs(hu_gsr["ul95_sin2_2theta_3531"] - 7.46e-7) < 0.02e-7
    assert cl["n_cluster_obs"] == 67 and abs(cl["total_cluster_exp_ms"] - 8.601) < 0.01
    assert abs(cl["twopeak_3531"]["z_joint"] - (-0.10)) < 0.01
    assert abs(cl["twopeak_max_joint_ev"] - 3514.0) < 0.1
    assert abs(cl["twopeak_max_joint_z"] - 3.682) < 0.01  # Targeted check: K XVIII Hea w at 3514 eV
    # Erratum (2026-12-23): verify 500-trial shuffled-window blind-scan null quantiles
    assert abs(xr["null_controls"]["fp_rate_window_ge4sig_pct"] - 16.8) < 0.1
    assert abs(xr["null_controls"]["shuffled_95pct_max_z"] - 4.748) < 0.01
    assert xr["null_controls"]["real_gsr_n_pos_ge3sig"] == 0
    assert xr["null_controls"]["real_gsr_n_neg_le_m3sig"] == 0
    assert xr["inj_line_results"]["fwhm5.0_snr5.0"]["rec_ge3sig_pct"] == 98.0
    assert xr["inj_line_results"]["fwhm7.5_snr5.0"]["rec_ge3sig_pct"] == 90.0
    assert xr["inj_line_results"]["fwhm5.0_snr8.0"]["rec_ge3sig_pct"] == 100.0
    assert xr["inj_line_results"]["fwhm7.5_snr8.0"]["rec_ge3sig_pct"] == 100.0

    # ALP 5 eV ripple checks across 8 galaxy clusters
    assert len(xr["alp_results"]) == 8
    for pct in ("ripple_2.0pct", "ripple_5.0pct", "ripple_10.0pct"):
        assert xr["alp_inj_results"][pct]["rec_ge12pow_pct"] == 100.0
    assert abs(xr["perseus_fine_ripple_k_ge_30"]["max_norm_power"] - 8.17) < 0.05
    assert abs(xr["perseus_fine_ripple_k_ge_30"]["p_global"] - 0.13) < 0.02
    assert xr["alp_results"]["Perseus"]["ul95_g_1e-11_GeVinv"]["ma_8.0e-12eV"] == 0.2
    assert xr["alp_results"]["Perseus"]["ul95_g_1e-11_GeVinv"]["ma_15.0e-12eV"] == 0.2

    print(
        f"[OK] XRISM/Resolve: {len(ok)}/{len(rows)} ObsIDs ({total_exp_ms:.2f} Ms), "
        f"3.5311 keV det={hs_det['z_3531_dm']:+.2f}s / GSR={hs_gsr['z_3531_dm']:+.2f}s / "
        f"two-peak={cl['twopeak_3531']['z_joint']:+.2f}s, "
        f"ultra-clean sin2(2t)<{hu_gsr['ul95_sin2_2theta_3531']:.2e}, "
        f"Perseus ALP g_agg<2.0e-12 GeV^-1."
    )


def verify_swift(summary: dict) -> None:
    rows = list(csv.DictReader((HERE / "swift_dust_rings_catalog.csv").open(encoding="utf-8")))
    ok = [r for r in rows if r["status"] == "OK"]
    pos = [r for r in ok if r["role"] == "POSITIVE_CONTROL"]
    nulls = [r for r in ok if r["role"] == "NULL_HIGH_B"]
    sci = [r for r in ok if r["role"] == "SCIENCE_LOW_B"]

    def passes_strict(r: dict) -> bool:
        return (
            float(r["best_Z"]) >= 5.5
            and float(r["dC_exp_minus_static"]) >= 12.0
            and float(r["best_az_nonmax"]) >= 0.45
            and float(r["best_Z"]) > float(r["rev_best_Z"]) + 1.5
            and float(r["best_Z"]) > max(float(r["shift1_best_Z"]), float(r["shift2_best_Z"])) + 1.5
            and float(r["heldout_Z"]) >= 2.5
        )

    assert len(rows) == 182 and len(ok) == 180
    assert len(pos) == 12 and len(nulls) == 30 and len(sci) == 138
    # Erratum (2026-12-23): verify exact 1/12 strict-gate positive-control pass (V404 Cyg 31403 only)
    pos_pass = [r["target_id"] for r in pos if passes_strict(r)]
    assert pos_pass == ["31403"], f"Expected only V404 Cyg (31403) to pass strict gates, got {pos_pass}"
    assert summary["swift_xrt_dust_rings"]["n_pos_pass"] == len(pos_pass) == 1
    assert sum(passes_strict(r) for r in nulls) == 0, "Expected 0/30 high-|b| null FPs"
    assert sum(passes_strict(r) for r in sci) == 0, "Expected 0/138 low-|b| science detections"

    by_id = {r["target_id"]: r for r in ok}
    assert abs(float(by_id["1126853"]["best_Z"]) - 29.28) < 0.01  # GRB 221009A (fails shift1=33.63)
    assert float(by_id["1126853"]["shift1_best_Z"]) > float(by_id["1126853"]["best_Z"])
    assert abs(float(by_id["31403"]["best_Z"]) - 26.47) < 0.01    # V404 Cyg (passes all strict gates)
    assert abs(float(by_id["234516"]["best_Z"]) - 6.88) < 0.01    # GRB 061019 (fails heldout_Z=2.45 & shift1/2)
    assert float(by_id["234516"]["heldout_Z"]) < 2.5

    sw = summary["swift_xrt_dust_rings"]
    eff = sw["inj_recovered"] / sw["inj_n"]
    assert sw["inj_recovered"] == 108 and sw["inj_n"] == 252
    assert abs(eff * 100.0 - 42.857) < 0.1
    f_ring_ul95_pct = 100.0 * (-math.log(0.05)) / (len(sci) * eff)
    assert abs(f_ring_ul95_pct - 5.06) < 0.02

    print(
        f"[OK] Swift-XRT: {len(ok)}/{len(rows)} sightlines "
        f"(strict pos-control pass={len(pos_pass)}/{len(pos)} [V404 Cyg only], "
        f"high-|b| null FP=0/{len(nulls)}, low-|b| science=0/{len(sci)}), "
        f"inj recovery={sw['inj_recovered']}/{sw['inj_n']} ({eff*100:.1f}%), "
        f"95% CL f_ring < {f_ring_ul95_pct:.2f}%."
    )


def verify_nustar(summary: dict) -> None:
    rows = list(csv.DictReader((HERE / "nustar_cpds_catalog.csv").open(encoding="utf-8")))
    ok = [r for r in rows if r["status"] == "OK"]
    uniq_obs = {r["obsid"] for r in rows}
    prim = [r for r in ok if int(r["src_rank"]) == 0]
    serendip = [r for r in ok if int(r["src_rank"]) > 0]
    sci = [r for r in ok if r["role"] != "POSITIVE_CONTROL"]

    def passes_strict(r: dict) -> bool:
        return (
            float(r["ln_p_global"]) < -9.2103
            and float(r["best_x_lap"]) >= 9.0
            and float(r["dphi_fold_cyc"]) <= 0.12
            and float(r["dphi_cpds_cyc"]) <= 0.12
            and float(r["z1_a"]) >= 14.0
            and float(r["z1_b"]) >= 14.0
            and float(r["z1_h1"]) >= 12.0
            and float(r["z1_h2"]) >= 12.0
            and float(r["z1_bg"]) < max(20.0, 0.20 * float(r["z1_ab"]))
        )

    sci_pass = sorted([r for r in sci if passes_strict(r)], key=lambda x: float(x["ln_p_global"]))
    sci_clean = [r for r in sci_pass if float(r["best_p_s"]) < 4800.0]
    sci_orb = [r for r in sci_pass if float(r["best_p_s"]) >= 4800.0]

    nu = summary["nustar_cpds_pulsars"]
    assert len(uniq_obs) == 805 == nu["n_obs_total"]
    assert len(ok) == 1000 == nu["n_sources_ok"]
    assert len(prim) == 737 and len(serendip) == 263
    assert nu["n_pos_ok"] == 19 and nu["n_pos_total_recovered"] == 12
    assert nu["n_shuf_fp"] == 1 and nu["n_shuf_nulls"] == 737
    assert abs(100.0 * nu["n_shuf_fp"] / nu["n_shuf_nulls"] - 0.136) < 0.002
    assert len(sci_pass) == 84 and len(sci_clean) == 32 and len(sci_orb) == 52

    # Verify 7-epoch Circinus_r1 orbital-decay slope directly
    audit = nu["circinus_r1_orbit_decay_audit"]
    epochs = audit["epochs"]
    assert len(epochs) == 7
    yrs = [e["epoch_yr"] for e in epochs]
    porb13 = [e["p_k13_s"] * 13.0 for e in epochs]
    slope = ols_slope(yrs, porb13)
    assert abs(slope - (-5.6)) < 0.2, f"Unexpected orbital decay slope: {slope:.2f} s/yr"
    assert abs(epochs[-1]["p_k13_s"] - 441.61) < 0.05
    assert abs(epochs[-1]["porb_from_k13_s"] - 5741.0) < 1.0
    assert abs(epochs[-1]["porb_from_k12_s"] - 5738.9) < 1.0

    print(
        f"[OK] NuSTAR CPDS: {len(uniq_obs)} ObsIDs ({len(ok)} clean spectra: {len(prim)} prim + {len(serendip)} serendip), "
        f"controls=12/19, shuffled FP={nu['n_shuf_fp']}/{nu['n_shuf_nulls']} ({nu['shuf_fp_pct']:.3f}%), "
        f"strict science={len(sci_pass)} ({len(sci_orb)} orbital vetoes, 31 known pulsars + Circinus_r1), "
        f"Circinus_r1 7-epoch k=13 decay={slope:.2f} s/yr (0 novel pulsars)."
    )


def main() -> None:
    summary = json.loads((HERE / "survey_summary.json").read_text(encoding="utf-8"))
    verify_xrism(summary)
    verify_swift(summary)
    verify_nustar(summary)
    print("ALL VERIFICATION CHECKS PASSED.")


if __name__ == "__main__":
    main()
