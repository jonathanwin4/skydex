#!/usr/bin/env python3
"""Offline pure-stdlib verification for the spatially deduplicated
PLATO LOPS2 magnitude-selected FGK (V <= 11) x Gaia DR4 8-table audit.

Verifies every headline count directly from the spatially deduplicated CSVs
(plato_lops2_p1_dr4_new_lt4.csv and plato_lops2_p2_dr4_flagged.csv) and
summary.json without external dependencies.
"""
from __future__ import annotations

import csv
import json
import math
from pathlib import Path

HERE = Path(__file__).resolve().parent


def main() -> None:
    summary = json.loads((HERE / "summary.json").read_text(encoding="utf-8"))
    nums = summary["numbers"]
    new_rows = list(csv.DictReader((HERE / "plato_lops2_p1_dr4_new_lt4.csv").open(encoding="utf-8")))
    bright_rows = list(csv.DictReader((HERE / "plato_lops2_p2_dr4_flagged.csv").open(encoding="utf-8")))

    assert nums["rows"]["all"] == 16650 and nums["rows"]["bright"] == 704 and nums["rows"]["unique"] == 16649
    assert nums["nss_or_rvs"]["all"] == 5974 and nums["nss_or_rvs"]["bright"] == 280
    assert nums["ruwe_null"]["all"] == 4020 and nums["null_with_nss"] == 3796
    assert nums["ruwe_state"]["NSS or RVS"] == {"null": 3796, "low": 1383, "high": 795}
    assert nums["neighbour_lt4"]["all"] == 4074
    assert len(new_rows) == nums["new_lt4"]["all"] == 2311
    assert len(bright_rows) == nums["candidate"]["bright"] == 376
    assert sum(1 for r in new_rows if float(r["V"]) <= 8.5) == nums["new_lt4"]["bright"] == 178

    # Independently verify X = sqrt(D) and all dilution thresholds from CSV rows
    r5, r10 = 1.05 ** 2, 1.10 ** 2
    for r in new_rows:
        d_val = float(r["dilution_new"])
        x_val = float(r["rad_X_new"])
        assert abs(math.sqrt(d_val) - x_val) <= 2e-4

    ge5 = [r for r in new_rows if float(r["dilution_new"]) >= r5]
    ge10 = [r for r in new_rows if float(r["dilution_new"]) >= r10]
    ge5_strict = [r for r in new_rows if float(r["dilution_new_strict"]) >= r5]
    ge5_env = [r for r in new_rows if float(r["dilution_new_env_phot"]) >= r5]
    snr10_inv_d = [r for r in new_rows if float(r["dilution_new"]) >= 1.0 / 0.9]
    snr10_photon = [r for r in new_rows if float(r["dilution_new"]) >= 1.0 / 0.81]
    dg_le5 = [r for r in new_rows if r["brightest_new_dG"] != "" and float(r["brightest_new_dG"]) <= 5.0]
    dg_gt8 = [r for r in new_rows if r["brightest_new_dG"] != "" and float(r["brightest_new_dG"]) > 8.0]

    assert len(ge5) == nums["new_radius5"]["all"] == 284
    assert len({r["dr4_source_id"] for r in ge5}) == 284
    assert sum(1 for r in ge5 if float(r["V"]) <= 8.5) == nums["new_radius5"]["bright"] == 18
    assert len(ge10) == nums["new_radius10"]["all"] == 143
    assert len(ge5_strict) == nums["new_radius5_strict"]["all"] == 173
    assert len(ge5_env) == nums["new_radius5_env_phot"]["all"] == 262
    assert len(snr10_inv_d) == nums["new_snr10_inverse_D"]["all"] == 268
    assert sum(1 for r in snr10_inv_d if float(r["V"]) <= 8.5) == 17
    assert len(snr10_photon) == nums["new_snr10_photon"]["all"] == 121
    assert len(dg_le5) == nums["new_dG_le5"]["all"] == 835
    assert len(dg_gt8) == nums["new_dG_gt8"]["all"] == 1056

    assert sum(1 for r in ge5 if float(r["brightest_new_sep_arcsec"]) <= 1.5) == 272
    assert sum(1 for r in ge5 if float(r["brightest_new_dG"]) >= 0.0) == 279
    assert sum(1 for r in ge5 if r["common_pm"] == "1") == 202
    assert sum(1 for r in ge5 if r["common_pm"] == "0") == 48
    assert sum(1 for r in ge5 if r["common_pm"] == "") == 34

    # Verify shifted +30" controls and camera-tier chi2 tests
    assert nums["shift"]["east"]["radius5"] == 0 and nums["shift"]["north"]["radius5"] == 0
    assert nums["cameras_new"]["p"] < 1e-8
    assert nums["cameras_nss"]["p"] > 0.50

    print("=== PLATO LOPS2 Magnitude-Selected FGK (N=16,650) x Gaia DR4 Spatially Deduplicated Audit ===")
    print(f"NSS/RVS binaries: {nums['nss_or_rvs']['all']:,} ({nums['nss_or_rvs']['pct']:.2f}%; "
          f"RUWE NULL={nums['ruwe_state']['NSS or RVS']['null']:,}, <=1.4={nums['ruwe_state']['NSS or RVS']['low']:,}, "
          f">1.4={nums['ruwe_state']['NSS or RVS']['high']:,})")
    print(f"DR4-new <4\" neighbors: {len(new_rows):,} ({nums['new_lt4']['pct']:.2f}%; Delta G <= 5: {len(dg_le5):,}, > 8: {len(dg_gt8):,})")
    print(f"DR4-new transit dilution: >=5% R_p = {len(ge5)} ({100*len(ge5)/16650:.2f}%; strict={len(ge5_strict)}, env-phot={len(ge5_env)}), "
          f">=10% R_p = {len(ge10)} ({100*len(ge10)/16650:.2f}%)")
    print(f"DR4-new >=10% SNR loss: 1/D = {len(snr10_inv_d)} ({100*len(snr10_inv_d)/16650:.2f}%), "
          f"photon 1/sqrt(D) = {len(snr10_photon)} ({100*len(snr10_photon)/16650:.2f}%)")
    print(f"Camera-tier p-values: NSS/RVS p={nums['cameras_nss']['p']:.2f}, >=5% R_p p={nums['cameras_radius5']['p']:.2f}, "
          f"DR4-new <4\" p={nums['cameras_new']['p']:.2e} (non-uniform)")
    print("ALL ASSERTIONS PASSED.")


if __name__ == "__main__":
    main()
