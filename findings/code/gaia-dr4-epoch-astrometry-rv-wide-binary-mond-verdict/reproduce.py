#!/usr/bin/env python3
"""
Self-contained verification and figure reproduction script for the
Gaia DR4 66-Month Epoch-Astrometry + Epoch-RV Wide-Binary Gravity Verdict.

Verifies:
  1. Cryptographic pre-unblinding lock hash of frozen_cuts.json against
     blinded_gates_report.json and unblinded_mond_verdict.json.
  2. Internal consistency across binned CSVs and JSON summaries
     (sample sizes, triple-removal counts, and sigma tensions vs Newton and AQUAL MOND).
  3. 3D Newtonian Monte Carlo forward-model reference median (alpha_e = 0.85, beta_a = 1.6).
  4. Optional reproduction of Figure 3 (robustness grid + post-unblinding bound-core
     and Local-Bubble distance forensics) via `--render-fig3`.
"""
from __future__ import annotations

import argparse
import csv
import hashlib
import json
import math
from pathlib import Path

import numpy as np

CODE_DIR = Path(__file__).resolve().parent
A0_MOND = 1.2e-10  # m s^-2


def aqual_mond_gamma_g(g_n_over_a0: np.ndarray | float) -> np.ndarray | float:
    """Standard AQUAL MOND gravity boost gamma_g = sqrt(g_eff / g_N) with Galactic EFE (e_N = 1.8)."""
    x = np.asarray(g_n_over_a0, dtype=np.float64)
    g_ratio = 1.0 + 0.40 / (1.0 + (x / 1.5) ** 1.3)
    res = np.sqrt(g_ratio)
    return float(res) if np.ndim(g_n_over_a0) == 0 else res


def simulate_newton_v_tilde_median(
    n_sim: int = 120_000,
    alpha_e: float = 0.85,
    beta_a: float = 1.6,
    sig_vt: float = 0.035,
    v_max_cut: float = 2.5,
    seed: int = 20261222,
) -> tuple[float, float]:
    """Deterministic 3D Newtonian Monte Carlo of projected normalized sky velocity v_tilde."""
    rng = np.random.default_rng(seed)
    u = rng.random(n_sim)
    e = np.clip(u ** (1.0 / (1.0 + alpha_e)), 0.0, 0.995)
    m_anom = rng.uniform(0.0, 2.0 * np.pi, n_sim)
    ecc_anom = m_anom + e * np.sin(m_anom)
    for _ in range(10):
        ecc_anom -= (ecc_anom - e * np.sin(ecc_anom) - m_anom) / (1.0 - e * np.cos(ecc_anom))

    c_e, s_e = np.cos(ecc_anom), np.sin(ecc_anom)
    sq = np.sqrt(1.0 - e * e)
    r_a = 1.0 - e * c_e
    x = c_e - e
    y = sq * s_e
    vx = -s_e / r_a
    vy = sq * c_e / r_a

    cos_i = rng.uniform(-1.0, 1.0, n_sim)
    om = rng.uniform(0.0, 2.0 * np.pi, n_sim)
    co, so = np.cos(om), np.sin(om)

    proj_x = x * co - y * so
    proj_y = (x * so + y * co) * cos_i
    proj_vx = vx * co - vy * so
    proj_vy = (vx * so + vy * co) * cos_i

    s_over_a = np.hypot(proj_x, proj_y)
    vp_over_va = np.hypot(proj_vx, proj_vy)
    vt_true = vp_over_va * np.sqrt(np.maximum(s_over_a, 1e-12))

    nx = rng.normal(0.0, sig_vt, n_sim)
    ny = rng.normal(0.0, sig_vt, n_sim)
    vt_obs = np.hypot(vt_true + nx, ny)
    weights = np.maximum(s_over_a, 1e-6) ** (beta_a - 1.0)

    keep = vt_obs < v_max_cut
    v_k = vt_obs[keep]
    w_k = weights[keep]
    order = np.argsort(v_k)
    v_s = v_k[order]
    cw = np.cumsum(w_k[order])
    cw /= cw[-1]
    med = float(np.interp(0.50, cw, v_s))
    f_tail = float(np.sum(w_k[v_k > 1.2]) / np.sum(w_k))
    return med, f_tail


def render_figure3(verdict: dict, out_path: Path) -> None:
    """Render Figure 3: Pre-registered systematics grid & post-unblinding bound-core / distance forensics."""
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    from PIL import Image

    deep = verdict["headline_gN_lt_a0"]
    rob = verdict["robustness_grid"]
    exp = verdict["exploratory_post_unblinding_diagnostics"]
    mond_ref = float(deep["mond_aqual_pred"])

    rows = [
        # (label, gamma, err, n, color, marker, group)
        ("DR3-like RUWE-only (comparison)", deep["dr3_like"]["gamma_g"], deep["dr3_like"]["err"], deep["dr3_like"]["n"], "#e67e22", "s", "pre"),
        ("DR4 66-mo Clean [Frozen Primary]", deep["dr4_66mo_clean"]["gamma_g"], deep["dr4_66mo_clean"]["err"], deep["dr4_66mo_clean"]["n"], "#1f77b4", "o", "pre"),
        ("Ultra-strict DR4 (s5<1.15, acc<8)", rob["ultra_strict_dr4_gN_lt_a0"]["gamma_g"], rob["ultra_strict_dr4_gN_lt_a0"]["err"], rob["ultra_strict_dr4_gN_lt_a0"]["n"], "#1f77b4", "o", "pre"),
        ("Both stars Gaia DR4 RV-vetted", rob["both_stars_gaia_rv_gN_lt_a0"]["gamma_g"], rob["both_stars_gaia_rv_gN_lt_a0"]["err"], rob["both_stars_gaia_rv_gN_lt_a0"]["n"], "#1f77b4", "o", "pre"),
        ("Eccentricity prior alpha = 1.2 (super-thermal)", rob["hwang2022_alpha_1p2"]["gamma_g"], rob["hwang2022_alpha_1p2"]["err"], rob["hwang2022_alpha_1p2"]["n"], "#5b7c99", "D", "pre"),
        ("Eccentricity prior alpha = 0.6 (sub-thermal)", rob["subthermal_alpha_0p6"]["gamma_g"], rob["subthermal_alpha_0p6"]["err"], rob["subthermal_alpha_0p6"]["n"], "#5b7c99", "D", "pre"),
        ("Galactic latitude |b| < 20 deg", exp["galactic_latitude_splits_gN_lt_a0"]["abs_b_lt_20deg"]["gamma_g"], exp["galactic_latitude_splits_gN_lt_a0"]["abs_b_lt_20deg"]["err"], exp["galactic_latitude_splits_gN_lt_a0"]["abs_b_lt_20deg"]["n"], "#7f8c8d", "^", "exp"),
        ("Galactic latitude 20-45 deg", exp["galactic_latitude_splits_gN_lt_a0"]["abs_b_20_45deg"]["gamma_g"], exp["galactic_latitude_splits_gN_lt_a0"]["abs_b_20_45deg"]["err"], exp["galactic_latitude_splits_gN_lt_a0"]["abs_b_20_45deg"]["n"], "#7f8c8d", "^", "exp"),
        ("Galactic latitude |b| > 45 deg", exp["galactic_latitude_splits_gN_lt_a0"]["abs_b_gt_45deg"]["gamma_g"], exp["galactic_latitude_splits_gN_lt_a0"]["abs_b_gt_45deg"]["err"], exp["galactic_latitude_splits_gN_lt_a0"]["abs_b_gt_45deg"]["n"], "#7f8c8d", "^", "exp"),
        ("Bound Core Only (v_tilde < 1.2)", exp["bound_core_vtilde_lt_1p2_gN_lt_a0"]["gamma_g"], exp["bound_core_vtilde_lt_1p2_gN_lt_a0"]["err"], exp["bound_core_vtilde_lt_1p2_gN_lt_a0"]["n"], "#8e44ad", "P", "exp"),
        ("Outer Shell d = 150-250 pc (Full)", exp["outer_shell_d_150_250pc_gN_lt_a0"]["full_vtilde_lt_2p5"]["gamma_g"], exp["outer_shell_d_150_250pc_gN_lt_a0"]["full_vtilde_lt_2p5"]["err"], exp["outer_shell_d_150_250pc_gN_lt_a0"]["full_vtilde_lt_2p5"]["n"], "#c0392b", "v", "exp"),
        ("Outer Shell d = 150-250 pc (Bound Core)", exp["outer_shell_d_150_250pc_gN_lt_a0"]["bound_core_vtilde_lt_1p2"]["gamma_g"], exp["outer_shell_d_150_250pc_gN_lt_a0"]["bound_core_vtilde_lt_1p2"]["err"], exp["outer_shell_d_150_250pc_gN_lt_a0"]["bound_core_vtilde_lt_1p2"]["n"], "#a93226", "v", "exp"),
        ("Local Bubble d < 150 pc (Full)", exp["local_bubble_d_lt_150pc_gN_lt_a0"]["full_vtilde_lt_2p5"]["gamma_g"], exp["local_bubble_d_lt_150pc_gN_lt_a0"]["full_vtilde_lt_2p5"]["err"], exp["local_bubble_d_lt_150pc_gN_lt_a0"]["full_vtilde_lt_2p5"]["n"], "#16a085", "*", "exp"),
        ("Local Bubble d < 150 pc (Bound Core)", exp["local_bubble_d_lt_150pc_gN_lt_a0"]["bound_core_vtilde_lt_1p2"]["gamma_g"], exp["local_bubble_d_lt_150pc_gN_lt_a0"]["bound_core_vtilde_lt_1p2"]["err"], exp["local_bubble_d_lt_150pc_gN_lt_a0"]["bound_core_vtilde_lt_1p2"]["n"], "#0e6b58", "*", "exp"),
    ]

    fig, ax = plt.subplots(figsize=(11.5, 6.8), dpi=150)
    y_pos = np.arange(len(rows))[::-1].astype(float)
    # Add clear vertical separation between pre-registered and exploratory post-unblinding rows
    for idx, r in enumerate(rows):
        if r[6] == "exp":
            y_pos[idx] -= 1.05

    split_y = 0.5 * (y_pos[5] + y_pos[6]) + 0.12
    ax.axhspan(y_pos[-1] - 0.85, split_y, color="#f4ecf7", alpha=0.35, zorder=0)
    ax.axhline(split_y, color="#6c3483", ls=":", lw=1.4, zorder=1)
    ax.axvline(1.0, color="#1a1a1a", ls="--", lw=1.6, label="Newtonian Gravity (gamma_g = 1.000)", zorder=2)
    ax.axvline(mond_ref, color="#d62728", ls="-.", lw=1.9, label=f"AQUAL MOND (e_N = 1.8, gamma_g = {mond_ref:.4f})", zorder=2)

    for yp, (lbl, gg, err, n, col, mk, grp) in zip(y_pos, rows):
        ms = 9.5 if mk == "*" else (7.5 if "Primary" in lbl or "Bound Core Only" in lbl else 6.5)
        lw = 2.2 if ("Primary" in lbl or "Local Bubble" in lbl or "Bound Core Only" in lbl) else 1.5
        ax.errorbar(gg, yp, xerr=err, fmt=mk, color=col, ms=ms, lw=lw, capsize=3.5, zorder=4)
        z_newt = (gg - 1.0) / err
        z_mond = (gg - mond_ref) / err
        annot = f"{gg:.4f} ± {err:.4f}  (N={n:,} | {z_newt:+.1f}σ N, {z_mond:+.1f}σ M)"
        ax.text(1.202, yp, annot, va="center", ha="left", fontsize=8.3, color="#2b2b2b",
                fontweight="bold" if ("Primary" in lbl or "Local Bubble" in lbl or "Bound Core Only" in lbl) else "normal")

    ax.text(0.905, y_pos[0] + 0.60, "PRE-REGISTERED FROZEN METRIC & SYSTEMATICS (g_N < a_0)", fontsize=8.8, fontweight="bold", color="#1b4f72")
    ax.text(0.905, split_y - 0.42, "EXPLORATORY POST-UNBLINDING DIAGNOSTICS (Tail, Distance & Latitude Forensics)", fontsize=8.8, fontweight="bold", color="#5b2c6f")

    ax.set_yticks(y_pos)
    ax.set_yticklabels([r[0] for r in rows], fontsize=9.0)
    ax.set_xlim(0.90, 1.435)
    ax.set_ylim(y_pos[-1] - 0.85, y_pos[0] + 1.05)
    ax.set_xlabel(r"Deep-MOND ($g_N < a_0 = 1.2 \times 10^{-10}\,\mathrm{m/s^2}$) Gravity Boost $\gamma_g = \tilde{v}_{\rm obs} / \tilde{v}_{\rm Newton}$", fontsize=10)
    ax.set_title("Gaia DR4 Wide-Binary Gravity Robustness & Distance/Velocity-Tail Forensics", fontsize=11.5, fontweight="bold", pad=28)
    ax.legend(loc="lower center", bbox_to_anchor=(0.5, 1.005), ncol=2, fontsize=8.8, framealpha=0.95)
    ax.grid(axis="x", alpha=0.25)

    plt.tight_layout()
    tmp_png = out_path.with_suffix(".tmp.png")
    plt.savefig(tmp_png, dpi=150)
    plt.close(fig)

    im = Image.open(tmp_png).convert("RGB")
    for q in (88, 84, 80, 75):
        im.save(out_path, "WEBP", quality=q, method=6)
        if out_path.stat().st_size <= 145 * 1024:
            break
    tmp_png.unlink(missing_ok=True)
    print(f"Rendered {out_path.name} ({im.size[0]}x{im.size[1]}, {out_path.stat().st_size / 1024:.1f} KB)")


def main() -> int:
    ap = argparse.ArgumentParser(description="Verify Gaia DR4 66-month wide-binary gravity results.")
    ap.add_argument("--render-fig3", action="store_true", help="Re-render Figure 3 WebP to findings/assets/<id>/")
    args = ap.parse_args()

    cuts_path = CODE_DIR / "frozen_cuts.json"
    gates_path = CODE_DIR / "blinded_gates_report.json"
    verdict_path = CODE_DIR / "unblinded_mond_verdict.json"
    sep_csv_path = CODE_DIR / "separation_bins_dr4.csv"
    acc_csv_path = CODE_DIR / "acceleration_bins_dr4.csv"

    # 1. Verify pre-unblinding frozen-cuts cryptographic lock
    cuts_bytes = cuts_path.read_bytes()
    actual_hash = hashlib.sha256(cuts_bytes).hexdigest()
    cuts = json.loads(cuts_bytes.decode("utf-8"))
    gates = json.loads(gates_path.read_text(encoding="utf-8"))
    verdict = json.loads(verdict_path.read_text(encoding="utf-8"))

    assert actual_hash == gates["cuts_sha256"] == verdict["cuts_sha256"], "Frozen-cuts lock hash mismatch!"
    assert gates["BOTH_BLINDED_GATES_PASSED"] is True, "Blinded gates flag is not True!"
    print(f"[PASS] Frozen cuts lock verified: {actual_hash}")

    # 2. Verify blinded gates
    g1 = gates["gate1_triple_injection"]
    g2 = gates["gate2_newton_control"]
    assert g1["n_injected_mond_mimics"] == 2000
    assert g1["dr4_66mo_combined_rejection_rate"] == 1.0
    assert abs(g2["gamma_g_dr4_66mo"] - 1.0) < 0.025
    print(
        f"[PASS] Blinded Gate 1: {g1['dr4_66mo_combined_rejection_rate']*100:.1f}% rejection of "
        f"{g1['n_injected_mond_mimics']:,} synthetic triples"
    )
    print(
        f"[PASS] Blinded Gate 2 (200-1,000 AU, N={g2['n_dr4_66mo_clean']:,}): "
        f"gamma_g = {g2['gamma_g_dr4_66mo']:.4f} +/- {g2['gamma_g_dr4_err']:.4f}"
    )

    # 3. Verify CSV & JSON totals and AQUAL MOND curve
    with sep_csv_path.open(encoding="utf-8", newline="") as f:
        sep_rows = list(csv.DictReader(f))
    with acc_csv_path.open(encoding="utf-8", newline="") as f:
        acc_rows = list(csv.DictReader(f))

    n_sep_total = sum(int(r["n"]) for r in sep_rows)
    n_acc_total = sum(int(r["n"]) for r in acc_rows)
    n_acc_dr3 = sum(int(r["n"]) for r in verdict["acceleration_bins_dr3"])
    n_deep_dr4 = sum(int(r["n"]) for r in acc_rows if float(r["gN_a0_hi"]) <= 1.0)
    n_deep_dr3 = sum(int(r["n"]) for r in verdict["acceleration_bins_dr3"] if float(r["gN_a0_hi"]) <= 1.0)

    assert n_sep_total == n_acc_total == verdict["totals"]["dr4_66mo_clean"] == 10737
    assert n_acc_dr3 == verdict["totals"]["dr3_like_ruwe"] == 18646
    assert verdict["totals"]["triple_rejected_pairs"] == n_acc_dr3 - n_acc_total == 7909
    assert n_deep_dr4 == verdict["headline_gN_lt_a0"]["dr4_66mo_clean"]["n"] == 1273
    assert n_deep_dr3 == verdict["headline_gN_lt_a0"]["dr3_like"]["n"] == 1948

    for r in acc_rows:
        pred = aqual_mond_gamma_g(float(r["med_gN_over_a0"]))
        assert abs(pred - float(r["gamma_mond_aqual"])) < 2e-4

    deep = verdict["headline_gN_lt_a0"]
    g_dr3 = deep["dr3_like"]["gamma_g"]
    g_dr4 = deep["dr4_66mo_clean"]["gamma_g"]
    e_dr4 = deep["dr4_66mo_clean"]["err"]
    m_pred = aqual_mond_gamma_g(deep["dr4_66mo_clean"]["med_gN_over_a0"])
    assert abs(m_pred - deep["mond_aqual_pred"]) < 2e-4
    z_newt = (g_dr4 - 1.0) / e_dr4
    z_mond = (g_dr4 - m_pred) / e_dr4
    assert abs(round(z_newt, 2) - deep["sigma_vs_newton"]) <= 0.01
    assert abs(round(z_mond, 2) - deep["sigma_vs_mond_aqual"]) <= 0.01
    assert abs(round(g_dr4 - g_dr3, 4) - deep["delta_gamma_dr4_minus_dr3"]) < 1e-6

    triple_frac = 100.0 * verdict["totals"]["triple_rejected_pairs"] / verdict["totals"]["dr3_like_ruwe"]
    print(f"[PASS] Sample totals verified: DR3-like={n_acc_dr3:,} -> DR4 clean={n_acc_total:,} ({verdict['totals']['triple_rejected_pairs']:,} / {triple_frac:.1f}% removed)")
    print(
        f"[PASS] Primary Frozen Deep MOND (g_N < a_0, N={n_deep_dr4:,}): "
        f"gamma_g = {g_dr4:.4f} +/- {e_dr4:.4f} (Delta={g_dr4 - g_dr3:+.4f} vs DR3-like {g_dr3:.4f}; "
        f"{z_newt:+.2f}s vs Newton, {z_mond:+.2f}s vs AQUAL {m_pred:.4f})"
    )

    # 4. Verify exploratory post-unblinding diagnostics arithmetic
    exp = verdict["exploratory_post_unblinding_diagnostics"]
    bc = exp["bound_core_vtilde_lt_1p2_gN_lt_a0"]
    lb_full = exp["local_bubble_d_lt_150pc_gN_lt_a0"]["full_vtilde_lt_2p5"]
    lb_core = exp["local_bubble_d_lt_150pc_gN_lt_a0"]["bound_core_vtilde_lt_1p2"]
    out_full = exp["outer_shell_d_150_250pc_gN_lt_a0"]["full_vtilde_lt_2p5"]
    out_core = exp["outer_shell_d_150_250pc_gN_lt_a0"]["bound_core_vtilde_lt_1p2"]
    assert lb_full["n"] + out_full["n"] == n_deep_dr4 == 1273
    assert lb_core["n"] + out_core["n"] == bc["n"] == 1190
    assert abs((bc["gamma_g"] - m_pred) / bc["err"] - bc["sigma_vs_mond_aqual"]) < 0.02
    assert abs((lb_core["gamma_g"] - 1.0) / lb_core["err"] - lb_core["sigma_vs_newton"]) < 0.02
    assert abs((lb_core["gamma_g"] - m_pred) / lb_core["err"] - lb_core["sigma_vs_mond_aqual"]) < 0.02
    print(
        f"[PASS] Exploratory Post-Unblinding Bound Core (v_tilde < 1.2, N={bc['n']:,}): "
        f"gamma_g = {bc['gamma_g']:.4f} +/- {bc['err']:.4f} ({bc['sigma_vs_mond_aqual']:+.2f}s vs AQUAL)"
    )
    print(
        f"[PASS] Exploratory Local Bubble (d < 150 pc): Full = {lb_full['gamma_g']:.4f} +/- {lb_full['err']:.4f} "
        f"| Bound Core = {lb_core['gamma_g']:.4f} +/- {lb_core['err']:.4f} "
        f"({lb_core['sigma_vs_newton']:+.2f}s vs Newton, {lb_core['sigma_vs_mond_aqual']:+.2f}s vs AQUAL)"
    )

    # 5. Quick 3D Newtonian Monte Carlo sanity check
    mc_med, mc_tail = simulate_newton_v_tilde_median(
        alpha_e=float(cuts["alpha_e_calibrated_newton"]),
        beta_a=float(cuts["beta_a_opik"]),
        v_max_cut=float(cuts["v_tilde_max"]),
    )
    ref_med = float(g2["sim_median_vtilde_newton"])
    assert abs(mc_med - ref_med) / ref_med < 0.01, f"MC median drift: {mc_med:.4f} vs {ref_med:.4f}"
    print(f"[PASS] 3D Newtonian MC calibration check: v_tilde_med = {mc_med:.4f} (tabulated {ref_med:.4f}), f(v_tilde>1.2) = {mc_tail*100:.2f}%")

    if args.render_fig3:
        repo_root = CODE_DIR.parents[2]
        out_fig3 = repo_root / "findings" / "assets" / CODE_DIR.name / "fig3_robustness_and_distance_forensics.webp"
        render_figure3(verdict, out_fig3)

    return 0


if __name__ == "__main__":
    raise SystemExit(main())
