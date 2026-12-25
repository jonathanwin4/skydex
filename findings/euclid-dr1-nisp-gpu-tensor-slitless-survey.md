---
id: euclid-dr1-nisp-gpu-tensor-slitless-survey
name: "Euclid DR1 NISP GPU Tensor-Core Slitless Survey (11.52M Spectra): 5 Compact Red Broad-Line LRDs, T8.0 Recovery, 255 Strong-Lens Redshifts & Calibrated DSPL / Binary-SMBH Bounds"
short_description: "11.52M Euclid DR1 NISP spectra (4,563x GPU speedup): 5 red broad-line LRDs, T8.0 recovery, 255 lens z & null bounds"
claim: "Using a parity-verified log-lambda cuFFT + FP16 Tensor-Core SVD engine (96,292 spectra/s; 4,563x vs. FP64 CPU direct lag, 95.0x vs. CPU FFT, max error 6.0x10^-6) with a mandatory >=3-roll opposite-polarity slitless grism veto (0.000% inverted-flux and 1/2-roll contaminant FP rates; 98.35% blind SPE line / 94.21% exact-z recovery at 73.6 km/s median velocity accuracy), we swept 12,953,751 combined (11,519,661 valid) Euclid DR1 NISP RGS spectra across 48,000 COMBSPEC files (1.84 TB) in 617.7 GPU-s. We isolate 5 visually verified compact red broad-line LRD / red Type-1 AGN candidates (PtProb=0.91-0.98, VIS-H=+1.15 to +2.40, FWHM=2,700-5,500 km/s, Delta-chi2=578-1,840, 3-4 rolls, zero prior spectroscopic redshifts, 3 misclassified as narrow-line galaxies by Euclid SPE) within 5,535 multi-roll broad-line emitters, measure 255 unique >=3-roll verified strong-lens NISP OBJ_ID redshifts (spanning 187 distinct lens systems), blindly recover the EDF-S T8.0 ultracool brown dwarf WISEA J035909.75-474056.8 across 2 visits / 7 rolls (TD_SNR=27.69 & 24.51; ~1.85\" proper-motion shift, ~132 mas/yr; while rejecting 2 z=2.20 QSO impostors), and place calibrated 95% CL upper bounds on double-source-plane strong lenses (<1.17% raw / <1.25% efficiency-corrected over 255 ELG lens spectra; <1.70% efficiency-corrected over 187 unique systems at 94.37% recovery, after rejecting single-z O I 8446 Seyfert-1 DSPL_01 and contam=8 artifact DSPL_02) and resolved double-peaked binary/recoiling SMBHs (<4.0x10^-7 per spectrum, 0 survivors at 64.67% recovery)."
claim_type: archival survey
kind: near-infrared-slitless-spectroscopy-survey
uat:
  - "Infrared spectroscopy"
  - "Active galactic nuclei"
  - "T dwarfs"
  - "Strong gravitational lensing"
  - "Supermassive black holes"
moving: false
discoverer: "Brian Jordan (@bcjordan)"
discovered_date: "2026-12-22"
viewer: figure
images:
  figure: findings/assets/euclid-dr1-nisp-gpu-tensor-slitless-survey/figure.webp
  figure_caption: "GPU throughput & FP64 parity (4,563x, max err 6.0x10^-6), blind controls & slitless vetoes, 11.52M-spectrum veto funnel, and 255 strong-lens redshifts + 5 compact red broad-line LRDs."
  crosshair: false
  scale_label: "Euclid DR1 NISP RGS (1.20-1.87 um, R~480) — 11,519,661 valid spectra across 434 tiles"
  cutout_label: "Survey summary plate, T8.0 blind recovery, 5 compact red broad-line LRDs, rejected impostors & multi-roll slitless veto diagnostics"
  cutouts:
    - src: findings/assets/euclid-dr1-nisp-gpu-tensor-slitless-survey/figure.webp
      label: "Summary plate: 4,563x GPU throughput & parity, blind controls/null vetoes, 11.52M-spectrum funnel, and 255 lens redshifts + 5 gold red LRDs"
    - src: findings/assets/euclid-dr1-nisp-gpu-tensor-slitless-survey/tdwarf_01_t8y0_recovery.webp
      label: "TDWARF_01 (blind recovery of EDF-S T8.0 dwarf WISEA J035909.75-474056.8): zero flux in 1.40 um H2O & 1.65 um CH4 troughs across 4 rolls"
    - src: findings/assets/euclid-dr1-nisp-gpu-tensor-slitless-survey/lrd_red_01.webp
      label: "LRD_RED_01 (OBJ_ID -505101666438389821): compact (PtProb=0.96) red (VIS-H=+2.40) broad Ha (z=1.468, FWHM=3,500 km/s, 3/3 rolls)"
    - src: findings/assets/euclid-dr1-nisp-gpu-tensor-slitless-survey/lrd_red_02.webp
      label: "LRD_RED_02 (OBJ_ID -559421890437802400): compact (PtProb=0.97) red (VIS-H=+1.96) broad Ha (z=1.759, FWHM=3,500 km/s, 4/4 rolls) + broad Hb at 1.34 um"
    - src: findings/assets/euclid-dr1-nisp-gpu-tensor-slitless-survey/lrd_red_03.webp
      label: "LRD_RED_03 (OBJ_ID -443725102352231008): compact (PtProb=0.98) red (VIS-H=+1.29) broad Ha (z=0.918, FWHM=5,500 km/s, 4/4 rolls; SPE=galaxy misclassified)"
    - src: findings/assets/euclid-dr1-nisp-gpu-tensor-slitless-survey/lrd_red_04.webp
      label: "LRD_RED_04 (OBJ_ID -405559114410220744): compact (PtProb=0.91) red (VIS-H=+1.24) broad Ha (z=0.918, FWHM=2,700 km/s, 3/3 rolls; SPE=galaxy misclassified)"
    - src: findings/assets/euclid-dr1-nisp-gpu-tensor-slitless-survey/lrd_red_05.webp
      label: "LRD_RED_05 (OBJ_ID 2306023361429446936): compact (PtProb=0.94) red (VIS-H=+1.15) broad Ha (z=1.481, FWHM=3,500 km/s, 4/4 rolls; SPE=galaxy misclassified)"
    - src: findings/assets/euclid-dr1-nisp-gpu-tensor-slitless-survey/tdwarf_02_rejected_qso.webp
      label: "TDWARF_02 (REJECTED impostor): bright VIS=17.97 z=2.20 QSO whose [O III]+Hb emission at 1.60 um mimicked the 1.58 um H-band T-dwarf peak"
    - src: findings/assets/euclid-dr1-nisp-gpu-tensor-slitless-survey/dspl_01_rejected_qso.webp
      label: "DSPL_01 (REJECTED single-z QSO): luminous z=0.7801 Seyfert-1 with O I 8446 Bowen fluorescence (15070 A) + [S III] 9531/Pa8 (16992 A)"
    - src: findings/assets/euclid-dr1-nisp-gpu-tensor-slitless-survey/dspl_02_rejected_contam.webp
      label: "DSPL_02 (REJECTED slitless contamination): severe 2D overlap (contam=8) with deep negative extraction troughs at 1.34 & 1.72 um"
    - src: findings/assets/euclid-dr1-nisp-gpu-tensor-slitless-survey/lens_dual_02_z2731.webp
      label: "EUCL-DR1-L013375 (verified multi-line strong lens): z_s=2.731 via [O II] 3727 (13907 A) + [O III] 4959/5007 (18493/18672 A) across 4/4 rolls"
    - src: findings/assets/euclid-dr1-nisp-gpu-tensor-slitless-survey/lens_dual_03_roll_veto.webp
      label: "EUCL-DR1-L011915 (textbook slitless roll veto): RGS000_0 zero-order contamination step at 1.40 um cleanly absent in RGS000_-4 & RGS180_4"
coords: null
identifiers:
  - "Euclid DR1 SIR_COMBINED_SPECTRA (NISP RGS)"
  - "WISEA J035909.75-474056.8 (EDF-S T8.0 Blind Recovery)"
  - "WISEA J032202.39-435020.8 (LRD_RED_01)"
  - "WISEA J034346.10-434648.8 (LRD_RED_02)"
  - "WISEA J025729.36-351323.0 (LRD_RED_03)"
  - "WISEA J024213.42-410119.1 (LRD_RED_04)"
  - "WISEA J152224.55+425640.6 (LRD_RED_05)"
summary_rows:
  - label: survey & speedup
    value: "11.52M spectra · 4,563× GPU"
    dim: "48,000 COMBSPEC files (1.84 TB) in 617.7 GPU-s; 96,292 sps kernel (95.0× vs CPU FFT), max err 6.0×10⁻⁶"
  - label: controls & vetoes
    value: "98.35% SPE · 0.000% null FP"
    dim: "94.21% exact-z (73.6 km/s med Δv), 94.37% DSPL inj., 0/33,226 inverted-flux & 0/137 1–2-roll contam FP"
  - label: red broad-line LRDs
    value: "5 Gold (of 5,535 vetted)"
    dim: "PtProb 0.91–0.98, VIS−H +1.15..+2.40, FWHM 2,700–5,500 km/s, 3–4 rolls; 3 misclassified SPE=galaxy"
  - label: T8.0 & lenses
    value: "1 T8.0 recovery · 255 lens z"
    dim: "Blind 2-visit (7-roll) recovery of EDF-S T8.0 WISEA J035909.75-474056.8 (~1.85\" PM); 2 QSOs rejected"
  - label: calibrated bounds
    value: "DSPL <1.25% (1.70% sys) · BSMBH <4.0×10⁻⁷"
    dim: "95% CL eff-corrected (<1.17% raw / 255 lens OBJ_IDs, 187 unique systems; 0/11.52M binary SMBHs)"
reproduce:
  command: "python3 findings/code/euclid-dr1-nisp-gpu-tensor-slitless-survey/reproduce.py"
  files:
    - path: findings/code/euclid-dr1-nisp-gpu-tensor-slitless-survey/reproduce.py
      label: Self-contained verification of all survey metrics, upper limits, catalogs, and live core-engine parity/veto tests
    - path: findings/code/euclid-dr1-nisp-gpu-tensor-slitless-survey/euclid_nisp_tensor_core.py
      label: Log-lambda cuFFT + FP16 Tensor-Core SVD engine, zero-Astropy FITS parser, and multi-roll slitless veto module
    - path: findings/code/euclid-dr1-nisp-gpu-tensor-slitless-survey/survey_summary.json
      label: Consolidated Phase 1 benchmarks/controls, Phase 2 production totals, Stage 3 vetting counts, and NED/OpenAlex checks
    - path: findings/code/euclid-dr1-nisp-gpu-tensor-slitless-survey/catalog_lrd_compact_red_gold.csv
      label: 5 visually verified compact red broad-line LRD / red Type-1 AGN candidates with MER photometry and SPE crossmatch
    - path: findings/code/euclid-dr1-nisp-gpu-tensor-slitless-survey/catalog_lrd_broadline_top500.csv
      label: Top 500 of 5,535 multi-roll-vetted broad-line emitters ranked by broad-line Delta-chi2
    - path: findings/code/euclid-dr1-nisp-gpu-tensor-slitless-survey/catalog_strong_lens_redshifts_255.csv
      label: 255 unique >=3-roll verified Euclid DR1 strong-lens NISP spectroscopic redshifts
    - path: findings/code/euclid-dr1-nisp-gpu-tensor-slitless-survey/catalog_tdwarf_forensic.csv
      label: Forensic disposition of multi-roll T/Y-dwarf survivors (1 confirmed T8.0 blind recovery + 2 rejected z=2.20 QSOs)
    - path: findings/code/euclid-dr1-nisp-gpu-tensor-slitless-survey/catalog_dspl_forensic.csv
      label: Forensic disposition of both multi-roll DSPL survivors (1 single-z O I 8446 Seyfert-1 + 1 contam=8 artifact)
  repo: null
  data_inputs: "Public ESA/NASA IRSA Euclid DR1 archive (s3://nasa-irsa-euclid-dr1/): 48,000 EUC_SIR_W-COMBSPEC_*.fits containers (1.84 TB across 434 Q1 Deep and ECLIPSE DR1 Strong-Lens tiles), MER_FINAL_CATALOG, SPE_PF_OUTPUT_CATALOG, VIS/NISP mosaic cutouts, and 2D SIR_SCIENCE_FRAME roll stamps."
credit:
  observed_by: "ESA Euclid Consortium (VIS and NISP instruments)"
  measured_by: "Brian Jordan (@bcjordan)"
  found_by: "Brian Jordan (@bcjordan)"
data:
  survey: "Euclid DR1 (NISP RGS Slitless Spectroscopy + VIS/NISP MER Photometry)"
  release: "Euclid Data Release 1 (DR1 / Q1 Deep Fields and Wide Strong-Lens Tiles)"
  usage_rules: "All inputs are publicly released Euclid DR1 archival products; only compact derived catalogs, reusable code, and compressed WebP diagnostic figures are committed."
known_check:
  date: "2026-12-22"
  sources:
    - "NED TAP cone search (AllWISE/extragalactic counterparts and redshifts)"
    - "OpenAlex literature search (exact WISEA designations across arXiv/A&A/ApJ/MNRAS)"
    - "Euclid DR1 SPE_PF_OUTPUT_CATALOG and MER_FINAL_CATALOG"
    - "Zhang et al. 2024 (A&A, DOI: 10.1051/0004-6361/202348769) & Mohandasan et al. 2026 (A&A, DOI: 10.1051/0004-6361/202660157)"
  result: "TDWARF_01 (OBJ_ID -597913616476826071) is an exact blind recovery of the published EDF-S T8.0 dwarf WISEA J035909.75-474056.8 (Zhang et al. 2024; Mohandasan et al. 2026). All 5 compact red broad-line LRD candidates (LRD_RED_01-05) have 0 OpenAlex literature matches and no prior spectroscopic redshifts in NED (LRD_RED_05 has an erroneous z=2.065 star catalog entry vs. NISP Ha z=1.4812); 3 were misclassified as narrow-line galaxies by Euclid SPE."
reported_to: "not yet"
---

## Plain-language summary
We built a GPU-accelerated slitless spectroscopy engine that analyzes 11.52 million Euclid near-infrared spectra in ten GPU-minutes—4,563× faster than standard CPU template scanning—while rejecting overlapping-spectrum artifacts across Euclid's four grism roll angles. Across 1.84 TB of Euclid DR1 data, the survey isolates five compact red broad-line AGN candidates missed or misclassified in prior catalogs, measures 255 verified strong-lens spectra, blindly recovers a known T8.0 brown dwarf across two visits, and places calibrated upper bounds on double-source-plane lenses and binary supermassive black holes.

## Introduction
Euclid's NISP red grism (`1.20–1.87 µm`, `R ~ 480`) delivers tens of millions of slitless spectra, enabling blind searches for obscured broad-line AGN ("Little Red Dots", LRDs), ultracool T/Y dwarfs, double-source-plane strong lenses (DSPLs), and resolved binary supermassive black holes (SMBHs). However, slitless overlap artifacts and the CPU cost of multi-pass continuum-nulled template searches over 10⁷ spectra severely limit naive surveys.

## Methods
We paired a zero-Astropy FITS binary parser (`max err = 0.0` vs. `astropy.io.fits`) with a two-pass log-$\lambda$ (`512` bins, `N_FFT = 1024`) batched `cuFFT` + FP16 Tensor-Core SVD engine (`euclid_nisp_tensor_core.py`) across `434` Euclid DR1 Q1 Deep and ECLIPSE Strong-Lens tiles (`48,000` `COMBSPEC` files, `1.84 TB`, `0` errors). Every raw trigger required `>= 3` independent `DITH1D` roll detections (`RGS000_0`, `RGS000_-4`, `RGS180_0`, `RGS180_4`), opposite dispersion polarity (`RGS000` and `RGS180`), leave-one-out `LOO SNR >= 4.5`, and 3rd-roll flux ratio `>= 0.35`. Phase 1 validation on `37,596` real spectra verified FP64 parity (`max |ΔSNR| = 6.0 × 10⁻⁶` for FP32 `cuFFT` + FP16 TC-SVD vs. FP64 CPU, outperforming FP16 `complex32` `cuFFT` max `1.73 × 10⁻²`), blind Euclid `SPE` ELG recovery (`98.35%` line / `94.21%` exact $z$, median $|\Delta v| = 73.6\text{ km/s}$, `n = 121`), synthetic injection recovery (`94.37%` DSPL, `70.67%` LRD, `64.67%` binary SMBH), and null FP rates (`0.000%` over `33,226` inverted-flux spectra, `0.000%` over `68` 1-roll + `69` 2-roll `SNR = 14` contaminants, `0.018%` shuffled).

## Results
Scoring `12,953,751` combined (`11,519,661` valid) spectra in `617.7` GPU-s (`96,292 spectra/s` kernel; `17,034–20,970 spectra/s` end-to-end) yielded `5,535` multi-roll broad-line emitters (`22,587` raw), `255` unique `>= 3`-roll strong-lens `OBJ_ID` redshifts across `187` distinct lens systems (`4,864` matched within `3.0"`), `3` unique T/Y-dwarf survivors (`6,569` raw), `2` DSPL survivors (`103,804` raw, `99.998%` vetoed), and `0` binary-SMBH survivors (`1,338` raw). Forensic `MER`/`SPE` enrichment and visual inspection of all finalists (`0.1"` VIS/NISP cutouts + 2D `SIR` roll stamps) establish:

| Target | `OBJ_ID` (Tile) | RA, Dec | Key Measurement | Disposition |
|---|---|---|---|---|
| `LRD_RED_01` | `-505101666438389821` (`102025510`) | `50.510, -43.839` | $z_{\rm H\alpha}=1.468$, `FWHM=3500`, `Δχ²=1069`, `VIS−H=+2.40`, `Pt=0.96` (`3/3`, `LOO=48.3`) | Compact red broad-line AGN (no prior $z$) |
| `LRD_RED_02` | `-559421890437802400` (`102025518`) | `55.942, -43.780` | $z_{\rm H\alpha}=1.759$, `FWHM=3500`, `Δχ²=712`, `VIS−H=+1.96`, `Pt=0.97` (`4/4`, `LOO=43.9`) | Compact red broad-line AGN + broad `Hβ` (`1.34 µm`) |
| `LRD_RED_03` | `-443725102352231008` (`102035546`) | `44.373, -35.223` | $z_{\rm H\alpha}=0.918$, `FWHM=5500`, `Δχ²=1840`, `VIS−H=+1.29`, `Pt=0.98` (`4/4`, `LOO=89.8`) | Compact red broad-line AGN (`SPE=galaxy` misclass.) |
| `LRD_RED_04` | `-405559114410220744` (`102028700`) | `40.556, -41.022` | $z_{\rm H\alpha}=0.918$, `FWHM=2700`, `Δχ²=578`, `VIS−H=+1.24`, `Pt=0.91` (`3/3`, `LOO=29.5`) | Compact red broad-line AGN (`SPE=galaxy` misclass.) |
| `LRD_RED_05` | `2306023361429446936` (`102139830`) | `230.602, +42.945` | $z_{\rm H\alpha}=1.481$, `FWHM=3500`, `Δχ²=795`, `VIS−H=+1.15`, `Pt=0.94` (`4/4`, `LOO=45.8`) | Compact red broad-line AGN (`SPE=galaxy`; NED err.) |
| `TDWARF_01` | `-597913616476826071` (`102021983`) | `59.791, -47.683` | `TD_SNR=27.69` & `24.51` (`2` visits / `7` rolls), zero `H₂O`/`CH₄` flux, `1.85"` PM | Blind recovery: EDF-S T8.0 `WISEA J035909.75-474056.8` |
| `TDWARF_02/03` | `-360577...` / `-610911...` | `36.06, -38.57` / `61.09, -48.80` | `TD_SNR=20.4` & `17.0` (`4/4` & `3/4` rolls) | **Rejected:** `z=2.20` QSO `[O III]+Hβ` impostors |
| `DSPL_01/02` | `229781...` / `269755...` | `229.78, +44.07` / `269.76, +76.12` | `16992 + 15070 Å` (`4/4`) / `17927 + 12878 Å` (`3/3`) | **Rejected:** single-$z$ `O I 8446` QSO / `contam=8` |

With zero confirmed DSPLs among `255` ELG strong-lens `OBJ_ID` spectra (`187` unique systems; `94.37%` recovery) and zero binary-SMBH survivors across `11,519,661` spectra (`64.67%` recovery), `95%` CL upper bounds are `< 1.17%` raw (`< 1.25%` efficiency-corrected per spectrum; `< 1.60%` raw / `< 1.70%` corrected per unique lens system) for NISP-bright DSPLs (`f_line ≳ 4 × 10⁻¹⁷ erg s⁻¹ cm⁻²`) and `< 2.60 × 10⁻⁷` raw (`< 4.02 × 10⁻⁷` corrected) per spectrum for resolved double-peaked SMBH binaries (`Δv ∈ [900, 3000] km/s`).

## Discussion
Visual vetting proved essential: `DSPL_01` revealed `O I λ8446` Bowen fluorescence absent from standard 26-line harmonic tables, `TDWARF_02/03` showed `z ≈ 2.20` QSO `[O III]+Hβ` emission mimicking the `1.58 µm` T-dwarf peak without VIS-dropout cuts, and literature cross-checking confirmed `TDWARF_01` as an exact blind recovery of the published EDF-S T8.0 dwarf `WISEA J035909.75-474056.8` (Zhang et al. 2024; Mohandasan et al. 2026) with `1.85"` (`~132 mas/yr`) motion over `~14 yr` (its empty MER SED panel reflects its faint VIS dropout). Only the top `250` of `5,535` broad-line emitters underwent full `MER`+visual enrichment here; completing `MER` cross-matching for all `5,535` emitters and obtaining higher-resolution slit spectroscopy of `LRD_RED_01–05` to deblend narrow `[N II]`/`Hα` and measure black-hole masses are the decisive next steps.
