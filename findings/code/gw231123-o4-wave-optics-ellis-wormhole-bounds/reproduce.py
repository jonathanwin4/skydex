#!/usr/bin/env python3
"""Self-contained zero-network verification script for the GW231123 wave-optics
precession audit and 15-event LIGO O4a/b/c Ellis wormhole comoving density bounds.

Verifies from the bundled derived tables and summary JSON:
  1. Exact complex-contour float64 diffraction accuracy (stored 240 w x 48 y grid
     verification against analytic 1F1 to 2.24e-14, plus live complex-contour
     re-evaluation of the Ellis 1/r^2 integral against the two-image geometric-optics
     limit when NumPy and SciPy are installed).
  2. Three-waveform precession audit on GW231123_135430 (IMRPhenomXAS -> IMRPhenomXPHM
     -> IMRPhenomPv2) and full 15-event O4a/b/c H1+L1 census (0/15 pass <1% FAR gate).
  3. Empirical <1% false-alarm threshold recomputed from 60 real-O4-noise unlensed GR
     trials (30 aligned + 30 precessing) and real-noise injection recovery efficiencies
     across 225 Ellis-wormhole injections.
  4. First-principles flat-LCDM optical-depth recomputation of the 90% CL comoving
     number density bounds n_WH(a) across a = 0.10-3.50 AU and companion Point-Mass
     f_DM bounds, cross-checked against table_ellis_wormhole_density_bounds.csv.
"""
from __future__ import annotations

import csv
import json
import math
from pathlib import Path

HERE = Path(__file__).resolve().parent

G_SI = 6.67430e-11
C_SI = 2.99792458e8
MSUN_SI = 1.98847e30
AU_M = 1.495978707e11
MPC_M = 3.085677581491367e22
H0_SI = 67.4e3 / MPC_M
OMEGA_M = 0.315
OMEGA_L = 0.685


def _trapz(y: list[float], x: list[float]) -> float:
    return sum(0.5 * (y[i] + y[i + 1]) * (x[i + 1] - x[i]) for i in range(len(x) - 1))


def _linspace(a: float, b: float, n: int) -> list[float]:
    if n <= 1:
        return [a]
    step = (b - a) / (n - 1)
    return [a + i * step for i in range(n)]


def _geomspace(a: float, b: float, n: int) -> list[float]:
    la, lb = math.log(a), math.log(b)
    return [math.exp(v) for v in _linspace(la, lb, n)]


def _quantile_linear(vals: list[float], q: float) -> float:
    s = sorted(vals)
    pos = q * (len(s) - 1)
    lo = int(math.floor(pos))
    hi = min(lo + 1, len(s) - 1)
    frac = pos - lo
    return s[lo] * (1.0 - frac) + s[hi] * frac


def comoving_mpc(z: float) -> float:
    if z <= 0.0:
        return 0.0
    zs = _linspace(0.0, z, 200)
    inv_e = [1.0 / math.sqrt(OMEGA_M * ((1.0 + zi) ** 3) + OMEGA_L) for zi in zs]
    return (C_SI / H0_SI / MPC_M) * _trapz(inv_e, zs)


def d_angular_mpc(z1: float, z2: float) -> float:
    return max(0.0, (comoving_mpc(z2) - comoving_mpc(z1)) / (1.0 + z2))


def ellis_w100_and_re(a_au: float, z_l: float, z_s: float) -> tuple[float, float]:
    dl = d_angular_mpc(0.0, z_l) * MPC_M
    ds = d_angular_mpc(0.0, z_s) * MPC_M
    dls = d_angular_mpc(z_l, z_s) * MPC_M
    if dl <= 0.0 or ds <= 0.0 or dls <= 0.0:
        return 0.0, 0.0
    d_eff = dl * dls / ds
    r_e = (0.25 * math.pi * ((a_au * AU_M) ** 2) * d_eff) ** (1.0 / 3.0)
    w100 = (2.0 * math.pi * 100.0 / C_SI) * ((r_e ** 2) / d_eff) * (1.0 + z_l)
    return w100, r_e


def trilinear_eff(
    snr: float,
    log_w: float,
    y_val: float,
    snrs: list[float],
    log_ws: list[float],
    ys: list[float],
    cube: dict[tuple[int, int, int], float],
) -> float:
    def bracket(grid: list[float], val: float) -> tuple[int, int, float] | None:
        if val < grid[0] or val > grid[-1]:
            return None
        for i in range(len(grid) - 1):
            if grid[i] <= val <= grid[i + 1]:
                t = (val - grid[i]) / (grid[i + 1] - grid[i])
                return i, i + 1, t
        return len(grid) - 1, len(grid) - 1, 0.0

    b0 = bracket(snrs, snr)
    b1 = bracket(log_ws, log_w)
    b2 = bracket(ys, y_val)
    if b0 is None or b1 is None or b2 is None:
        return 0.0
    i0, i1, t0 = b0
    j0, j1, t1 = b1
    k0, k1, t2 = b2
    acc = 0.0
    for ii, w0 in ((i0, 1.0 - t0), (i1, t0)):
        for jj, w1 in ((j0, 1.0 - t1), (j1, t1)):
            for kk, w2 in ((k0, 1.0 - t2), (k1, t2)):
                acc += w0 * w1 * w2 * cube[(ii, jj, kk)]
    return acc


def verify_live_ellis_contour() -> str:
    """Optionally run a live float64 complex-contour check if NumPy + SciPy exist."""
    try:
        import numpy as np
        from scipy.special import hankel1e, hankel2e, j0, jv
    except ImportError:
        return "SKIPPED (numpy/scipy not installed; verified via waveoptics_verification.json)"

    def ew_stationary(y: float) -> tuple[float, float, float, float, float, float]:
        rp = np.roots([1.0, -y, 0.0, -1.0])
        xp = float(np.real(rp[np.isreal(rp) & (np.real(rp) > 0)][0]))
        rm_all = np.roots([1.0, y, 0.0, -1.0])
        rm = float(np.real(rm_all[np.isreal(rm_all) & (np.real(rm_all) > 0)][0]))
        phi_p = 0.5 * (xp - y) ** 2 + 1.0 / xp
        phi_m = 0.5 * (rm + y) ** 2 + 1.0 / rm
        det_p = (1.0 - 1.0 / xp**3) * (1.0 + 2.0 / xp**3)
        det_m = (1.0 - 1.0 / rm**3) * (1.0 + 2.0 / rm**3)
        return xp, rm, phi_p, phi_m - phi_p, 1.0 / abs(det_p), 1.0 / abs(det_m)

    def f_ew_contour(w: float, y: float) -> complex:
        xp, _, phi_0, _, _, _ = ew_stationary(y)
        x_c = max(y + 2.5, xp + 2.0, 4.0)
        x0 = min(0.35, 0.5 / max(1.0, math.sqrt(w)))
        u0 = 1.0 / x0
        t_small = 30.0 / max(w, 0.05)
        gl_x48, gl_w48 = np.polynomial.legendre.leggauss(48)
        i_small = 0.0j
        edges = np.array([0.0, 0.05, 0.2, 0.5, 1.0]) * t_small
        for a, b in zip(edges[:-1], edges[1:]):
            t = 0.5 * (b - a) * gl_x48 + 0.5 * (b + a)
            wt = 0.5 * (b - a) * gl_w48
            x = 1.0 / (u0 + 1j * t)
            dxdt = 1j / (u0 + 1j * t) ** 2
            phase = 1j * w * (0.5 * x * x + u0) - w * t
            i_small += np.sum(wt * x * jv(0, w * x * y) * np.exp(phase) * dxdt)

        n_osc = w * (0.5 * (x_c + y) ** 2 + 1.0 / x0) / (2.0 * np.pi)
        n_panels = int(np.clip(math.ceil(n_osc / 3.0) + 8, 8, 220))
        gl_x, gl_w = np.polynomial.legendre.leggauss(64)
        x_edges = np.linspace(math.sqrt(x0), math.sqrt(x_c), n_panels + 1) ** 2
        a, b = x_edges[:-1, None], x_edges[1:, None]
        xg = 0.5 * (b - a) * gl_x[None, :] + 0.5 * (b + a)
        wg = 0.5 * (b - a) * gl_w[None, :]
        i_mid = np.sum(wg * xg * j0(w * xg * y) * np.exp(1j * w * (0.5 * xg * xg + 1.0 / xg)))

        d_lin = w * (x_c - y) / math.sqrt(2.0)
        t_tail = min((-d_lin + math.sqrt(d_lin * d_lin + 2.0 * w * 35.0)) / max(w, 1e-6), 40.0 / math.sqrt(max(w, 0.01)))
        rot = np.exp(1j * np.pi / 4.0)
        n_tail = int(np.clip(math.ceil(w * y * t_tail / 10.0) + 4, 6, 40))
        t_edges = np.linspace(0.0, t_tail, n_tail + 1)
        ta, tb = t_edges[:-1, None], t_edges[1:, None]
        tg = 0.5 * (tb - ta) * gl_x[None, :] + 0.5 * (tb + ta)
        wtg = 0.5 * (tb - ta) * gl_w[None, :]
        xt = x_c + tg * rot
        z_arg = w * y * xt
        pbase = 1j * w * (0.5 * xt * xt + 1.0 / xt)
        i_tail = np.sum(wtg * xt * 0.5 * (hankel1e(0, z_arg) * np.exp(pbase + 1j * z_arg) + hankel2e(0, z_arg) * np.exp(pbase - 1j * z_arg)) * rot)
        return complex(-1j * w * np.exp(1j * w * (0.5 * y * y - phi_0)) * (i_small + i_mid + i_tail))

    w_test, y_test = 40.0, 1.5
    f_num = f_ew_contour(w_test, y_test)
    _, _, _, dtau, mu_p, mu_m = ew_stationary(y_test)
    f_geo = math.sqrt(mu_p) - 1j * math.sqrt(mu_m) * np.exp(1j * w_test * dtau)
    rel = abs(f_num - f_geo) / abs(f_geo)
    assert rel < 1e-3, f"Live Ellis contour check failed: rel={rel}"
    return f"PASS (live EW w=40, y=1.5: |F|={abs(f_num):.6f} vs geom {abs(f_geo):.6f}, rel_diff={rel:.3e})"


def main() -> int:
    ver = json.loads((HERE / "waveoptics_verification.json").read_text(encoding="utf-8"))
    summary = json.loads((HERE / "o4_waveoptics_summary.json").read_text(encoding="utf-8"))
    with (HERE / "table_o4_bbh_waveoptics_results.csv").open(encoding="utf-8", newline="") as f:
        ev_rows = list(csv.DictReader(f))
    with (HERE / "table_ellis_wormhole_density_bounds.csv").open(encoding="utf-8", newline="") as f:
        bound_rows = list(csv.DictReader(f))

    # 1. Exact wave-optics diffraction verification
    pm_err = float(ver["max_rel_err_PM_vs_exact_1F1"])
    ew_best = min(float(x["rel_diff_vs_geo"]) for x in ver["ew_high_w_geom_checks"])
    assert pm_err < 1e-13, f"PM error too large: {pm_err}"
    assert ew_best < 5e-4, f"EW high-w check too large: {ew_best}"
    live_msg = verify_live_ellis_contour()
    print(f"[1] Diffraction engine: PM vs 1F1 max rel err = {pm_err:.2e} | EW high-w rel diff = {ew_best:.2e} | {live_msg}")

    # 2. Null calibration and empirical threshold (with exceedance audit)
    nc = summary["null_calibration"]
    aligned = [float(x) for x in nc["aligned_all"]]
    prec_xas = [float(x) for x in nc["prec_xas_all"]]
    prec_gated = [float(x) for x in nc["prec_gated_all"]]
    assert len(aligned) == 30 and len(prec_xas) == 30 and len(prec_gated) == 30
    q99_gated = _quantile_linear(prec_gated, 0.99)
    thresh_recomp = max(8.0, q99_gated + 0.5)
    thresh_stored = float(summary["detection_threshold_lnB_1pctFAR"])
    assert abs(thresh_recomp - thresh_stored) < 1e-9
    n_exc_prec = sum(1 for x in prec_gated if x >= thresh_recomp)
    n_exc_pool = sum(1 for x in (aligned + prec_gated) if x >= thresh_recomp)
    assert n_exc_prec == 1 and n_exc_pool == 1 and abs(max(prec_gated) - 12.5641) < 1e-3
    print(
        f"[2] Real-O4-noise null calibration (N=60): aligned q99={_quantile_linear(aligned, 0.99):+.2f}, "
        f"prec->XAS q99={_quantile_linear(prec_xas, 0.99):+.2f}, prec gated q99={q99_gated:+.2f} "
        f"-> empirical threshold lnB >= {thresh_recomp:.2f} (exceeded by {n_exc_prec}/30 precessing / "
        f"{n_exc_pool}/60 pooled at max={max(prec_gated):+.3f})"
    )

    # 3. GW231123 3-waveform precession audit & 15-event O4a/b/c census
    assert len(ev_rows) == 15 and summary["n_events_analyzed"] == 15
    by_name = {r["event"]: r for r in ev_rows}
    gw231123 = by_name["GW231123_135430"]
    gw250114 = by_name["GW250114_082203"]
    assert abs(float(gw231123["lnB_EW_XAS"]) - 24.614) < 0.01
    assert abs(float(gw231123["lnB_EW_XPHM"]) - 2.830) < 0.01
    assert abs(float(gw231123["lnB_EW_Pv2"]) - (-0.171)) < 0.01
    assert abs(float(gw231123["snr_Pv2"]) - 21.50) < 0.02
    assert abs(float(gw250114["snr_XPHM"]) - 78.63) < 0.02
    assert abs(float(gw250114["lnB_EW_XPHM"]) - (-5.549)) < 0.01

    passing = [r["event"] for r in ev_rows if float(r["lnB_EW_XPHM"]) >= thresh_recomp]
    assert len(passing) == 0, f"Unexpected passing events: {passing}"
    print(
        f"[3] GW231123_135430 3-waveform collapse: EW lnB = {float(gw231123['lnB_EW_XAS']):+.2f} (XAS) -> "
        f"{float(gw231123['lnB_EW_XPHM']):+.2f} (XPHM) -> {float(gw231123['lnB_EW_Pv2']):+.2f} (Pv2) | "
        f"SNR {float(gw231123['snr_XAS']):.2f} -> {float(gw231123['snr_XPHM']):.2f} -> {float(gw231123['snr_Pv2']):.2f} | "
        f"O4a/b/c detections: 0/15"
    )

    # 4. Injection recovery summary (225 trials = 3 SNR x 5 w100 x 5 y x 3 seeds)
    inj = summary["injection_recovery_summary"]
    snrs = sorted({float(r["snr"]) for r in inj})
    ws = sorted({float(r["w100"]) for r in inj})
    ys = sorted({float(r["y"]) for r in inj})
    log_ws = [math.log(w) for w in ws]
    cube = {}
    for r in inj:
        key = (snrs.index(float(r["snr"])), ws.index(float(r["w100"])), ys.index(float(r["y"])))
        cube[key] = float(r["efficiency"])
    eff_by_snr = {}
    for snr_v in snrs:
        sub = [float(r["efficiency"]) for r in inj if float(r["snr"]) == snr_v and float(r["y"]) <= 1.0]
        eff_by_snr[int(snr_v)] = 100.0 * sum(sub) / len(sub)
    print(
        f"[4] Real-O4-noise Ellis-WH injection efficiency (225 trials, y<=1.0): "
        + ", ".join(f"SNR={k}: {v:.1f}%" for k, v in eff_by_snr.items())
    )

    # 5. First-principles recomputation of 0.1-3.5 AU Ellis wormhole 90% CL comoving bounds
    events = summary["events"]
    a_grid = _geomspace(0.10, 3.50, 25)
    y_int = _linspace(0.15, 2.00, 38)
    max_rel_diff = 0.0
    recomp_bounds = []
    for idx, a_au in enumerate(a_grid):
        tau_cal = 0.0
        tau_id = 0.0
        for ev in events:
            z_s = max(float(ev["z"]), 0.02)
            snr_ev = min(60.0, max(22.0, float(ev["gr_A"]["snr_net"])))
            z_ls = _linspace(0.02 * z_s, 0.98 * z_s, 30)
            ic, ii = [], []
            for z_l in z_ls:
                w100, r_e_m = ellis_w100_and_re(a_au, z_l, z_s)
                if w100 < 0.15 or r_e_m <= 0.0:
                    ic.append(0.0)
                    ii.append(0.0)
                    continue
                r_e_mpc = r_e_m / MPC_M
                dpath = (C_SI / H0_SI / MPC_M) * ((1.0 + z_l) ** 2) / math.sqrt(OMEGA_M * ((1.0 + z_l) ** 3) + OMEGA_L)
                w_cl = min(30.0, max(0.3, w100))
                lw_cl = math.log(w_cl)
                y_integrand = [2.0 * yv * trilinear_eff(snr_ev, lw_cl, yv, snrs, log_ws, ys, cube) for yv in y_int]
                sig_f = _trapz(y_integrand, y_int)
                ic.append(dpath * math.pi * (r_e_mpc ** 2) * sig_f)
                ii.append(dpath * math.pi * (r_e_mpc ** 2))
            tau_cal += _trapz(ic, z_ls)
            tau_id += _trapz(ii, z_ls)
        n90_cal = -math.log(0.10) / tau_cal
        csv_n90 = float(bound_rows[idx]["n_WH_90CL_Mpc3_calibrated"])
        rel = abs(n90_cal - csv_n90) / csv_n90
        max_rel_diff = max(max_rel_diff, rel)
        recomp_bounds.append((a_au, n90_cal))

    assert max_rel_diff < 5e-4, f"Cosmological bound mismatch: max_rel_diff={max_rel_diff}"
    w03_nonzero = sum(1 for r in inj if abs(float(r["w100"]) - 0.3) < 1e-6 and float(r["efficiency"]) > 0.0)
    assert w03_nonzero == 1, f"Expected 1/15 non-zero cells at w100=0.3, got {w03_nonzero}"
    print(
        f"[5] Ellis wormhole nominal 90% CL comoving bounds (25-pt grid, max rel diff vs CSV = {max_rel_diff:.2e}):\n"
        f"    a = 0.24 AU (loud-only): n_WH < {recomp_bounds[6][1]:.2e} Mpc^-3 | "
        f"a = 0.51 AU: n_WH < {recomp_bounds[11][1]:.2e} Mpc^-3 | "
        f"a = 1.44 AU: n_WH < {recomp_bounds[18][1]:.2e} Mpc^-3 | "
        f"a = 3.50 AU: n_WH < {recomp_bounds[-1][1]:.2e} Mpc^-3 (no bound claimed < 0.24 AU)"
    )
    print("ALL VERIFICATION CHECKS PASSED.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
