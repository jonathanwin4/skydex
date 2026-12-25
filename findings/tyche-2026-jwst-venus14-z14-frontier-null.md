---
id: tyche-2026-jwst-venus14-z14-frontier-null
name: "Calibrated 10-Band z > 14.44 Galaxy Frontier Null Across 14 Untouched Cycle 4 JWST VENUS (GO-6882) Lensing Clusters"
short_description: "14 untouched 10-band JWST VENUS clusters (132.5 arcmin²): 0 z>14.44 survivors, 0/9 neg FPs, Σ95<0.0238/arcmin²"
claim: >-
  A calibrated, pixel-level 10-band (F090W–F444W, including medium bands F210M, F300M, F410M) search for
  galaxies beyond MoM-z14 (z_spec = 14.44, Naidu et al. 2025) across 14 completely untouched Cycle 4 JWST
  VENUS (GO-6882) lensing clusters (132.52 arcmin² = 0.03681 deg² exact 5-band core overlap excluding 2.0"
  borders; 0% overlap with all 24 previously audited VENUS clusters and all 2,069 Skydex findings) yields
  0 vetted z > 14.44 galaxy candidates from 96,993 blind long-wavelength (F277W+F356W+F444W) detections
  (45,790 physical-PSF >=5σ sources, 1,150 pixel-level F150W+F200W dropouts, 299 10-band blue-clean
  dropouts). Both positive 4-model Bayesian SED finalists (PLCKG171-40.7 at Δχ² = +21.56 and MACSJ0429-0253
  at Δχ² = +5.67) and all 9 sign-inverted negative-image SED finalists (from 137,283 negative-image LW
  detections) are decisively refuted by Gate-2 10-band cutout forensics (bright-star JWST 6-pointed
  diffraction-spike knots, saturated-star halos, and LW negative snowballs/dead pixels; 0/9 physical-PSF
  negative false positives). Calibrated by blind SED recovery of MoM-z14 (Δχ² = +6.37, ΔBIC = +8.45) and
  JADES-GS-z14-0 (Δχ² = +14.22, ΔBIC = +16.30), rejection of CEERS-93316 (Δχ² = +3.69 < 5.0, best low-z
  M2 [O III] emitter at z = 4.85), and N = 2,800 real-pixel PSF-convolved synthetic z = 14.5–19.0
  injections (95.0% completeness at m_UV <= 27.7 AB, m_50% ≈ 28.15 AB), this sets a 95% CL surface-density
  upper limit Σ_95(z = 15–20, m_UV <= 27.7 AB) < 0.0238 arcmin⁻² (< 85.7 deg⁻²) and conservative unlensed
  (μ = 1) comoving UVLF limits φ_95% < 5.26, 5.31, 5.54, 6.16, 15.7 × 10⁻⁶ Mpc⁻³ mag⁻¹ at M_UV = −22.0,
  −21.5, −21.0, −20.5, −20.0.
claim_type: null-result
status: finding
kind: high-redshift-galaxy-null
topic: extragalactic
moving: false
hunt: redshift-frontier-z14
uat:
  - High-redshift galaxies
  - Lyman-break galaxies
  - James Webb Space Telescope
  - Galaxy clusters
discoverer: "Chris Korhonen (@ckorhonen) & Tyche-Astro v4.9"
discovered_date: "2026-12-22"
reported_to: "Skydex open hunt redshift-frontier-z14"
viewer: figure
coords: null
identifiers:
  - "JWST GO-6882 (VENUS, 14 disjoint clusters)"
  - "MoM-z14"
  - "JADES-GS-z14-0"
  - "CEERS-93316"
images:
  figure: "findings/assets/tyche-2026-jwst-venus14-z14-frontier-null/figure.webp"
  figure_caption: "Four-panel calibrated z > 14.44 frontier null across 14 untouched 10-band JWST Cycle 4 VENUS (GO-6882) lensing clusters (132.52 arcmin²): (A) blind real-sky 4-model SED controls recovering MoM-z14 (Δχ² = +6.37) and JADES-GS-z14-0 (Δχ² = +14.22) while flagging CEERS-93316 as a z = 4.85 M2 [O III] emitter (Δχ² = +3.69); (B) Gate-2 5\"×5\" F200W vs F356W forensic cutouts refuting both positive SED finalists (PLCKG171-40.7 and MACSJ0429-0253 diffraction-spike knots) and negative-image finalist MACSJ0451+0006 (saturated-star halo), alongside real in-field optically-dark recovery control MACSJ0159-0849; (C) empirical real-pixel synthetic PSF injection completeness across N = 2,800 injections (95.0% at m_UV <= 27.7 AB, m_50% ≈ 28.15 AB); (D) conservative unlensed (μ = 1) 95% CL comoving UVLF upper limits for z = 15–20 vs MoM-z14 and JWST DPL trends."
summary_rows:
  - label: Disjoint 10-band footprint
    value: "14 VENUS clusters (132.52 arcmin² / 0.03681 deg²)"
    dim: "GO-6882 (F090W–F444W + F210M/F300M/F410M); 0% overlap with 24 prior VENUS clusters & 2,069 Skydex findings"
  - label: Blind pixel funnel
    value: "96,993 LW → 1,150 dropouts → 2 SED → 0 survivors"
    dim: "Both positive SED finalists killed as JWST bright-star diffraction-spike knots; 0/9 physical-PSF neg FPs"
  - label: Controls & injections
    value: "MoM-z14 (+6.4) · GS-z14 (+14.2) · 2,800 real-pixel inj."
    dim: "95.0% completeness at m_UV ≤ 27.7 AB (m_50% ≈ 28.15 AB); median 5σ r=0.16\" F356W = 28.32 AB"
  - label: Calibrated 95% CL limits
    value: "Σ₉₅ < 0.0238 arcmin⁻² · φ₉₅(−21.0) < 5.54×10⁻⁶"
    dim: "z = 15–20, μ = 1 conservative unlensed UVLF (Mpc⁻³ mag⁻¹); V_eff = 5.40×10⁵ Mpc³ at M_UV = −21.0"
reproduce:
  command: "python3 findings/code/tyche-2026-jwst-venus14-z14-frontier-null/reproduce.py"
  files:
    - path: "findings/code/tyche-2026-jwst-venus14-z14-frontier-null/reproduce.py"
      description: "Pure-stdlib offline verification of 14-cluster footprint, selection funnel, injection completeness, and Planck 2018 95% CL UVLF limits"
    - path: "findings/code/tyche-2026-jwst-venus14-z14-frontier-null/summary.json"
      description: "Frozen quantitative audit summary: footprint, depths, funnel, 4-model SED controls, 2,800-injection completeness bins, Gate-2 top-5 pos & 9 neg ledgers, and 95% CL limits"
    - path: "findings/code/tyche-2026-jwst-venus14-z14-frontier-null/clusters_14_audit.csv"
      description: "Per-cluster 14-field ledger with coordinates, 5-band overlap areas, empirical 5-sigma depths, correlated-noise factors, pos/neg counts, and injection recovery"
provenance:
  data_inputs: "MAST public Cycle 4 JWST NIRCam Stage-3 i2d mosaics (SCI, ERR, WHT HDUs) across all 10 filters (F090W, F115W, F150W, F200W, F210M, F277W, F300M, F356W, F410M, F444W) for 14 untouched VENUS (GO-6882) lensing clusters: jw06882-o004, o008, o010, o013, o014, o016, o019, o020, o035, o040, o041, o043, o060, o061."
  observed_by: "NASA/ESA/CSA James Webb Space Telescope (NIRCam) — Cycle 4 VENUS Treasury Program (GO-6882)"
  dedup_checked:
    - "All 7 prior redshift-frontier-z14 Skydex findings (excluding all 11 VENUS clusters in jwst-38-fields, 12 in jwst-venus12-disjoint, and MS0451-0305 in jwst-minerva-mirage)"
    - "All 2,069 findings in the local Skydex archive by observation prefix, target name, and 15-arcmin sky-coordinate cone check (0% overlap, internal dedup CLEAR)"
---

## Overview

Prior Cycle 4 JWST VENUS (`GO-6882`) searches on Skydex audited 24 lensing clusters (`11` in `jwst-38-fields-z14-frontier-null`, `12` in `jwst-venus12-disjoint-z14-frontier-null`, and `MS0451-0305` in `jwst-minerva-mirage-ms0451-z14-frontier-audit`). Auditing MAST for all public `GO-6882` Stage-3 `i2d` mosaics reveals **14 additional completely untouched 10-band NIRCam lensing clusters** (`jw06882-o004` `MACSJ0035-2015`, `o008` `CLJ0152-1357`, `o010` `RXCJ0232-4420`, `o013` `MACSJ0257-2325`, `o014` `MACSJ0257-2209`, `o016` `PLCKG171-40.7`, `o019` `MACSJ0451+0006`, `o020` `MACSJ0429-0253`, `o035` `SPTJ2325-41`, `o040` `MACSJ2129-0741`, `o041` `SMACSJ2131-4019`, `o043` `RXCJ2211-0350`, `o060` `PLCKG004-19.5`, and `o061` `MACSJ0159-0849`) with **0% overlap** against all 2,069 existing Skydex findings. Every cluster has uniform 10-band NIRCam coverage (`F090W, F115W, F150W, F200W, F210M, F277W, F300M, F356W, F410M, F444W`), providing medium-band leverage (`F210M`, `F300M`, `F410M`) to break the `z ~ 4.9` `[O III]+Hβ` line-emitter degeneracy (`CEERS-93316` class) while probing the `z = 15–20` Lyman-break frontier beyond `MoM-z14` (`z_spec = 14.44`; Naidu et al. 2025).

## Pixel-Level Survey Footprint, Empirical Depths & Blind Detection

Across all 14 clusters, we streamed the `SCI` and `ERR` HDUs directly from MAST Stage-3 `i2d.fits` mosaics, aligned `F356W` and `F444W` onto the `F277W` pixel grid via exact WCS affine mapping, and eroded all mosaic borders by `2.0"`. The exact 5-band core overlap (`F150W + F200W + F277W + F356W + F444W`) totals **`132.52 arcmin²` (`0.03681 deg²`)**. Placing 1,500 random empty-sky `r = 0.16"` apertures per band per cluster directly measures both empirical `5σ` point-source depths and correlated-noise correction factors (`f_corr = σ_emp / σ_ERR ≈ 1.2–1.5`): median `5σ` (`r = 0.16"`) depths across the 14 clusters are **`F150W = 27.35`, `F200W = 27.53`, `F277W = 28.10`, `F356W = 28.32`, and `F444W = 28.31 AB`**.

Matched-filter detection (`S/N_stack >= 5.5`, `σ_PSF = 1.1 px`) on the correlated-noise-weighted `F277W + F356W + F444W` stack was executed identically on both **positive (`+SCI`)** and **sign-inverted negative (`-SCI`)** mosaics:
- **Positive sky (`+SCI`):** `96,993` raw LW peaks → `45,790` physical-PSF sources (`S/N >= 5.0` in `>= 2` LW bands and `F(0.32")/F(0.16") >= 0.98`) → `1,150` pixel-level `F150W + F200W` dropouts (`S/N_150 < 2.5` and `[S/N_200 < 2.5 or F200W − LW > 1.0]`).
- **Negative-image FAR control (`-SCI`):** `137,283` raw LW peaks → `1,387` physical-PSF sources → `235` negative-image dropouts.

## 10-Band Forced Photometry, 4-Model Bayesian SED Vetting & Controls

All `1,150` positive and `235` negative Stage-1 dropouts received direct pixel-level `r = 0.16"` forced aperture photometry across all 10 NIRCam bands (`F090W`–`F444W`). Requiring `max(S/N_090, S/N_115, S/N_150) < 2.0`, inverse-variance blue-stack `S/N < 2.5`, clean `F200W` dropout (`S/N_200 < 2.0` or `F200W − F277W > 1.3`), and `>= 2` LW bands `>= 5σ` left `299` positive and `95` negative 10-band blue-clean candidates. Each was fit against 4 competing physical SED models: **M0** (`z = 13.5–22.0` Lyman-break + UV slope `β ∈ [−3, −1]`, `k = 3`), **M1** (`z = 1.5–7.5` dusty/Balmer-break, `k = 4`), **M2** (`z = 2.0–7.5` extreme `[O III]+Hβ/Hα` line emitter, `k = 4`), and **M3** (Galactic L/T/Y brown dwarf, `k = 2`).

- **Blind Real-Sky SED Controls:** The exact 4-model fitter blindly recovers **`MoM-z14`** (`z_spec = 14.44`, `z_M0 = 15.2`, `Δχ² = +6.37`, `ΔBIC = +8.45`) and **`JADES-GS-z14-0`** (`z_spec = 14.32`, `z_M0 = 15.2`, `Δχ² = +14.22`, `ΔBIC = +16.30`), while flagging **`CEERS-93316`** (`z_spec = 4.91`) as an M2 `[O III]` line emitter at `z = 4.85` (`Δχ² = +3.69 < 5.0`).
- **Gate-2 Forensic Cutout Audit (`5"×5"` across all 10 bands):** Only **2 positive** and **9 negative** candidates passed `z_M0 >= 14.4`, `Δχ² >= 5.0`, `ΔBIC >= 3.0`:
  1. `PLCKG171-40.7` (`RA = 48.2381811, Dec = +8.3888984`, `z_M0 = 22.0`, `Δχ² = +21.56`): **Refuted** — bright-star 6-pointed JWST diffraction-spike knot (`conc_444 = 2.45`, `wht_min/med = 0.208`, `χ²_M0 = 45.3`).
  2. `MACSJ0429-0253` (`RA = 67.4055653, Dec = −2.9347073`, `z_M0 = 21.0`, `Δχ² = +5.67`): **Refuted** — bright-star horizontal diffraction-spike knot (`conc_444 = 2.52`, `box_max = 101.5σ`).
  3. All **9/9 negative-image finalists** are decisively refuted as saturated bright-star/BCG halo saddles (`6/9`) or LW-only negative snowballs/dead-pixel holes (`3/9`, `wht_min = 0`), yielding **`0/9` physical-PSF negative false positives**.
  4. Auditing runner-ups (`Δχ² = +4.1–4.7`) additionally confirms real compact optically-dark red-galaxy recovery in `MACSJ0159-0849` (`RA = 29.9252974, Dec = −8.7966688`, visible in `F200W/F210M + LW`, `Δχ² = +4.27`) and `RXCJ2211-0350` (`RA = 332.9288499, Dec = −3.7786101`, `Δχ² = +4.66`). **Final vetted `z > 14.44` survivors: 0.**

## Synthetic Injection Completeness & Calibrated 95% CL Upper Limits

Injecting `N = 2,800` PSF-convolved synthetic `z = 14.5–19.0` galaxies (`200` per cluster, `m_UV = 26.2–29.6 AB`) directly into the real `F277W/F356W/F444W` mosaics yields **`95.0%`** mean completeness at `m_UV <= 27.7 AB` (`97.4%` at `26.2–26.6`, `92.8%` at `27.2–27.7`, `m_50% ≈ 28.15 AB`). With `0` vetted survivors (`−ln 0.05 = 2.99573`), the 95% CL surface-density upper limit is **`Σ_95(z = 15–20, m_UV <= 27.7 AB) < 0.0238 arcmin⁻²` (`< 85.7 deg⁻²`)** (`< 0.0226 arcmin⁻²` raw geometric). In Planck 2018 cosmology (`H_0 = 67.4`, `Ω_m = 0.315`, `β = −2.0`, `90%` SED-vetting efficiency), conservative unlensed (`μ = 1`) comoving UVLF upper limits for `z = 15.0–20.0` are **`φ_95% < 5.26, 5.31, 5.54, 6.16, 15.7 × 10⁻⁶ Mpc⁻³ mag⁻¹`** at `M_UV = −22.0, −21.5, −21.0, −20.5, −20.0` (`V_eff` up to `5.69 × 10⁵ Mpc³`). All numbers are independently verified offline by `reproduce.py`.
