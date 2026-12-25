---
id: kepler-nonperiodic-exocomet-dust-tail-survey
name: "Kepler Nonperiodic Exocomet Dust-Tail Recurrence Survey (4,000 Bright A/F/G Stars)"
short_description: "Blind Kepler Q1-Q17 dust-tail search (3,825 bright A/F/G stars): 2/2 exocomet controls pass, 25/25 survivors refuted"
claim: "A pre-registered GPU matched-filter search for nonperiodic recurrent asymmetric dust-tail transits (steep ingress, slow egress) across the 4,000 brightest Kepler A/F/G stars (Teff = 6,000-8,992 K, Kp = 6.266-11.731, 65,848 FITS light curves, 3,825 baseline-eligible stars, excluding published hosts KIC 3542116, KIC 11084727, and KIC 8027456) blindly recovers both Rappaport et al. (2018) exocomet controls (including Q1-Q9 to Q10-Q17 different-roll-season recurrence on KIC 3542116) and rejects periodic disintegrating planet KIC 12557548 (BLS SDE = 106.4 at P = 15.6852 h), achieves 81.8%-84.0% paired injection completeness at 1,500-2,000 ppm in quiet adequately sampled hosts (999-trial null FWER = 0.004), finds 25 pre-audit forward survivors statistically indistinguishable from 21 time-reversed negative controls (z = +0.59, p = 0.33), and refutes all 25/25 survivors via global synchronous Kepler spacecraft epochs, post-gap thermal settling, pixel-level linearly detrended TPF dipole/SPSD forensics, and VSX/KOI vetting—yielding 0/3,825 unpublished recurrent exocomet candidates (two-sided 95% Clopper-Pearson upper bound <0.096% raw; <0.12% for quiet adequately sampled 1,500-2,000 ppm dust tails)."
claim_type: archival survey
kind: exocomet-dust-tail-survey-null
uat:
  - "Exocomets"
  - "Debris disks"
  - "Transit photometry"
  - "Light curves"
moving: false
discoverer: "Brian Jordan (@bcjordan)"
discovered_date: "2026-12-22"
viewer: figure
images:
  figure: findings/assets/kepler-nonperiodic-exocomet-dust-tail-survey/population_summary.webp
  figure_caption: "Left: 3,825-star blind polarity comparison (25 forward vs 21 time-reversed survivors; z=+0.59, p=0.33). Right: Adversarial TPF, synchronous-epoch, and detrending disposition refuting all 25/25 forward survivors."
  crosshair: false
  scale_label: "4,000 bright Kepler A/F/G stars (3,825 eligible across Q1-Q17)"
  cutout_label: "Blind polarity comparison, forensic disposition, and injection/null calibration"
  cutouts:
    - src: findings/assets/kepler-nonperiodic-exocomet-dust-tail-survey/population_summary.webp
      label: "3,825-star blind polarity comparison (25 fwd vs 21 rev, z=+0.59) and 25/25 adversarial forensic disposition"
    - src: findings/assets/kepler-nonperiodic-exocomet-dust-tail-survey/injection_null_calibration.webp
      label: "1,000 paired pre-detrending injections (81.8%-84.0% quiet recovery) and 999 full-family nulls (FWER=0.004)"
coords: null
identifiers: []
summary_rows:
  - label: positive & period controls
    value: "2/2 exocomets pass · KIC 12557548 vetoed"
    dim: "KIC 3542116 Q1-9->Q10-17 SURVIVOR; KIC 11084727 15.3σ; KIC 12557548 BLS SDE=106.4"
  - label: injection & null cal
    value: "1,000 injections · 999 nulls (FWER=0.004)"
    dim: "84.0% (1,500 ppm) & 81.8% (2,000 ppm) quiet cov>=85% pair recovery; GPU FP64 err 1.7e-10"
  - label: blind 4,000-star sweep
    value: "3,825 eligible · 25 fwd vs 21 rev (p=0.33)"
    dim: "65,848 FITS (27.3 GB, 0 errors); 35 flux-inverted+reversed controls; 49 periodic vetoes"
  - label: forensic refutation
    value: "25 / 25 forward survivors rejected"
    dim: "14 global sync epochs, 5 post-gap/peer, 3 1-pix SPSD dipoles, 1 KOI dipole, 2 VSX rotators"
  - label: calibrated 95% bounds
    value: "0 / 3,825 (<0.096% raw · <0.12% quiet)"
    dim: "Two-sided 95% CP bound at 1,500-2,000 ppm (<0.22% all-host incl. gaps)"
reproduce:
  command: "python3 findings/code/kepler-nonperiodic-exocomet-dust-tail-survey/reproduce.py"
  files:
    - path: findings/code/kepler-nonperiodic-exocomet-dust-tail-survey/reproduce.py
      label: Offline verification script asserting all controls, injections, nulls, polarity tests, forensics, and bounds
    - path: findings/code/kepler-nonperiodic-exocomet-dust-tail-survey/phase1_calibration_summary.json
      label: Controls, GPU/CPU FP64 parity, 1,000-injection completeness grid, and 999-null FWER calibration
    - path: findings/code/kepler-nonperiodic-exocomet-dust-tail-survey/phase2_sweep_summary.json
      label: Complete 4,000-star sweep accounting, polarity control counts, published exclusions, and sync epochs
    - path: findings/code/kepler-nonperiodic-exocomet-dust-tail-survey/survivor_forensics_26.csv
      label: Full forensic disposition table for control KIC 3542116 and all 25 pre-audit forward survivors
    - path: findings/code/kepler-nonperiodic-exocomet-dust-tail-survey/phase3b_pixel_forensics.json
      label: Linearly detrended TPF pixel-dipole and SPSD diagnostics for controls and clean-epoch survivors
  repo: null
  data_inputs: "Public MAST Kepler Q1-Q17 DR25 long-cadence light curves and Target Pixel Files (s3://stpubdata/kepler/public/), NASA Exoplanet Archive keplerstellar (q1_q17_dr25_stellar), AAVSO VSX, and KOI catalogs."
credit:
  observed_by: "NASA Kepler mission (MAST DR25 public light curves and Target Pixel Files)"
  measured_by: "Brian Jordan (@bcjordan)"
  found_by: "Brian Jordan (@bcjordan)"
data:
  survey: "NASA Kepler Q1-Q17 long-cadence photometry (4,000 brightest A/F/G stars)"
  release: "Kepler DR25 public archive (MAST / AWS Open Data) & NASA Exoplanet Archive TAP"
  usage_rules: "All Kepler DR25 light curves, Target Pixel Files, and stellar tables are public non-embargoed archive products."
known_check:
  date: "2026-12-22"
  sources:
    - "Rappaport et al. (2018, MNRAS 474, 1453; KIC 3542116, KIC 11084727)"
    - "Kennedy et al. (2019, MNRAS 482, 5587; KIC 8027456)"
    - "arXiv:2510.14687 (85 KIC IDs cross-checked), NASA Exoplanet Archive KOIs, AAVSO VSX"
  result: "Three published exocomet hosts falling inside the top-4,000 brightness rank were excluded before target evaluation; 0/25 pre-audit survivors matched arXiv:2510.14687, and 25/25 were refuted by adversarial spacecraft, TPF, and rotator checks."
reported_to: "not yet"
---

## Plain-language summary
Evaporating exocomets and disintegrating minor bodies crossing bright A- and F-type stars produce distinctive asymmetric dips in starlight—a sharp drop followed by a slow dusty tail—that do not repeat on a fixed clock. Searching the 4,000 brightest Kepler A/F/G stars with an automated asymmetric template detector recovers the known Kepler exocomet benchmarks cleanly, yet shows that every new multi-quarter candidate in this sample traces back to spacecraft transients, pixel-level sensitivity drops, or spotted stellar rotation.

## Introduction
Only a handful of transiting exocomet host stars (such as `KIC 3542116`, `KIC 11084727`, and `KIC 8027456`) were found in the primary Kepler mission, mostly through visual inspection or single-dip searches vulnerable to instrumental artifacts. We executed a blinded, pre-registered GPU search across the 4,000 brightest Kepler A/F/G stars (`Teff = 6,000–8,992 K`, `Kp = 6.266–11.731`) to test for additional nonperiodic recurrent asymmetric dust-tail occultations while calibrating completeness and false-alarm rates end-to-end.

## Methods
After excluding the three published exocomet hosts within the top-4,000 brightness rank, we processed 65,848 DR25 long-cadence light-curve FITS files (`27.325 GB`, zero file errors) with severe `SAP_QUALITY` and post-SPSD masking, 9.0-day iterative sigma-clipped Savitzky-Golay detrending, and coherent sinusoidal pre-whitening. A 56-kernel exposure-integrated matched filter (20 forward dust-tail, 20 time-reversed, and 16 symmetric templates; verified against a 4-core CPU FP64 oracle to `1.74e-10` max relative error, zero argmax discrepancies, `25.08x` GPU speedup) required a `>= 6σ` asymmetric Q1–Q9 discovery dip blindly predicting a `>= 4σ` shape-matched dip (`±25%` stretch) in a different Kepler roll season during Q10–Q17, paired with dual `SAP/PDCSAP` corroboration and a strict-period BLS veto (`SDE >= 8.0`). All gates were frozen before target evaluation using 36 disjoint calibration stars, 1,000 paired pre-detrending injections (including inter- and intra-quarter gaps), and 999 full-family detector-peer null realizations (`3/999` exceedances, `FWER = 0.004`).

## Results
Mandatory controls passed blindly: `KIC 3542116` yielded 13 asymmetric dips `>= 4.5σ` and passed Q1–Q9 to Q10–Q17 different-season recurrence (`SURVIVOR`), `KIC 11084727` recovered its Q11 transit (`14.7σ` SAP / `15.3σ` PDC, `1,167 ppm`), and periodic disintegrating planet `KIC 12557548` was cleanly vetoed (`BLS SDE = 106.4` at `P = 0.65355 d`). Across `3,825` eligible stars (`175` excluded for `< 120 d` baseline in Q1–Q9 or Q10–Q17), pre-audit forward survivors (`25`, `0.65%`) showed no significant excess over paired time-reversed controls (`21`, `0.55%`; `z = +0.59`, one-sided binomial `p = 0.33`) or flux-inverted+reversed controls (`35`, `0.92%`). Adversarial forensics rejected all `25/25` forward survivors: 14 coincided with 6 multi-star global synchronous spacecraft epochs (`BKJD 132.37, 914.67, 1038.19, 1145.87, 1235.29, 1268.87`) or same-channel peers, 5 failed post-gap thermal settling/peer/dipole checks, 3 (`KIC 6114539`, `11904306`, `4245742`) were exposed by linearly detrended TPF pixel forensics as unflagged single-pixel SPSD dipoles (`spsd_rem_ratio < 0`, `dipole_lin = 0.74–1.03`, vs `+0.47–0.71` and `0.04–0.27` on positive controls), 1 (`KIC 9268159`) was a known KOI with a Q9 TPF dipole, and 2 (`KIC 8420801`, `6283862`) were VSX spotted rotators collapsing under alternate detrending.

| Stratum / Audit Metric | Result | Two-Sided 95% Bound / Detail |
|---|---:|---|
| Quiet adequately sampled injections (`1,500 / 2,000 ppm`) | `84.0% / 81.8%` | `63/75` and `54/66` (`σ <= 120 ppm`, `cov >= 85%`) |
| All-host injections incl. gaps (`1,500 / 2,000 ppm`) | `43.7% / 44.3%` | `73/167` and `74/167` (all gaps in denominator) |
| Blind eligible target sample | `0 / 3,825` | Raw `< 0.096%` (`< 0.12%` quiet `1,500–2,000 ppm`; `< 0.22%` all-host) |

## Discussion
This brightness-selected bound applies strictly to the searched Kepler A/F/G sample (`Kp <= 11.73`) and does not extrapolate to an unselected stellar population; 175 stars lacked sufficient Q1–Q9/Q10–Q17 baseline and single-event or very shallow (`< 400 ppm`) transits below our two-season recurrence threshold remain unconstrained. Extending identical multi-season pixel-dipole vetting to fainter Kepler A/F stars (`Kp = 11.7–14.5`) and multi-year TESS/PLATO light curves with simultaneous spectroscopic Ca II H&K monitoring is the decisive next step for discovering fainter transiting exocomet swarms.
