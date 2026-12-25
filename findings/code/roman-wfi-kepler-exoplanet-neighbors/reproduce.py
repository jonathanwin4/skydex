#!/usr/bin/env python3
"""Offline verification of all headline metrics for roman-wfi-kepler-exoplanet-neighbors."""
from __future__ import annotations

import csv
import json
import math
import pathlib
import statistics
from collections import Counter

HERE = pathlib.Path(__file__).resolve().parent


def load_csv(name: str) -> list[dict[str, str]]:
    with (HERE / name).open(encoding="utf-8", newline="") as fh:
        return list(csv.DictReader(fh))


def finite_float(val: str | None) -> float | None:
    if val is None or val == "":
        return None
    x = float(val)
    return x if math.isfinite(x) else None


def main() -> int:
    summary = json.loads((HERE / "summary.json").read_text(encoding="utf-8"))
    vrows = load_csv("verified_neighbors_final_vetted.csv")
    prows = load_csv("planet_dilution_impact.csv")
    crows = load_csv("l2_host_contrast_curves.csv")

    # 1. Verify full catalog and clean-core counts
    assert len(vrows) == 1532, f"expected 1532 verified neighbors, got {len(vrows)}"
    assert len({r["kepid"] for r in vrows}) == 1004
    assert len(crows) == 3248, f"expected 3248 scored hosts, got {len(crows)}"
    assert len(prows) == 1297, f"expected 1297 affected KOIs, got {len(prows)}"

    sat_risk_total = sum(1 for r in vrows if r["sat_wing_risk"] == "True")
    sat_risk_sub1 = sum(
        1 for r in vrows if r["sat_wing_risk"] == "True" and float(r["sep_arcsec"]) < 1.0
    )
    assert sat_risk_total == 56 and sat_risk_sub1 == 16

    clean_lt3 = [r for r in vrows if r["clean_core_lt3"] == "True"]
    clean_lt3_prov = Counter(r["provenance"] for r in clean_lt3)
    assert len(clean_lt3) == 920
    assert clean_lt3_prov["NEW_ROMAN_DISCOVERY"] == 608
    assert clean_lt3_prov["KNOWN_AO_LIT"] == 235
    assert clean_lt3_prov["KNOWN_GAIA_DR3"] == 77

    clean_sub1 = [r for r in clean_lt3 if float(r["sep_arcsec"]) < 1.0]
    clean_sub1_prov = Counter(r["provenance"] for r in clean_sub1)
    assert len(clean_sub1) == 120
    assert clean_sub1_prov["NEW_ROMAN_DISCOVERY"] == 86
    assert clean_sub1_prov["KNOWN_AO_LIT"] == 30
    assert clean_sub1_prov["KNOWN_GAIA_DR3"] == 4

    clean_new_sub1 = [r for r in clean_sub1 if r["provenance"] == "NEW_ROMAN_DISCOVERY"]
    clean_new_sub1_gold = sum(1 for r in clean_new_sub1 if r["gold"] == "True")
    assert clean_new_sub1_gold == 66

    conf_sub1 = [r for r in clean_new_sub1 if int(float(r["n_confirmed"])) > 0]
    assert len(conf_sub1) == 35
    assert len({r["kepid"] for r in conf_sub1}) == 34

    # 2. Verify planet dilution impact and BEB-50% counts
    clean_new_sub1_kepids = {r["kepid"] for r in clean_new_sub1}
    sub1_conf_kois = [
        r for r in prows if r["kepid"] in clean_new_sub1_kepids and r["koi_disposition"] == "CONFIRMED"
    ]
    sub1_cand_kois = [
        r for r in prows if r["kepid"] in clean_new_sub1_kepids and r["koi_disposition"] == "CANDIDATE"
    ]
    sub1_cand_beb50 = sum(1 for r in sub1_cand_kois if r["new_nb_can_mimic_eb_50"] == "True")
    assert len(sub1_conf_kois) == 43
    assert len(sub1_cand_kois) == 54
    assert sub1_cand_beb50 == 49

    any_new_kois = sum(1 for r in prows if int(r["n_new_roman_neighbors"]) > 0)
    any_new_conf = sum(
        1
        for r in prows
        if int(r["n_new_roman_neighbors"]) > 0 and r["koi_disposition"] == "CONFIRMED"
    )
    lt3_new_kois = sum(1 for r in prows if r["closest_new_sep"] and float(r["closest_new_sep"]) < 3.0)
    lt3_new_conf = sum(
        1
        for r in prows
        if r["closest_new_sep"]
        and float(r["closest_new_sep"]) < 3.0
        and r["koi_disposition"] == "CONFIRMED"
    )
    assert any_new_kois == 865 and any_new_conf == 480
    assert lt3_new_kois == 640 and lt3_new_conf == 352

    # 3. Independent Gaia DR3 RUWE > 1.4 check
    def ruwe_pct(rows: list[dict[str, str]]) -> tuple[int, int, float]:
        vals = [v for r in rows if (v := finite_float(r.get("host_gaia_ruwe"))) is not None]
        n_hi = sum(1 for v in vals if v > 1.4)
        return n_hi, len(vals), round(100.0 * n_hi / len(vals), 1)

    w_hi, w_n, w_pct = ruwe_pct([r for r in clean_lt3 if float(r["sep_arcsec"]) >= 2.0])
    n_hi, n_n, n_pct = ruwe_pct(clean_new_sub1)
    k_hi, k_n, k_pct = ruwe_pct([r for r in clean_sub1 if r["provenance"] == "KNOWN_AO_LIT"])
    assert (w_hi, w_n, w_pct) == (64, 491, 13.0)
    assert (n_hi, n_n, n_pct) == (25, 83, 30.1)
    assert (k_hi, k_n, k_pct) == (20, 29, 69.0)

    # 4. Median November 5-sigma contrast curves for Kp = 14.5-15.5 (n = 807)
    nov_mid = [
        r
        for r in crows
        if int(r["n_exp_nov"]) > 0 and r["kp"] and 14.5 <= float(r["kp"]) < 15.5
    ]
    assert len(nov_mid) == 807
    meds = {}
    for col in ("c5_0.30", "c5_0.60", "c5_1.16", "c5_2.09", "c5_3.74"):
        vals = [v for r in nov_mid if (v := finite_float(r.get(col))) is not None]
        meds[col] = round(statistics.median(vals), 2)
    assert meds == {
        "c5_0.30": 3.53,
        "c5_0.60": 5.54,
        "c5_1.16": 7.91,
        "c5_2.09": 8.62,
        "c5_3.74": 9.19,
    }, f"unexpected contrast medians: {meds}"

    # 5. Cross-check against summary.json
    assert summary["yield_verified"]["clean_core_lt3_total"] == len(clean_lt3)
    assert summary["yield_verified"]["clean_sub1_by_provenance"]["NEW_ROMAN_DISCOVERY"] == 86
    assert summary["negative_residual_mirror_nulls"]["sub1_arcsec_nulls"] == 0
    assert summary["negative_residual_mirror_nulls"]["core_lt3_arcsec_nulls"] == 6

    print("VERIFIED roman-wfi-kepler-exoplanet-neighbors:")
    print(f"  Scored hosts: {len(crows)} ({summary['footprint_l4']['hosts_multi_exposure']} >=2 exp)")
    print(
        f"  Clean core (0.15-3.00\"): {len(clean_lt3)} total | "
        f"{clean_lt3_prov['NEW_ROMAN_DISCOVERY']} NEW | "
        f"{clean_lt3_prov['KNOWN_AO_LIT']} Known AO | "
        f"{clean_lt3_prov['KNOWN_GAIA_DR3']} Known Gaia DR3"
    )
    print(
        f"  Clean sub-1\": {len(clean_sub1)} total | "
        f"86 NEW (66 Gold; 35 detections across 34 confirmed hosts, 43 confirmed planets, 54 candidates / 49 BEB-50%)"
    )
    print(
        f"  Gaia DR3 RUWE > 1.4: wide 2-3\" = {w_pct}% ({w_hi}/{w_n}), "
        f"NEW <1\" = {n_pct}% ({n_hi}/{n_n}, {n_pct/w_pct:.2f}x), "
        f"Known AO <1\" = {k_pct}% ({k_hi}/{k_n})"
    )
    print(f"  Nov Kp=14.5-15.5 (n=807) 5-sigma contrast medians: {meds}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
