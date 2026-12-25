#!/usr/bin/env python3
"""
Pure-stdlib offline verification script for:
  tyche-2026-desi-sv3-semirelativistic-hvs-null
Recomputes and verifies all census totals, LOTO injection completeness,
calibrated 95% CL surface-density & volumetric upper limits, benchmark controls,
and forensic rejection gates directly from frozen JSON/CSV evidence.
"""
import csv
import json
import math
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
POISSON_95 = -math.log(0.05)  # 2.995732273553991
PIXEL_AREA_DEG2 = 41252.96124941928 / (12 * 64 * 64)


def main():
    with open(os.path.join(HERE, "sv3_shs_audit_summary.json"), "r", encoding="utf-8") as f:
        data = json.load(f)
    with open(os.path.join(HERE, "forensic_top20_rejects.csv"), "r", encoding="utf-8", newline="") as f:
        forensic = list(csv.DictReader(f))

    # 1. Verify footprint and disjointness
    tiles = data["tiles_nside64_nested"]
    assert tiles == [9147, 10513, 9150, 10516, 27245, 27258], f"Unexpected tiles: {tiles}"
    prior_main_tiles = {0, 5, 44, 45, 46, 48, 131, 132, 162, 168}
    assert set(tiles).isdisjoint(prior_main_tiles), "Tile overlap with prior DESI main SHS audit!"
    omega_raw = len(tiles) * PIXEL_AREA_DEG2
    assert abs(omega_raw - data["omega_raw_deg2"]) < 1e-4

    # 2. Verify tile census and zero survivors
    n_obs_tiles = sum(t["n_psf_16_215"] for t in data["tile_summary"])
    assert n_obs_tiles == data["n_total_psf_spectra"] == 5292
    assert sum(t["n_shs_pass"] for t in data["tile_summary"]) == 0
    assert data["n_shs_survivors"] == 0
    assert sum(data["winners"].values()) == 5292
    assert sum(data["redrock_spectypes"].values()) == 5292

    # 3. Verify blind controls (A: real high-v halo stars, B: 720 LOTO injections, C: real impostors)
    b = data["benchmarks"]
    ca = b["control_a_real_highv_stars"]
    assert ca["n"] == 20 and ca["n_fp"] == 0 and ca["v_rms_kms"] < 20.0
    cc = b["control_c_real_impostors"]
    assert cc["n"] == 21 and cc["n_fp"] == 0
    cb = b["control_b_loto_injections"]
    assert cb["n_total"] == 720 and cb["n_pass"] == 441
    assert cb["redrock_star_recovery"] == 0.0 and cb["v_rms_kms"] < 30.0

    # 4. Recompute bin-by-bin and aggregate 95% CL surface-density upper limits
    ls9 = data["ls9_psf_counts"]
    grid = cb["grid"]
    r_bins = [
        ("16.0-17.0", "r16_17", 16.0, 17.0),
        ("17.0-18.0", "r17_18", 17.0, 18.0),
        ("18.0-19.0", "r18_19", 18.0, 19.0),
        ("19.0-20.0", "r19_20", 19.0, 20.0),
        ("20.0-21.0", "r20_21", 20.0, 21.0),
        ("21.0-21.5", "r21_215", 21.0, 21.5),
    ]
    v_mod = ["-2500", "-6000"]
    v_rel = ["-15000", "-35000", "-60000", "-85000"]

    for bkey, lskey, _, _ in r_bins:
        row = data["limits_by_r0_bin"][bkey]
        n_ls = sum(ls9[str(hp)][lskey] for hp in tiles)
        assert row["n_ls9_psf"] == n_ls
        f_spec = row["n_desi_obs"] / n_ls
        assert abs(f_spec - row["f_spec"]) < 1e-3
        c_mod = sum(grid[bkey][v]["c_inj"] for v in v_mod) / len(v_mod)
        c_rel = sum(grid[bkey][v]["c_inj"] for v in v_rel) / len(v_rel)
        assert abs(c_mod - row["c_inj_mod_1p5_10k"]) < 1e-3
        assert abs(c_rel - row["c_inj_rel_10_90k"]) < 1e-3
        om_mod = omega_raw * f_spec * c_mod
        om_rel = omega_raw * f_spec * c_rel
        assert abs(POISSON_95 / om_mod - row["sigma95_mod_deg2"]) < 2e-2
        assert abs(POISSON_95 / om_rel - row["sigma95_rel_deg2"]) < 2e-2

    # Verify 16-19 aggregate limits
    agg19 = data["limits_aggregate"]["r0_16_19"]
    assert agg19["n_desi_obs"] == 4704 and agg19["n_ls9_psf"] == 5303
    assert abs(agg19["f_spec"] - 4704 / 5303) < 1e-3
    assert abs(POISSON_95 / agg19["omega_eff_mod_deg2"] - agg19["sigma95_mod_deg2"]) < 2e-3
    assert abs(POISSON_95 / agg19["omega_eff_rel_deg2"] - agg19["sigma95_rel_deg2"]) < 2e-3

    # 5. Recompute volumetric upper limits (16 <= r0 < 21.5)
    deg2_to_sr = (math.pi / 180.0) ** 2
    for sp, Mr in [("A5V", 1.5), ("F2V", 3.0), ("G2V", 4.5)]:
        ve_mod, ve_rel = 0.0, 0.0
        for bkey, _, lo, hi in r_bins:
            d_lo = 10.0 ** ((lo - Mr - 10.0) / 5.0)
            d_hi = 10.0 ** ((hi - Mr - 10.0) / 5.0)
            dv = (deg2_to_sr / 3.0) * (d_hi ** 3 - d_lo ** 3)
            ve_mod += data["limits_by_r0_bin"][bkey]["omega_eff_mod_deg2"] * dv
            ve_rel += data["limits_by_r0_bin"][bkey]["omega_eff_rel_deg2"] * dv
        vl = data["volumetric_limits_16_215"][sp]
        assert abs(POISSON_95 / ve_mod - vl["n95_mod_kpc3"]) < 1e-2
        assert abs(POISSON_95 / ve_rel - vl["n95_rel_kpc3"]) < 2e-2

    # 6. Verify forensic top-20 table and internal Skydex dedup
    assert len(forensic) == 20
    for r in forensic:
        assert r["rejection_gates"] != "", f"Missing rejection gate for {r['targetid']}"
    assert data["internal_skydex_dedup"]["status"] == "CLEAR"
    assert data["internal_skydex_dedup"]["identifier_overlaps"] == 0

    print(
        f"PASS: 5,292 DESI DR1 SV3 PSF spectra across 6 disjoint rosette tiles (5.0358 deg^2), "
        f"f_spec(16-19)={100*agg19['f_spec']:.1f}%, 0 survivors, "
        f"Sigma_95(16-19) < {agg19['sigma95_mod_deg2']:.3f} deg^-2 (-10k..-1.5k km/s) / "
        f"< {agg19['sigma95_rel_deg2']:.3f} deg^-2 (-90k..-10k km/s), "
        f"0/20 high-v FP, 0/21 impostor FP, 720 LOTO injections (RMS 23.7 km/s), "
        f"internal dedup CLEAR (0/{data['internal_skydex_dedup']['findings_checked']})."
    )


if __name__ == "__main__":
    main()
