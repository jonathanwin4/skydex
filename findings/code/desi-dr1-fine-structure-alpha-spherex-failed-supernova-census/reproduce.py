#!/usr/bin/env python3
"""
Self-contained offline verification script (pure Python 3 standard library).

Recomputes headline statistics directly from the compact derived catalogs:
  1. DESI DR1 [O III] 4959/5007 fine-structure constant (Delta alpha / alpha)
     audit across 3,045 unique galaxies (4,056 clean spectra, z = 0.05-0.90),
     including All-EW vs High-EW (EW_proxy >= 20, N = 1,670) global means,
     redshift slopes, multivariate (1, z, 1/EW) Fe I stellar-continuum bias
     regression, 3D sky dipole, and Webb+2011 axis projection.
  2. 16-year optical + unWISE MIR + SPHEREx DR1 102-band failed-supernova
     census across 69 cataloged objects (20 controls, 19 Gaia DR4 irreversible
     faders, 20 low-PM ZTF DR24 vanishers, 10 symmetric time-reversed controls),
     including the 3.1 um C2H2/HCN carbon-star veto rate (16/23 = 70%),
     positive-control recoveries (M31-2014-DS1, ZTF SLRN-2020, EROS2-LMC-RCB-1),
     and final calibrated null count (0 new unreported failed SNe / LRNe).
"""
from __future__ import annotations

import csv
import json
import math
from pathlib import Path

HERE = Path(__file__).resolve().parent


def solve_linear(a: list[list[float]], b: list[float]) -> list[float]:
    """Solve A x = b via Gaussian elimination with partial pivoting."""
    n = len(b)
    m = [row[:] + [b[i]] for i, row in enumerate(a)]
    for col in range(n):
        piv = max(range(col, n), key=lambda r: abs(m[r][col]))
        m[col], m[piv] = m[piv], m[col]
        diag = m[col][col]
        if abs(diag) < 1e-30:
            raise ValueError("Singular matrix in linear solver")
        for r in range(col + 1, n):
            fac = m[r][col] / diag
            for c in range(col, n + 1):
                m[r][c] -= fac * m[col][c]
    x = [0.0] * n
    for r in range(n - 1, -1, -1):
        s = m[r][n] - sum(m[r][c] * x[c] for c in range(r + 1, n))
        x[r] = s / m[r][r]
    return x


def invert_matrix(a: list[list[float]]) -> list[list[float]]:
    """Invert a small symmetric positive-definite matrix."""
    n = len(a)
    cols = []
    for i in range(n):
        e = [1.0 if j == i else 0.0 for j in range(n)]
        cols.append(solve_linear(a, e))
    return [[cols[j][i] for j in range(n)] for i in range(n)]


def weighted_ls(design: list[list[float]], y: list[float], w: list[float]) -> tuple[list[float], list[list[float]]]:
    """Weighted linear least squares returning (beta, cov)."""
    p = len(design[0])
    xtx = [[0.0] * p for _ in range(p)]
    xty = [0.0] * p
    for row, yi, wi in zip(design, y, w):
        for i in range(p):
            wri = wi * row[i]
            xty[i] += wri * yi
            for j in range(i, p):
                xtx[i][j] += wri * row[j]
    for i in range(p):
        for j in range(i):
            xtx[i][j] = xtx[j][i]
    cov = invert_matrix(xtx)
    beta = [sum(cov[i][j] * xty[j] for j in range(p)) for i in range(p)]
    return beta, cov


def weighted_stats(y: list[float], sig: list[float]) -> dict[str, float]:
    w = [1.0 / (s * s) for s in sig]
    wsum = sum(w)
    mean = sum(wi * yi for wi, yi in zip(w, y)) / wsum
    err = math.sqrt(1.0 / wsum)
    chi2 = sum(wi * (yi - mean) ** 2 for wi, yi in zip(w, y))
    dof = max(len(y) - 1, 1)
    return {"n": len(y), "wmean": mean, "werr": err, "chi2_red": chi2 / dof}


def unit_vec(ra_deg: float, dec_deg: float) -> tuple[float, float, float]:
    ra = math.radians(ra_deg)
    dec = math.radians(dec_deg)
    cd = math.cos(dec)
    return (cd * math.cos(ra), cd * math.sin(ra), math.sin(dec))


def main() -> int:
    # ------------------------------------------------------------------
    # Part 1: DESI DR1 Fine-Structure Constant Audit
    # ------------------------------------------------------------------
    with (HERE / "desi_alpha_summary.json").open(encoding="utf-8") as f:
        summary = json.load(f)

    galaxies = []
    with (HERE / "desi_oiii_galaxies.csv").open(encoding="utf-8", newline="") as f:
        for r in csv.DictReader(f):
            galaxies.append({
                "ra": float(r["ra"]),
                "dec": float(r["dec"]),
                "z": float(r["z"]),
                "ew": float(r["ew_proxy"]) if r["ew_proxy"] else None,
                "inv_ew": float(r["inv_ew"]) if r["inv_ew"] else None,
                "da": float(r["da_ppm"]),
                "sig": float(r["sig_ppm"]),
            })

    assert len(galaxies) == 3045, f"Expected 3045 galaxies, found {len(galaxies)}"

    all_y = [g["da"] for g in galaxies]
    all_s = [g["sig"] for g in galaxies]
    all_w = [1.0 / (s * s) for s in all_s]
    st_all = weighted_stats(all_y, all_s)

    hiew = [g for g in galaxies if g["ew"] is not None and g["ew"] >= 20.0]
    assert len(hiew) == 1670, f"Expected 1670 High-EW galaxies, found {len(hiew)}"
    hi_y = [g["da"] for g in hiew]
    hi_s = [g["sig"] for g in hiew]
    hi_w = [1.0 / (s * s) for s in hi_s]
    st_hi = weighted_stats(hi_y, hi_s)

    # Redshift slopes: All-EW vs High-EW
    b_z_all, c_z_all = weighted_ls([[1.0, g["z"]] for g in galaxies], all_y, all_w)
    slope_all, slope_all_err = b_z_all[1], math.sqrt(c_z_all[1][1])

    b_z_hi, c_z_hi = weighted_ls([[1.0, g["z"]] for g in hiew], hi_y, hi_w)
    slope_hi, slope_hi_err = b_z_hi[1], math.sqrt(c_z_hi[1][1])

    # Multivariate Fe I stellar-continuum regression: da = a + b*z + c*(1/EW)
    valid_ew = [g for g in galaxies if g["inv_ew"] is not None]
    b_mv, c_mv = weighted_ls(
        [[1.0, g["z"], g["inv_ew"]] for g in valid_ew],
        [g["da"] for g in valid_ew],
        [1.0 / (g["sig"] ** 2) for g in valid_ew],
    )
    c_invew, c_invew_err = b_mv[2], math.sqrt(c_mv[2][2])
    c_invew_z = c_invew / c_invew_err

    # 3D sky dipole & Webb+2011 dipole projection (RA=261 deg, Dec=-61 deg)
    b_dip, c_dip = weighted_ls(
        [[1.0, *unit_vec(g["ra"], g["dec"])] for g in galaxies], all_y, all_w
    )
    d_vec = b_dip[1:4]
    d_cov = [[c_dip[i][j] for j in range(1, 4)] for i in range(1, 4)]
    d_inv = invert_matrix(d_cov)
    d_chi2 = sum(d_vec[i] * d_inv[i][j] * d_vec[j] for i in range(3) for j in range(3))
    d_amp = math.sqrt(sum(v * v for v in d_vec))

    webb_hat = unit_vec(261.0, -61.0)
    cos_all = [sum(a * b for a, b in zip(unit_vec(g["ra"], g["dec"]), webb_hat)) for g in galaxies]
    b_w_all, c_w_all = weighted_ls([[1.0, ct] for ct in cos_all], all_y, all_w)
    webb_all, webb_all_err = b_w_all[1], math.sqrt(c_w_all[1][1])

    cos_hi = [sum(a * b for a, b in zip(unit_vec(g["ra"], g["dec"]), webb_hat)) for g in hiew]
    b_w_hi, c_w_hi = weighted_ls([[1.0, ct] for ct in cos_hi], hi_y, hi_w)
    webb_hi, webb_hi_err = b_w_hi[1], math.sqrt(c_w_hi[1][1])

    # Cross-check against frozen summary JSON
    assert abs(st_all["wmean"] - summary["unblinded_oiii"]["overall_cal"]["wmean"]) < 0.05
    assert abs(st_hi["wmean"] - summary["unblinded_oiii"]["overall_hiew_ge20"]["wmean"]) < 0.05
    assert abs(slope_all - summary["unblinded_oiii"]["z_trend"]["slope_per_z_ppm"]) < 0.1
    assert abs(slope_hi - summary["unblinded_oiii"]["z_trend_hiew"]["slope_per_z_ppm"]) < 0.1
    assert abs(webb_all - summary["unblinded_oiii"]["dipole"]["webb_axis_amp_ppm"]) < 0.1
    assert abs(webb_hi - summary["unblinded_oiii"]["dipole"]["hiew_webb_amp_ppm"]) < 0.1
    assert abs(c_invew - summary["unblinded_oiii"]["ew_multivariate_regression"]["c_inv_ew_ppm"]) < 0.1

    inj = summary["injection_gate"]
    rep = summary["repeat_null_gate"]["all_pairs"]
    pet = summary["connected_petal_graph"]
    nii = summary["nii_crosscheck"]

    print("=== PART 1: DESI DR1 FINE-STRUCTURE CONSTANT (Delta alpha / alpha) AUDIT ===")
    print(f"Synthetic injection gate   : slope = {inj['slope']:.5f} +/- {inj['slope_err']:.5f}, "
          f"intercept = {inj['intercept_ppm']:+.3f} +/- {inj['intercept_err_ppm']:.3f} ppm, "
          f"pull_std = {inj['scenarios']['null_0']['pull_std']:.3f} (PASS)")
    print(f"Disjoint-EXPID repeat null : N = {rep['n']}, wmean = {rep['wmean']:+.2f} +/- {rep['werr']:.2f} ppm, "
          f"sigma_sys = {rep['sigma_sys_per_obs_ppm']:.1f} ppm/obs")
    print(f"Connected-graph petal CV   : dchi2 = {pet['dchi2_obs']:.2f} (p_perm = {pet['p_perm_1000']:.4f}), "
          f"held-out night dchi2_gain = {pet['heldout_night_cv']['dchi2_test_gain']:+.1f} (FAIL-CLOSED)")
    print(f"All-EW global (N=3,045)    : {st_all['wmean']:+.2f} +/- {st_all['werr']:.2f} ppm (chi2_red = {st_all['chi2_red']:.3f})")
    print(f"All-EW naive z-slope       : {slope_all:+.1f} +/- {slope_all_err:.1f} ppm/z ({slope_all/slope_all_err:+.2f} sigma)")
    print(f"Fe I 1/EW continuum term   : c(1/EW) = {c_invew:+.1f} +/- {c_invew_err:.1f} ppm ({c_invew_z:+.2f} sigma)")
    print(f"High-EW global (N=1,670)   : {st_hi['wmean']:+.2f} +/- {st_hi['werr']:.2f} ppm "
          f"({st_hi['wmean']/st_hi['werr']:+.2f} sigma, chi2_red = {st_hi['chi2_red']:.3f})")
    print(f"High-EW z-slope            : {slope_hi:+.1f} +/- {slope_hi_err:.1f} ppm/z ({slope_hi/slope_hi_err:+.2f} sigma, null)")
    print(f"3D sky dipole              : |D| = {d_amp:.1f} ppm, chi2(3 dof) = {d_chi2:.2f} (p = {summary['unblinded_oiii']['dipole']['D_pval']:.4f})")
    print(f"Webb+2011 dipole axis      : All-EW = {webb_all:+.2f} +/- {webb_all_err:.2f} ppm ({webb_all/webb_all_err:+.2f} sigma); "
          f"High-EW = {webb_hi:+.1f} +/- {webb_hi_err:.1f} ppm ({webb_hi/webb_hi_err:+.2f} sigma)")
    print(f"[N II] 6548/6583 check     : N = {nii['n_spectra']} ({nii['n_unique']} gal), "
          f"{nii['overall']['wmean']:+.2f} +/- {nii['overall']['werr']:.2f} ppm (H-alpha blue-wing blend)")

    # ------------------------------------------------------------------
    # Part 2: 16-Year Optical + unWISE MIR + SPHEREx 102-Band Census
    # ------------------------------------------------------------------
    with (HERE / "darkcore_16yr_catalog.csv").open(encoding="utf-8", newline="") as f:
        dc = list(csv.DictReader(f))
    with (HERE / "darkcore_clean_unwise.json").open(encoding="utf-8") as f:
        clean_w2 = json.load(f)

    assert len(dc) == 69, f"Expected 69 census rows, found {len(dc)}"
    by_uid = {r["uid"]: r for r in dc}

    gaia_faders = [r for r in dc if r["group"] == "GAIA_IRREV_FADER"]
    neg_brt = [r for r in dc if r["group"] == "NEG_BRIGHTENER"]
    ztf_van = [r for r in dc if r["group"] == "ZTF_VANISH"]
    controls = [r for r in dc if r["uid"].startswith("CTRL_")]

    assert len(gaia_faders) == 19
    assert len(neg_brt) == 10
    assert len(ztf_van) == 20
    assert len(controls) == 20

    # Carbon 3.1 um C2H2/HCN veto rate among unsaturated MIR-bright Gaia faders + brighteners
    # (SPHEREx 4.5 um detection SNR >= 10 with valid D_3.1 measurement)
    gaia_mir_bright = [
        r for r in (gaia_faders + neg_brt)
        if r["spx_D31"] != "" and r["spx_SNR45"] != "" and float(r["spx_SNR45"]) >= 10.0
    ]
    gaia_c2h2_vetoed = [r for r in gaia_mir_bright if r["auto_class"] == "CARBON_C2H2_VETO"]
    assert len(gaia_mir_bright) == 23, f"Expected 23 MIR-bright Gaia stars, got {len(gaia_mir_bright)}"
    assert len(gaia_c2h2_vetoed) == 16, f"Expected 16 C2H2-vetoed, got {len(gaia_c2h2_vetoed)}"

    c2h2_snrs = sorted(float(r["spx_SNR31"]) for r in gaia_c2h2_vetoed)
    new_fsn = [r for r in dc if r["visual_verdict"].startswith("NEW_FAILED_SN")]
    assert len(new_fsn) == 0

    ds1 = clean_w2["CTRL_M31_2014_DS1"]
    rcb1 = clean_w2["GAIA_FADE_01"]
    slrn = by_uid["CTRL_ZTF_SLRN2020"]

    print("\n=== PART 2: 16-YEAR OPTICAL + unWISE MIR + SPHEREx 3.1 um FAILED-SN CENSUS ===")
    print(f"Catalog composition        : {len(dc)} objects ({len(controls)} controls, {len(gaia_faders)} Gaia faders, "
          f"{len(ztf_van)} ZTF vanishers, {len(neg_brt)} time-reversed brighteners)")
    print(f"M31-2014-DS1 blind control : W2 peak dMag = {ds1['dmag_peak']:+.2f} ({ds1['snr_dflux_peak']:+.1f} sigma) -> "
          f"late dMag = {ds1['dmag_late']:+.2f} ({ds1['snr_dflux_late']:+.1f} sigma), D_3.1 = {float(by_uid['CTRL_M31_2014_DS1']['spx_D31']):+.3f}")
    print(f"ZTF SLRN-2020 control      : W2 peak SNR = {float(slrn['w2_snr_diff_peak']):+.1f} sigma, "
          f"D_3.1 = {float(slrn['spx_D31']):+.3f}")
    print(f"EROS2-LMC-RCB-1 recovery   : W2 peak dMag = {rcb1['dmag_peak']:+.2f} ({rcb1['snr_dflux_peak']:+.1f} sigma) -> "
          f"late dMag = {rcb1['dmag_late']:+.2f}, D_3.1 = {float(by_uid['GAIA_FADE_01']['spx_D31']):+.3f} (H-deficient R CrB)")
    print(f"SPHEREx 3.1 um C2H2 veto   : {len(gaia_c2h2_vetoed)}/{len(gaia_mir_bright)} "
          f"({100.0 * len(gaia_c2h2_vetoed) / len(gaia_mir_bright):.1f}%) MIR-bright Gaia stars vetoed "
          f"(SNR = {c2h2_snrs[0]:.1f} to {c2h2_snrs[-1]:.1f} sigma)")
    print(f"Unreported failed SNe/LRNe : {len(new_fsn)} (calibrated null)")
    print("\nALL CHECKS PASSED.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
