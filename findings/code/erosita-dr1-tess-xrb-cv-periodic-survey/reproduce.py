#!/usr/bin/env python3
"""Offline verification of eROSITA eRASS1 x TESS periodic compact-binary survey tables."""
from __future__ import annotations

import csv
import json
import pathlib

HERE = pathlib.Path(__file__).resolve().parent


def main() -> None:
    s = json.loads((HERE / "summary.json").read_text(encoding="utf-8"))
    f = s["funnel"]
    assert f["xray_point_sources"] == 427241
    assert f["catalog_selected"] == 1800
    assert f["with_tess_200s"] == 1737 == f["searched"]
    assert f["triggered"] == 988
    assert f["T2"] == 315
    assert f["KNOWN"] == 147
    assert f["REJECTED"] == 502

    controls = list(csv.DictReader((HERE / "controls_recovery.csv").open(encoding="utf-8")))
    testable = [c for c in controls if c["expect_recovery"] == "True"]
    recovered = [c for c in testable if c["matched"]]
    survive = [c for c in recovered if c["survives_vetting"] == "True"]
    assert len(controls) == 28
    assert len(testable) == s["control_gate"]["testable"] == 22
    assert len(recovered) == s["control_gate"]["recovered"] == 20
    assert len(survive) == s["control_gate"]["survive_vetting"] == 20
    assert abs(len(recovered) / len(testable) - s["control_gate"]["recovered_fraction"]) < 0.002

    audited = list(csv.DictReader((HERE / "audited_34_candidates.csv").open(encoding="utf-8")))
    assert len(audited) == s["audited_total"] == 34
    clean_n = sum(1 for r in audited if r["pixel_clean"] == "True")
    assert clean_n == s["audited_pixel_clean"] == 31

    counts: dict[str, int] = {}
    for r in audited:
        counts[r["audit_bucket"]] = counts.get(r["audit_bucket"], 0) + 1

    assert counts["E_UNPUBLISHED"] == 14
    assert counts["E_UNPUBLISHED_BLENDED"] == 1
    assert counts["B_ATLAS_UNCLASSIFIED"] == 1
    assert counts["A_KNOWN_NEW_PERIOD"] == 4
    assert counts["A_KNOWN_FULL"] == 3
    assert counts["A_KNOWN_BLENDED"] == 1
    assert counts["C_SDB_LOW_FX"] == 7
    assert counts["D_WUMA_SUSPECT"] == 3

    north_unpub_atlas = [
        r["ero_name"]
        for r in audited
        if r["audit_bucket"] in ("E_UNPUBLISHED", "B_ATLAS_UNCLASSIFIED") and float(r["dec_deg"]) > -30.0
    ]
    assert len(north_unpub_atlas) == 4
    assert set(north_unpub_atlas) == set(s["caveats"]["fang26_mrt_affected_ero_names"])

    by_name = {r["ero_name"]: r for r in audited}
    assert abs(float(by_name["1eRASS J142959.9-671445"]["period_min"]) - 7.508) < 0.01
    assert abs(float(by_name["1eRASS J025713.7-403856"]["period_min"]) - 41.69) < 0.02
    assert abs(float(by_name["1eRASS J165204.4-600002"]["log_fx_fopt"]) - (-0.151)) < 0.01
    assert abs(float(by_name["1eRASS J083152.4-220309"]["period_min"]) - 61.656) < 0.01

    print(
        f"OK: {f['xray_point_sources']:,} eRASS1 -> {f['catalog_selected']:,} Gaia -> "
        f"{f['searched']:,} TESS 200-s -> {f['T2']} T2 -> {s['t2_incomplete_clean_multisector']} clean uncataloged"
    )
    print(f"OK: Controls {len(recovered)}/{len(testable)} ({100*len(recovered)/len(testable):.1f}%) recovered, {len(survive)}/{len(recovered)} vetted")
    print(
        f"OK: 34 audited -> {counts['E_UNPUBLISHED']} clean unpublished + {counts['E_UNPUBLISHED_BLENDED']} blended WD + "
        f"{counts['B_ATLAS_UNCLASSIFIED']} ATLAS unclassified + {counts['A_KNOWN_NEW_PERIOD']} new TESS periods on known binaries "
        f"+ {counts['C_SDB_LOW_FX']} sdB + {counts['D_WUMA_SUSPECT']} W UMa + {counts['A_KNOWN_FULL']+counts['A_KNOWN_BLENDED']} known"
    )
    print(f"OK: Fang+26 MRT Dec>-30 deg caveat verified on {len(north_unpub_atlas)} targets: {', '.join(north_unpub_atlas)}")


if __name__ == "__main__":
    main()
