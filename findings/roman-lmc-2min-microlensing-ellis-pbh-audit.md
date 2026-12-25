---
id: roman-lmc-2min-microlensing-ellis-pbh-audit
name: "Roman LMC 2-Minute Microlensing Audit: Ellis Lensing Excluded on 1/8 Events and 18-Detector Ultra-Short PBH Limits"
short_description: "Roman LMC 2-min audit excludes Ellis lensing on 1/8 events (5 disfavored, 2 inconclusive); 0 new ultra-short PBHs"
subtitle: "8 L2 scene-modeled audits (Ellis: 1 excluded, 5 disfavored, 2 inconclusive) · 256 injections · 2.65M L4 LCs"
claim: "An independent L2 simultaneous scene-modeling audit of all eight NASA Roman Space Telescope LMC 2-minute commissioning microlensing candidates from Rubin & Szapudi (2026, arXiv:2612.34368)—including Rank 1 WFI04_49789 (Roman J052226.92-692032.8), first discovered on Skydex by @pmcao—finds 0/8 candidates favor Ellis drainhole wormhole (1/r^2) lensing over standard finite-source lensing (FSPL): 1 is excluded (Rank 1: ln B = -11.10, dchi2 = +17.65, wing flux -0.21 +/- 0.21%), 5 are disfavored by the Bayes factor (Ranks 2, 3, 4, 5, 8: ln B = -2.65 to -5.87, with FS_Ellis having lower chi2 than FSPL on Rank 4), and 2 are inconclusive (Ranks 6 and 7: ln B = -0.10 and -0.26, lower FS_Ellis chi2, and ln B(FSPL/Const) = 0.55 and 0.12; prior 'rejected on 8/8' wording withdrawn), calibrated by 256 real-noise injections (0.0% false Ellis rate on 0/128 standard lenses, 98.4%-100.0% Ellis recovery at delta-BIC > 10). A complementary 18-detector ultra-short sweep across 2,648,243 L4 light curves (38.74 million star-hours; 0 time-shuffled false alarms; 198 inverted dimmings) finds zero new ultra-short (FWHM < 2 hr) events and one L2-pixel-confirmed broad slow-variability candidate (WFI02 85144, FWHM = 4.45 hr), setting 95% CL rate bounds of < 9.4e-4 to 1.5e-3 star^-1 yr^-1 (FSPL) and < 1.2e-3 to 1.9e-3 star^-1 yr^-1 (Ellis) for t_E = 5-80 min."
claim_type: archival survey
status: candidate
kind: microlensing-archival-survey
uat:
  - "Gravitational microlensing"
  - "Large Magellanic Cloud"
  - "Primordial black holes"
  - "Wormholes"
moving: false
discoverer: "Brian Jordan (@bcjordan)"
discovered_date: "2026-12-22"
viewer: figure
images:
  figure: findings/assets/roman-lmc-2min-microlensing-ellis-pbh-audit/figure.webp
  figure_caption: "Top-4 Roman LMC candidates: 2-min L2 scene-modeled light curves, FSPL/PSPL/Ellis/1/r^3/Flare fits, residuals, and 7x7 L2 difference stamps."
  crosshair: false
  scale_label: "Roman WFI F146 L2 simultaneous scene modeling and competing lens audits"
coords: null
identifiers:
  - "Roman Program 1018 CAR-166"
  - "Roman Program 1008 CAR-140"
summary_rows:
  - label: Ellis 1/r^2 audit
    value: "0/8 favor Ellis (1 excl., 5 disfav., 2 inconcl.)"
    dim: "Rank 1 WFI04_49789: ln B = -11.10 (dchi2 = +17.65); R4/R6/R7 have lower FS_Ellis chi2; R6/R7 not established lenses"
  - label: injection matrix
    value: "0.0% false Ellis · 98.4%-100% power"
    dim: "256 real-noise injections (64 each: PSPL, FSPL, PS_Ellis, FS_Ellis)"
  - label: 18-detector sweep
    value: "2,648,243 L4 light curves"
    dim: "38.74M star-hr (4,418.9 star-yr); 0 shuffled FPs, 198 inverted dimmings"
  - label: new short events
    value: "0 ultra-short (< 2 hr)"
    dim: "1 L2-confirmed broad candidate WFI02 85144 (FWHM 4.45 hr, rejects Ellis)"
  - label: 95% CL rate UL
    value: "< 9.4e-4 to 1.5e-3 star^-1 yr^-1"
    dim: "FSPL (t_E = 5-80 min, 9,504 real-star injections); f_95 = 3.1%-60.8% (k=0)"
reproduce:
  command: "python3 findings/code/roman-lmc-2min-microlensing-ellis-pbh-audit/reproduce.py"
  files:
    - path: findings/code/roman-lmc-2min-microlensing-ellis-pbh-audit/reproduce.py
      label: "Pure-stdlib verification of 8-candidate Ellis audit, 256-injection matrix, and 18-detector PBH limits"
    - path: findings/code/roman-lmc-2min-microlensing-ellis-pbh-audit/summary.json
      label: "Dataset exposure, Phase 1 Bayesian audit totals, Phase 2 sweep counts, and WFI02 85144 vetting"
    - path: findings/code/roman-lmc-2min-microlensing-ellis-pbh-audit/candidates_ellis_audit.csv
      label: "Artifact-free same-detector peak-visit chi2, Bayes factors, wing fluxes, and L2 pixel checks for 8/8 candidates"
    - path: findings/code/roman-lmc-2min-microlensing-ellis-pbh-audit/injection_confusion_matrix.csv
      label: "256-trial real-noise synthetic injection discrimination matrix across PSPL, FSPL, PS_Ellis, and FS_Ellis"
    - path: findings/code/roman-lmc-2min-microlensing-ellis-pbh-audit/ultrashort_pbh_limits.csv
      label: "11-bin calibrated detection efficiencies, 95% CL event-rate limits, and halo PBH fractions (9,504 injections)"
  repo: null
  data_inputs: "Public NASA Roman Space Telescope LMC commissioning F146 L2 (_cal.asdf, DATA + DUMO) and L4 (*_cat.parquet) releases from Programs 1018 (CAR-166, Nov 17 & Nov 29-30, 2026) and 1008 (CAR-140, Oct 24, 2026) via MAST / s3://stpubdata/roman/public/."
credit:
  observed_by: "NASA Nancy Grace Roman Space Telescope Commissioning Team (PI Thomas Barclay, Programs 1018 & 1008)"
  measured_by: "Brian Jordan (@bcjordan)"
  prior_work: "Rubin & Szapudi (2026, arXiv:2612.34368) for the 8-candidate LMC catalog; @pmcao (2026-12-11, roman-j052226-692032-hour-long-brightening) and @pmcao, Anna Cao, Alex Cao (2026-12-12, roman-lmc-short-brightening-event-search) for the independent Skydex discovery of WFI04_49789 / Roman J052226.92-692032.8 and L4 LMC sweep."
data:
  release: "NASA Roman Space Telescope public commissioning release (Programs 1018 & 1008, Dec 2026)"
  usage_rules: "Public non-embargoed MAST commissioning release; derived tables and figures freely shareable with archive attribution."
known_check:
  date: "2026-12-22"
  sources:
    - "Rubin & Szapudi (2026, arXiv:2612.34368, Table 3)"
    - "Skydex roman-j052226-692032-hour-long-brightening (@pmcao, 2026-12-11)"
    - "Skydex roman-lmc-short-brightening-event-search (@pmcao, Anna Cao, Alex Cao, 2026-12-12)"
    - "Gaia DR4 variability cross-check (WFI05_12522 = Gaia DR4 4658271162240275200)"
  result: "All 8 audited candidates are explicitly attributed to Rubin & Szapudi (2026) and @pmcao (Rank 1); WFI02 85144 is reported transparently as an unconfirmed broad slow-variability candidate."
reported_to: "not yet"
---

> [!IMPORTANT]
> **Erratum (2026-12-23):** The headline statement that Ellis wormhole lensing is **"rejected on 8/8 events"** is **withdrawn** and aligned with our own results table (`candidates_ellis_audit.csv`):
> - **`1` excluded:** Rank 1 (`WFI04_49789`, `ln B = -11.10`, `Δχ² = +17.65`).
> - **`5` disfavored by Bayes factor:** Ranks 2, 3, 5, 8 (`ln B = -5.00` to `-5.87`, `Δχ² = +0.2` to `+3.9`, driven largely by prior volume) and Rank 4 (`ln B = -2.65`, where `FS_Ellis` actually has a *lower* `χ²` than `FSPL`: `454.65` vs. `456.11`).
> - **`2` inconclusive:** Ranks 6 (`ln B = -0.10`, `FS_Ellis χ² = 146.53` vs. `FSPL 149.70`) and 7 (`ln B = -0.26`, `FS_Ellis χ² = 102.20` vs. `FSPL 110.42`), neither of which is an established lensing detection (`ln B(FSPL/Const) = 0.55` and `0.12`).
>
> Overall, `0/8` candidates favor Ellis lensing over `FSPL`, but only `1/8` excludes it decisively.

## Plain-language summary

Using NASA's 2-minute Roman Space Telescope Large Magellanic Cloud commissioning observations, we tested whether any of the eight recently reported microlensing candidates exhibit the dimming wings predicted by an Ellis wormhole (`1/r^2` gravity) and searched 2.65 million light curves for ultra-short primordial black hole lenses. Zero candidates favor a wormhole over standard lensing (1 is excluded, 5 are disfavored, and 2 are inconclusive; see erratum above), and zero new events shorter than two hours are found.

## Introduction

High-cadence (~116 s) Roman F146 LMC commissioning data (Programs `1018` and `1008`, Nov 17 & Nov 29–30, 2026) probe minute-to-hour microlensing. **@pmcao** (2026-12-11, `roman-j052226-692032-hour-long-brightening`) and **@pmcao, Anna Cao, Alex Cao** (2026-12-12, `roman-lmc-short-brightening-event-search`) first discovered Rank 1 (`WFI04_49789` = `Roman J052226.92-692032.8`) in L4 catalogs, while **Rubin & Szapudi (2026, arXiv:2612.34368)** reported eight candidates via L2 scene modeling. We reproduce L2 scene photometry on all eight candidates to test Ellis (`1/r^2`) and `1/r^3` deflection models and run an independent 18-detector ultra-short L4 sweep.

## Methods

In Phase 1, we extracted `DATA + DUMO` L2 ASDF cutouts (`1.27 TB`) and ran simultaneous half-pixel scene modeling anchored to 24 comparison stars per detector (`0.223%–0.315%` 30-min median scatter). Multi-visit fits initially showed inter-detector baseline steps (`WFI17/18`, `WFI06/11`, `WFI09/10`, `WFI02/13`, and roll-dependent crowding on `WFI04_59595`) that `FS_Ellis` and `FS_1r3` exploited via negative wings; restricting all fits to each candidate's contiguous **same-detector peak visit** (`chi^2/dof = 0.69–1.27`) eliminated that artifact. We compared nine models (`Const`, `PSPL`, `FSPL`, `PS_Ellis`, `FS_Ellis`, `FS_1r3`, `Flare`, `GenGauss`, `Harm3`) via least squares and `dynesty` nested sampling, calibrated with `256` real-noise synthetic injections (`64` each: `PSPL`, `FSPL`, `PS_Ellis`, `FS_Ellis`). In Phase 2, we swept all 18 detectors (`2,648,243` L4 light curves; `38.74M` star-hr = `4,418.9` star-yr; `t_E = 5 min–8 hr`, `S >= 8.0`) with inverted (`-Z`) and time-shuffled controls, `9,504` real-star injections, and L2 pixel vetting.

## Results

**0 of 8** candidates have evidence favoring Ellis `1/r^2` or `1/r^3` over `FSPL`, with **1 excluded** (Rank 1), **5 disfavored** (Ranks 2, 3, 4, 5, 8), and **2 inconclusive** (Ranks 6, 7, where `ln B(FSPL/Const) = 0.55` and `0.12` do not establish lensing, and `FS_Ellis` has lower `chi^2` than `FSPL` on Ranks 4, 6, and 7). The `256`-trial high-SNR injection matrix confirms **`0.0%` false Ellis preference (`0/128`)** on standard `1/r` lenses and **`100.0%` (`PS_Ellis`) / `98.4%` (`FS_Ellis`)** recovery at `delta-BIC > 10`. On Rank 1 (`WFI04_49789` / `Roman J052226.92-692032.8`), `FS_Ellis` is rejected by `delta-chi^2 = +17.65` (`ln B = -11.10`) and `FS_1r3` by `delta-chi^2 = +360.33` (`ln B = -187.36`), with `[0.70–1.75 FWHM]` wing flux `-0.21% +/- 0.21%` (`z = -1.00`, ruling out the `-4.22%` point-source Ellis trough at `> 18 sigma`); a flat-topped `GenGauss` (`beta = 3.24`) beats `FSPL` by `delta-chi^2 = -3.56` (`k = 5`). Ranks 2, 3, 5, and 8 show positive wings (`+0.14%` to `+0.75%`), and non-lensing models match or beat `FSPL` on every single-visit fit.

| Candidate | Visit (`N`) | `FSPL` $\chi^2$ | `FS_Ellis` $\chi^2$ | `FS_1r3` $\chi^2$ | Best Non-Lens | $\ln B(\text{Ellis}/\text{FSPL})$ | Wing (`z`) |
| :--- | ---: | ---: | ---: | ---: | :--- | ---: | ---: |
| `WFI04_49789` (R1) | Nov29 (645) | 569.3 | 587.0 | 929.6 | `GenGauss` (565.8) | **-11.10** | `-0.21%` (-1.00) |
| `WFI04_59595` (R2) | Nov29 (647) | 449.4 | 453.2 | 456.4 | `Harm3` (448.0) | **-5.87** | `+0.75%` (+2.66) |
| `WFI06_47526` (R3) | Nov29 (647) | 505.0 | 507.8 | 510.0 | `GenGauss` (502.4) | **-5.49** | `+0.65%` (+2.68) |
| `WFI09_86508` (R4) | Nov29 (644) | 456.1 | 454.6 | 454.3 | `Harm3` (454.4) | **-2.65** | `-0.22%` (-0.81) |
| `WFI17_38277` (R5) | Nov29 (647) | 494.8 | 495.6 | 496.4 | `Harm3` (493.9) | **-5.00** | `+0.19%` (+1.27) |
| `WFI05_12522` (R6) | Nov17 (123) | 149.7 | 146.5 | 148.2 | `Harm3` (146.4) | **-0.10** | N/A |
| `WFI02_15694` (R7) | Nov17 (120) | 110.4 | 102.2 | 110.6 | `Harm3` (109.5) | **-0.26** | N/A |
| `WFI12_21251` (R8) | Nov29 (639) | 437.2 | 437.4 | 438.3 | `Flare` (434.6) | **-5.41** | `+0.14%` (+1.05) |

Phase 2 yielded `0` time-shuffled false alarms, `198` inverted dimmings, **`0` new ultra-short (`FWHM < 2 hr`) events**, and one L2-pixel-confirmed broad brightening (`WFI02 85144`, `RA = 80.198642 deg`, `Dec = -69.489655 deg`, `F146 = 22.49`, `FWHM = 4.45 hr`, `+9.19%` L4 / `+4.66%` L2 core at `7.96 sigma`, `0.003 px` centroid shift, `delta-Q_Ellis = -1,393.8`). Calibrated efficiencies (`9,504` injections, `E = 3,463.6` Nov 29 star-yr, `t_* = 15 min`, `tau_LMC = 4.7e-7`) set 95% CL rate bounds `< 9.4e-4` to `1.5e-3 star^-1 yr^-1` (`FSPL`, `k=0/k=1`) and `< 1.2e-3` to `1.9e-3 star^-1 yr^-1` (`Ellis`) for `t_E = 5–80 min`, giving halo fractions `f_95 = 3.1%–60.8%` (`k=0`) / `4.9%–96.3%` (`k=1`) at `M ~ 2.5e-9 to 6.5e-7 M_sun`.

![18-detector ultra-short detection efficiency and empirical 95% CL microlensing rate upper limits](findings/assets/roman-lmc-2min-microlensing-ellis-pbh-audit/ultrashort_pbh_sensitivity.webp)

## Discussion

Caveats: (1) `dynesty` hit `maxcall = 40,000` on several degenerate 5D posteriors, though profile-likelihood `delta-chi^2` and `delta-BIC` agree identically; (2) Phase 2 vetted each detector's top `140` raw triggers, so `WFI04_49789` (`S ~ 31`) fell below `140` brighter variables on `wfi04` (already L2-audited in Phase 1; single-star injection efficiencies remain un-truncated); and (3) `WFI02 85144` sits in the `> 4 hr` slow-variability tail (`delta-Q_harm = +4.10`) without multi-visit period checks and is reported as an unconfirmed broad variable. Multi-day Roman LMC visits and spectroscopy of `WFI04_49789` (testing the foreground L0–L1 ultracool dwarf flare hypothesis noted by `@pmcao` and Rubin & Szapudi) will decisively resolve the astrophysical background.
