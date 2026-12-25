---
id: fermi-chime-pbh-white-hole-bounce-bounds
name: "Pre-Registered Multi-Messenger Search for Primordial Black Hole to White-Hole Quantum Bounces (Fermi-GBM, Fermi-LAT, and CHIME/FRB Catalog 2)"
short_description: "Fermi-GBM/LAT & CHIME Cat 2 PBH→white-hole bounds: τ > 1.77×10^25 yr, BRV mirage debunk, f_{γ/FRB} < 0.099%"
claim: "In a pre-registered, SHA-256-frozen multi-messenger search for Barrau-Rovelli-Vidotto (BRV) primordial black hole to white-hole quantum bounces across 18.42 yr of Fermi-GBM (750 short GRBs vs. 3,692 long GRBs), 13.77-18.19 yr of Fermi-LAT (2FLGC/LLE/2FAV), and CHIME/FRB Catalog 2 (3,558 unique non-repeaters vs. 83 repeaters), we find zero evidence of Milky Way dark-matter halo clustering, Andromeda (M31) clustering, BRV spectral flattening, or prompt radio-gamma coincidences. On Fermi-GBM, localization-convolved NFW halo fractions are bounded to <3.80% / 7.44% / 14.60% at 10 / 30 / 100 kpc (empirical long-GRB exposure; conservative orbital exposure 4.16% / 8.37% / 16.62%, 500-trial injection |bias| <= 0.60% at 10-30 kpc), excluding quantum tunnelling faster than Hawking evaporation up to M_PBH ≈ 1.37×10^19 g (τ_tunnel > 1.77×10^25 yr at 10^18 g and 8.50×10^24 yr at 10^19 g for 30 us-2 s bursts, f_DM = 1, ε_γ = 1), while Fermi-LAT extends GeV bounds down to 10^15 g (τ > 7.63×10^21 yr). On CHIME/FRB Catalog 2, non-repeater peak-frequency slopes match the repeater negative control (Δβ = -0.025 ± 0.066, -0.38σ) and a 50,000-burst bandpass plus ν^-4 scattering forward simulation proves apparent single-octave flattening is a selection mirage; declination-conditioned halo tests yield MW NFW <4.53% / 5.45% / 9.17% and M31 <0.85% (90% CL), and 0 GRB coincidences across N_eff = 2,315 GBM-visible (1,051 LAT-visible) non-repeaters bound f_{γ/FRB} < 0.099% (90% CL; E_γ/E_radio < 7.81×10^9)."
claim_type: archival survey
kind: multi-messenger-pbh-white-hole-bounds
uat:
  - "Primordial black holes"
  - "Gamma-ray bursts"
  - "Radio transient sources"
  - "Milky Way dark matter halo"
  - "Andromeda Galaxy"
  - "Hawking radiation"
moving: false
discoverer: "Brian Jordan (@bcjordan)"
discovered_date: "2026-12-22"
viewer: figure
images:
  figure: findings/assets/fermi-chime-pbh-white-hole-bounce-bounds/fig2_pbh_tunnelling_lifetime_bounds.webp
  figure_caption: "90% CL minimum PBH-to-white-hole quantum-tunnelling lifetimes across Fermi-GBM (10^16-10^21 g) and Fermi-LAT (>100 MeV down to 10^15 g) versus Hawking evaporation and halo/threshold systematics."
  crosshair: false
  scale_label: "Pre-registered Fermi-GBM, Fermi-LAT, and CHIME/FRB Catalog 2 PBH-to-white-hole bounce bounds"
  cutout_label: "PBH lifetime exclusions, GBM exposure & injection calibration, LAT/CHIME halo nulls, and CHIME BRV selection-mirage & coincidence bounds"
  cutouts:
    - src: findings/assets/fermi-chime-pbh-white-hole-bounce-bounds/fig2_pbh_tunnelling_lifetime_bounds.webp
      label: "Fig 2: Multi-messenger 90% CL PBH quantum-tunnelling lifetime bounds (Fermi-GBM & Fermi-LAT) vs. efficiency, halo profile, and agnostic systematics"
    - src: findings/assets/fermi-chime-pbh-white-hole-bounce-bounds/fig1_gbm_halo_exposure_and_anisotropy.webp
      label: "Fig 1: Fermi-GBM sin(dec) exposure validation (+Z boresight audit), short-GRB cos(theta_GC) clustering test, and 500-trial injection-recovery calibration"
    - src: findings/assets/fermi-chime-pbh-white-hole-bounce-bounds/fig3_fermi_lat_and_chime_halo_sky.webp
      label: "Fig 3: Fermi-LAT GeV short-burst & 2FAV sky map, CHIME/FRB Cat 2 M31 aperture null (f_M31 < 0.85%), and multi-messenger 90% CL halo limits"
    - src: findings/assets/fermi-chime-pbh-white-hole-bounce-bounds/fig4_chime_brv_flattening_and_gbm_coincidence.webp
      label: "Fig 4: CHIME Cat 2 BRV peak-frequency slope vs. repeaters & 50,000-burst bandpass+scattering mirage simulation, and CHIME x Fermi-GBM E_gamma/E_radio exclusion"
coords: null
identifiers:
  - "Fermi-GBM Burst Catalog (fermigbrst, 18.42 yr)"
  - "Fermi-LAT 2FLGC, LLE, and 2FAV Catalogs"
  - "CHIME/FRB Catalog 2 Non-Repeaters (N=3,558)"
summary_rows:
  - label: pre-registration
    value: "SHA-256 4b1cd330…"
    dim: "Frozen 2026-12-22T21:57:44Z (seed 20261222) prior to unblinding any sky, spectral, or coincidence test"
  - label: Fermi-GBM halo (90% CL)
    value: "NFW < 3.80% / 7.44% / 14.60%"
    dim: "750 short GRBs (10/30/100 kpc, E_emp); E_phys 4.16%/8.37%/16.62%; 500-trial |bias| <= 0.60% (10-30 kpc)"
  - label: PBH lifetime (90% CL)
    value: "τ > 1.77×10^25 yr (10^18 g)"
    dim: "8.50×10^24 yr at 10^19 g (beats Hawking to M ≈ 1.37×10^19 g, 30 us-2 s); LAT > 7.63×10^21 yr at 10^15 g"
  - label: CHIME BRV mirage
    value: "Δβ = -0.025 ± 0.066 (-0.38σ)"
    dim: "Non-repeaters (N=2,396) match repeaters (N=505); 50k-burst bandpass+ν^-4 scattering sim reproduces flattening"
  - label: CHIME MW & M31
    value: "MW < 5.45% · M31 < 0.85%"
    dim: "3,258 clean non-repeaters (exact dec-conditioned); M31 10° aperture 44 obs vs. 52.0 exp (p = 0.883)"
  - label: CHIME × Fermi (90% CL)
    value: "0 GRBs · f_{γ/FRB} < 0.099%"
    dim: "N_eff = 2,315 GBM / 1,051 LAT across ±1, ±10, ±100 s; E_γ/E_radio < 7.81×10^9 (median 3.20 Jy ms)"
reproduce:
  command: "python3 findings/code/fermi-chime-pbh-white-hole-bounce-bounds/reproduce.py"
  files:
    - path: findings/code/fermi-chime-pbh-white-hole-bounce-bounds/reproduce.py
      label: End-to-end verification of all halo bounds, lifetime equations, BRV slopes, forward sim, and coincidence limits
    - path: findings/code/fermi-chime-pbh-white-hole-bounce-bounds/summary_results.json
      label: Consolidated pre-registered protocol metadata, archive SHA-256 checksums, and GBM/LAT/CHIME summary statistics
    - path: findings/code/fermi-chime-pbh-white-hole-bounce-bounds/gbm_halo_fits.csv
      label: Fermi-GBM 2D localization-convolved NFW/Einasto/cored halo likelihood fits across exposures and subsamples
    - path: findings/code/fermi-chime-pbh-white-hole-bounce-bounds/gbm_injection_recovery.csv
      label: 500-trial Fermi-GBM synthetic halo injection-recovery bias and 90%/95% CL coverage calibration table
    - path: findings/code/fermi-chime-pbh-white-hole-bounce-bounds/gbm_lifetime_bounds.csv
      label: 26-mass Fermi-GBM 90% CL PBH-to-white-hole quantum-tunnelling lifetime grid across ε_γ, thresholds, and halo profiles
    - path: findings/code/fermi-chime-pbh-white-hole-bounce-bounds/lat_halo_fits.csv
      label: Fermi-LAT 2FLGC, LLE, and 2FAV Galactic-Centre halo anisotropy fits and isotropic control checks
    - path: findings/code/fermi-chime-pbh-white-hole-bounce-bounds/lat_injection_recovery.csv
      label: 500-trial Fermi-LAT short-GRB synthetic injection-recovery calibration table
    - path: findings/code/fermi-chime-pbh-white-hole-bounce-bounds/lat_lifetime_bounds.csv
      label: Fermi-LAT >100 MeV PBH-to-white-hole lifetime exclusion grid from 10^15 g to 10^21 g
    - path: findings/code/fermi-chime-pbh-white-hole-bounce-bounds/chime_brv_slopes.csv
      label: CHIME/FRB Catalog 2 non-repeater vs. repeater peak-frequency redshift slopes across four nested spectral tiers
    - path: findings/code/fermi-chime-pbh-white-hole-bounce-bounds/chime_brv_forward_sim.csv
      label: 50,000-burst CHIME 400-800 MHz bandpass and ν^-4 multipath scattering forward-simulation results
    - path: findings/code/fermi-chime-pbh-white-hole-bounce-bounds/chime_halo_fits.csv
      label: Exact declination-conditioned CHIME/FRB Catalog 2 Milky Way NFW and Einasto halo anisotropy fits
    - path: findings/code/fermi-chime-pbh-white-hole-bounce-bounds/chime_gbm_coincidences_100s.csv
      label: Complete table of all 18 CHIME/FRB Catalog 2 x Fermi-GBM all-trigger temporal pairs within ±100 s
  repo: null
  data_inputs: "Public NASA HEASARC archival catalogs (fermigbrst, fermigtrig, fermilgrb, fermille, fermi2favs), McGill Magnetar Catalog, and public CHIME/FRB Catalog 2 CSV (2025-12-31 release)."
credit:
  observed_by: "NASA Fermi-GBM Collaboration; NASA Fermi-LAT Collaboration; CHIME/FRB Collaboration; McGill Magnetar Group"
  measured_by: "Brian Jordan (@bcjordan)"
  found_by: "Brian Jordan (@bcjordan)"
data:
  survey: "Fermi-GBM; Fermi-LAT (2FLGC, LLE, 2FAV); CHIME/FRB Catalog 2"
  release: "NASA HEASARC live archives through MJD 61390.32 (2026); CHIME/FRB Catalog 2 (2025-12-31 release)"
  usage_rules: "All underlying Fermi and CHIME catalogs are publicly released archival datasets; only compact derived tables, verification code, and summary figures are packaged here."
known_check:
  date: "2026-12-22"
  sources:
    - "Barrau, Rovelli & Vidotto (2014, arXiv:1409.4031; 2015, arXiv:1507.05424; 2016, arXiv:1606.06631)"
    - "NASA HEASARC Fermi-GBM, Fermi-LAT 2FLGC/LLE/2FAV, and CHIME/FRB Catalog 2 archival releases"
    - "Prior FRB-gamma coincidence bounds (Cunningham et al. 2019; Martone et al. 2019; Guidorzi et al. 2020)"
    - "Skydex existing finding catalog (checked for Fermi-GBM/LAT halo and CHIME BRV/GBM overlap)"
  result: "No prior overlapping Skydex finding; extends prior Fermi-GBM/CHIME Cat 1 coincidence limits by ~7x in sample size, sets localization-convolved PBH-to-white-hole lifetime bounds across 10^15-10^21 g, and quantitatively resolves single-octave CHIME BRV flattening as a bandpass-plus-scattering selection mirage."
reported_to: "not yet"
---

## Plain-language summary
Loop quantum gravity models suggest primordial black holes (PBHs) might quantum-tunnel into exploding white holes ("Planck stars"), emitting brief gamma-ray or radio flashes that should cluster toward the Milky Way dark-matter halo or exhibit a flattened frequency–redshift curve. Across 18.4 yr of Fermi-GBM short gamma-ray bursts, 18.2 yr of Fermi-LAT GeV transients, and 3,558 non-repeating fast radio bursts in CHIME/FRB Catalog 2, our pre-registered archival search finds zero clustering toward the Galactic Centre or Andromeda (M31), zero radio–gamma-ray coincidences, and proves that apparent frequency flattening in CHIME data is a bandpass-and-scattering selection mirage.

## Introduction
Barrau, Rovelli, and Vidotto (BRV; `arXiv:1409.4031`, `1507.05424`, `1606.06631`) proposed that black-hole collapse bounces into a short-lived white hole, emitting high-energy gamma rays and a low-energy radio component whose observed wavelength flattens with redshift relative to standard `(1+z)` dilution. In the open asteroid-mass dark-matter window (`10^17–10^21 g`, where `f_DM = 1` remains allowed), fast Milky Way halo bounces would create a Galactic-Centre anisotropy in short gamma-ray bursts or FRBs, cluster toward M31, or produce coincident radio–gamma triggers. Prior FRB–gamma limits relied on much smaller pre-Catalog-2 samples (Cunningham et al. 2019; Martone et al. 2019; Guidorzi et al. 2020).

## Methods
All cuts, halo profiles, exposure models, controls, and seeds (`global_seed = 20261222`) were frozen before unblinding under pre-registered SHA-256 manifest `4b1cd330b77f24c7d8107e9865deb305ac69cc96dfd881e34d436de2f1bc7cd5` (`2026-12-22T21:57:44Z`). We analyze HEASARC `fermigbrst` (`4,443` GRBs, `18.424 yr`, MJD `54661.09–61390.32`: `750` short `T90 <= 2 s` vs. `3,692` long controls; `100%` GRB purity verified via `13,151` `fermigtrig` triggers), McGill Magnetar Catalog vetoes (`7` short GRBs within `3°`; Olausen & Kaspi 2014), Fermi-LAT `2FLGC` (`13.770 yr`, `21` short / `210` long), `LLE` (`18.185 yr`, `+3` unique short), `2FAV` (`47` unassociated single-flare `|b| >= 10°` vs. `385` blazars), and CHIME/FRB Catalog 2 (`3,558` unique non-repeaters, `3,258` clean, vs. `83` repeaters / `81` clean).

For halo anisotropy we integrate volume-weighted dark-matter columns `M(n; R_max)` for NFW (`r_s = 20 kpc`), Einasto (`alpha_E = 0.17`), and Cored NFW (`r_c = 5 kpc`) profiles (`R_sun = 8.178 kpc`, `rho_sun = 0.40 GeV cm^-3`), convolved event-by-event with von Mises–Fisher localization kernels (including GBM's `3.7°` systematic floor). On Fermi-GBM we cross-check orbital Earth-occultation plus `14.5%` SAA (`E_phys`), a 4th-order Legendre `sin(dec)` fit to `3,692` long GRBs (`E_emp`), and constant-declination conditioning `P(RA_i | dec_i, f_halo)`. On CHIME/FRB Catalog 2 we fit `β = d ln(nu_peak)/d ln(1+z)` via Macquart et al. (2020) across tiers `T1–T4`, run declination-conditioned MW/M31 likelihoods, and cross-match `3,558` non-repeaters (`mjd_inf` verified `<= 0.086 s`) against Fermi-GBM/LAT in `±1, ±10, ±100 s` windows (`1,000` shift trials).

## Results
**Fermi-GBM halo & lifetime bounds.** Comparing `E_phys` against the `3,692` long GRBs caught a `6–10%` polar-versus-equatorial residual (`chi2/9 = 18.31`, `p = 0.0317`) caused by GBM's NaI detectors preferentially viewing the rocked spacecraft `+Z` hemisphere (`median 68.2°` boresight angle). Split-half `E_emp` (`N = 1,846`, `TS <= 2.78`) and constant-declination conditioning (`N = 3,692`, `TS <= 2.59`) confirm the long-GRB control is null. On the `750` short GRBs, the exposure-corrected dipole is `-0.0063 ± 0.0217` (`p = 0.614`), quadrupole `+0.0180 ± 0.0167` (`p = 0.138`), and all 2D fits are null (`TS <= 0.79`). Five-hundred-trial injection recovery (`f_true` in `{0, 5, 10, 20%}`) verifies `|bias| <= 0.60%` at `10–30 kpc` (`<= 1.11%` across all 16 grid points) and `87.2–100%` 90% CL coverage.

| Messenger & Sample | N | Model / Exposure | Max TS | 90% CL f_halo (10 / 30 / 100 kpc) | Key 90% CL Bound |
|---|---:|---|---:|---|---|
| Fermi-GBM short GRBs | 750 | NFW (`E_emp`) | 0.233 | `3.80% / 7.44% / 14.60%` | Einasto `6.23% / 9.94% / 17.62%` |
| Fermi-GBM short GRBs | 750 | NFW (`E_phys`) | 0.471 | `4.16% / 8.37% / 16.62%` | `τ > 1.77×10^25 yr` (`10^18 g`), `8.50×10^24 yr` (`10^19 g`) |
| Fermi-GBM mag.-vetoed | 743 | NFW (`E_emp`) | 0.147 | `3.63% / 7.12% / 14.10%` | `T90 <= 0.5 s` (`N=321`): `7.61% / 13.38% / 24.26%` |
| Fermi-LAT `2FLGC` / `+LLE` | 21 / 24 | NFW (LAT rock) | 0.000 | `25.3% / 46.4% / 75.4%` (`20.9% / 36.8% / 65.1%`) | `τ > 7.63×10^21 yr` (`10^15 g`), `2.52×10^24 yr` (`10^19 g`) |
| Fermi-LAT `2FAV` 1-flare | 47 | NFW (`\|b\|>=10°`) | 0.259 | `43.3% / 57.3% / 80.8%` | Long-GRB (`210`) & blazar (`385`) controls `TS = 0.000` |
| CHIME Cat 2 MW / M31 | 3,258 | NFW (Const-dec) | 0.000 | `4.53% / 5.45% / 9.17%` | **M31 `< 0.85%`** (`44` obs vs. `52.0` exp in `10°`, `p = 0.883`) |

From the conservative `E_phys` GBM likelihood (`f_DM = 1`, `ε_γ = 1`, `S_thr = 10^-7 erg cm^-2`, `30 µs – 2 s` bursts), we obtain **`τ_tunnel > 9.93×10^23 yr` (`10^17 g`)**, **`1.77×10^25 yr` (`10^18 g`)**, **`8.50×10^24 yr` (`10^19 g`)**, and **`1.36×10^24 yr` (`10^20 g`)**, ruling out tunnelling faster than Hawking evaporation up to **`M_PBH ≈ 1.37×10^19 g`** (`5.33×10^24 yr` at `10^18 g` for a `5 kpc` cored halo; `2.02×10^23 yr` for the `3,761`-trigger classification-agnostic bound). Fermi-LAT (`> 100 MeV`, `S_thr = 10^-6 erg cm^-2`) extends GeV exclusion down to `10^15 g` (`> 7.63×10^21 yr`).

**CHIME/FRB Catalog 2 BRV mirage debunk & Fermi coincidence.** Non-repeater peak-frequency slopes (`β_NR = +0.046` to `+0.121`) match repeaters across all four tiers (`T2` interior `405–795 MHz`, `N = 2,396` vs. `505` repeater bursts / `73` sources: `β_NR = +0.090 ± 0.013` vs. `β_RP = +0.115 ± 0.064`, **`Δβ = -0.025 ± 0.066`, `-0.38σ`**; all tiers `-0.38σ` to `+0.48σ`). A `50,000`-burst forward simulator of CHIME's `400–800 MHz` bandpass plus empirically fitted `τ ∝ ν^-4` scattering (`log10(tau_600/s) = -3.371 + 0.532 log10(DM_ex)`) flattens a pure `(1+z)^-1` population (`β_true = -1.00`) to `β_T2 = -0.058` and `β_T3 = +0.034`, proving single-octave flattening is a selection mirage. Across `3,558` non-repeaters (`N_eff = 2,314.8` GBM-visible, `1,051.0` LAT-visible), we find **`0` spatial-`3σ` GRB coincidences** in `±1, ±10, ±100 s` (sole all-trigger `±100 s` pair is terrestrial flash `TGF200122398`, matching `2.11` background), setting **`f_{γ/FRB} < 0.099%`** (90% CL; `< 0.129%` at 95% CL) and **`E_γ/E_radio < 7.81×10^9`** at the `3.20 Jy ms` median fluence (`< 1.95×10^9` top 10% `> 12.8 Jy ms`; `< 5.0×10^8`, `f_90 < 9.68%` above `50 Jy ms`).

## Discussion
Lifetime bounds scale linearly with `f_DM` and `rho_sun` (`0.75×` at `0.30 GeV cm^-3`) and govern bursts within GBM's `30 µs – 2 s` trigger window; sub-microsecond flashes or stable Planck-mass remnants escape standard triggers. Testing intrinsic BRV radio evolution requires multi-octave spectroscopy with host redshifts rather than single-octave `400–800 MHz` peaks. Together, these pre-registered Fermi and CHIME/FRB Catalog 2 archives exclude fast white-hole tunnelling across a wide asteroid-mass PBH range and tighten prompt FRB–GRB counterpart fractions roughly sevenfold over Catalog 1.
