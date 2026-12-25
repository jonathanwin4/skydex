#!/usr/bin/env python3
"""Offline verification of the JWST NIRSpec DJA v4.4 [O III] auroral-wing and LSF survey tables."""
from __future__ import annotations

import csv
import json
import pathlib

HERE = pathlib.Path(__file__).resolve().parent


def main() -> None:
    s = json.loads((HERE / "summary.json").read_text(encoding="utf-8"))
    assert s["g235m_total"] + s["g395m_total"] == s["total_medium_grating_spectra"] == 21606
    cs = s["counts_summary"]
    assert cs["pre_eligible_manifest"] == 1220
    assert cs["sn5007_ge_30_exact"] == 1175
    assert cs["pass_wing_all_spectra"] == 128
    assert cs["pass_wing_unique_sky"] == 120
    assert cs["pass_wing_unique_lens"] == 102
    assert cs["multi_exposure_wing_groups"] == 15

    pop = {r["subset"]: r for r in csv.DictReader((HERE / "population_subsets.csv").open(encoding="utf-8"))}
    nlr = pop["nlr_only"]
    dr = float(nlr["selfcal_hg_delta_r"])
    err = float(nlr["selfcal_hg_err"])
    ul95 = dr + 1.96 * err
    assert abs(ul95 - s["nlr_core_weighted_mean"]["nlr_ul95_delta_r"]) < 0.0002
    assert float(nlr["global_p10_z_analytic"]) > 4.0
    assert float(nlr["selfcal_hg_z_analytic"]) < 1.0
    assert float(pop["g395m_nom"]["global_p10_z_analytic"]) > 4.5
    assert float(pop["g395m_nom"]["selfcal_hg_z_analytic"]) < 1.0

    top10 = list(csv.DictReader((HERE / "top10_audit.csv").open(encoding="utf-8")))
    assert len(top10) == 10
    nlr_ge3 = [r for r in top10 if r["is_blr_agn"] == "False" and float(r["selfcal_z"]) >= 3.0]
    blr_ge3 = [r for r in top10 if r["is_blr_agn"] == "True" and float(r["selfcal_z"]) >= 3.0]
    assert len(nlr_ge3) == 0
    assert len(blr_ge3) == 2

    # RXC J2248-ID two-program collapse check
    rxc_rows = [r for r in top10 if "9223_41948" in r["file"] or "2478_3" in r["file"]]
    assert len(rxc_rows) == 2
    for r in rxc_rows:
        assert float(r["f_lsf_hgamma"]) > 1.19
        assert float(r["selfcal_dchi2_scaled"]) < 0.6

    ci = list(csv.DictReader((HERE / "controls_and_injections.csv").open(encoding="utf-8")))
    ctrls = [r for r in ci if r["kind"] == "smacs0723_control"]
    injs = [r for r in ci if r["kind"] == "synthetic_injection"]
    assert len(ctrls) == 3
    assert len(injs) == 9
    assert sum(int(r["n_total"]) for r in injs) == 1008
    null_injs = [r for r in injs if float(r["contrast_inj"]) == 1.0]
    null_fp = sum(int(r["n_z_ge_3"]) for r in null_injs)
    null_n = sum(int(r["n_total"]) for r in null_injs)
    assert null_fp == 1 and null_n == 336

    pb = s["fp64_parity_benchmark"]
    assert pb["max_rel_err_unit_floor"] < 1e-12
    assert pb["identical_ge9_decisions"] is True

    print(
        f"OK: {s['total_medium_grating_spectra']:,} DJA v4.4 spectra -> {cs['pass_wing_unique_lens']} unique lens-grouped "
        f"wing galaxies ({nlr['n_well_conditioned']} well-conditioned NLR)"
    )
    print(
        f"OK: Global p10 LSF spurious NLR Z=+{float(nlr['global_p10_z_analytic']):.2f} -> Hgamma-calibrated "
        f"DeltaR={dr:+.5f} +/- {err:.5f} (Z=+{float(nlr['selfcal_hg_z_analytic']):.2f}, 95% UL < +{ul95:.4f})"
    )
    print(f"OK: 0/15 multi-exp replications, 0 NLR >=3 sigma, 2 unreplicated BLR AGN, {null_fp}/{null_n} injection null FPR, FP64 parity {pb['max_rel_err_unit_floor']:.2e}")


if __name__ == "__main__":
    main()
