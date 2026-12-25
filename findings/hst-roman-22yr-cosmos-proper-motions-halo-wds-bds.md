---
id: hst-roman-22yr-cosmos-proper-motions-halo-wds-bds
name: "22.5-Year HST-ACS (2004) to Roman Commissioning (2026) COSMOS Proper-Motion Catalog: 658 Three-Epoch Confirmed Movers"
batch_count: 658
short_description: "22.5-yr HST-to-Roman COSMOS PMs (0.67/0.56 mas/yr vs Gaia DR4): 658 3-epoch movers (49 WDs, 66 BDs, 203 subdwarfs)"
claim: "Cross-matching 1,002,020 HST COSMOS ACS F814W sources (2004.35) against 885,197 NASA Roman Commissioning Program 1049 Level-4 sources (F062/F158, 2026.84; 22.49-year baseline) with a local 2D linear warp anchored to 10,552 stationary compact galaxies yields zero-point residuals of (+0.041, +0.004) mas/yr and MAD-RMS of (1.084, 0.786) mas/yr on 5,276 held-out galaxies, and matches 315 blind Gaia DR4 COSMOS control stars with r = (0.9941, 0.9942) and MAD-RMS = (0.666, 0.561) mas/yr—3-5x sharper than ground-based HST-Subaru COSMOS proper motions and ~5.5 mag deeper than Gaia (9,046 of 9,832 Mode-1 point sources strictly below Gaia's limit). Requiring linear intermediate-epoch COSMOS2020 HSC (~2016) trajectories yields 658 three-epoch confirmed movers (609 wide movers vs 1.00 mean shifted-sky null across four shifts [0, 1, 1, 2], 99.84% empirical purity), including 529 strictly below Gaia DR4: 49 Halo White Dwarfs (50 total), 66 Cold Brown Dwarfs, 203 Halo Subdwarfs (204 total), and 211 Disk Stars (338 total). Cross-matching against prior Skydex COSMOS proper-motion entries by @pmcao, Anna Cao, and Alex Cao (2026-12-11) independently confirms 32 prior Skydex listings (including Roman J100000.94+023101.1 = HWD-1 and Roman J100010.66+020636.9 = CBD-3) while adding 267 strictly new below-Gaia three-epoch movers absent from all prior Skydex candidate and bulk tables (29 Halo WDs, 36 Cold BDs, 100 Halo Subdwarfs, 102 Disk Stars) plus 230 newly three-epoch-confirmed and classified movers from prior unvetted bulk rows. Direct 2004 HST vs 2026 Roman cutout inspection verifies 15/16 showcase targets executing crisp 0.77\"-2.42\" single-source jumps, with HWD-5 honestly flagged as falling on a Roman L3 mosaic chip gap (4 Epoch-3 L2 detections only)."
claim_type: archival survey
status: candidate
kind: proper-motion-catalog
uat:
  - "Proper motions"
  - "White dwarf stars"
  - "Brown dwarfs"
  - "Halo stars"
moving: false
discoverer: "Brian Jordan (@bcjordan)"
discovered_date: "2026-12-22"
viewer: figure
images:
  figure: findings/assets/hst-roman-22yr-cosmos-proper-motions-halo-wds-bds/astrometric-validation.webp
  figure_caption: "Astrometric validation over the 22.49-year HST-ACS (2004.35) to Roman Program 1049 (2026.84) baseline: blind Gaia DR4 positive controls (N=315, r=0.9941/0.9942, MAD-RMS 0.666/0.561 mas/yr), magnitude-binned precision vs published HST-Subaru (2-3 mas/yr), 5,276 held-out stationary compact galaxy null residuals (+0.041, +0.004 mas/yr), and ~5.5 mag depth extension beyond Gaia DR4."
  crosshair: false
  scale_label: "22.49-yr HST-ACS F814W (2004.35) -> COSMOS2020 HSC (~2016) -> Roman WFI Program 1049 (2026.84)"
  cutout_label: "Astrometric calibration, reduced proper motion & SED separation, and 2004-vs-2026 HST/Roman blink cutouts"
  cutouts:
    - src: findings/assets/hst-roman-22yr-cosmos-proper-motions-halo-wds-bds/astrometric-validation.webp
      label: "Blind Gaia DR4 controls (N=315), precision vs magnitude, 5,276 held-out galaxy null, and 5.5 mag depth gain"
    - src: findings/assets/hst-roman-22yr-cosmos-proper-motions-halo-wds-bds/rpm-3epoch-sed.webp
      label: "COSMOS 22.5-yr Reduced Proper Motion diagram, 3-epoch linear trajectory residuals (609 wide movers vs 1.00 null), and COSMOS2020 g-i vs i-Ks SEDs"
    - src: findings/assets/hst-roman-22yr-cosmos-proper-motions-halo-wds-bds/cutouts-halo-wds.webp
      label: "Top 8 below-Gaia Halo White Dwarfs (5.1\"x5.1\" HST F814W, Roman F062 & F158): 7/8 crisp jumps (0.77\"-2.42\"); HWD-5 sits on a Roman L3 mosaic chip gap"
    - src: findings/assets/hst-roman-22yr-cosmos-proper-motions-halo-wds-bds/cutouts-bds-controls.webp
      label: "Top 4 below-Gaia Cold Brown Dwarfs (including F062-dropout CBD-3 and new CBD-2), 2 Halo Subdwarfs, and 2 blind Gaia DR4 controls (8/8 crisp jumps)"
coords: null
identifiers: []
summary_rows:
  - label: baseline & frame
    value: "22.49 yr · 10,552 anchor galaxies"
    dim: "HST ACS F814W (2004.35; 1,002,020 src) vs Roman Prog. 1049 L4 (2026.84; 885,197 src); holdout bias (+0.041, +0.004) mas/yr"
  - label: Gaia DR4 controls
    value: "N = 315 · 0.666 / 0.561 mas/yr"
    dim: "Blind Pearson r = 0.9941 / 0.9942; 3-5x sharper than HST-Subaru (2-3 mas/yr) and ~5.5 mag deeper than Gaia"
  - label: 3-epoch movers
    value: "658 total · 529 below Gaia DR4"
    dim: "609 wide movers vs 1.00 shifted-sky null [0,1,1,2] (99.84% purity); 49 Halo WDs, 66 Cold BDs, 203 Halo Subdwarfs, 211 Disk"
  - label: Skydex provenance
    value: "267 strictly new · 230 bulk-only · 32 prior"
    dim: "Below-Gaia vs all 2,111 Skydex entries & prior 2026-12-11 COSMOS tables: 29 new Halo WDs, 36 new Cold BDs, 100 new Subdwarfs"
  - label: cutout audit
    value: "15 / 16 crisp jumps (0.77\"–2.42\")"
    dim: "7/8 Halo WDs (HWD-5 on L3 chip gap; 4 Epoch-3 L2 dets only) + 4/4 Cold BDs + 2/2 Subdwarfs + 2/2 Gaia controls"
reproduce:
  command: "python3 findings/code/hst-roman-22yr-cosmos-proper-motions-halo-wds-bds/reproduce.py"
  files:
    - path: findings/code/hst-roman-22yr-cosmos-proper-motions-halo-wds-bds/reproduce.py
      label: "Pure-stdlib verification of Gaia DR4 controls, held-out galaxy calibration, shifted-sky purity, population cuts, Skydex provenance, and cutout audit"
    - path: findings/code/hst-roman-22yr-cosmos-proper-motions-halo-wds-bds/summary.json
      label: "Complete astrometric calibration, magnitude-binned RMS, shifted-sky null counts, population tallies, and cutout audit metadata"
    - path: findings/code/hst-roman-22yr-cosmos-proper-motions-halo-wds-bds/cosmos_3epoch_confirmed_movers.csv
      label: "Full catalog of 658 three-epoch confirmed COSMOS movers (HST, COSMOS2020, Roman positions/photometry, PMs, H_I, class, and Skydex provenance)"
    - path: findings/code/hst-roman-22yr-cosmos-proper-motions-halo-wds-bds/cosmos_crown_jewels_verified.csv
      label: "16 visually inspected showcase targets (8 Halo WDs, 4 Cold BDs, 2 Halo Subdwarfs, 2 Gaia controls) with cutout status and prior-catalog provenance"
    - path: findings/code/hst-roman-22yr-cosmos-proper-motions-halo-wds-bds/gaia_dr4_blind_controls.csv
      label: "All 315 blind Gaia DR4 COSMOS positive control stars comparing 22.49-yr HST-Roman proper motions against Gaia DR4"
  repo: null
  data_inputs: "Public HST COSMOS ACS F814W catalog (cosmos_acs_iphot_200709.tbl, Leauthaud et al. 2007) and 030mas ACS tiles via IRSA; NASA Roman Space Telescope Commissioning Program 1049 L4 Parquet catalogs and L3 coadds (F062, F158) via STScI MAST public S3 (s3://stpubdata/roman/public/1049/); COSMOS2020 (Weaver et al. 2022) via IRSA; ESA Gaia DR4."
credit:
  observed_by: "NASA/ESA Hubble Space Telescope (COSMOS ACS Programs 9822 & 10092, PI N. Scoville); NASA Nancy Grace Roman Space Telescope (WFI Commissioning Program 1049, PI J. Jencson, STScI/MAST); Subaru/HSC & UltraVISTA COSMOS2020; ESA Gaia DR4"
  measured_by: "Brian Jordan (@bcjordan)"
  found_by: "Brian Jordan (@bcjordan), independently confirming 32 prior Skydex listings (including 27 candidates from @pmcao, Anna Cao & Alex Cao, 2026-12-11) and adding 267 strictly new below-Gaia three-epoch movers"
data:
  survey: "HST-ACS F814W (2004) + COSMOS2020 HSC (~2016) + NASA Roman WFI Program 1049 (2026)"
  release: "HST COSMOS ACS v2.0; COSMOS2020 Classic; Roman Program 1049 Public Commissioning Release (Dec 2026); ESA Gaia DR4"
  usage_rules: "All HST COSMOS, COSMOS2020, Roman Program 1049, and Gaia DR4 products are public, non-embargoed astronomical archives."
known_check:
  date: "2026-12-22"
  sources:
    - "Skydex full local index (2,111 findings as of 2026-12-22) plus full CSV cross-match (<3\") against roman-hst-cosmos-faint-proper-motion-candidates (76-row candidate/known/unverified table & 3,812-row PM catalog) and roman-j100000-023101-fast-white-dwarf-candidate (@pmcao, Anna Cao, Alex Cao, 2026-12-11)"
    - "ESA Gaia DR4 (blind positive-control validation and below-Gaia membership flagging)"
    - "OpenAlex, arXiv, and AAVSO VSX via pre-claim audit across all 16 visually verified showcase targets"
    - "SIMBAD (CDS simbad.cds.unistra.fr returned HTTP 404 and Harvard simbad.cfa.harvard.edu TAP timed out on 2026-12-22; SIMBAD novelty is therefore marked incomplete and recorded honestly rather than assumed clear)"
  result: "Of 529 below-Gaia three-epoch confirmed movers, 32 match prior Skydex listings (27 published candidates, 2 unverified, and 1 known object from @pmcao et al. 2026-12-11—including HWD-1 = Roman J100000.94+023101.1 and CBD-3 = Roman J100010.66+020636.9—plus 2 entries from other Skydex surveys), 230 appear only as unvetted rows in @pmcao's 3,812-star PM catalog, and 267 (29 Halo WDs, 36 Cold BDs, 100 Halo Subdwarfs, 102 Disk Stars) are strictly new to Skydex—including visually verified HWD-3, HWD-4, HWD-8, and CBD-2."
reported_to: "not yet"
---

## Plain-language summary

Combining archival 2004 Hubble Space Telescope COSMOS images with late-2026 NASA Roman Space Telescope commissioning data creates a 22.5-year space-based astrometric baseline reaching ~5.5 magnitudes deeper than Gaia. Anchored to 10,552 stationary background galaxies and verified across intermediate-epoch 2016 Subaru/HSC COSMOS2020 imaging, our catalog confirms 658 three-epoch moving stars—including 49 faint halo white dwarfs, 66 cold brown dwarfs, and 203 halo subdwarfs below Gaia's limit—while crediting prior Skydex listings and adding 267 strictly new below-Gaia movers.

## Introduction

Sub-milliarcsecond-per-year proper motions below Gaia's faint limit (`G ~ 21`) isolate ancient Milky Way halo white dwarfs, metal-poor subdwarfs, and cold brown dwarfs in deep extragalactic fields. Ground-based HST–Subaru COSMOS proper motions reached `~2–3 mas/yr`, whereas HST ACS (`0.03"/px`) to Roman WFI (`0.055"/px` coadds) over two decades achieves sub-`mas/yr` precision to `I814 ~ 26`. Building on the pioneering 48-exposure HST–Roman COSMOS proper-motion candidates of `@pmcao, Anna Cao, and Alex Cao` (`2026-12-11`, `roman-hst-cosmos-faint-proper-motion-candidates` and `roman-j100000-023101-fast-white-dwarf-candidate`), we process all `2,674` public Roman Program `1049` Level-4 catalogs, calibrate blindly against Gaia DR4, and deliver a full-provenance 658-mover catalog.

## Methods

We matched `1,002,020` HST COSMOS ACS `F814W` sources (`2004.35`) against `885,197` unique Roman Commissioning Program `1049` Level-4 sources (`246,557` multi-detection across `F062` and `F158`, `2026.84`; `Δt = 22.49 yr`). Raw HST coordinates carry a `(-77.41, +1.00) mas` frame offset and `(51.8, 45.4) mas` MAD distortion relative to Roman's ICRF frame, removed via a local 2D linear warp (`k = 60`, Gaussian `σ = 40"`, `2.8σ` MAD clipping) fitted to `10,552` isolated stationary compact galaxies and validated on `5,276` held-out galaxies plus `315` blind Gaia DR4 control stars (`G = 18.0–21.2`, `RUWE < 1.4`).

Point sources were matched in Mode 1 (`dtheta <= 0.80"`, `9,832` stars, `9,046` below Gaia) and Mode 2 wide hunting (`0.28" < dtheta <= 3.50"`), requiring a linear intermediate-epoch **COSMOS2020** (HSC `~2016`) detection (`c20_frac_along ~ 0.28–0.80`, `c20_perp < 65 mas`) tested against four `±15"` shifted-sky nulls. Populations were separated using reduced proper motion `H_I = I814 + 5 log10(μ["/yr]) + 5` and HST + Roman + COSMOS2020 colors: **Halo WDs** (`H_I >= 19.0`, `I814 >= 20.0`, `I814 - F158 <= 0.85`, `i - Ks <= 0.60`, `g - i <= 2.0`), **Cold BDs** (`I814 >= 21.0`, `I814 - F158 >= 1.65` or `F062 - F158 >= 3.2` with `i - Ks >= 1.2` or `g - i >= 4.0` with `i - Ks >= 1.4`), **Halo Subdwarfs** (`H_I >= 18.0`, `I814 >= 20.0`), and **Disk Stars**.

## Results

On `5,276` held-out galaxies, the warp yields zero-point bias `(+0.041, +0.004) mas/yr` and MAD-RMS `(1.084, 0.786) mas/yr` across `I814 = 19–23.8`. On `315` blind Gaia DR4 controls, we obtain Pearson `r = (0.9941, 0.9942)`, offset `(-0.381, -0.081) mas/yr`, and `MAD-RMS = (0.666, 0.561) mas/yr`—**`3–5×` sharper** than HST–Subaru (`2–3 mas/yr`) and **`~5.5 mag` deeper** than Gaia. In the wide three-epoch channel, **`609` real movers** compare against **`1.00` mean shifted-sky null** (`[0, 1, 1, 2]`, **`99.84%` empirical purity**), yielding **`658` confirmed three-epoch movers** (`529` strictly below Gaia DR4). Cross-matching within `3"` against all `2,111` Skydex findings and both 2026-12-11 `@pmcao` COSMOS tables separates independent confirmations from net-new discoveries:

| Population | 3-Epoch Total | Below Gaia | Strictly New to Skydex | Prior Bulk Only | Prior Listed Confirmed |
|---|---:|---:|---:|---:|---:|
| **Halo White Dwarfs** | `50` | **`49`** | **`29`** | `2` | `18` (`16` `@pmcao`) |
| **Cold Brown Dwarfs** | `66` | **`66`** | **`36`** | `24` | `6` (`6` `@pmcao`) |
| **Halo Subdwarfs** | `204` | **`203`** | **`100`** | `96` | `7` (`5` `@pmcao`) |
| **Disk Stars** | `338` | **`211`** | **`102`** | `108` | `1` |
| **TOTAL** | **`658`** | **`529`** | **`267`** | **`230`** | **`32`** |

Visual inspection of 2004 HST `F814W` and 2026 Roman `F062`/`F158` cutouts (`5.1"×5.1"`) confirms **`15/16` crisp single-source jumps (`0.77"–2.42"`)**, while **`HWD-5` falls on a Roman L3 mosaic chip gap** (4 Epoch-3 L2 detections only). Eight showcase targets independently confirm `@pmcao` (2026-12-11) candidates—led by **`HWD-1`** (`Roman J100000.94+023101.1`, `μ = 107.67 mas/yr`, `Δθ = 2.421"`, `H_I = 23.17`) and F062-dropout **`CBD-3`** (`Roman J100010.66+020636.9`, `I814 = 25.48`, `F158 = 21.51`, `I814 - F158 = +3.97`, `μ = 42.35 mas/yr`, `c20_perp = 6.58 mas`)—while **`HWD-3`**, **`HWD-4`**, **`HWD-8`**, and **`CBD-2`** are visually verified, strictly new below-Gaia discoveries (plus **`CBD-4`** from a prior unvetted bulk row):

| Tag | Class | RA, Dec (2026.84) | `I814 / F062 / F158 / Ks` | `μ` (mas/yr) | `Δθ` (`"`) | `H_I` | Status & Provenance |
|---|---|---|---|---:|---:|---:|---|
| **`HWD-3`** | `HALO_WD` | `149.86963, +2.27059` | `22.25 / 22.33 / 22.98 / 23.37` | **44.12** | **0.992** | 20.47 | PASS · Strictly new |
| **`HWD-4`** | `HALO_WD` | `149.96360, +2.15113` | `22.59 / 22.94 / 22.79 / 23.15` | **38.91** | **0.875** | 20.54 | PASS · Strictly new |
| `HWD-5` | `HALO_WD` | `150.39945, +2.77847` | `22.36 / 22.61 / 22.66 / 23.08` | 35.91 | 0.808 | 20.13 | L3 chip gap (L2 only) · New |
| **`HWD-8`** | `HALO_WD` | `150.08137, +2.11863` | `23.78 / 24.26 / 24.03 / 24.56` | **34.16** | **0.768** | 21.44 | PASS · Strictly new |
| **`CBD-2`** | `COLD_BD` | `149.84461, +2.03536` | `23.18 / 25.51 / 21.22 / 21.22` | **46.43** | **1.044** | 21.52 | PASS · Strictly new |
| **`CBD-4`** | `COLD_BD` | `149.89749, +2.12601` | `21.38 / 23.91 / 19.30 / 19.29` | **39.13** | **0.880** | 19.34 | PASS · Prior bulk only |
| **`HWD-1`** | `HALO_WD` | `150.00393, +2.51696` | `23.01 / 23.42 / 23.26 / 23.70` | **107.67** | **2.421** | 23.17 | PASS · Confirms `@pmcao` |
| **`CBD-3`** | `COLD_BD` | `150.04441, +2.11024` | `25.48 / drop / 21.51 / 20.97` | **42.35** | **0.952** | 23.62 | PASS · Confirms `@pmcao` |

## Discussion

Classes are photometric and reduced-proper-motion designations without parallaxes or spectra: cool white dwarfs near `I814 - F158 ~ 0.4–0.8` can overlap extreme subdwarfs, and optical dropouts absent from 2004 HST `F814W` are excluded by first-epoch selection. Key caveats are: (1) `HWD-5` requires Epoch-3 L2 pixel inspection to resolve its L3 chip gap; (2) CDS SIMBAD returned HTTP 404 and the Harvard SIMBAD mirror timed out on `2026-12-22`, leaving SIMBAD completeness unverified beyond Gaia DR4, OpenAlex, arXiv, VSX, and all `2,111` Skydex entries; and (3) individual HST `DATE-OBS` varies by `±0.9 yr` around `2004.35` (`~4%` individual scale scatter). Fourth-epoch JWST COSMOS-Web positions (`2023–2024`) and NIR spectroscopy of our newly identified below-Gaia targets (`HWD-3`, `HWD-4`, `HWD-8`, `CBD-2`, `CBD-4`) provide the decisive confirmation test.
