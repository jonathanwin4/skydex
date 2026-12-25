#!/usr/bin/env python3
"""
Offline verification and figure-regeneration script for the 18.4-year Fermi-LAT
lattice-based blind gamma-ray pulsar survey across 80 unassociated 4FGL-DR4
sources (exact implementation of Pook-Kolb et al., PRL 137, 211201, 2026,
arXiv:2611.26425, extended with a high-energy caustic photon pool).

Usage:
  python3 findings/code/fermi-lat-lattice-blind-pulsar-survey/reproduce.py
  python3 findings/code/fermi-lat-lattice-blind-pulsar-survey/reproduce.py --plot
"""
from __future__ import annotations

import argparse
import csv
import json
import math
import pathlib
import statistics
import sys

HERE = pathlib.Path(__file__).resolve().parent
REPO_ROOT = HERE.parents[2]
ASSETS_DIR = REPO_ROOT / "findings" / "assets" / HERE.name


def weighted_h_test_max(phases: list[float], weights: list[float], max_m: int = 20) -> tuple[float, int]:
    """Compute the Kerr (2011) weighted H-test statistic over harmonics m = 1..max_m."""
    norm = sum(w * w for w in weights)
    if norm <= 0.0:
        return 0.0, 1
    z2 = 0.0
    best_h = 0.0
    best_m = 1
    two_pi = 2.0 * math.pi
    for m in range(1, max_m + 1):
        c = sum(w * math.cos(two_pi * m * ph) for ph, w in zip(phases, weights))
        s = sum(w * math.sin(two_pi * m * ph) for ph, w in zip(phases, weights))
        z2 += 2.0 * (c * c + s * s) / norm
        h_val = z2 - 4.0 * m + 4.0
        if h_val > best_h:
            best_h = h_val
            best_m = m
    return best_h, best_m


def verify_lattice_gram_identity() -> None:
    """Self-test the Eq. (5)-(14) marginalized Gaussian-pulse Gram matrix Q = I - S^T (S S^T + eta^2 I)^-1 S."""
    # 5-photon toy check verifying positive definiteness and exact quadratic form k^T Q k >= 0
    eta = 0.1
    t = [-2.0, -1.0, 0.0, 1.0, 2.0]
    sigma_p = [1.0, 2.0]  # (phi_0, f)
    # Build S (2 x 5): S_{j,i} = A_{i,j} * sigma_{p,j}
    s_mat = [
        [1.0 * sigma_p[0] for _ in t],
        [ti * sigma_p[1] for ti in t],
    ]
    # M = S S^T + eta^2 I_2 (2 x 2)
    m00 = sum(x * x for x in s_mat[0]) + eta * eta
    m01 = sum(x * y for x, y in zip(s_mat[0], s_mat[1]))
    m11 = sum(x * x for x in s_mat[1]) + eta * eta
    det = m00 * m11 - m01 * m01
    assert det > 0.0
    inv = [[m11 / det, -m01 / det], [-m01 / det, m00 / det]]
    n = len(t)
    q = [[0.0] * n for _ in range(n)]
    for i in range(n):
        for j in range(n):
            v = (
                s_mat[0][i] * (inv[0][0] * s_mat[0][j] + inv[0][1] * s_mat[1][j])
                + s_mat[1][i] * (inv[1][0] * s_mat[0][j] + inv[1][1] * s_mat[1][j])
            )
            q[i][j] = (1.0 if i == j else 0.0) - v
    # Check an exact linear phase k = [-2, -1, 0, 1, 2] (phi_0=0, f=1) has tiny norm ||v||^2 ~ eta^2 (f/sigma_f)^2
    k_lin = [-2, -1, 0, 1, 2]
    norm2_lin = sum(k_lin[i] * q[i][j] * k_lin[j] for i in range(n) for j in range(n))
    k_bad = [0, 3, -2, 4, -1]
    norm2_bad = sum(k_bad[i] * q[i][j] * k_bad[j] for i in range(n) for j in range(n))
    assert 0.0 < norm2_lin < 0.01, f"Unexpected linear-phase norm^2: {norm2_lin}"
    assert norm2_bad > 10.0, f"Unexpected non-linear norm^2: {norm2_bad}"

    # Verify weighted H-test on synthetic narrow pulse vs uniform phases
    sharp_phases = [0.5 + 0.01 * ((i % 5) - 2) for i in range(40)]
    unif_phases = [i / 40.0 for i in range(40)]
    w = [0.9] * 40
    h_sharp, _ = weighted_h_test_max(sharp_phases, w)
    h_unif, _ = weighted_h_test_max(unif_phases, w)
    assert h_sharp > 200.0 and h_unif < 1.0


def regenerate_survey_plot(cal: dict, rows_80: list[dict]) -> pathlib.Path:
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    from PIL import Image

    null_hoos = cal["blind_standard_controls_and_nulls"]["NULL_POISSON_20"]["all_max_H_oos"]
    j1622_hoos = cal["blind_standard_controls_and_nulls"]["CTRL_J1622-7204"]["max_H_oos"]
    non_trig = [float(r["max_H_oos"]) for r in rows_80 if r["status"] == "NULL"]
    rej = [float(r["max_H_oos"]) for r in rows_80 if r["status"] == "REJECTED_NOISE"]
    conf = [float(r["max_H_oos"]) for r in rows_80 if r["status"] == "CONFIRMED_PSR_J2051+50"]

    plt.rcParams.update({
        "font.size": 10,
        "axes.titlesize": 11.5,
        "axes.titleweight": "bold",
        "axes.labelsize": 10.5,
    })
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(12.2, 4.7), dpi=140)

    ax1.hist(
        null_hoos,
        bins=12,
        color="#7f8c8d",
        edgecolor="#2c3e50",
        alpha=0.88,
        label=f"20 Poisson Null Trials (max = {max(null_hoos):.1f})",
    )
    ax1.axvline(68.0, color="#c0392b", ls="--", lw=2.0, label="Survey Gate (H_oos = 68)")
    ax1.axvline(
        j1622_hoos,
        color="#1f77b4",
        ls="-",
        lw=2.4,
        label=f"Blind PSR J1622-7204 ({j1622_hoos:.1f})",
    )
    ax1.set_title("False-Alarm Calibration (0/20 Poisson Nulls)")
    ax1.set_xlabel("Max Out-of-Sample H_oos per G6K Trial")
    ax1.set_ylabel("Trial Count")
    ax1.set_xlim(25, 92)
    ax1.grid(alpha=0.25)
    ax1.legend(loc="upper center", fontsize=8.8, frameon=True)

    bins2 = [35.0 + i * (255.0 / 26.0) for i in range(27)]
    ax2.hist(
        non_trig,
        bins=bins2,
        color="#3b739c",
        edgecolor="#1b3a50",
        alpha=0.90,
        label=f"77 Non-Triggered Sources (max = {max(non_trig):.1f})",
    )
    ax2.hist(
        rej,
        bins=bins2,
        color="#d97706",
        edgecolor="#7c2d12",
        alpha=0.95,
        label="2 Rejected 3-yr Noise Peaks (H_full < 10)",
    )
    ax2.hist(
        conf,
        bins=bins2,
        color="#15803d",
        edgecolor="#052e16",
        alpha=0.95,
        label="4FGL J2051.7+5051 / PSR J2051+50 (277.7)",
    )
    ax2.axvline(68.0, color="#c0392b", ls="--", lw=2.0, label="Survey Gate (H_oos = 68)")
    ax2.annotate(
        "PSR J2051+50\n(31/40 high-E hits,\nH_full = 435.9)",
        xy=(276.0, 1.4),
        xytext=(192, 16.5),
        arrowprops=dict(arrowstyle="->", color="#15803d", lw=1.6),
        fontsize=8.8,
        fontweight="bold",
        color="#14532d",
        bbox=dict(boxstyle="round,pad=0.3", fc="#ecfdf5", ec="#15803d", alpha=0.95),
    )
    ax2.annotate(
        "2 rejected 3-yr\nnoise peaks\n(H_full = 8.6, 9.5)",
        xy=(71.0, 2.3),
        xytext=(92, 18.0),
        arrowprops=dict(arrowstyle="->", color="#b45309", lw=1.4),
        fontsize=8.5,
        color="#78350f",
        bbox=dict(boxstyle="round,pad=0.3", fc="#fffbeb", ec="#d97706", alpha=0.95),
    )
    ax2.set_title("80-Source Unassociated 4FGL-DR4 Blind Survey")
    ax2.set_xlabel("Max Out-of-Sample H_oos per Source")
    ax2.set_ylabel("Number of 4FGL-DR4 Sources")
    ax2.set_ylim(0, 44)
    ax2.grid(alpha=0.25)
    ax2.legend(loc="upper right", fontsize=8.4, frameon=True)

    fig.tight_layout()
    ASSETS_DIR.mkdir(parents=True, exist_ok=True)
    tmp_png = ASSETS_DIR / "_tmp_survey_plot.png"
    out_webp = ASSETS_DIR / "survey_null_calibration_and_distribution.webp"
    fig.savefig(tmp_png, dpi=140)
    plt.close(fig)

    img = Image.open(tmp_png).convert("RGB")
    if img.width > 1350:
        nh = int(round(img.height * 1350 / img.width))
        img = img.resize((1350, nh), Image.Resampling.LANCZOS)
    img.save(out_webp, "WEBP", quality=84, method=6)
    tmp_png.unlink()
    return out_webp


def main() -> int:
    ap = argparse.ArgumentParser(description="Verify Fermi-LAT lattice blind pulsar survey tables and statistics.")
    ap.add_argument("--plot", action="store_true", help="Regenerate survey_null_calibration_and_distribution.webp")
    args = ap.parse_args()

    verify_lattice_gram_identity()

    cal = json.loads((HERE / "controls_and_calibration.json").read_text(encoding="utf-8"))
    vet = json.loads((HERE / "vetted_candidates.json").read_text(encoding="utf-8"))
    with (HERE / "survey_80_targets.csv").open(encoding="utf-8", newline="") as f:
        rows_80 = list(csv.DictReader(f))
    with (HERE / "j2051_31_blind_trials.csv").open(encoding="utf-8", newline="") as f:
        j2051_trials = list(csv.DictReader(f))

    # 1. Dataset provenance & PINT barycentering parity
    prov = cal["dataset_provenance"]
    assert prov["weekly_ft1_files"] == 959
    assert prov["total_ft1_events"] == 215807941
    assert prov["file_errors"] == 0
    pint = cal["barycentering_pint_parity"]
    assert pint["n_photons"] == 100
    assert abs(pint["median_offset_us"] - 0.331) < 1e-6
    assert abs(pint["rms_diff_after_const_us"] - 10.425) < 1e-6
    assert abs(pint["max_abs_diff_after_const_us"] - 20.546) < 1e-6

    # 2. Exact G6K Table II & synthetic parity
    smoke = cal["synthetic_lattice_parity"]
    assert smoke["db_size"] == 318199
    assert smoke["n_phys_unique"] == 192512
    assert smoke["found_exact_k"] is True
    assert abs(smoke["f_recovered"] - 260.89620807002024) < 1e-12
    t2 = cal["g6k_table2_real_j1622_parity"]
    assert t2["db_size"] == t2["paper_db_size"] == 318199
    assert abs(t2["min_norm_measured"] - t2["min_norm_paper"]) < 1e-6

    # 3. Blind controls & 20-trial Poisson null calibration
    std_ctrl = cal["blind_standard_controls_and_nulls"]
    j1622 = std_ctrl["CTRL_J1622-7204"]
    assert j1622["n_trials"] == 160 and j1622["n_detections"] == 1
    assert abs(j1622["max_H_oos"] - 86.11) < 1e-6
    j1622_det = j1622["detections"][0]
    assert abs(j1622_det["f_hz_refined"] - 260.89620801908507) < 1e-9

    nulls = std_ctrl["NULL_POISSON_20"]
    assert nulls["n_trials"] == 20 and nulls["n_detections"] == 0
    assert abs(max(nulls["all_max_H_oos"]) - 41.82) < 1e-6
    assert abs(statistics.median(nulls["all_max_H_oos"]) - 34.585) < 0.15
    assert abs(nulls["max_H_1000"] - 101.29) < 1e-6

    he_ctrl = cal["blind_highe_caustic_controls"]
    gem_trials = he_ctrl["CTRL_Geminga"]["trials"]
    j0030_trials = he_ctrl["CTRL_J0030+0451"]["trials"]
    j1836_trials = he_ctrl["CTRL_J1836+5925"]["trials"]
    assert len(gem_trials) == 5 and all(t["best_H_oos"] > 1800.0 for t in gem_trials)
    assert len(j0030_trials) == 5 and all(t["best_H_oos"] > 500.0 for t in j0030_trials)
    assert len(j1836_trials) == 5 and max(t["best_H_oos"] for t in j1836_trials) < 35.0
    assert std_ctrl["CTRL_J1836+5925"]["n_detections"] == 0

    # 4. Complete 80-source survey totals
    assert len(rows_80) == 80
    total_trials = sum(int(r["n_trials"]) for r in rows_80)
    total_models = sum(int(r["n_phys_models"]) for r in rows_80)
    total_hits = sum(int(r["n_detections"]) for r in rows_80)
    assert total_trials == 9600
    assert total_models == 2702038905
    assert total_hits == 33

    non_triggered = [r for r in rows_80 if r["status"] == "NULL"]
    rejected = [r for r in rows_80 if r["status"] == "REJECTED_NOISE"]
    confirmed = [r for r in rows_80 if r["status"] == "CONFIRMED_PSR_J2051+50"]
    assert len(non_triggered) == 77
    assert len(rejected) == 2
    assert len(confirmed) == 1
    max_null_hoos = max(float(r["max_H_oos"]) for r in non_triggered)
    assert abs(max_null_hoos - 64.82) < 1e-6

    # 5. Confirmed blind rediscovery of 4FGL J2051.7+5051 (PSR J2051+50)
    assert len(j2051_trials) == 31
    assert confirmed[0]["source_name"] == "4FGL J2051.7+5051"
    assert int(confirmed[0]["msp_highe_hits"]) == 31
    assert int(confirmed[0]["msp_highe_trials"]) == 40
    assert int(confirmed[0]["msp_std_trials"]) == 140
    assert float(confirmed[0]["msp_std_max_H_oos"]) == 53.03

    freqs = [float(r["f_hz_refined"]) for r in j2051_trials]
    assert max(freqs) - min(freqs) < 3e-10
    assert abs(statistics.median(freqs) - 594.9766441705) < 1e-9

    # 6. Multi-stage vetting table checks
    vet_by_name = {c["source_name"]: c for c in vet["survey_threshold_crossings"]}
    v_j2051 = vet_by_name["4FGL J2051.7+5051"]
    assert v_j2051["confirmed_pulsar_signal"] is True
    assert abs(v_j2051["H_full_18yr"] - 435.88) < 1e-6
    assert abs(v_j2051["highE_H"] - 459.72) < 1e-6
    assert abs(v_j2051["lowE_H"] - 25.66) < 1e-6
    assert abs(v_j2051["split_half1_H"] - 189.81) < 1e-6
    assert abs(v_j2051["split_half2_H"] - 244.83) < 1e-6
    assert abs(v_j2051["split_half_corr"] - 0.88) < 1e-6
    assert v_j2051["off_source_ra_H"] == 1.2 and v_j2051["off_source_dec_H"] == 3.23

    v_1603 = vet_by_name["4FGL J1603.3-6010"]
    v_1830 = vet_by_name["4FGL J1830.8-3132"]
    assert v_1603["confirmed_pulsar_signal"] is False and abs(v_1603["H_full_18yr"] - 9.49) < 1e-6
    assert v_1830["confirmed_pulsar_signal"] is False and abs(v_1830["H_full_18yr"] - 8.55) < 1e-6

    # Exact Clopper-Pearson bounds for 0/79 remaining unassociated sources
    ul95_one_sided = 100.0 * (1.0 - 0.05 ** (1.0 / 79.0))
    ul95_two_sided = 100.0 * (1.0 - 0.025 ** (1.0 / 79.0))

    print("VERIFIED: Fermi-LAT Lattice Blind Gamma-Ray Pulsar Survey (arXiv:2611.26425)")
    print(f"  Dataset: {prov['weekly_ft1_files']} weekly Pass 8 FT1 files, {prov['total_ft1_events']:,} events, {prov['span_years']} yr")
    print(f"  Barycentering parity vs PINT: median={pint['median_offset_us']:.3f} us, RMS={pint['rms_diff_after_const_us']:.3f} us")
    print(f"  G6K Table II parity: db_size={t2['db_size']:,}, ||v||_min={t2['min_norm_measured']:.5f}, ||v||_max={t2['max_norm_measured']:.5f}")
    print(f"  Controls: PSR J1622-7204 (1/160, H_oos={j1622['max_H_oos']:.2f}), Geminga (5/5), PSR J0030+0451 (5/5 at 2f), PSR J1836+5925 (0/25 broad-profile limit)")
    print(f"  Nulls: 0/20 Poisson FPs (max H_oos={max(nulls['all_max_H_oos']):.2f} vs gate 68.0; self-biased max H_1000={nulls['max_H_1000']:.2f})")
    print(f"  80-source sweep: {total_trials:,} trials, {total_models:,} physical timing models, {total_hits} crossings")
    print(f"  Confirmed rediscovery: 4FGL J2051.7+5051 (PSR J2051+50) 31/40 MSP_HIGHE vs 0/140 MSP_STD, f={v_j2051['f_hz']:.9f} Hz, H_full={v_j2051['H_full_18yr']:.2f}")
    print(f"  Rejected 3-yr noise peaks: 4FGL J1603.3-6010 (H_full={v_1603['H_full_18yr']:.2f}), 4FGL J1830.8-3132 (H_full={v_1830['H_full_18yr']:.2f})")
    print(f"  Calibrated null (79 remaining sources, max non-triggered H_oos={max_null_hoos:.2f}): <{ul95_one_sided:.2f}% (1-sided 95% CL) / <{ul95_two_sided:.2f}% (2-sided 95% CP)")

    if args.plot:
        out_webp = regenerate_survey_plot(cal, rows_80)
        print(f"  Regenerated plot: {out_webp} ({out_webp.stat().st_size / 1024:.1f} KB)")

    return 0


if __name__ == "__main__":
    sys.exit(main())
