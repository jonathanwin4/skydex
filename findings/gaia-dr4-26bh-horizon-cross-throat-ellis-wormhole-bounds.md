---
id: gaia-dr4-26bh-horizon-cross-throat-ellis-wormhole-bounds
name: "Multi-Probe Horizon-Absence, Cross-Throat Orbital, and Galactic-to-Cosmological Ellis Wormhole Census from Gaia DR4, OGLE-IV, and Euclid DR1"
short_description: "26 Gaia DR4 BH cross-throat & X-ray horizon bounds, OGLE/Gaia Ellis microlensing, and 15,071 Euclid DR1 lens limits"
subtitle: "26/26 Gaia DR4 BHs · |da_ext/a_Kep| < 1.38e-7 · eta_surf <= 1.65e-6 · f_Ellis < 0.49% · nominal Euclid n_WH(10–1000 h^-1 pc)"
claim: "A four-probe, control-calibrated archival census across Gaia DR4, 14 seasons of OGLE-IV EWS, and Euclid DR1 ECLIPSE yields null limits on horizonless thermal surfaces, traversable cross-throat orbital perturbations, and Galactic-to-cosmological Ellis (1/r^2) wormholes: (1) 66-month Gaia DR4 epoch astrometry (26/26) and RVS velocities (8/26) across all 26 dormant black holes (Gaia-BH1 through Gaia-BH26) establish the first valid stellar-mass Dai-Stojkovic cross-throat bounds (superseding debunked HR 6819), with population 95% CL limits |da_r/a_Kep| < 1.09e-4 and |da_ext/a_Kep| < 1.38e-7 (Gaia-BH4 < 2.59e-7; secular Delta-chi^2 KS p = 0.116 vs 45 epoch binary controls, with one-sided Mann-Whitney p = 0.045 and 2/26 BHs above the control 99th percentile); (2) a multi-mission X-ray stack across 25 undetected BHs versus 260 matched binaries (8/10 tight controls detected at log10(Lx/Lbol) = -3.10 vs 0/250 wide) constrains hard-surface efficiency to eta_surf <= 1.65e-6 (95% CL; Gaia-BH15 <= 1.74e-6) while flagging a serendipitous 0.35-arcsec hard/absorbed Swift source (2SXPS J195054.5+354149, HR1 = +0.735, P_chance ~ 0.12%) at Gaia-BH10; (3) blinded withheld-wing microlensing across 22,218 OGLE-IV alerts (2,918 clean-baseline / 1,423 dual-wing) and 1,359 Gaia DR4 VariMicrolensing events eliminates 16/16 initial stiff-baseline Ellis triggers via same-season baseline offsets (-0.51% to -2.99%, noting wing-dip counts of 170 real vs 54 inverted / 44 shifted controls), yielding calibrated 90% CL fractions f_Ellis < 0.490% (33.0% end-to-end efficiency) and repulsive negative-mass f_rep < 0.0804% (98.2% efficiency); and (4) auditing all 15,071 Euclid DR1 Grade A+B lenses (101/103 missing-profile deflectors recovered in Euclid MER; 0/15,071 galaxy-less) and 4.58M Gaia DR4 grav_lens sources sets corrected Takahashi & Asada (2013) nominal cosmological Ellis density limits (for an assumed effective source number N_eff = 5e6, 1.0-4.7 arcsec) of n_WH,95 < 2.33e-6, 4.27e-7, and 2.99e-5 h^3 Mpc^-3 at throat radii a = 10, 100, and 1,000 h^-1 pc (reaching 3.24e-7 h^3 Mpc^-3 at a = 56 h^-1 pc)."
claim_type: archival survey
status: verified
kind: archival-survey
uat:
  - Wormholes
  - Stellar mass black holes
  - Gravitational microlensing
  - Strong gravitational lensing
  - General relativity
  - Astrometric binary stars
  - X-ray astronomy
moving: false
discoverer: "Brian Jordan (@bcjordan)"
discovered_date: "2026-12-22"
viewer: figure
images:
  figure: findings/assets/gaia-dr4-26bh-horizon-cross-throat-ellis-wormhole-bounds/fig1_horizon_xray_surface_stack.webp
  figure_caption: "Horizon-absence X-ray surface-emission stack across all 26 Gaia DR4 dormant black holes (stacked 95% CL eta_surf <= 1.65e-6 across 6.9 dex in BHL power) and coronal-activity calibration against 260 matched ordinary binaries (8/10 tight P < 10 d controls detected at log10(Lx/Lbol) = -3.10; 0/250 wide), highlighting the serendipitous 0.35-arcsec hard-spectrum Swift 2SXPS source at Gaia-BH10."
  crosshair: false
  cutout_label: "Multi-probe horizon-absence, Dai-Stojkovic orbit, and Galactic/cosmological Ellis wormhole census"
  scale_label: "26 Gaia DR4 BHs · 22,218 OGLE-IV alerts · 15,071 Euclid DR1 lenses"
  cutouts:
    - src: findings/assets/gaia-dr4-26bh-horizon-cross-throat-ellis-wormhole-bounds/fig1_horizon_xray_surface_stack.webp
      label: "26 Gaia DR4 BHs X-ray horizon-absence stack and 260-control coronal saturation calibration"
    - src: findings/assets/gaia-dr4-26bh-horizon-cross-throat-ellis-wormhole-bounds/fig2_dai_stojkovic_26bh_orbits.webp
      label: "First valid stellar-mass Dai-Stojkovic cross-throat bounds across 26 Gaia DR4 BHs vs controls and real-cadence injections"
    - src: findings/assets/gaia-dr4-26bh-horizon-cross-throat-ellis-wormhole-bounds/fig3_ogle_ellis_repulsive_microlensing.webp
      label: "Blinded withheld-wing OGLE-IV Ellis (1/r^2) and repulsive microlensing test and forensic veto of all 16/16 triggers"
    - src: findings/assets/gaia-dr4-26bh-horizon-cross-throat-ellis-wormhole-bounds/fig4_cosmo_ellis_density_euclid_gaia.webp
      label: "Corrected Takahashi & Asada (2013) nominal cosmological Ellis wormhole density bounds from 15,071 Euclid DR1 lenses and 4.58M Gaia DR4 grav_lens sources"
coords: null
summary_rows:
  - label: Cross-throat orbits
    value: "|da_r/a_Kep| < 1.09e-4 · |da_ext| < 1.38e-7"
    dim: "All 26 Gaia DR4 BHs (66-mo AL + RVS); Gaia-BH4 < 2.59e-7; KS p=0.116 (MW p=0.045, 2/26 > p99); supersedes HR 6819"
  - label: Horizon X-ray stack
    value: "eta_surf <= 1.65e-6 (95% CL, 6.9 dex)"
    dim: "Gaia-BH15 <= 1.74e-6; 8/10 tight controls saturated at log(Lx/Lbol)=-3.10; 0.35\" hard 2SXPS source at Gaia-BH10"
  - label: Galactic microlensing
    value: "f_Ellis < 0.490% · f_rep < 0.0804% (90% CL)"
    dim: "22,218 OGLE-IV alerts (1,423 dual-wing) + 1,359 Gaia DR4; 16/16 stiff triggers killed by seasonal offsets (wing null 170 vs 54/44)"
  - label: Cosmological lenses
    value: "n_WH,95 < 2.33e-6 / 4.27e-7 / 2.99e-5 h^3 Mpc^-3"
    dim: "Nominal Euclid DR1 (a=10, 100, 1000 h^-1 pc; assumed N_eff=5e6, 1.0-4.7\"); 0/15,071 dark (101/103 MER); corrected D_LS/(D_L^2 D_S)"
credit:
  observed_by: "ESA Gaia (DR4); ESA Euclid (DR1 ECLIPSE/MER); OGLE-IV Early Warning System; NASA HEASARC (eRASS1, 4XMM-DR14, Swift 2SXPS, ROSAT 2RXS, Chandra); Legacy Surveys DR8/9/10; AllWISE; 2MASS; GALEX"
  catalogs: "El-Badry / Gaia Collaboration DR4 bh_two_body_orbit (arXiv:2612.04279); Gaia DR4 VariMicrolensing (arXiv:2612.04044) & grav_lens (arXiv:2612.05683); Euclid DR1 ECLIPSE (arXiv:2611.15883); Rodriguez+2024; Cappelluti+2024"
  analyzed_by: "Brian Jordan (@bcjordan)"
data:
  survey: "Gaia DR4; OGLE-IV EWS; Euclid DR1 ECLIPSE & MER; HEASARC X-Ray Archives; Legacy Surveys; AllWISE"
  release: "Gaia DR4 (66-mo EPOCH_ASTROMETRY & EPOCH_RV); OGLE-IV (2011-2019, 2022-2026); Euclid DR1 Wide; eRASS1/4XMM-DR14/2SXPS/2RXS"
  usage_rules: "All datasets are public archival releases; no proprietary observations were used."
known_check:
  date: "2026-12-22"
  sources:
    - "El-Badry / Gaia Collaboration DR4 dormant black hole catalog (arXiv:2612.04279; Gaia-BH1 through Gaia-BH26)"
    - "Dai & Stojkovic (2019, PRD 100, 083513, arXiv:1910.00429); Simonetti et al. (2021, arXiv:2007.12184, HR 6819); Frost et al. (2022, arXiv:2203.01359, debunking HR 6819 BH)"
    - "Abe (2010, ApJ 725, 787); Toki et al. (2011, ApJ 740, 121); Safonova, Torres & Romero (2002, PRD 65, 023001)"
    - "Takahashi & Asada (2013, ApJL 768, L16, arXiv:1303.1301) SDSS SQLS Ellis wormhole density benchmark"
    - "Skydex repository dedup audit across all existing findings and pull requests"
  result: "Zero overlapping Gaia-BH1..26 Dai-Stojkovic orbit/X-ray stack, OGLE-IV blinded Ellis microlensing, or Euclid DR1 Ellis lens-density entries in Skydex. Explicitly credits prior theoretical benchmarks and Gaia DR4 / Euclid DR1 discovery catalogs."
reported_to: "not yet"
reproduce:
  command: "python3 findings/code/gaia-dr4-26bh-horizon-cross-throat-ellis-wormhole-bounds/reproduce.py"
  files:
    - path: findings/code/gaia-dr4-26bh-horizon-cross-throat-ellis-wormhole-bounds/reproduce.py
      label: Stdlib-only deterministic verifier recomputing all 4 pillar bounds, control calibrations, Poisson limits, and corrected Takahashi & Asada (2013) flat-LCDM optical depths
    - path: findings/code/gaia-dr4-26bh-horizon-cross-throat-ellis-wormhole-bounds/census_summary_and_bounds.json
      label: Complete machine-readable summary of all four probes, control tests, injection efficiencies, and corrected Takahashi & Asada (2013) density curves
    - path: findings/code/gaia-dr4-26bh-horizon-cross-throat-ellis-wormhole-bounds/gaia_26bh_horizon_xray_ir.csv
      label: Bondi-Hoyle-Lyttleton accretion, multi-mission X-ray/IR/UV measurements, and surface efficiency limits for all 26 Gaia DR4 BHs
    - path: findings/code/gaia-dr4-26bh-horizon-cross-throat-ellis-wormhole-bounds/gaia_260ctrl_xray.csv
      label: Matched 260-binary Gaia DR4 coronal X-ray calibration sample
    - path: findings/code/gaia-dr4-26bh-horizon-cross-throat-ellis-wormhole-bounds/gaia_26bh_dai_stojkovic_orbits.csv
      label: 66-month epoch astrometry and RV Dai-Stojkovic cross-throat perturbation fits for all 26 Gaia DR4 BHs
    - path: findings/code/gaia-dr4-26bh-horizon-cross-throat-ellis-wormhole-bounds/gaia_45ctrl_orbits.csv
      label: 45 matched 66-month Gaia DR4 epoch-orbit binary controls
    - path: findings/code/gaia-dr4-26bh-horizon-cross-throat-ellis-wormhole-bounds/ogle_16_triggers_forensic_audit.csv
      label: Forensic free-local-baseline and PSPL-slope audit of all 16/16 initial stiff-baseline OGLE-IV Ellis triggers
    - path: findings/code/gaia-dr4-26bh-horizon-cross-throat-ellis-wormhole-bounds/euclid_103_dark_deflector_audit.csv
      label: Euclid DR1 MER and AllWISE recovery audit of all 103 missing-profile Euclid ECLIPSE strong lenses
    - path: findings/code/gaia-dr4-26bh-horizon-cross-throat-ellis-wormhole-bounds/gaia_dr4_qso_doublets_audit.csv
      label: Legacy DR8/9/10 and AllWISE audit of 41 high-latitude Gaia DR4 grav_lens identical-color quasar doublets
  repo: null
  data_inputs: "ESA Gaia DR4 TAP & DataLink (bh_two_body_orbit, nss_two_body_orbit, EPOCH_ASTROMETRY, EPOCH_PARAMETERS_RVS_SINGLE, vari_microlensing, grav_lens); OGLE-IV EWS; Euclid DR1 ECLIPSE & MER; HEASARC (eRASS1, 4XMM-DR14, 2SXPS, 2RXS); Chandra CSC 2.2 & pointed BH1-3 limits; Legacy Surveys DR8/9/10; AllWISE; 2MASS; GALEX."
---

## Plain-language summary

We execute four control-calibrated archival tests of event-horizon absence, traversable wormholes, and exotic lensing using `Gaia DR4`, 14 seasons of `OGLE-IV`, and `Euclid DR1`. Across all 26 Gaia DR4 dormant black holes, we set the first valid stellar-mass bounds on cross-throat orbital perturbations and stack multi-mission X-ray observations to constrain hard-surface emission below standard radiative efficiency by `> 3 × 10⁴×`—while flagging a serendipitous `0.35″` hard Swift source at `Gaia-BH10`. On Galactic and cosmological scales, blinded OGLE-IV microlensing and a `15,071`-lens Euclid DR1 audit yield zero confirmed dark-lens survivors and place nominal cosmological Ellis wormhole comoving density bounds across `a = 10–1,000 h⁻¹ pc`.

## Introduction

Testing whether black holes possess event horizons or exotic compact object (ECO) surfaces / wormhole throats requires orthogonal observables: (1) thermal emission from Bondi–Hoyle–Lyttleton (BHL) wind accretion onto a hard surface (Broderick et al. 2009); (2) cross-throat orbital perturbations around a wormhole mouth (Dai & Stojkovic 2019), where the sole prior stellar-mass bound (`HR 6819`, Simonetti et al. 2021) was invalidated once VLTI interferometry ruled out a black hole (Frost et al. 2022); (3) symmetric `-4.22%` demagnification wings in `1/r²` Ellis microlensing (Abe 2010; Toki et al. 2011) and twin-caustic shadows in repulsive negative-mass lenses (Safonova, Torres & Romero 2002); and (4) galaxy-less strong lenses bounding the cosmological Ellis comoving density `n_WH(a)` (Takahashi & Asada 2013).

## Methods & Results

### 1. First Valid Stellar-Mass Dai–Stojkovic Cross-Throat Orbit Bounds (26 Gaia DR4 BHs)

We retrieved 66-month Gaia DR4 `EPOCH_ASTROMETRY` (`26/26` BHs, `42–193` transits) and `EPOCH_PARAMETERS_RVS_SINGLE` (`8/26` BHs, `5–60` epochs) for all 26 systems in `gaiadr4.bh_two_body_orbit` (El-Badry / Gaia Collaboration, `arXiv:2612.04279`), plus `250` catalog-GOF and `45` 66-month epoch controls (`gaiadr4.nss_two_body_orbit`). Exact 3D Keplerian fits with uniform `4.5σ` single-transit clipping (excising `Gaia-BH26`'s `3.0 mas` gating jump, reducing `χ²_red` from `105.3` to `1.04`) tested radial-monopole period drift (`δa_r/a_Kep` via `Ṗ/P`), external/dipole secular acceleration (`δa_ext/a_Kep`), periastron-weighted periodic scans (`25–1800 d`), and periastron/apastron variance ratios.

Against matched binary controls, two-sample KS tests show no significant bulk excess: catalog `gof` KS `p = 0.450`, secular `Δχ²` KS `p = 0.116` (`2.04` vs `1.09`; we note a marginal one-sided Mann–Whitney `p = 0.045` with `2/26` BHs exceeding the control 99th percentile), periodic `Δχ²` KS `p = 0.183` (`5.56` vs `5.40`), and periastron/apastron KS `p = 0.739` (`0.906` vs `0.894`). Real-cadence synthetic injections recover `7.7%`, `23.1%`, and `50.0%` of BHs at `δa/a_Kep = 10⁻⁴, 10⁻³, 10⁻²` (`Δχ² ≥ 16`). Combining all 26 BHs (dominated by short-period `Gaia-BH4`) yields population 95% CL bounds **`|δa_r/a_Kep| < 1.09 × 10⁻⁴`** (`Gaia-BH4 < 1.67 × 10⁻⁴`, `BH17 < 1.31 × 10⁻³`, `BH12 < 4.01 × 10⁻³`, median `< 1.89 × 10⁻²`) and **`|δa_ext/a_Kep| < 1.38 × 10⁻⁷`** (`Gaia-BH4 < 2.59 × 10⁻⁷`, `BH17 < 5.39 × 10⁻⁶`, `BH22 < 7.77 × 10⁻⁵`, `BH1 < 9.89 × 10⁻⁵`, median `< 6.92 × 10⁻³`).

### 2. X-Ray Horizon-Absence Stack & Serendipitous `Gaia-BH10` Hard Source

Cross-matching all 26 BHs and `260` matched binaries (`10`/BH) across `eRASS1`, `4XMM-DR14`, `Swift 2SXPS`, `ROSAT 2RXS`, `Chandra CSC 2.2` (plus pointed `BH1–BH3` limits; Rodriguez et al. 2024; Cappelluti et al. 2024), `AllWISE`, `2MASS`, and `GALEX` (positive control: Capella `2RXS`, `CR = 23.01 cts/s`) finds **`8/10` (`80%`)** tight (`P < 10 d`) controls saturated at `log₁₀(L_X/L_bol) = -3.10` versus **`0/250`** wide controls (`P ≥ 10 d`), placing `Gaia-BH4` (`P = 1.88 d`, `≤ -3.40`) at the coronal saturation floor.

Stacking the 25 undetected BHs across `6.9 dex` in BHL power sets 95% CL **`η_surf ≤ 1.65 × 10⁻⁶`** (`1.36 × 10⁻⁶` periastron; `Gaia-BH15 ≤ 1.74 × 10⁻⁶`, `BH2 ≤ 7.61 × 10⁻⁵`, `BH3 ≤ 9.03 × 10⁻⁵`, `BH4 ≤ 4.01 × 10⁻⁴`), excluding naive steady-state hard surfaces (`η_surf = 0.057`) by `> 3 × 10⁴×` (conditional on Bondi–Hoyle–Lyttleton wind capture without outflow suppression; Carballo-Rubio et al. 2022). White-dwarf system `Gaia-BH21` (`201.6 pc`) shows zero IR excess (`W1 > 17.0`) and `L_X ≤ 2.43 × 10²⁹ erg s⁻¹`. One wide system, **`Gaia-BH10`** (`sdB` + `8.88 M_☉` BH, excluded from the stack), matches hard/absorbed **`2SXPS J195054.5+354149`** at **`0.35″`** (`23.0 ks`, `HR1 = +0.735`, zero `0.3–1 keV` counts, `F_X = 3.39 ± 1.45 × 10⁻¹⁴ erg s⁻¹ cm⁻²`, `L_X ≈ 2.5 × 10³¹ erg s⁻¹`, `P_chance ≈ 0.12%`). Its hard spectrum disfavors soft (`0.008 keV`) ECO emission, indicating either absorbed sdB-wind/ADAF accretion or a background AGN inside the `3.6″` Swift error circle.

### 3. Blinded Withheld-Wing OGLE-IV & Gaia DR4 Microlensing

From `22,218` OGLE-IV EWS alerts (`2011–2019`, `2022–2026`), a frozen cut selected `3,668` events (`2,918` clean-baseline, `1,423` with `≥ 3` nightly points in both withheld wings `1.20 ≤ u ≤ 2.60`). Calibrated with `1,917` real-noise injections (`76.5%` stiff Ellis recovery, `98.2%` repulsive, `0.000%` PSPL FPR, `3.80%` variable-baseline FPR), the raw wing-dip count exceeds its inverted/shifted nulls (`170` real vs. `54` inverted and `44` shifted events with `z_sym ≥ 2.5`), reflecting seasonal baseline systematics. All **`16/16`** initial stiff-baseline triggers collapsed under a post-hoc forensic free same-season local-baseline and linear-slope refit: every trigger carried a `-0.51%` to `-2.99%` seasonal offset (`11/16` negative with free baseline, `16/16` negative vs `PSPL + slope`, `0/16` dipped below same-season baseline). Evaluating this veto's efficiency cost on `400` synthetic Ellis injections (`±1.5%` offsets) gives **`33.0%`** end-to-end efficiency, setting Galactic 90% (95%) CL limits **`f_Ellis < 0.490%` (`0.638%`)** and repulsive **`f_rep < 0.0804%` (`0.105%`)** (`0/2,918`). Across all `1,359` `Gaia DR4 VariMicrolensing` events (`arXiv:2612.04044`, `406` OGLE overlaps), pilot joint photometric + Toki et al. (2011) astrometric fits yielded `0` achromatic Ellis survivors (median `Δχ²_phot = -5.8`).

### 4. Cosmological Ellis Strong Lensing (`15,071` Euclid DR1 & Gaia DR4)

Among `15,071` `Euclid DR1 ECLIPSE` Grade A (`6,073`) + B (`8,998`) lenses (`arXiv:2611.15883`), `14,968` have modeled deflectors; auditing all `103` missing-profile lenses in `Euclid DR1 MER` (`VIS/Y/J/H`) and `AllWISE` recovered luminous galaxies in **`101/103`** (`MER`) and **`83/103`** (`AllWISE`), leaving **`0/15,071`** galaxy-less dark lenses. In `Gaia DR4 grav_lens` (`4.58M` sources, `arXiv:2612.05683`), `7/8` (`87.5%`) known lensed quasars were recovered; among `41` high-`|b|` doublets (`22` in Legacy DR8/9/10), `16/22` (`72.7%`) show an extended galaxy and `3/6` PSF-only pairs are proper-motion stars (`7.1–12.1 mas yr⁻¹`), leaving three faint candidates (`DR4Gaia024848.715+191330.49`, `DR4Gaia013542.849+190547.79`, `DR4Gaia024856.072+061312.66`) for spectroscopy.

Using the exact Takahashi & Asada (2013) weak-field Ellis Einstein angle $\theta_E^3 = (\pi a^2 / 4)\,D_{LS}/(D_L^2 D_S)$ in flat `ΛCDM` (`Ω_m = 0.3`, `Ω_Λ = 0.7`, with the separation cut applied inside the $y\,dy$ cross-section integral)—validated against the published SDSS SQLS 95% CL curve to within a factor of `1.08–2.19` across `a ≤ 3 × 10⁴ h⁻¹ pc` (correcting an earlier calculation that mistakenly used `D_LS/(D_L D_S)`)—yields nominal 95% CL Euclid DR1 bounds (for image separations `1.0″–4.7″`, flux ratio `≥ 0.1`, `z_S = 1.5`, and an **assumed** effective background source count `N_eff = 5 × 10⁶`) of **`n_WH,95 < 2.33 × 10⁻⁶ h³ Mpc⁻³`** at `a = 10 h⁻¹ pc`, **`4.27 × 10⁻⁷ h³ Mpc⁻³`** at `a = 100 h⁻¹ pc` (minimum `3.24 × 10⁻⁷ h³ Mpc⁻³` at `a = 56 h⁻¹ pc`), and **`2.99 × 10⁻⁵ h³ Mpc⁻³`** at `a = 1,000 h⁻¹ pc` (with corresponding assumed-`N_eff = 1.2 × 10⁶` Gaia DR4 nominal bounds `6.50 × 10⁻⁶`, `6.45 × 10⁻⁷`, and `2.84 × 10⁻⁵ h³ Mpc⁻³`). Because `N_eff` is assumed and Euclid lens finders are trained on galaxy deflectors, these cosmological density curves are nominal and scale inversely with the true dark-lens effective source count.

| Probe | Sample & Controls | Headline 90% / 95% CL Bound or Finding |
|---|---|---|
| **Dai–Stojkovic Orbits** | `26/26` Gaia DR4 BHs (`66-mo` AL+RV) vs `250`/`45` controls | `\|δa_r/a_Kep\| < 1.09 × 10⁻⁴`; `\|δa_ext/a_Kep\| < 1.38 × 10⁻⁷` (`BH4 < 2.59 × 10⁻⁷`, 95% CL; KS `p=0.116`, MW `p=0.045`, `2/26 > p99`) |
| **X-Ray Horizon Stack** | `26` Gaia DR4 BHs vs `260` binaries (`8/10` tight det.) | `η_surf ≤ 1.65 × 10⁻⁶` (`BH15 ≤ 1.74 × 10⁻⁶`, 95% CL); `0.35″` hard `2SXPS` at `Gaia-BH10` |
| **Galactic Microlensing** | `22,218` OGLE-IV (`2,918` / `1,423` dual-wing) + `1,359` Gaia DR4 | `0/16` triggers survive (`33.0%` eff): `f_Ellis < 0.490%`, `f_rep < 0.0804%` (90% CL; raw wing dips `170` vs `54`/`44` nulls) |
| **Cosmological Lensing** | `15,071` Euclid DR1 (`0/15,071` dark) + `4.58M` Gaia DR4 | Nominal Euclid `n_WH,95 < 2.33 × 10⁻⁶`, `4.27 × 10⁻⁷`, `2.99 × 10⁻⁵ h³ Mpc⁻³` at `a = 10, 100, 1,000 h⁻¹ pc` (assumed `N_eff = 5 × 10⁶`, `1.0″–4.7″`) |

## Links

- [Gaia Collaboration / El-Badry et al. (2026, arXiv:2612.04279) — Gaia DR4 Dormant Black Holes](https://arxiv.org/abs/2612.04279)
- [Dai & Stojkovic (2019, PRD 100, 083513, arXiv:1910.00429) — Observing a Wormhole](https://arxiv.org/abs/1910.00429)
- [Simonetti et al. (2021, arXiv:2007.12184) — Prior HR 6819 Bound](https://arxiv.org/abs/2007.12184) & [Frost et al. (2022, arXiv:2203.01359) — HR 6819 Refutation](https://arxiv.org/abs/2203.01359)
- [Abe (2010, ApJ 725, 787) — Gravitational Microlensing by the Ellis Wormhole](https://doi.org/10.1088/0004-637X/725/1/787)
- [Takahashi & Asada (2013, ApJL 768, L16, arXiv:1303.1301) — Observational Upper Bound on Cosmological Ellis Wormholes](https://arxiv.org/abs/1303.1301)
- [Euclid DR1 ECLIPSE Strong Lens Catalog (arXiv:2611.15883)](https://arxiv.org/abs/2611.15883)
- [Gaia DR4 VariMicrolensing (arXiv:2612.04044)](https://arxiv.org/abs/2612.04044) & [Gaia DR4 GravLens (arXiv:2612.05683)](https://arxiv.org/abs/2612.05683)
