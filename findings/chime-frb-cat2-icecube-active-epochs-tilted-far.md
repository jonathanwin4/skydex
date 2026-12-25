---
id: chime-frb-cat2-icecube-active-epochs-tilted-far
name: "CHIME/FRB Catalog 2 Active-Epoch × IceCube ICECAT-1 Neutrino Search & Tilted-Resampling Tail-FAR Engine"
short_description: "CHIME/FRB Cat 2 repeater × IceCube alert null (0 hits) & exponentially tilted tail-FAR engine (30k–1.7×10^11×)"
claim: "Reproducing the published CHIME/FRB Catalog 2 × IceCube ICECAT-1 overlap (1,423 non-repeaters × 73 alerts; closest spatial pair FRB20190630C–IC190629A at +0.934213 d), we test whether observed repeating-FRB active burst epochs (239 accepted bursts across 58 repeaters, 216 merged ±1,000 s windows covering 439,907 s) correlate with high-energy neutrino track alerts and find 0 active-window coincidences (nearest time-only separation 4,407.20 s; all 58 leave-one-source-out scores 0; conditional ideal-uptime injection power 87.7%/98.3%/99.7%/100.0% for 1/2/3/5 alerts; idealized 90% UL ≤ 1 fixed linked alert, with missing detector uptime preventing a calibrated physical flux bound). In parallel, we release a reusable exponentially tilted importance-sampling and exact meet-in-the-middle sign-mask tail-FAR library (tilted_far.py, 11/11 tests passing) that agrees within 1.34 pooled SE against 10,000,000 brute-force Monte Carlo draws across all 7 nonzero 3,000-frequency scan benchmarks while achieving 30,486× to 1.71×10^11× variance-based sample reduction at ≤10^-6 tails, quantifying ~256,000× tail-FAR inflation at score 69 under 3% mild outliers (1.57×10^-7 vs. 6.15×10^-13 pure Gaussian) while demonstrating via real pre-veto scrambled Gaia DR4 controls (53/123,681 = 4.29×10^-4) that synthetic tails must never be transferred to real surveys without empirical calibration."
claim_type: archival survey
kind: multi-messenger-null-and-astrostatistics
uat:
  - "Radio transient sources"
  - "Neutrino astronomy"
  - "Importance sampling"
  - "Astrostatistics techniques"
moving: false
discoverer: "Brian Jordan (@bcjordan)"
discovered_date: "2026-12-22"
viewer: figure
images:
  figure: findings/assets/chime-frb-cat2-icecube-active-epochs-tilted-far/figure.webp
  figure_caption: "CHIME×ICECAT-1 active-epoch null & power, 10M-draw tilted-FAR parity, ~256,000× outlier inflation, and real Gaia controls."
  crosshair: false
  scale_label: "CHIME/FRB Cat 2 × IceCube ICECAT-1 active-epoch audit & exponentially tilted tail-FAR engine"
  cutout_label: "Summary plate, CHIME×ICECAT-1 sky & null ensembles, and tilted-FAR calibration & saved-score audits"
  cutouts:
    - src: findings/assets/chime-frb-cat2-icecube-active-epochs-tilted-far/figure.webp
      label: "Summary: CHIME×ICECAT-1 conditional power & null, 10M-draw tilted-FAR parity, sample-reduction scaling, and Gaia control warning"
    - src: findings/assets/chime-frb-cat2-icecube-active-epochs-tilted-far/chime_icecube_active_epoch_audit.webp
      label: "Part 1: 58 CHIME repeaters vs. 73 ICECAT-1 alerts (4 near-polar spatial-only pairs) and 100,000-draw idealized null ensembles"
    - src: findings/assets/chime-frb-cat2-icecube-active-epochs-tilted-far/tilted_far_parity_and_diagnostics.webp
      label: "Part 2: Standardized z-residuals across 12 independent benchmarks (max |z|=1.34 brute, 1.43 analytic), sign masks, and saved controls"
coords: null
identifiers:
  - "CHIME/FRB Catalog 2 (2025-12-31 Public Release)"
  - "IceCube ICECAT-1 Gold/Bronze Alert Tracks"
  - "FRB20190630C / IC190629A (Published Reference Pair)"
summary_rows:
  - label: overlap parity
    value: "1,423 FRBs × 73 alerts"
    dim: "Exact arXiv:2603.24983 check: 11 pairs <30 d, FRB20190630C–IC190629A (+0.934213 d), 0 within ±350 s"
  - label: repeater audit
    value: "0 hits (min |Δt| = 4,407.2 s)"
    dim: "239 bursts / 58 repeaters / 216 merged ±1,000 s windows (439,907 s); 0/100k in 4 null ensembles"
  - label: conditional power
    value: "87.7% / 98.3% / 99.7% / 100%"
    dim: "For 1 / 2 / 3 / 5 injected alerts; idealized 90% UL ≤ 1 fixed link (no uptime → no physical flux UL)"
  - label: tilted-FAR parity
    value: "max |z| = 1.34 · 30.5k–1.71×10^11×"
    dim: "Agrees vs. 10M brute-force draws (7 nonzero rows) & 5 analytic deep tails; 11/11 unit tests pass"
  - label: contamination & caveat
    value: "~256,000× synthetic · 53/123,681 Gaia"
    dim: "S=69: 1.57×10^-7 (3% σ=3) vs. 6.15×10^-13 (Gaussian), while real pre-veto Gaia is 4.29×10^-4"
reproduce:
  command: "python3 findings/code/chime-frb-cat2-icecube-active-epochs-tilted-far/reproduce.py"
  files:
    - path: findings/code/chime-frb-cat2-icecube-active-epochs-tilted-far/reproduce.py
      label: End-to-end verification of all 11 unit tests, CHIME×ICECAT-1 counts, tilted-FAR parity, and controls
    - path: findings/code/chime-frb-cat2-icecube-active-epochs-tilted-far/tilted_far.py
      label: Reusable exponentially tilted importance-sampling and exact meet-in-the-middle sign-mask library
    - path: findings/code/chime-frb-cat2-icecube-active-epochs-tilted-far/test_tilted_far.py
      label: Pytest unit-test suite (11 tests covering Gaussian/mixture tails, vetoes, sign masks, and guards)
    - path: findings/code/chime-frb-cat2-icecube-active-epochs-tilted-far/chime_icecube_summary.json
      label: Consolidated CHIME/FRB Cat 2 × ICECAT-1 overlap, null-ensemble, and conditional power results
    - path: findings/code/chime-frb-cat2-icecube-active-epochs-tilted-far/chime_repeaters.csv
      label: 58 CHIME/FRB Cat 2 repeaters in MJD [58324, 59214) with burst counts, windows, and leave-one-out scores
    - path: findings/code/chime-frb-cat2-icecube-active-epochs-tilted-far/comparison.csv
      label: 9-row 10M-draw brute-force vs. 12,000-draw tilted importance-sampling benchmark table
    - path: findings/code/chime-frb-cat2-icecube-active-epochs-tilted-far/deep_tails.csv
      label: Independent analytic Gaussian (10^-6 to 10^-12) and exact Student-t_3 aligned-sign (2^-40) checks
    - path: findings/code/chime-frb-cat2-icecube-active-epochs-tilted-far/sign_blocks.csv
      label: Exact 2^20 meet-in-the-middle vs. dense sign-mask enumeration parity and timing benchmarks
    - path: findings/code/chime-frb-cat2-icecube-active-epochs-tilted-far/saved_score_audits.csv
      label: Exact and empirical-max bookkeeping audits of pre-veto Gaia DR4 and Fermi-LAT saved control scores
  repo: null
  data_inputs: "CHIME/FRB Catalog 2 public CSV (https://assets.chime-frb.ca/catalogs/catalog2/releases/20251231/data/chimefrbcat2.csv) and pinned public IceCube ICECAT-1 Gold/Bronze alert track table (https://icecube.wisc.edu/data-releases/2023/04/icecat-1-the-icecube-event-catalog-of-alert-tracks/)."
credit:
  observed_by: "CHIME/FRB Collaboration; IceCube Collaboration; ESA Gaia DPAC; NASA Fermi-LAT Collaboration"
  measured_by: "Brian Jordan (@bcjordan)"
  found_by: "Brian Jordan (@bcjordan)"
data:
  survey: "CHIME/FRB Catalog 2; IceCube ICECAT-1; Gaia DR4; Fermi-LAT"
  release: "CHIME/FRB Catalog 2 (2025-12-31 release); IceCube ICECAT-1 Gold/Bronze alert tracks; public archival control summaries"
  usage_rules: "All catalog inputs are publicly released archival tables; only compact derived tables, reusable code, and summary plots are included."
known_check:
  date: "2026-12-22"
  sources:
    - "CHIME/FRB Catalog 2 (2025-12-31 release)"
    - "IceCube ICECAT-1 Alert Track Catalog"
    - "arXiv:2603.24983 (CHIME/FRB × IceCube overlap benchmark)"
  result: "Exact reproduction of the published non-repeater overlap benchmark (1,423 FRBs × 73 alerts, FRB20190630C–IC190629A at +0.934213 d, 0 matches within ±350 s); null result (0 coincidences) for repeating-FRB active-epoch neutrino correlation; validated reusable tilted-resampling engine."
reported_to: "not yet"
---

## Plain-language summary
We checked whether repeating fast radio bursts detected by CHIME line up in time and sky position with high-energy neutrino alerts from IceCube during their active bursting windows, and found zero coincidences—not even a single neutrino alert within 1,000 seconds of any repeater burst. Alongside this null result, we release and validate a fast statistical resampling tool (`tilted_far.py`) that measures extreme one-in-a-million to one-in-a-trillion false-alarm rates with tens of thousands to a hundred billion times fewer simulations, while showing directly on real survey controls why idealized synthetic noise models can underpredict real false alarms by orders of magnitude.

## Introduction
Repeating fast radio bursts (FRBs) could emit prompt high-energy neutrinos only during active bursting episodes, a hypothesis diluted by time-integrated coordinate searches. Separately, deep time-series and multi-messenger scans routinely encounter false-alarm thresholds (`10^-6` to `10^-13`) unreachable by brute-force Monte Carlo, yet real astronomical surveys often harbor non-Gaussian contamination that severely inflates extreme tails.

## Methods
For Part 1, we crossmatched the public CHIME/FRB Catalog 2 release (`4,539` unique `sub_num == 0` events from `5,045` rows) against IceCube `ICECAT-1` Gold/Bronze track alerts over MJD `[58324, 59214)`, first reproducing the published non-repeater benchmark (`arXiv:2603.24983`, §§2–4) before auditing all `239` accepted bursts from `58` repeaters (`49` sources / `230` bursts with `≥2` overlap bursts) merged into `216` `±1,000 s` windows (`439,906.9` source-seconds). Because public tables lack detector run masks and live exposure histories, we evaluated four idealized `100,000`-catalog null ensembles (quarter×2h sidereal cells, blocked day shifts, off-source RA rotations, and combined shift+rotation), an unconstrained quarter+RA diagnostic, `10,000` shift pseudoexperiments, a `100`-catalog dense interval oracle, and `2,000`-trial conditional signal injections at `1, 2, 3, 5` linked alerts. For Part 2, `tilted_far.py` implements exponentially tilted multi-direction importance sampling with exact mixture normalizers and optional deterministic vetoes (`scan`), exact meet-in-the-middle sign-mask enumeration (`sign_masks`), conditional heavy-tailed sign tilting (`sign_tilt`), and finite IID bootstrap maxima (`empirical_max`), benchmarked against `10,000,000` brute-force draws (`5,000,000` per noise law across a `3,000`-frequency paired-visit bank), analytic deep tails to `10^-12` and `2^-40`, and saved Gaia DR4 / Fermi-LAT control tables.

## Results
Part 1 reproduces every published benchmark count (`1,823` raw / `1,662` accepted overlap bursts, `1,423` non-repeaters, `73` alerts, `11` spatial pairs within `30 d` across `7` alerts, nearest pair `FRB20190630C–IC190629A` at `+0.934213 d`, `0` within `±350 s`; supplemental `100,000`-trial scramble `p = 0.2581` / `0.2559` vs. `0.254`). Among repeating FRBs, **zero alerts fall within `±1,000 s` of any accepted burst even before sky cuts** (nearest time-only separation `4,407.20 s`, `FRB20180908B–IC180908A`; all four spatial-only overlaps involve near-polar `IC190629A` at `87–407 d` lag; all `58` leave-one-source-out scores are `0`). All four local-direction-preserving idealized ensembles yield `0/100,000` positive catalogs (`p = 1.0`; unconstrained diagnostic `11/100,000`), while conditional injection recovery reaches `87.70%` (`86.18–89.11%`), `98.30%`, `99.70%`, and `100.00%` for `1, 2, 3, 5` added linked alerts (idealized conditional `90%` UL `≤ 1` fixed linked alert; `2.626` Poisson mean linked alerts at `0.877` plug-in efficiency).

In Part 2, all `11/11` unit tests pass, all `7` nonzero brute-force benchmarks agree within `1.34` pooled SE, and all `5` analytic/exact deep-tail checks (`10^-6` to `10^-12` and `Student-t_3` `2^-40`) agree within `1.43` SE:

| Benchmark / Audit | Reference / Exact | Tilted Estimate ± MC SE | Pooled `z` | Sample Reduction |
|---|---:|---:|---:|---:|
| Gaussian `S > 40` (5M brute) | `7 / 5M` (`1.40×10^-6`) | `(9.37 ± 0.22) × 10^-7` | `+0.87` | `154,517×` |
| Gaussian `S > 69` (5M brute) | `0 / 5M` (`< 7.38×10^-7`) | `(6.15 ± 0.17) × 10^-13` | — | `1.71 × 10^11×` |
| 3% Outliers `S > 60` (5M brute) | `12 / 5M` (`2.40×10^-6`) | `(1.47 ± 0.06) × 10^-6` | `+1.34` | `30,486×` |
| 3% Outliers `S > 69` (5M brute) | `0 / 5M` (`< 7.38×10^-7`) | `(1.57 ± 0.06) × 10^-7` | — | `414,603×` |
| Exact sign masks (`21×128`, `≥5.5`) | `1 / 1,048,576` (`11.4 ms` split) | `(8.80 ± 3.93) × 10^-7` | `+0.19` | `43.7×` vs. dense |
| Real Gaia DR4 scrambled (`≥69`) | `53 / 123,681` (`4.29×10^-4`) | `(4.28 ± 0.02) × 10^-4` | — | pre-veto control |

At `S = 69`, just `3%` mild (`σ = 3`) Gaussian contamination inflates the tail false-alarm probability by **`~256,000×`** (`1.573×10^-7` vs. `6.145×10^-13`), and real pre-veto scrambled Gaia DR4 controls (`53 / 123,681 = 4.29×10^-4`, 95% CI `[3.21, 5.60]×10^-4`) sit another `~2,720×` higher still.

## Discussion
In Part 1, missing detector uptime, run masks, effective areas, and neutrino spectral models preclude converting the `0`-hit active-epoch null into a calibrated detector `p`-value or physical neutrino flux upper limit; adding `FRB20201231A/B` from the full-calendar endpoint `[58324, 59215)` leaves the repeater and alert samples unchanged. In Part 2, tilted importance weights are exact only for the specified generative law, finite empirical resampling cannot extrapolate beyond observed support (e.g., `0/256` Fermi-LAT scrambled controls), and real survey tails (`53/123,681` pre-veto Gaia DR4 exceedances) diverge dramatically from idealized Gaussian or mild-mixture models because of differing scoring pipelines and unvetoed systematics. Decisive next steps are incorporating official CHIME/IceCube live-time exposure tables for a physical repeater neutrino flux bound and pairing `tilted_far.py` with empirical post-veto survey residual distributions before claiming deep-tail significance.
