---
id: xmm-newton-intermittent-ulx-pulsation-survey
name: "XMM-Newton Intermittent ULX Spin Pulsation Survey (59 Off-Nuclear ULXs, 106 Visits)"
short_description: "XMM-Newton EPIC-pn intermittent ULX pulsation survey (59 ULXs, 106 visits, 6.71 Ms): 3/3 PULXs recovered, 0 new pulsars"
claim: "A barycentered, flare-cleaned GPU Viterbi ON/OFF search for intermittent and frequency-drifting spin pulsations (0.02-4.0 Hz) across 106 public XMM-Newton EPIC-pn visits (6.71 Ms) of 59 off-nuclear Walton et al. (2022) ULXs blindly recovers 3/3 known pulsating ULXs (NGC 7793 P13, M51 ULX-7, NGC 300 ULX1; 0.06%-0.35% period error), cleanly rejects the NGC 300 X-1 black-hole binary negative control, yields 0/58 Train and 0/48 Reserve detections above the frozen 1,300-null gate (S_vit >= 18.0; p_emp = 0.00154), falsifies the sole narrow-band Reserve coincidence (4XMM J223548.1-260129 in NGC 7314) via 10/15 arcsec PSF-core collapse, and establishes injection-calibrated 95% pulsed-fraction upper limits down to 6.1%-15.6% (persistent) and 9.9%-19.3% (25% duty cycle) with an exact one-sided 95% active-visit occurrence bound of <5.0% (<2.8% across all 106 visits) in this bright archival multi-visit sample."
claim_type: archival survey
kind: x-ray-timing-survey-null
uat:
  - "Ultraluminous x-ray sources"
  - "Neutron stars"
  - "Pulsars"
  - "X-ray binary stars"
moving: false
discoverer: "Brian Jordan (@bcjordan)"
discovered_date: "2026-12-22"
viewer: figure
images:
  figure: findings/assets/xmm-newton-intermittent-ulx-pulsation-survey/survey_overview.webp
  figure_caption: "Viterbi ON/OFF scores across 106 ULX visits vs background and frozen gate (18.0), Reserve replication p-values (NGC 7314 ULX falsified by PSF core), and PF95 upper limits."
  crosshair: false
  scale_label: "106 XMM-Newton EPIC-pn visits (6.71 Ms) across 59 off-nuclear ULXs"
  cutout_label: "Survey overview distributions and Phase 1 null/injection calibration"
  cutouts:
    - src: findings/assets/xmm-newton-intermittent-ulx-pulsation-survey/survey_overview.webp
      label: "106 EPIC-pn visits (59 ULXs): Viterbi scores, Reserve replication p-values, and calibrated PF95 limits"
    - src: findings/assets/xmm-newton-intermittent-ulx-pulsation-survey/calibration_nulls_and_injections.webp
      label: "1,300 white/red-noise null realizations (0 alias FPs) and 480 intermittent pulse injection completeness grid"
coords: null
identifiers: []
summary_rows:
  - label: positive controls
    value: "3/3 PULXs blind pass (5/5 visits)"
    dim: "NGC 7793 P13, M51 ULX-7, NGC 300 ULX1 (0.06%-0.35% err); NGC 300 X-1 WR+BH null"
  - label: null & injection cal
    value: "1,300 nulls · 480 injections"
    dim: "Gate S_vit >= 18.0 (1/1300 FP, 0 aliases); up to +75 pp gain over constant-freq baseline"
  - label: survey footprint
    value: "59 ULXs · 106 visits · 6.71 Ms"
    dim: "0/58 Train (max 11.37) & 0/48 Reserve (max 11.85) exceed gate; bkg max 12.62"
  - label: forensic refutation
    value: "4XMM J223548.1-260129 rejected"
    dim: "20\" S_nb 11.37/11.57 collapses to 0.86/3.13 inside 15\" PSF core; unbinned Z_1^2 null"
  - label: calibrated bounds
    value: "PF_95 down to 6.1% (DC=100%) / 9.9% (DC=25%)"
    dim: "14 ULXs <= 20% persistent; 95% active-visit bound <5.0% Train (<2.8% all 106 visits)"
reproduce:
  command: "python3 findings/code/xmm-newton-intermittent-ulx-pulsation-survey/reproduce.py"
  files:
    - path: findings/code/xmm-newton-intermittent-ulx-pulsation-survey/reproduce.py
      label: Offline verification script checking all counts, controls, nulls, injections, forensics, and bounds
    - path: findings/code/xmm-newton-intermittent-ulx-pulsation-survey/ulx_survey_master_table.csv
      label: Full 60-target Walton+22 multi-visit Train/Reserve scores, replication p-values, and PF95 upper limits
    - path: findings/code/xmm-newton-intermittent-ulx-pulsation-survey/controls_and_calibration.json
      label: PULX/BH controls, GPU/CPU parity, 1,300-null and 480-injection calibration, and NGC 7314 audit
  repo: null
  data_inputs: "Public HEASARC XMM-Newton PPS EPIC-pn event lists (*PIEVLI*.FTZ), 1-s orbit ephemerides (*ORBTSR*.FTZ), HEASARC xmmmaster TAP, and VizieR J/MNRAS/509/1587 (Walton et al. 2022)."
credit:
  observed_by: "ESA XMM-Newton mission (EPIC-pn public PPS archive via NASA HEASARC)"
  measured_by: "Brian Jordan (@bcjordan)"
  found_by: "Brian Jordan (@bcjordan)"
data:
  survey: "XMM-Newton EPIC-pn archival timing survey (Walton et al. 2022 ULX sample)"
  release: "HEASARC public rev0 PPS archive; VizieR J/MNRAS/509/1587"
  usage_rules: "All XMM-Newton EPIC-pn event lists, orbit files, and Walton et al. (2022) catalog rows are public non-embargoed archive products."
known_check:
  date: "2026-12-22"
  sources:
    - "Walton et al. (2022, MNRAS 509, 1587; VizieR J/MNRAS/509/1587)"
    - "Published PULX catalog (10 known PULXs/NS ULXs excluded within 45 arcsec)"
    - "HEASARC xmmmaster TAP & SIMBAD/Gaia DR3 (for NGC 7314 ULX forensic audit)"
  result: "10 known PULXs excluded prior to target freeze; 3/3 benchmark PULXs recovered blindly in Phase 1; 0 new ULX pulsars detected across 59 swept off-nuclear targets."
reported_to: "not yet"
---

## Plain-language summary
Ultraluminous X-ray sources (ULXs) are extraordinarily bright off-nuclear X-ray binaries powered by super-Eddington accretion, and a growing subset are known to host spinning neutron stars whose X-ray pulsations turn on intermittently and drift in frequency. Across 6.71 megaseconds of archival XMM-Newton observations covering 59 bright off-nuclear ULXs, a frequency-tracking ON/OFF pulsation search blindly recovers all three benchmark pulsating ULXs yet finds zero new pulsars, placing tight upper limits on both persistent and bursty intermittent pulsations.

## Introduction
Because orbital Doppler shifts and strong accretion torques cause pulsating ULXs (PULXs) to drift across Fourier frequency bins while switching pulsations on and off within single exposures, standard stationary FFT searches lose substantial sensitivity to intermittent neutron-star spins. We conducted a pre-registered, multi-visit XMM-Newton EPIC-pn archival search designed specifically to track bounded frequency drifts and partial-visit duty cycles across bright off-nuclear ULXs from the Walton et al. (2022) multi-mission catalog.

## Methods
From 1,843 Walton et al. (2022) rows cross-matched with 12,075 public HEASARC `xmmmaster` EPIC-pn observations (`pn_time >= 10 ks`, off-axis `< 11'`), we excluded 10 known PULXs (`<= 45"`), 253 nuclear sources (`< 15"`), 973 non-4XMM rows, 71 duplicates/confused beams, and 274 single-epoch targets, freezing the top 60 of 262 clean multi-visit ULXs partitioned into earlier Train and latest Reserve visits before inspecting timing products. Photon arrival times and CCD GTIs were barycentered to Solar System Barycenter TDB using JPL DE440s and 1-second XMM-Newton spacecraft orbit ephemerides, flare-cleaned, and searched over `0.02–4.0 Hz` via 2,048 s segmented cuFFT, notched-median red-noise whitening, and a `±1`-bin frequency-tracking Viterbi ON/OFF dynamic program (`>= 3` ON segments, `>= 6,144 s` live exposure) verified to bit-exact FP64 GPU/CPU parity (`10.94x` speedup). Calibration over 1,000 white-noise and 300 frame-quantized red-noise realizations with real XMM GTIs produced zero frame-time alias false positives and fixed the confirmatory gate at `S_vit >= 18.0` (`1/1,300` exceedances, `p_emp = 0.00154`), while 480 frame-integrated intermittent pulse injections demonstrated up to `+75` percentage points higher completeness (`95%` vs `20%` at `PF = 30%`, `DC = 75%`) than a constant-frequency baseline.

## Results
All three positive PULX controls passed blindly within `0.06%–0.35%` period error (NGC 7793 P13 `S_vit = 147.65, 51.11`; M51 ULX-7 `S_vit = 32.61`; NGC 300 ULX1 `S_vit = 4,611.2, 2,961.8`), while the NGC 300 X-1 WR+black-hole negative control remained null (`S_vit = 12.11, 9.03`). Across 59 swept ULXs and 106 valid visits (`6.708 Ms` total), `0/58` Train visits (`max S_vit = 11.37`, median `7.66`) and `0/48` Reserve visits (`max S_vit = 11.85`, median `6.78`) reached `S_vit >= 18.0`, matching 106 off-source background regions (`max 12.62`, median `6.80`). The sole narrow-band `±2%` Reserve replication coincidence (`4XMM J223548.1-260129` in NGC 7314, `rep_p = 0.001`) collapsed inside the clean PSF core across a 5-visit forensic audit (`20"` `S_nb = 11.37 / 11.57` dropping to `0.86 / 3.13` at `15"` and `2.67 / 2.39` at `10"`, with null unbinned `Z_1^2`), rejecting it as an outer-annulus noise coincidence.

| Subset / Stratum | Detections / Valid | One-Sided 95% CP Bound | Sensitivity Scope |
|---|---:|---:|---|
| Frozen Train visits | `0 / 58` | `< 5.03%` | Active-visit fraction (`0.02–4.0 Hz`, `DC >= 25%`) |
| Combined Train + Reserve visits | `0 / 106` | `< 2.79%` | Per-visit active fraction (paired visits not independent) |
| Ultra-deep ULXs (`PF_95(100%) <= 20%`) | `0 / 14` | `< 19.3%` | Best `PF_95 = 6.1%–15.6%` (e.g., NGC 1313 X-1, Holmberg II X-1) |
| Ultra-deep intermittent (`PF_95(50%) <= 30%`) | `0 / 15` | `< 18.1%` | Best `25%` duty-cycle limits `9.9%–19.3%` |

## Discussion
Because targets were rank-selected by expected EPIC-pn counts after removing 10 known PULXs, these bounds characterize this bright multi-visit archival sample rather than an unbiased volume-limited ULX population; one target (`4XMM J031747.4-663009`) and 13 individual visits failed minimum GTI/count thresholds and were recorded as skipped in `ulx_survey_master_table.csv`. Pulsations shorter than `6 ks`, faster than `4 Hz`, drifting faster than `|fdot| ~ 3e-7 Hz/s`, or fainter than `PF ~ 6–15%` remain unconstrained. Deeper stacked multi-observatory XMM-Newton + NuSTAR + NICER timing campaigns targeting rare active epochs in the brightest constrained ULXs (`NGC 1313 X-1`, `Holmberg II X-1`, `NGC 4559 X-7`, `NGC 5408 X-1`) provide the decisive next test.
