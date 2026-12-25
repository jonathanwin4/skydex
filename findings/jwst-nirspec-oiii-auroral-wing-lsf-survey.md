---
id: jwst-nirspec-oiii-auroral-wing-lsf-survey
name: "JWST NIRSpec DJA v4.4 [O III] 4363/5007 Auroral-Wing Survey: Slit-LSF Bias Forensics and Direct-Te Bounds"
short_description: "21,606 JWST NIRSpec spectra: H-gamma LSF self-cal nulls +4.5s [O III] wing bias; 95% UL DeltaR < +0.0215"
subtitle: "21,606 DJA v4.4 spectra · 102 wing galaxies · H-gamma LSF self-cal kills +4.54s artifact · 95% UL DeltaR < +0.0215"
claim: "A blinded two-stage search for velocity-dependent [O III] 4363/5007 auroral-wing excesses across all 21,606 public medium-resolution JWST/NIRSpec G235M and G395M spectra in DJA v4.4 (102 unique lens-grouped outflow-bearing galaxies at z=2.6-9.5; 85 well-conditioned narrow-line galaxies) demonstrates that global empirical MSA line-spread-function curves manufacture a spurious +4.54 sigma (+4.07 sigma NLR) population excess and an apparent two-program replication in z=6.105 starburst RXC J2248-ID (+4.77 sigma in PID 9223 GLIMPSE and +2.10 sigma in PID 2478 Stark). Self-calibrating each galaxy's slit-illuminated LSF locally on adjacent H-gamma (4341.68 A, 100% blind to [O III] 4363) reveals a 1.20x broader blue-end LSF in RXC J2248-ID, collapsing both independent exposures to pure null (Delta chi2 = 22.75 -> 0.18 and 4.43 -> 0.50) and yielding an unbiased NLR population constraint Delta R = R_wing - R_core = +0.00613 +/- 0.00786 (Z = +0.78 sigma; 95% upper limit Delta R < +0.0215, R_wing/R_core < 2.09x, bounding direct-Te metallicity bias to |Delta log(O/H)| < 0.05 dex), with 0/15 multi-exposure replications, 0/98 NLR detections >= 3 sigma, and 2 unreplicated exploratory broad-line AGN / LRD outliers (DeepDive-51909 and fresco-275627)."
claim_type: archival survey
status: candidate
kind: spectroscopic-survey
uat:
  - "High-redshift galaxies"
  - "Emission line galaxies"
  - "Galaxy spectroscopy"
  - "Active galactic nuclei"
moving: false
discoverer: "Brian Jordan (@bcjordan)"
discovered_date: "2026-12-22"
viewer: figure
images:
  figure: findings/assets/jwst-nirspec-oiii-auroral-wing-lsf-survey/figure.webp
  figure_caption: "Forensic case study of RXC J2248-ID (z=6.105) across PID 9223 (40.7 ks) and PID 2478 (1.5 ks): global p10 LSF produces a spurious +4.77s/+2.10s [O III] 4363 wing excess (center) that collapses completely to null under local H-gamma LSF self-calibration (right, f_LSF=1.20-1.22)."
  crosshair: false
  scale_label: "JWST NIRSpec [O III] 4363/5007 LSF self-calibration forensics, population bounds, and BLR AGN outliers"
  cutout_label: "RXC J2248-ID LSF forensics, z=2.9-9.1 population bounds, and exploratory BLR AGN spectra"
  cutouts:
    - src: findings/assets/jwst-nirspec-oiii-auroral-wing-lsf-survey/figure.webp
      label: "RXC J2248-ID two-program LSF forensic collapse (PID 9223 & PID 2478)"
    - src: findings/assets/jwst-nirspec-oiii-auroral-wing-lsf-survey/population_bounds.webp
      label: "Stacked NLR wings, global vs. H-gamma-calibrated Delta R, and individual 95% upper bounds"
    - src: findings/assets/jwst-nirspec-oiii-auroral-wing-lsf-survey/blr_agn_candidates.webp
      label: "Two unreplicated exploratory BLR AGN / LRD candidates (DeepDive-51909 & fresco-275627)"
coords: null
identifiers:
  - "RXC J2248-ID"
  - "DeepDive-51909"
  - "fresco-275627"
  - "SMACS 04590"
  - "SMACS 06355"
  - "SMACS 10612"
summary_rows:
  - label: survey scope
    value: "21,606 DJA v4.4 NIRSpec spectra -> 102 wing galaxies"
    dim: "8,000 G235M + 13,606 G395M; 1,220 manifest -> 1,175 S/N>=30 -> 128 wing spectra (102 lens groups; 85 wc NLR)"
  - label: LSF discovery
    value: "Global p10 LSF +4.07s NLR -> +0.78s after H-gamma cal"
    dim: "RXC J2248-ID (PID 9223 & 2478) f_LSF=1.20-1.22 collapses Delta chi2 22.75->0.18 & 4.43->0.50"
  - label: direct-Te bound
    value: "Delta R_NLR = +0.00613 +/- 0.00786 (95% UL < +0.0215)"
    dim: "R_wing < 0.041 (R_wing/R_core < 2.09x), bounding outflow direct-Te bias to |Delta log(O/H)| < 0.05 dex"
  - label: calibration & nulls
    value: "3/3 SMACS controls · 1/336 inj. null · 2,000 full-family"
    dim: "1,008 real-noise injections; AR(1) & blank-window nulls; GPU/CPU FP64 parity 4.97e-14 (1,000/1,000 identical)"
  - label: replication & AGN
    value: "0/15 multi-exp · 0/98 NLR >=3s · 2 unreplicated BLR AGN"
    dim: "DeepDive-51909 (z=4.626, Z=+3.13s post-BLR) & fresco-275627 (z=7.188) retained as exploratory only"
reproduce:
  command: "python3 findings/code/jwst-nirspec-oiii-auroral-wing-lsf-survey/reproduce.py"
  files:
    - path: findings/code/jwst-nirspec-oiii-auroral-wing-lsf-survey/reproduce.py
      label: "Pure-stdlib verification of sample funnel, LSF collapse, 95% NLR bound, controls, injections, and FP64 parity"
    - path: findings/code/jwst-nirspec-oiii-auroral-wing-lsf-survey/summary.json
      label: "Complete DJA v4.4 census, population bounds, RXC J2248-ID forensics, nulls, and FP64 parity metrics"
    - path: findings/code/jwst-nirspec-oiii-auroral-wing-lsf-survey/population_subsets.csv
      label: "Global p10 LSF vs. H-gamma-self-calibrated Delta R across all redshift, grating, and AGN subsets"
    - path: findings/code/jwst-nirspec-oiii-auroral-wing-lsf-survey/top10_audit.csv
      label: "Top 10 individual candidates with f_LSF, naive vs. self-calibrated Delta chi2, [Fe II], free-BLR H-gamma, and LOO"
    - path: findings/code/jwst-nirspec-oiii-auroral-wing-lsf-survey/controls_and_injections.csv
      label: "SMACS 0723 blind controls and 9-stratum synthetic injection completeness (1,008 injections)"
  repo: null
  data_inputs: "DAWN JWST Archive (DJA) v4.4 public Zenodo release (DOI 10.5281/zenodo.15472354): dja_msaexp_emission_lines_v4.4.csv.gz (80,367 rows), G235M/F170LP (8,000 spectra), and G395M/F290LP (13,606 spectra)."
credit:
  observed_by: "NASA/ESA/CSA James Webb Space Telescope (NIRSpec MSA public programs compiled in DAWN JWST Archive v4.4)"
  measured_by: "Brian Jordan (@bcjordan), with FP64 GPU/CPU active-set NNLS spectral fitting and LSF self-calibration pipelines"
  found_by: "Brian Jordan (@bcjordan)"
data:
  survey: "DAWN JWST Archive (DJA) v4.4 NIRSpec MSA Medium-Resolution Archive"
  release: "DJA v4.4 (Zenodo DOI 10.5281/zenodo.15472354)"
  usage_rules: "Public Zenodo archival data only; derived summary tables and diagnostic figures."
known_check:
  date: "2026-12-22"
  sources:
    - "Curti et al. (2023, MNRAS 518, 425), Schaerer et al. (2022), Trump et al. (2023) for SMACS 0723 direct-Te controls"
    - "Topping et al. (2024, MNRAS 529, 3301) for RXC J2248-ID (z=6.105) broad outflow and dense ISM"
    - "Mazzolari et al. (2024), Ubler et al. (2024), Valentino DeepDive-51909, de Graaff et al. (2024), Brammer msaexp/DJA v4.4"
  result: "SMACS 0723 controls match Curti+23/DJA within 0.5-0.7 sigma. RXC J2248-ID (Topping+24) and BLR AGN DeepDive-51909 / fresco-275627 are previously known JWST targets; the systematic LSF-bias demonstration via H-gamma self-calibration and calibrated z=2.9-9.1 direct-Te wing upper bound across DJA v4.4 are newly quantified here."
reported_to: "not yet"
---

## Plain-language summary

Astronomers measure early-galaxy chemical abundances using the faint `[O III] 4363` auroral emission line, which could be biased if fast galactic outflows shine hotter or denser than the galaxy core. Searching all 21,606 public medium-resolution JWST/NIRSpec spectra reveals that standard grating resolution curves create a fake `+4.5 sigma` auroral-wing excess—including an apparent two-program detection in `RXC J2248-ID`—that vanishes once each galaxy's slit resolution is calibrated locally on adjacent `H-gamma`, establishing a tight upper bound on early-universe metallicity bias.

## Introduction

Unresolved broad outflow wings (`FWHM ~ 300-1200 km/s`) with elevated `[O III] 4363 / 5007` ratios could systematically bias direct-`T_e` gas-phase metallicities in `z = 3-9` galaxies observed with JWST/NIRSpec. Because compact sources underfill NIRSpec MSA microshutters with wavelength-dependent slit illumination, differential line-profile comparisons between rest-frame `4363 A` and `5007 A` require local instrumental-width calibration.

## Methods

From all `21,606` DJA v4.4 `G235M/F170LP` (`8,000`) and `G395M/F290LP` (`13,606`) spectra, we built a frozen 5-line-coverage manifest (`1,220` spectra; `1,175` with `[O III] 5007 S/N >= 30`), blinded to `[O III] 4363` during Stage-1 wing selection (`128` wing spectra; `120` unique sky groups; `102` unique lens groups: `98` narrow-line `NLR`, `4` broad-line AGN). Blind recovery of `3/3` `SMACS 0723` controls (`04590`, `06355`, `10612`) matched Curti+23/DJA within `0.5-0.7 sigma` with zero spurious wing excess. Batched FP64 GPU/CPU active-set NNLS solvers matched to `4.97e-14` (`1,000/1,000` identical `Delta chi2 >= 9` decisions). Across `1,008` real-noise synthetic injections, null FPR at contrast `C=1` was `1/336` (`0.30%`), and `2,000` full-family AR(1) and blank-window null realizations verified zero population bias (`|mean| <= 0.00023`). To test slit-illumination systematics while remaining 100% blind to `[O III] 4363`, we measured each galaxy's local LSF factor `f_LSF` directly from adjacent `H-gamma` (`4341.68 A`, `0.5%` wavelength separation).

## Results

Under a global 10th-percentile (`p10`) empirical LSF, the population showed an apparent `+4.54 sigma` (`+4.07 sigma` NLR; `+4.82 sigma` G395M) differential excess (`population_subsets.csv`), anchored by a two-program apparent replication in `RXC J2248-ID` (`z=6.105`: `Delta chi2_sc = 22.75` in 40.7 ks `PID 9223` GLIMPSE and `4.43` in `PID 2478` Stark). Local `H-gamma` self-calibration revealed `f_LSF = 1.195` (`+39.6 km/s`) and `1.218` (`-25.2 km/s`) at `3.10 um` relative to `3.56 um`, collapsing both exposures to pure null (`0.18` and `0.50`) and nulling the entire NLR population:

| Subset | `N` (`N_wc`) | Global `p10` LSF `Delta R` (`Z_an`) | `H-gamma` Self-Cal `Delta R` | `Z_an` / `Z_boot` (Self-Cal) | Verdict |
|---|---:|---:|---:|---:|---|
| All unique wing galaxies | 102 (88) | `+0.03365 +/- 0.00741` (`+4.54`) | `+0.01012 +/- 0.00782` | `+1.30 / +1.04` | Null (LSF bias + 3 BLR AGN) |
| NLR only (no BLR AGN) | 98 (85) | `+0.03029 +/- 0.00744` (`+4.07`) | `+0.00613 +/- 0.00786` | `+0.78 / +0.66` | Null (`95% UL < +0.0215`) |
| `G235M` (`z = 2.9-5.2`) | 71 (61) | `+0.01829 +/- 0.00941` (`+1.94`) | `+0.00779 +/- 0.00985` | `+0.79 / +0.57` | Null |
| `G395M` (`z = 5.65-9.1`) | 22 (21) | `+0.05888 +/- 0.01221` (`+4.82`) | `+0.01273 +/- 0.01308` | `+0.97 / +0.67` | Null (blue-end LSF removed) |

For the `85` well-conditioned NLR galaxies (`R_core = 0.01965 +/- 0.00044`, `T_e ~ 15,200 K`), the 95% one-sided bound is `Delta R_NLR < +0.0215` (`R_wing < 0.041`, `R_wing/R_core < 2.09x`), limiting integrated direct-`T_e` bias at median `f_wing = 0.11` to `|Delta T_e/T_e| < 4-5%` (`|Delta log(O/H)| < 0.05 dex`). Zero (`0/15`) multi-exposure wing groups and zero (`0/98`) NLR galaxies exceed `3 sigma` post-calibration. Only two unreplicated Type-1 BLR AGN / LRD outliers survive LSF calibration (`top10_audit.csv`): `DeepDive-51909` (`z=4.6258`, `Delta chi2 = 9.81` / `+3.13 sigma` after free-BLR `H-gamma` transfer) and `fresco-275627` (`z=7.1877`, `Delta chi2 = 8.15` / `+2.85 sigma`, global `p_AR1 = 0.156`).

## Discussion

Differential NIRSpec MSA line-ratio studies comparing `4363 A` and `5007 A` must anchor the blue-end LSF locally on `H-gamma` to avoid false `+4 sigma` wing artifacts from shutter-illumination dispersion. Heavy blank-window null tails (`p99 Delta chi2 = 92.1`) further show that single-pixel LOO jackknifes and multi-exposure checks are mandatory. High-resolution (`G235H`/`G395H`) repeat spectroscopy of `DeepDive-51909` and `fresco-275627` is needed to distinguish ultra-dense inner-NLR gas (`n_e ~ 10^6-10^7 cm^-3`) from residual non-Gaussian BLR `H-gamma` or optical `Fe II` blending.
