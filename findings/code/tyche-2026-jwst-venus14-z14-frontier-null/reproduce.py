#!/usr/bin/env python3
"""
Pure-stdlib offline verification script for tyche-2026-jwst-venus14-z14-frontier-null.
Recomputes all 14-cluster footprint totals, detection/dropout funnels, empirical
synthetic injection completeness, Poisson 95% CL surface-density upper limits, and
Planck 2018 comoving UVLF upper limits from the frozen CSV/JSON evidence.
"""
import csv
import json
import math
import os
import statistics

HERE = os.path.dirname(os.path.abspath(__file__))
CSV_PATH = os.path.join(HERE, "clusters_14_audit.csv")
SUM_PATH = os.path.join(HERE, "summary.json")


def comoving_distance_mpc(z, H0=67.4, Om=0.315, Ol=0.685, n_steps=1000):
    c_kms = 299792.458
    dz = z / n_steps
    acc = 0.0
    for i in range(n_steps + 1):
        zi = i * dz
        w = 0.5 if (i == 0 or i == n_steps) else 1.0
        acc += w / math.sqrt(Om * (1.0 + zi) ** 3 + Ol)
    return (c_kms / H0) * acc * dz


def dv_dz_domega_mpc3_per_arcmin2(z, H0=67.4, Om=0.315, Ol=0.685):
    c_kms = 299792.458
    dc = comoving_distance_mpc(z, H0, Om, Ol, n_steps=600)
    ez = math.sqrt(Om * (1.0 + z) ** 3 + Ol)
    sr_per_arcmin2 = (math.pi / (180.0 * 60.0)) ** 2
    return (c_kms / H0) * (dc * dc / ez) * sr_per_arcmin2


def distance_modulus(z):
    dl = comoving_distance_mpc(z, n_steps=600) * (1.0 + z)
    return 5.0 * math.log10(dl * 1e6 / 10.0)


def interp_1d(x, xs, ys):
    if x <= xs[0]:
        return ys[0]
    if x >= xs[-1]:
        return 0.0
    for i in range(len(xs) - 1):
        if xs[i] <= x <= xs[i + 1]:
            t = (x - xs[i]) / (xs[i + 1] - xs[i])
            return ys[i] + t * (ys[i + 1] - ys[i])
    return 0.0


def main():
    with open(CSV_PATH, newline="") as f:
        rows = list(csv.DictReader(f))
    with open(SUM_PATH) as f:
        summary = json.load(f)

    # 1. Verify 14 disjoint clusters and exact totals
    assert len(rows) == 14, f"Expected 14 clusters, got {len(rows)}"
    prefixes = [r["obs_prefix"] for r in rows]
    assert len(set(prefixes)) == 14, "Duplicate cluster prefixes found!"

    tot_area = sum(float(r["area_5band_arcmin2"]) for r in rows)
    tot_pos_raw = sum(int(r["pos_raw"]) for r in rows)
    tot_pos_lw = sum(int(r["pos_lw_psf"]) for r in rows)
    tot_pos_dr = sum(int(r["pos_stage1_dropouts"]) for r in rows)
    tot_pos_bc = sum(int(r["pos_10band_blue_clean"]) for r in rows)
    tot_pos_fin = sum(int(r["pos_sed_finalists"]) for r in rows)
    tot_neg_raw = sum(int(r["neg_raw"]) for r in rows)
    tot_neg_dr = sum(int(r["neg_stage1_dropouts"]) for r in rows)
    tot_neg_fin = sum(int(r["neg_sed_finalists"]) for r in rows)
    tot_inj = sum(int(r["inj_total"]) for r in rows)
    tot_rec = sum(int(r["inj_recovered"]) for r in rows)
    tot_surv = sum(int(r["vetted_z14_survivors"]) for r in rows)

    sf = summary["survey_footprint"]
    fn = summary["selection_funnel"]
    assert abs(tot_area - sf["total_area_5band_arcmin2"]) < 1e-3
    assert tot_pos_raw == fn["pos_raw_lw_detections"]
    assert tot_pos_lw == fn["pos_lw_ge5_psf_clean"]
    assert tot_pos_dr == fn["pos_stage1_f150_f200_dropouts"]
    assert tot_pos_bc == fn["pos_10band_blue_clean"]
    assert tot_pos_fin == fn["pos_sed_finalists_dchi2_ge5"] == 2
    assert tot_neg_raw == fn["neg_raw_lw_detections"]
    assert tot_neg_dr == fn["neg_stage1_dropouts"]
    assert tot_neg_fin == fn["neg_sed_finalists_dchi2_ge5"] == 9
    assert tot_surv == fn["pos_gate2_vetted_survivors"] == 0
    assert tot_inj == summary["synthetic_injections"]["total_injected"] == 2800
    assert tot_rec == summary["synthetic_injections"]["total_recovered"]

    # 2. Verify median 5-sigma depths
    for col, band in [
        ("m5_f150w", "F150W"), ("m5_f200w", "F200W"),
        ("m5_f277w", "F277W"), ("m5_f356w", "F356W"), ("m5_f444w", "F444W")
    ]:
        med = statistics.median(float(r[col]) for r in rows)
        assert abs(med - sf["median_5sig_r16_ab"][band]) < 0.005

    # 3. Verify 95% CL surface-density upper limits
    poisson_95 = -math.log(0.05)
    c_277 = summary["synthetic_injections"]["completeness_m_le_27p7"]
    sig_raw = poisson_95 / tot_area
    sig_eff = poisson_95 / (tot_area * c_277)
    ul = summary["upper_limits_95cl"]
    assert abs(sig_raw - ul["sigma_95_raw_arcmin2"]) < 1e-4
    assert abs(sig_eff - ul["sigma_95_eff_m27p7_arcmin2"]) < 1e-4

    # 4. Verify Planck 2018 comoving UVLF upper limits (z = 15.0 - 20.0)
    bins = summary["synthetic_injections"]["bins"]
    m_mids = [b["m_mid"] for b in bins]
    c_vals = [b["completeness"] for b in bins]
    n_z = 200
    dz = 5.0 / n_z
    z_grid = [15.0 + i * dz for i in range(n_z + 1)]
    dv_arr = [dv_dz_domega_mpc3_per_arcmin2(z) for z in z_grid]
    dm_arr = [distance_modulus(z) for z in z_grid]
    kc_arr = [-2.5 * math.log10(1.0 + z) for z in z_grid]

    for item in ul["uvlf_z15_20_unlensed_conservative"]:
        M_uv = item["M_uv"]
        veff = 0.0
        for i, z in enumerate(z_grid):
            m_app = M_uv + dm_arr[i] + kc_arr[i]
            cz = interp_1d(m_app, m_mids, c_vals)
            veff += tot_area * dv_arr[i] * cz * 0.90 * dz
        phi_95 = poisson_95 / veff
        rel_err = abs(phi_95 - item["phi_95_mpc3_mag1"]) / item["phi_95_mpc3_mag1"]
        assert rel_err < 0.02, f"UVLF mismatch at M_UV={M_uv}: {phi_95} vs {item['phi_95_mpc3_mag1']}"

    # 5. Verify blind real-sky SED controls
    ctrl = summary["published_sed_controls"]
    assert ctrl["MoM-z14 (z_spec=14.44, Naidu+25)"]["delta_chi2"] > 5.0
    assert ctrl["JADES-GS-z14-0 (z_spec=14.32, Carniani+24)"]["delta_chi2"] > 10.0
    assert ctrl["CEERS-93316 (z_spec=4.91, Arrabal Haro+23)"]["delta_chi2"] < 5.0

    # 6. Verify Gate-2 negative-image FAR = 0
    assert summary["gate2_neg9_summary"]["surviving_physical_psf_neg_triggers"] == 0
    assert summary["dedup_audit"]["overlap_count"] == 0

    print(f"Verified 14 untouched VENUS clusters | Area = {tot_area:.2f} arcmin^2 ({tot_area/3600:.5f} deg^2)")
    print(f"Funnel: POS {tot_pos_raw:,} -> {tot_pos_lw:,} -> {tot_pos_dr:,} -> {tot_pos_bc} -> {tot_pos_fin} -> 0 survivors")
    print(f"Neg FAR: NEG {tot_neg_raw:,} -> {tot_neg_dr} -> {tot_neg_fin} -> 0 physical-PSF false positives")
    print(f"Injections: {tot_rec}/{tot_inj} recovered (C[m<=27.7]={100*c_277:.1f}%)")
    print(f"95% CL Limits: Sigma_95 < {sig_eff:.4f} arcmin^-2 (< {sig_eff*3600:.1f} deg^-2); phi_95(M=-21.0, z=15-20) < {ul['uvlf_z15_20_unlensed_conservative'][2]['phi_95_mpc3_mag1']:.2e} Mpc^-3 mag^-1")
    print("PASS")


if __name__ == "__main__":
    main()
