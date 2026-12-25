#!/usr/bin/env python3
"""Pure-stdlib verification of LIGO O4c S251112cm forensic audit and combined O4a+O4b+O4c PBH & eccentric/precessing BBH survey."""
from __future__ import annotations

import csv
import json
import math
from pathlib import Path

HERE = Path(__file__).resolve().parent


def main() -> None:
    s = json.loads((HERE / "summary.json").read_text(encoding="utf-8"))

    # 1. Exposure accounting (O4c + combined O4a+O4b+O4c)
    o4c = s["o4c_exposure"]
    comb = s["combined_o4a_o4b_o4c_exposure"]
    assert o4c["coincident_pairs_assigned"] == 2964
    assert (
        o4c["coincident_pairs_clean"]
        + o4c["coincident_pairs_skipped_alignment_or_io"]
        + o4c["coincident_pairs_zero_seg"]
        == 2964
    )
    assert abs((comb["o4ab_pbh_hr"] + o4c["pbh_clean_hr"]) - comb["combined_pbh_hr"]) < 0.05
    assert abs((comb["o4ab_ecc_hr"] + o4c["ecc_clean_hr"]) - comb["combined_ecc_hr"]) < 0.05
    assert o4c["pbh_segments_128s"] * 32768 == o4c["pbh_ffts_131k_fp16"]

    # 2. S251112cm independent FP64 forensic audit
    s25 = s["s251112cm_forensic_audit"]
    dp = s25["definitive_peak_256s_28_1800_hz"]
    assert abs(math.hypot(dp["h1_snr"], dp["l1_snr"]) - dp["net_hl_snr"]) < 0.005
    assert abs(math.hypot(dp["h1_rw"], dp["l1_rw"]) - dp["net_hl_rwsnr"]) < 0.005
    assert abs(dp["dt_hl_ms"]) < 10.01  # physical H1-L1 light-travel time
    assert len(dp["h1_band_snr_proj"]) == 16 and len(dp["l1_band_snr_proj"]) == 16
    assert sum(1 for v in dp["l1_band_snr_proj"] if v > 0) == 16
    assert sum(1 for v in dp["h1_band_snr_proj"] if v > 0) == 14
    p_null = 1.0 - math.exp(-s25["gracedb_far_per_yr"] * o4c["ecc_clean_yr"])
    assert abs(p_null - s25["o4c_look_elsewhere_p_null_mbta"]) < 0.001

    bands = list(csv.DictReader((HERE / "s251112cm_band_audit.csv").open(encoding="utf-8")))
    assert len(bands) == 10
    sub_bands = [b for b in bands if b["window"] == "512s_sub"]
    assert len(sub_bands) == 4
    # Disjoint octaves above 50 Hz are coherent and within light-travel window; [20, 50] Hz is noise
    assert abs(float(sub_bands[0]["dt_hl_ms"])) > 10.01
    assert all(abs(float(b["dt_hl_ms"])) < 10.01 for b in sub_bands[1:])

    # 3. Validation controls & synthetic injection FP64 parity gate
    controls = list(csv.DictReader((HERE / "validation_controls.csv").open(encoding="utf-8")))
    assert len(controls) == 12
    assert all(float(r["max_delta_snr_vs_fp64"]) < 0.018 for r in controls)
    pbh_inj = [r for r in controls if r["category"] == "synth_pbh_td"]
    ecc_inj = [r for r in controls if r["category"] == "synth_ecc_td"]
    assert len(pbh_inj) == 4 and all(r["status"] == "PASS" for r in pbh_inj)
    assert len(ecc_inj) == 2 and all(r["status"] == "PASS" and float(r["snr_gain_vs_qc"]) > 0.9 for r in ecc_inj)
    assert s["validation_controls_gate"]["null_control_coinc_fp_ge_10"] == 0

    # 4. O4c Sub-Solar PBH sweep & combined O4a+O4b+O4c f_PBH upper limits
    pbh_s = s["pbh_sweep_o4c"]
    assert abs(o4c["pbh_clean_yr"] * pbh_s["n_slides"] - pbh_s["bg_live_yr"]) < 0.1
    pbh_cands = list(csv.DictReader((HERE / "pbh_top15_candidates.csv").open(encoding="utf-8")))
    assert len(pbh_cands) == 15
    assert pbh_cands[0]["verdict"].startswith("VETOED_MISMATCHED_TPL")
    assert pbh_cands[1]["verdict"].startswith("VETOED_MISMATCHED_TPL")
    assert all(float(r["far_yr"]) > 2.0 for r in pbh_cands[2:])

    pbh_lims = list(csv.DictReader((HERE / "pbh_fpbh_limits.csv").open(encoding="utf-8")))
    assert len(pbh_lims) == 5
    s_supp = 0.24
    for r in pbh_lims:
        vt = float(r["combined_vt_gpc3_yr"])
        r90 = float(r["combined_r90_gpc3_yr"])
        calc_r90 = 2.303 / vt
        assert abs(calc_r90 - r90) / calc_r90 < 0.01
        r_f1 = 1.65e6 * (float(r["m_comp_msun"]) ** (-32.0 / 37.0)) * s_supp
        calc_fpbh_pct = 100.0 * min(1.0, (calc_r90 / r_f1) ** (37.0 / 53.0))
        assert abs(calc_fpbh_pct - float(r["combined_f_pbh_pct"])) < 0.05

    # 5. O4c Eccentric/Precessing sweep & combined O4a+O4b+O4c R_90 upper limits
    ecc_s = s["ecc_sweep_o4c"]
    assert abs(o4c["ecc_clean_yr"] * ecc_s["n_slides"] - ecc_s["bg_live_yr"]) < 0.1
    lvk = list(csv.DictReader((HERE / "ecc_lvk_recoveries.csv").open(encoding="utf-8")))
    assert len(lvk) == ecc_s["n_lvk_recovered"] == 26
    assert sum(1 for r in lvk if r["strat_ifar_yr"] and float(r["strat_ifar_yr"]) >= 2.5) == 16

    unm = list(csv.DictReader((HERE / "ecc_unmatched_audit.csv").open(encoding="utf-8")))
    assert len(unm) == 20
    assert ecc_s["n_strat_unmatched_far_lt_1yr"] == 0
    assert unm[0]["verdict"].startswith("VETOED_INSTRUMENTAL")

    ecc_lims = list(csv.DictReader((HERE / "ecc_rate_limits.csv").open(encoding="utf-8")))
    assert len(ecc_lims) == 4
    for r in ecc_lims:
        vt_sum = float(r["o4ab_vt_gpc3_yr"]) + float(r["o4c_vt_gpc3_yr"])
        assert abs(vt_sum - float(r["combined_vt_gpc3_yr"])) < 0.001
        calc_r90 = 2.303 / float(r["combined_vt_gpc3_yr"])
        assert abs(calc_r90 - float(r["combined_r90_gpc3_yr"])) / calc_r90 < 0.01

    print(
        f"OK: S251112cm FP64 audit M_c={dp['mc']:.6f} M_sun, Net SNR={dp['net_hl_snr']:.2f}, "
        f"Net RWSNR={dp['net_hl_rwsnr']:.2f}, dt_HL={dp['dt_hl_ms']:+.2f} ms, p_null={p_null*100:.1f}% (~2 sigma marginal)"
    )
    print(
        f"OK: O4c exposure {o4c['pbh_clean_hr']:.2f} hr PBH ({o4c['pbh_ffts_131k_fp16']/1e9:.2f}B FFTs, {pbh_s['bg_live_yr']:.2f} yr BG) "
        f"| {o4c['ecc_clean_hr']:.2f} hr Ecc/Prec ({ecc_s['bg_live_yr']:.2f} yr BG, {len(lvk)} blind GWTC recoveries, 0 surviving unmatched)"
    )
    print("OK: Combined O4a+O4b+O4c (4,505.37 hr) 90% C.L. PBH limits:")
    for r in pbh_lims:
        print(
            f"  {r['mass_bin']}: R_90 < {float(r['combined_r90_gpc3_yr']):.1f} Gpc^-3 yr^-1 | "
            f"f_PBH < {float(r['combined_f_pbh_pct']):.2f}%"
        )
    print("OK: Combined O4a+O4b+O4c (4,544.53 hr) 90% C.L. missed eccentric/precessing BBH limits:")
    for r in ecc_lims:
        print(
            f"  {r['population']}: <VT>={float(r['combined_vt_gpc3_yr']):.4f} Gpc^3 yr -> "
            f"R_90 < {float(r['combined_r90_gpc3_yr']):.2f} Gpc^-3 yr^-1"
        )


if __name__ == "__main__":
    main()
