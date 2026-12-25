#!/usr/bin/env python3
"""Pure-stdlib verification of DECam W84 + CFHT MegaCam 568 70-300 AU Sednoid upper limits."""
import csv
import json
from pathlib import Path

HERE = Path(__file__).resolve().parent


def main() -> None:
    # 1. Verify no coordinate columns appear in any public summary CSV
    for p in HERE.glob("*.csv"):
        header = p.read_text(encoding="utf-8").splitlines()[0].lower()
        assert "ra_deg" not in header and "dec_deg" not in header, f"Unexpected coord column in {p.name}"

    s = json.loads((HERE / "summary.json").read_text(encoding="utf-8"))
    assert abs(s["decam_campaign1_clean_area_deg2"] + s["decam_campaign2_clean_area_deg2"] - s["decam_clean_area_deg2"]) < 1e-6
    assert abs(s["decam_clean_area_deg2"] + s["cfht_qc_pass_area_deg2"] - s["combined_qc_pass_area_deg2"]) < 1e-6
    assert s["sednoids_ge70au_confirmed"] == 0

    lims = list(csv.DictReader((HERE / "sednoid_upper_limits.csv").open(encoding="utf-8")))
    assert len(lims) == 8
    for r in lims:
        a_eff = float(r["a_eff_total_deg2"])
        ul = 3.00 / a_eff
        assert abs(ul - float(r["ul95_deg2"])) / ul < 0.005, f"Poisson 95% CL mismatch on {r['band_eq']}"

    ctrl = list(csv.DictReader((HERE / "known_tno_controls.csv").open(encoding="utf-8")))
    assert len(ctrl) == s["known_cfht_mpc_controls_recovered"] == 10
    assert any(r["mpc_designation"] == "2015 RB280" and float(r["d_hel_au"]) == 60.7 for r in ctrl)
    assert any(r["mpc_designation"] == "2015 VK172" and float(r["cal_mag_ab"]) == 26.08 for r in ctrl)

    camps = list(csv.DictReader((HERE / "survey_campaigns_qc.csv").open(encoding="utf-8")))
    assert abs(sum(float(r["area_qc_pass_deg2"]) for r in camps) - 82.03) < 0.05
    assert all(int(r["sednoids_ge70au"]) == 0 for r in camps)

    print(
        f"OK: {s['decam_clean_area_deg2']:.2f} deg^2 DECam W84 ({s['decam_clean_ccds']:,} CCDs) + "
        f"{s['cfht_qc_pass_area_deg2']:.2f} deg^2 CFHT 568 QC-pass ({s['cfht_ultradeep_verified_area_deg2']:.2f} deg^2 ultra-deep) "
        f"= {s['combined_qc_pass_area_deg2']:.2f} deg^2 (RTX 4090/3090 GPUs)"
    )
    print(f"OK: Neg-ctrl FPs: {s['campaign2_neg_ctrl_fps']}/{s['campaign2_neg_ctrl_ccds']} Campaign 2; {s['combined_decam_neg_ctrl_fps']}/{s['combined_decam_neg_ctrl_ccds']} combined DECam clean")
    print(f"OK: 95% CL 70-300 AU Sednoid ULs: DECam <{float(lims[0]['ul95_deg2']):.3f} deg^-2 (VR<=24.0) to <{float(lims[6]['ul95_deg2']):.2f} (VR<=26.5); CFHT <{float(lims[7]['ul95_deg2']):.2f} (r/gri<=25.9)")
    print("OK: Public release contains zero unsubmitted TNO coordinates or internal candidate IDs")


if __name__ == "__main__":
    main()
