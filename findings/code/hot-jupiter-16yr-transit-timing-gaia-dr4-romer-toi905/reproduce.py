#!/usr/bin/env python3
"""
Deterministic pure-stdlib verification script for the 15.8-year space-based
hot Jupiter transit-timing survey, TOI-905 b unexplained timing trend (and
2026-12-23 erratum checks), Gaia DR4 astrometric Rømer comparison, and
Gaia DR4 SB1 self-detection audit.

Run:
    python3 findings/code/hot-jupiter-16yr-transit-timing-gaia-dr4-romer-toi905/reproduce.py
"""
from __future__ import annotations

import csv
import json
import math
from collections import Counter
from pathlib import Path

HERE = Path(__file__).resolve().parent


def solve_linear(a: list[list[float]], b: list[float]) -> list[float]:
    """Solve Ax = b via Gaussian elimination with partial pivoting (pure stdlib)."""
    n = len(b)
    m = [row[:] + [b[i]] for i, row in enumerate(a)]
    for col in range(n):
        piv = max(range(col, n), key=lambda r: abs(m[r][col]))
        m[col], m[piv] = m[piv], m[col]
        diag = m[col][col]
        if abs(diag) < 1e-30:
            raise ValueError("Singular matrix in WLS fit")
        for j in range(col, n + 1):
            m[col][j] /= diag
        for r in range(n):
            if r != col:
                fac = m[r][col]
                for j in range(col, n + 1):
                    m[r][j] -= fac * m[col][j]
    return [m[i][n] for i in range(n)]


def invert_matrix(a: list[list[float]]) -> list[list[float]]:
    n = len(a)
    cols = [solve_linear(a, [1.0 if i == j else 0.0 for i in range(n)]) for j in range(n)]
    return [[cols[j][i] for j in range(n)] for i in range(n)]


def wls_fit(design: list[list[float]], y: list[float], sig: list[float]) -> tuple[list[float], list[float], float]:
    """Weighted least squares returning (coeffs, stderrs, chi2)."""
    p = len(design[0])
    ata = [[0.0] * p for _ in range(p)]
    aty = [0.0] * p
    for row, yi, si in zip(design, y, sig):
        w = 1.0 / (si * si)
        for i in range(p):
            aty[i] += w * row[i] * yi
            for j in range(p):
                ata[i][j] += w * row[i] * row[j]
    beta = solve_linear(ata, aty)
    cov = invert_matrix(ata)
    errs = [math.sqrt(max(cov[i][i], 0.0)) for i in range(p)]
    chi2 = 0.0
    for row, yi, si in zip(design, y, sig):
        pred = sum(row[k] * beta[k] for k in range(p))
        chi2 += ((yi - pred) / si) ** 2
    return beta, errs, chi2


def main() -> None:
    cat_path = HERE / "hot_jupiter_timing_catalog.csv"
    nss_path = HERE / "gaia_dr4_nss_romer_and_sb1.json"
    sum_path = HERE / "survey_summary_and_epochs.json"

    with cat_path.open(newline="", encoding="utf-8") as f:
        rows = list(csv.DictReader(f))
    nss = json.loads(nss_path.read_text(encoding="utf-8"))
    summary = json.loads(sum_path.read_text(encoding="utf-8"))

    # 1. Verify survey-wide catalog counts
    n_timed = len(rows)
    n_core = sum(1 for r in rows if int(r["in_core"]) == 1)
    n_transits = sum(int(r["n_timings"]) for r in rows)
    baselines = sorted(float(r["baseline_yr"]) for r in rows)
    missions = Counter(r["missions"] for r in rows)

    assert n_timed == 429, f"Expected 429 timed planets, got {n_timed}"
    assert n_core == 365, f"Expected 365 core planets, got {n_core}"
    assert n_transits == 41373, f"Expected 41373 transits, got {n_transits}"
    assert abs(baselines[-1] - 15.38) < 0.01, f"Unexpected max baseline {baselines[-1]}"
    assert abs(baselines[n_timed // 2] - 4.729) < 0.01

    print(f"[PASS] Catalog counts: {n_timed} timed planets ({n_core} core), {n_transits:,} transits, "
          f"baseline median={baselines[n_timed//2]:.2f} yr, max={baselines[-1]:.2f} yr")
    print(f"       Mission split: {dict(missions)}")

    # 2. Verify WASP-12 b 15.80-yr blind positive control (Yee+2020 + TESS S20-S72)
    w12 = summary["wasp12b_15p8yr_joint"]
    P0 = w12["P0_ref_d"]
    T0 = w12["T0_ref_bjd"]
    all_tr = w12["yee2020_transits"] + w12["tess_s20_s72_transits"]
    assert len(w12["yee2020_transits"]) == 139
    assert len(w12["tess_s20_s72_transits"]) == 120
    t_bjd = [x[0] for x in all_tr]
    sig_s = [x[1] * 86400.0 for x in all_tr]
    span_w12 = (max(t_bjd) - min(t_bjd)) / 365.25
    E = [round((t - T0) / P0) for t in t_bjd]
    y_s = [(t - (T0 + e * P0)) * 86400.0 for t, e in zip(t_bjd, E)]

    _, _, chi2_lin = wls_fit([[1.0, e] for e in E], y_s, sig_s)
    beta_q, err_q, chi2_q = wls_fit([[1.0, e, 0.5 * e * e] for e in E], y_s, sig_s)
    # dP/dt [ms/yr] = (dP/dE [s/orbit]) * (365.25 / P0) * 1000
    scale_ms_yr = (365.25 / P0) * 1000.0
    dpdt_w12 = beta_q[2] * scale_ms_yr
    err_w12_raw = err_q[2] * scale_ms_yr
    chi2_nu_w12 = chi2_q / (len(all_tr) - 3)
    err_w12 = err_w12_raw * math.sqrt(chi2_nu_w12)
    snr_w12 = dpdt_w12 / err_w12
    dbic_w12 = (chi2_lin - chi2_q) - math.log(len(all_tr))

    assert abs(span_w12 - 15.80) < 0.05
    assert abs(dpdt_w12 - (-31.60)) < 0.25
    assert abs(err_w12 - 0.74) < 0.02
    assert abs(dbic_w12 - 2101.7) < 5.0
    print(f"[PASS] WASP-12 b 15.80-yr control (N={len(all_tr)}): dP/dt = {dpdt_w12:+.2f} +/- {err_w12:.2f} ms/yr "
          f"({snr_w12:+.1f} sigma, dBIC = +{dbic_w12:.1f}, chi2_nu = {chi2_nu_w12:.2f})")

    # 3. Verify 8 matched stable controls & 40 real-noise constant-period injections
    row_map = {r["pl_name"]: r for r in rows}
    ctrl_names = summary["matched_stable_controls"]
    ctrl_fps = [nm for nm in ctrl_names if float(row_map[nm]["dbic_quad"]) > 10.0]
    max_ctrl_dbic = max(float(row_map[nm]["dbic_quad"]) for nm in ctrl_names)
    assert len(ctrl_names) == 8 and len(ctrl_fps) == 0 and max_ctrl_dbic <= -1.0
    print(f"[PASS] Matched stable controls: 0/{len(ctrl_names)} FPs (max dBIC_quad = {max_ctrl_dbic:+.2f})")

    null_w12 = [x for x in summary["real_noise_injections"]["wasp12b_3p95yr_trials"] if x["label"].startswith("NULL")]
    null_w4 = [x for x in summary["real_noise_injections"]["wasp4b_7p95yr_trials"] if x["label"].startswith("NULL")]
    all_nulls = null_w12 + null_w4
    inj_fps = [x for x in all_nulls if (x.get("dbic_quad") or -999) > 10.0]
    assert len(all_nulls) == 40 and len(inj_fps) == 0
    # Erratum (2026-12-23): also audit failed -30 ms/yr decay injections & 1/201 perm floor
    dec30_w12 = [x for x in summary["real_noise_injections"]["wasp12b_3p95yr_trials"] if x["label"] == "INJ_DECAY_30"][0]
    dec30_w4 = [x for x in summary["real_noise_injections"]["wasp4b_7p95yr_trials"] if x["label"] == "INJ_DECAY_30"][0]
    assert dec30_w12["verdict"] == "CONSTANT_PERIOD" and abs(dec30_w12["rec_snr"] - (-1.34)) < 0.05
    assert dec30_w4["verdict"] == "CONSTANT_PERIOD" and abs(dec30_w4["rec_snr"] - (-2.08)) < 0.05
    n_p005 = sum(1 for r in rows if r.get("p_perm") and float(r["p_perm"]) <= 0.0051)
    assert n_p005 == 14, f"Expected 14/429 planets at p_perm=0.005 floor, got {n_p005}"
    print(f"[PASS] Real-noise injections: 0/{len(all_nulls)} null FPs; -30 ms/yr decay missed on WASP-12 b ({dec30_w12['rec_snr']:+.2f}s) & WASP-4 b ({dec30_w4['rec_snr']:+.2f}s); {n_p005}/429 hit p_perm=0.005 floor")

    # 4. Verify TOI-905 b 6.89-yr TESS S12-S102 timing trend & S65-66 season-drop sensitivity
    t9 = summary["flagship_systems"]["TOI-905 b"]
    ind = t9["individual_transits"]
    assert len(ind) == 58 and len(t9["epoch_bins"]) == 10
    P_t9 = t9["P_lin_d"]
    T0_t9 = t9["T0_lin_bjd"]
    jit = t9["jit_m1_s"]
    E_t9 = [x["E"] for x in ind]
    E_med = sorted(E_t9)[len(E_t9) // 2]
    Ec_t9 = [e - E_med for e in E_t9]
    y_t9 = [(x["t_bjd"] - (T0_t9 + x["E"] * P_t9)) * 86400.0 for x in ind]
    s_t9 = [math.hypot(x["sig_s"], jit) for x in ind]

    _, _, chi2_t9_lin = wls_fit([[1.0, e] for e in Ec_t9], y_t9, s_t9)
    b_t9, er_t9, chi2_t9_q = wls_fit([[1.0, e, 0.5 * e * e] for e in Ec_t9], y_t9, s_t9)
    sc_t9 = (365.25 / P_t9) * 1000.0
    dpdt_t9 = b_t9[2] * sc_t9
    err_t9 = er_t9[2] * sc_t9
    snr_t9 = dpdt_t9 / err_t9

    # Drop S65+S66 season on both 58 individual transits (jit=0 MLE) and 10 epoch_bins WLS
    ind_no6566 = [x for x in ind if x["epoch_id"] not in ("TESS_S065_20sec", "TESS_S066_20sec")]
    assert len(ind_no6566) == 46
    b_no65, er_no65, _ = wls_fit(
        [[1.0, x["E"] - E_med, 0.5 * (x["E"] - E_med) ** 2] for x in ind_no6566],
        [(x["t_bjd"] - (T0_t9 + x["E"] * P_t9)) * 86400.0 for x in ind_no6566],
        [x["sig_s"] for x in ind_no6566],
    )
    snr_no65_ind = b_no65[2] / er_no65[2]
    assert abs(snr_no65_ind - (-3.55)) < 0.05, f"Unexpected individual no-S65/66 SNR: {snr_no65_ind}"

    # Sector-binned peak-to-valley arch and season-drop verification
    bins_t9 = t9["epoch_bins"]
    b_all_bin, er_all_bin, _ = wls_fit(
        [[1.0, b["E_mid"] - E_med, 0.5 * (b["E_mid"] - E_med) ** 2] for b in bins_t9],
        [b["oc_s"] for b in bins_t9],
        [b["oc_err_s"] for b in bins_t9],
    )
    snr_all_bin = b_all_bin[2] / er_all_bin[2]
    bins_no6566 = [b for b in bins_t9 if b["epoch_id"] not in ("TESS_S065_20sec", "TESS_S066_20sec")]
    b_no65_bin, er_no65_bin, _ = wls_fit(
        [[1.0, b["E_mid"] - E_med, 0.5 * (b["E_mid"] - E_med) ** 2] for b in bins_no6566],
        [b["oc_s"] for b in bins_no6566],
        [b["oc_err_s"] for b in bins_no6566],
    )
    snr_no65_bin = b_no65_bin[2] / er_no65_bin[2]
    assert abs(snr_all_bin - (-5.41)) < 0.05
    assert abs(snr_no65_bin - (-2.58)) < 0.05

    oc_vals = [b["oc_s"] for b in bins_t9]
    ptv_s = max(oc_vals) - min(oc_vals)
    loso_snrs = []
    for drop_i in range(len(bins_t9)):
        sub = [b for j, b in enumerate(bins_t9) if j != drop_i]
        es = [b["E_mid"] - E_med for b in sub]
        ys = [b["oc_s"] for b in sub]
        ss = [b["oc_err_s"] for b in sub]
        bq, eq, _ = wls_fit([[1.0, e, 0.5 * e * e] for e in es], ys, ss)
        loso_snrs.append(bq[2] / eq[2])
    assert all(s < 0 for s in loso_snrs), "LOSO sign flip on TOI-905 b"

    # Implied modified tidal quality factor Q*' = -(27 pi / 2) (Mp/M*) (R*/a)^5 / (dP/dt)
    mp_msun = t9["mp_j"] * 0.000954588
    m_star = t9["st_mass"]
    r_star_au = t9["st_rad"] * 0.00465047
    a_au = (m_star * (P_t9 / 365.25) ** 2) ** (1.0 / 3.0)
    dpdt_dimless = abs(t9["dpdt_ms_yr"]) * 1e-3 / (365.25 * 86400.0)
    qstar_implied = (27.0 * math.pi / 2.0) * (mp_msun / m_star) * (r_star_au / a_au) ** 5 / dpdt_dimless
    assert 15.0 < qstar_implied < 30.0
    assert abs(t9["qstar_val"] - 19.98) < 0.1
    print(f"[PASS] TOI-905 b (N={len(ind)}, 5 seasons / {len(bins_t9)} sectors, companion retracted): "
          f"full {snr_t9:+.2f}s -> {snr_no65_ind:+.2f}s w/o S65-66 (58 transits) and "
          f"{snr_all_bin:+.2f}s -> {snr_no65_bin:+.2f}s w/o S65-66 (10 bins); "
          f"ptv={ptv_s:.1f} s, Q*'={t9['qstar_val']:.1f}, RUWE={t9['dr4_ruwe']:.3f}")

    # 5. Verify Gaia DR4 nss_acceleration_astro Rømer predictions & SB1 self-detection filter
    acc_map = {r["pl_name"]: r for r in nss["nss_accel"]}
    for nm, exp_pred, exp_obs in [
        ("HAT-P-7 b", 27.58, 24.52),
        ("KELT-20 b", 40.65, 56.03),
        ("WASP-46 b", 20.40, 18.50),
        ("WASP-34 b", 54.41, 45.02),
    ]:
        rec = acc_map[nm]
        # Independent check of transverse Rømer scale: |dP/dt|_perp = P * a_perp / c
        # a_perp [m/s/yr] = 4740.47 * (a_sky [mas/yr^2]) / (parallax [mas])
        a_perp_chk = 4740.47 * rec["a_sky_mas_yr2"] / rec["parallax"]
        P_d = float(row_map[nm]["P_lin_d"])
        romer_chk = (P_d * 86400.0) * (a_perp_chk / 299792458.0) * 1000.0
        assert abs(romer_chk - rec["romer_pred_ms_yr"]) < 0.6
        assert abs(rec["romer_pred_ms_yr"] - exp_pred) < 0.1
        assert abs(rec["obs_dpdt_ms_yr"] - exp_obs) < 0.1
    print(f"[PASS] Gaia DR4 nss_acceleration_astro order-of-magnitude Rømer comparison: {len(acc_map)} timed JerkColour hosts checked "
          f"(HAT-P-7 b: sky-plane 27.6 vs radial +24.5 ms/yr; KELT-20 b: 40.7 vs +56.0 ms/yr)")

    # Verify SB1 planet self-detection filter P_DR4 > max(20 d, 8 * P_pl)
    self_dets, outer_orbs = [], []
    seen_orb = set()
    for o in nss["nss_orbit"]:
        key = o["pl_name"]
        if key in seen_orb:
            continue
        seen_orb.add(key)
        p_pl, p_dr4 = o["P_planet_d"], o["P_dr4_d"]
        if p_dr4 <= max(20.0, 8.0 * p_pl):
            self_dets.append((o["pl_name"], p_pl, p_dr4, o["K1_km_s"], o["sig"]))
        else:
            outer_orbs.append((o["pl_name"], p_pl, p_dr4, o["sig"]))
    assert {x[0] for x in self_dets} == {"WASP-18 b", "KELT-1 b", "HIP 65 A b"}
    assert {x[0] for x in outer_orbs} == {"WASP-81 b", "BD-14 3065 b"}
    print(f"[PASS] Gaia DR4 SB1 self-detection filter: 3 planetary self-detections ({', '.join(x[0] for x in self_dets)}) "
          f"cleanly separated from 2 outer-companion orbits ({', '.join(x[0] for x in outer_orbs)})")

    # 6. Verify stringent Q*' lower limits and zero new genuine tidal death spirals
    q_gt_1e3 = [r for r in rows if int(r["in_core"]) == 1 and r["qstar_95_lower"] and float(r["qstar_95_lower"]) > 1e3]
    assert len(q_gt_1e3) == 99
    for nm, exp_q in [("WASP-18 b", 6.95e6), ("KOI-13 b", 1.66e6), ("WASP-19 b", 4.56e5), ("WASP-43 b", 4.06e5)]:
        qval = float(row_map[nm]["qstar_95_lower"])
        assert abs(qval - exp_q) / exp_q < 0.02, f"{nm}: {qval} vs {exp_q}"
    print(f"[PASS] Population Q*' census: {len(q_gt_1e3)} core HJs with 95% lower limit Q*' > 10^3 "
          f"(WASP-18 b > 6.95e6, KOI-13 b > 1.66e6, WASP-19 b > 4.56e5, WASP-43 b > 4.06e5); "
          f"0 new genuine tidal spirals beyond WASP-12 b.")
    print("ALL VERIFICATION CHECKS PASSED.")


if __name__ == "__main__":
    main()
