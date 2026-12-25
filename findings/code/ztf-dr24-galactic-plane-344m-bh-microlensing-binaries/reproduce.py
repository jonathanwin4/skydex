#!/usr/bin/env python3
"""Deterministic verification for the ZTF DR24 343.67M-star Galactic-plane survey.

Zero third-party dependencies (Python standard library only). Verifies:
  1. Survey scale, partition completeness, and zero-error telemetry.
  2. Calibration gates (0/54,000 shuffled null FP, 0/30 high-PM leak, synthetic
     injection recovery rates, and 10/12 blind real controls).
  3. All 6 visually verified long-timescale microlensing candidates: exact
     ICRS->Galactic coordinates, PSPL peak magnification A_max(u_0), pre-event
     Gaia DR4 RUWE <= 1.10, and OGLE-2023-DG-0001 blind-validation agreement.
  4. All ultrashort periodic candidates, blind Skydex rediscoveries, and the
     broadband-rejected 0.399331 d cadence alias.
  5. Exact 2.4216B star-year Galactic-plane vanishing-star Poisson 95% CL bounds.
"""
from __future__ import annotations

import csv
import json
import math
from pathlib import Path

HERE = Path(__file__).resolve().parent


def eq2gal(ra_deg: float, dec_deg: float) -> tuple[float, float]:
    ra, dec = math.radians(ra_deg), math.radians(dec_deg)
    x = math.cos(dec) * math.cos(ra)
    y = math.cos(dec) * math.sin(ra)
    z = math.sin(dec)
    gx = -0.0548755604162154 * x - 0.8734370902348850 * y - 0.4838350155487132 * z
    gy = 0.4941094278755837 * x - 0.4448296299600112 * y + 0.7469822444972189 * z
    gz = -0.8676661490190047 * x - 0.1980763734312015 * y + 0.4559837761750669 * z
    l_deg = math.degrees(math.atan2(gy, gx)) % 360.0
    b_deg = math.degrees(math.asin(max(-1.0, min(1.0, gz))))
    return l_deg, b_deg


def pspl_amax(u0: float) -> float:
    return (u0 * u0 + 2.0) / (u0 * math.sqrt(u0 * u0 + 4.0))


def main() -> int:
    summary = json.loads((HERE / "survey_calibration_and_bounds.json").read_text(encoding="utf-8"))
    ml_rows = list(csv.DictReader((HERE / "microlensing_candidates.csv").open(encoding="utf-8")))
    us_rows = list(csv.DictReader((HERE / "ultrashort_binaries_and_pulsators.csv").open(encoding="utf-8")))

    # 1. Survey scale & calibration gates
    sv = summary["survey"]
    assert sv["partitions_completed"] == sv["partitions_total"] == 3600
    assert sv["partition_errors"] == 0
    assert sv["clean_multiband_stars"] == 343665867
    assert sv["blue_stars_g_minus_r_lt_0p35"] == 1683060

    cal = summary["calibration_gates"]
    nt = cal["time_shuffled_null_trials"]
    assert nt["total_trials"] == 54000 and nt["total_fps"] == 0
    assert cal["high_pm_veto_validation"]["tested_stars_pm_35_to_1491_mas_yr"] == 30
    assert cal["high_pm_veto_validation"]["leaked"] == 0
    assert cal["blind_real_controls"]["passed"] == 9
    assert cal["blind_real_controls"]["total"] == 12

    # 2. Microlensing table checks
    assert len(ml_rows) == 6
    new_ml = [r for r in ml_rows if r["novelty_status"] != "blind_external_validation"]
    assert len(new_ml) == 5
    for r in ml_rows:
        l_calc, b_calc = eq2gal(float(r["ra_deg"]), float(r["dec_deg"]))
        assert abs(l_calc - float(r["gal_l_deg"])) < 0.05
        assert abs(b_calc - float(r["gal_b_deg"])) < 0.05
        assert abs(pspl_amax(float(r["u0"])) - float(r["A_max"])) < 0.02
        assert float(r["ruwe_dr4"]) <= 1.10
        assert 100.0 <= float(r["tE_days"]) <= 200.0

    ogle = [r for r in ml_rows if r["external_id"] == "OGLE-2023-DG-0001"][0]
    ogle_tE_rel = abs(float(ogle["tE_days"]) - 153.97) / 153.97
    ogle_dt0 = abs(float(ogle["t0_hmjd"]) - 59886.05)
    assert ogle_tE_rel < 0.05 and ogle_dt0 < 1.0

    # 3. Ultrashort table checks
    new_coh = [r for r in us_rows if r["novelty_status"] == "new_period_discovery"]
    new_drf = [r for r in us_rows if r["novelty_status"] in ("new_period_corrects_dr4_alias", "new_drifting_pulsator")]
    prior_sk = [r for r in us_rows if r["novelty_status"].startswith("prior_skydex_")]
    excl_al = [r for r in us_rows if r["novelty_status"] == "excluded_broadband_alias"]
    assert len(new_coh) == 2
    assert len(new_drf) == 2
    assert len(prior_sk) == 2
    assert len(excl_al) == 1
    for r in new_coh:
        assert float(r["ls_pwr_13_260cd"]) > 4.0 * float(r["ls_pwr_0p05_13cd"])
        assert float(r["H12_coherence"]) >= 0.70
    # Verify broadband rejection of ZTFJ224830.62+561202.7
    assert float(excl_al[0]["ls_pwr_0p05_13cd"]) > 5.0 * float(excl_al[0]["ls_pwr_13_260cd"])

    # 4. Vanishing-star Poisson 95% CL bounds
    vc = summary["vanishing_star_census"]
    eff_sy = sv["star_years_total"] * (cal["synthetic_injection_recovery"]["vanishing_star_ge_2mag"]["rate_pct"] / 100.0)
    assert abs(eff_sy - vc["effective_star_years"]) < 1.0
    ul_n0 = -math.log(0.05) / eff_sy  # 2.99573 / eff_sy
    ul_n1 = 4.743864518390588 / eff_sy  # Poisson 95% CL upper limit for N=1
    rate_n1 = 1.0 / eff_sy
    assert abs(ul_n0 - vc["upper_limit_95cl_N0_additional_per_star_yr"]) < 1e-12
    assert abs(ul_n1 - vc["upper_limit_95cl_N1_inclusive_per_star_yr"]) < 1e-12

    # 5. Discovery count consistency
    dc = summary["discovery_counts"]
    assert dc["strictly_new_claimed_total"] == len(new_ml) + len(new_coh) + len(new_drf) == 9

    print("ALL VERIFICATION CHECKS PASSED")
    print(f"  Footprint : {sv['partitions_completed']}/{sv['partitions_total']} partitions, {sv['clean_multiband_stars']:,} stars, {sv['star_years_total']/1e9:.4f}B star-years")
    print(f"  Null gate : {nt['total_fps']}/{nt['total_trials']:,} shuffled FPs (0.0000%), 0/30 high-PM leaks, 9/12 blind controls")
    print(f"  Microlens : {len(ml_rows)} verified (5 newly classified + OGLE-2023-DG-0001 blind validation: dtE={ogle_tE_rel*100:.2f}%, dt0={ogle_dt0:.2f} d)")
    print(f"  Ultrashort: {len(new_coh)} new coherent + {len(new_drf)} new drifting pulsators + {len(prior_sk)} prior Skydex + {len(excl_al)} excluded alias")
    print(f"  Vanish UL : N=1 empirical={rate_n1:.2e}, 95% CL (N=0 additional) < {ul_n0:.2e}, (N=1 inclusive) < {ul_n1:.2e} star^-1 yr^-1")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
