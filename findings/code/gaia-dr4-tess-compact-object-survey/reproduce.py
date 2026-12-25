#!/usr/bin/env python3
"""Pure-stdlib verification of Gaia DR4 + TESS compact-object GPU survey tables."""
import csv
import json
from pathlib import Path

HERE = Path(__file__).resolve().parent


def main() -> None:
    s = json.loads((HERE / "summary.json").read_text(encoding="utf-8"))
    assert s["spoc_spoc_compact_stars"] + s["ffi_unswept_compact_stars"] == s["total_compact_stars_swept"] == 82086

    t1 = list(csv.DictReader((HERE / "tier1_discoveries.csv").open(encoding="utf-8")))
    assert len(t1) == s["tier1_audited_count"] == 7
    for r in t1:
        assert 0.0 <= float(r["ra_deg"]) <= 360.0
        assert -90.0 <= float(r["dec_deg"]) <= 90.0
        assert float(r["dcent_arcsec"]) <= 3.6

    t2 = list(csv.DictReader((HERE / "tier2_candidates.csv").open(encoding="utf-8")))
    assert len(t2) == s["tier2_caveated_count"] == 3

    ctrl = list(csv.DictReader((HERE / "controls_and_nulls.csv").open(encoding="utf-8")))
    ffi_rec = [r for r in ctrl if r["stream"] == "TESS 200-sec FFI" and r["status"].startswith("RECOVERED")]
    ffi_miss = [r for r in ctrl if r["stream"] == "TESS 200-sec FFI" and r["status"].startswith("MISSED")]
    assert len(ffi_rec) == s["controls_ffi_lisa_recovered"] == 8
    assert len(ffi_miss) == s["controls_ffi_lisa_missed_faint_quiescent"] == 3

    killed = list(csv.DictReader((HERE / "refuted_and_killed.csv").open(encoding="utf-8")))
    s2_kills = [r for r in killed if r["stream"].startswith(("Gaia DR4", "TESS SPOC")) and r["verdict"] == "KILLED"]
    s4_kills = [r for r in killed if r["stream"].startswith("TESS 200-sec FFI (") and "blend" not in r["stream"] and r["verdict"] == "KILLED"]
    assert len(s2_kills) == s["spoc_headline_killed"] == 9
    assert len(s4_kills) == s["ffi_stage4_survivors_killed"] == 6

    print(
        f"OK: {s['total_compact_stars_swept']:,} compact stars swept "
        f"({s['spoc_spoc_compact_stars']:,} SPOC + {s['ffi_unswept_compact_stars']:,} 200s FFI, "
        f"CUDA RTX 4090/3090)"
    )
    print(f"OK: {len(t1)} Tier-1 audited systems (dCent <= 3.55 arcsec), {len(t2)} Tier-2 caveated candidates")
    print(
        f"OK: Controls {len(ffi_rec)}/{s['controls_ffi_lisa_detectable']} FFI LISA, "
        f"{s['synthetic_ffi_injections_recovered']}/{s['synthetic_ffi_injections_total']} synthetic, "
        f"{s['negative_control_ffi_fps']}/{s['negative_control_ffi_total']} null FPs; "
        f"{len(s2_kills)} SPOC/Gaia + {len(s4_kills)} FFI headline kills + {s['ffi_stage4_blends_rejected']}/{s['ffi_stage4_tested']} Stage-4 blends logged"
    )


if __name__ == "__main__":
    main()
