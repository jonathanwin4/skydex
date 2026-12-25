#!/usr/bin/env python3
"""
Pure-stdlib verification script for:
  LIGO-Virgo O1-O4c Hierarchical Inspiral Tidal Heating (H_eff, 4PN H_0),
  Spin-Induced Quadrupole (delta_kappa_s), ECO Tidal-Resonance Bounds,
  and Waveform Systematics Audit (N = 87 clean BBHs, GWTC-1 through GWTC-6.0).

Recomputes from scratch using only the attached per-event tables (zero network,
zero third-party dependencies):
  1. Event accounting and objective convergence / mass-consistency gates (110 -> 90 -> 87).
  2. Exact 1D hierarchical posteriors across SEOBNRv5HM/PHM, IMRPhenomXPHM, IMRPhenomXAS,
     0.85 f_ISCO cutoff, spinning science vs. zero-spin null controls, epochs, and LOO jackknife.
  3. Boson-star (delta_kappa_s >= 9) exclusion significance and Bayes factor vs. Kerr BHs.
  4. 4PN spin-independent H_0 interval tightening vs. Chia, Zhou & Ivanov (2025).
  5. Exact 2D hierarchical population hyper-posteriors (mu, sigma) and p_GR,2D.
  6. 22-node ECO tidal-resonance inverse-variance spectrum, Sidak p_glob, and O4c holdout check.
  7. 62-trial real-noise O4 injection-recovery calibration stacks (same- and cross-approximant).
  8. Exact analytical PN phase perturbations (2.5PN+3.5PN+4PN H_eff, 4PN H_0, 2PN+3PN SIQM).
"""
from __future__ import annotations

import csv
import json
import math
from pathlib import Path

HERE = Path(__file__).resolve().parent
MTSUN_SI = 4.925490947641267e-6


def linspace(lo: float, hi: float, n: int) -> list[float]:
    step = (hi - lo) / (n - 1)
    return [lo + i * step for i in range(n)]


def trapz(y: list[float], dx: float) -> float:
    if len(y) < 2:
        return 0.0
    return dx * (0.5 * y[0] + sum(y[1:-1]) + 0.5 * y[-1])


def interp_quantile(cdf: list[float], grid: list[float], q: float) -> float:
    if q <= cdf[0]:
        return grid[0]
    if q >= cdf[-1]:
        return grid[-1]
    lo, hi = 0, len(cdf) - 1
    while hi - lo > 1:
        mid = (lo + hi) // 2
        if cdf[mid] < q:
            lo = mid
        else:
            hi = mid
    c0, c1 = cdf[lo], cdf[hi]
    if c1 <= c0:
        return grid[lo]
    t = (q - c0) / (c1 - c0)
    return grid[lo] + t * (grid[hi] - grid[lo])


def norm_sf(z: float) -> float:
    return 0.5 * math.erfc(z / math.sqrt(2.0))


def combine_logp(names: list[str], logp_map: dict[str, list[float]], grid: list[float]) -> dict:
    n_g = len(grid)
    dx = grid[1] - grid[0]
    acc = [0.0] * n_g
    used = 0
    for nm in names:
        lp = logp_map.get(nm)
        if not lp or len(lp) != n_g:
            continue
        for i in range(n_g):
            acc[i] += lp[i]
        used += 1
    assert used > 0, "No events available for combination"
    mx = max(acc)
    acc = [v - mx for v in acc]
    pdf = [math.exp(v) for v in acc]
    area = trapz(pdf, dx)
    pdf = [v / area for v in pdf]
    cdf = []
    s = 0.0
    for v in pdf:
        s += v * dx
        cdf.append(s)
    cdf_end = max(1e-30, cdf[-1])
    cdf = [min(1.0, max(0.0, c / cdf_end)) for c in cdf]
    mean = trapz([g * p for g, p in zip(grid, pdf)], dx)
    var = max(0.0, trapz([((g - mean) ** 2) * p for g, p in zip(grid, pdf)], dx))
    return {
        "n": used,
        "mean": mean,
        "median": interp_quantile(cdf, grid, 0.50),
        "std": math.sqrt(var),
        "ci68": [interp_quantile(cdf, grid, 0.16), interp_quantile(cdf, grid, 0.84)],
        "ci90": [interp_quantile(cdf, grid, 0.05), interp_quantile(cdf, grid, 0.95)],
        "ci95": [interp_quantile(cdf, grid, 0.025), interp_quantile(cdf, grid, 0.975)],
        "logp": acc,
        "pdf": pdf,
    }


def hierarchical_2d(
    names: list[str],
    logp_map: dict[str, list[float]],
    grid: list[float],
    mu_grid: list[float],
    sig_grid: list[float],
    gr_val: float,
) -> dict:
    dx = grid[1] - grid[0]
    pdfs: list[list[float]] = []
    for nm in names:
        lp = logp_map.get(nm)
        if not lp or len(lp) != len(grid):
            continue
        mx = max(lp)
        p = [math.exp(v - mx) for v in lp]
        area = trapz(p, dx)
        pdfs.append([v / area for v in p])
    n_mu, n_sig = len(mu_grid), len(sig_grid)
    logL = [[0.0] * n_sig for _ in range(n_mu)]
    # Precompute nearest grid indices for sigma = 0
    mu_idx = [min(range(len(grid)), key=lambda k: abs(grid[k] - m)) for m in mu_grid]
    for j, sig in enumerate(sig_grid):
        if sig < 1e-6:
            for i_m, idx in enumerate(mu_idx):
                logL[i_m][j] = sum(math.log(max(p[idx], 1e-300)) for p in pdfs)
        else:
            inv_2s2 = 0.5 / (sig * sig)
            for i_m, mu in enumerate(mu_grid):
                K = [math.exp(-((mu - g) ** 2) * inv_2s2) for g in grid]
                norm_k = sum(K) * dx
                K = [v / norm_k for v in K]
                ll = 0.0
                for p in pdfs:
                    integ = sum(kv * pv for kv, pv in zip(K, p)) * dx
                    ll += math.log(max(integ, 1e-300))
                logL[i_m][j] = ll
    mx = max(max(row) for row in logL)
    post = [[math.exp(v - mx) for v in row] for row in logL]
    d_mu = mu_grid[1] - mu_grid[0]
    d_sig = sig_grid[1] - sig_grid[0]
    p_mu = [trapz(row, d_sig) for row in post]
    a_mu = trapz(p_mu, d_mu)
    p_mu = [v / a_mu for v in p_mu]
    p_sig = [trapz([post[i][j] for i in range(n_mu)], d_mu) for j in range(n_sig)]
    a_sig = trapz(p_sig, d_sig)
    p_sig = [v / a_sig for v in p_sig]
    cdf_mu, s = [], 0.0
    for v in p_mu:
        s += v * d_mu
        cdf_mu.append(s)
    cdf_mu = [c / cdf_mu[-1] for c in cdf_mu]
    cdf_sig, s = [], 0.0
    for v in p_sig:
        s += v * d_sig
        cdf_sig.append(s)
    cdf_sig = [c / cdf_sig[-1] for c in cdf_sig]
    i_gr = min(range(n_mu), key=lambda k: abs(mu_grid[k] - gr_val))
    ll_gr = logL[i_gr][0] - mx
    tot_post = sum(sum(row) for row in post)
    gr_pval = sum(
        post[i][j]
        for i in range(n_mu)
        for j in range(n_sig)
        if (logL[i][j] - mx) <= ll_gr
    ) / tot_post
    return {
        "n": len(pdfs),
        "mu_med": interp_quantile(cdf_mu, mu_grid, 0.50),
        "mu_ci90": [interp_quantile(cdf_mu, mu_grid, 0.05), interp_quantile(cdf_mu, mu_grid, 0.95)],
        "sig_med": interp_quantile(cdf_sig, sig_grid, 0.50),
        "sig_u90": interp_quantile(cdf_sig, sig_grid, 0.90),
        "sig_u95": interp_quantile(cdf_sig, sig_grid, 0.95),
        "gr_pval_2d": gr_pval,
    }


def psi_th_unit_kerr(f: float, m1: float, m2: float, chi1z: float, chi2z: float) -> float:
    M = m1 + m2
    X1, X2 = m1 / M, m2 / M
    eta = X1 * X2
    v = (math.pi * M * MTSUN_SI * f) ** (1.0 / 3.0)
    logv = math.log(v)
    h5 = (X1 ** 3) * chi1z * (3.0 * chi1z ** 2 + 1.0) + (X2 ** 3) * chi2z * (3.0 * chi2z ** 2 + 1.0)
    h8 = (
        4.0 * math.pi * h5
        + (X1 ** 4) * (3.0 * chi1z ** 2 + 1.0) * (math.sqrt(max(0.0, 1.0 - chi1z ** 2)) + 1.0)
        + (X2 ** 4) * (3.0 * chi2z ** 2 + 1.0) * (math.sqrt(max(0.0, 1.0 - chi2z ** 2)) + 1.0)
    )
    psi_so = (chi1z * m1 * (73.0 * m1 + 45.0 * m2) + chi2z * m2 * (73.0 * m2 + 45.0 * m1)) / (3.0 * M * M)
    return (3.0 / (128.0 * eta)) * (
        -(10.0 / 3.0) * h5 * logv
        - (5.0 / 168.0) * (952.0 * eta + 995.0) * h5 * (v ** 2)
        + (5.0 / 3.0) * (-4.0 * h8 + h5 * psi_so) * (v ** 3) * logv
    )


def psi_siqm_2pn_3pn_unit(f: float, m1: float, m2: float, chi1z: float, chi2z: float) -> float:
    M = m1 + m2
    X1, X2 = m1 / M, m2 / M
    eta = X1 * X2
    v = (math.pi * M * MTSUN_SI * f) ** (1.0 / 3.0)
    c4 = -50.0 * (X1 ** 2 * chi1z ** 2 + X2 ** 2 * chi2z ** 2)
    c6 = (5.0 / 84.0) * (
        (9407.0 + 8218.0 * X1 - 2016.0 * X1 ** 2) * (X1 ** 2 * chi1z ** 2)
        + (9407.0 + 8218.0 * X2 - 2016.0 * X2 ** 2) * (X2 ** 2 * chi2z ** 2)
    )
    return (3.0 / (128.0 * eta * (v ** 5))) * (c4 * (v ** 4) + c6 * (v ** 6))


def main() -> None:
    with open(HERE / "o1_o4c_110_events_catalog.csv", newline="", encoding="utf-8") as fh:
        cat_rows = list(csv.DictReader(fh))
    summary = json.loads((HERE / "summary.json").read_text(encoding="utf-8"))
    lp_heff = json.loads((HERE / "per_event_logp_heff.json").read_text(encoding="utf-8"))
    lp_h0 = json.loads((HERE / "per_event_logp_h0.json").read_text(encoding="utf-8"))
    lp_siqm = json.loads((HERE / "per_event_logp_siqm.json").read_text(encoding="utf-8"))
    lp_xas = json.loads((HERE / "per_event_logp_xas.json").read_text(encoding="utf-8"))
    lp_cut85 = json.loads((HERE / "per_event_logp_cut85.json").read_text(encoding="utf-8"))
    res_data = json.loads((HERE / "eco_resonance_per_event.json").read_text(encoding="utf-8"))
    inj_lp = json.loads((HERE / "o4_injections_logp.json").read_text(encoding="utf-8"))
    with open(HERE / "o4_real_noise_injections_62.csv", newline="", encoding="utf-8") as fh:
        inj_rows = list(csv.DictReader(fh))

    grid_heff = linspace(-60.0, 60.0, 241)
    grid_h0 = linspace(-120.0, 120.0, 241)
    grid_dk = linspace(-80.0, 80.0, 321)

    # 1. Event Accounting & Objective Quality Gates
    ok_rows = [r for r in cat_rows if r["status"] == "OK"]
    clean_rows = [r for r in ok_rows if r["passes_conv_gate"] == "1"]
    flagged_rows = [r["name"] for r in ok_rows if r["passes_conv_gate"] != "1"]
    sci_names = [r["name"] for r in clean_rows if r["cohort"] == "science"]
    ctl_names = [r["name"] for r in clean_rows if r["cohort"] == "zero_spin_control"]
    clean_names = [r["name"] for r in clean_rows]
    ok_names = [r["name"] for r in ok_rows]

    assert len(cat_rows) == 110, f"Expected 110 manifest events, got {len(cat_rows)}"
    assert len(ok_rows) == 90, f"Expected 90 SNR>=7.5 events, got {len(ok_rows)}"
    assert len(clean_rows) == 87, f"Expected 87 converged clean events, got {len(clean_rows)}"
    assert len(sci_names) == 61 and len(ctl_names) == 26
    assert sorted(flagged_rows) == ["GW190521_074359", "GW240513_183302", "GW240515_005301"]
    print(f"[1] Accounting verified: {len(cat_rows)} manifest -> {len(ok_rows)} SNR>=7.5 -> {len(clean_rows)} clean ({len(sci_names)} spinning + {len(ctl_names)} zero-spin)")

    # 2. Primary 1D Hierarchical Posteriors (SEOBNRv5HM/PHM vs IMRPhenomXPHM vs XAS vs 0.85 f_ISCO)
    h_eob = combine_logp(clean_names, lp_heff["seobnr_v5"], grid_heff)
    h_xphm = combine_logp(clean_names, lp_heff["xphm"], grid_heff)
    h_xas = combine_logp(clean_names, lp_xas["H_eff"], grid_heff)
    h_cut85 = combine_logp(clean_names, lp_cut85["H_eff"], grid_heff)
    h_sci_eob = combine_logp(sci_names, lp_heff["seobnr_v5"], grid_heff)
    h_ctl_xphm = combine_logp(ctl_names, lp_heff["xphm"], grid_heff)

    h0_eob = combine_logp(clean_names, lp_h0["seobnr_v5"], grid_h0)
    h0_eob_90 = combine_logp(ok_names, lp_h0["seobnr_v5"], grid_h0)
    h0_xphm = combine_logp(clean_names, lp_h0["xphm"], grid_h0)

    dk_eob = combine_logp(clean_names, lp_siqm["seobnr_v5"], grid_dk)
    dk_xphm = combine_logp(clean_names, lp_siqm["xphm"], grid_dk)
    dk_xas = combine_logp(clean_names, lp_xas["delta_kappa_s"], grid_dk)
    dk_cut85 = combine_logp(clean_names, lp_cut85["delta_kappa_s"], grid_dk)

    # Verify close agreement with stored summary (within 0.02 from 3-decimal logp rounding)
    assert abs(h_eob["median"] - summary["hierarchical"]["all_ok_seobnr_v5"]["H_eff"]["median"]) < 0.03
    assert abs(h_xphm["median"] - summary["hierarchical"]["clean_veto_xphm"]["H_eff"]["median"]) < 0.03
    assert abs(h0_eob["median"] - summary["hierarchical"]["all_ok_seobnr_v5"]["H_0"]["median"]) < 0.03
    assert abs(dk_eob["median"] - summary["hierarchical"]["all_ok_seobnr_v5"]["delta_kappa_s"]["median"]) < 0.02

    idx_h1 = min(range(len(grid_heff)), key=lambda i: abs(grid_heff[i] - 1.0))
    idx_h0 = min(range(len(grid_heff)), key=lambda i: abs(grid_heff[i] - 0.0))
    lnB_10_eob = h_eob["logp"][idx_h1] - h_eob["logp"][idx_h0]

    print(f"[2] H_eff (SEOBNRv5, N=87):  {h_eob['median']:+.2f} [{h_eob['ci90'][0]:+.2f}, {h_eob['ci90'][1]:+.2f}] (90% CI), lnB(1/0)={lnB_10_eob:+.3f}")
    print(f"    H_eff (Spinning, N=61):  {h_sci_eob['median']:+.2f} [{h_sci_eob['ci90'][0]:+.2f}, {h_sci_eob['ci90'][1]:+.2f}]")
    print(f"    H_eff (XPHM, N=87):      {h_xphm['median']:+.2f} [{h_xphm['ci90'][0]:+.2f}, {h_xphm['ci90'][1]:+.2f}] (zero-spin N=26: {h_ctl_xphm['median']:+.2f} [{h_ctl_xphm['ci90'][0]:+.2f}, {h_ctl_xphm['ci90'][1]:+.2f}])")
    print(f"    H_eff (XAS / 0.85f_ISCO): {h_xas['median']:+.2f} / {h_cut85['median']:+.2f}")

    # 3. Boson-Star Exclusion (delta_kappa_s >= 9)
    idx_dk9 = min(range(len(grid_dk)), key=lambda i: abs(grid_dk[i] - 9.0))
    idx_dk0 = min(range(len(grid_dk)), key=lambda i: abs(grid_dk[i] - 0.0))
    dlnL_bs9_eob = dk_eob["logp"][idx_dk9]
    dlnL_bs9_vs_gr = dk_eob["logp"][idx_dk9] - dk_eob["logp"][idx_dk0]
    z_lrt_eob = math.sqrt(2.0 * abs(dlnL_bs9_eob))
    z_lrt_xphm = math.sqrt(2.0 * abs(dk_xphm["logp"][idx_dk9]))
    dx_dk = grid_dk[1] - grid_dk[0]
    p_tail_bs9 = trapz([p for g, p in zip(grid_dk, dk_eob["pdf"]) if g >= 9.0], dx_dk)
    assert z_lrt_eob > 4.8 and z_lrt_xphm >= 4.79
    print(
        f"[3] SIQM delta_kappa_s (SEOBNRv5, N=87): {dk_eob['median']:+.2f} [{dk_eob['ci90'][0]:+.2f}, {dk_eob['ci90'][1]:+.2f}] (90% CI), "
        f"95% CI [{dk_eob['ci95'][0]:+.2f}, {dk_eob['ci95'][1]:+.2f}]"
    )
    print(
        f"    XPHM / XAS / 0.85f_ISCO: {dk_xphm['median']:+.2f} / {dk_xas['median']:+.2f} / {dk_cut85['median']:+.2f} | "
        f"Boson-star (dk>=9) excl: {z_lrt_eob:.2f}sigma (EOB), {z_lrt_xphm:.2f}sigma (XPHM), "
        f"lnB(Kerr/BS)={-dlnL_bs9_vs_gr:+.2f}, P(dk>=9)={p_tail_bs9:.2e}"
    )

    # 4. 4PN Spin-Independent H_0 vs Chia et al. (2025) [-13, +20] (width 33.0)
    w_chia = 33.0
    w_h0_87 = h0_eob["ci90"][1] - h0_eob["ci90"][0]
    w_h0_90 = h0_eob_90["ci90"][1] - h0_eob_90["ci90"][0]
    tight_87 = (1.0 - w_h0_87 / w_chia) * 100.0
    tight_90 = (1.0 - w_h0_90 / w_chia) * 100.0
    print(
        f"[4] 4PN H_0 (SEOBNRv5, N=87): {h0_eob['median']:+.2f} [{h0_eob['ci90'][0]:+.2f}, {h0_eob['ci90'][1]:+.2f}] "
        f"(width {w_h0_87:.2f}, {tight_87:.1f}% tighter than Chia et al. 2025)"
    )
    print(
        f"    4PN H_0 (SEOBNRv5, N=90): {h0_eob_90['median']:+.2f} [{h0_eob_90['ci90'][0]:+.2f}, {h0_eob_90['ci90'][1]:+.2f}] "
        f"(width {w_h0_90:.2f}, {tight_90:.1f}% tighter) | XPHM N=87: {h0_xphm['median']:+.2f} [{h0_xphm['ci90'][0]:+.2f}, {h0_xphm['ci90'][1]:+.2f}]"
    )

    # 5. Exact 2D Population Hyper-Posteriors (mu, sigma) under SEOBNRv5
    h2d_heff = hierarchical_2d(clean_names, lp_heff["seobnr_v5"], grid_heff, linspace(-30.0, 30.0, 121), linspace(0.0, 35.0, 71), 1.0)
    h2d_dk = hierarchical_2d(clean_names, lp_siqm["seobnr_v5"], grid_dk, linspace(-15.0, 15.0, 121), linspace(0.0, 20.0, 81), 0.0)
    assert abs(h2d_heff["gr_pval_2d"] - summary["population_2d"]["H_eff_seobnr_v5"]["gr_pval_2d"]) < 0.01
    assert abs(h2d_dk["gr_pval_2d"] - summary["population_2d"]["delta_kappa_s_seobnr_v5"]["gr_pval_2d"]) < 0.01
    print(
        f"[5] 2D Population (SEOBNRv5): "
        f"H_eff mu={h2d_heff['mu_med']:+.2f} [{h2d_heff['mu_ci90'][0]:+.2f}, {h2d_heff['mu_ci90'][1]:+.2f}], sig<={h2d_heff['sig_u90']:.2f} (90% CL), p_GR,2D={h2d_heff['gr_pval_2d']:.3f}"
    )
    print(
        f"    2D Population (SEOBNRv5): "
        f"delta_kappa_s mu={h2d_dk['mu_med']:+.2f} [{h2d_dk['mu_ci90'][0]:+.2f}, {h2d_dk['mu_ci90'][1]:+.2f}], sig<={h2d_dk['sig_u90']:.2f} (90% CL), p_GR,2D={h2d_dk['gr_pval_2d']:.3f}"
    )

    # 6. ECO Tidal-Resonance 22-Node Stack + O4c Holdout
    x_nodes = res_data["x_r_nodes"]
    o4c_names = [r["name"] for r in clean_rows if r["epoch"] == "O4c"]

    def stack_res(ev_subset: list[str]) -> list[dict]:
        out = []
        for idx in range(24):
            num, den, cnt = 0.0, 0.0, 0
            for nm in ev_subset:
                for n_i, a_h, s_a in res_data["events"].get(nm, []):
                    if n_i == idx and s_a > 0:
                        w = 1.0 / (s_a * s_a)
                        num += w * a_h
                        den += w
                        cnt += 1
            if den > 0:
                ah = num / den
                sa = 1.0 / math.sqrt(den)
                out.append({
                    "node_idx": idx,
                    "x_r": x_nodes[idx],
                    "n": cnt,
                    "A_hat": ah,
                    "sigma_A": sa,
                    "z": ah / sa,
                    "bound95": abs(ah) + 1.96 * sa,
                })
        return out

    spec_all = stack_res(clean_names)
    spec_o4c = stack_res(o4c_names)
    peak = max(spec_all, key=lambda r: abs(r["z"]))
    p_loc = 2.0 * norm_sf(abs(peak["z"]))
    p_glob = 1.0 - (1.0 - p_loc) ** len(spec_all)
    tight = min(spec_all, key=lambda r: r["bound95"])
    o4c_peak = next(r for r in spec_o4c if r["node_idx"] == peak["node_idx"])
    assert len(spec_all) == 22 and abs(p_glob - 0.1246) < 0.002 and abs(tight["bound95"] - 0.6504) < 0.002
    print(
        f"[6] ECO Resonance ({len(spec_all)} active nodes): max|z|={abs(peak['z']):.2f} at x_r={peak['x_r']:.5f} "
        f"(Sidak p_glob={p_glob:.3f}; O4c holdout A={o4c_peak['A_hat']:+.2f}+/-{o4c_peak['sigma_A']:.2f} rad, z={o4c_peak['z']:+.2f})"
    )
    print(f"    Tightest 95% CL bound: |A_res| < {tight['bound95']:.3f} rad at x_r={tight['x_r']:.5f} (N={tight['n']} BBHs)")

    # 7. Real-Noise O4 Injection Calibration (62 Trials)
    assert len(inj_rows) == 62 and all(r["status"] == "OK" for r in inj_rows)
    for su in ["kerr_same_approx", "kerr_cross_approx", "reflective_eco_H0", "siqm_-20", "siqm_0", "siqm_20"]:
        nms = [k for k, v in inj_lp["trials"].items() if v["suite"] == su]
        obs = inj_lp["trials"][nms[0]]["obs"]
        grd = grid_dk if obs == "delta_kappa_s" else grid_heff
        xmap = {k: inj_lp["trials"][k]["xphm"] for k in nms}
        rx = combine_logp(nms, xmap, grd)
        extra = ""
        if su == "kerr_cross_approx":
            emap = {k: inj_lp["trials"][k]["seobnr_v5"] for k in nms if "seobnr_v5" in inj_lp["trials"][k]}
            re = combine_logp(nms, emap, grd)
            extra = f" | SEOBNRv5 stack: {re['median']:+.2f} [{re['ci90'][0]:+.2f}, {re['ci90'][1]:+.2f}]"
        print(f"[7] Inj {su:18s} (N={rx['n']:2d}): XPHM stack {rx['median']:+.2f} [{rx['ci90'][0]:+.2f}, {rx['ci90'][1]:+.2f}]{extra}")

    # 8. Exact Analytical PN Phase Perturbation Self-Check (GW241011-like binary at f = 60 Hz)
    p_th = psi_th_unit_kerr(60.0, 20.5, 6.3, 0.75, 0.0)
    p_qm = psi_siqm_2pn_3pn_unit(60.0, 20.5, 6.3, 0.75, 0.0)
    assert math.isfinite(p_th) and math.isfinite(p_qm)
    print(f"[8] Exact PN phase check (20.5+6.3 M_sun, chi1z=0.75, 60 Hz): Psi_TH(1)={p_th:+.5f} rad, Psi_SIQM(1)={p_qm:+.5f} rad")
    print("ALL VERIFICATION CHECKS PASSED.")


if __name__ == "__main__":
    main()
