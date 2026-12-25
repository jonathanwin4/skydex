#!/usr/bin/env python3
"""
Pure-stdlib verification (and optional --plot regeneration) for the Euclid DR1
wide-field optical cosmic-string galaxy-duplication abundance bound.

Usage:
    python3 findings/code/euclid-dr1-optical-cosmic-string-bound/reproduce.py
    python3 findings/code/euclid-dr1-optical-cosmic-string-bound/reproduce.py --plot
"""
from __future__ import annotations

import argparse
import csv
import json
import math
from pathlib import Path

HERE = Path(__file__).resolve().parent
ASSETS = HERE.parent.parent / "assets" / "euclid-dr1-optical-cosmic-string-bound"


def _poisson_ul95_one_count() -> float:
    """Exact 95% CL one-sided Poisson upper limit for n_obs = 1, b = 0: e^-mu (1 + mu) = 0.05."""
    lo, hi = 1.0, 10.0
    for _ in range(80):
        mid = 0.5 * (lo + hi)
        if math.exp(-mid) * (1.0 + mid) > 0.05:
            lo = mid
        else:
            hi = mid
    return hi


def verify() -> None:
    summary = json.loads((HERE / "summary.json").read_text(encoding="utf-8"))
    vetted = json.loads((HERE / "vetted_chains.json").read_text(encoding="utf-8"))
    with (HERE / "injection_recovery.csv").open(encoding="utf-8", newline="") as fh:
        inj_rows = list(csv.DictReader(fh))

    prim = summary["primary_run_vis23p5_5arcmin"]
    deep = summary["deep_extension_vis24p5_15arcmin"]
    ptot = prim["totals"]
    dtot = deep["totals"]
    cosmos = summary["hst_cosmos_benchmark"]

    # 1. Verify survey footprint and catalog totals
    assert ptot["partitions_ok"] == 768 and ptot["partitions_err"] == 0
    assert ptot["total_raw_sources"] == 888_152_165
    assert math.isclose(ptot["exact_surveyed_area_deg2"], 2062.07, rel_tol=1e-6)
    assert ptot["total_clean_galaxies"] == 39_264_945
    assert dtot["total_clean_galaxies"] == 102_659_867
    assert ptot["total_matched_pairs"] == 28_942
    assert dtot["total_matched_pairs"] == 110_008
    assert sum(prim["pair_sep_hist_0p5_to_10p0_step0p5"]) == ptot["total_matched_pairs"]

    area = ptot["exact_surveyed_area_deg2"]
    area_ratio = area / cosmos["area_deg2"]
    assert area_ratio > 1250.0

    # 2. Verify E-mode vs 90-deg-rotated B-mode null parity
    assert ptot["E_mode_chains_K_ge_3"] == 1 and ptot["B_mode_chains_K_ge_3"] == 0
    assert ptot["E_mode_chains_K_ge_4"] == 0 and ptot["B_mode_chains_K_ge_4"] == 0

    e_hist = {int(k): v for k, v in deep["E_mode_hist_by_K"].items()}
    b_hist = {int(k): v for k, v in deep["B_mode_hist_by_K"].items()}
    assert sum(e_hist.values()) == dtot["E_mode_K_ge_3"] == 158
    assert sum(b_hist.values()) == dtot["B_mode_K_ge_3"] == 155
    assert sum(v for k, v in e_hist.items() if k >= 4) == dtot["E_mode_K_ge_4"] == 44
    assert sum(v for k, v in b_hist.items() if k >= 4) == dtot["B_mode_K_ge_4"] == 45
    assert sum(v for k, v in e_hist.items() if k >= 5) == dtot["E_mode_K_ge_5"] == 22
    assert sum(v for k, v in b_hist.items() if k >= 5) == dtot["B_mode_K_ge_5"] == 22
    assert math.isclose(dtot["E_mode_K_ge_3"] / dtot["B_mode_K_ge_3"], dtot["E_over_B_K3"], abs_tol=1e-4)
    assert math.isclose(dtot["E_mode_K_ge_4"] / dtot["B_mode_K_ge_4"], dtot["E_over_B_K4"], abs_tol=1e-4)
    assert dtot["E_mode_K_ge_5"] / dtot["B_mode_K_ge_5"] == 1.0

    # 3. Verify total synthetic injections (480 primary + 576 deep = 1,056)
    n_inj_prim = sum(v["n_injected"] for v in prim["synthetic_string_injections"].values())
    n_inj_deep = sum(v["n_injected"] for v in deep["synthetic_injections_15arcmin"].values())
    assert n_inj_prim == 480 and n_inj_deep == 576 and (n_inj_prim + n_inj_deep) == 1056

    # 4. Recompute 95% CL abundance bounds and compare with injection_recovery.csv
    mu95_prim = _poisson_ul95_one_count()
    assert math.isclose(mu95_prim, prim["poisson_95cl_upper_limit_signal"], abs_tol=1e-5)
    mu95_d4 = deep["profile_poisson_95cl_excess_K4"]

    print(f"Euclid DR1 Wide Survey: {ptot['partitions_ok']}/768 partitions, {ptot['total_raw_sources']:,} sources, {area:.2f} deg^2 ({area_ratio:.1f}x COSMOS)")
    print(f"Clean galaxies: {ptot['total_clean_galaxies']:,} (VIS<=23.5) | {dtot['total_clean_galaxies']:,} (VIS<=24.5)")
    print(f"Deep E/B parity: K>=3 {dtot['E_mode_K_ge_3']} vs {dtot['B_mode_K_ge_3']} ({dtot['E_over_B_K3']:.4f}), "
          f"K>=4 {dtot['E_mode_K_ge_4']} vs {dtot['B_mode_K_ge_4']} ({dtot['E_over_B_K4']:.4f}), "
          f"K>=5 {dtot['E_mode_K_ge_5']} vs {dtot['B_mode_K_ge_5']} (1.0000)")
    print(f"Synthetic injections verified: {n_inj_prim} primary + {n_inj_deep} deep = {n_inj_prim + n_inj_deep}")
    print("\nCalibrated 95% CL 1-deg Cosmic-String Abundance Bounds (per 1,000 deg^2):")
    print(f"{'Gmu':>8} {'8pi*Gmu':>8} {'eps_5m':>8} {'eps_15m_K3':>11} {'eps_15m_K4':>11} {'P(1deg)':>8} {'Lim_Prim':>9} {'Lim_D4':>9} {'vs_COSMOS':>10}")

    for row in inj_rows:
        g = row["Gmu"]
        d_rec = deep["synthetic_injections_15arcmin"][g]
        p_rec = prim["synthetic_string_injections"].get(g)
        eps_d3 = d_rec["eps_K3_per_15arcmin"]
        eps_d4 = d_rec["eps_K4_per_15arcmin"]
        p1deg = 1.0 - (1.0 - eps_d3) ** 4
        assert math.isclose(p1deg, float(row["prob_1deg_deep_K3"]), abs_tol=1e-4)

        lim_p = None
        if p_rec and p_rec["recovery_efficiency"] > 0:
            eps_p = p_rec["recovery_efficiency"]
            lim_p = (mu95_prim / (1.0 - (1.0 - eps_p) ** 12)) * (1000.0 / area)
            assert math.isclose(lim_p, float(row["limit_1deg_per_1000deg2_primary"]), abs_tol=0.02)

        lim_d4 = None
        if eps_d4 > 0:
            lim_d4 = (mu95_d4 / (1.0 - (1.0 - eps_d4) ** 4)) * (1000.0 / area)
            assert math.isclose(lim_d4, float(row["limit_1deg_per_1000deg2_deep_K4"]), abs_tol=0.02)

        best = lim_p if lim_p is not None else lim_d4
        improv = cosmos["limit_1deg_strings_per_1000deg2"] / best if (best and float(g) >= cosmos["min_tension_Gmu"]) else None
        if improv is not None:
            assert math.isclose(improv, float(row["improvement_vs_hst_cosmos"]), abs_tol=0.2)

        ep_str = f"{100 * p_rec['recovery_efficiency']:5.1f}%" if p_rec else "   —  "
        lp_str = f"{lim_p:9.2f}" if lim_p is not None else "        —"
        ld4_str = f"{lim_d4:9.2f}" if lim_d4 is not None else "        —"
        imp_str = f"{improv:9.1f}x" if improv is not None else "         —"
        print(
            f"{g:>8} {float(row['dtheta_max_arcsec']):7.3f}\" "
            f"{ep_str:>8} {100*eps_d3:10.1f}% {100*eps_d4:10.1f}% {100*p1deg:7.2f}% "
            f"{lp_str} {ld4_str} {imp_str}"
        )

    # 5. Verify vetted primary candidate and K>=5 nearby-galaxy associations
    cand = vetted["primary_vis23p5_5arcmin_candidate"]
    assert cand["partition"] == "5_8478" and cand["k"] == 3 and len(cand["pair_details"]) == 3
    assert cand["withheld_segment_extension_test"]["additional_duplicated_pairs"] == 0
    assert len(vetted["deep_E_mode_K_ge_5_chains"]) == 22
    assert all(c["host_association"] for c in vetted["deep_E_mode_K_ge_5_chains"])
    assert all(c["host_association"] for c in vetted["deep_B_mode_K_ge_5_logged_chains"])
    print("\nAll assertions passed: survey totals, E/B parity, 1,056 injections, 95% CL bounds, and candidate vetting verified.")


def make_plot() -> None:
    import numpy as np
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    from PIL import Image

    summary = json.loads((HERE / "summary.json").read_text(encoding="utf-8"))
    prim = summary["primary_run_vis23p5_5arcmin"]
    deep = summary["deep_extension_vis24p5_15arcmin"]
    cosmos = summary["hst_cosmos_benchmark"]

    plt.rcParams.update({
        "font.family": "DejaVu Sans",
        "font.size": 10,
        "axes.titlesize": 11,
        "axes.titleweight": "bold",
        "axes.labelsize": 10,
        "axes.edgecolor": "#333333",
        "axes.linewidth": 0.9,
        "legend.frameon": True,
        "legend.framealpha": 0.94,
        "legend.fontsize": 8.3,
    })

    fig, axes = plt.subplots(2, 2, figsize=(12.8, 9.0))
    fig.suptitle(
        "Euclid DR1 (2,062.07 deg², 102.66M Galaxies) Cosmic-String Duplication Chain Search & Gμ Bound",
        fontsize=12.8, fontweight="bold", y=0.985,
    )

    # Panel A: E-mode vs 90-deg rotated B-mode null control
    ax = axes[0, 0]
    ks = np.arange(3, 10)
    e_cnt = np.array([deep["E_mode_hist_by_K"].get(str(k), 0) for k in ks])
    b_cnt = np.array([deep["B_mode_hist_by_K"].get(str(k), 0) for k in ks])
    w = 0.36
    ax.bar(ks - w / 2, e_cnt, width=w, color="#1f5a99", edgecolor="#111111", lw=0.6,
           label=f"E-mode (Vilenkin–Sazhin ⊥): N(K≥3)={deep['totals']['E_mode_K_ge_3']}")
    ax.bar(ks + w / 2, b_cnt, width=w, color="#d97706", edgecolor="#111111", lw=0.6, alpha=0.88,
           label=f"B-mode (90°-rotated null ∥): N(K≥3)={deep['totals']['B_mode_K_ge_3']}")
    ax.set_yscale("log")
    ax.set_ylim(0.5, 420)
    ax.set_xticks(ks)
    ax.set_xlabel("Collinear Matched-Pair Multiplicity  K  (15' Strip, VIS 18–24.5)")
    ax.set_ylabel("Chain Count Across 2,062.07 deg²")
    ax.set_title("A. E-Mode Signal vs. 90°-Rotated B-Mode Null Control")
    ax.grid(True, axis="y", which="both", ls=":", alpha=0.45)
    ax.legend(loc="upper right")
    ax.text(
        0.31, 0.56,
        "E/B = 1.019 (K≥3), 0.978 (K≥4), 1.000 (K≥5)\n"
        "Primary VIS≤23.5 (5' strip): E=1, B=0 (K=3); 0 at K≥4\n"
        "100% of K≥5 in E & B = shredded NGC/M81/Fornax galaxies",
        transform=ax.transAxes, fontsize=7.9,
        bbox=dict(boxstyle="round,pad=0.35", fc="white", ec="#aaaaaa", alpha=0.95),
    )

    # Panel B: Matched galaxy-pair separation distribution
    ax = axes[0, 1]
    edges = np.linspace(0.5, 10.0, 20)
    mids = 0.5 * (edges[:-1] + edges[1:])
    hist = np.array(prim["pair_sep_hist_0p5_to_10p0_step0p5"], dtype=float)
    ax.bar(mids, hist, width=0.44, color="#2b6cb0", alpha=0.84, edgecolor="#1a365d", lw=0.5,
           label="Matched Euclid DR1 pairs (N = 28,942, VIS ≤ 23.5)")
    fit_m = (mids >= 3.5) & (mids <= 9.5)
    slope = float(np.sum(mids[fit_m] * hist[fit_m]) / np.sum(mids[fit_m] ** 2))
    ax.plot(mids, slope * mids, "r--", lw=1.8, label="Uniform geometric scaling (dN/dθ ∝ θ)")
    ax.axvspan(0.5, 1.5, color="#c62828", alpha=0.10, label="MER deblending / resolution roll-off (< 1.5\")")
    ax.set_xlabel("Galaxy Pair Separation  Δθ  (arcsec)")
    ax.set_ylabel("Matched Pair Count per 0.5\" Bin")
    ax.set_title("B. Photometrically & Morphologically Matched Pair Separations")
    ax.set_xlim(0.4, 10.1)
    ax.grid(True, ls=":", alpha=0.45)
    ax.legend(loc="upper left", fontsize=8.0)

    # Panel C: Calibrated synthetic injection-recovery curves
    ax = axes[1, 0]
    gmus_d = np.array([1e-7, 2e-7, 3e-7, 5e-7, 1e-6, 2e-6])
    eps_d_k3 = np.array([deep["synthetic_injections_15arcmin"][f"{g:.1e}"]["eps_K3_per_15arcmin"] for g in gmus_d])
    eps_d_k4 = np.array([deep["synthetic_injections_15arcmin"][f"{g:.1e}"]["eps_K4_per_15arcmin"] for g in gmus_d])
    p_1deg_k3 = 1.0 - (1.0 - eps_d_k3) ** 4
    gmus_p = np.array([1e-7, 2e-7, 5e-7, 1e-6, 2e-6])
    eps_p_k3 = np.array([prim["synthetic_string_injections"][f"{g:.1e}"]["recovery_efficiency"] for g in gmus_p])

    ax.plot(gmus_d, 100 * p_1deg_k3, "s-", color="#1a8c5b", lw=2.3, ms=6.2, label="1° straight string (4×15' deep, K≥3)")
    ax.plot(gmus_d, 100 * eps_d_k3, "o-", color="#1f5a99", lw=2.1, ms=6.2, label="Single 15' segment (VIS≤24.5, K≥3)")
    ax.plot(gmus_d, 100 * eps_d_k4, "^--", color="#7b2cbf", lw=1.8, ms=5.8, label="Single 15' segment (VIS≤24.5, K≥4)")
    ax.plot(gmus_p, 100 * eps_p_k3, "d:", color="#d97706", lw=1.9, ms=5.8, label="Single 5' segment (Primary VIS≤23.5, K≥3)")
    ax.axhline(50.0, color="#666666", ls=":", lw=1.2)
    ax.set_xscale("log")
    ax.set_xlim(8e-8, 2.5e-6)
    ax.set_ylim(-5, 127)
    ax.set_yticks([0, 20, 40, 60, 80, 100])
    ax.set_xlabel("Dimensionless Cosmic-String Tension  Gμ / c²")
    ax.set_ylabel("Calibrated Injection-Recovery Efficiency  (%)")
    ax.set_title("C. Synthetic Cosmic-String Recovery in Real Euclid DR1 Catalogs")
    ax.grid(True, which="both", ls=":", alpha=0.45)
    ax.legend(loc="upper center", ncol=2, fontsize=7.3, columnspacing=0.9, handlelength=2.0)

    # Panel D: Optical cosmic-string sky-density 95% CL upper limit
    ax = axes[1, 1]
    area = prim["totals"]["exact_surveyed_area_deg2"]
    mu95_p = prim["poisson_95cl_upper_limit_signal"]
    mu95_d4 = deep["profile_poisson_95cl_excess_K4"]
    mu95_d3 = deep["profile_poisson_95cl_excess_K3"]

    valid_d4 = eps_d_k4 > 0.005
    valid_d3 = eps_d_k3 > 0.005
    valid_p = eps_p_k3 > 0.005

    n1deg_d3 = (mu95_d3 / (1.0 - (1.0 - eps_d_k3[valid_d3]) ** 4)) * (1000.0 / area)
    n1deg_d4 = (mu95_d4 / (1.0 - (1.0 - eps_d_k4[valid_d4]) ** 4)) * (1000.0 / area)
    n1deg_p = (mu95_p / (1.0 - (1.0 - eps_p_k3[valid_p]) ** 12)) * (1000.0 / area)

    ax.plot(gmus_p[valid_p], n1deg_p, "d-", color="#d97706", lw=2.2, ms=6.2,
            label="Euclid DR1 Primary (VIS≤23.5, E=1 vs B=0)")
    ax.plot(gmus_d[valid_d4], n1deg_d4, "^-", color="#7b2cbf", lw=2.2, ms=6.2,
            label="Euclid DR1 Deep K≥4 (VIS≤24.5, E=44 vs B=45)")
    ax.plot(gmus_d[valid_d3], n1deg_d3, "o-", color="#1f5a99", lw=2.0, ms=5.8,
            label="Euclid DR1 Deep K≥3 (VIS≤24.5, E=158 vs B=155)")
    ax.fill_between(gmus_p[valid_p], n1deg_p, 2e4, color="#d97706", alpha=0.08)

    ax.hlines(cosmos["limit_1deg_strings_per_1000deg2"], 3e-7, 2.2e-6, colors="#c62828", linestyles="--", lw=2.0,
              label="HST/COSMOS optical bound (1.64 deg², Christiansen+2011)")
    ax.axvline(3.0e-7, color="#c62828", ls=":", lw=1.2, alpha=0.7)
    ax.set_xscale("log")
    ax.set_yscale("log")
    ax.set_xlim(1.5e-7, 2.4e-6)
    ax.set_ylim(1.0, 1.0e4)
    ax.set_xlabel("Dimensionless Cosmic-String Tension  Gμ / c²")
    ax.set_ylabel("95% CL Limit: 1° Strings per 1,000 deg²")
    ax.set_title("D. Euclid DR1 Optical Cosmic-String Abundance Limit (1,250× Area)")
    ax.grid(True, which="both", ls=":", alpha=0.45)
    ax.legend(loc="center right", bbox_to_anchor=(0.99, 0.56), fontsize=7.6)

    plt.tight_layout(rect=[0, 0, 1, 0.96])
    ASSETS.mkdir(parents=True, exist_ok=True)
    tmp_png = ASSETS / "_tmp_figure.png"
    out_webp = ASSETS / "figure.webp"
    fig.savefig(tmp_png, dpi=150)
    plt.close(fig)

    im = Image.open(tmp_png).convert("RGB")
    # Scale to crisp 1600px wide and save WebP under 150 KB
    target_w = 1600
    target_h = int(round(im.height * (target_w / im.width)))
    im = im.resize((target_w, target_h), Image.Resampling.LANCZOS)
    for q in (84, 78, 72, 66):
        im.save(out_webp, "WEBP", quality=q, method=6)
        if out_webp.stat().st_size <= 148 * 1024:
            break
    tmp_png.unlink(missing_ok=True)
    print(f"Saved {out_webp} ({out_webp.stat().st_size / 1024:.1f} KB, quality={q})")


def main() -> None:
    ap = argparse.ArgumentParser(description="Verify Euclid DR1 cosmic-string bound tables and optionally render figure.")
    ap.add_argument("--plot", action="store_true", help="Regenerate findings/assets/.../figure.webp")
    args = ap.parse_args()
    verify()
    if args.plot:
        make_plot()


if __name__ == "__main__":
    main()
