---
id: ligo-o4c-s251112cm-pbh-eccentric-survey
name: "LIGO O4c S251112cm Forensic Audit & Combined O4a–O4c Sub-Solar PBH and Eccentric/Precessing BBH Survey"
short_description: "O4c audit of S251112cm (~2σ marginal, glitch-free) + 4,505–4,545 hr O4a–O4c PBH (f_PBH < 0.78%) & eccentric BBH limits"
subtitle: "S251112cm FP64 audit (M_c = 0.2759 M_sun, SNR = 9.66, ~2σ) · 4,505 hr PBH (f_PBH < 0.78%) · 4,545 hr Ecc/Prec (R_90 < 0.47)"
claim: "An independent multi-stage GPU zoom (1.355M templates) and exact FP64 (complex128) 4,096 Hz forensic audit of public O4c GraceDB sub-solar candidate S251112cm recovers a clean, glitch-free, coherent chirp at GPS 1446995943.3624 (M_c = 0.275892 M_sun, SNR_net(HL) = 9.66, net RWSNR = 9.52, Δt_HL = -1.46 ms, 16-band Allen χ²_r = 1.12/0.99, coherent disjoint octaves 50–150, 150–400, and 400–1500 Hz), yet confirms it remains marginal (~2σ trials-corrected, below 5σ discovery threshold; p_null ≈ 4.3% at MBTA FAR = 0.161 yr^-1 and noise-dominated below 50 Hz). Full-archive dual-engine matched-filter sweeps of 2,964 coincident O4c_4KHZ_R1 pairs (2,327.68 hr PBH / 2,393.93 hr eccentric & precessing BBH) blindly recover 26 confirmed GWTC O4c mergers with zero surviving uncataloged mergers across 318.64 yr and 682.73 yr of empirical time slides, tightening combined O4a+O4b+O4c (4,505.37 hr / 4,544.53 hr) 90% C.L. upper limits to f_PBH < 0.78%–11.54% (1.15–0.25 M_sun) and missed eccentric/precessing BBH rates to R_90 < 0.47–4.49 Gpc^-3 yr^-1."
claim_type: null-result
status: candidate
kind: gravitational-wave-search-and-audit
hunt: public-igwn-missed-bbh-mergers
uat:
  - "Primordial black holes"
  - "Gravitational wave sources"
  - "Gravitational wave astronomy"
  - "Dark matter"
  - "LIGO"
moving: false
discoverer: "Brian Jordan (@bcjordan)"
discovered_date: "2026-12-22"
viewer: figure
images:
  figure: findings/assets/ligo-o4c-s251112cm-pbh-eccentric-survey/figure.webp
  figure_caption: "(a) S251112cm FP64 chirp-mass profile (M_c = 0.275892 M_sun, net SNR = 9.66, ~2σ marginal). (b) Disjoint frequency-octave SNR (coherent above 50 Hz; noise in 20–50 Hz). (c) Combined O4a–O4c (4,505.4 hr) 90% C.L. f_PBH exclusion (< 11.54% to < 0.78%). (d) Combined O4a–O4c (4,544.5 hr) 90% C.L. missed eccentric/precessing BBH rate limits R_90."
  crosshair: false
  scale_label: "LIGO O4c S251112cm audit and combined O4a+O4b+O4c sub-solar PBH & eccentric/precessing BBH bounds"
  cutout_label: "S251112cm FP64 traces, H1/L1/V1 Q-transforms, O4c time-slide backgrounds, and 60 Hz veto"
  cutouts:
    - src: findings/assets/ligo-o4c-s251112cm-pbh-eccentric-survey/s251112cm_mf_chi2.webp
      label: "S251112cm FP64 [28, 1800] Hz matched-filter |SNR(t)| trace, 16-band Allen χ²_r, M_c profile, and disjoint octaves"
    - src: findings/assets/ligo-o4c-s251112cm-pbh-eccentric-survey/s251112cm_qtransform.webp
      label: "S251112cm H1, L1, and V1 whitened strain and Q=8 / Q=48 spectrograms confirming glitch-free stationary background"
    - src: findings/assets/ligo-o4c-s251112cm-pbh-eccentric-survey/o4c_timeslides.webp
      label: "O4c empirical time-slide cumulative rate distributions (318.6 yr PBH & 682.7 yr eccentric/precessing BBH)"
    - src: findings/assets/ligo-o4c-s251112cm-pbh-eccentric-survey/o4c_unmatched01_veto.webp
      label: "Loudest unmatched O4c trigger (GPS 1440386153.352, rw = 10.75) vetoed as persistent L1 60 Hz AC mains line"
coords: null
identifiers:
  - "S251112cm"
  - "GW250813_021200-v1"
  - "GW250331_013448-v1"
  - "GW251116_232221-v1"
  - "GW251014_113323-v1"
  - "GW250830_102418-v1"
  - "GW251117_213833-v1"
summary_rows:
  - label: S251112cm audit
    value: "M_c = 0.275892 M_sun · SNR_net = 9.66"
    dim: "Glitch-free & coherent (rw = 9.52, Δt = -1.46 ms, χ²_r = 1.12/0.99), ~2σ marginal"
  - label: O4c / O4a–O4c exposure
    value: "4,505.37 hr PBH · 4,544.53 hr Ecc/Prec"
    dim: "Includes 2,327.68 hr / 2,393.93 hr O4c_4KHZ_R1 across 2,738 clean coincident pairs"
  - label: template banks
    value: "32,768 PBH · 38,912 Ecc/Prec templates"
    dim: "11.44B O4c FP16 FFTs (PBH) + 93.15M O4c template-hours (Flash-SVD rank 576)"
  - label: O4c blind controls
    value: "26 GWTC O4c mergers · 0 missed"
    dim: "Parity < 0.018σ vs FP64 oracle; 16 recoveries with stratified IFAR >= 2.5 yr"
  - label: combined f_PBH (90% CL)
    value: "< 0.78% (1.15 M_sun) to < 11.54% (0.25 M_sun)"
    dim: "O4a+O4b+O4c (0.514 yr); R_90 < 338.5 to 5.96×10^4 Gpc^-3 yr^-1 (S_supp = 0.24)"
  - label: combined Ecc/Prec R_90
    value: "< 0.47 Gpc^-3 yr^-1 (100–180 M_sun)"
    dim: "< 0.81 (50–90 M_sun), < 4.49 (25–40 M_sun), < 1.56 (precessing 40–100 M_sun)"
reproduce:
  command: "python3 findings/code/ligo-o4c-s251112cm-pbh-eccentric-survey/reproduce.py"
  files:
    - path: findings/code/ligo-o4c-s251112cm-pbh-eccentric-survey/reproduce.py
      label: "Pure-stdlib verification of S251112cm audit, exposure, controls, vetoes, and combined O4a–O4c limits"
    - path: findings/code/ligo-o4c-s251112cm-pbh-eccentric-survey/summary.json
      label: "O4c + combined O4a–O4c exposure ledger, S251112cm FP64 audit summary, and background quantiles"
    - path: findings/code/ligo-o4c-s251112cm-pbh-eccentric-survey/s251112cm_band_audit.csv
      label: "Exact FP64 4,096 Hz window and disjoint frequency-octave breakdown for S251112cm"
    - path: findings/code/ligo-o4c-s251112cm-pbh-eccentric-survey/validation_controls.csv
      label: "Real O4c GWTC controls and synthetic PBH/eccentric time-domain injection FP64 parity table"
    - path: findings/code/ligo-o4c-s251112cm-pbh-eccentric-survey/pbh_top15_candidates.csv
      label: "Top-15 O4c zero-lag sub-solar PBH coincidences with empirical FAR and FP64 same-template vetoes"
    - path: findings/code/ligo-o4c-s251112cm-pbh-eccentric-survey/pbh_fpbh_limits.csv
      label: "Calibrated 90% C.L. sub-solar PBH merger-rate and f_PBH upper limits (O4a+O4b, O4c, combined)"
    - path: findings/code/ligo-o4c-s251112cm-pbh-eccentric-survey/ecc_lvk_recoveries.csv
      label: "All 26 blindly recovered GWTC O4c mergers with QC vs. eccentric/precessing SNR comparisons"
    - path: findings/code/ligo-o4c-s251112cm-pbh-eccentric-survey/ecc_unmatched_audit.csv
      label: "Top-20 unmatched O4c eccentric/precessing triggers and Q-transform forensic verdicts"
    - path: findings/code/ligo-o4c-s251112cm-pbh-eccentric-survey/ecc_rate_limits.csv
      label: "Calibrated 90% C.L. missed eccentric and precessing BBH rate upper limits (O4a+O4b, O4c, combined)"
  repo: null
  data_inputs: "Public GWOSC LIGO O4c_4KHZ_R1 4 kHz HDF5 strain for H1 and L1 (released 2026-12-16; 2,964 coincident 4,096 s file pairs -> 2,738 clean pairs), plus V1 strain for S251112cm forensics, combined with prior public O4a_4KHZ_R1 and O4b_4KHZ_R1 exposures."
credit:
  observed_by: "LIGO Scientific, Virgo, and KAGRA Collaborations (GWOSC O4a_4KHZ_R1, O4b_4KHZ_R1, and O4c_4KHZ_R1 public strain releases; GraceDB public alert S251112cm)"
  measured_by: "Brian Jordan (@bcjordan), with AI-assisted CUDA matched-filter and forensic pipelines"
  found_by: "Brian Jordan (@bcjordan), with AI-assisted search and forensic verification"
data:
  survey: "Gravitational Wave Open Science Center (GWOSC)"
  release: "LIGO O4c_4KHZ_R1 (2026-12-16 public release) combined with O4a_4KHZ_R1 and O4b_4KHZ_R1"
  usage_rules: "Public GWOSC open gravitational-wave strain data (CC-BY-4.0) and public GraceDB alert metadata; derived summary tables and figures only."
known_check:
  date: "2026-12-22"
  sources:
    - "GWOSC GWTC O4c Event Portal (101 O4c catalog events)"
    - "GraceDB public O4c superevents (S251112cm / G617545, MBTA SSM search)"
    - "LVK O3b sub-solar compact binary limits (arXiv:2212.01477) and prior public O4a+O4b sub-solar/eccentric searches"
  result: "S251112cm is independently recovered at M_c = 0.275892 M_sun as a clean, glitch-free, ~2σ marginal candidate; all 26 astrophysical BBH recoveries match cataloged GWTC O4c events, and zero uncataloged sub-solar or eccentric/precessing mergers survive vetting."
reported_to: "not yet"
---

## Plain-language summary

Following the December 16, 2026 public release of LIGO O4c strain data, we performed an independent forensic audit of the high-profile sub-solar candidate `S251112cm` alongside a full-archive search for sub-solar primordial black holes and missed eccentric or strongly precessing binary black holes. `S251112cm` is glitch-free and coherent across multiple frequency bands above 50 Hz, yet remains a marginal ~2σ candidate below the 5σ discovery threshold; across the combined 4,505–4,545 hour O4a+O4b+O4c archive, zero uncataloged mergers survive vetting, bounding primordial black holes below 0.78% of dark matter at 1.15 solar masses and tightening missed eccentric merger rate limits by a factor of ~2.1.

## Introduction

The public `O4c_4KHZ_R1` strain release more than doubles the coincident LIGO O4 archive available for non-standard compact binary searches and enables independent verification of GraceDB sub-solar candidate `S251112cm` (`MBTA` sub-solar search, `FAR = 0.161 yr^-1`, Bilby `HasSSM = 1.0`, distance `93.2 ± 27.5 Mpc`). Extending prior public O4a+O4b sub-solar (`2,177.69 hr`) and eccentric/precessing (`2,150.60 hr`) searches, we audit `S251112cm` at 4,096 Hz double precision and sweep all `2,964` coincident O4c H1+L1 file pairs.

## Methods

For `S251112cm`, we ran a blind 850,000-template GPU scan ($M_c \in [0.087, 1.30]\,M_\odot$, $\eta \in [0.06, 0.25]$, $\chi \in [-0.8, +0.8]$), 505,200-template hyper-fine 3D zooming, exact FP64 (`complex128`) 4,096 Hz matched filtering with 16-band Allen $\chi^2_r$ across `256 s` and `512 s` windows and disjoint octaves, an independent `LALSimulation TaylorF2` cross-check, H1/L1/V1 Q-transforms, and `480` local time slides (`115.07 hr`). Before production, both GPU engines passed real O4c GWTC controls (5/5 clean coincident recoveries; a sixth tested slice, `GW250328_054027-v1`, had an offset L1 transient while passing FP64 parity), 4/4 synthetic time-domain PBH injections, 2/2 synthetic eccentric (`e = 0.40`) injections (`+2.03σ` and `+0.93σ` gain over quasi-circular templates), and off-source null controls (`0` false positives), with `max |ΔSNR| <= 0.017σ` vs. an exact FP64 oracle.

Across `2,964` coincident O4c 4,096 s pairs (`2,738` clean; `172` alignment mismatches, `46` zero-segment pairs, and `8` remote I/O truncations excluded), we searched `2,327.68 hr` (`11.441B` 131K FP16 FFTs) with `32,768` sub-solar templates (`1,200` slides = `318.64 yr` background) and `2,393.93 hr` (`93.15M` template-hours) with `38,912` eccentric/precessing templates via rank-576 Flash-SVD (`2,500` slides = `682.73 yr` background).

## Results

**`S251112cm` forensic verdict (clean, coherent, ~2σ marginal):** Blind zooming locked onto `t_0 = 1446995943.3624` at `M_c = 0.275892 M_sun` (e.g., `0.39 + 0.26 M_sun`, $\chi = +0.06$). Exact FP64 `256 s` `[28, 1800] Hz` filtering yields `SNR_H1 = 6.57` (`rw = 6.36`, $\chi^2_r = 1.12$), `SNR_L1 = 7.08` (`rw = 7.08`, $\chi^2_r = 0.99$), `SNR_V1 = 1.84`, `SNR_net(HL) = 9.66` (`net_RWSNR = 9.52`), and `Δt_HL = -1.46 ms`, with `DQmask = 511`, `NO_CBC_HW_INJ`, clean Q-transforms, and 16/16 (L1) and 14/16 (H1) positive equal-SNR bands. Disjoint octaves above 50 Hz add coherently (`50–150 Hz`: `7.54`, `150–400 Hz`: `4.75`, `400–1500 Hz`: `4.28`; `LALSimulation TaylorF2` `[50, 1800] Hz`: `8.86`), whereas `[20, 50] Hz` is noise (`H1 = 2.68`, `L1 = 1.94`, `Δt_HL = -29.8 ms`), lowering `512 s` `[20, 1800] Hz` SNR to `8.38` (`rw = 7.69`). At MBTA `FAR = 0.161 yr^-1`, the O4c trials-corrected null probability is `p_null ≈ 4.3%` (`~2.0σ`), well below `5σ` discovery: `S251112cm` is definitively not a glitch, yet remains consistent with either a sub-threshold `M_c = 0.2759 M_sun` binary or a rare coherent Gaussian fluctuation.

**Full O4c & combined O4a–O4c bounds:** In the O4c PBH sweep (`2,441` zero-lag vs. `2,698,786` background coincidences, `max_bg = 10.710`), both `FAR < 1 yr^-1` candidates (`GPS 1423053555.321`, `rw = 10.219`; `GPS 1425357340.675`, `rw = 10.184`) failed FP64 same-template verification (partner `rwsnr = 2.37–3.63`). In the O4c eccentric/precessing sweep, we blindly recovered **26 confirmed GWTC O4c mergers** (`16` with stratified `IFAR >= 2.5 yr` plus `GW251014_113323-v1` at `rw = 16.45`, unstratified `IFAR = 1.21 yr`; top three at `strat_IFAR = 682.7 yr`; `GW250830_102418-v1` with `+1.15σ` eccentric gain) and found **0** unmatched triggers with stratified `FAR < 1 yr^-1` (loudest unstratified trigger `GPS 1440386153.352`, `rw = 10.75`, vetoed as a persistent L1 60 Hz AC line).

|Population / Mass Bin|O4a+O4b|O4c Only|Combined $\langle VT\rangle$ ($\text{Gpc}^3\text{yr}$)|**Combined O4a–O4c 90% C.L.**|
|:---|:---:|:---:|---:|:---:|
|PBH `0.25 M_sun` (`0.20–0.30`)|`f_PBH < 20.34%`|`< 18.31%`|$3.86\times 10^{-5}$|**`< 11.54%`** ($R_{90}<5.96\times 10^4$)|
|PBH `0.37 M_sun` (`0.30–0.45`)|`< 9.66%`|`< 8.69%`|$1.58\times 10^{-4}$|**`< 5.48%`** ($R_{90}<1.46\times 10^4$)|
|PBH `0.57 M_sun` (`0.45–0.70`)|`< 3.83%`|`< 3.45%`|$8.60\times 10^{-4}$|**`< 2.18%`** ($R_{90}<2.68\times 10^3$)|
|PBH `0.85 M_sun` (`0.70–1.00`)|`< 2.04%`|`< 1.83%`|$3.01\times 10^{-3}$|**`< 1.16%`** ($R_{90}<7.66\times 10^2$)|
|PBH `1.15 M_sun` (`1.00–1.30`)|`< 1.38%`|`< 1.24%`|$6.80\times 10^{-3}$|**`< 0.78%`** ($R_{90}<3.39\times 10^2$)|
|Eccentric BBH `25–40 M_sun`|`R_90 < 9.48`|`< 8.51`|`0.5135`|**`< 4.49 Gpc^-3 yr^-1`**|
|Eccentric BBH `50–90 M_sun`|`< 1.71`|`< 1.53`|`2.8547`|**`< 0.81 Gpc^-3 yr^-1`**|
|Eccentric BBH `100–180 M_sun`|`< 0.99`|`< 0.89`|`4.9057`|**`< 0.47 Gpc^-3 yr^-1`**|
|Precessing BBH `40–100 M_sun`|`< 3.30`|`< 2.97`|`1.4731`|**`< 1.56 Gpc^-3 yr^-1`**|

## Discussion

Three caveats apply. First, `S251112cm` cannot be confirmed or ruled out from O4c strain alone (`~2σ` trials-corrected); resolving the sub-solar population requires additional O5 detections or full-band Bayesian noise-model evidence. Second, `f_PBH` assumes a monochromatic mass function with Raidal et al. (2019) / LVK O3b cluster suppression ($S_{\rm supp} = 0.24$) and analytic O4 horizon scaling (`~20%–30%` systematic uncertainty), excluding single-detector segments, `226` non-coincident/alignment/I/O-truncated pairs, and $e_{20\text{Hz}} > 0.45$ binaries. Third, testing intrinsic eccentricity on cataloged mergers like `GW250830_102418-v1` (`+1.15σ`) requires dedicated trials-corrected Bayesian PE with `SEOBNRv5EHM`.
