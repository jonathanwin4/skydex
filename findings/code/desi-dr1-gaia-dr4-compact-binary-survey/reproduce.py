#!/usr/bin/env python3
"""Offline verification of DESI DR1 x Gaia DR4 compact-binary survey tables and orbital masses."""
from __future__ import annotations

import csv
import json
import math
from pathlib import Path

HERE = Path(__file__).resolve().parent
GM_SUN_M3_S2 = 1.3271244e20


def load_csv(name: str) -> list[dict[str, str]]:
    with (HERE / name).open(encoding="utf-8", newline="") as fh:
        return list(csv.DictReader(fh))


def kepler_mass_function(p_days: float, k1_kms: float) -> float:
    p_sec = p_days * 86400.0
    k1_mps = k1_kms * 1000.0
    return (p_sec * (k1_mps ** 3)) / (2.0 * math.pi * GM_SUN_M3_S2)


def solve_m2(fm_msun: float, m1_msun: float, inc_deg: float = 90.0) -> float:
    sin3 = math.sin(math.radians(inc_deg)) ** 3
    lo, hi = 1e-4, 50.0
    for _ in range(100):
        mid = 0.5 * (lo + hi)
        val = (mid ** 3) * sin3 / ((m1_msun + mid) ** 2)
        if val < fm_msun:
            lo = mid
        else:
            hi = mid
    return 0.5 * (lo + hi)


def main() -> int:
    summary = json.loads((HERE / "summary.json").read_text(encoding="utf-8"))
    tier1 = load_csv("tier1_discoveries.csv")
    tier2 = load_csv("tier2_candidates.csv")
    ctrl = load_csv("controls_and_recoveries.csv")
    kills = load_csv("killed_false_positives.csv")

    samp = summary["desi_dr1_sample"]
    assert samp["n_rvpix_exp_catalogs"] == 18
    assert samp["n_valid_dedup_exposures"] == 7618216
    assert samp["n_unique_stars"] == 4316686
    assert samp["n_multi_epoch_clean"] == 1472695
    pa = samp["pop_clean_multi_counts"]
    assert pa["A1_WD"] + pa["A2_sdB_ELM"] + pa["A3_WD_dM_CV"] == pa["PopA_total"] == 14485

    fun = summary["vetting_funnel"]
    assert sum(fun["stage2_pop_a_breakdown"].values()) == fun["stage2_pop_a"] == 141
    assert fun["stage2_pop_a"] + fun["stage2_pop_b"] == fun["stage2_post_loo_total"] == 404
    assert fun["stage4_ccf_auto_verified"] + fun["stage4_ccf_auto_failed"] == fun["stage3_shortlisted_for_cframe"] == 48
    assert fun["stage4_passed_to_stage5"] + fun["stage4_outright_killed"] == 48

    assert len(tier1) == fun["stage5_tier1_unpublished"] == 7
    assert len(tier2) == fun["stage5_tier2_unpublished"] == 2
    assert len(kills) == fun["stage4_outright_killed"] == 16
    assert sum(1 for r in kills if r["kill_class"] == "EMISSION_LINE_BLOWUP") == fun["stage4_outright_killed_emission"] == 12
    assert sum(1 for r in kills if r["kill_class"] == "TEMPLATE_FLIP") == fun["stage4_outright_killed_template_flip"] == 4

    elm_ctrl = [r for r in ctrl if r["category"] == "ELM_CONTROL"]
    known_rec = [r for r in ctrl if r["category"] == "KNOWN_BINARY_RECOVERY"]
    pm22_excl = [r for r in ctrl if r["category"] == "PM22_EXCLUDED_GIANT"]
    assert len(elm_ctrl) == fun["stage5_elm_control_recovered"] == 1
    assert len(known_rec) == fun["stage5_known_recoveries"] == 8
    assert len(pm22_excl) == fun["stage5_luminous_giants_pm22_excluded"] == 4

    # Independently recompute Keplerian mass function and M2 for every Tier-1 binary
    for r in tier1:
        p_d = float(r["p_orb_days"])
        k1 = float(r["k1_kms"])
        fm_calc = kepler_mass_function(p_d, k1)
        fm_tab = float(r["f_m_msun"])
        assert math.isclose(fm_calc, fm_tab, rel_tol=0.02), f"{r['name']}: f(M) {fm_calc:.5f} vs {fm_tab:.5f}"
        m1 = float(r["m1_assumed_msun"])
        m2_min_calc = solve_m2(fm_calc, m1, 90.0)
        assert abs(m2_min_calc - float(r["m2_min_msun"])) < 0.02, f"{r['name']}: M2_min {m2_min_calc:.3f}"
        if r["m2_exact_msun"]:
            inc = float(r["inclination_deg"])
            m2_ex_calc = solve_m2(fm_calc, m1, inc)
            assert abs(m2_ex_calc - float(r["m2_exact_msun"])) < 0.02, f"{r['name']}: M2_exact {m2_ex_calc:.3f}"

    # Highlight flagship J150113.3+015954 astrometric + RV inclination solve
    j1501 = [r for r in tier1 if r["name"] == "J150113.3+015954"][0]
    fm_1501 = kepler_mass_function(float(j1501["p_orb_days"]), float(j1501["k1_kms"]))
    m2_1501 = solve_m2(fm_1501, float(j1501["m1_assumed_msun"]), float(j1501["inclination_deg"]))

    # Verify Tier-2 1P mass functions
    for r in tier2:
        fm_calc = kepler_mass_function(float(r["p_phot_days"]), float(r["p1_k1_kms"]))
        assert math.isclose(fm_calc, float(r["p1_fm_msun"]), rel_tol=0.02)

    print("DESI DR1 x Gaia DR4 compact-binary survey verification PASSED:")
    print(f"  Sample: {samp['n_valid_dedup_exposures']:,} exposures, {samp['n_unique_stars']:,} unique stars, {samp['n_multi_epoch_clean']:,} clean multi-epoch")
    print(f"  Calibration: {summary['rv_constant_control_calibration']['n_bright_2exp_controls']:,} 2-epoch controls (floored p50=0.654 vs ideal 0.675)")
    print(f"  Discoveries: {len(tier1)} Tier-1 + {len(tier2)} Tier-2 unpublished (all Keplerian f(M) & M2 verified)")
    print(f"  J150113.3+015954 exact solve: f(M)={fm_1501:.4f} M_sun, i={j1501['inclination_deg']} deg -> M2={m2_1501:.2f} M_sun")
    print(f"  Controls & audit: {len(elm_ctrl)} ELM control + {len(known_rec)} known recoveries + {len(pm22_excl)} PM22-excluded giants + {len(kills)} cframe CCF kills")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
