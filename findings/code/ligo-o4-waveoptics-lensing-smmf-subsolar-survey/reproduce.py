#!/usr/bin/env python3
"""Pure-stdlib verification of the LIGO O4a+O4b+O4c wave-optics/millilensing search,
GW231123_135430 precession-mimicry resolution, and 3-factor SMMF 1.05M-template
full-spin sub-solar PBH sweep.
"""
from __future__ import annotations

import csv
import json
import math
from pathlib import Path

HERE = Path(__file__).resolve().parent


def read_csv(name: str) -> list[dict[str, str]]:
    with (HERE / name).open(encoding="utf-8", newline="") as f:
        return list(csv.DictReader(f))


def main() -> None:
    s = json.loads((HERE / "summary.json").read_text(encoding="utf-8"))
    ls = s["lensing_survey"]
    sm = s["smmf_subsolar_survey"]

    # 1. Wave-optics & 2-image millilensing calibration gate
    cal = read_csv("lensing_calibration.csv")
    wo_inj = [r for r in cal if r["category"] == "wave_optics_injection"]
    m2_inj = [r for r in cal if r["category"] == "two_image_injection"]
    nulls = [r for r in cal if r["category"] == "unlensed_real_o4_null"]
    host = [r for r in cal if r["category"] == "real_host_control"]
    assert len(wo_inj) == 7 and all(float(r["lnB_wo"]) > 9.0 for r in wo_inj)
    assert len(m2_inj) == 4 and all(float(r["lnB_2img"]) > 12.0 for r in m2_inj)
    assert len(nulls) == 24
    assert max(float(r["lnB_wo"]) for r in nulls) <= 1.20
    assert max(float(r["lnB_2img"]) for r in nulls) <= 0.90
    assert len(host) == 1 and float(host[0]["lnB_wo"]) < 0.0

    # 2. Full O4a+O4b+O4c 353-BBH lensing catalog & optical-depth bounds
    cat = read_csv("lensing_o4_all353_catalog.csv")
    assert len(cat) == ls["n_analyzed"] == 353
    assert ls["n_analyzed"] + ls["n_dq_skipped"] == ls["n_public_h1l1_4khz"] == 372
    assert sum(ls["counts_by_run"].values()) == 353
    assert ls["n_confirmed_lensed"] == 0
    assert sum(1 for r in cat if r["verdict"] == "RESOLVED_PRECESSION_MIMIC_OPT_XPHM") == 1
    assert sum(1 for r in cat if r["verdict"] == "VETOED_PRECESSION_HM_DEGENERACY") == 1

    opt = read_csv("lensing_optical_depth_bounds.csv")
    assert len(opt) == 40
    peak_row = max(opt, key=lambda r: float(r["tau_total"]))
    assert abs(float(peak_row["tau_total"]) - ls["peak_optical_depth"]["tau_total"]) < 0.001
    assert abs(float(peak_row["ml_msun"]) - ls["peak_optical_depth"]["ml_msun"]) < 2.0
    for r in opt:
        neff = int(r["n_eff_events"])
        if neff > 0:
            calc_u90 = min(100.0, 100.0 * 2.302585 / neff)
            assert abs(calc_u90 - float(r["ulens_90_pct"])) < 0.02
    min_u90 = min(float(r["ulens_90_pct"]) for r in opt)
    assert abs(min_u90 - 1.61) < 0.02

    # 3. GW231123_135430 precession-mimicry resolution
    gw = read_csv("gw231123_precession_audit.csv")
    assert len(gw) == 4
    gwr = ls["gw231123_resolution"]
    ll_xas = float(gw[0]["peak_ll"])
    ll_wo = float(gw[2]["peak_ll"])
    ll_opt = float(gw[3]["peak_ll"])
    assert abs((ll_wo - ll_xas) - gwr["aligned_wo_dlnL"]) < 0.01
    assert abs((ll_opt - ll_xas) - gwr["opt_10d_xphm_dlnL_vs_xas"]) < 0.01
    assert (ll_wo - ll_opt) < 0.70
    assert abs(float(gw[3]["residual_lnB_wo"]) - 1.076) < 0.01
    assert float(gw[3]["residual_lnB_wo_h1"]) < 0.0

    # 4. 3-Factor SMMF GPU throughput & 4/4 spinning TD injection FP64 parity
    val = read_csv("smmf_validation_and_benchmark.csv")
    bm_rows = [r for r in val if r["entry_type"] == "gpu_benchmark"]
    inj_rows = [r for r in val if r["entry_type"] == "spinning_td_injection"]
    assert len(bm_rows) == 3 and len(inj_rows) == 4
    assert sm["benchmark_speedup_1m_x"] > 30.0 and sm["benchmark_speedup_2m_x"] > 35.0
    max_fp64_err = max(
        max(float(r["h1_delta_snr_fp64"]), float(r["l1_delta_snr_fp64"]))
        for r in inj_rows
    )
    assert abs(max_fp64_err - sm["max_fp64_snr_err_sigma"]) < 1e-4
    assert max_fp64_err < 0.05

    # 5. Full O4a+O4b+O4c 1.05M-template sweep, time-slides, & FP64 vetoes
    run_hr_sum = sum(sm["run_clean_hr"].values())
    assert abs(run_hr_sum - sm["total_clean_hr"]) < 0.05
    calc_tpl_hr_b = sm["total_clean_hr"] * sm["n_templates"] / 1e9
    assert abs(calc_tpl_hr_b - sm["total_template_hours_billions"]) < 0.005
    assert abs(sm["total_live_yr"] * sm["n_slides"] - sm["bg_live_yr"]) < 0.05
    assert sm["n_surviving_candidates"] == 0

    top10 = read_csv("smmf_top10_vetted_candidates.csv")
    assert len(top10) == 10
    assert all(r["verdict"] == "VETOED_MISMATCHED_NOISE_COINC" for r in top10)
    assert all(float(r["fp64_same_tpl_net_rw"]) < 9.0 for r in top10)

    # 6. S251112cm deep 27,380-template full-spin audit
    s25v = read_csv("s251112cm_fullspin_valley.csv")
    assert len(s25v) == 37
    peak_s25 = max(s25v, key=lambda r: float(r["snr_net"]))
    assert abs(float(peak_s25["chi"]) - 0.05) < 1e-6
    assert abs(float(peak_s25["snr_net"]) - sm["s251112cm_fullspin_audit"]["net_snr"]) < 0.01
    hi_spin_max = max(float(r["snr_net"]) for r in s25v if abs(float(r["chi"])) >= 0.30)
    assert hi_spin_max <= 6.06

    # 7. Expanded 90% C.L. full-spin sub-solar PBH dark-matter limits
    lims = read_csv("smmf_fullspin_fpbh_limits.csv")
    assert len(lims) == 6
    s_supp = 0.24
    for r in lims:
        vt = float(r["vt_gpc3_yr"])
        r90 = float(r["r90_gpc3_yr"])
        calc_r90 = 2.302585 / vt
        assert abs(calc_r90 - r90) / calc_r90 < 0.005
        r_f1 = 1.6e6 * (float(r["m_rep_msun"]) ** (-32.0 / 37.0)) * s_supp
        calc_fpbh_pct = 100.0 * min(1.0, (calc_r90 / r_f1) ** (37.0 / 53.0))
        assert abs(calc_fpbh_pct - float(r["fpbh_90_pct"])) < 0.05

    print(
        f"OK: Lensing O4a+O4b+O4c ({len(cat)}/372 BBHs, 7/7 WO + 4/4 2-img inj PASS, 24/24 nulls <= +1.19): "
        f"0/353 confirmed lensed; peak tau_tot={float(peak_row['tau_total']):.3f} at {float(peak_row['ml_msun']):.0f} M_sun; "
        f"u_lens,90% < {min_u90:.2f}%"
    )
    print(
        f"OK: GW231123_135430 precession mimicry resolved: XAS LL={ll_xas:.2f} -> 10D Opt-XPHM LL={ll_opt:.2f} "
        f"(dlnL=+{ll_opt - ll_xas:.2f}, residual ln B_WO={gwr['residual_lnB_wo']:+.2f})"
    )
    print(
        f"OK: 3-Factor SMMF ({sm['n_templates']:,} tpl, {sm['benchmark_speedup_1m_x']:.2f}x-{sm['benchmark_speedup_2m_x']:.2f}x speedup, "
        f"max |dSNR_FP64|={max_fp64_err:.4f} sigma): {sm['total_clean_hr']:.2f} hr ({sm['total_template_hours_billions']:.3f}B tpl-hr), "
        f"{sm['bg_live_yr']:.2f} yr BG, 10/10 top coincidences vetoed by FP64"
    )
    print("OK: Full-spin (|chi|<=0.90, q>=0.13) 90% C.L. f_PBH upper limits:")
    for r in lims:
        print(f"  {r['mass_bin']} (m_rep={r['m_rep_msun']} M_sun): f_PBH < {float(r['fpbh_90_pct']):.2f}%")


if __name__ == "__main__":
    main()
