#!/usr/bin/env python3
"""Offline stdlib verification for the SDSS DR20 & VLASS 4.1 / ASKAP RACS survey.

Verifies exact row counts, tier/observatory/class tallies, control and kill ledgers,
Keplerian binary mass functions for solved SDSS DR20 orbits, and flat-LambdaCDM
3 GHz spectral luminosities for the flagship VLASS Epoch 4.1 extragalactic transients.
"""
from __future__ import annotations

import csv
import json
import math
from collections import Counter
from pathlib import Path

HERE = Path(__file__).resolve().parent
G_MSUN_CGS = 1.3271244e26  # GM_sun [cm^3 s^-2]
MPC_CM = 3.0856775814913673e24
C_KMS = 299792.458


def kepler_mass_function_msun(period_days: float, k1_kms: float) -> float:
    """Circular-orbit binary mass function f(M) = P * K1^3 / (2 * pi * G) [M_sun]."""
    p_sec = period_days * 86400.0
    k_cms = k1_kms * 1e5
    return (p_sec * (k_cms ** 3)) / (2.0 * math.pi * G_MSUN_CGS)


def lum_dist_mpc(z: float, h0: float = 70.0, om: float = 0.3, ol: float = 0.7) -> float:
    """Flat-LambdaCDM luminosity distance via composite Simpson integration."""
    n = 2000
    dz = z / n
    total = 0.0
    for i in range(n + 1):
        zi = i * dz
        ez = math.sqrt(om * ((1.0 + zi) ** 3) + ol)
        w = 1.0 if i in (0, n) else (4.0 if i % 2 == 1 else 2.0)
        total += w / ez
    dc_mpc = (C_KMS / h0) * (dz / 3.0) * total
    return (1.0 + z) * dc_mpc


def spectral_luminosity_cgs(flux_mJy: float, dl_mpc: float, z: float = 0.0) -> float:
    """Isotropic spectral luminosity L_nu = 4 * pi * d_L^2 * S_nu / (1 + z) [erg/s/Hz]."""
    s_cgs = flux_mJy * 1e-26  # 1 mJy = 1e-26 erg s^-1 cm^-2 Hz^-1
    dl_cm = dl_mpc * MPC_CM
    return 4.0 * math.pi * (dl_cm ** 2) * s_cgs / (1.0 + z)


def main() -> None:
    summary = json.loads((HERE / "summary.json").read_text(encoding="utf-8"))
    with (HERE / "sdss20_compact_binaries.csv").open(newline="", encoding="utf-8") as f:
        sdss_rows = list(csv.DictReader(f))
    with (HERE / "vlass4_racs_radio_transients.csv").open(newline="", encoding="utf-8") as f:
        radio_rows = list(csv.DictReader(f))

    # 1. Verify SDSS DR20 catalog counts
    s_meta = summary["sdss_dr20"]
    assert len(sdss_rows) == s_meta["catalog_rows_total"] == 105
    sdss_tiers = Counter(r["tier"] for r in sdss_rows)
    assert dict(sdss_tiers) == s_meta["tier_counts"], (dict(sdss_tiers), s_meta["tier_counts"])
    assert sdss_tiers["TIER1_UNPUBLISHED"] == 9
    assert sdss_tiers["TIER2_CANDIDATE"] == 2
    assert sdss_tiers["POSITIVE_CONTROL"] == 10
    assert sdss_tiers["KILLED_MAGNETIC_WD"] == 1
    assert sdss_tiers["KILLED_SKY_DRIFT"] + sdss_tiers["KILLED_ARTIFACT"] == 5

    surviving = [r for r in sdss_rows if not r["tier"].startswith("KILLED")]
    assert len(surviving) == s_meta["surviving_non_killed"] == 99
    assert dict(Counter(r["obs"] for r in surviving)) == s_meta["surviving_by_obs"]
    assert dict(Counter(r["class_hr"] for r in surviving)) == s_meta["surviving_by_class"]
    plx_ok = sum(1 for r in surviving if r["plx_snr"] and float(r["plx_snr"]) >= 3.5)
    assert plx_ok == s_meta["surviving_plx_snr_ge_3p5"] == 91
    t1_obs = Counter(r["obs"] for r in sdss_rows if r["tier"] == "TIER1_UNPUBLISHED")
    assert dict(t1_obs) == {"LCO": 6, "APO": 3}

    # Verify null-control calibration
    assert s_meta["null_controls"]["n_quiet_afg_stars"] == 109
    assert s_meta["null_controls"]["n_false_positives"] == 0

    # Verify Keplerian mass functions for solved Tier-1 SDSS DR20 orbits
    by_j = {r["jname"]: r for r in sdss_rows}
    print("SDSS DR20 Tier-1 Orbit Mass Functions:")
    for jn in (
        "J060725.3-502400",
        "J091432.0+045241",
        "J012750.3-552403",
        "J081319.8-665203",
        "J082910.8-650620",
        "J183249.0+630911",
    ):
        row = by_j[jn]
        p_d = float(row["rv_orbit_period_min"]) / 1440.0
        k1 = float(row["rv_orbit_k1_kms"])
        fm = kepler_mass_function_msun(p_d, k1)
        assert fm > 0.0
        print(f"  {jn} ({row['obs']} {row['class_hr']}): P={p_d*24:.2f} hr, K1={k1:.1f} km/s -> f(M)={fm:.4f} M_sun")

    # Verify reclassified magnetic WD
    mag = by_j["J055635.5-561006"]
    assert mag["tier"] == "KILLED_MAGNETIC_WD"
    assert abs(1000.0 / float(mag["plx_mas"]) - 76.3) < 0.5

    # 2. Verify VLASS 4.1 & ASKAP RACS radio catalog counts and injection recovery
    r_meta = summary["vlass41_racs"]
    assert r_meta["vlass_ep41_wave1_tiles_ok"] + r_meta["vlass_ep41_wave2_tiles_ok"] == r_meta["vlass_ep41_tiles_swept"] == 2320
    inj = r_meta["injection_recovery"]
    assert sum(v[0] for v in inj["by_flux_mJy"].values()) == inj["total_recovered"] == 99
    assert sum(v[1] for v in inj["by_flux_mJy"].values()) == inj["total_injected"] == 99

    assert len(radio_rows) == r_meta["vetted_catalog_rows"] == 13
    radio_tiers = Counter(r["tier"] for r in radio_rows)
    assert dict(radio_tiers) == r_meta["tier_counts"], (dict(radio_tiers), r_meta["tier_counts"])
    assert radio_tiers["TIER1_EXTRAGAL_TRANSIENT"] == 2
    assert radio_tiers["PLANET_POSITIVE_CONTROL"] == 2
    assert radio_tiers["KILLED_ARTIFACT"] == 1

    # Verify 3 GHz spectral luminosities for V04 and V07
    by_tag = {r["tag"]: r for r in radio_rows}
    v04 = by_tag["V04_VLASS41_NEW_RISER"]
    f_v04 = float(v04["vlass_ep4_mJy"])
    dl_v04_ls = lum_dist_mpc(0.053)
    lnu_v04_ls = spectral_luminosity_cgs(f_v04, dl_v04_ls, 0.053)
    lnu_v04_glade = spectral_luminosity_cgs(f_v04, 138.396314, 0.0315)
    assert 1.6e29 <= lnu_v04_ls <= 2.0e29
    assert 6.0e28 <= lnu_v04_glade <= 7.0e28

    v07 = by_tag["V07_VLASS41_NEW_RISER"]
    f_v07 = float(v07["vlass_ep4_mJy"])
    lnu_v07_sdss = spectral_luminosity_cgs(f_v07, lum_dist_mpc(0.1258), 0.1258)
    lnu_v07_ls = spectral_luminosity_cgs(f_v07, lum_dist_mpc(0.137), 0.137)
    assert 7.0e29 <= lnu_v07_sdss <= 8.0e29
    assert 8.4e29 <= lnu_v07_ls <= 9.5e29

    print("VLASS Epoch 4.1 Extragalactic Spectral Luminosities (3 GHz):")
    print(f"  V04 AT 2023cmt (2.86 mJy): L_nu = {lnu_v04_glade:.2e} (GLADE+ 138 Mpc) to {lnu_v04_ls:.2e} erg/s/Hz (LS z=0.053)")
    print(f"  V07 Orphan Dwarf (1.99 mJy): L_nu = {lnu_v07_sdss:.2e} (SDSS z=0.1258) to {lnu_v07_ls:.2e} erg/s/Hz (LS z=0.137)")
    print("ALL CHECKS PASSED.")


if __name__ == "__main__":
    main()
