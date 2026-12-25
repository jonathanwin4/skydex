---
id: ogle-five-survey-binary-period-errors-desi-cgm
name: "Five-Survey Eclipsing-Binary Period Error Census (1.35M OGLE-IV Ground Truth, 82.84% Gaia DR4 Apparent-Eccentricity Trap) & DESI DR1 Transverse Mg II / C IV CGM Coherence Audit"
short_description: "Gaia DR4 fake-eccentricity trap (82.8% wrong periods) across 174k EBs & DESI DR1 Mg II/C IV CGM coherence"
subtitle: "1,348,679 OGLE-IV EBs vs 174,273 matches across 5 surveys · 94,986 DESI DR1 QSOs (103,350 projected pairs)"
claim: "Two archival catalog audits quantify major systematic traps and separate physical signal from pipeline artifacts. (1) Benchmarking 174,273 published eclipsing binaries across five surveys against 1,348,679 visually inspected OGLE-IV OCVS systems (shifted +20\" RA null 0.00-0.24%) establishes the period-error hierarchy: ZTF Chen+2020 1.67% wrong (84.9% sidereal-day aliases), VSX non-OGLE 3.16% wrong (exposing a 4.3x OGLE-ingestion circularity bias vs 0.74% all-VSX), Gaia DR4 VariEclipsingBinary (144,821) 10.39% wrong (Contact 1.36% vs Detached 14.86%, climbing to 37.81% at 3-10 d and 48.81% at 10-30 d), ASAS-SN 16.23% (24.18% 2P when d2/d1 < 0.2), and TESS Prsa+2022 19.05% (4/21, 100% pure P/2). Among 11,320 Gaia DR4 binaries with apparent high eccentricity (|phi_sec - phi_prim - 0.5| > 0.08), 82.84% have the wrong period (33.12% P/2, 47.57% sparse/alias/harmonic, 2.15% 2P) versus 1.93% among 115,809 circular systems; a frozen LMC-to-SMC catalog-only diagnostic reaches 91.77% precision (29.30% recall) with 3 cuts and 76.15% precision / 69.65% recall (max-F1 = 0.733) via 9-feature logistic regression, confirming that simultaneous P >= 95% and R >= 70% requires raw epoch photometry. (2) Across 94,986 DESI DR1 parent QSOs (32,321 C IV; 270,529 Mg II absorbers), 10 pairs in the 1\"-3\" fiber-spill/lens zone and 121 lensed/dual QSOs (|Delta z_QSO| <= 0.05) inflate 10-150 kpc Mg II coincidence 2.9x (11.43% to 33.33%). On 103,350 pure projected pairs (Delta theta >= 3\", |Delta z_QSO| > 0.05) against 999x shifted-z nulls, Mg II reaches 11.43% (36.0x null, Z = +11.9 sigma) at 10-150 kpc and 1.91x (Z = +11.3 sigma) at 3.5-5.0 pMpc (r_5% = 136 kpc), while C IV reaches 22.22% (Z = +8.0 sigma) at 10-150 kpc and 6.38% (15.9x, Z = +9.3 sigma) at 300-500 kpc (r_5% = 359 kpc; 2.5x stronger at W_0 >= 0.7 A). The conditional C IV | Mg II test (1.6 <= z <= 2.1) fails the close-pair power gate at 0.1-1 pMpc (N = 82, 8.0% power for 2x boost, opposite sky-half signs) and returns a clean null at 2-5 pMpc (Z = -0.39, p = 0.788)."
claim_type: archival-audit
status: candidate
kind: binary-period-and-cgm-audit
uat:
  - "Eclipsing binary stars"
  - "Catalogs"
  - "Circumgalactic medium"
  - "Quasar absorption line spectroscopy"
moving: false
discoverer: "Brian Jordan (@bcjordan)"
discovered_date: "2026-12-22"
viewer: figure
images:
  figure: findings/assets/ogle-five-survey-binary-period-errors-desi-cgm/fig1_ogle_five_survey_period_census.webp
  figure_caption: "Five-survey eclipsing-binary period error taxonomy against 1.35M OGLE-IV ground-truth systems, Gaia DR4 orbital-period cliff (48.8% wrong at 10-30 d), 82.8% Gaia DR4 apparent-eccentricity trap, and frozen LMC-to-SMC diagnostic precision-recall curve."
  crosshair: false
  scale_label: "1.35M OGLE-IV vs 174k EBs (5 Surveys) & 94,986 DESI DR1 Quasars"
  cutout_label: "Five-survey binary-period census and DESI DR1 transverse Mg II / C IV CGM coherence audit"
  cutouts:
    - src: findings/assets/ogle-five-survey-binary-period-errors-desi-cgm/fig1_ogle_five_survey_period_census.webp
      label: "Five-survey EB period error taxonomy (174,273 matches), Gaia DR4 period cliff, 82.8% apparent-eccentricity trap & frozen LMC->SMC PR curves"
    - src: findings/assets/ogle-five-survey-binary-period-errors-desi-cgm/fig2_desi_metal_absorber_coherence.webp
      label: "DESI DR1 pure projected C IV & Mg II coherence (10 kpc to 5 pMpc), 2.9x lens/fiber-spill inflation catch, and conditional C IV | Mg II power/null test"
coords: null
identifiers:
  - "OGLE-IV OCVS Eclipsing Binaries (1,348,679 Systems)"
  - "Gaia DR4 VariEclipsingBinary (144,821 Matched Systems)"
  - "DESI DR1 C IV & Mg II Absorber VACs (94,986 Parent QSOs)"
  - "DESI TARGETID 39627891528434423 / 39627891528434398"
summary_rows:
  - label: Five-survey EB error census
    value: "1.67% (ZTF) -> 10.39% (Gaia DR4) -> 19.05% (TESS)"
    dim: "174,273 EBs vs 1,348,679 OGLE-IV (+20\" null 0.00-0.24%); VSX non-OGLE 3.16% vs 0.74% all-VSX (4.3x circularity)"
  - label: Gaia DR4 fake-eccentricity trap
    value: "82.84% wrong at |Δφ - 0.5| > 0.08 (N = 11,320)"
    dim: "33.12% P/2 + 47.57% sparse/alias + 2.15% 2P vs 1.93% circular (N = 115,809); 48.8% wrong at 10-30 d"
  - label: Frozen LMC->SMC diagnostic
    value: "91.8% prec (3 cuts) · 76.2% P / 69.7% R (LogReg)"
    dim: "Max-F1 = 0.733 (any wrong), 0.632 (P/2); catalog-only falls short of simultaneous P>=95% & R>=70%"
  - label: DESI lens/fiber-spill & CGM profile
    value: "2.9x Mg II inflation catch · +11.9σ Mg II / +9.3σ C IV"
    dim: "Pure Δθ>=3\", |Δz|>0.05: Mg II 11.43% (10-150 kpc, r_5%=136 kpc); C IV 6.38% (300-500 kpc, r_5%=359 kpc)"
  - label: Conditional C IV | Mg II test
    value: "Close killed (N=82, 8% power) · Far null (p=0.788)"
    dim: "0.1-1 pMpc opposite sky-half signs (-3.05% vs +6.58%); 2-5 pMpc diff -0.05% (Z=-0.39), consistent halves"
reproduce:
  command: "python3 findings/code/ogle-five-survey-binary-period-errors-desi-cgm/reproduce.py"
  files:
    - path: findings/code/ogle-five-survey-binary-period-errors-desi-cgm/reproduce.py
      label: "Offline stdlib verification of all 5-survey period-error rates, LMC->SMC diagnostics, and DESI coherence profiles"
    - path: findings/code/ogle-five-survey-binary-period-errors-desi-cgm/ogle_five_survey_period_census.json
      label: "Complete 5-survey vs 1.35M OGLE-IV period-error breakdown by survey, morphology, period, depth ratio, and eccentricity proxy"
    - path: findings/code/ogle-five-survey-binary-period-errors-desi-cgm/gaia_dr4_eccentricity_diagnostic.json
      label: "Frozen LMC-to-SMC simple-rule and 9-feature logistic-regression weights, operating points, and held-out PR curves"
    - path: findings/code/ogle-five-survey-binary-period-errors-desi-cgm/gaia_dr4_heldout_p2_corrections.csv
      label: "Held-out high-purity P/2 reflection-rule sample (52/55 = 94.55% confirmed HALF_P2 against OGLE-IV)"
    - path: findings/code/ogle-five-survey-binary-period-errors-desi-cgm/desi_dr1_metal_coherence_summary.json
      label: "Pure and unfiltered DESI DR1 C IV / Mg II transverse coherence profiles, 999x shifted-z nulls, EW splits, and conditional test"
    - path: findings/code/ogle-five-survey-binary-period-errors-desi-cgm/desi_dr1_coherent_pairs_lt500kpc.csv
      label: "All 10 pure projected DESI DR1 coherent C IV and Mg II absorber pairs inside r_perp < 500 kpc"
  repo: null
  data_inputs: "Public OGLE-IV OCVS eclipsing-binary catalogs (SMC, LMC, Bulge, Galactic Disk), ESA Gaia DR4 VariEclipsingBinary Parquet tables, CDS VizieR catalogs (ZTF Chen+2020 J/ApJS/249/18, AAVSO VSX B/vsx/vsx, ASAS-SN II/366, TESS Prsa+2022 J/ApJS/258/16), and DESI DR1 public VACs (C IV and Mg II absorber catalogs and parent QSO metadata)."
credit:
  observed_by: "OGLE Collaboration, ESA Gaia, ZTF, AAVSO VSX, ASAS-SN, NASA TESS, and DESI Collaboration"
  measured_by: "Brian Jordan (@bcjordan)"
  found_by: "Brian Jordan (@bcjordan)"
data:
  survey: "OGLE-IV OCVS, Gaia DR4, ZTF, AAVSO VSX, ASAS-SN, TESS, and DESI DR1"
  release: "OGLE-IV OCVS, Gaia DR4, ZTF Chen+2020, VSX, ASAS-SN v2021, TESS Prsa+2022, DESI DR1 VAC v1.0"
  usage_rules: "All underlying catalogs and value-added products are publicly released for open scientific analysis."
known_check:
  date: "2026-12-22"
  sources:
    - "OGLE-IV OCVS"
    - "ESA Gaia DR4"
    - "CDS VizieR (ZTF, VSX, ASAS-SN, TESS)"
    - "DESI DR1 VACs"
    - "Skydex archive"
  result: "Archival population audits with zero overlapping Skydex findings (distinct from Gaia DR4 NSS astrometric compact-binary eccentricity studies); all ground-truth binary periods credit OGLE-IV OCVS and all quasar absorber identifications credit DESI DR1 VACs."
reported_to: "not yet"
---

## Plain-language summary
We audit two public astronomical catalogs where pipeline artifacts mimic astrophysics. Comparing `174,273` published eclipsing-binary periods across five surveys against `1.35` million visually vetted `OGLE-IV` binaries shows `10.39%` of `Gaia DR4` periods are wrong—reaching `48.8%` at `10–30 d`—and **`82.84%` of apparent high-eccentricity `Gaia DR4` systems are period errors**. Across `94,986` `DESI DR1` quasars, lensed pairs and `1.5"` fiber spillover inflate close `Mg II` coherence `2.9×`; excising them leaves strong projected `Mg II` and `C IV` circumgalactic coherence, while a conditional `C IV | Mg II` test is underpowered below `1 pMpc` and cleanly null at `2–5 pMpc`.

## Introduction
Automated eclipsing-binary catalogs underpin stellar-evolution and tidal-circularization studies, yet `P/2`, `2P`, sidereal-alias, and sparse-cadence failures distort inferred period and eccentricity distributions. Likewise, transverse metal-absorber coincidence across projected quasar pairs measures circumgalactic-medium (CGM) gas scales only after lensed quasars and fiber spillover are removed.

## Methods
We matched `1,348,679` visually inspected `OGLE-IV` OCVS eclipsing binaries (`10,795` SMC, `57,151` LMC, `698,931` Bulge, `581,802` Disk) within `1.5"–2.5"` against `Gaia DR4 VariEclipsingBinary` (`144,821`), `ZTF` Chen+2020 (`23,055`), non-`OGLE` `VSX` (`4,620`; vs `25,481` all-`VSX`), `ASAS-SN` (`1,756`), and `TESS` Prša+2022 (`21`), using a `2%` relative tolerance and shifted `+20"` RA nulls (`0.00%–0.24%`). Threshold rules and a `9`-feature logistic classifier were trained on `LMC` (`17,293`), frozen, and tested on `SMC` (`4,424`).

In `DESI DR1`, we paired `94,986` parent quasars (`32,321` `C IV 1548/1550` and `270,529` `Mg II 2796/2803` absorbers; `80,389` `Mg II` in parent quasars; Planck18 `H_0 = 67.4`, `Ω_m = 0.315`), requiring absorbers `>= 5,000 km/s` foreground of both quasars and redward of both Lyα forests. Coincidence (`|Δv| <= 300 km/s`) was calibrated against `999×` shifted-z nulls and `1,000–3,000 km/s` sidebands.

## Results
**Five-survey binary-period census.** Period-error rates span an order of magnitude across distinct failure modes: `ZTF` **`1.67%`** (`84.9%` sidereal-day aliases), non-`OGLE` `VSX` **`3.16%`** (exposing a **`4.3×` circularity bias** vs `0.74%` all-`VSX`), **`Gaia DR4`** **`10.39%`** (`1.36%` contact vs `14.86%` detached, reaching **`37.81%`** at `3–10 d` and **`48.81%`** at `10–30 d`), `ASAS-SN` **`16.23%`** (`24.18%` `2P` when `d2/d1 < 0.2`), and `TESS` **`19.05%`** (`4/21`, `100%` pure `P/2`, zero daily aliases). Tiny secondaries (`d2/d1 < 0.2`) drive `2P` doubling (`6.52%` DR4, `24.18%` ASAS-SN, `5.66%` ZTF), while near-equal eclipses (`d2/d1 >= 0.75`) drive `P/2` halving (`4.90%` DR4; `2P` falls to `0.19%`).

**Gaia DR4 apparent-eccentricity trap.** Circular `Gaia DR4` fits (`|φ_sec - φ_prim - 0.5| < 0.02`, `N = 115,809`) are **`98.07%` exact** (`1.93%` wrong), moderate offsets (`0.02–0.08`, `N = 13,345`) are `15.38%` wrong, and no-secondary fits (`N = 4,347`) are `31.79%` wrong (`20.22%` `P/2`). Among **`11,320` apparent high-eccentricity binaries (`> 0.08`)**, **`82.84%` have the wrong period** (`33.12%` `P/2`, `47.57%` sparse/alias/harmonic, `2.15%` `2P`) as the second Gaussian fits noise or ellipsoidal residuals on mis-folded light curves. On held-out `SMC`, a frozen 3-cut rule (`|Δφ - 0.5| >= 0.06`, `P <= 1.5 d`, `global_ranking <= 0.75`) reaches **`91.77%` precision** (`223/243`, `29.30%` recall); `9`-feature logistic regression reaches **`76.15%` precision / `69.65%` recall** (max-`F1 = 0.733`; `F1 = 0.632` for `P/2`). A full-sky `P/2` reflection rule hits `94.55%` (`52/55`) held-out precision, and an impossible depth-sum (`f1 + f2 > 1`) veto catches a blind `143%` `2P` control `100%`.

| Metric | `N` | Value | Control / Verdict |
|---|---:|---:|---|
| `ZTF` / Non-`OGLE` `VSX` | `23,055` / `4,620` | `1.67%` / `3.16%` | `+20"` null `0.00%`; `4.3×` VSX bias |
| `Gaia DR4` / `ASAS-SN` / `TESS` | `144,821` / `1,756` / `21` | `10.39%` / `16.23%` / `19.05%` | Null `0.02–0.24%`; DR4 `10–30 d` `48.8%` |
| `Gaia DR4` `|Δφ-0.5| > 0.08` | `11,320` | **`82.84%` wrong** (`33.1%` `P/2`) | vs `1.93%` circular (`N = 115,809`) |
| `DESI` `Mg II` (`10–150 kpc` / `3.5–5 pMpc`) | `35` / `59,019` | `11.43%` (`36×`) / `0.48%` (`1.91×`) | `Z=+11.9σ` / `+11.3σ`; `r_5%=136 kpc` |
| `DESI` `C IV` (`10–150` / `300–500 kpc`) | `9` / `94` | `22.22%` (`34×`) / `6.38%` (`15.9×`) | `Z=+8.0σ` / `+9.3σ`; `r_5%=359 kpc` |
| `DESI` `C IV | Mg II` (`0.1–1` / `2–5 pMpc`) | `82` / `2,514` | `+2.10%` (`p=0.49`) / `-0.05%` (`p=0.79`) | Killed (`8%` power) / null (`Z=-0.39`) |

**DESI DR1 transverse CGM coherence.** Ten pairs in the `1"–3"` `DESI` `1.5"` fiber-spill/lens zone and `121` lensed/dual quasars (`|Δz_QSO| <= 0.05`) inflate `10–150 kpc` `Mg II` coincidence **`2.9×`** (`11.43%` to `33.33%`). On `103,350` pure projected pairs (`Δθ >= 3"`, `|Δz_QSO| > 0.05`), `Mg II` reaches **`11.43%`** (`4/35`, `36.0×` null, `Z = +11.9σ`, `p = 0.001`) at `10–150 kpc` and `3.85%` (`Z = +6.1σ`) at `150–300 kpc`, tapering to `1.91×` (`Z = +11.3σ`) 2-halo clustering at `3.5–5.0 pMpc` (`γ = 0.90`, `r_5% = 136 kpc`), including `TARGETID 39627891528434423 / 39627891528434398` (`29.1 kpc`, two coherent `Mg II` systems). `C IV` reaches **`22.22%`** (`2/9`, `Z = +8.0σ`) at `10–150 kpc` and **`6.38%`** (`6/94`, `15.9×`, `Z = +9.3σ`, `p = 0.001`) at `300–500 kpc` (`γ = 1.83`, `r_5% = 359 kpc`; `2.5×` stronger at `W_0 >= 0.7 Å`, `< 1 pMpc`). At `1.6 <= z <= 2.1`, conditional `C IV | Mg II` fails the close-pair power gate (`0.1–1 pMpc`: `N = 82 < 100`, `8.0%` power for `2×` boost, opposite sky-half signs `-3.05%` vs `+6.58%`) and yields a clean null at `2–5 pMpc` (`-0.05%`, `Z = -0.39`, `p = 0.788`).

## Discussion
Catalog-only `Gaia DR4` summaries cannot reach `P >= 95%` and `R >= 70%` simultaneously; vetting `|Δφ - 0.5| > 0.08` eccentric candidates requires epoch-photometry phase-reflection (`χ²(P)` vs `χ²(2P)`). In `DESI`, `Δθ >= 3"` and `|Δz_QSO| > 0.05` cuts are essential before interpreting sub-`150 kpc` coherence, and `DESI DR2/DR3` pair counts are needed for `80%` power on conditional `C IV | Mg II` below `1 pMpc`.
