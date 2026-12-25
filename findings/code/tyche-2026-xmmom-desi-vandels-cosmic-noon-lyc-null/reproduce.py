#!/usr/bin/env python3
"""Offline pure-stdlib reproduction script for:
tyche-2026-xmmom-desi-vandels-cosmic-noon-lyc-null

Verifies all frozen counts, SVO filter LyC purity bounds, 70-QSO blind positive
controls (4XMM-DR14 recovery rate), 14/14 forensic galaxy rejections (H2/H3/H4),
and 5,000-trial calibrated 95% CL upper limits (f_LyC,95 and Sigma_95).
"""

import csv
import json
import math
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))


def main() -> int:
    ev_path = os.path.join(HERE, "evidence.json")
    gal_path = os.path.join(HERE, "vetted_14_galaxies.csv")
    qso_path = os.path.join(HERE, "qso_70_controls.csv")

    with open(ev_path, "r", encoding="utf-8") as f:
        ev = json.load(f)
    with open(gal_path, "r", encoding="utf-8") as f:
        gals = list(csv.DictReader(f))
    with open(qso_path, "r", encoding="utf-8") as f:
        qsos = list(csv.DictReader(f))

    c = ev["counts"]
    d = ev["depths_and_area"]

    # 1. Verify sample and control counts
    assert c["total_spec_catalog"] == 74630
    assert c["desi_sv1_sv3_unique"] + c["vandels_dr4_secure"] == c["total_spec_catalog"]
    assert c["non_agn_galaxy_tests_in_fov"] == 3353
    assert c["pure_z185_galaxy_tests_in_fov"] == 746
    assert c["spec_in_xmm_om_fov"] == c["non_agn_galaxy_tests_in_fov"] + c["qso_agn_in_fov"]
    assert c["skydex_dedup_files_checked"] >= 2009
    assert c["skydex_dedup_overlaps"] == 0

    # 2. Verify 70 QSO blind positive controls & 4XMM-DR14 X-ray rate
    assert len(qsos) == 70 == c["qso_positive_controls_detected"]
    n_qso_4xmm = sum(1 for q in qsos if q["has_4xmm"].lower() == "true")
    assert n_qso_4xmm == 67 == c["qso_controls_with_4xmm"]
    n_qso_z185 = sum(1 for q in qsos if float(q["z"]) >= 1.85)
    n_qso_z200 = sum(1 for q in qsos if float(q["z"]) >= 2.00)
    assert n_qso_z185 == 28 == c["qso_controls_z185"]
    assert n_qso_z200 == 16 == c["qso_controls_z200"]

    # 3. Verify 14/14 forensic galaxy rejections (0/3,353 survivors)
    assert len(gals) == 14 == c["raw_galaxy_matches_3arcsec"]
    n_surv = sum(1 for g in gals if g["verdict"] != "REJECTED")
    assert n_surv == 0 == c["vetted_lyc_survivors"]
    h_counts = {"H2": 0, "H3": 0, "H4": 0}
    for g in gals:
        h_counts[g["winning_model"]] += 1
    assert h_counts["H2"] == 3 == c["h2_hidden_agn_bllac_kills"]
    assert h_counts["H3"] == 3 == c["h3_foreground_star_wd_blend_kills"]
    assert h_counts["H4"] == 8 == c["h4_artifact_noise_falsez_kills"]

    # 4. Verify SVO UVM2/UVW2 purity at z=2.00 and z=2.15
    svo_by_z = {round(r["z"], 2): r for r in ev["svo_purity_grid"]}
    assert svo_by_z[2.00]["uvm2_lyc_purity"] > 0.98
    assert svo_by_z[2.15]["uvm2_lyc_purity"] > 0.995
    assert svo_by_z[1.85]["uvw2_lyc_purity"] > 0.96

    # 5. Recompute Poisson 95% CL upper limits (lambda_95 = -ln(0.05) = 2.995732)
    lam95 = -math.log(0.05)
    n_full = c["non_agn_galaxy_tests_in_fov"]
    n_pure = c["pure_z185_galaxy_tests_in_fov"]
    area = d["effective_overlap_area_deg2"]
    for row in ev["injection_recovery"]:
        c_comb = row["c_comb"]
        f_full_chk = lam95 / (n_full * c_comb)
        f_pure_chk = lam95 / (n_pure * c_comb)
        sig_chk = lam95 / (area * c_comb)
        assert abs(f_full_chk - row["f_lyc_95_full"]) < 2e-4
        assert abs(f_pure_chk - row["f_lyc_95_pure_z185"]) < 2e-4
        assert abs(sig_chk - row["sigma_95_deg2"]) < 2e-3

    print("XMM-OM SUSS6.0 x DESI DR1 SV1/SV3 + VANDELS DR4 Cosmic Noon LyC Audit")
    print(f"  Non-AGN galaxy tests in FoV : {n_full} (z>=1.85 pure LyC: {n_pure})")
    print(f"  QSO blind positive controls : {len(qsos)} ({n_qso_4xmm}/70 = {100*n_qso_4xmm/70:.1f}% 4XMM-DR14 X-ray)")
    print(f"  Raw galaxy matches (<=3\")   : {len(gals)} -> 0 vetted survivors (H2={h_counts['H2']}, H3={h_counts['H3']}, H4={h_counts['H4']})")
    print(f"  95% CL bounds (m_LyC<=21.5) : f_LyC < {100*ev['injection_recovery'][3]['f_lyc_95_full']:.2f}% (all), < {100*ev['injection_recovery'][3]['f_lyc_95_pure_z185']:.2f}% (z>=1.85), Sigma_95 < {ev['injection_recovery'][3]['sigma_95_deg2']:.3f} deg^-2")
    print("  Internal Skydex dedup       : 0/2,009 overlaps (CLEAR)")
    print("PASS")
    return 0


if __name__ == "__main__":
    sys.exit(main())
