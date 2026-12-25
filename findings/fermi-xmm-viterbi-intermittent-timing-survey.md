---
id: fermi-xmm-viterbi-intermittent-timing-survey
name: "GPU-Accelerated Viterbi Intermittent Timing Surveys: 1,280 Fermi-LAT Sources & 600 XMM-Newton ULXs/XRBs"
short_description: "Exact CUDA Viterbi search of 1,280 Fermi-LAT sources & 600 XMM-Newton ULXs/XRBs: LMC X-4 recovered, tight null bounds"
subtitle: "Fermi 1,280 srcs (<0.23% 95% CL) · XMM 600 targets / 75.22 Ms (LMC X-4 3/3; 599 null <0.50%) · 68.6x–9,165x CUDA Viterbi"
claim: "Using two custom fused CUDA dynamic-programming kernels—an exact 2^24 -> O(B) ON/OFF Viterbi reduction (9,165x CPU algorithmic speedup, 59.61B DP updates/s on RTX 4090, FP64 parity <= 2.84e-14) and a bit-exact FP64 8-state tiled shared-memory Viterbi kernel (68.58x resident speedup over an L4 PyTorch reference, 200/200 exact argmax parity)—we execute two 10x archival intermittent timing surveys. Across 18.4 years (958 weeks, w010-w968) of Fermi-LAT Pass 8 data covering 1,280 unassociated 4FGL-DR4 point sources, blind controls recover LS 5039, 1FGL J1018.6-5856, and LS I +61 303 (Viterbi beats stationary by +112.6 TS and locks onto the true 26.50 d orbit), while the faint orbital-wander spider PSR J2339-0533 lies honestly below the 1,280-source blind FWER gate (targeted Win=14.8 vs 56.1). Intermittent injections show a 10x sensitivity gain (66.7% vs 6.7% at DC=25%), yet 0/1,280 unassociated sources survive the zero-free-parameter 6.4-year disjoint holdout (median holdout TS = -6.0), placing 95% Clopper-Pearson upper limits <0.23% overall, <0.97% in the Galactic plane (|b|<5 deg), and <7.05% in the high-information W2 >= 300 subset. In parallel, across 600 off-nuclear ULX and luminous extragalactic XRB targets (1,260 barycentered XMM-Newton EPIC-pn visits, 75.22 Ms clean exposure), 3/3 known PULX controls pass blindly, the black-hole negative control NGC 300 X-1 stays null, an automated radial PSF spoke veto rejects NGC 7314 ULX in both visits, and 0/2,400 white and red-noise nulls exceed S_vit = 18.5. The blind survey independently recovers the 13.5 s pulsar LMC X-4 (2A 0532-664) in 3/3 archival visits (S_vit = 1014.7, 435.1, 284.7) and yields an honest calibrated null across all remaining 599 targets (1,257 visits; max S_vit = 14.63 vs gate 18.5), placing 95% upper limits <0.50% overall, <0.98% across 304 Walton+22 ULXs, and <7.05% even for 10%-duty-cycle rare bursts."
claim_type: null-result
status: candidate
kind: high-energy-timing-survey-null
uat:
  - "Gamma-ray astronomy"
  - "Gamma-ray sources"
  - "X-ray astronomy"
  - "Ultraluminous x-ray sources"
  - "X-ray binary stars"
  - "Pulsars"
  - "Time series analysis"
moving: false
discoverer: "Brian Jordan (@bcjordan)"
discovered_date: "2026-12-22"
viewer: figure
images:
  figure: findings/assets/fermi-xmm-viterbi-intermittent-timing-survey/figure.webp
  figure_caption: "(a) Exact 2^24 -> O(B) ON/OFF DP and bit-exact FP64 8-state tiled CUDA Viterbi speedups (9,165x CPU / 2.36e8x GPU; 68.58x resident vs L4 PyTorch; FP64 err <= 2.84e-14). (b) Fermi-LAT 1,280-source 6.4-year disjoint holdout (w635-w968) vs exact FP64 training TS: all top 25 unassociated candidates collapse (median -6.0) while LS 5039, 1FGL J1018.6-5856, and LS I +61 303 pass. (c) Calibrated PF_95% sensitivity curves across 599 non-LMC-X-4 XMM-Newton ULXs/XRBs (DC = 100%, 50%, 25%, 10%). (d) Radial PSF core ratio S_nb(R)/S_nb(20\") separating 3/3 PULX controls and blind LMC X-4 from the NGC 7314 PSF-spoke artifact."
  crosshair: false
  scale_label: "1,280 Fermi-LAT 4FGL-DR4 sources (18.4 yr) & 600 XMM-Newton ULX/XRB targets (75.22 Ms)"
  cutout_label: "GPU Viterbi benchmarks, Fermi-LAT controls & 1,280-source holdout, XMM-Newton spoke veto & blind LMC X-4 recovery"
  cutouts:
    - src: findings/assets/fermi-xmm-viterbi-intermittent-timing-survey/gpu_viterbi_benchmarks_and_parity.webp
      label: "Fused CUDA Viterbi benchmarks: Fermi exact 2^24 -> O(B) reduction (59.61B upd/s) and XMM bit-exact FP64 8-state tiled Viterbi (68.58x resident, 200/200 argmax)"
    - src: findings/assets/fermi-xmm-viterbi-intermittent-timing-survey/fermi_controls_and_calibration.webp
      label: "Fermi-LAT controls (LS 5039, LS I +61 303 +112.6 TS Viterbi gain, 1FGL J1018.6-5856, targeted-only PSR J2339-0533), 256 scrambled + 64 sky nulls, and 10x intermittent injection gain"
    - src: findings/assets/fermi-xmm-viterbi-intermittent-timing-survey/fermi_1280_survey_and_holdout.webp
      label: "Fermi-LAT 1,280-source unassociated 4FGL-DR4 survey scatter, 6.4-yr holdout collapse of top 25 candidates, and folded profiles of top two rejected red-noise peaks"
    - src: findings/assets/fermi-xmm-viterbi-intermittent-timing-survey/xmm_controls_spoke_veto_and_calibration.webp
      label: "XMM-Newton 3/3 PULX controls (NGC 5907 ULX-1, NGC 7793 P13, NGC 300 ULX-1), NGC 7314 radial PSF spoke veto, 2,400 white+red nulls (0 FPs), and intermittent PULX completeness"
    - src: findings/assets/fermi-xmm-viterbi-intermittent-timing-survey/xmm_600_survey_and_lmcx4_recovery.webp
      label: "XMM-Newton 600-target / 1,260-visit (75.22 Ms) score distribution vs background, PF_95% curves across 599 targets, and blind 3/3-visit LMC X-4 dynamic spectrogram & folded profiles"
coords: null
identifiers: []
summary_rows:
  - label: CUDA Viterbi kernels
    value: "9,165x CPU · 68.58x XMM FP64"
    dim: "Fermi 59.61B upd/s (err <= 2.13e-14); XMM 10.55 ms resident vs 723.4 ms L4 (200/200 argmax, err <= 2.84e-14)"
  - label: Fermi-LAT controls
    value: "3/3 bright pass · 1 targeted-only"
    dim: "LS 5039, 1FGL J1018.6-5856, LS I +61 303 (+112.6 TS Vit gain); PSR J2339-0533 below blind FWER (Win 14.8 vs 56.1)"
  - label: Fermi 1,280-src null
    value: "0 / 1,280 holdout (<0.23% 95% CL)"
    dim: "18.4 yr (958 wks), 6.4-yr holdout med TS = -6.0; <0.97% plane (|b|<5 deg), <7.05% W2>=300; 10x DC=25% gain"
  - label: XMM controls & veto
    value: "3/3 PULX · 0/2,400 nulls · spoke veto"
    dim: "NGC 5907 ULX-1, NGC 7793 P13, NGC 300 ULX-1 pass; NGC 300 X-1 null; NGC 7314 ULX vetoed in 2/2 visits"
  - label: XMM 600-target survey
    value: "LMC X-4 (3/3) · 0 / 599 (<0.50%)"
    dim: "1,260 visits / 75.22 Ms; 599 others max S_vit=14.63 (<18.5); <0.98% Walton+22 ULXs, <7.05% 10%-DC bursts"
reproduce:
  command: "python3 findings/code/fermi-xmm-viterbi-intermittent-timing-survey/reproduce.py"
  files:
    - path: findings/code/fermi-xmm-viterbi-intermittent-timing-survey/reproduce.py
      label: "Pure-stdlib verification of GPU benchmarks, controls, nulls, injections, holdouts, and all Clopper-Pearson bounds"
    - path: findings/code/fermi-xmm-viterbi-intermittent-timing-survey/summary.json
      label: "Master numerical summary of CUDA benchmarks, Fermi-LAT 1,280-source survey, and XMM-Newton 600-target survey"
    - path: findings/code/fermi-xmm-viterbi-intermittent-timing-survey/fermi_1280_survey_table.csv
      label: "Complete 1,280-source unassociated 4FGL-DR4 intermittent and stationary orbital timing table (18.4 yr)"
    - path: findings/code/fermi-xmm-viterbi-intermittent-timing-survey/fermi_controls_and_top25_holdout.csv
      label: "Four Fermi-LAT binary/spider controls and top 25 unassociated candidates with exact FP64 train & 6.4-yr holdout TS"
    - path: findings/code/fermi-xmm-viterbi-intermittent-timing-survey/xmm_600_survey_table.csv
      label: "Complete 600-target XMM-Newton ULX/XRB survey table with calibrated PF_95% upper limits at DC=100%, 50%, 25%, 10%"
    - path: findings/code/fermi-xmm-viterbi-intermittent-timing-survey/xmm_controls_and_lmcx4_visits.csv
      label: "XMM-Newton PULX controls, BH negative control, NGC 7314 PSF-spoke veto visits, and blind 3/3-visit LMC X-4 recovery"
    - path: findings/code/fermi-xmm-viterbi-intermittent-timing-survey/intermittent_injection_calibration.csv
      label: "Calibrated intermittent-duty-cycle recovery completeness grids for both Fermi-LAT and XMM-Newton"
  repo: null
  data_inputs: "Public HEASARC Fermi-LAT Pass 8 weekly FT1/FT2 archive (958 weeks w010-w968, 4FGL-DR4 catalog) and public HEASARC/XSA XMM-Newton EPIC-pn event files across 415 ObsIDs cross-matched to Walton et al. (2022) and Bernadich et al. (2022) ULX/XRB catalogs."
credit:
  observed_by: "Fermi-LAT Collaboration (HEASARC Pass 8 / 4FGL-DR4) and ESA XMM-Newton Observatory (HEASARC / XSA EPIC-pn archive)"
  measured_by: "Brian Jordan (@bcjordan), with AI-assisted CUDA Viterbi timing and forensic pipelines"
  found_by: "Brian Jordan (@bcjordan), with AI-assisted search and archival verification"
data:
  survey: "Fermi-LAT Pass 8 (4FGL-DR4) & XMM-Newton EPIC-pn (Walton+22 / Bernadich+22)"
  release: "Fermi-LAT weeks w010-w968 (18.4 yr) and public XMM-Newton EPIC-pn archive (408 ObsIDs)"
  usage_rules: "Public NASA HEASARC and ESA XMM-Newton Science Archive data; compact derived tables and diagnostic figures only."
known_check:
  date: "2026-12-22"
  sources:
    - "Fermi-LAT 4FGL-DR4 point-source catalog & ATNF Pulsar Catalogue (VizieR B/psr/psr)"
    - "Walton et al. (2022) & Bernadich et al. (2022) ULX / extragalactic XRB catalogs"
    - "SIMBAD, Gaia DR3, and HMXB/LMXB VizieR catalogs (J/A+A/671/A149, J/A+A/677/A134)"
  result: "Zero novel orbital gamma-ray binaries survive disjoint 6.4-year holdout across 1,280 unassociated 4FGL-DR4 sources; in XMM-Newton, the sole passing survey detection (3/3 archival visits) cross-matches unambiguously to the known 13.5 s X-ray binary pulsar LMC X-4 (2A 0532-664), leaving 0/599 novel ULX/XRB pulsators."
reported_to: "not yet"
---

## Plain-language summary

Compact binary stars and ultraluminous X-ray sources often switch periodic signals on and off or drift in frequency, causing stationary searches to miss them. Using two custom exact GPU dynamic-programming kernels, we searched 18.4 years of Fermi-LAT data (1,280 unassociated sources) and 75.22 Ms of XMM-Newton data (600 extragalactic X-ray sources)—blindly recovering benchmark binaries, three pulsating ULXs, and the 13.5 s pulsar LMC X-4 while setting tight calibrated upper limits on hidden intermittent populations.

## Introduction

Stationary Fourier searches lose sensitivity when orbital gamma-ray emission switches states or when neutron-star spin frequencies in ultraluminous X-ray sources (ULXs) drift during brief bursts. Expanding earlier pilot searches of 128 Galactic-plane Fermi-LAT sources and 59 XMM-Newton ULXs by an order of magnitude, we pair fused CUDA Viterbi kernels with disjoint holdouts and automated spatial vetoes.

## Methods

Both CUDA kernels were benchmarked on an NVIDIA RTX 4090 against exact CPU and PyTorch references. For Fermi-LAT, an exact `2^24 -> O(B)` two-state ON/OFF Viterbi DP plus `O(B)` prefix-sum contiguous-window search achieves a `9,165x` CPU algorithmic reduction (`94.96 ms -> 0.01036 ms`, `0.0` error) and `59.61B` DP updates/s on GPU (`5.40 s` for `1,280 x 218,450 x 48` streams; FP64 error `<= 2.84e-14`). For XMM-Newton, a bit-exact FP64 8-state tiled shared-memory CUDA Viterbi kernel executes `B=200, K=37, F=8,152` in `10.55 ms` resident (`45.71 ms` host-inclusive) vs `723.38 ms` on a prior L4 PyTorch baseline (`68.58x` resident speedup; `2.84e-14` max error; `200/200` exact argmax match).

We streamed `958` Pass 8 Fermi-LAT weeks (`w010-w968`, 18.4 yr) across `1,280` unassociated `4FGL-DR4` sources (`308` plane `|b|<5 deg`, `434` mid-lat, `538` high-lat), `4` controls, and `64` displaced sky nulls, splitting `w010-w634` (`24` blocks of `182.3 d`) from `w635-w968` (6.4-yr disjoint holdout) over `P in [0.1, 400] d` (`[0.1, 75] d` Viterbi), masking spacecraft aliases and freezing FWER `p <= 0.01` thresholds from `256` time-scrambled nulls (`TS_vit >= 56.10`, `TS_win >= 67.26`, `TS_stat >= 41.66`). For XMM-Newton, `650` off-nuclear ULXs and luminous extragalactic XRBs (`Walton+22`, `Bernadich+22`, excluding known PULXs) yielded `408` clean ObsIDs, `600` targets, and `1,260` barycentered EPIC-pn visits (`75.22 Ms`) over `0.02-4.0 Hz` (`|fdot| <= 2.4e-7 Hz/s`) with two-sided geometric-median whitening (`0/2,400` white/red nulls above `S_vit = 18.5`, `max = 18.141`) and an automated `10"/15"/20"/30"` radial PSF core veto.

## Results

**Fermi-LAT (`1,280` unassociated `4FGL-DR4` sources):** Blind controls recover `LS 5039` (`TS_vit = 723.6`, holdout `+180.0`), `1FGL J1018.6-5856` (`363.6`, holdout `+261.2`), and `LS I +61 303` (`TS_vit = 333.3` at `26.511 d`, beating stationary `220.7` at `26.936 d` by `+112.6 TS` and locking onto the true `26.496 d` orbit, holdout `+14.5`). Faint orbital-wander spider `PSR J2339-0533` (`0.19310 d`) yields a targeted peak (`Win = 14.8, Stat = 13.4`, holdout `-1.5`), honestly below the blind FWER gate (`56.1`). Real-exposure intermittent injections (`W2 = 3,500, A = 40%, DC = 25%`) show a `10x` gain (`66.7%` vs `6.7%`; `100%` at `DC = 50%`). Across `1,280` sources, `21` raw exceedances (flaring blazar leakage in `3 deg` ROIs, matching `2/64` displaced nulls) all collapse under exact FP64 refitting and the 6.4-yr holdout (`0/1,280`; top-25 median holdout `TS = -6.0`).

**XMM-Newton (`600` targets / `1,260` visits / `75.22 Ms`):** All `3/3` PULX controls pass blindly (`NGC 5907 ULX-1` `23.13`, `NGC 7793 P13` `142.54`/`46.92`, `NGC 300 ULX-1` `4509.17`; `r15/r20 = 0.76-0.96`), black-hole control `NGC 300 X-1` stays null (`8.02`), and the radial PSF spoke veto rejects `NGC 7314 ULX` in `2/2` visits (`r15/r20 = 0.08, 0.24`). Injections (`N = 30k`) show `+70 pp` gain at `PF = 12%, DC = 25%` (`98%` vs `28%`) and `90%` completeness at `PF = 18%, DC = 10%`. In the 600-target survey, the sole passing source (`4XMM_B22_201428001010001`) is blindly recovered in `3/3` visits (`S_vit = 1014.7, 435.1, 284.7` at `13.47-13.56 s`) and matches the known 13.5 s pulsar `LMC X-4` (`2A 0532-664`). All remaining `599` ULXs/XRBs (`1,257` visits, `75.08 Ms`) yield `0/599` (`max S_vit = 14.63` vs `18.5`; median `6.27` vs background `6.49`).

| Survey & Stratum | Detections / Sample | 95% CP Bound | Scope |
|---|---:|---:|---|
| Fermi-LAT: All Unassociated `4FGL-DR4` | `0 / 1,280` | `< 0.23%` | `LS 5039`-class (`DC>=50%, A>=40%`) |
| Fermi-LAT: Galactic Plane (`|b| < 5 deg`) | `0 / 308` | `< 0.97%` | Unassociated plane pool |
| Fermi-LAT: High-Info (`W2_train >= 300`) | `0 / 41` | `< 7.05%` | Direct photon regime (`A ~ 40%`) |
| XMM-Newton: Non-`LMC X-4` ULXs/XRBs | `0 / 599` (`0 / 1,257`) | `< 0.50%` | `0.02-4.0 Hz`, `|fdot|<=2.4e-7 Hz/s` |
| XMM-Newton: Walton+22 ULXs | `0 / 304` | `< 0.98%` | Off-nuclear ULXs (`>= 15"`) |
| XMM-Newton: Persistent (`PF_95%(100%)<=20%`) | `0 / 70` | `< 4.19%` | Deepest persistent limits |
| XMM-Newton: Intermittent (`PF_95%(50%)<=20%`) | `0 / 50` | `< 5.82%` | `50%` duty-cycle pulsators |
| XMM-Newton: Rare-Burst (`PF_95%(10%)<=30%`) | `0 / 41` | `< 7.05%` | `10%` duty-cycle (`>=6.1 ks`) |

## Discussion

Three caveats apply. First, only `41` unassociated Fermi-LAT sources reach `W2_train >= 300`, leaving faint or period-wandering spiders (`PSR J2339-0533`) unconstrained; `7/415` XMM-Newton ObsIDs and `366/1,626` attempted target visits failed GTI/count minimums before scoring. Second, XMM-Newton EPIC-pn sensitivity covers `0.02-4.0 Hz`, `|fdot| <= 2.4e-7 Hz/s`, and bursts `>= 6.1 ks`, leaving millisecond spins or shorter flares untested. Third, stacked XMM-Newton + NuSTAR + NICER campaigns on the `70` deepest ULXs (`PF_95% <= 20%`) and multi-wavelength ephemerides for bright plane `4FGL-DR4` sources provide the decisive next tests.
