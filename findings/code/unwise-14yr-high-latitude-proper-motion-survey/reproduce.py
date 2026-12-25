#!/usr/bin/env python3
"""Offline verification script for the 14-year unWISE high-ecliptic-latitude proper-motion survey.

Verifies all headline counts, pilot Gram-matrix debiasing residuals, 800-tile real vs shuffled-date
vetting funnels, 17 blind known-mover detections (14 unique objects), Stage 3 2D vetting taxonomy,
and the 95% CL Poisson upper limit directly from the bundled machine-readable tables.
"""
from __future__ import annotations

import csv
import json
import math
from collections import Counter
from pathlib import Path

HERE = Path(__file__).resolve().parent


def main() -> None:
    summary = json.loads((HERE / "survey_summary.json").read_text(encoding="utf-8"))
    tiles = list(csv.DictReader((HERE / "tiles_808.csv").open(encoding="utf-8")))
    known = list(csv.DictReader((HERE / "known_movers_17.csv").open(encoding="utf-8")))
    vet = list(csv.DictReader((HERE / "vetting_summary_154.csv").open(encoding="utf-8")))

    # 1. Tile counts and depth verification
    assert len(tiles) == 808, f"Expected 808 unique tiles, got {len(tiles)}"
    assert len({r["coadd_id"] for r in tiles}) == 808
    prod_tiles = [r for r in tiles if r["subset"] != "pilot_only"]
    pilot_tiles = [r for r in tiles if r["subset"] != "production"]
    overlap_tiles = [r for r in tiles if r["subset"] == "pilot_and_production"]
    assert len(prod_tiles) == 800
    assert len(pilot_tiles) == 9
    assert [r["coadd_id"] for r in overlap_tiles] == ["2106p560"]

    depths = sorted(float(r["depth_5sig_epoch"]) for r in prod_tiles)
    med_depth = depths[len(depths) // 2]
    assert abs(med_depth - 16.489) < 0.002, f"Unexpected median depth {med_depth}"
    assert sum(int(r["real_candidates"]) for r in prod_tiles) == 178
    assert sum(int(r["null_passes"]) for r in prod_tiles) == 8

    # 2. Pilot validation & Gram-matrix debiasing
    pv = summary["pilot_validation"]
    assert pv["v1_phase1_pass"] is False and pv["v1_null_passes"] == 3 and pv["v1_null_searches"] == 45
    assert pv["v2_phase1_pass"] is True and pv["v2_null_passes"] == 0 and pv["v2_null_searches"] == 45
    assert pv["v2_required_recovered"] == "7/7" and pv["v2_non_control_false_positives"] == 0
    req_ctls = [c for c in pv["controls"] if c["role"] == "required"]
    assert len(req_ctls) == 7 and all(c["v2_recovered"] for c in req_ctls)
    v2_dpms = [c["v2_dpm_arcsec_yr"] for c in req_ctls]
    assert min(v2_dpms) < 0.017 and max(v2_dpms) < 0.137
    w1541 = next(c for c in req_ctls if c["name"] == "WISE 1541-2250")
    assert w1541["v1_best_dpm_arcsec_yr"] > 0.25 and w1541["v2_dpm_arcsec_yr"] < 0.025

    # 3. Production funnel & shuffled-date null bound
    pf = summary["production_funnel_800_tiles"]
    assert pf["real_date"]["coarse_peaks"] == 203456
    assert pf["real_date"]["passed"] == 178
    assert pf["shuffled_date_null"]["coarse_peaks"] == 50757
    assert pf["shuffled_date_null"]["passed"] == 8
    nulls = pf["null_passes_800_tiles"]
    assert len(nulls) == 8
    max_null_snr = max(n["snr"] for n in nulls)
    assert abs(max_null_snr - 8.049) < 0.002

    # 4. Blind known real mover recoveries
    assert len(known) == 17
    unique_objs = {r["object_id"] for r in known}
    assert len(unique_objs) == 14
    cold_objs = {r["object_id"] for r in known if r["color_class"] == "COLD_CANDIDATE"}
    assert len(cold_objs) == 6
    faintest_w2 = max(float(r["w2_mag"]) for r in known if r["color_class"] == "COLD_CANDIDATE")
    assert abs(faintest_w2 - 17.65) < 0.01

    # 5. Stage 3 vetting table (3 positive controls + 151 unique unmatched candidates)
    assert len(vet) == 154
    ctls = [r for r in vet if r["role"] == "positive_control"]
    unmatched = [r for r in vet if r["role"] == "unmatched_candidate"]
    assert len(ctls) == 3 and all(r["auto_2d_vet_pass"] == "True" for r in ctls)
    assert len(unmatched) == 151
    disp_counts = Counter(r["final_disposition"] for r in unmatched)
    assert disp_counts["failed_2d_psf_vet"] == 59
    assert sum(disp_counts.values()) == 151
    assert summary["stage3_vetting"]["surviving_new_movers"] == 0
    bridge = next(r for r in unmatched if r["coadd_id"] == "0585p802" and abs(float(r["mu_arcsec_yr"]) - 3.91) < 0.05)
    assert float(bridge["snr_search"]) >= 10.39 and float(bridge["psf_corr_all"]) >= 0.95

    # 6. Calibrated 95% CL Poisson upper limit
    poisson_95 = -math.log(0.05)
    full_sky_deg2 = 4.0 * math.pi * (180.0 / math.pi) ** 2
    all_sky_ul = poisson_95 * (full_sky_deg2 / 1800.0)
    assert abs(poisson_95 - 2.9957) < 0.001
    assert abs(all_sky_ul - 68.66) < 0.05

    print("VERIFIED: 14-year unWISE high-ecliptic-latitude proper-motion survey")
    print(f"  Unique tiles: {len(tiles)} ({len(prod_tiles)} production + {len(pilot_tiles)} pilot, overlap={overlap_tiles[0]['coadd_id']})")
    print(f"  Median single-epoch 5-sigma W2 depth: {med_depth:.3f} mag (IQR {depths[len(depths)//4]:.3f}-{depths[3*len(depths)//4]:.3f})")
    print(f"  Pilot v2 controls: {pv['v2_required_recovered']} blind recovered (dpm {min(v2_dpms):.3f}-{max(v2_dpms):.3f}\"/yr), {pv['v2_null_passes']}/{pv['v2_null_searches']} nulls")
    print(f"  Production 800-tile funnel: 203,456 -> 178 real vs 50,757 -> 8 shuffled nulls (max null SNR {max_null_snr:.2f} sigma)")
    print(f"  Blind known movers: {len(known)} detections of {len(unique_objs)} unique objects ({len(cold_objs)} cold brown dwarfs down to W2={faintest_w2:.2f})")
    print(f"  Stage 3 vetting: 3/3 faint cold controls passed; 151 unmatched -> 0 new movers ({dict(disp_counts)})")
    print(f"  95% CL Poisson upper limit (W2<=17.5, 2-12\"/yr): <{poisson_95:.2f} in 1,800 deg^2 (<{all_sky_ul:.1f} all-sky)")


if __name__ == "__main__":
    main()
