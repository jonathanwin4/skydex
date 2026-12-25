#!/usr/bin/env python3
"""Pure-stdlib verification of Roman LMC 2-minute microlensing Ellis wormhole & PBH survey."""
import csv
import json
from pathlib import Path

HERE = Path(__file__).resolve().parent
POIS_95_K0 = 2.995732273553991
POIS_95_K1 = 4.743864518390599


def main() -> None:
    s = json.loads((HERE / "summary.json").read_text())
    p1 = s["phase1_audit"]
    p2 = s["phase2_ultrashort_sweep"]

    # Phase 1: 8-candidate competing-model Ellis & 1/r^3 audit
    cands = list(csv.DictReader((HERE / "candidates_ellis_audit.csv").open()))
    assert len(cands) == 8
    assert p1["n_candidates_audited"] == 8
    assert all(float(r["lnB_fs_ellis_vs_fspl"]) < 0.0 for r in cands)
    assert all(float(r["lnB_fs_1r3_vs_fspl"]) < 0.0 for r in cands)
    assert p1["n_prefer_fs_ellis"] == 0 and p1["n_prefer_fs_1r3"] == 0

    r1 = cands[0]
    assert r1["candidate_id"] == "WFI04_49789"
    dchi2_r1_ellis = float(r1["chi2_fs_ellis"]) - float(r1["chi2_fspl"])
    assert abs(dchi2_r1_ellis - 17.647) < 0.05
    assert abs(float(r1["lnB_fs_ellis_vs_fspl"]) - (-11.1)) < 0.05
    assert float(r1["chi2_gengauss"]) < float(r1["chi2_fspl"])

    # Erratum (2026-12-23): verify exact breakdown (1 excluded, 5 disfavored, 2 inconclusive)
    n_excluded = sum(1 for r in cands if float(r["lnB_fs_ellis_vs_fspl"]) <= -10.0)
    n_disfavored = sum(1 for r in cands if -10.0 < float(r["lnB_fs_ellis_vs_fspl"]) <= -2.0)
    n_inconclusive = sum(1 for r in cands if float(r["lnB_fs_ellis_vs_fspl"]) > -2.0)
    assert (n_excluded, n_disfavored, n_inconclusive) == (1, 5, 2)
    lower_ellis_chi2 = [r["candidate_id"] for r in cands if float(r["chi2_fs_ellis"]) < float(r["chi2_fspl"])]
    assert lower_ellis_chi2 == ["WFI09_86508", "WFI05_12522", "WFI02_15694"]
    r6, r7 = cands[5], cands[6]
    assert float(r6["lnB_fspl_vs_const"]) < 1.0 and float(r7["lnB_fspl_vs_const"]) < 1.0

    # Phase 1: 256-trial real-noise synthetic injection confusion matrix
    inj = list(csv.DictReader((HERE / "injection_confusion_matrix.csv").open()))
    assert len(inj) == 4
    assert sum(int(r["n_trials"]) for r in inj) == 256
    inj_by_cls = {r["true_lens_class"]: r for r in inj}
    assert int(inj_by_cls["PSPL"]["ellis_pref_dbic_gt6"]) == 0
    assert int(inj_by_cls["FSPL"]["ellis_pref_dbic_gt6"]) == 0
    assert float(inj_by_cls["PS_Ellis"]["ellis_pref_dbic_gt10_pct"]) == 100.0
    assert abs(float(inj_by_cls["FS_Ellis"]["ellis_pref_dbic_gt10_pct"]) - 98.4) < 0.1

    # Phase 2: 18-detector ultra-short sweep & calibrated limits
    assert p2["n_searched_nov29"] + p2["n_searched_nov17"] == p2["n_searched_total_lcs"]
    assert p2["n_searched_total_lcs"] == 2648243
    assert p2["n_surv_shuf_false_alarms"] == 0
    assert p2["n_surv_inv_dimmings"] == 198
    assert p2["n_surv_real_ultrashort_lt2hr"] == 0
    assert p2["n_surv_real_broad_gt4hr"] == 1
    assert p2["broad_unconfirmed_survivor"]["designation"] == "WFI02 85144"

    lims = list(csv.DictReader((HERE / "ultrashort_pbh_limits.csv").open()))
    assert len(lims) == 11
    assert sum(int(r["ntrials"]) * 3 for r in lims) == 9504
    e_nov29 = float(p2["star_years_nov29"])
    for r in lims:
        eps_f = float(r["eps_FSPL_LMC"])
        eps_e = float(r["eps_Ellis"])
        if eps_f > 0:
            calc_r0_f = POIS_95_K0 / (e_nov29 * eps_f)
            assert abs(calc_r0_f - float(r["rate_ul95_k0_FSPL_per_star_yr"])) / calc_r0_f < 0.005
            if r["rate_ul95_k1_FSPL_per_star_yr"]:
                calc_r1_f = POIS_95_K1 / (e_nov29 * eps_f)
                assert abs(calc_r1_f - float(r["rate_ul95_k1_FSPL_per_star_yr"])) / calc_r1_f < 0.005
        if eps_e > 0:
            calc_r0_e = POIS_95_K0 / (e_nov29 * eps_e)
            assert abs(calc_r0_e - float(r["rate_ul95_k0_Ellis_per_star_yr"])) / calc_r0_e < 0.005

    print(
        f"OK: Phase 1 audited {len(cands)}/8 Roman LMC candidates (0/8 favor Ellis; "
        f"{n_excluded} excluded [R1 ln B = {float(r1['lnB_fs_ellis_vs_fspl']):.2f}], "
        f"{n_disfavored} disfavored, {n_inconclusive} inconclusive; lower FS_Ellis chi2 on {len(lower_ellis_chi2)}/8)"
    )
    print(
        "OK: 256 real-noise injections verified (0.0% false Ellis on 0/128 PSPL+FSPL; "
        "100.0% PS_Ellis and 98.4% FS_Ellis recovery at dBIC > 10)"
    )
    print(
        f"OK: Phase 2 swept {p2['n_searched_total_lcs']:,} light curves ({p2['star_years_total']:.1f} star-yr; "
        f"0 shuffled FPs, 198 inverted dimmings, 0 new ultra-short events)"
    )
    for r in lims[:6]:
        print(
            f"  t_E={float(r['tE_min']):4.1f} min (M~{float(r['approx_M_msun']):.1e} M_sun): "
            f"eps_FSPL={float(r['eps_FSPL_LMC']):.3f}, "
            f"rate95(k=0)={float(r['rate_ul95_k0_FSPL_per_star_yr']):.2e} star^-1 yr^-1, "
            f"f95_FSPL(k=0/k=1)={100*float(r['f_ul95_k0_FSPL']):.1f}%/{100*float(r['f_ul95_k1_FSPL']):.1f}%"
        )


if __name__ == "__main__":
    main()
