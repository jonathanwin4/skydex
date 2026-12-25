#!/usr/bin/env python3
"""Offline verification of the 22.5-year HST-ACS (2004) to Roman Commissioning (2026)
COSMOS proper-motion catalog, blind Gaia DR4 controls, 3-epoch population classification,
prior-catalog provenance audit, and visual cutout verification ledger.

Pure Python standard library; no network access required.
"""
from __future__ import annotations

import csv
import json
import math
import statistics
from collections import Counter
from pathlib import Path

HERE = Path(__file__).resolve().parent


def fval(s: str) -> float | None:
    if s is None or s.strip() == "":
        return None
    v = float(s)
    return v if math.isfinite(v) else None


def mad_rms(vals: list[float]) -> float:
    med = statistics.median(vals)
    return 1.4826 * statistics.median([abs(x - med) for x in vals])


def pearson_r(xs: list[float], ys: list[float]) -> float:
    mx = sum(xs) / len(xs)
    my = sum(ys) / len(ys)
    num = sum((x - mx) * (y - my) for x, y in zip(xs, ys))
    den = math.sqrt(sum((x - mx) ** 2 for x in xs) * sum((y - my) ** 2 for y in ys))
    return num / den


def main() -> int:
    summary = json.loads((HERE / "summary.json").read_text(encoding="utf-8"))

    # 1. Baseline & astrometric frame calibration checks
    assert summary["epoch_hst"] == 2004.35
    assert summary["epoch_roman"] == 2026.84
    assert abs(summary["baseline_yr"] - 22.49) < 1e-6
    assert summary["n_hst_in_footprint"] == 1002020
    assert summary["n_roman_unique_sources"] == 885197
    assert summary["n_roman_multi_det"] == 246557
    assert summary["n_compact_galaxies_matched"] == 10552
    assert summary["holdout_galaxies_n"] == 5276
    assert summary["mode1_catalog_n"] == 9832
    assert summary["mode1_below_gaia_n"] == 9046

    # 2. Independent recomputation of blind Gaia DR4 positive controls
    with (HERE / "gaia_dr4_blind_controls.csv").open(newline="", encoding="utf-8") as fh:
        gc_rows = list(csv.DictReader(fh))
    assert len(gc_rows) == 315, f"Expected 315 Gaia DR4 controls, got {len(gc_rows)}"

    pmra = [float(r["pmra"]) for r in gc_rows]
    pmdec = [float(r["pmdec"]) for r in gc_rows]
    g_pmra = [float(r["gaia_pmra"]) for r in gc_rows]
    g_pmdec = [float(r["gaia_pmdec"]) for r in gc_rows]
    d_ra = [a - b for a, b in zip(pmra, g_pmra)]
    d_dec = [a - b for a, b in zip(pmdec, g_pmdec)]

    med_ra, med_dec = statistics.median(d_ra), statistics.median(d_dec)
    rms_ra, rms_dec = mad_rms(d_ra), mad_rms(d_dec)
    r_ra, r_dec = pearson_r(pmra, g_pmra), pearson_r(pmdec, g_pmdec)

    assert abs(med_ra - summary["gaia_blind_bias_masyr"][0]) < 1e-3
    assert abs(med_dec - summary["gaia_blind_bias_masyr"][1]) < 1e-3
    assert abs(rms_ra - summary["gaia_blind_mad_rms_masyr"][0]) < 1e-3
    assert abs(rms_dec - summary["gaia_blind_mad_rms_masyr"][1]) < 1e-3
    assert abs(r_ra - summary["gaia_blind_pearson_r"][0]) < 1e-4
    assert abs(r_dec - summary["gaia_blind_pearson_r"][1]) < 1e-4

    # 3. 3-epoch wide shifted-sky null purity check
    nulls = summary["three_epoch_wide_shifted_sky_null_counts"]
    assert nulls == [0, 1, 1, 2]
    null_mean = sum(nulls) / len(nulls)
    purity = 1.0 - null_mean / summary["three_epoch_wide_confirmed_n"]
    assert abs(null_mean - 1.0) < 1e-9
    assert abs(purity - 0.998358) < 1e-5

    # 4. Exact population reclassification & provenance audit on all 658 3-epoch movers
    with (HERE / "cosmos_3epoch_confirmed_movers.csv").open(newline="", encoding="utf-8") as fh:
        movers = list(csv.DictReader(fh))
    assert len(movers) == 658, f"Expected 658 movers, got {len(movers)}"

    cls_all = Counter()
    cls_below = Counter()
    cls_strict_new = Counter()
    cls_bulk_only = Counter()
    cls_prior = Counter()

    for r in movers:
        i814 = float(r["i814"])
        h_i = float(r["H_I"])
        c_i158 = fval(r["i814_m_f158"])
        c_62158 = fval(r["f062_m_f158"])
        c_gi = fval(r["g_m_i"])
        c_iks = fval(r["i_m_Ks"])

        is_wd = (
            h_i >= 19.0
            and (c_i158 if c_i158 is not None else 99.0) <= 0.85
            and (c_iks if c_iks is not None else 0.0) <= 0.60
            and (c_gi if c_gi is not None else 0.0) <= 2.0
            and i814 >= 20.0
        )
        is_bd = (
            (not is_wd)
            and i814 >= 21.0
            and (
                (c_i158 if c_i158 is not None else -99.0) >= 1.65
                or (
                    (c_62158 if c_62158 is not None else -99.0) >= 3.2
                    and (c_iks if c_iks is not None else -99.0) >= 1.2
                )
                or (
                    (c_gi if c_gi is not None else -99.0) >= 4.0
                    and (c_iks if c_iks is not None else -99.0) >= 1.4
                )
            )
        )
        is_hsd = (not is_wd) and (not is_bd) and h_i >= 18.0 and i814 >= 20.0
        reclass = (
            "HALO_WD"
            if is_wd
            else ("COLD_BD" if is_bd else ("HALO_SUBDWARF" if is_hsd else "DISK_STAR"))
        )
        assert reclass == r["final_class"], f"Reclassification mismatch for rom_id={r['rom_id']}"

        cls_all[reclass] += 1
        if r["in_gaia"] == "False":
            cls_below[reclass] += 1
            prov = r["skydex_provenance"]
            if prov == "new_to_skydex":
                cls_strict_new[reclass] += 1
            elif prov == "prior_pmcao_bulk_only":
                cls_bulk_only[reclass] += 1
            else:
                cls_prior[reclass] += 1

    assert cls_all == Counter({"HALO_WD": 50, "COLD_BD": 66, "HALO_SUBDWARF": 204, "DISK_STAR": 338})
    assert cls_below == Counter({"HALO_WD": 49, "COLD_BD": 66, "HALO_SUBDWARF": 203, "DISK_STAR": 211})
    assert sum(cls_below.values()) == 529
    assert cls_strict_new == Counter({"HALO_WD": 29, "COLD_BD": 36, "HALO_SUBDWARF": 100, "DISK_STAR": 102})
    assert sum(cls_strict_new.values()) == 267
    assert sum(cls_bulk_only.values()) == 230
    assert sum(cls_prior.values()) == 32

    # 5. Visually verified showcase cutout table audit
    with (HERE / "cosmos_crown_jewels_verified.csv").open(newline="", encoding="utf-8") as fh:
        cj = list(csv.DictReader(fh))
    assert len(cj) == 16
    by_tag = {r["tag"]: r for r in cj}
    passed = [r for r in cj if r["cutout_status"] == "PASS_crisp_single_source_jump"]
    flagged = [r for r in cj if r["cutout_status"] != "PASS_crisp_single_source_jump"]
    assert len(passed) == 15
    assert [r["tag"] for r in flagged] == ["HWD-5"]

    dthetas = [float(r["dtheta_arcsec"]) for r in cj]
    assert abs(min(dthetas) - 0.7682) < 1e-3
    assert abs(max(dthetas) - 2.4215) < 1e-3

    # Verify spotlighted objects
    assert abs(float(by_tag["HWD-1"]["pm_tot"]) - 107.6688) < 1e-2
    assert abs(float(by_tag["HWD-1"]["dtheta_arcsec"]) - 2.4215) < 1e-3
    assert by_tag["HWD-1"]["skydex_provenance"] == "prior_pmcao_candidate"

    assert abs(float(by_tag["CBD-3"]["i814"]) - 25.4826) < 1e-2
    assert by_tag["CBD-3"]["mag_f062"] == ""
    assert abs(float(by_tag["CBD-3"]["mag_f158"]) - 21.5096) < 1e-2
    assert abs(float(by_tag["CBD-3"]["i814_m_f158"]) - 3.9729) < 1e-2
    assert abs(float(by_tag["CBD-3"]["pm_tot"]) - 42.3477) < 1e-2
    assert by_tag["CBD-3"]["skydex_provenance"] == "prior_pmcao_candidate"

    for new_tag in ("HWD-3", "HWD-4", "HWD-5", "HWD-8", "CBD-2"):
        assert by_tag[new_tag]["skydex_provenance"] == "new_to_skydex"
    assert by_tag["CBD-4"]["skydex_provenance"] == "prior_pmcao_bulk_only"

    print("=== HST-ACS (2004) -> Roman Commissioning (2026) COSMOS PM Catalog Verification ===")
    print(f"Baseline: {summary['epoch_hst']} -> {summary['epoch_roman']} ({summary['baseline_yr']:.2f} yr)")
    print(f"Sources: {summary['n_hst_in_footprint']:,} HST ACS F814W vs {summary['n_roman_unique_sources']:,} Roman L4 ({summary['n_roman_multi_det']:,} multi-det)")
    print(f"Held-out compact galaxies (N={summary['holdout_galaxies_n']:,}): bias=({summary['holdout_galaxies_bias_masyr'][0]:+.4f}, {summary['holdout_galaxies_bias_masyr'][1]:+.4f}) mas/yr, MAD-RMS=({summary['holdout_galaxies_mad_rms_masyr'][0]:.4f}, {summary['holdout_galaxies_mad_rms_masyr'][1]:.4f}) mas/yr")
    print(f"Blind Gaia DR4 controls (N={len(gc_rows)}): r=({r_ra:.5f}, {r_dec:.5f}), bias=({med_ra:+.4f}, {med_dec:+.4f}) mas/yr, MAD-RMS=({rms_ra:.4f}, {rms_dec:.4f}) mas/yr")
    print(f"3-epoch wide shifted-sky null: {summary['three_epoch_wide_confirmed_n']} real vs mean {null_mean:.2f} {nulls} -> {100*purity:.2f}% empirical purity")
    print(f"3-epoch confirmed movers: {len(movers)} total ({sum(cls_below.values())} strictly below Gaia DR4)")
    for cls in ("HALO_WD", "COLD_BD", "HALO_SUBDWARF", "DISK_STAR"):
        print(
            f"  {cls:14s}: total={cls_all[cls]:3d} | below_gaia={cls_below[cls]:3d} | "
            f"strictly_new_to_skydex={cls_strict_new[cls]:3d} | prior_bulk_only={cls_bulk_only[cls]:3d} | prior_listed={cls_prior[cls]:2d}"
        )
    print(f"Visual cutout audit: {len(passed)}/{len(cj)} crisp single-source jumps ({min(dthetas):.3f}\"-{max(dthetas):.3f}\"); chip-gap flagged: {[r['tag'] for r in flagged]}")
    print("ALL CHECKS PASSED.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
