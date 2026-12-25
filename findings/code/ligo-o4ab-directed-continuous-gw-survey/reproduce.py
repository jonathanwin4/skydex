#!/usr/bin/env python3
"""Pure-stdlib verification of LIGO O4a+O4b directed continuous-GW survey results."""
import csv
import json
from pathlib import Path

HERE = Path(__file__).resolve().parent


def main() -> None:
    s = json.loads((HERE / "summary.json").read_text())
    assert s["n_sft_H1"] + s["n_sft_L1"] == s["n_sft_total"] == 7737
    assert s["n_sft_O4a"] + s["n_sft_O4b"] == s["n_sft_total"]
    assert abs((s["hours_H1"] + s["hours_L1"]) - s["hours_total"]) < 0.05
    assert abs(s["hours_total"] - 3868.5) < 0.05
    assert s["spin_bank_pairs"] == s["n_fdot"] * s["n_fddot"] == 2211

    # Hardware CW injection blind verification
    hw = list(csv.DictReader((HERE / "hw_injections_o4ab.csv").open()))
    assert len(hw) == 9
    rec = [r for r in hw if r["recovered_o4ab"] == "True"]
    assert {r["pulsar"] for r in rec} == {"Pulsar5", "Pulsar6", "Pulsar10"}
    assert all(int(r["orth1_pass"]) == 0 and int(r["orth2_pass"]) == 0 for r in hw)

    # 4-target outlier triage funnel & converged band accounting
    targs = list(csv.DictReader((HERE / "target_triage_summary.csv").open()))
    assert len(targs) == 4
    assert sum(int(r["total_evals_3skies"]) for r in targs) == s["total_template_evals"] == 27699408000
    assert sum(int(r["raw_clusters"]) for r in targs) == 226
    assert sum(int(r["stage1_beats_orth"]) for r in targs) == 6
    assert sum(int(r["stage2_unique_sky"]) for r in targs) == 0
    assert sum(int(r["stage4_clean_psd"]) for r in targs) == 0

    bands = list(csv.DictReader((HERE / "upper_limits_bands.csv").open()))
    assert len(bands) == 4 * 29

    expected_conv = {"CasA": 25, "VelaJr": 24, "G347": 21, "GC": 5}
    for t in targs:
        tk = t["target_key"]
        tb = [b for b in bands if b["target_key"] == tk]
        conv_60 = [b for b in tb if b["converged"] == "True" and float(b["f_lo_hz"]) >= 60.0]
        nonconv_20_60 = [
            b for b in tb if b["masked"] == "False" and float(b["f_lo_hz"]) < 60.0 and b["converged"] == "False"
        ]
        assert len(conv_60) == int(t["converged_bands_60_600"]) == expected_conv[tk]
        assert len(nonconv_20_60) == 2
        best_h95_row = min(conv_60, key=lambda b: float(b["h95"]))
        best_eps_row = min(conv_60, key=lambda b: float(b["eps95"]))
        assert abs(float(best_h95_row["h95"]) - float(t["best_h95"])) / float(t["best_h95"]) < 1e-4
        assert abs(float(best_eps_row["eps95"]) - float(t["best_eps95"])) / float(t["best_eps95"]) < 1e-4

    print(
        f"OK: {s['n_sft_total']:,} SFTs ({s['hours_H1']:.1f} hr H1 + {s['hours_L1']:.1f} hr L1 = "
        f"{s['hours_total']:.1f} det-hr across {s['baseline_days']} days)"
    )
    print(
        f"OK: Blind HW injections {len(rec)}/3 loud pulsars recovered (Pulsar5/6/10, Z=15.8-19.0) "
        f"with 0 orthogonal sky passes"
    )
    print(
        f"OK: {s['total_template_evals']/1e9:.2f}B template evals across 4 targets; "
        f"226 raw clusters -> 6 beat orth -> 0 astrophysical survivors"
    )
    for t in targs:
        print(
            f"  {t['target_name']}: best h_95={float(t['best_h95']):.3e} @ {float(t['best_h95_f_mid_hz']):.0f} Hz "
            f"({float(t['best_h95_over_hsd']):.3f}x h_sd), eps_95={float(t['best_eps95']):.3e} @ "
            f"{float(t['best_eps95_f_mid_hz']):.0f} Hz ({t['converged_bands_60_600']}/25 converged 60-600 Hz)"
        )


if __name__ == "__main__":
    main()
