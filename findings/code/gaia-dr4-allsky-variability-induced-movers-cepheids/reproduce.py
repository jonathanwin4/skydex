#!/usr/bin/env python3
"""Offline pure-stdlib verification for the all-sky Gaia DR4 VIM & Cepheid binary survey."""
from __future__ import annotations

import csv
import json
import math
import statistics
from collections import Counter
from pathlib import Path

HERE = Path(__file__).resolve().parent


def load_csv(name: str) -> list[dict[str, str]]:
    with open(HERE / name, newline="", encoding="utf-8") as fh:
        return list(csv.DictReader(fh))


def pearson_r(xs: list[float], ys: list[float]) -> float:
    mx = statistics.fmean(xs)
    my = statistics.fmean(ys)
    num = sum((x - mx) * (y - my) for x, y in zip(xs, ys))
    dx = math.sqrt(sum((x - mx) ** 2 for x in xs))
    dy = math.sqrt(sum((y - my) ** 2 for y in ys))
    return num / (dx * dy)


def verify_gold_gates(rows: list[dict[str, str]], label: str) -> None:
    for r in rows:
        sid = r["source_id"]
        assert int(r["is_known_vim"]) == 0, f"{label} {sid} unexpectedly in nss_vim_fl"
        assert float(r["S_vim"]) >= 60.0, f"{label} {sid} failed G1 S_vim"
        assert float(r["psi_spread"]) >= 0.20, f"{label} {sid} failed G1 psi_spread"
        assert float(r["D_amp"]) >= 3.0 * abs(float(r["c_al"])), f"{label} {sid} failed G1 |D|>=3|c_AL|"
        assert float(r["S_vim_col"]) >= 40.0, f"{label} {sid} failed G2 S_vim_col"
        assert float(r["S_vim_scan"]) >= 40.0, f"{label} {sid} failed G3 S_vim_scan"
        assert float(r["S_vim_loo2"]) >= 35.0, f"{label} {sid} failed G4 S_vim_loo2"
        assert float(r["frac_mp"]) < 0.08, f"{label} {sid} failed G5 frac_mp"
        assert float(r["frac_bl"]) < 0.08, f"{label} {sid} failed G5 frac_bl"
        assert float(r["frac_gate_chg"]) < 0.10, f"{label} {sid} failed G5 frac_gate_chg"
        assert float(r["f_amp_rob"]) >= 0.05, f"{label} {sid} failed G5 f_amp_rob"
        assert float(r["D_snr"]) >= 7.0, f"{label} {sid} failed G5 D_snr"
        assert float(r["D_amp"]) <= 150.0, f"{label} {sid} failed G5 D_amp"


def main() -> None:
    summary = json.loads((HERE / "survey_summary.json").read_text(encoding="utf-8"))
    vet = load_csv("top_vetted_gold_vims_267.csv")
    ceps = load_csv("gold_cepheid_vims_50.csv")
    crown = load_csv("crown_jewels_6.csv")

    verify_gold_gates(vet, "top_vetted_gold_vims_267")
    verify_gold_gates(ceps, "gold_cepheid_vims_50")
    verify_gold_gates(crown, "crown_jewels_6")

    # 1. Verify all-sky production, blind controls, null rate, and veto funnel
    sky = summary["all_sky_stats"]
    ctrl = summary["blind_nss_vim_fl_controls"]
    fun = summary["veto_funnel"]
    cep_meta = summary["cepheid_audit"]
    flan = summary["flanagan_2026_crossmatch"]
    nb = summary["top_vetted_neighbor_audit"]

    assert sky["n_regions_done"] == 1788
    assert sky["n_a_files"] == 12435 and sky["n_p_files"] == 33470
    assert sky["n_a_err"] == 0 and sky["n_p_err"] == 0
    assert sky["n_stars_astro"] == 77326234
    assert sky["n_stars_matched"] == 76415831
    assert sky["n_stars_var"] == 36056231

    null_fp = sky["n_null_fullveto"] / sky["n_null_tested"]
    assert sky["n_null_fullveto"] == 4 and sky["n_null_tested"] == 1445497
    assert abs(null_fp - 2.7672e-6) < 1e-9

    assert ctrl["n_published_total"] == 3775 and ctrl["n_seen_in_golden_sample"] == 3775
    assert ctrl["rec_S25"] == 3170 and abs(100.0 * ctrl["rec_S25"] / 3775 - 83.97) < 0.02
    assert ctrl["vimf_n"] == 2841 and abs(ctrl["vimf_rec_S25_pct"] - 87.61) < 0.02
    assert ctrl["vimf_r_ra"] == 0.99768 and ctrl["vimf_r_dec"] == 0.99893
    assert ctrl["vimf_mad_mas"] == [0.068, 0.062]

    expansion_ratio = fun["n_pass_G5_GOLD_ALL"] / ctrl["n_published_total"]
    assert fun["n_pass_G5_GOLD_ALL"] == 21387
    assert abs(expansion_ratio - 5.6654) < 1e-3
    g3_reject_pct = 100.0 * (1.0 - fun["n_pass_G3_scan_harmonic_veto"] / fun["n_pass_G2_bprp_col_veto"])

    # 2. Recompute neighbor-audit statistics directly from top_vetted_gold_vims_267.csv
    assert len(vet) == 267
    n_matched = sum(1 for r in vet if r["gaia_dr4_matched"] == "True")
    n_iso_1p5 = sum(1 for r in vet if int(r["gaia_n_nb_1p5as"]) == 0)
    n_iso_3 = sum(1 for r in vet if int(r["gaia_n_nb_3as"]) == 0)
    assert n_matched == nb["gaia_dr4_self_matched"] == 267
    assert n_iso_1p5 == nb["gaia_dr4_zero_nb_1p5as"] == 254
    assert n_iso_3 == nb["gaia_dr4_zero_nb_3as"] == 202

    iso_rows = [r for r in vet if int(r["gaia_n_nb_3as"]) == 0]
    ruwes = [float(r["ruwe_dr4"]) for r in iso_rows if r["ruwe_dr4"] != ""]
    ipds = [float(r["ipd_mp_dr4"]) for r in iso_rows if r["ipd_mp_dr4"] != ""]
    med_ruwe = statistics.median(ruwes)
    med_ipd = statistics.median(ipds)
    assert abs(med_ruwe - nb["median_ruwe_zero_nb_3as"]) < 0.01
    assert med_ipd == 0.0

    cls_counts = Counter(r["best_class_name"] for r in iso_rows)
    assert dict(cls_counts) == nb["vari_classes_unresolved_zero_nb"]

    ps1_q = [r for r in vet if r["ps1_queried"] == "True"]
    ps1_iso = [r for r in ps1_q if int(r["ps1_n_nb_3as"]) == 0]
    ps1_both = [r for r in ps1_q if int(r["ps1_n_nb_3as"]) == 0 and int(r["gaia_n_nb_3as"]) == 0]
    assert len(ps1_q) == 36 and len(ps1_iso) == 20 and len(ps1_both) == 18

    # 3. Recompute Cepheid & Flanagan (2026) cross-match statistics from gold_cepheid_vims_50.csv
    assert len(ceps) == 50
    cep_d = [float(r["D_amp"]) for r in ceps]
    cep_cal = [abs(float(r["c_al"])) for r in ceps]
    cep_ratio = [float(r["D_over_cal"]) for r in ceps]
    assert abs(statistics.median(cep_d) - cep_meta["cepheid_gold_median_D_mas"]) < 0.002
    assert abs(statistics.median(cep_cal) - cep_meta["cepheid_gold_median_cal_mas"]) < 0.002
    assert abs(statistics.median(cep_ratio) - cep_meta["cepheid_gold_median_D_over_cal"]) < 0.02

    cep_iso_1p5 = sum(1 for r in ceps if int(r["gaia_n_nb_1p5as"]) == 0)
    cep_iso_3 = sum(1 for r in ceps if int(r["gaia_n_nb_3as"]) == 0)
    assert cep_iso_1p5 == 42 and cep_iso_3 == 24

    ov = [r for r in ceps if r["in_flanagan_2026"] == "True"]
    strictly_new = [r for r in ceps if r["in_flanagan_2026"] == "False"]
    assert len(ov) == flan["n_overlapping_flanagan_2026"] == 38
    assert len(strictly_new) == flan["n_strictly_new_cepheids"] == 12
    ov_r = pearson_r([float(r["D_amp"]) for r in ov], [float(r["flanagan_2026_slide_mas"]) for r in ov])
    ov_diffs = [abs(float(r["D_amp"]) - float(r["flanagan_2026_slide_mas"])) for r in ov]
    ov_med = statistics.median(ov_diffs)
    ov_mad = 1.4826 * ov_med
    assert abs(ov_r - flan["overlap_amplitude_pearson_r"]) < 1e-4
    assert abs(ov_med - flan["overlap_median_abs_diff_mas"]) < 0.002
    assert abs(ov_mad - flan["overlap_mad_mas"]) < 0.002
    new_iso_1p5 = sum(1 for r in strictly_new if int(r["gaia_n_nb_1p5as"]) == 0)
    new_iso_3 = sum(1 for r in strictly_new if int(r["gaia_n_nb_3as"]) == 0)
    assert new_iso_1p5 == 8 and new_iso_3 == 4

    # 4. Verify all 6 visually inspected Crown Jewels
    assert len(crown) == 6
    for r in crown:
        assert int(r["gaia_n_nb_3as"]) == 0
        assert float(r["D_over_cal"]) >= 40.0

    print("=== Gaia DR4 All-Sky VIM & Cepheid Survey Verification: PASS ===")
    print(f"Sky coverage:    {sky['n_regions_done']}/1,788 regions | {sky['n_a_files']:,} astro + {sky['n_p_files']:,} phot files (0 errors)")
    print(f"Stars analyzed:  {sky['n_stars_astro']:,} total | {sky['n_stars_matched']:,} matched | {sky['n_stars_var']:,} variable")
    print(f"Blind controls:  {ctrl['rec_S25']}/{ctrl['n_seen_in_golden_sample']} ({ctrl['rec_S25_pct']:.2f}% overall; {ctrl['vimf_rec_S25_pct']:.2f}% VIMF)")
    print(f"VIMF accuracy:   r_ra={ctrl['vimf_r_ra']:.5f}, r_dec={ctrl['vimf_r_dec']:.5f}, MAD={ctrl['vimf_mad_mas']} mas")
    print(f"Shuffled null:   {sky['n_null_fullveto']}/{sky['n_null_tested']:,} = {null_fp:.2e} ({sky['null_gold_fp_pct']:.6f}%)")
    print(f"Gold VIM yield:  {fun['n_pass_G5_GOLD_ALL']:,} ({expansion_ratio:.2f}x nss_vim_fl; G3 harmonic veto cut {g3_reject_pct:.1f}%)")
    print(f"Neighbor audit:  {n_iso_1p5}/267 ({100*n_iso_1p5/267:.1f}%) <1.5\" | {n_iso_3}/267 ({100*n_iso_3/267:.1f}%) <3.0\" | med RUWE={med_ruwe:.2f}, IPD_MP={med_ipd:.1f}%")
    print(f"Vari classes:    {dict(cls_counts)}")
    print(f"PS1 DR2 subset:  {len(ps1_q)}/154 queried (118 MAST rate-limited) | {len(ps1_iso)}/{len(ps1_q)} 0 PS1 nb | {len(ps1_both)}/{len(ps1_q)} 0 Gaia+PS1")
    print(f"Cepheid VIMs:    50 non-nss_vim_fl ({cep_iso_1p5}/50 <1.5\", {cep_iso_3}/50 <3.0\", med |D|={statistics.median(cep_d):.3f} mas, |D|/|c_AL|={statistics.median(cep_ratio):.2f})")
    print(f"Flanagan 2026:   38/50 independent confirmations (r={ov_r:.5f}, med|diff|={ov_med:.3f} mas, MAD={ov_mad:.3f} mas) + 12 strictly new ({new_iso_1p5}/12 <1.5\", {new_iso_3}/12 <3.0\")")
    print("Crown jewels (all 0 Gaia DR4 neighbors < 3.0\"):")
    for r in crown:
        tag = r["crown_tag"]
        prior = "Flanagan 2026 confirm" if r["in_flanagan_2026"] == "True" else "New"
        print(f"  {tag:14s} {r['source_id']:20s} G={float(r['g_mag']):5.2f} |D|={float(r['D_amp']):5.2f} mas c_AL={float(r['c_al']):+5.2f} |D|/|c_AL|={float(r['D_over_cal']):6.1f}x RUWE={float(r['ruwe_dr4']):5.2f} [{prior}]")


if __name__ == "__main__":
    main()
