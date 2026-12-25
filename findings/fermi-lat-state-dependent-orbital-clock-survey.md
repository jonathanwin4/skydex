---
id: fermi-lat-state-dependent-orbital-clock-survey
name: "Fermi-LAT State-Dependent Gamma-Ray Orbital Clock Survey (128 Galactic-Plane 4FGL-DR4 Sources)"
short_description: "16-yr Fermi-LAT state-dependent orbital search (128 Galactic 4FGL-DR4 sources): 3/3 binaries pass, 0 new clocks"
claim: "A 16-year (831 weeks, 174 GB streamed Pass 8 FT1/FT2) GPU Taylor-FFT probability-weighted search for state-dependent gamma-ray orbital modulation (P = 2.0-40.0 d, >1 GeV split by disjoint 0.3-1.0 GeV 180-day flux states) across the 128 brightest clean unassociated Galactic-plane (|b| < 5 deg) 4FGL-DR4 point sources blindly recovers 3/3 known gamma-ray binaries within <= 0.11 independent frequency bins—including an out-of-sample zero-free-parameter weeks 634-841 forecast validation of LS I +61 303's -0.431-cycle (~155 deg) bright-vs-faint orbital phase flip (TS_holdout = +18.71, dTS_holdout = +7.91)—achieves 4.8e-9 FP64 parity against direct CPU sums (8,447x speedup), and yields an honest calibrated null of 0/128 sources exceeding the conservative 999-family block-resampled FWER p <= 0.008 thresholds (TS_two >= 100.72, dTS >= 85.78, TS_stat >= 60.68), with all 15 deep-checked training peaks collapsing in the frozen holdout (top-10 median TS_holdout = -7.57; two-sided 95% Clopper-Pearson upper bound <2.84% above the bright-stratum sensitivity floor)."
claim_type: archival survey
kind: gamma-ray-timing-survey-null
uat:
  - "Gamma-ray astronomy"
  - "Gamma-ray sources"
  - "High mass x-ray binary stars"
  - "Compact binary stars"
moving: false
discoverer: "Brian Jordan (@bcjordan)"
discovered_date: "2026-12-22"
viewer: figure
images:
  figure: findings/assets/fermi-lat-state-dependent-orbital-clock-survey/targets_and_holdout_validation.webp
  figure_caption: "Top: Alias-vetoed two-state vs stationary TS across 128 Galactic-plane 4FGL-DR4 sources and weeks 634-841 holdout check for top 15 peaks. Bottom: Training and frozen holdout folded >1 GeV profiles for Ranks 1-4 showing complete holdout collapse."
  crosshair: false
  scale_label: "128 unassociated |b| < 5 deg 4FGL-DR4 sources over 831 Fermi-LAT weeks"
  cutout_label: "128-target scan, holdout validation, and 3/3 positive binary controls"
  cutouts:
    - src: findings/assets/fermi-lat-state-dependent-orbital-clock-survey/targets_and_holdout_validation.webp
      label: "128 Galactic-plane 4FGL-DR4 sources, zero-free-parameter weeks 634-841 holdout check, and Ranks 1-4 profiles"
    - src: findings/assets/fermi-lat-state-dependent-orbital-clock-survey/controls_recovery.webp
      label: "Blind recovery of LS 5039, LS I +61 303 (-0.431-cycle phase flip validated in holdout), and 1FGL J1018.6-5856"
coords: null
identifiers: []
summary_rows:
  - label: positive controls
    value: "3/3 gamma-ray binaries pass (<=0.11 bin)"
    dim: "LS I +61 303 Δφ=-0.431 phase flip validated in frozen holdout (TS=+18.71, ΔTS=+7.91)"
  - label: null calibration
    value: "999 block + 501 red-noise families"
    dim: "FWER p<=0.008 gates TS_two=100.72, ΔTS=85.78, TS_stat=60.68; 0/32 displaced & 0/128 steady FPs"
  - label: injection completeness
    value: "1,680 phase-flipping injections"
    dim: "85.7% binary stratum (LS 5039 W2=3,452); top unassoc 57.1% two-state vs 3.6% stationary (16x)"
  - label: 128-source survey
    value: "0 / 128 exceed FWER · 0 holdout passes"
    dim: "Max TS_two=73.31, ΔTS=63.71, TS_stat=43.57; top-10 holdout median TS=-7.57"
  - label: calibrated bound
    value: "<2.84% (two-sided 95% CP, 0/128)"
    dim: "Applies above bright-stratum sensitivity floor (W2_hi ~ 600-835); 122/128 holdout-eligible"
reproduce:
  command: "python3 findings/code/fermi-lat-state-dependent-orbital-clock-survey/reproduce.py"
  files:
    - path: findings/code/fermi-lat-state-dependent-orbital-clock-survey/reproduce.py
      label: Offline verification script asserting all controls, parity, null bounds, injections, and 128-target results
    - path: findings/code/fermi-lat-state-dependent-orbital-clock-survey/controls_and_calibration.json
      label: 3/3 binary controls, GPU/CPU parity, 1,500-family null calibration, and 1,008 target-stratum injections
    - path: findings/code/fermi-lat-state-dependent-orbital-clock-survey/binary_adequacy_injections.json
      label: 672 adequately sampled binary (LS 5039) and top-unassociated (J1823.3-1340) injection trials
    - path: findings/code/fermi-lat-state-dependent-orbital-clock-survey/survey_128_targets.csv
      label: Full 128-target Galactic-plane 4FGL-DR4 scan table (TS_two, dTS, TS_stat, FWER p-values, holdout flags)
    - path: findings/code/fermi-lat-state-dependent-orbital-clock-survey/deep_checks_15.json
      label: Exact nonlinear FP64 Poisson refits and frozen weeks 634-841 holdout forecasts for top 15 targets
  repo: null
  data_inputs: "Public NASA HEASARC / FSSC Fermi-LAT Pass 8 weekly FT1 (P305) & FT2 (P310) files (weeks 010-841, skipping missing week 512), 4FGL-DR4 (gll_psc_v35.fit), gll_iem_v07.fits, iso_P8R3_SOURCE_V3_v1.txt, and Pass 8 CALDB IRFs."
credit:
  observed_by: "NASA Fermi-LAT Collaboration (public Pass 8 archive via HEASARC / FSSC)"
  measured_by: "Brian Jordan (@bcjordan)"
  found_by: "Brian Jordan (@bcjordan)"
data:
  survey: "Fermi-LAT Pass 8 16-year Galactic-plane timing survey (4FGL-DR4 unassociated sources)"
  release: "FSSC weekly FT1/FT2 weeks 010-841 (P305/P310), 4FGL-DR4 gll_psc_v35.fit, Pass 8 CALDB"
  usage_rules: "All Fermi-LAT weekly photon/spacecraft files, 4FGL-DR4 catalogs, diffuse templates, and IRFs are public non-embargoed archive products."
known_check:
  date: "2026-12-22"
  sources:
    - "4FGL-DR4 catalog (gll_psc_v35.fit; 1,380 |b|<5 deg sources, 641 associated/extended excluded)"
    - "Ackermann et al. (2013), Massi & Jaron (2013), Xing et al. (2017), Chernyakova et al. (2023)"
    - "Corbet et al. (2019-2024) Fermi-LAT gamma-ray binary periodic surveys"
  result: "All 3 benchmark gamma-ray binaries recovered blindly; LS I +61 303 super-orbital phase flip validated out-of-sample in weeks 634-841; 0 new state-dependent or stationary orbital clocks found among 128 unassociated Galactic-plane 4FGL-DR4 sources."
reported_to: "not yet"
---

## Plain-language summary
Gamma-ray binaries like `LS I +61°303` can flip the orbital phase of their high-energy gamma-ray emission depending on long-term accretion or stellar-wind states, which partially cancels out ordinary constant-phase period searches. Searching 16 years of public Fermi-LAT data across 128 bright unassociated Galactic-plane gamma-ray sources with a state-splitting orbital clock detector blindly validates `LS I +61°303`'s opposing phase flip in independent holdout years while establishing a clean calibrated null for new phase-switching binaries.

## Introduction
Traditional stationary searches for periodic gamma-ray binaries lose power whenever a system's orbital light curve shifts phase between bright and faint long-term states, as observed above 1 GeV across `LS I +61°303`'s 1,667-day super-orbital cycle. We built a probability-weighted two-state GPU timing survey across 16 years of Pass 8 Fermi-LAT observations to search unassociated Galactic-plane `4FGL-DR4` point sources for hidden state-dependent or stationary orbital clocks over `P = 2.0–40.0 d`.

## Methods
From 1,380 `4FGL-DR4` sources at `|b| < 5°`, we excluded 641 associated or extended sources, 273 flagged sources (`Flags` bits 0 or 5), and 7 sources near bright neighbors or the Galactic Center core, freezing the top 128 of 459 clean unassociated targets by `Signif_Avg` (`42.77` down to `8.22`). Across 831 complete Pass 8 weeks (`w010–w841`, skipping missing week `512`; `174 GB` streamed, `~133M` 3.0° ROI photons, zero duplicate event pairs), we froze a strict disjoint split between training (`w010–w633`, `4,368 d`) and holdout (`w634–w841`, `1,456 d`), computing Kerr (2011) photon weights and hourly spectrum-weighted exposures from `4FGL-DR4`, `gll_iem_v07`, `iso_P8R3_SOURCE_V3_v1`, and Pass 8 CALDB IRFs (count predictions matched controls to `0.3%–1.7%`). Bright/faint 180-day states were assigned strictly from `0.3–1.0 GeV` flux and used to scan `1.0–300 GeV` over 10,376 frequencies via a Taylor-FFT normal-matrix engine (`4.80e-9` max relative FP64 parity vs direct CPU sums, `8,447x` speedup), calibrated with 999 45-day block-resampled 128-source null families, 501 parametric red-noise families, 128 steady-clock nulls, 32 displaced Galactic-plane sky controls, and 1,680 phase-switching injections (recomputing states inside every trial).

## Results
All three positive gamma-ray binary controls passed blindly within `<= 0.11` independent frequency bins (`LS 5039` `P = 3.9058 d`, `1FGL J1018.6-5856` `P = 16.5495 d`, `LS I +61°303` `0.3–1 GeV` `P = 26.4792 d` and `>1 GeV` super-orbital beat `26.9363 d`). Splitting `LS I +61°303` (`>1 GeV`) by its disjoint `0.3–1 GeV` states recovered a `Δφ = -0.431`-cycle (`~155°`) bright-vs-faint phase flip at `26.496 d` (`TS_two = 48.01`, `ΔTS = +20.11`) that forecast the frozen weeks `634–841` holdout with zero free parameters (`TS_holdout = +18.71`, `ΔTS_holdout = +7.91`). In the 128-source survey (`122/128` holdout-eligible, 3 precession-subharmonic aliases vetoed), `0/128` sources exceeded the conservative block-resampled FWER `p <= 0.008` thresholds (`TS_two >= 100.72`, `ΔTS >= 85.78`, `TS_stat >= 60.68`; observed maxima `73.31`, `63.71`, `43.57`), and every top training fluctuation collapsed in exact nonlinear FP64 refitting and frozen weeks `634–841` holdout validation (`top-10 median TS_holdout = -7.57`, `-5.65` across all 15 deep checks, `0` validated clocks).

| Control / Survey Metric | Training (`w010–633`) | Frozen Holdout (`w634–841`) | Verdict / Bound |
|---|---:|---:|---|
| `LS I +61°303` (`P = 26.496 d`) | `TS_2 = 48.0, ΔTS = +20.1` | `TS_2 = +18.7, ΔTS = +7.9` | Blind control PASS (`Δφ = -0.431` cyc) |
| `1FGL J1018.6-5856` (`P = 16.551 d`) | `TS_2 = 294.6, ΔTS = +2.0` | `TS_2 = +87.8, ΔTS = +1.2` | Blind control PASS (`0.024` bin err) |
| `LS 5039` (`P = 3.906 d`) | `TS_2 = 76.8, ΔTS = +9.8` | `TS_2 = +0.0, ΔTS = -5.3` | Blind control PASS (`0.056` bin err) |
| 128 unassociated `|b| < 5°` targets | `0/128` FWER `p <= 0.008` | `0/15` deep checks pass | Calibrated null (`< 2.84%` 95% CP bound) |

## Discussion
Injection calibration shows that our two-state engine achieves `85.7%` FWER completeness at `LS 5039` photon weights (`W_2 = 3,452`) and `57.1%` vs `3.6%` stationary (`16x` gain) for `pf = 60%, Δφ = 0.5` phase flips at the brightest unassociated target (`4FGL J1823.3-1340`, `W_2 = 835`), whereas photon statistics limit blind discovery below `W_2 ~ 300` (survey median `76.2`), so we do not extrapolate a population-wide binary fraction across faint sources. Six sources lacked both bright and faint states in the shorter holdout window, and periods outside `2–40 d` or shorter than 180-day state transitions remain open. Multi-wavelength X-ray/optical orbital periods from eROSITA, Gaia, and Rubin used as narrow-band priors on the highest-`W_2` unassociated `4FGL-DR4` sources will eliminate trials penalties and provide the decisive follow-up test.
