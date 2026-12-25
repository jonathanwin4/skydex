---
id: tyche-2026-roman-pid1043-strong-lens-null
name: "Calibrated 5-Model Strong-Lens Null & Diffraction-Spike Audit in Virgin 8-Band NASA Roman PID 1043 (43 Skycells, 557 LRGs)"
short_description: "5-model Roman PID 1043 lens search (43 skycells, 557 LRGs): 0 vetted lenses, 0/30 neg FPs, Σ95 < 15.5–20.9 deg⁻²"
claim: >-
  A calibrated, multi-band 5-model competing-hypothesis search for galaxy-scale strong gravitational
  lenses across 43 previously unmined, full-fill (median 99.5%) 8-band (F062–F213) NASA Roman WFI
  skycells in Commissioning Program 1043 (292p46 + 296p46; 0.2096 deg² conservative deduplicated
  unique-core area, 0.2477 deg² raw filled area; median t_exp = 265.2 s in both F062 and F158;
  557 massive red early-type deflectors, 15.8 <= F158 <= 20.2 AB) yields 0 vetted multiply-imaged
  strong lenses after 2D elliptical Sersic host subtraction, 4-fold withheld azimuthal sector
  cross-validation, analytical Jacobian parity checks, and bright-star diffraction-spike vetting.
  Blindly calibrated by recovery of real doubly-imaged Roman strong lens POS_1023_J143800
  (Delta BIC = +30.0, 4-fold CV Delta chi^2 = +196.8, opposite Jacobian parity detA = -0.113 vs +0.202,
  outer SNR = 6.5), 0/30 false positives across real PID 1043 negative controls, and 68.3% overall
  (92.3% at 25 sigma) end-to-end recovery across 60 real-sky SIE+shear injections, this sets calibrated
  95% CL upper limits of Sigma_95 < 20.92 deg^-2 overall (< 15.48 deg^-2 at 25 sigma; < 0.787% and
  < 0.583% per massive red deflector) and quantifies a severe low-Galactic-latitude (b ~ +12 deg)
  Roman WFI 6-vane diffraction-spike impostor mode (12/19 Stage-1 finalists contaminated, including
  sole automated 5-model pass P1043_0165 at outer SNR = 56,056).
claim_type: null-result
status: finding
kind: strong-lens-null
topic: extragalactic
moving: false
hunt: strong-lenses-roman
uat:
  - Strong gravitational lensing
  - Gravitational lensing
  - Early-type galaxies
  - Nancy Grace Roman Space Telescope
discoverer: "Chris Korhonen (@ckorhonen) & Tyche-Astro v4.9"
discovered_date: "2026-12-22"
reported_to: "Skydex open hunt strong-lenses-roman"
viewer: figure
coords: null
identifiers:
  - "Roman PID 1043 (292p46 + 296p46)"
  - "POS_1023_J143800"
  - "POS_1061_J033105"
images:
  figure: "findings/assets/tyche-2026-roman-pid1043-strong-lens-null/figure.webp"
  figure_caption: "Six-panel calibrated 5-model strong-lens audit in virgin NASA Roman WFI Program 1043: (A) blind recovery of real doubly-imaged Roman lens POS_1023_J143800 (Delta BIC = +30.0, 4-fold CV = +196.8, opposite parity, clean outer SNR = 6.5); (B) sole automated 5-model pass P1043_0165 decisively refuted as a bright-star diffraction spike (outer SNR = 56,056); (C) morphologically rejected straight edge-on disk P1043_0410 (H_pair wins, Delta BIC = -73) and face-on ring galaxy P1043_0010 (H_ring wins, Delta BIC = -46); (D) 5-model competing-hypothesis decision plane separating real/injected SIE lenses from PID 1043 finalists and 30 negative controls; (E) N = 60 real-sky SIE+shear injection completeness curve (68.3% overall, 92.3% at 25 sigma); (F) calibrated 95% CL sky-density upper limits vs canonical galaxy-scale lens densities."
summary_rows:
  - label: Virgin 8-band footprint
    value: "43 skycells (0.2096 deg² core / 0.2477 deg² filled)"
    dim: "Roman PID 1043 (292p46 + 296p46), 0% overlap with all 17 prior strong-lenses-roman submissions"
  - label: Deflectors & survivors
    value: "557 LRGs → 19 Stage-1 → 0 vetted lenses"
    dim: "18/19 rejected by 5-model gate; 12/19 (incl. auto-pass P1043_0165) vetoed by diffraction-spike gate"
  - label: Blind controls & injections
    value: "POS_1023_J143800 recovered · 0/30 neg FP · 68.3% (92.3% @25σ)"
    dim: "N = 60 real-sky SIE+shear blue-arc injections onto real PID 1043 smooth LRG cutouts"
  - label: Calibrated 95% CL limit
    value: "Σ₉₅ < 20.92 deg⁻² overall (< 15.48 deg⁻² at 25σ)"
    dim: "< 0.787% (< 0.583% at 25σ) per massive red deflector; consistent with 1–5 deg⁻² canonical density"
reproduce:
  command: "python3 findings/code/tyche-2026-roman-pid1043-strong-lens-null/reproduce.py"
  files:
    - path: "findings/code/tyche-2026-roman-pid1043-strong-lens-null/reproduce.py"
      description: "Pure-stdlib offline verification of footprint area, controls, 19 finalists, spike vetoes, 60 injections, and 95% CL bounds"
    - path: "findings/code/tyche-2026-roman-pid1043-strong-lens-null/audit_summary.json"
      description: "Frozen quantitative audit summary including skycell metadata, positive/negative controls, bright-star halo metrics, and 95% CL limits"
    - path: "findings/code/tyche-2026-roman-pid1043-strong-lens-null/stage2_finalists_19.csv"
      description: "Full 5-model competing-hypothesis, 4-fold azimuthal CV, Jacobian parity, and bright-star veto ledger for all 19 Stage-1 finalists"
    - path: "findings/code/tyche-2026-roman-pid1043-strong-lens-null/injection_recovery_60.csv"
      description: "Per-injection parameters and blind end-to-end recovery results for 60 real-sky SIE+shear blue-arc injections"
provenance:
  data_inputs: "NASA Nancy Grace Roman Space Telescope public commissioning Program 1043 L3 drizzled coadds (0.055 arcsec/px, F062 & F158) and L4 source catalogs via STScI/MAST public S3 (s3://stpubdata/roman/public/1043/), plus control cutouts from Programs 1023 (220p53x57y42) and 1061 (054m53x60y59)"
  observed_by: "NASA Nancy Grace Roman Space Telescope Wide Field Instrument (WFI)"
  dedup_checked:
    - "All 17 prior Skydex strong-lenses-roman submissions (0% program and skycell overlap; >20 deg from NEP/EDFN/EDFS/Abell/M13)"
    - "All 2,009+ findings in the local Skydex archive (internal dedup CLEAR)"
---

## Executive Summary

We conducted a calibrated, modelling-first search for galaxy-scale strong gravitational lenses across **43 previously unmined, full-fill 8-band (`F062–F213`) NASA Roman Wide Field Instrument (WFI) skycells** in public Commissioning **Program 1043** (`292p46` and `296p46`, Galactic latitude $b \approx +10^\circ\text{–}+15^\circ$, median $E(B-V) = 0.150$, completely outside existing HST/Euclid deep lens catalogs and 100% disjoint from all 17 prior Skydex `strong-lenses-roman` submissions). Across a conservative deduplicated unique-core area of **$0.2096\ \mathrm{deg}^2$** ($0.2477\ \mathrm{deg}^2$ raw filled area; median fill factor $99.46\%$; median exposure $265.2\ \mathrm{s}$ in both `F062` and `F158`), we screened **557** deduplicated massive red early-type deflectors (`15.8 <= F158 <= 20.2 AB`, extinction-corrected `(F062 - F158)_0 >= 1.25`, `ellipticity <= 0.45`, `0.22" <= FWHM <= 3.5"`, `warning_flags == 0`) at native drizzled `0.055"/px` resolution.

![Six-panel calibrated 5-model strong-lens audit in virgin NASA Roman WFI Program 1043](assets/tyche-2026-roman-pid1043-strong-lens-null/figure.webp)

After blind calibration on real Roman strong-lens positive controls, 30 real `PID 1043` negative controls (`0/30` false positives), and **60 real-sky SIE+shear injections** (`68.3%` overall completeness; `92.3%` at `25σ`), **zero** multiply-imaged strong lenses survive all competing-model and bright-star diffraction-spike gates, yielding a calibrated 95% CL upper bound of **$\Sigma_{95} < 20.92\ \mathrm{deg}^{-2}$** overall (**$< 15.48\ \mathrm{deg}^{-2}$** for bright `25σ` arcs; **$< 0.787\%$** and **$< 0.583\%$** per massive red deflector). Equally important for future low-latitude Roman WFI lens surveys, our audit exposes a severe **6-vane diffraction-spike impostor mode** at $|b| \sim 12^\circ$: **12 of 19** (`63.2%`) Stage-1 blue tangential-arc finalists — including the sole automated 5-model pass **`P1043_0165`** ($\Delta\mathrm{BIC} = +325.3$, 4-fold CV $\Delta\chi^2 = +883.2$) — are caused by bright foreground stars casting diffraction spikes across the deflector annulus (`outer_max_snr_f062 = 56,055.9`).

## Methodology & 5-Model Competing-Hypothesis Pipeline

1. **Stage 1 — L4 Deflector Selection & 2D Elliptical Sérsic Host Subtraction:** For all 43 full-fill 8-band skycells in `PID 1043`, we crossmatched the `F158` and `F062` L4 source catalogs (`r < 0.35"`), deduplicated overlapping skycell borders (`1.5"`), and extracted `10" × 10"` (`181 × 181 px`) `F062` and `F158` L3 coadd cutouts for all **557** massive red early-type deflectors. Every cutout underwent two-pass asymmetric `3σ`-clipped 2D elliptical Sérsic host subtraction in both bands, followed by connected-component blue tangential-arc triage in the `0.45"–2.40"` Einstein-ring annulus (`SNR_arc_F062 >= 18`, `Delta(F062 - F158) <= -0.45`, gradient tangentiality `>= 0.10`, smooth `F158` host `RMS <= 0.045`).
2. **Stage 2 — Five-Model Competing-Hypothesis Engine:** Every Stage-1 finalist (`N = 19`) was fitted on the foreground-subtracted `F062` annulus (`0.50 r_arc` to `max(1.65 r_arc, r_arc + 0.65")`) against five explicit models convolved with the drizzled `F062` PSF (`σ = 1.15 px`):
   - `H_null`: pure sky noise;
   - `H_SIE+shear`: exact Kormann et al. (1994) analytic Singular Isothermal Ellipsoid plus external shear (multi-start global optimization, early-type axis ratio `0.55 <= q_l <= 0.99`, analytical Jacobian determinant $\det A$ parity check, and counter-image phantom veto);
   - `H_ring`: clumpy elliptical star-forming ring galaxy;
   - `H_spiral`: two-arm logarithmic spiral galaxy;
   - `H_pair`: unconstrained two-component elliptical Gaussian pair (projected companion / merger knot).
   A candidate passes the strict lens gate only if `H_SIE+shear` beats **all three** physical non-lens competitors in full-annulus BIC (`ΔBIC >= +15.0`) **and** in 4-fold withheld `90°` azimuthal-sector cross-validation (`CV Δχ² >= +20.0`), predicts opposite Jacobian parity ($\det A_1 \cdot \det A_2 < 0$), and avoids the phantom counter-image veto (`obs/pred >= 0.15` whenever `pred > 4σ`).
3. **Stage 3 — Automated Bright-Star & Diffraction-Spike Halo Veto:** In the outer `2.6"–4.9"` ring, we compute `outer_max_snr_f062` and `outer_frac10_f062` (fraction of outer pixels `> 10σ` above local sky). Targets with `outer_max_snr_f062 > 120` or `outer_frac10_f062 > 0.025` are automatically vetoed as bright-star / diffraction-spike contaminants.

## Blind Controls, Real-Sky Injections & Impostor Refutation

| Benchmark / Sample | N | Key Quantitative Result | Outcome |
| --- | ---: | --- | --- |
| Blind Positive Control `POS_1023_J143800` | 1 | `ΔBIC = +30.0`, `CV Δχ² = +196.8`, `detA = -0.113 vs +0.202`, `outer SNR = 6.5` | **RECOVERED** (Pass) |
| Single-Arc Control `POS_1061_J033105` | 1 | Stage-1 `SNR = 54.5, Δcol = -1.37`; no counter-arc (`ΔBIC = -149.7`, `outer SNR = 74.6`) | Separated (Single-Arc) |
| Real `PID 1043` Negative Controls | 30 | 20 smooth red LRGs + 10 messy/spiral non-lenses (`0 / 30` pass) | **0.0% FPR** |
| Real-Sky SIE+Shear Injections | 60 | Overall `41/60 = 68.3%` (`53.8%` @8σ, `66.7%` @12σ, `62.5%` @18σ, `92.3%` @25σ) | Calibrated Completeness |
| `PID 1043` Stage-1 Finalists | 19 | `18/19` rejected by 5-model gate (`H_pair` 15, `H_spiral` 2, `H_ring` 1); `12/19` spike-vetoed | **0 Vetted Lenses** |

### Key Refuted Impostors in `PID 1043`
- **`P1043_0165`** (`296p46x65y60`, `RA = 294.64529°, Dec = +46.45030°`): Sole automated 5-model pass (`ΔBIC = +325.3`, `CV Δχ² = +883.2`), decisively refuted by direct RGB visual inspection and our automated bright-star halo gate (`outer_max_snr_f062 = 56,055.9`, `outer_frac10_f062 = 0.0776`) — a saturated foreground star `~3.8"` NW casts a Roman WFI diffraction spike directly across the deflector annulus.
- **`P1043_0310`** (`296p46x68y61`): Compact projected blue companion (`ΔBIC = +8.9 < 15`, non-tangential compact morphology) near a faint diffraction spike.
- **`P1043_0410`** (`296p46x62y36`): Straight projected edge-on blue disk galaxy passing at `0.90"` from a compact red elliptical (`H_pair` wins, `ΔBIC = -73.2`, `CV = -68.7`).
- **`P1043_0010`** (`292p46x36y59`): Classic face-on star-forming ring/spiral galaxy (`H_ring` wins, `ΔBIC = -45.9`).

## Calibrated 95% CL Upper Limits & Reproducibility

With `N_obs = 0` vetted multiply-imaged strong lenses across our conservative deduplicated core area `A_eff = 0.20961 deg²` (`557` massive red deflectors), the Poisson 95% CL upper limit ($\lambda_{95} = -\ln 0.05 = 2.9957$) yields:
- **Overall (`C = 68.3%`):** $\Sigma_{95} < \mathbf{20.92\ \mathrm{deg}^{-2}}$ (`< 17.70 deg⁻²` raw filled area; **$< 0.787\%$** per massive red deflector).
- **High-SNR arcs (`25σ`, `C = 92.3%`):** $\Sigma_{95} < \mathbf{15.48\ \mathrm{deg}^{-2}}$ (**$< 0.583\%$** per massive red deflector).

These limits are consistent with canonical galaxy-scale strong-lens densities ($\sim 1\text{–}5\ \mathrm{deg}^{-2}$) and prior high-latitude Roman WFI null constraints (`PID 1089`: `< 24.8 deg⁻²`; 4-program audit: `< 9.7–25.9 deg⁻²`), while demonstrating that automated low-Galactic-latitude Roman lens searches **must** pair competing-model cross-validation with explicit outer-halo diffraction-spike vetoes.

Run `python3 findings/code/tyche-2026-roman-pid1043-strong-lens-null/reproduce.py` (pure Python 3 stdlib, offline) to verify all footprint totals, positive/negative controls, 19 finalists, spike vetoes, 60 real-sky injections, and exact 95% CL upper limits.
