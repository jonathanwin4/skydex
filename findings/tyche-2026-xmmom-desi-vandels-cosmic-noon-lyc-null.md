---
id: tyche-2026-xmmom-desi-vandels-cosmic-noon-lyc-null
name: "XMM-OM SUSS6.0 UVM2/UVW2 x DESI DR1 & VANDELS DR4 Cosmic Noon (z = 1.50–3.50) Lyman-Continuum Leaker Audit"
short_description: "XMM-OM UVM2/UVW2 × DESI+VANDELS Cosmic Noon LyC audit (3,353 gal, 70 QSOs): 0/14 hits, f_LyC<0.15% (≤21.5 AB)"
claim: >-
  A five-model competing-hypothesis archival audit (H0 no-LyC + exact SVO non-LyC red-wing leak,
  H1 true non-AGN Lyman-continuum leaker, H2 hidden 4XMM-DR14 X-ray AGN / featureless BL Lac,
  H3 ESA Gaia DR4 foreground star / DC white dwarf / optical blend, and H4 XMM-OM quality-flag /
  off-axis empty-sky scattered-light artifact / Redrock ZWARN=0 false-z) cross-matches 34,652
  XMM-Newton Optical Monitor (XMM-OM SUSS6.0) UVM2 (2334 A, zero optical red-leak; 28,459 >=3sig
  sources, median 3sig depth 21.77 AB) and UVW2 (2147 A; 9,366 >=3sig sources, median 21.15 AB)
  detections across 55.62 deg^2 against 74,630 spectroscopically confirmed z = 1.50–3.50 sources
  from ultra-deep DESI DR1 SV1+SV3 (73,981) and ESO VANDELS DR4 (649) — bridging the untouched
  Cosmic Noon gap (z = 1.65–2.45) between prior GALEX FUV (z = 0.65–0.96) and HST WFC3/UVIS
  (z = 2.45–4.10) Skydex audits with 0/2,009 internal identifier overlaps. Across 6,250 in-FoV
  spectroscopic targets (3,353 non-AGN galaxy tests including 746 in the pure red-leak-free
  z = 1.85–3.50 window where UVM2/UVW2 achieves 93.7–99.9% rest-frame <912 A LyC purity, plus
  2,897 QSOs), the pipeline blindly recovers 70/70 in-survey DESI QSO positive controls
  (z = 1.500–2.445; 28 at z >= 1.85; 67/70 = 95.7% co-spatial 4XMM-DR14 X-ray detections) and
  forensically eliminates all 14/14 raw galaxy UV matches (<=3.0 arcsec) to yield 0/3,353 vetted
  Cosmic Noon LyC leakers: 3/14 H2 hidden X-ray AGN / featureless BL Lacs (DESI 39633140901219370,
  39628417146029126 with 4XMM DET_ML = 9,111, and 39628417146031639 with broad Mg II +7.0sig),
  3/14 H3 Gaia DR4 foreground stars / high-PM DC white dwarf / optical blends (including dual-band
  UVM2+UVW2 impostor DESI 39628501820640886 killed by Gaia DR4 pm = 57.10 mas/yr and featureless
  1D spectrum, plus VANDELS_CDFS_019185 at pm = 4.28 mas/yr), and 8/14 H4 artifacts / false-z
  triggers (including Redrock ZWARN=0 false-z DESI 39628417146030082 with deltachi2 = 12.2 and
  0 spectral lines, VANDELS_CDFS_020583 with qf = 1, and 6 off-axis empty-sky noise spikes with
  g_om = 25.66–29.54). A 5,000-trial real-noise injection-recovery grid establishes calibrated
  95% CL upper limits of f_LyC < 0.12% (all 3,353) / < 0.52% (z >= 1.85) / Sigma_95 < 0.070 deg^-2
  at m_LyC <= 21.0 AB (C = 77.2%), f_LyC < 0.15% / < 0.69% / Sigma_95 < 0.092 deg^-2 at
  m_LyC <= 21.5 AB (C = 58.3%), and f_LyC < 0.25% / < 1.12% / Sigma_95 < 0.150 deg^-2 at
  m_LyC <= 22.0 AB (C = 36.0%).
claim_type: null-result
status: verified
kind: lyman-continuum-null-bounds
moving: false
hunt: high-z-lyman-continuum-leakers
uat:
  - "Reionization"
  - "Lyman-break galaxies"
  - "Starburst galaxies"
  - "Ultraviolet photometry"
  - "Active galactic nuclei"

discoverer: "Chris Korhonen (@ckorhonen)"
discovered_date: "2026-12-22"

viewer: figure

images:
  figure: "findings/assets/tyche-2026-xmmom-desi-vandels-cosmic-noon-lyc-null/figure.webp"
  figure_caption: >-
    Five-model XMM-OM SUSS6.0 UVM2/UVW2 x DESI DR1 SV1/SV3 + VANDELS DR4 Cosmic Noon Lyman-continuum
    audit. (A) Exact SVO XMM-OM UVM2 (2334 A, zero optical red-leak), UVW2 (2147 A), and UVW1
    (2947 A control) rest-frame <912 A LyC purity curves vs redshift, highlighting the untouched
    Cosmic Noon gap (z = 1.65–2.45) between prior GALEX and HST UVIS audits. (B) Forensic
    astrometric offset vs UV - g_LS(OM centroid) plane contrasting 70 in-survey QSO positive
    controls (67/70 = 95.7% 4XMM-DR14 X-ray detected) against all 14 forensically eliminated galaxy
    matches (3 H2 hidden 4XMM AGN/BL Lacs, 3 H3 Gaia DR4 star/WD/blends, 8 H4 empty-sky/qf/false-z
    artifacts), leaving the clean H1 LyC acceptance box strictly empty (0/14). (C) Real DESI DR1
    coadded 1D optical spectra of flagship Redrock ZWARN=0 impostors DESI 39633140901219370
    (featureless X-ray/IR BL Lac, B-arm S/N = 22.1) and DESI 39628501820640886 (pm = 57.10 mas/yr
    DC white dwarf), both lacking high-z emission lines. (D) 5,000-trial real-noise completeness
    curves and calibrated 95% CL upper limits on f_LyC across m_LyC = 20.0–23.0 AB.

identifiers:
  - "DESI 39633140901219370 (XMMOM J160410.2+432615, H2 BL Lac)"
  - "DESI 39628417146029126 (XMMOM J125721.4+265239, H2 4XMM ML=9111 AGN)"
  - "DESI 39628501820640886 (XMMOM J130558.4+305354, H3 Gaia pm=57.1 DC WD)"
  - "DESI 39628417146030082 (XMMOM J125735.6+270632, H4 Redrock false-z)"
  - "VANDELS_CDFS_019185 (XMMOM J033230.5-274459, H3 Gaia pm=4.28 star blend)"

summary_rows:
  - label: "Non-AGN galaxy tests (in FoV)"
    value: "3,353 (746 at z = 1.85–3.50)"
  - label: "Blind QSO positive controls"
    value: "70/70 UV (67/70 = 95.7% 4XMM X-ray)"
  - label: "Raw galaxy matches (<=3.0\")"
    value: "14 -> 0 vetted survivors (3 H2, 3 H3, 8 H4)"
  - label: "95% CL limit (m_LyC <= 21.5 AB)"
    value: "f_LyC < 0.15% (all) / < 0.69% (z>=1.85), Sigma_95 < 0.092 deg^-2"
  - label: "Internal Skydex dedup"
    value: "0/2,009 identifier overlaps (CLEAR)"

reproduction:
  script: "findings/code/tyche-2026-xmmom-desi-vandels-cosmic-noon-lyc-null/reproduce.py"
  command: "python3 findings/code/tyche-2026-xmmom-desi-vandels-cosmic-noon-lyc-null/reproduce.py"
  expected: "PASS"
---

## Executive Summary

All six prior Skydex `high-z-lyman-continuum-leakers` submissions probed either the low-redshift GALEX FUV window (`z = 0.65–0.96`, plus `z = 0.26–0.45` Green Peas) or the higher-redshift HST WFC3/UVIS window (`z = 2.45–4.10`), leaving the **Cosmic Noon gap (`z = 1.65–2.45`)** and the **XMM-Newton Optical Monitor (`XMM-OM SUSS6.0`)** archive completely untouched. Here we execute the first calibrated five-model Lyman-continuum (LyC) audit of **34,652 XMM-OM UVM2/UVW2 (`>= 3σ`) UV detections** across **55.62 deg²** of overlap with **74,630 ultra-deep spectroscopic targets** from **DESI DR1 SV1+SV3** (`73,981` unique spectra) and **ESO VANDELS DR4** (`649` secure `z = 1.50–3.50` galaxies in CDFS and UDS).

Using exact SVO `XMM/OM.UVM2` (`λ_eff = 2333.6 Å`, zero optical red-leak) and `XMM/OM.UVW2` (`λ_eff = 2147.3 Å`) transmission curves, co-spatial **4XMM-DR14 X-ray (`xsa.v_epic_source_cat`)** imaging on the exact same XMM-Newton pointings, **ESA Gaia DR4** astrometry, **Legacy Survey DR10** pixel cutouts, and real **DESI DR1 1D coadded spectra**, we audit **6,250 in-FoV targets** (`3,353` non-AGN galaxy tests + `2,897` QSOs):

1. **Blind positive controls**: The pipeline blindly recovers **70/70** in-survey DESI QSOs (`z = 1.500–2.445`, including `28` at `z >= 1.85` and `16` at `z >= 2.00`), of which **67/70 (95.7%)** are independently confirmed as co-spatial 4XMM-DR14 X-ray sources.
2. **Forensic elimination of 14/14 raw galaxy matches**: Every single one of the 14 raw `<= 3.0"` galaxy UV matches is decisively eliminated (`0/3,353` vetted survivors), uncovering a systematic **DESI DR1 Redrock `ZWARN=0` misclassification hazard** in which featureless-continuum X-ray BL Lacs and high-proper-motion DC white dwarfs are misclassified as `z = 1.53–1.68` galaxies.
3. **Calibrated 95% CL upper limits**: A 5,000-trial real-noise injection-recovery grid bounds bright Cosmic Noon LyC leakers to **`f_LyC < 0.12%` (`m_LyC <= 21.0 AB`)**, **`< 0.15%` (`<= 21.5 AB`)**, and **`< 0.25%` (`<= 22.0 AB`)** across all 3,353 non-AGN galaxy tests, and **`< 0.52%` / `< 0.69%` / `< 1.12%`** in the strictly pure (`>= 93.7%` `< 912 Å`) `z = 1.85–3.50` subsample (`N = 746`).

---

## 1. Archival Data, SVO Filter Purity & Disjointness

- **XMM-OM SUSS6.0 (`xsa.v_om_source_cat`)**: Queried via ESA XMM-Newton XSA TAP across 77 cones covering 100% of DESI SV1+SV3 (`z = 1.50–3.00`, `ZWARN=0`) and VANDELS DR4 (`z = 1.50–3.50`, `zflg ∈ {3,4,13,14,23,24}`). Yields **34,652 unique UV sources** (`28,459 UVM2 >= 3σ`, median 3σ depth `21.77 AB`, p90 `22.69 AB`; `9,366 UVW2 >= 3σ`, median `21.15 AB`, p90 `22.17 AB`) spanning **55.62 deg²** (`2,472` occupied `0.15° × 0.15°` sky cells).
- **Exact SVO Rest-Frame `< 912 Å` Purity**: Integrating the official SVO filter transmission curves (`XMM/OM.UVM2`, `XMM/OM.UVW2`, `XMM/OM.UVW1`) weighted by photon flux (`T(λ)/λ` for a flat `f_ν` continuum):
  - **UVM2 (`2333.6 Å`)**: `78.9%` pure LyC at `z = 1.70`, `93.65%` at `z = 1.85`, **`98.48%` at `z = 2.00`**, **`99.54%` at `z = 2.15`**, and **`99.94%` at `z = 2.50`** (zero optical red-leak beyond 3000 Å).
  - **UVW2 (`2147.3 Å`)**: `80.72%` at `z = 1.50`, `93.90%` at `z = 1.70`, `96.88%` at `z = 1.85`, and `98.31%` at `z = 2.00`.
- **DESI Redrock `z = 1.70` Galaxy Template Ceiling**: Auditing all `1,233,947` DESI DR1 SV1+SV3 dark-time spectra confirms that Redrock `SPECTYPE='GALAXY'` templates hard-clip at `z = 1.70` (`0` galaxies at `z >= 1.70`). Combining DESI `GALAXY` (`z = 1.50–1.70`, `2,501` in-FoV), DESI non-PSF `QSO` (`z = 1.70–3.00`, `214` in-FoV), and ultra-deep 20–80h VLT/VIMOS **VANDELS DR4** secure non-AGN galaxies (`z = 1.50–3.50`, `638` in-FoV) yields **3,353 non-AGN galaxy tests** (`2,569` at `z = 1.50–1.70`, `66` at `z = 1.70–2.00`, `223` at `z = 2.00–2.60`, `495` at `z = 2.60–3.50`; `746` at `z >= 1.85`).
- **Internal Skydex Dedup**: Cross-checking all 14 target IDs and XMM-OM IAU names against all **2,009** existing Skydex findings in `/tmp/skydex-audit/findings/` confirms **0 overlaps (CLEAR)**; none of the 6 prior `high-z-lyman-continuum-leakers` findings uses XMM-OM UVM2/UVW2.

---

## 2. Five-Model Forensic Vetting of All 14 Galaxy Matches

Every `<= 3.0"` galaxy match was evaluated against five competing hypotheses: **H0** (no-LyC + SVO red-wing leak), **H1** (true non-AGN LyC leaker: `sep <= 1.5"`, `qf == 0`, no 4XMM X-ray counterpart, no Gaia DR4 proper motion, confirmed spectral lines, physical `UV - g_om >= -1.8`), **H2** (hidden 4XMM-DR14 X-ray AGN / BL Lac), **H3** (Gaia DR4 foreground star / DC white dwarf / optical blend), and **H4** (XMM-OM artifact / off-axis empty-sky noise / Redrock `ZWARN=0` false-z).

| # | Survey & Target ID | z | sep (") | Band (AB, S/N) | 4XMM-DR14 | Gaia DR4 | g_sp / g_om | Model | Forensic Kill Mechanism |
|---:|---|---:|---:|---|---|---|---|---|---|
| 1 | `VANDELS_CDFS_020583` | 3.4932 | 0.89 | UVW2 22.35 (3.7σ) | none | none | 26.07 / 26.42 | **H4** | XMM-OM `qf = 1` artifact + unphysical `UVW2 - g = -3.72` |
| 2 | `VANDELS_CDFS_023052` | 3.1702 | 2.54 | UVW2 21.60 (3.0σ) | none | none | 26.14 / 29.54 | **H4** | Off-axis 2.54" 3.0σ noise spike on empty sky (`UV - g = -7.94`) |
| 3 | `VANDELS_CDFS_003347` | 2.8010 | 2.54 | UVW2 21.38 (3.2σ) | none | none | 23.76 / 26.40 | **H4** | Off-axis 2.54" 3.2σ noise/ghost on empty sky (`UV - g = -5.02`) |
| 4 | `VANDELS_CDFS_019185` | 2.5734 | 2.80 | UVM2 21.75 (6.2σ) | none | `G=19.43, pm=4.28` | 24.42 / 20.00 | **H3** | Gaia DR4 foreground star blend (`sep_om = 0.42"`, 4.4 mag brighter) |
| 5 | `VANDELS_CDFS_006129` | 2.4360 | 2.31 | UVW2 21.79 (5.3σ) | none | none | 24.92 / 27.30 | **H4** | Off-axis 2.31" CDFS scattered-light artifact (`UV - g = -5.51`) |
| 6 | `DESI 39633140901219370` | 1.6751 | 0.65 | UVM2 18.76 (23.2σ) | `F=2.1e-14` | `G=17.99, pm=0.01` | 19.12 / 19.24 | **H2** | Featureless X-ray/IR BL Lac (`W1-W2=+0.58 AB`, B-S/N=22.1, 0 lines) |
| 7 | `DESI 39628417146029126` | 1.6280 | 0.24 | UVM2 21.99 (6.5σ) | `F=7.9e-14, ML=9111` | `G=20.59, pm=1.84` | 21.28 / 21.40 | **H2** | X-ray-loud BL Lac / AGN (`DET_ML = 9,111`, 0 emission lines) |
| 8 | `DESI 39627664629174657` | 1.5758 | 2.40 | UVM2 21.52 (4.3σ) | none | none | 23.01 / 21.43 | **H3** | Off-axis 2.40" optical/IR blend (`g_om` 1.58 mag brighter, `W1-W2=+2.20`) |
| 9 | `DESI 39628417146030082` | 1.5698 | 0.15 | UVM2 21.84 (7.4σ) | none | none | 22.02 / 22.01 | **H4** | Redrock `ZWARN=0` false-z (`dchi2=12.2`, 0 lines) + 46.4% red-wing leak |
| 10 | `DESI 39627914966205709` | 1.5593 | 2.79 | UVM2 22.61 (3.5σ) | none | none | 23.38 / 26.81 | **H4** | Off-axis 2.79" 3.5σ noise spike on empty sky (`UV - g = -4.20`) |
| 11 | `DESI 39628417146031639` | 1.5471 | 1.38 | UVM2 19.65 (13.3σ) | `F=2.2e-14, ML=28` | `G=19.56, pm=0.09` | 20.16 / 20.02 | **H2** | X-ray broad-line AGN (`DET_ML = 28`, broad `Mg II +7.0σ`) |
| 12 | `DESI 39628501820640886` | 1.5332 | 0.34 | UVM2 20.51 / UVW2 20.83 | none | `G=19.69, pm=57.10` | 20.07 / 20.01 | **H3** | High-PM DC white dwarf (`pm = 57.10 mas/yr`, featureless 1D spec) |
| 13 | `DESI 39632986294980754` | 1.5321 | 2.29 | UVM2 22.35 (3.2σ) | none | none | 24.29 / 25.66 | **H4** | Off-axis 2.29" 3.2σ noise spike on empty sky (`UV - g = -3.31`) |
| 14 | `DESI 39628449274399644` | 1.5258 | 1.89 | UVM2 21.79 (3.5σ) | none | none | 23.82 / 26.52 | **H4** | Off-axis 1.89" 3.5σ noise spike on empty sky (`UV - g = -4.73`) |

---

## 3. Calibrated 5,000-Trial Completeness & 95% CL Upper Limits

Drawing 5,000 Monte Carlo trials per magnitude bin from the empirical 3σ local depth distributions of all 28,459 UVM2 and 9,366 UVW2 detections (with Rayleigh `σ = 0.45"` astrometric matching within `1.5"`), the 95% CL Poisson upper limits (`λ_95 = 2.9957`) are:

| Apparent `m_LyC` (AB) | `C_UVM2` | `C_UVW2` | `C_comb` | `f_LyC,95` (all 3,353) | `f_LyC,95` (`z >= 1.85`, 746) | `Σ_95` (deg⁻²) |
|---:|---:|---:|---:|---:|---:|---:|
| 20.0 | 95.7% | 89.0% | 94.2% | < 0.09% | < 0.43% | < 0.057 |
| 20.5 | 91.1% | 77.8% | 88.1% | < 0.10% | < 0.46% | < 0.061 |
| 21.0 | 82.7% | 57.8% | 77.2% | < 0.12% | < 0.52% | < 0.070 |
| 21.5 | 64.8% | 35.3% | 58.3% | < 0.15% | < 0.69% | < 0.092 |
| 22.0 | 41.2% | 17.4% | 36.0% | < 0.25% | < 1.12% | < 0.150 |
| 22.5 | 20.5% | 7.6% | 17.6% | < 0.51% | < 2.28% | < 0.305 |
| 23.0 | 8.3% | 2.5% | 7.0% | < 1.27% | < 5.72% | < 0.767 |

---

## 4. Offline Verification & Reproducibility

All frozen evidence (`evidence.json`, `vetted_14_galaxies.csv`, `qso_70_controls.csv`) and the pure-stdlib verification script `reproduce.py` are bundled under `findings/code/tyche-2026-xmmom-desi-vandels-cosmic-noon-lyc-null/`. Run:

```bash
python3 findings/code/tyche-2026-xmmom-desi-vandels-cosmic-noon-lyc-null/reproduce.py
```
