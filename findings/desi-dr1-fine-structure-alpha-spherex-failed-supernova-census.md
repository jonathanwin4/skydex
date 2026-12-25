---
id: desi-dr1-fine-structure-alpha-spherex-failed-supernova-census
name: "DESI DR1 Repeat-Spectrum Fine-Structure Constant (Δα/α) Audit & 16-Year Optical–MIR–SPHEREx 3.1 µm Failed-Supernova Census"
short_description: "DESI Δα/α = -4.6±12.6 ppm after 3.6σ Fe I EW bias catch; SPHEREx 3.1 µm C₂H₂ vetoes 70% of faders (0 new failed SNe)"
subtitle: "4,056 DESI DR1 [O III] spectra (1,456 repeats) · 18 galaxies <15 Mpc + ZTF · unWISE 14-yr MIR + SPHEREx 102-band spectroscopy"
claim: "Two calibration-gated archival studies find null signals after isolating key astrophysical and instrumental systematics. (1) Across 4,056 clean DESI DR1 [O III] 4959/5007 galaxy spectra (3,045 galaxies, z = 0.05–0.90, 1,456 disjoint-EXPID repeat pairs; injection slope 0.99919 ± 0.00045, repeat floor σ_sys = 286.0 ppm/obs), fail-closed cross-validation rejects noisy petal-offset subtraction that would inject a spurious -2.84σ Webb dipole, and EW stratification exposes a 3.6σ stellar-continuum Fe I 4957.6/5006.1 Å absorption bias driving a fake +4.92σ redshift trend in low-EW BGS galaxies; the clean High-EW sample (N = 1,670) yields Δα/α = -4.59 ± 12.63 ppm (-0.36σ), d(Δα/α)/dz = +72.0 ± 44.8 ppm/z (+1.61σ, null), and Webb+2011 dipole projection +0.28 ± 39.04 ppm (+0.01σ, All-EW) / +55.2 ± 47.5 ppm (+1.16σ, High-EW). (2) Across 18 galaxies (<15 Mpc) in Gaia DR4 (3,589 epoch light curves), 20 low-PM ZTF DR24 vanishers, 14-yr unWISE W1/W2, and SPHEREx DR1 102-band spectra, the pipeline blindly recovers M31-2014-DS1 (+17.0σ echo to -30.7σ monotonic decline), ZTF SLRN-2020 (+56.7σ), and EROS2-LMC-RCB-1 (+5.8 mag plunge), proves 16/23 (70%) MIR-bright optical faders exhibit 7.1σ–91.6σ 3.1 µm C₂H₂/HCN carbon-star absorption while H-deficient R CrB stars show D_3.1 ≈ 0 and require 14-yr unWISE trajectories for rejection, and yields 0 new unreported failed SNe or LRNe."
claim_type: null-result
status: candidate
kind: fundamental-constants-and-transient-audit
uat:
  - "Emission line galaxies"
  - "Galaxy spectroscopy"
  - "Core-collapse supernovae"
  - "Carbon stars"
moving: false
discoverer: "Brian Jordan (@bcjordan)"
discovered_date: "2026-12-22"
viewer: figure
images:
  figure: findings/assets/desi-dr1-fine-structure-alpha-spherex-failed-supernova-census/fig1_desi_alpha_z_ew_dipole.webp
  figure_caption: "DESI DR1 Δα/α vs redshift, 3.6σ Fe I EW continuum bias across B/R/Z cameras, Webb+2011 dipole null (+0.01σ), and sky footprint."
  crosshair: false
  scale_label: "DESI DR1 [O III] (z = 0.05–0.90) & 16-Yr Local-Volume Optical–MIR–SPHEREx Census"
  cutout_label: "DESI Δα/α audit, repeat/injection gates, systematics map, and 16-yr failed-SN census + control dossiers"
  cutouts:
    - src: findings/assets/desi-dr1-fine-structure-alpha-spherex-failed-supernova-census/fig1_desi_alpha_z_ew_dipole.webp
      label: "DESI DR1 Δα/α(z), 3.6σ stellar Fe I EW bias collapse (+4.92σ -> +1.61σ), Webb dipole null (+0.01σ) & sky footprint"
    - src: findings/assets/desi-dr1-fine-structure-alpha-spherex-failed-supernova-census/fig2_desi_injection_repeat_null.webp
      label: "Synthetic injection gate (slope 0.9992 ± 0.0005), 1,456 disjoint-EXPID repeat null (σ_sys = 286.0 ppm/obs) & morphology test"
    - src: findings/assets/desi-dr1-fine-structure-alpha-spherex-failed-supernova-census/fig3_desi_systematics_map.webp
      label: "DESI DR1 systematics map: connected-graph petal offsets (p_perm = 0.185), B/R/Z wavelength bins, focal radius, slit fiber, airmass & night drift"
    - src: findings/assets/desi-dr1-fine-structure-alpha-spherex-failed-supernova-census/fig4_darkcore_census_classification.webp
      label: "16-yr census synthesis: SPHEREx 3.1 µm C₂H₂ veto (16/23 = 70%), clean unWISE W2 echo/fade separation (M31-2014-DS1 isolated) & 102-band templates"
    - src: findings/assets/desi-dr1-fine-structure-alpha-spherex-failed-supernova-census/fig5_m31_2014_ds1_control.webp
      label: "Blind failed-SN control recovery: M31-2014-DS1 (+17.0σ 2017 unWISE W2 echo -> -30.7σ fade by 2024 as Gaia vanishes; D_3.1 = +0.05)"
    - src: findings/assets/desi-dr1-fine-structure-alpha-spherex-failed-supernova-census/fig6_eros2_lmc_rcb1_recovery.webp
      label: "Blind H-deficient R CrB recovery: EROS2-LMC-RCB-1 (+5.8 mag Gaia plunge, +609.7σ W2 dust puff returning to baseline, D_3.1 = +0.020)"
    - src: findings/assets/desi-dr1-fine-structure-alpha-spherex-failed-supernova-census/fig7_smc_carbon_agb_veto.webp
      label: "SPHEREx DR1 3.1 µm C₂H₂/HCN veto example: SMC Gaia DR4 4688877511470376192 (68% trough depth, 62.6σ carbon-AGB rejection)"
coords: null
identifiers:
  - "DESI DR1 [O III] 4959/5007 Repeat-Spectrum Audit (4,056 Spectra / 3,045 Galaxies)"
  - "M31-2014-DS1"
  - "ZTF SLRN-2020"
  - "EROS2-LMC-RCB-1 (Gaia DR4 4652144545988896512)"
  - "Gaia DR4 4688877511470376192"
summary_rows:
  - label: DESI injection & repeat gate
    value: "slope 0.99919 ± 0.00045 · σ_sys = 286.0 ppm/obs"
    dim: "94 real fibers (pull_std 1.016); 1,456 disjoint-EXPID pairs; petal CV fail-closed (dχ²_test = -189.5)"
  - label: Fe I stellar EW bias catch
    value: "c(1/EW) = -396 ± 111 ppm (-3.58σ)"
    dim: "Low-EW BGS Fe I 4957.6/5006.1 Å mimics +167.5±34.0 ppm/z (+4.92σ) -> collapses to +72.0±44.8 ppm/z (+1.61σ)"
  - label: High-EW Δα/α constraint
    value: "-4.59 ± 12.63 ppm (-0.36σ)"
    dim: "N = 1,670 (z = 0.05–0.90, χ²_ν = 1.095); Webb axis +0.28±39.04 ppm (+0.01σ All-EW) / +55.2±47.5 ppm (+1.16σ High-EW)"
  - label: Blind failed-SN / R CrB controls
    value: "M31-2014-DS1 (+17.0σ -> -30.7σ) · SLRN-2020 (+56.7σ)"
    dim: "EROS2-LMC-RCB-1 (+5.8m plunge, +610σ W2 puff -> baseline, D_3.1 = +0.020) proves H-def R CrB lack 3.1 µm C₂H₂"
  - label: SPHEREx 3.1 µm veto & census null
    value: "16/23 (70%) C₂H₂-vetoed · 0 new failed SNe"
    dim: "7.1σ–91.6σ C₂H₂/HCN troughs across 18 galaxies (<15 Mpc) + 20 ZTF vanishers; 3 ZTF MIR blends visually rejected"
reproduce:
  command: "python3 findings/code/desi-dr1-fine-structure-alpha-spherex-failed-supernova-census/reproduce.py"
  files:
    - path: findings/code/desi-dr1-fine-structure-alpha-spherex-failed-supernova-census/reproduce.py
      label: "Offline stdlib recomputation of all Δα/α regressions, Webb dipole, C₂H₂ veto rates, and control checks"
    - path: findings/code/desi-dr1-fine-structure-alpha-spherex-failed-supernova-census/desi_oiii_galaxies.csv
      label: "Clean DESI DR1 [O III] galaxy catalog (3,045 unique galaxies, z = 0.05–0.90, EW_proxy, Δα/α, σ)"
    - path: findings/code/desi-dr1-fine-structure-alpha-spherex-failed-supernova-census/desi_alpha_summary.json
      label: "Synthetic injection gate, 1,456 repeat pairs, petal graph CV, covariate slopes, EW/camera bins & [N II] check"
    - path: findings/code/desi-dr1-fine-structure-alpha-spherex-failed-supernova-census/darkcore_16yr_catalog.csv
      label: "Complete 69-object 16-yr optical + unWISE + SPHEREx census & control catalog with visual verdicts"
    - path: findings/code/desi-dr1-fine-structure-alpha-spherex-failed-supernova-census/darkcore_clean_unwise.json
      label: "Clean (ncov_core > 0) 14-yr unWISE W2 peak/late trajectories for M31-2014-DS1, WOH G64 & LMC/SMC showcase stars"
  repo: null
  data_inputs: "Public DESI DR1 (iron) cumulative coadds (600 tile-petal FITS across SV1/SV3), ESA Gaia DR4 VariSummary + EpochPhotometry (663 Parquet files across 18 galaxies <15 Mpc), ZTF DR24 optical light curves, 14-yr unWISE neo11 W1/W2 epoch coadds (2010–2024), and SPHEREx DR1 Norder5 102-channel spectral cubes (0.75–5.0 µm)."
credit:
  observed_by: "DESI Collaboration (KPNO Mayall 4m), ESA Gaia, ZTF (Palomar 48-inch), NASA WISE/NEOWISE (unWISE), and NASA SPHEREx"
  measured_by: "Brian Jordan (@bcjordan)"
  found_by: "Brian Jordan (@bcjordan)"
data:
  survey: "DESI DR1, Gaia DR4, ZTF DR24, unWISE (2010–2024), and SPHEREx DR1"
  release: "DESI DR1 (iron), Gaia DR4, ZTF DR24, unWISE neo11, SPHEREx DR1"
  usage_rules: "All underlying archive datasets (DESI DR1, Gaia DR4, ZTF DR24, unWISE, SPHEREx DR1) are publicly released for open community science."
known_check:
  date: "2026-12-22"
  sources:
    - "SIMBAD"
    - "AAVSO VSX"
    - "Gaia DR4"
    - "Literature (M31-2014-DS1, N6946-BH1, ZTF SLRN-2020, EROS2-LMC-RCB-1)"
  result: "All positive controls and recovered known variables (M31-2014-DS1, ZTF SLRN-2020, EROS2-LMC-RCB-1, W Men, WOH G64) explicitly verified; 0 new unreported failed supernovae or luminous red novae remain after SPHEREx 3.1 µm C₂H₂ and visual cutout vetting."
reported_to: "not yet"
---

## Plain-language summary
We ran two calibration-gated archival studies: measuring whether the fine-structure constant ($\alpha$) varies with redshift or sky direction across `4,056` DESI DR1 galaxy spectra, and searching `16` years of optical, mid-infrared, and `SPHEREx` `102`-band data across `18` nearby galaxies for failed supernovae. Both expose decisive systematics—a `3.6σ` stellar iron absorption bias mimicking cosmological $\alpha(z)$ evolution, and H-deficient R CrB stars evading the `3.1 µm` carbon-star veto—and yield clean, calibrated nulls (`Δα/α = −4.59 ± 12.63 ppm`; `0` new unreported failed supernovae).

## Introduction
Constraining spacetime variation of $\alpha$ with `[O III] 4959/5007` doublets requires sub-`0.01 Å` differential wavelength stability across spectrograph arms and stellar continua. Finding rare failed supernovae like `M31-2014-DS1` likewise requires separating true optical-vanishing dust echoes from abundant carbon AGB and R CrB variables.

## Methods
In DESI DR1 (`600` SV1/SV3 coadds, `4,056` clean spectra of `3,045` galaxies, `z = 0.05–0.90`), we fitted `[O III] λ4960.295/5008.240 Å` (plus `[N II] λ6549.860/6585.270 Å`) using each fiber's exact `11`-diagonal `RESOLUTION` matrix, excluding `±25 Å` around B/R and R/Z seams, gated on `94`-fiber synthetic injections, `1,456` disjoint-`EXPID` repeat pairs, and held-out night petal-graph cross-validation. For the failed-SN census, we analyzed `3,589` `Gaia DR4` light curves across `18` galaxies (`< 15 Mpc`), `20` low-PM `ZTF DR24` vanishers, `14` time-reversed brighteners, and `20` controls with `ncov > 0` `14`-yr `unWISE W1/W2` difference imaging and `SPHEREx DR1` `102`-band (`0.75–5.0 µm`) spectra.

## Results
DESI synthetic injections pass (`slope = 0.99919 ± 0.00045`, intercept `+0.000 ± 0.007 ppm`, `pull_std = 1.016`), and `1,456` disjoint repeats establish `σ_sys,repeat = 286.0 ppm/obs` (`+30.1 ± 18.1 ppm`). Connected-graph petal offsets fail held-out night CV (`Δχ²_test = -189.5`, `p_perm = 0.1848`), so fail-closed gating avoids injecting a spurious `-2.84σ` Webb dipole. Equivalent-width stratification uncovers a `-3.58σ` stellar `Fe I 4957.6/5006.1 Å` absorption bias mimicking `+167.5 ± 34.0 ppm/z` (`+4.92σ`) in low-EW BGS galaxies; High-EW galaxies (`N = 1,670`) yield **`Δα/α = −4.59 ± 12.63 ppm`** (`-0.36σ`), `+72.0 ± 44.8 ppm/z` (`+1.61σ`, null), and Webb+2011 dipole `+0.28 ± 39.04 ppm` (`+0.01σ`, All-EW) / `+55.2 ± 47.5 ppm` (`+1.16σ`, High-EW), while `[N II]` (`-370.9 ± 59.0 ppm`) suffers Hα blue-wing blending. The `16`-year census blindly recovers `M31-2014-DS1` (`+17.0σ` echo → `-30.7σ` decline as Gaia vanishes), `ZTF SLRN-2020` (`+56.7σ`), and `EROS2-LMC-RCB-1` (`+5.8m` plunge, `+610σ` W2 puff returning to baseline); **`16/23` (`70%`)** of MIR-bright faders show `7.1σ–91.6σ` `3.1 µm C₂H₂/HCN` absorption, whereas H-deficient R CrB stars show `D_3.1 ≈ 0` and separate via `14`-yr `unWISE` trajectories (`0` new failed SNe/LRNe).

| Metric | `N` | Measurement | Verdict |
|---|---:|---:|---|
| DESI injection / repeat gate | `94` / `1,456` | `0.99919 ± 0.00045` / `σ_sys = 286.0 ppm` | **PASS**; petal CV fail-closed |
| DESI `Fe I` EW bias (`1/EW`) | `3,045` | `-396 ± 111 ppm` (`+167.5 ppm/z` naive) | **`-3.58σ` systematics catch** |
| DESI High-EW `Δα/α` & slope | `1,670` | **`-4.59 ± 12.63 ppm`** / `+72.0 ± 44.8 ppm/z` | **Null** (`-0.36σ` / `+1.61σ`) |
| DESI Webb+2011 dipole axis | `3,045` / `1,670` | `+0.28 ± 39.04` / `+55.2 ± 47.5 ppm` | **Null** (`+0.01σ` / `+1.16σ`) |
| `M31-2014-DS1` / `SLRN-2020` | `25` clean `W2` ep | `ΔW2 = -0.30 → +1.24m` (`+17→-31σ`) / `+56.7σ` | **Blind control recoveries** |
| `SPHEREx` `3.1 µm` veto & null | `23` MIR-bright | **`16/23` (`70%`)** vetoed (`7.1–91.6σ`) | **`0` new failed SNe / LRNe** |

## Discussion
Absolute DESI `Δα/α` comparisons remain limited by a `~20–30 ppm` NIST/common-mode floor; full stellar-continuum subtraction across `~10⁶` DESI main-survey galaxies will push `d(Δα/α)/dz` and dipole tests below `5 ppm`. Excluded data comprise `145` near-seam DESI spectra, `ncov == 0` `unWISE` epochs, saturated Galactic `SPHEREx` controls, and `3` `ZTF` neighbor blends (`ZTF J0136+6047`, `J0708+0423`, `J0711+0334`; `J0136+6047`'s `2024–25` fade postdates `unWISE`). Multi-epoch `SPHEREx` + Rubin LSST will directly test `2024+` optical vanishers.
