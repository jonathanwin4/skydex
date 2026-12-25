#!/usr/bin/env python3
"""Deterministic verification script for the Gaia DR4 all-sky epoch astrometry and photometry survey."""
from __future__ import annotations

import csv
import json
import math
from pathlib import Path
import sys

HERE = Path(__file__).resolve().parent
REPO_ROOT = HERE.parents[2]
ASSETS_DIR = REPO_ROOT / "findings" / "assets" / "gaia-dr4-allsky-epoch-astrometry-photometry-survey"


def load_json(name: str) -> dict:
    return json.loads((HERE / name).read_text(encoding="utf-8"))


def load_csv(name: str) -> list[dict[str, str]]:
    with (HERE / name).open(encoding="utf-8", newline="") as fh:
        return list(csv.DictReader(fh))


def solve_companion_mass(f_m: float, m1: float) -> float:
    lo, hi = 0.0, 200.0
    for _ in range(60):
        mid = 0.5 * (lo + hi)
        if (mid ** 3) / ((m1 + mid) ** 2) < f_m:
            lo = mid
        else:
            hi = mid
    return 0.5 * (lo + hi)


def main() -> int:
    summary = load_json("survey_summary.json")
    dark = load_csv("verified_dark_companions.csv")
    eclipses = load_csv("verified_eclipsing_binaries.csv")
    controls = load_csv("blind_bh_controls.csv")

    cov = summary["archive_coverage"]
    assert cov["epoch_photometry_allsky"]["files_scanned"] == 33470
    assert cov["epoch_photometry_allsky"]["file_errors"] == 0
    assert cov["epoch_photometry_allsky"]["sources_total"] == 2751275248
    assert cov["epoch_photometry_allsky"]["compact_stars_swept"] == 1197281

    assert cov["epoch_astrometry_golden_sample_allsky"]["files_scanned"] == 12435
    assert cov["epoch_astrometry_golden_sample_allsky"]["file_errors"] == 0
    assert cov["epoch_astrometry_golden_sample_allsky"]["sources_total_g_lt_16"] == 77326234

    # Verify blind BH control counts
    gaia_bhs = [r for r in controls if r["name"].startswith("Gaia-BH")]
    in_win = [r for r in gaia_bhs if r["in_search_window"] == "true"]
    rec_win = [r for r in in_win if r["recovered"] == "true"]
    gt170 = [r for r in in_win if float(r["P_true_d"]) > 170.0]
    rec_gt170 = [r for r in gt170 if r["recovered"] == "true"]
    gt205 = [r for r in in_win if float(r["P_true_d"]) > 205.0]
    rec_gt205 = [r for r in gt205 if r["recovered"] == "true"]
    assert len(in_win) == 15 and len(rec_win) == 13, f"Expected 13/15 BH controls, got {len(rec_win)}/{len(in_win)}"
    assert len(gt170) == 13 and len(rec_gt170) == 13, "Expected 13/13 BH controls for P>170d"
    assert len(gt205) == 12 and len(rec_gt205) == 12, "Expected 12/12 BH controls for P>205d"

    openorbit = [r for r in controls if r["source_id"] == "1960994248163670912"][0]
    rel_err = abs(float(openorbit["P_rec_d"]) - float(openorbit["P_true_d"])) / float(openorbit["P_true_d"])
    assert rel_err < 0.0005, f"OpenOrbit BH 32 period error {rel_err:.5f} exceeds 0.05%"

    # Verify unpublished dark-companion orbits and Keplerian mass-function consistency
    unpub_dark = [r for r in dark if r["classification"].startswith("unpublished_")]
    assert len(unpub_dark) == 6, f"Expected 6 unpublished dark companions, got {len(unpub_dark)}"
    for row in unpub_dark:
        assert row["in_blackholeatlas_dec2026"] == "NO"
        p_yr = float(row["P_opt_d"]) / 365.25
        a0 = float(row["a0_mas"])
        plx = float(row["plx9_mas"])
        m1 = float(row["M1_ref_Msun"])
        f_m = ((a0 / plx) ** 3) / (p_yr ** 2)
        m2_check = solve_companion_mass(f_m, m1)
        m2_reported = float(row["M2_opt_Msun"])
        assert math.isfinite(m2_check) and m2_check > 1.5, f"Unphysical M2 for {row['source_id']}"
        assert float(row["s_orb"]) <= 1.05
        assert float(row["jk2_dchi2"]) >= 500.0
        assert abs(m2_check - m2_reported) / max(m2_check, m2_reported) < 0.30, (
            f"Mass-function check mismatch for {row['source_id']}: {m2_check:.2f} vs {m2_reported:.2f}"
        )

    # Verify headline metal-poor dark-companion candidate (DESI DR1 MWS [Fe/H] = -1.70)
    mp_cand = [r for r in unpub_dark if r["source_id"] == "4574055683941436288"][0]
    assert float(mp_cand["M1_ref_Msun"]) == 0.75
    assert float(mp_cand["M2_cetin95_Msun"]) == 2.26
    assert abs(float(mp_cand["rv_kms"]) - (-131.4)) <= 0.1
    f_m_mp = ((float(mp_cand["a0_mas"]) / float(mp_cand["plx9_mas"])) ** 3) / ((float(mp_cand["P_opt_d"]) / 365.25) ** 2)
    m2_075 = solve_companion_mass(f_m_mp, 0.75)
    m2_095 = solve_companion_mass(f_m_mp, 0.95)
    assert abs(m2_075 - float(mp_cand["M2_opt_Msun"])) < 0.02, f"Expected M2~4.52, got {m2_075:.3f}"
    assert 4.75 <= m2_095 <= 4.82, f"Expected M2(M1=0.95)~4.78, got {m2_095:.3f}"
    assert float(mp_cand["dchi2_scaled"]) > 10000.0
    assert int(mp_cand["n_nbrs_4arcsec"]) == 0

    # Verify multi-survey narrow eclipsing binary catalog
    uncat_wds = [r for r in eclipses if r["final_status"] == "uncataloged_wd_eclipser"]
    prior_wds = [r for r in eclipses if r["final_status"] == "prior_period_wd_eclipser"]
    corr_ebs = [r for r in eclipses if r["final_status"] == "period_corrected_field_eb"]
    known_wds = [r for r in eclipses if r["final_status"] == "known_wd_eb_recovery"]
    demoted = [r for r in eclipses if r["final_status"] == "demoted_aperiodic_alias"]
    assert len(uncat_wds) == 3
    assert len(prior_wds) == 1
    assert prior_wds[0]["source_id"] == "4409006786607484672"
    assert abs(float(prior_wds[0]["P_d"]) - 0.08530146) < 1e-7
    assert len(corr_ebs) == 2
    assert len(known_wds) == 5
    assert len(demoted) == 3

    for row in eclipses:
        dur_calc = float(row["P_d"]) * 1440.0 * float(row["duty_width"])
        dur_tab = float(row["eclipse_duration_min"])
        assert abs(dur_calc - dur_tab) <= 0.11, f"Duration mismatch for {row['source_id']}"

    assert summary["controls_and_null_calibration"]["photometry_joint_gaia_ztf_controls"]["production_shuffled_time_null_pass"] == 0
    assert summary["controls_and_null_calibration"]["photometry_joint_gaia_ztf_controls"]["production_shuffled_time_null_trials"] == 98

    # Verify all published figures exist and satisfy the 150 KB image limit
    webps = sorted(ASSETS_DIR.glob("*.webp"))
    assert len(webps) == 13, f"Expected 13 WebP figures, found {len(webps)}"
    for wp in webps:
        sz = wp.stat().st_size
        assert sz <= 150 * 1024, f"{wp.name} exceeds 150 KB ({sz} bytes)"

    print(
        f"ALL CHECKS PASSED: {cov['epoch_photometry_allsky']['sources_total']:,} epoch-photometry sources, "
        f"{cov['epoch_astrometry_golden_sample_allsky']['sources_total_g_lt_16']:,} epoch-astrometry sources, "
        f"13/15 (13/13 P>170d; 12/12 P>205d) blind BH controls + OpenOrbit BH 32 ({rel_err*100:.3f}% period error), "
        f"6 unpublished dark companions (4574055683941436288 M2={m2_075:.2f}-{m2_095:.2f} Msun, floor >=2.26 Msun), "
        f"3 uncataloged eclipsing WDs + 1 prior-period WD eclipse (4409006786607484672 at P=2.047 hr; PR 2340), "
        f"2 period-corrected EBs, 0/98 joint shuffled nulls, {len(webps)} WebP plates <= 150 KB."
    )
    return 0


if __name__ == "__main__":
    sys.exit(main())
