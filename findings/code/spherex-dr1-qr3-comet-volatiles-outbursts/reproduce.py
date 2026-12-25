#!/usr/bin/env python3
"""Offline verification of all headline metrics for spherex-dr1-qr3-comet-volatiles-outbursts."""
from __future__ import annotations

import csv
import json
import pathlib
import statistics
from collections import Counter

HERE = pathlib.Path(__file__).resolve().parent


def load_csv(name: str) -> list[dict[str, str]]:
    with (HERE / name).open(encoding="utf-8", newline="") as fh:
        return list(csv.DictReader(fh))


def fval(val: str | None) -> float | None:
    if val is None or val == "":
        return None
    return float(val)


def main() -> int:
    summary = json.loads((HERE / "summary.json").read_text(encoding="utf-8"))
    ctrl_inj = json.loads((HERE / "controls_and_injections.json").read_text(encoding="utf-8"))
    comets = load_csv("comet_atlas_catalog.csv")
    outbursts = load_csv("outburst_evolution_catalog.csv")

    # 1. Part A control gate verification (3I/ATLAS + 24 Themis + 65 Cybele)
    p1b = ctrl_inj["part_a_controls"]
    dec25 = p1b["3I_ATLAS_Dec2025"]["apertures"]
    assert abs(dec25["12arcsec"]["ratios"]["CO2_H2O"] - 0.246) < 0.002
    assert abs(dec25["24arcsec"]["ratios"]["CO2_H2O"] - 0.240) < 0.002
    assert abs(dec25["48arcsec"]["ratios"]["CO2_H2O"] - 0.235) < 0.002
    aug25 = p1b["3I_ATLAS_Aug2025"]["apertures"]
    assert abs(aug25["24arcsec"]["molecules"]["CO2"]["snr"] - 49.32) < 0.1
    assert abs(aug25["48arcsec"]["ratios"]["CO2_H2O"] - 3.13) < 0.02

    themis12 = p1b["24_Themis_Feb2026"]["apertures"]["12arcsec"]
    cybele12 = p1b["65_Cybele_Dec2025"]["apertures"]["12arcsec"]
    assert themis12["ice_3um"]["snr"] > 20.0
    assert cybele12["ice_3um"]["snr"] > 6.0
    for sp in ("H2O", "CO2", "CO"):
        assert themis12["molecules"][sp]["snr"] <= 0.7
        assert cybele12["molecules"][sp]["snr"] <= 0.7

    # 2. Part A 44-comet molecular atlas + 5-arcmin trajectory nulls
    assert len(comets) == 44
    atlas_counts = {}
    null_counts = {}
    for sp in ("H2O", "CO2", "CO"):
        valid = [r for r in comets if fval(r[f"{sp}_snr_24"]) is not None]
        raw = [r for r in valid if float(r[f"{sp}_snr_24"]) >= 3.0]
        vet = [
            r
            for r in raw
            if fval(r[f"{sp}_snr_12"]) is not None and float(r[f"{sp}_snr_12"]) >= 2.5
        ]
        atlas_counts[sp] = (len(valid), len(raw), len(vet))

        nvalid = [r for r in comets if fval(r[f"{sp}_null_snr_24"]) is not None]
        nraw = [r for r in nvalid if float(r[f"{sp}_null_snr_24"]) >= 3.0]
        nvet = [
            r
            for r in nraw
            if fval(r[f"{sp}_null_snr_12"]) is not None and float(r[f"{sp}_null_snr_12"]) >= 2.5
        ]
        null_counts[sp] = (len(nvalid), len(nraw), len(nvet))

    assert atlas_counts["H2O"] == (35, 17, 17)
    assert atlas_counts["CO2"] == (38, 26, 21)
    assert atlas_counts["CO"] == (32, 5, 4)
    assert null_counts["H2O"] == (36, 4, 3)
    assert null_counts["CO2"] == (38, 1, 0)
    assert null_counts["CO"] == (32, 0, 0)

    both_det = sum(1 for r in comets if r["CO2_H2O_type_24"] == "det")
    assert both_det == 11

    iso = next(r for r in comets if r["pdes"] == "2025 N1")
    assert abs(float(iso["CO2_H2O_24"]) - 0.224) < 0.002

    jfc_ratios = [float(r["CO2_H2O_24"]) for r in comets if r["dyn_class"] == "JFC" and r["CO2_H2O_24"]]
    lpc_dnc_ratios = [
        float(r["CO2_H2O_24"])
        for r in comets
        if r["dyn_class"] in ("LPC", "DNC/HYP") and r["CO2_H2O_24"]
    ]
    assert len(jfc_ratios) == 4 and len(lpc_dnc_ratios) == 6
    assert abs(statistics.median(jfc_ratios) - 0.073) < 0.002
    assert abs(statistics.median(lpc_dnc_ratios) - 0.3515) < 0.002

    # 3. Real-pixel 2D Haser injection completeness (N = 1,259)
    p2c = ctrl_inj["part_a_injections_and_nulls"]
    assert p2c["total_injections_run"] == 1259

    # 4. Part B two-pass DR1 vs QR3 outburst evolution & SPLICES AGB audit
    ctrl_rows = [r for r in outbursts if r["group"] == "control"]
    var_rows = [r for r in outbursts if r["group"] == "outburst_variable"]
    assert len(ctrl_rows) == 8 and len(var_rows) == 179

    v1298 = next(r for r in ctrl_rows if r["name"] == "V1298 Cep")
    v1647 = next(r for r in ctrl_rows if r["name"] == "V1647 Ori")
    g17bpi = next(r for r in ctrl_rows if r["name"] == "Gaia 17bpi")
    assert abs(float(v1298["dmag_cont"]) - 0.2051) < 0.002
    assert abs(float(v1298["CO_2.3_delta_pct"]) - (-26.05)) < 0.2
    assert abs(float(v1298["CO_2.3_z"]) - (-5.83)) < 0.1
    assert abs(float(v1647["dmag_cont"]) - (-0.412)) < 0.002
    assert g17bpi["blend_flag"] == "True"

    unbl = [r for r in var_rows if r["blend_flag"] == "False"]
    assert len(unbl) == 145
    n_cont = sum(
        1
        for r in unbl
        if fval(r["dmag_cont"]) is not None
        and abs(float(r["dmag_cont"])) >= 0.15
        and abs(float(r["z_cont"])) >= 5.0
        and float(r["p_shuf_cont"]) <= 0.01
    )
    n_col = sum(
        1
        for r in unbl
        if fval(r["d_color_15_40"]) is not None
        and abs(float(r["d_color_15_40"])) >= 0.15
        and abs(float(r["z_color"])) >= 4.0
    )
    feat_changers = [
        r
        for r in unbl
        if fval(r["max_z_feat"]) is not None
        and float(r["max_z_feat"]) >= 3.5
        and float(r["p_shuf_feat"]) <= 0.03
    ]
    assert n_cont == 79 and n_col == 29 and len(feat_changers) == 12

    cls_counts = Counter(r["cls"] for r in var_rows)
    assert cls_counts["OAGB"] == 67 and cls_counts["CAGB"] == 10
    non_agb_feat = sorted(r["name"] for r in feat_changers if r["cls"] not in ("OAGB", "CAGB"))
    assert non_agb_feat == [
        "J184650.97+021647.6",
        "J184946.18+052053.4",
        "J185013.17-011835.4",
    ]

    nf = ctrl_inj["part_b_null_floor"]
    assert nf["n_clean_nulls"] == 35
    assert nf["null_fp_strict_cont"] == 0 and nf["null_fp_strict_feat"] == 0
    assert abs(nf["dmag_median"] - 0.0049) < 0.0005

    assert summary["part_b_outburst_evolution"]["splices_agb_mira_count"] == 77

    print("VERIFIED spherex-dr1-qr3-comet-volatiles-outbursts:")
    print(
        f"  Part A 3I/ATLAS Dec 2025 CO2/H2O: lin={dec25['24arcsec']['ratios']['CO2_H2O']:.3f} (24\") / "
        f"{dec25['48arcsec']['ratios']['CO2_H2O']:.3f} (48\"), atlas log={float(iso['CO2_H2O_24']):.3f} (24\")"
    )
    print(f"  Part A 44-comet atlas (valid, raw>=3s, vetted 12&24): {atlas_counts}")
    print(f"  Part A 5-arcmin nulls (valid, raw>=3s, vetted 12&24): {null_counts}")
    print(
        f"  Part B 145 unblended variables: {n_cont} continuum, {n_col} color-slope, "
        f"{len(feat_changers)} molecular-feature changers (9 OAGB + 3 non-AGB); 0/35 clean nulls"
    )
    print(
        f"  Part B SPLICES AGB/Mira audit: {cls_counts['OAGB']} OAGB + {cls_counts['CAGB']} CAGB = 77/179; "
        f"non-AGB molecular changers = {non_agb_feat}"
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
