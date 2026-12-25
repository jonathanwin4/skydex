---
id: fermi-lat-lattice-blind-pulsar-survey
name: "Fermi-LAT Lattice-Based Blind Gamma-Ray Pulsar Survey (80 Unassociated 4FGL-DR4 Sources)"
short_description: "18.4-yr Fermi-LAT lattice pulsar survey (80 4FGL-DR4 sources): blind 595 Hz PSR J2051+50 recovery & 79-source null"
claim: "An 18.4-year (959 weekly Pass 8 FT1 files, 215.8M events; 0.331 us median barycentering parity vs PINT) first-principles implementation of the integer-rotation-count lattice blind pulsar search (Pook-Kolb et al., PRL 137, 211201, 2026; arXiv:2611.26425) reproduces Table II G6K sieve parity (db_size = 318,199, ||v||_min = 0.09998), blindly recovers PSR J1622-7204 (260.896208019 Hz, 0.3 arcsec offset), Geminga (5/5), and PSR J0030+0451 (5/5 at 2f) with 0/20 time-jittered Poisson false positives (max H_oos = 41.82 vs gate 68), and sweeps 80 unassociated pulsar-like 4FGL-DR4 sources across 9,600 trials (2.70 billion physical timing models)—blindly rediscovering the 594.976644171 Hz (1.681 ms) Galactic-plane MSP 4FGL J2051.7+5051 (PSR J2051+50; Deneva et al. 2024) on 31/40 high-energy caustic trials (H_full = 435.88, p ~ 10^-76, split-half r = +0.880, off-source H = 1.20/3.23) where standard weights scored 0/140, rejecting two 3-yr young-pulsar noise peaks upon 18.4-yr vetting, and establishing calibrated isolated-pulsar null bounds across the remaining 79 sources."
claim_type: archival survey
kind: gamma-ray-pulsar-blind-survey
uat:
  - "Gamma-ray astronomy"
  - "Gamma-ray sources"
  - "Millisecond pulsars"
  - "Pulsar timing method"
moving: false
discoverer: "Brian Jordan (@bcjordan)"
discovered_date: "2026-12-22"
viewer: figure
images:
  figure: findings/assets/fermi-lat-lattice-blind-pulsar-survey/j2051_blind_recovery_vetting.webp
  figure_caption: "Blind 18.4-yr lattice recovery of 4FGL J2051.7+5051 (PSR J2051+50, 595.0 Hz): folded profile (H=435.9), split-half (r=0.88), phaseogram, and vetting."
  crosshair: false
  scale_label: "80 unassociated 4FGL-DR4 sources over 18.4 yr of Fermi-LAT Pass 8 data"
  cutout_label: "4FGL J2051.7+5051 blind recovery, calibration, known controls, and rejected noise peaks"
  cutouts:
    - src: findings/assets/fermi-lat-lattice-blind-pulsar-survey/j2051_blind_recovery_vetting.webp
      label: "Blind 18.4-yr recovery of 4FGL J2051.7+5051 (PSR J2051+50, 594.976644171 Hz, H_full=435.9, 31/40 high-energy caustic trials)"
    - src: findings/assets/fermi-lat-lattice-blind-pulsar-survey/survey_null_calibration_and_distribution.webp
      label: "20-trial Poisson null calibration (0/20 FPs, max H_oos=41.8) and 80-source unassociated 4FGL-DR4 survey distribution"
    - src: findings/assets/fermi-lat-lattice-blind-pulsar-survey/ctrl_j1622_7204_blind_recovery.webp
      label: "Blind benchmark recovery of PSR J1622-7204 (260.896208019 Hz, 0.3 arcsec offset, H_full=178.8 without proper motion)"
    - src: findings/assets/fermi-lat-lattice-blind-pulsar-survey/ctrl_geminga_j0030_blind_recovery.webp
      label: "5/5 blind high-energy caustic recoveries of Geminga (4.218 Hz, H_2000=3813) and PSR J0030+0451 (2f=411.1 Hz, H_2000=3625)"
    - src: findings/assets/fermi-lat-lattice-blind-pulsar-survey/vet_4fgl_j1603_rejected.webp
      label: "Rejected 3-yr noise peak 4FGL J1603.3-6010: collapses on full 18.4-yr span (H_full=9.5, split-half r=0.04)"
    - src: findings/assets/fermi-lat-lattice-blind-pulsar-survey/vet_4fgl_j1830_rejected.webp
      label: "Rejected 3-yr noise peak 4FGL J1830.8-3132: collapses on full 18.4-yr span (H_full=8.5, unphysical +12.4', +21.9' offset)"
coords: null
identifiers:
  - "4FGL J2051.7+5051"
  - "PSR J2051+50"
summary_rows:
  - label: G6K & PINT parity
    value: "db=318,199 · 0.331 us median"
    dim: "Exact arXiv:2611.26425 Table II sieve match (||v||_min=0.09998); DE440+FT2 RMS=10.425 us vs PINT"
  - label: blind controls
    value: "J1622 (1/160) · Geminga & J0030 (5/5)"
    dim: "J1622-7204 to 10 digits & 0.3\"; J1836+5925 broad-profile limit (0/25); 0/20 Poisson nulls (max H_oos=41.82)"
  - label: 80-source sweep
    value: "9,600 trials · 2.70B physical models"
    dim: "Wave 1 (30 sources x 200 trials) + Wave 2 (50 sources x 72 trials) over 18.4 yr (959 Pass 8 weeks)"
  - label: blind rediscovery
    value: "4FGL J2051.7+5051 (PSR J2051+50)"
    dim: "594.976644171 Hz (1.681 ms), 31/40 MSP_HIGHE vs 0/140 MSP_STD; H_full=435.88 (p~10^-76), r=+0.880"
  - label: vetting & null bound
    value: "2 rejected · 79 null (<4.56% 95% CP)"
    dim: "J1603.3-6010 (H_full=9.49) & J1830.8-3132 (H_full=8.55) rejected; 77 non-triggered max H_oos=64.82"
reproduce:
  command: "python3 findings/code/fermi-lat-lattice-blind-pulsar-survey/reproduce.py"
  files:
    - path: findings/code/fermi-lat-lattice-blind-pulsar-survey/reproduce.py
      label: Pure-stdlib verification script checking lattice Gram identity, parity, controls, nulls, vetting, and 80-source totals (--plot regenerates calibration figure)
    - path: findings/code/fermi-lat-lattice-blind-pulsar-survey/survey_80_targets.csv
      label: Complete 80-source unassociated 4FGL-DR4 blind lattice survey table with per-mode trials, physical model counts, and max H_oos / H_1000
    - path: findings/code/fermi-lat-lattice-blind-pulsar-survey/j2051_31_blind_trials.csv
      label: All 31 independent blind MSP_HIGHE lattice recoveries of 4FGL J2051.7+5051 showing 12-digit frequency stability
    - path: findings/code/fermi-lat-lattice-blind-pulsar-survey/controls_and_calibration.json
      label: Synthetic parity, G6K Table II parity, PINT barycentering check, 4 real-photon controls, and 20-trial Poisson null calibration
    - path: findings/code/fermi-lat-lattice-blind-pulsar-survey/vetted_candidates.json
      label: Full 18.4-yr coherent refinement, split-half, energy-band, and off-source vetting metrics for PSR J1622-7204 and all 3 survey threshold crossings
  repo: null
  data_inputs: "Public NASA HEASARC Fermi-LAT Pass 8 weekly FT1 files (w009-w968, 959 files, MJD 54682-61396), lat_spacecraft_merged.fits (FT2), 4FGL-DR4 (gll_psc_v35.fit), 3PC (3PC_Catalog+SEDs_20230803.fits), and JPL DE440 ephemeris."
credit:
  observed_by: "NASA Fermi-LAT Collaboration (public Pass 8 archive via HEASARC / FSSC)"
  measured_by: "Brian Jordan (@bcjordan)"
  found_by: "Brian Jordan (@bcjordan)"
data:
  survey: "Fermi-LAT Pass 8 18.4-year blind lattice gamma-ray pulsar survey (4FGL-DR4 unassociated sources)"
  release: "HEASARC weekly FT1 w009-w968 (MJD 54682-61396), merged FT2, 4FGL-DR4 gll_psc_v35.fit, 3PC catalog"
  usage_rules: "All Fermi-LAT weekly photon/spacecraft files and 4FGL-DR4 / 3PC catalogs are public non-embargoed NASA HEASARC archive products."
known_check:
  date: "2026-12-22"
  sources:
    - "Fermi-LAT 4FGL-DR4 catalog (gll_psc_v35.fit; 7,195 sources; strictly unassociated selection)"
    - "Fermi-LAT Third Pulsar Catalog (3PC_Catalog+SEDs_20230803.fits; 294 gamma-ray pulsars, >0.15 deg exclusion)"
    - "ATNF Pulsar Catalogue & post-3PC Fermi radio follow-up literature (Deneva et al. 2024, ApJS)"
  result: "4FGL J2051.7+5051 is strictly unassociated in 4FGL-DR4 and absent from 3PC, but cross-matches to the 1.681 ms isolated radio MSP PSR J2051+50 discovered by Deneva et al. (2024); its 31/40 blind gamma-ray recovery validates the high-energy caustic lattice extension, while the other 79 sources yield 0 confirmed isolated pulsars."
reported_to: "not yet"
---

## Plain-language summary
Finding rapidly spinning gamma-ray pulsars directly in sparse Fermi-LAT photon streams normally requires prohibitive blind Fourier searches over billions of spin-frequency and sky-position trials. Using a recent shortest-vector lattice algorithm across 18.4 years of public Fermi-LAT data, we searched 80 unassociated gamma-ray sources—blindly rediscovering the 595-rotations-per-second Galactic-plane millisecond pulsar `PSR J2051+50` (`4FGL J2051.7+5051`) via high-energy photon selection where standard weighting missed it, while placing calibrated upper limits on the remaining 79 sources.

## Introduction
Pook-Kolb et al. (*Phys. Rev. Lett.* 137, 211201, 2026; `arXiv:2611.26425`) showed that marginalizing Gaussian pulse-phase likelihoods over linear timing parameters maps a full-span blind gamma-ray pulsar search onto a Shortest Vector Problem (SVP) in an `n = 80` integer-rotation-count lattice. We built an independent first-principles implementation of this lattice engine, paired standard weight-ranked subsets (`MSP_STD`) with a high-energy caustic photon pool (`MSP_HIGHE`) to overcome broad-profile sieve cutoffs, and executed a calibrated blind survey across 80 unassociated pulsar-like `4FGL-DR4` sources.

## Methods
We processed all 959 public HEASARC Pass 8 weekly FT1 files (`w009–w968`, MJD `54682–61396`, `215.8M` total events, `35.1M` `SOURCE` `E >= 100 MeV` `ZENITH <= 90 deg` events, zero file errors) and `lat_spacecraft_merged.fits` (`16.3M` rows). Anchoring `SC_POSITION` to the Fermi FT2 bin `START` eliminated a `135.2 us` midpoint lag and achieved `0.331 us` median (`10.425 us` RMS, `20.546 us` max) `DE440` barycentering parity against `PINT` across 100 real `PSR J1622-7204` photons. For each 80-photon trial, the marginalized Gram matrix and Cholesky factor are formed at 100-digit `mpmath` precision, scaled by `10^30`, reduced with 300-bit MPFR `fpylll` LLL + BKZ-20, and sieved via `G6K` `pump_up` (`db_size_factor = 4.5`, reproducing `arXiv:2611.26425` Table II `db_size = 318,199` and `||v||_min = 0.09998` to 5 digits). Every physical solution is scored with an out-of-sample weighted H-test (`H_oos`) strictly excluding the 80 lattice photons, lowering the 20-trial time-jittered Poisson null ceiling from a self-aligned `H_1000 = 101.29` down to `H_oos = 41.82` (median `34.67`) against our `H_oos >= 68` discovery gate. From 121 clean unassociated `4FGL-DR4` pulsar-like sources (`Signif_Avg >= 10`, spectral curvature `>= 3`, `Variability_Index < 25`, `r95 <= 4.8'`, `> 0.15 deg` from all `3PC`/known pulsars), we swept the top 30 with 200 trials each (`140 MSP_STD + 40 MSP_HIGHE + 20 YOUNG_3YR`) and ranks 31–80 with 72 trials each (`36 MSP_STD + 36 MSP_HIGHE`).

## Results
All benchmark controls passed: `PSR J1622-7204` was recovered blindly from the nominal `4FGL J1622.2-7202` position (`1/160` trials, matching the published `~1%` rate) at `f = 260.896208019 Hz` (10-digit match), `0.3"` offset, `H_oos = 86.11`, and `H_full = 178.82` (`292.26` with proper motion). High-energy caustic selection boosted blind recovery from `0%` to `100%` (`5/5`) on both `Geminga` (`4.217545981 Hz`, `H_oos = 1,820.8–1,947.4`) and `PSR J0030+0451` (`2f = 411.061398025 Hz`, `H_oos = 524.4–601.6`), while the broad-profile control `PSR J1836+5925` remained honestly undetectable (`0/25`, `max H_oos = 37.84`, true norm `||v|| >= 1.86 > 1.45`). Across the 80 unassociated sources (`9,600` trials, `2,702,038,905` physical timing models), 3 sources crossed `H_oos >= 68`:

| Target / Control | Mode & Hits | Blind `H_oos` | Full 18.4-yr `H_full` | Split-Half `H_1 / H_2` (`r`) | Off-Source (`+0.5°` RA/DEC) | Outcome |
|---|---|---:|---:|---:|---:|---|
| `PSR J1622-7204` (control) | `MSP_STD` (`1/160`) | `86.11` | `178.82` (`292.3` w/ PM) | `84.1 / 96.6` | — | Benchmark PASS (`0.3"` offset) |
| `4FGL J2051.7+5051` (`PSR J2051+50`) | `MSP_HIGHE` (`31/40`; `0/140` `STD`) | `277.72` | **`435.88`** (`459.7` `>=1 GeV`) | **`189.8 / 244.8`** (`+0.880`) | `1.20 / 3.23` | **CONFIRMED** (`594.976644171 Hz`) |
| `4FGL J1603.3-6010` | `YOUNG_3YR` (`1/20`) | `68.45` | `9.49` | `0.9 / 15.1` (`+0.038`) | `3.41 / 0.31` | **REJECTED** (noise collapse) |
| `4FGL J1830.8-3132` | `YOUNG_3YR` (`1/20`) | `72.65` | `8.55` | `3.3 / 8.9` (`+0.214`) | `0.93 / 0.82` | **REJECTED** (noise, `+12.4', +21.9'` off) |
| 77 non-triggered sources | `MSP_STD` + `MSP_HIGHE` | `<= 64.82` | — | — | — | Calibrated null (`0/79` novel) |

All 31 blind `MSP_HIGHE` hits on `4FGL J2051.7+5051` converged to the same 12-digit spin frequency (`594.9766441704–594.9766441706 Hz`, `fdot = -2.3126e-15 Hz/s`, `RA = 312.906024 deg`, `DEC = +50.848432 deg`, `b = +4.1 deg`), independently rediscovering the post-3PC isolated radio MSP `PSR J2051+50` (Deneva et al. 2024) strictly from raw LAT photons.

## Discussion
The `31/40` vs `0/140` contrast on `4FGL J2051.7+5051` demonstrates that selecting the top high-energy photons dramatically lowers the Galactic-plane diffuse background and sharpens magnetospheric caustics enough to bring `~600 Hz` MSPs well inside G6K's sieve radius. Our calibrated null across the other 79 sources (`< 4.56%` two-sided 95% Clopper-Pearson upper bound; `< 3.72%` one-sided) constrains only bright isolated pulsars with narrow high-energy duty cycles (`||v|| <= 1.45`) and zero binary orbital modulation; spider/binary MSPs, broad-profile pulsars like `PSR J1836+5925`, and glitching young pulsars remain open. Extending `MSP_HIGHE` lattice trials with deeper optical/X-ray counterpart positions (collapsing the sky prior) and orbital-acceleration dimensions provides the decisive next test for the remaining unassociated `4FGL-DR4` pulsar candidates.
