#!/usr/bin/env python3
"""
Reproduce and verify all headline tables, controls, and calibrated 95% CL upper bounds for:
  1. Cross-mass-scale (8.5 M_sun -> 3.76e7 M_sun) NICER + XMM-Newton EPIC-pn X-ray
     reverberation EM-echo reflectivity search (R_EM <= 0.0330).
  2. 7.46 Ms NICER + RXTE hard-surface thermonuclear ignition search across 12 accreting
     BHXRBs calibrated against 5 NS LMXB controls (R_95 <= 0.040 day^-1).
  3. 370.67M-star Gaia DR4 signed 2D astrometric deflection-field search (+M IMBHs vs.
     -M repulsive wormholes; f_DM,95 <= 0.209 vs. <= 0.202 at |M| = 10^5 M_sun).

Usage:
  python3 findings/code/xray-reverberation-em-echoes-ignition-gaia-dr4-signed-deflection/reproduce.py
  python3 findings/code/xray-reverberation-em-echoes-ignition-gaia-dr4-signed-deflection/reproduce.py --figures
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
ASSETS = HERE.parent.parent / "assets" / HERE.name
POISSON_MU95_N0 = -math.log(0.05)  # 2.995732273553991
POISSON_MU95_N5 = 10.51303491      # exact upper 95% CL for N=5 observed counts
RHO_DM_MSUN_KPC3 = 1.0e7           # 0.010 M_sun pc^-3


def load_csv(name: str) -> list[dict[str, str]]:
    with (HERE / name).open(newline="", encoding="utf-8") as fh:
        return list(csv.DictReader(fh))


def load_json(name: str):
    return json.loads((HERE / name).read_text(encoding="utf-8"))


def verify_all() -> None:
    reverb_rows = load_csv("xray_reverberation_summary.csv")
    ign_rows = load_csv("surface_ignition_summary.csv")
    gaia_inj_rows = load_csv("gaia_signed_deflection_injections.csv")
    gaia_bnd_rows = load_csv("gaia_signed_deflection_density_bounds.csv")

    xray = load_json("xray_echo_and_ignition_results.json")
    audit = load_json("forensic_burst_audit.json")
    gaia = load_json("gaia_signed_deflection_results.json")
    gaia_s2 = load_json("gaia_signed_deflection_stage2_audit.json")

    print("=" * 78)
    print("1. CROSS-MASS-SCALE X-RAY REVERBERATION & EM HORIZON-ECHO SEARCH")
    print("=" * 78)
    reverb_by_id = {r["target_id"]: r for r in reverb_rows}
    for tid in ["MAXI_J1820+070", "Swift_J1727.8-1613", "1H_0707-495", "IRAS_13224-3809", "Ark_564"]:
        r = reverb_by_id[tid]
        print(
            f"  Control {tid:18s} ({r['instrument']:18s}): "
            f"lag={float(r['primary_lag_s']):+.6f} s, SNR={float(r['primary_lag_snr']):+.2f} sigma, "
            f"R_EM,95={float(r['median_R_ul95']):.4f}"
        )

    stacks = xray["xray_reverberation_em_echo"]["cross_mass_stacks"]
    for key in ["BHXRB_10Msun", "NLS1_1e6_1e7Msun", "ALL_6_DECADES"]:
        st = stacks[key]
        med_r95 = statistics.median(st["R_ul95"])
        min_r95 = min(st["R_ul95"])
        max_c = max(st["snr_causal"])
        max_a = max(st["snr_acausal"])
        print(
            f"  Stack {key:18s}: max causal={max_c:+.2f}s (acausal={max_a:+.2f}s), "
            f"median R_EM,95={med_r95:.4f}, tightest={min_r95:.4f}"
        )

    all_r95 = stacks["ALL_6_DECADES"]["R_ul95"]
    assert abs(statistics.median(all_r95) - 0.0330) < 0.0005
    assert abs(min(all_r95) - 0.0229) < 0.0005
    assert max(stacks["ALL_6_DECADES"]["snr_causal"]) < 4.5

    # Verify synthetic photon-level injection recovery in flagship AGN at R_true = 0.30
    xmm_by_id = {t["target_id"]: t for t in xray["xray_reverberation_em_echo"]["xmm_nls1_agn"]}
    inj_snrs = {}
    for tid in ["1H_0707-495", "IRAS_13224-3809", "Ark_564", "MCG-6-30-15"]:
        vals = [x["snr_rec"] for x in xmm_by_id[tid]["injections"] if abs(x["R_true"] - 0.30) < 1e-6]
        inj_snrs[tid] = sum(vals) / len(vals)
    print(
        "  AGN synthetic injection mean SNR (R_true=0.30): "
        + ", ".join(f"{k}={v:.1f}s" for k, v in inj_snrs.items())
    )
    assert min(inj_snrs.values()) > 7.5

    print("\n" + "=" * 78)
    print("2. NICER + RXTE HARD-SURFACE THERMONUCLEAR IGNITION BOUND")
    print("=" * 78)
    ns_rows = [r for r in ign_rows if r["class"] == "NS_Control"]
    bh_rows = [r for r in ign_rows if r["class"] == "BHXRB"]
    ns_exp_ks = sum(float(r["total_exp_ks"]) for r in ns_rows)
    ns_fred = sum(int(r["fred_hits"]) for r in ns_rows)
    ns_cool = sum(int(r["thermonuclear_confirmed"]) for r in ns_rows)
    bh_nicer_ks = sum(float(r["nicer_exp_ks"]) for r in bh_rows)
    bh_rxte_ks = sum(float(r["rxte_exp_ks"]) for r in bh_rows)
    bh_tot_ks = sum(float(r["total_exp_ks"]) for r in bh_rows)
    bh_raw_cool = sum(int(r["thermonuclear_confirmed"]) for r in bh_rows)

    print(f"  NS controls ({len(ns_rows)}): {ns_exp_ks/1e3:.3f} Ms, {ns_fred} FRED hits, {ns_cool} NICER cooling bursts")
    print(
        f"  BHXRBs      ({len(bh_rows)}): {bh_tot_ks/1e3:.3f} Ms "
        f"(NICER {bh_nicer_ks/1e3:.3f} Ms + RXTE {bh_rxte_ks/1e3:.3f} Ms), "
        f"{bh_raw_cool} raw pre-forensic NICER spikes"
    )
    assert len(ns_rows) == 5 and ns_fred == 107 and ns_cool == 18
    assert len(bh_rows) == 12 and abs(bh_tot_ks / 1e3 - 7.458) < 0.01 and bh_raw_cool == 5

    ns_aud_pass = sum(1 for r in audit if r["is_ns_control"] and r["passes_thermonuclear_bb_box"])
    bh_aud_pass = sum(1 for r in audit if (not r["is_ns_control"]) and r["passes_thermonuclear_bb_box"])
    print(f"  Forensic spectral blackbody box: NS controls {ns_aud_pass}/3 pass, BHXRB spikes {bh_aud_pass}/5 pass")
    assert ns_aud_pass == 3 and bh_aud_pass == 0

    r25 = [
        b for b in xray["surface_ignition_bound"]["aggregate"]["rate_bounds_95cl"]
        if abs(b["t_decay_s"] - 25.0) < 1e-6 and b["eff_exposure_Ms"] > 0
    ]
    for b in r25:
        eff_days = b["eff_exposure_Ms"] * 1e6 / 86400.0
        r95_n0 = POISSON_MU95_N0 / eff_days
        r95_n5 = POISSON_MU95_N5 / eff_days
        print(
            f"  Peak {b['peak_cps']:4.0f} cts/s (tau=25 s): eff={b['mean_completeness']*100:5.1f}%, "
            f"T_eff={b['eff_exposure_Ms']:.3f} Ms -> R_95(N=0)={r95_n0:.3f}/d, R_95(N=5)={r95_n5:.3f}/d"
        )
    best = [b for b in r25 if abs(b["peak_cps"] - 3000.0) < 1e-6][0]
    best_r95 = POISSON_MU95_N0 / (best["eff_exposure_Ms"] * 1e6 / 86400.0)
    assert abs(best_r95 - 0.0398) < 0.001

    print("\n" + "=" * 78)
    print("3. GAIA DR4 SIGNED 2D ASTROMETRIC DEFLECTION FIELD (+M vs -M)")
    print("=" * 78)
    h60 = gaia["eb_histograms"]["60"]
    eb_ratio = (h60["e_rad_pos_gt5"] + h60["e_rad_neg_ltm5"]) / h60["b_curl_abs_gt5"]
    pn_ratio = h60["e_rad_pos_gt5"] / h60["e_rad_neg_ltm5"]
    print(
        f"  Shards: {gaia['n_shards_ok']}/{gaia['n_shards_requested']}, Area: {gaia['total_area_deg2']:.2f} deg^2, "
        f"Raw stars: {gaia['total_raw_stars']:,}, Clean: {gaia['total_clean_stars']:,}"
    )
    print(
        f"  E/B parity (60\"): +E>5s={h60['e_rad_pos_gt5']:,}, -E<-5s={h60['e_rad_neg_ltm5']:,}, "
        f"|B|>5s={h60['b_curl_abs_gt5']:,} -> +E/-E={pn_ratio:.3f}, E/B={eb_ratio:.3f}"
    )
    print(
        f"  Vetting funnel: {gaia['n_raw_candidates_6sigma']:,} raw 6s -> "
        f"{gaia['n_surviving_tomo_b_unbinned']} post-tomo/B -> "
        f"{gaia_s2['n_surviving_clean_lens']} clean lens (+M: {gaia_s2['n_pos_lens_surviving']}, -M: {gaia_s2['n_neg_lens_surviving']})"
    )
    assert abs(pn_ratio - 0.983) < 0.002
    assert abs(eb_ratio - 1.008) < 0.002
    assert gaia_s2["n_surviving_clean_lens"] == 0

    max_fp_b = max(float(r["fp_B_5sigma"]) for r in gaia_inj_rows)
    eff_100_max = max(float(r["eff_6sigma"]) for r in gaia_inj_rows if abs(float(r["mass_msun"])) == 100.0)
    print(f"  Injection B-mode max FP across all {len(gaia_inj_rows)} cells: {max_fp_b*100:.2f}%; |M|=100 M_sun max 6s eff: {eff_100_max*100:.1f}%")
    assert max_fp_b == 0.0 and eff_100_max == 0.0

    for r in gaia_bnd_rows:
        m = float(r["mass_msun"])
        veff = float(r["V_eff_6sigma_kpc3"])
        if veff > 0 and abs(m) >= 10000.0:
            n95_recomp = POISSON_MU95_N0 / veff
            fdm_recomp = abs(m) * n95_recomp / RHO_DM_MSUN_KPC3
            assert abs(n95_recomp - float(r["n_ul95_kpc3"])) / n95_recomp < 0.002
            assert abs(fdm_recomp - float(r["f_DM_ul95"])) / fdm_recomp < 0.002
            print(
                f"  M={m:+9.0f} M_sun ({r['sign']:22s}): V_eff={veff:.5f} kpc^3 -> "
                f"n_95={n95_recomp:6.2f} kpc^-3, f_DM,95={fdm_recomp:.3f}"
            )

    print("\nALL CHECKS PASSED.")


def save_webp_under_150kb(fig, out_webp: pathlib.Path, dpi: int = 165) -> None:
    import io
    from PIL import Image

    out_webp.parent.mkdir(parents=True, exist_ok=True)
    for cur_dpi in (dpi, 145, 130, 115):
        buf = io.BytesIO()
        fig.savefig(buf, format="png", dpi=cur_dpi)
        buf.seek(0)
        im = Image.open(buf).convert("RGB")
        for q in (84, 78, 72, 66, 60):
            wb = io.BytesIO()
            im.save(wb, format="WEBP", quality=q, method=6)
            if wb.tell() <= 148 * 1024:
                out_webp.write_bytes(wb.getvalue())
                print(f"Wrote {out_webp.name} ({wb.tell()/1024:.1f} KB, dpi={cur_dpi}, q={q})")
                return
    raise RuntimeError(f"Could not compress {out_webp.name} below 150 KB")


def generate_figures() -> None:
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    from matplotlib.patches import Rectangle
    import numpy as np

    plt.rcParams.update({
        "font.family": "sans-serif",
        "font.size": 10,
        "axes.titlesize": 11.2,
        "axes.titleweight": "bold",
        "axes.labelsize": 10.2,
        "axes.edgecolor": "#333333",
        "axes.linewidth": 0.9,
        "xtick.direction": "in",
        "ytick.direction": "in",
        "legend.frameon": True,
        "legend.framealpha": 0.93,
        "legend.edgecolor": "#cccccc",
        "grid.alpha": 0.25,
        "figure.facecolor": "white",
    })

    xray = load_json("xray_echo_and_ignition_results.json")
    aud = load_json("forensic_burst_audit.json")
    gaia = load_json("gaia_signed_deflection_results.json")
    s2 = load_json("gaia_signed_deflection_stage2_audit.json")

    # --- Figure 1: Cross-mass-scale X-ray reverberation controls & EM-echo bound ---
    e1 = xray["xray_reverberation_em_echo"]
    nicer = {r["target_id"]: r for r in e1["nicer_bhxrbs"]}
    xmm = {r["target_id"]: r for r in e1["xmm_nls1_agn"]}
    stacks = e1["cross_mass_stacks"]

    fig, axes = plt.subplots(2, 2, figsize=(13.5, 9.6), dpi=165)
    fig.subplots_adjust(hspace=0.36, wspace=0.27, top=0.91, bottom=0.08, left=0.075, right=0.97)
    fig.suptitle(
        r"Cross-Mass-Scale (8.5 $M_\odot$ $\rightarrow$ $3.8\times 10^7\,M_\odot$) X-Ray Reverberation Controls & EM Horizon-Echo Bound $\mathcal{R}_{\rm EM}(\epsilon)$",
        fontsize=12.2, fontweight="bold", y=0.965,
    )

    ax = axes[0, 0]
    for tid, col, mk, lbl in [
        ("MAXI_J1820+070", "#1b5e91", "o", r"MAXI J1820+070 ($8.5\,M_\odot$, NICER)"),
        ("Swift_J1727.8-1613", "#d95f02", "s", r"Swift J1727.8-1613 ($10\,M_\odot$, NICER)"),
    ]:
        rows = [r for r in nicer[tid]["lag_frequency_spectrum"] if 0.2 <= r["f_hz"] <= 60.0 and r["tau_err_s"] < 0.02]
        f = np.array([r["f_hz"] for r in rows])
        tau_ms = np.array([r["tau_s"] * 1e3 for r in rows])
        err_ms = np.array([r["tau_err_s"] * 1e3 for r in rows])
        ax.errorbar(f, tau_ms, yerr=err_ms, fmt=f"-{mk}", color=col, lw=1.6, ms=4.8, capsize=2.2, label=lbl)
    ax.axhline(0.0, color="#333333", lw=0.9, ls="--")
    ax.axhspan(-30, 0, color="#e8f4f8", alpha=0.45, zorder=0)
    ax.set_xscale("log")
    ax.set_xlim(0.25, 55.0)
    ax.set_ylim(-24.0, 22.0)
    ax.set_xlabel("Fourier Frequency $f$ (Hz)")
    ax.set_ylabel("Soft (0.5–1 keV) vs. Hard (2–5 keV) Lag (ms)")
    ax.set_title("(a) Stellar-Mass BHXRB Reverberation Controls (NICER)")
    ax.text(
        0.03, 0.07,
        "Negative lag = soft reverberation\nMAXI J1820: $-3.13$ ms @ 7 Hz ($-25\\sigma$)\nSwift J1727: $-19.9$ ms @ 1.9 Hz ($-31\\sigma$)",
        transform=ax.transAxes, fontsize=8.1, va="bottom",
        bbox=dict(boxstyle="round,pad=0.3", fc="white", ec="#aaaaaa", alpha=0.94),
    )
    ax.grid(True, which="both")
    ax.legend(loc="upper right", fontsize=8.3)

    ax = axes[0, 1]
    for tid, col, mk, lbl in [
        ("1H_0707-495", "#0b775e", "o", r"1H 0707-495 ($2\times 10^6\,M_\odot$, 88 segs)"),
        ("IRAS_13224-3809", "#8e44ad", "s", r"IRAS 13224-3809 ($2\times 10^6\,M_\odot$, 104 segs)"),
        ("Ark_564", "#c0392b", "^", r"Ark 564 ($2.6\times 10^6\,M_\odot$, 62 segs)"),
    ]:
        rows = [r for r in xmm[tid]["lag_frequency_spectrum"] if 1.2e-4 <= r["f_hz"] <= 5e-3 and r["tau_err_s"] < 40.0]
        f = np.array([r["f_hz"] for r in rows])
        tau_s = np.array([r["tau_s"] for r in rows])
        err_s = np.array([r["tau_err_s"] for r in rows])
        ax.errorbar(f, tau_s, yerr=err_s, fmt=f"-{mk}", color=col, lw=1.6, ms=4.8, capsize=2.2, label=lbl)
    ax.axhline(0.0, color="#333333", lw=0.9, ls="--")
    ax.axhspan(-80, 0, color="#e8f4f8", alpha=0.45, zorder=0)
    ax.set_xscale("log")
    ax.set_xlim(1.2e-4, 4.5e-3)
    ax.set_ylim(-65.0, 75.0)
    ax.set_xlabel("Fourier Frequency $f$ (Hz)")
    ax.set_ylabel("Soft (0.3–1 keV) vs. Hard (1–4 keV) Lag (s)")
    ax.set_title("(b) Supermassive NLS1 Reverberation Controls (XMM EPIC-pn)")
    ax.text(
        0.03, 0.07,
        "Blind recovery of canonical soft lags:\n1H 0707-495: $-21.2$ s @ $1.4\\times10^{-3}$ Hz ($-5.0\\sigma$)\nIRAS 13224: $-43.1$ s @ $1.1\\times10^{-3}$ Hz ($-6.8\\sigma$)",
        transform=ax.transAxes, fontsize=8.0, va="bottom",
        bbox=dict(boxstyle="round,pad=0.3", fc="white", ec="#aaaaaa", alpha=0.94),
    )
    ax.grid(True, which="both")
    ax.legend(loc="upper right", fontsize=8.1)

    ax = axes[1, 0]
    st_all = stacks["ALL_6_DECADES"]
    xi = np.array(st_all["xi_grid"])
    ax.plot(xi, st_all["snr_causal"], color="#1b5e91", lw=1.9, label=r"Causal EM-Echo Stack ($+ \Delta t_{\rm echo}$, 10 BHs)")
    ax.plot(xi, st_all["snr_acausal"], color="#d95f02", lw=1.3, ls="--", alpha=0.85, label=r"Acausal Null Control ($- \Delta t_{\rm echo}$)")
    ax.axhline(4.5, color="#c0392b", lw=1.1, ls="-.", label=r"Pre-registered $4.5\sigma$ discovery gate")
    ax.axhline(0.0, color="#444444", lw=0.7)
    ax.axvspan(350, 420, color="#f4e6ff", alpha=0.55, zorder=0)
    ax.text(335, 3.85, "Planck wall\n($\\ell_{\\rm ECO}\\sim\\ell_{\\rm Pl}$)", ha="right", va="top", fontsize=7.9, color="#6c3483", fontweight="bold")
    ax.set_xscale("log")
    ax.set_xlim(15.0, 450.0)
    ax.set_ylim(-3.5, 5.2)
    ax.set_xlabel(r"Dimensionless Echo Delay $\xi = \Delta t_{\rm echo} / (GM/c^3) = 4|\ln\epsilon|$")
    ax.set_ylabel(r"Cross-Mass Stacked Echo Significance ($\sigma$)")
    ax.set_title("(c) 6-Decade Coherent EM-Echo Matched Filter vs. Acausal Null")
    ax.grid(True, which="both")
    ax.legend(loc="lower left", fontsize=8.1)

    ax_top = ax.twiny()
    ax_top.set_xscale("log")
    ax_top.set_xlim(ax.get_xlim())
    xi_ticks = [20, 46, 92, 184, 368]
    ax_top.set_xticks(xi_ticks)
    ax_top.set_xticklabels([f"{-x/(4*math.log(10)):.0f}" for x in xi_ticks], fontsize=8.5)
    ax_top.set_xlabel(r"$\log_{10}(\epsilon = \ell_{\rm ECO}/r_s)$", fontsize=9.0, labelpad=4)

    ax = axes[1, 1]
    st_bh = stacks["BHXRB_10Msun"]
    st_agn = stacks["NLS1_1e6_1e7Msun"]
    ax.plot(xi, st_bh["R_ul95"], color="#d95f02", lw=1.6, ls="--", label=r"5 NICER BHXRBs ($8.5$–$21\,M_\odot$, med $\mathcal{R}_{95}=0.064$)")
    ax.plot(xi, st_agn["R_ul95"], color="#0b775e", lw=1.7, ls="-.", label=r"5 XMM NLS1 AGN ($2\times10^6$–$3.8\times10^7\,M_\odot$, med $0.027$)")
    ax.plot(xi, st_all["R_ul95"], color="#1b5e91", lw=2.3, label=r"Combined 6-Decade Stack (med $\mathcal{R}_{95}=0.033$)")
    ax.fill_between(xi, st_all["R_ul95"], 1.0, color="#1b5e91", alpha=0.10)
    ax.axvspan(350, 420, color="#f4e6ff", alpha=0.45, zorder=0)
    ax.set_xscale("log")
    ax.set_yscale("log")
    ax.set_xlim(15.0, 450.0)
    ax.set_ylim(0.0022, 0.75)
    ax.set_xlabel(r"Dimensionless Echo Delay $\xi = \Delta t_{\rm echo} / (GM/c^3)$")
    ax.set_ylabel(r"95% CL Upper Bound on $\mathcal{R}_{\rm EM}(\epsilon)$")
    ax.set_title(r"(d) Cross-Mass-Scale 95% CL Bound on $\mathcal{R}_{\rm EM}(\epsilon)$ & Calibration")
    ax.grid(True, which="both")
    ax.legend(loc="upper right", fontsize=8.0)

    ins = ax.inset_axes([0.10, 0.08, 0.42, 0.27])
    r_vals = [0.05, 0.15, 0.30, 0.50]
    for tid, col, lbl in [("1H_0707-495", "#0b775e", "1H 0707"), ("IRAS_13224-3809", "#8e44ad", "IRAS 13224"), ("Ark_564", "#c0392b", "Ark 564")]:
        injs = xmm[tid]["injections"]
        snrs = [np.mean([x["snr_rec"] for x in injs if abs(x["R_true"] - rv) < 1e-6]) for rv in r_vals]
        ins.plot(r_vals, snrs, "-o", color=col, lw=1.4, ms=3.5, label=lbl)
    ins.axhline(4.5, color="#333333", lw=0.8, ls=":")
    ins.set_xlabel(r"Injected $\mathcal{R}_{\rm EM}$", fontsize=7.5, labelpad=1)
    ins.set_ylabel("Rec. SNR", fontsize=7.5, labelpad=1)
    ins.set_title("Photon-Level Injection Calibration", fontsize=7.6, pad=2)
    ins.tick_params(labelsize=7.1)
    ins.legend(loc="upper left", fontsize=6.5, frameon=False)
    ins.grid(True, alpha=0.3)

    save_webp_under_150kb(fig, ASSETS / "xray_reverberation_controls_and_em_echo.webp")
    plt.close(fig)

    # --- Figure 2: NICER + RXTE Hard-Surface Thermonuclear Ignition Bound ---
    e2 = xray["surface_ignition_bound"]
    fig, axes = plt.subplots(2, 2, figsize=(13.8, 9.6), dpi=165)
    fig.subplots_adjust(hspace=0.35, wspace=0.25, top=0.91, bottom=0.08, left=0.115, right=0.97)
    fig.suptitle(
        "NICER + RXTE Hard-Surface Thermonuclear Ignition Bound Across 7.46 Ms of 12 Accreting BHXRBs vs. 5 NS LMXB Controls",
        fontsize=12.2, fontweight="bold", y=0.965,
    )

    ax = axes[0, 0]
    bh_list = sorted(e2["bhxrb_targets"], key=lambda r: -r["total_exp_s"])
    names = [r["target_id"].replace("_", " ") for r in bh_list]
    n_ks = np.array([r["nicer_exp_s"] / 1e3 for r in bh_list])
    x_ks = np.array([r["rxte_exp_s"] / 1e3 for r in bh_list])
    y_pos = np.arange(len(names))
    ax.barh(y_pos, x_ks, color="#2b8cbe", label=f"RXTE PCA ({sum(x_ks)/1e3:.2f} Ms)")
    ax.barh(y_pos, n_ks, left=x_ks, color="#d95f02", label=f"NICER XTI ({sum(n_ks)/1e3:.2f} Ms)")
    ax.set_yticks(y_pos)
    ax.set_yticklabels(names, fontsize=8.3)
    ax.invert_yaxis()
    ax.set_xlabel("Cleaned Good-Time-Interval Exposure (ks)")
    ax.set_title("(a) Accreting BHXRB Sample Exposure (Total = 7.46 Ms, 0 Confirmed Bursts)")
    ax.grid(True, axis="x")
    ax.legend(loc="lower right", fontsize=8.5)
    for i, tot in enumerate(n_ks + x_ks):
        ax.text(tot + 18, i, f"{tot:.0f} ks", va="center", fontsize=7.6, color="#333333")
    ax.set_xlim(0, max(n_ks + x_ks) * 1.18)

    ax = axes[0, 1]
    ns_ex = [r for r in aud if r["is_ns_control"] and r["target_id"] == "Aql_X-1"][0]
    bh_soft = [r for r in aud if (not r["is_ns_control"]) and r["target_id"] == "MAXI_J1820+070"][0]
    bh_part = [r for r in aud if (not r["is_ns_control"]) and r["target_id"] == "GX_339-4"][0]
    t_rel = np.array(ns_ex["t_rel_s"])

    def _norm_excess_centered(r):
        arr = np.array(r["lc_full"], dtype=float)
        ex = arr - np.median(arr[:12])
        pk_i = int(np.argmax(ex[:35]))
        ex_s = np.roll(ex, 20 - pk_i)
        return ex_s / max(np.max(ex_s), 1.0)

    ax.plot(t_rel, _norm_excess_centered(ns_ex), color="#0b775e", lw=2.3, label=f"NS Control: Aql X-1 ($\\langle E_{{\\rm pk}}\\rangle={ns_ex['net_mean_E_peak_keV']:.2f}\\to{ns_ex['net_mean_E_tail_keV']:.2f}$ keV)")
    ax.plot(t_rel, _norm_excess_centered(bh_soft), color="#d95f02", lw=1.6, ls="--", label=f"BH Veto (soft): MAXI J1820 ($\\langle E_{{\\rm pk}}\\rangle={bh_soft['net_mean_E_peak_keV']:.2f}$ keV, $f_{{<1}}=38\\%$)")
    ax.plot(t_rel, _norm_excess_centered(bh_part), color="#c0392b", lw=1.6, ls=":", label=f"BH Veto (particle): GX 339-4 ($\\langle E_{{\\rm pk}}\\rangle={bh_part['net_mean_E_peak_keV']:.2f}$ keV, $f_{{>7}}=32\\%$)")
    ax.axvline(0.0, color="#666666", lw=0.8, ls="-.")
    ax.set_xlim(-15, 55)
    ax.set_ylim(-0.15, 1.18)
    ax.set_xlabel("Time Relative to Peak $t - t_{\\rm peak}$ (s)")
    ax.set_ylabel("Normalized 0.5–10 keV Excess Flux")
    ax.set_title("(b) Real NS Type-I Burst vs. Forensically Vetoed BHXRB Spikes")
    ax.grid(True)
    ax.legend(loc="upper right", fontsize=7.9)

    ax = axes[1, 0]
    ns_aud = [r for r in aud if r["is_ns_control"]]
    bh_aud = [r for r in aud if not r["is_ns_control"]]
    _contam = lambda r: max(r["frac_excess_lt1keV"], r["frac_excess_gt7keV"])

    ax.scatter([r["net_mean_E_peak_keV"] for r in ns_aud], [_contam(r) for r in ns_aud], s=130, color="#0b775e", marker="*", edgecolor="#111111", zorder=5, label="Confirmed NS Type-I Bursts (3/3 in BB box)")
    ax.scatter([r["net_mean_E_peak_keV"] for r in bh_aud], [_contam(r) for r in bh_aud], s=75, color="#c0392b", marker="X", edgecolor="#111111", zorder=5, label="Vetoed BHXRB Candidates (0/5 in BB box)")
    ns_offsets = {"4U_1636-536": (-56, -15), "Aql_X-1": (6, 8), "4U_1728-34": (6, 6)}
    for r in ns_aud:
        ox, oy = ns_offsets.get(r["target_id"], (6, 6))
        ax.annotate(r["target_id"].replace("_", " "), (r["net_mean_E_peak_keV"], _contam(r)), textcoords="offset points", xytext=(ox, oy), fontsize=8.0, color="#0b775e", fontweight="bold")
    offsets_bh = {"1200120103": (-18, 12), "2200120313": (10, 2), "2200120312": (10, -12), "4690010111": (-62, -16), "1133010141": (-72, -16)}
    for r in bh_aud:
        lbl = f"{r['target_id'].replace('_', ' ')} ({r['obsid'][-4:]})"
        ox, oy = offsets_bh.get(r["obsid"], (6, 4))
        ax.annotate(lbl, (r["net_mean_E_peak_keV"], _contam(r)), textcoords="offset points", xytext=(ox, oy), fontsize=7.5, color="#922b21")

    ax.add_patch(Rectangle((2.3, 0.0), 2.2, 0.12, fc="#e6f7ee", ec="#0b775e", lw=1.2, ls="--", zorder=1))
    ax.text(3.4, 0.155, "Thermonuclear Blackbody Box\n(3/3 NS Controls, 0/5 BHXRBs)", ha="center", va="bottom", fontsize=8.1, color="#0b775e", fontweight="bold", bbox=dict(boxstyle="round,pad=0.25", fc="white", ec="#0b775e", alpha=0.92))
    ax.set_xlim(0.9, 6.1)
    ax.set_ylim(0.0, 0.47)
    ax.set_xlabel(r"Net Excess Mean Photon Energy $\langle E_{\rm peak} \rangle$ (keV, 0.5–10 keV)")
    ax.set_ylabel(r"Non-Blackbody Band Fraction $\max(f_{<1\,\mathrm{keV}},\,f_{>7\,\mathrm{keV}})$")
    ax.set_title("(c) Forensic Spectral Plane: Blackbody Peak vs. Soft/Particle Excess")
    ax.grid(True)
    ax.legend(loc="upper right", fontsize=8.0)

    ax = axes[1, 1]
    r25 = [b for b in e2["aggregate"]["rate_bounds_95cl"] if abs(b["t_decay_s"] - 25.0) < 1e-6 and b["eff_exposure_Ms"] > 0]
    peaks = np.array([b["peak_cps"] for b in r25])
    eff_ms = np.array([b["eff_exposure_Ms"] for b in r25])
    comp = np.array([b["mean_completeness"] for b in r25])
    rate_n0_day = POISSON_MU95_N0 / (eff_ms * 1e6 / 86400.0)
    rate_n5_day = POISSON_MU95_N5 / (eff_ms * 1e6 / 86400.0)
    ax.loglog(peaks, rate_n0_day, "-o", color="#1b5e91", lw=2.3, ms=6.5, label=r"This Work (Forensic Clean $N=0$, 7.46 Ms, 95% CL)")
    ax.loglog(peaks, rate_n5_day, "--s", color="#d95f02", lw=1.6, ms=5.5, label=r"Pre-Veto Conservative ($N=5$ raw, 95% CL)")
    ax.fill_between(peaks, rate_n0_day, 10.0, color="#1b5e91", alpha=0.10)
    ax.axhspan(0.98, 5.85, color="#0b775e", alpha=0.18, label="Measured NS LMXB Control Burst Rate (1.0–5.9 / day)")
    ax.axhline(0.04, color="#555555", lw=1.1, ls=":", label=r"Remillard+2006 RXTE Idealized Bound ($\sim 0.04$ / day)")
    for x, y, c in zip(peaks, rate_n0_day, comp):
        oy = -28 if x != 1000 else -30
        ax.annotate(
            f"{y:.3f}/d\n(eff={c*100:.0f}%)", (x, y), textcoords="offset points", xytext=(0, oy),
            ha="center", fontsize=7.6, color="#1b5e91", fontweight="bold",
            bbox=dict(boxstyle="round,pad=0.15", fc="white", ec="none", alpha=0.82),
        )
    ax.set_xlim(110, 4500)
    ax.set_ylim(0.012, 12.0)
    ax.set_xlabel(r"Transplanted Type-I Burst Peak Count Rate (cts s$^{-1}$, $\tau_{\rm dec}=25$ s)")
    ax.set_ylabel(r"95% CL Thermonuclear Burst Rate ($\mathrm{day}^{-1}$)")
    ax.set_title("(d) Calibrated Hard-Surface Ignition Bound vs. NS Control Rate")
    ax.grid(True, which="both")
    ax.legend(loc="upper right", fontsize=7.9)

    save_webp_under_150kb(fig, ASSETS / "rxte_nicer_surface_ignition_bound.webp")
    plt.close(fig)

    # --- Figure 3: Gaia DR4 Signed Deflection E/B-Mode Null & Controls ---
    fig, axes = plt.subplots(2, 2, figsize=(13.2, 9.6), dpi=165)
    fig.subplots_adjust(hspace=0.33, wspace=0.26, top=0.91, bottom=0.08, left=0.075, right=0.97)
    fig.suptitle(
        "Gaia DR4 Signed 2D Astrometric Deflection Field Across 370.7M Stars (1,071 deg²): E-Mode vs. B-Mode Null & Controls",
        fontsize=12.8, fontweight="bold", y=0.965,
    )

    h60 = gaia["eb_histograms"]["60"]
    edges = np.linspace(-8.0, 8.0, 161)
    ctrs = 0.5 * (edges[:-1] + edges[1:])
    h_er = np.array(h60["hist_E_rad"], dtype=float)
    h_br = np.array(h60["hist_B_curl"], dtype=float)
    tot = max(np.sum(h_er), 1.0)
    g_pdf = np.exp(-0.5 * ctrs ** 2) / math.sqrt(2.0 * math.pi)

    ax = axes[0, 0]
    ax.semilogy(ctrs, np.maximum(h_er / (tot * 0.1), 1e-8), color="#1b5e91", lw=2.0, label=r"Radial $E$-mode ($\nabla\cdot\delta\mu$: $+M$ vs $-M$)")
    ax.semilogy(ctrs, np.maximum(h_br / (tot * 0.1), 1e-8), color="#d95f02", lw=1.6, ls="--", label=r"$90^\circ$-rotated Curl $B$-mode ($\nabla\times\delta\mu$ null)")
    ax.semilogy(ctrs, g_pdf, color="#777777", lw=1.1, ls=":", label=r"Unit Gaussian $\mathcal{N}(0,1)$")
    ax.axvline(0.0, color="#444444", lw=0.7, alpha=0.5)
    ax.set_xlim(-7.8, 7.8)
    ax.set_ylim(2e-6, 0.8)
    ax.set_xlabel(r"Calibrated Signed Significance $Z$ ($-M$ inward $\leftarrow 0 \rightarrow +M$ outward)")
    ax.set_ylabel("Probability Density")
    ax.set_title(r"(a) Signed Radial Divergence $E_{\rm rad}$ vs. Curl $B_{\rm curl}$ ($17.9\times 10^6$ pixels)")
    ax.grid(True, which="major")
    ax.legend(loc="lower center", fontsize=8.5)
    ax.text(
        0.03, 0.94,
        f"$+E>5\\sigma$: {h60['e_rad_pos_gt5']:,}\n$-E<-5\\sigma$: {h60['e_rad_neg_ltm5']:,}\n"
        f"$|B|>5\\sigma$: {h60['b_curl_abs_gt5']:,}\n$E/B$ tail ratio: {(h60['e_rad_pos_gt5']+h60['e_rad_neg_ltm5'])/max(h60['b_curl_abs_gt5'],1):.3f}",
        transform=ax.transAxes, va="top", ha="left", fontsize=8.3,
        bbox=dict(boxstyle="round,pad=0.35", fc="#f8f9fa", ec="#cccccc"),
    )

    ax = axes[0, 1]
    h_em = np.array(h60["hist_E_ms"], dtype=float)
    h_bm = np.array(h60["hist_B_ms"], dtype=float)
    ax.semilogy(ctrs, np.maximum(h_em / (max(np.sum(h_em), 1.0) * 0.1), 1e-8), color="#0b775e", lw=2.0, label=r"Helmholtz Moving-Lens $E_{\rm move}$ (signed)")
    ax.semilogy(ctrs, np.maximum(h_bm / (max(np.sum(h_bm), 1.0) * 0.1), 1e-8), color="#c0392b", lw=1.6, ls="--", label=r"Helmholtz $B_{\rm move}$ null (zero lensing)")
    ax.semilogy(ctrs, g_pdf, color="#777777", lw=1.1, ls=":", label=r"Unit Gaussian $\mathcal{N}(0,1)$")
    ax.axvline(6.0, color="#222222", lw=0.9, ls="-.", alpha=0.65)
    ax.axvline(-6.0, color="#222222", lw=0.9, ls="-.", alpha=0.65)
    ax.set_xlim(-7.8, 7.8)
    ax.set_ylim(2e-6, 0.8)
    ax.set_xlabel(r"Signed Moving-Lens Significance $Z_{\rm move}$ ($-M \leftarrow 0 \rightarrow +M$)")
    ax.set_ylabel("Probability Density")
    ax.set_title("(b) Helmholtz Moving-Lens $E$ vs. $B$ Null & Vetting")
    ax.grid(True, which="major")
    ax.legend(loc="lower center", fontsize=8.5)
    ax.text(
        0.025, 0.955,
        f"Raw $|Z|\\geq 6\\sigma$: {gaia['n_raw_candidates_6sigma']:,}\n"
        f"Tomo + $B$-veto: {gaia['n_surviving_tomo_b_unbinned']}\n"
        f"Clean final: 0 ($+M$: 0, $-M$: 0)",
        transform=ax.transAxes, va="top", ha="left", fontsize=7.8,
        bbox=dict(boxstyle="round,pad=0.3", fc="#fff8e8", ec="#d4a017", alpha=0.95),
    )

    ax = axes[1, 0]
    injs = s2["clean_injection_summary"]
    for fld, d_kpc, col, mk, lbl in [
        ("LMC", 0.25, "#1b5e91", "o", "LMC ($d_L=0.25$ kpc)"),
        ("LMC", 0.50, "#2b8cbe", "s", "LMC ($d_L=0.50$ kpc)"),
        ("LMC", 1.00, "#74a9cf", "^", "LMC ($d_L=1.00$ kpc)"),
        ("Galactic_Bulge", 0.25, "#d95f02", "D", "Bulge ($d_L=0.25$ kpc)"),
    ]:
        pos_pts = sorted([(x["mass_msun"], x["mean_Z_E_signed"]) for x in injs if x["field"] == fld and x["dist_kpc"] == d_kpc and x["mass_msun"] > 0])
        neg_pts = sorted([(abs(x["mass_msun"]), -x["mean_Z_E_signed"]) for x in injs if x["field"] == fld and x["dist_kpc"] == d_kpc and x["mass_msun"] < 0])
        ax.loglog([p[0] for p in pos_pts], [max(p[1], 0.08) for p in pos_pts], color=col, marker=mk, lw=1.9, ms=5.5, label=f"{lbl} ($+M$)")
        ax.loglog([p[0] for p in neg_pts], [max(p[1], 0.08) for p in neg_pts], color=col, marker=mk, lw=1.2, ls="--", ms=4.0, alpha=0.8)
    b_pts = sorted([(x["mass_msun"], abs(x["mean_Z_B_null"])) for x in injs if x["field"] == "LMC" and x["dist_kpc"] == 0.25 and x["mass_msun"] > 0])
    ax.loglog([p[0] for p in b_pts], [max(p[1], 0.08) for p in b_pts], color="#c0392b", marker="x", lw=1.5, ls=":", ms=6, label=r"$|Z_B|$ Null (0.0% FP)")
    ax.axhline(6.0, color="#222222", lw=1.0, ls="-.", alpha=0.8)
    ax.text(120, 6.8, r"$6\sigma$ detection threshold", fontsize=8.5, color="#222222")
    ax.set_xlabel(r"Injected Deflector Mass $|M|$ ($M_\odot$)")
    ax.set_ylabel(r"Recovered Signed $\operatorname{sgn}(M)\cdot \langle Z_E \rangle$")
    ax.set_title("(c) Synthetic $+M$ (Solid) vs. $-M$ (Dashed) Injection Recovery & $B$-Null")
    ax.set_ylim(0.06, 350.0)
    ax.grid(True, which="both")
    ax.legend(loc="upper left", fontsize=8.0, ncol=1)

    ax = axes[1, 1]
    gc_list = []
    tuc = s2["gc_47_tuc_fix"]
    if tuc.get("bg_only"):
        gc_list.append(("47 Tuc\n(NGC 104)", tuc["bg_only"]["Z_E_rad_clean"], tuc["bg_only"]["Z_B_curl_clean"], tuc["bg_only"]["Z_E_lens_clean"], tuc["bg_only"]["Z_B_lens_clean"]))
    for g in gaia["gc_controls"]:
        if "47_Tuc" in g["cluster"]:
            continue
        lbl = g["cluster"].replace("GC_", "").replace("_", " ").replace("NGC", "\n(NGC ") + ")"
        b = g["bg_only"]
        gc_list.append((lbl, b["Z_E_rad"], b["Z_B_curl"], b["Z_E_lens_signed"], b["Z_B_lens_signed"]))
    x_pos = np.arange(len(gc_list))
    bw = 0.19
    ax.bar(x_pos - 1.5 * bw, [g[1] for g in gc_list], width=bw, color="#1b5e91", label=r"$Z_{E,\rm rad}$")
    ax.bar(x_pos - 0.5 * bw, [g[2] for g in gc_list], width=bw, color="#d95f02", label=r"$Z_{B,\rm curl}$")
    ax.bar(x_pos + 0.5 * bw, [g[3] for g in gc_list], width=bw, color="#0b775e", label=r"$Z_{E,\rm lens}$")
    ax.bar(x_pos + 1.5 * bw, [g[4] for g in gc_list], width=bw, color="#c0392b", label=r"$Z_{B,\rm lens}$")
    ax.axhline(0.0, color="#333333", lw=0.8)
    ax.axhline(6.0, color="#666666", lw=0.8, ls="--")
    ax.axhline(-6.0, color="#666666", lw=0.8, ls="--")
    ax.axhspan(-3.0, 3.0, color="#e8f4f8", alpha=0.45, zorder=0)
    ax.set_xticks(x_pos)
    ax.set_xticklabels([g[0] for g in gc_list], fontsize=9.0)
    ax.set_ylim(-6.8, 6.8)
    ax.set_ylabel(r"Signed Control Significance $Z$ ($\sigma$)")
    ax.set_title("(d) Real Globular Cluster Controls (Parallax-Gated Background)")
    ax.grid(True, axis="y")
    ax.legend(loc="upper right", ncol=2, fontsize=8.5)

    save_webp_under_150kb(fig, ASSETS / "gaia_dr4_signed_deflection_eb_modes.webp")
    plt.close(fig)

    # --- Figure 4: Calibrated 95% CL IMBH vs. Negative-Mass Wormhole Bounds ---
    fig, axes = plt.subplots(1, 2, figsize=(13.2, 5.4), dpi=165)
    fig.subplots_adjust(wspace=0.28, top=0.85, bottom=0.14, left=0.08, right=0.97)
    fig.suptitle(
        "Calibrated Gaia DR4 95% CL Constraints on Free-Floating Positive-Mass IMBHs (+M) vs. Negative-Mass Repulsive Wormholes (-M)",
        fontsize=12.0, fontweight="bold", y=0.955,
    )

    bounds = s2["calibrated_density_bounds_95cl"]
    pos_b = [b for b in bounds if b["mass_msun"] > 0 and b["n_ul95_kpc3"] is not None]
    neg_b = [b for b in bounds if b["mass_msun"] < 0 and b["n_ul95_kpc3"] is not None]
    mp = np.array([b["mass_msun"] for b in pos_b])
    np95 = np.array([b["n_ul95_kpc3"] for b in pos_b])
    mn = np.array([abs(b["mass_msun"]) for b in neg_b])
    nn95 = np.array([b["n_ul95_kpc3"] for b in neg_b])

    ax = axes[0]
    ax.loglog(mp, np95, color="#1b5e91", marker="o", lw=2.3, ms=7, label=r"Positive-mass IMBHs / PBHs ($+M$, outward $+E$)")
    ax.loglog(mn, nn95, color="#c0392b", marker="s", lw=2.0, ls="--", ms=6, label=r"Negative-mass repulsive wormholes ($-M$, inward $-E$)")
    ax.fill_between(mp, np95, 1e7, color="#1b5e91", alpha=0.10)
    m_ref = np.geomspace(8e2, 1.5e5, 100)
    n_dm100 = RHO_DM_MSUN_KPC3 / m_ref
    ax.loglog(m_ref, n_dm100, color="#222222", lw=1.3, ls=":", label=r"$100\%$ Local Dark Matter ($\rho_{\rm DM}=0.01\,M_\odot\,\mathrm{pc}^{-3}$)")
    ax.loglog(m_ref, 0.2 * n_dm100, color="#666666", lw=1.0, ls="-.", label=r"$20\%$ Local Dark Matter ($f_{\rm DM}=0.20$)")
    for x, y in zip(mp, np95):
        if x >= 3000:
            dx_off = 16 if x <= 10000 else 6
            dy_off = 12 if x == 10000 else 8
            ax.annotate(
                f"{y:.1f}", (x, y), textcoords="offset points", xytext=(dx_off, dy_off),
                ha="center", fontsize=8.2, color="#1b5e91", fontweight="bold",
                bbox=dict(boxstyle="round,pad=0.12", fc="white", ec="none", alpha=0.82),
            )
    ax.set_xlim(7e2, 1.5e5)
    ax.set_ylim(5.0, 6e5)
    ax.set_xlabel(r"Compact Object Mass $|M|$ ($M_\odot$)")
    ax.set_ylabel(r"95% CL Local Number Density $n_{95}$ ($\mathrm{kpc}^{-3}$)")
    ax.set_title("(a) Local Number-Density Upper Bound $n_{95}(|M|)$")
    ax.grid(True, which="both")
    ax.legend(loc="lower left", fontsize=8.3)

    ax = axes[1]
    fp95 = np.array([b["f_DM_ul95"] for b in pos_b])
    fn95 = np.array([b["f_DM_ul95"] for b in neg_b])
    ax.loglog(mp, fp95, color="#1b5e91", marker="o", lw=2.3, ms=7, label=r"$+M$ IMBHs / PBHs (95% CL excluded above)")
    ax.loglog(mn, fn95, color="#c0392b", marker="s", lw=2.0, ls="--", ms=6, label=r"$-M$ Repulsive Wormholes (95% CL excluded above)")
    ax.fill_between(mp, fp95, 1e2, color="#1b5e91", alpha=0.10)
    ax.axhline(1.0, color="#222222", lw=1.3, ls=":", label=r"$f_{\rm DM} = 1$ (All local dark matter)")
    for x, yp, yn in zip(mp, fp95, fn95):
        if x >= 10000:
            ox, oy = (8, 16) if x == 10000 else ((8, 14) if x == 30000 else (-8, 16))
            ax.annotate(
                f"+M: {yp:.2f}\n-M: {yn:.2f}", (x, yp), textcoords="offset points", xytext=(ox, oy),
                ha="center", fontsize=8.0, bbox=dict(boxstyle="round,pad=0.22", fc="white", ec="#aaaaaa", alpha=0.95),
            )
    ins = ax.inset_axes([0.52, 0.56, 0.44, 0.38])
    b100k = [b for b in pos_b if b["mass_msun"] == 100000.0][0]["V_eff_by_field_kpc3"]
    flds = ["LMC", "SMC", "Galactic_Plane", "Galactic_Bulge"]
    flbls = ["LMC", "SMC", "Plane", "Bulge"]
    vals = [b100k.get(k, 0.0) for k in flds]
    ins.bar(np.arange(len(flbls)), vals, color=["#1b5e91", "#2b8cbe", "#0b775e", "#d95f02"], width=0.58)
    ins.set_xticks(np.arange(len(flbls)))
    ins.set_xticklabels(flbls)
    ins.set_title(r"$V_{\rm eff}$ at $10^5\,M_\odot$ ($\mathrm{kpc}^3$)", fontsize=8.3, pad=3)
    ins.tick_params(labelsize=7.5)
    ins.grid(True, axis="y", alpha=0.3)

    ax.set_xlim(7e2, 1.5e5)
    ax.set_ylim(0.06, 55.0)
    ax.set_xlabel(r"Compact Object Mass $|M|$ ($M_\odot$)")
    ax.set_ylabel(r"95% CL Dark-Matter Fraction $f_{\rm DM} = |M| n / \rho_{\rm DM}$")
    ax.set_title(r"(b) Local Dark-Matter Fraction Bound $f_{\rm DM}(|M|)$ (Symmetry $\pm 3\%$)")
    ax.grid(True, which="both")
    ax.legend(loc="lower left", fontsize=8.3)

    save_webp_under_150kb(fig, ASSETS / "imbh_and_negmass_density_bounds.webp")
    plt.close(fig)


def main() -> int:
    ap = argparse.ArgumentParser(description="Verify results and optionally regenerate figures.")
    ap.add_argument("--figures", action="store_true", help="Regenerate all four WebP diagnostic figures.")
    args = ap.parse_args()
    verify_all()
    if args.figures:
        generate_figures()
    return 0


if __name__ == "__main__":
    sys.exit(main())
