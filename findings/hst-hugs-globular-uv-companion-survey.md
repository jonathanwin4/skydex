---
id: hst-hugs-globular-uv-companion-survey
name: "HST HUGS 30-Cluster Survey for Blend-Resistant UV-Excess Detached Companions Without an X-Ray Prior"
short_description: "30 HST HUGS clusters (3.07M stars): 99.6% blend veto leaves 4 X-ray-quiet UV candidates (5 obs vs 3.84 null blends)"
subtitle: "30 GCs · 3,073,765 stars · 587,784 MS members · 99.61% attrition · 4 X-ray-quiet + 1 Chandra-adjacent (vs 3.84 null)"
claim: "A cross-fitted archival search across 30 five-band HST HUGS globular clusters (3,073,765 stars; 587,784 proper-motion-confirmed main-sequence members) blindly recovers 3/3 47 Tuc active controls within <0.10 arcsec (W42/V1 10.2 mas, W30/V2 19.5 mas, W36/AKO 9 91.5 mas) and quantifies 99.61% veto attrition from 1,266 naive UV outliers down to 5 blend-resistant candidates (601 after 1P/2P chemical subpopulation modeling, 109 after dual-reduction meth1/meth2 agreement, 5 after PSF quality and empirical flux-sum blend vetoes). Direct HST multi-band stack imaging confirms sub-pixel UV-optical centroid agreement (2.1-12.9 mas same-epoch F275W-F336W; 12.2-16.5 mas across the 8-10 yr ACS-WFC3 baseline) for 4 brand-new X-ray-quiet candidates (led by NGC 0104 R0140243 at Delta F275W=+4.04 mag, 26.6 sigma, F275W-F336W=-0.258 and isolated M4 member NGC 6121 R0000466 with P_superpos=0 and independent Gaia DR3 RUWE=1.955) plus 1 separated Chandra-adjacent core candidate (NGC 6093 R0091349). Because the 30-cluster summed shifted-UV null expectation is 3.84 chance blends versus 5 observed, the aggregate count is not a population excess and radial-velocity or multi-epoch UV follow-up is required to confirm detached binarity."
claim_type: archival survey
status: candidate
kind: compact-object-survey
uat:
  - "Globular star clusters"
  - "White dwarf stars"
  - "Detached binary stars"
  - "Ultraviolet photometry"
moving: false
discoverer: "Brian Jordan (@bcjordan)"
discovered_date: "2026-12-22"
viewer: figure
images:
  figure: findings/assets/hst-hugs-globular-uv-companion-survey/figure.webp
  figure_caption: "Left: 30-cluster HST HUGS veto funnel from 3,073,765 catalog stars (587,784 MS members) and 1,266 raw UV outliers down to 5 blend-resistant candidates (99.61% attrition). Right: Per-cluster attrition across all 30 clusters showing the 5 surviving candidates."
  crosshair: false
  scale_label: "HST HUGS 30-cluster UV-excess veto funnel and registered 4-band stack cutouts"
  cutout_label: "30-cluster veto attrition funnel and 2.0-arcsec HST F275W/F336W/F606W/F814W finder stamps"
  cutouts:
    - src: findings/assets/hst-hugs-globular-uv-companion-survey/figure.webp
      label: "30-cluster selection & veto attrition funnel (1,266 -> 601 -> 109 -> 5)"
    - src: findings/assets/hst-hugs-globular-uv-companion-survey/hst_cutouts.webp
      label: "Real HST HUGS 2.0-arcsec F275W/F336W/F606W/F814W cutouts & centroids for all 5 survivors"
coords: null
identifiers:
  - "NGC 0104 R0140243"
  - "NGC 2808 R0109171"
  - "NGC 6121 R0000466"
  - "Gaia DR3 6045465089612714112"
  - "NGC 6254 R0035514"
  - "NGC 6093 R0091349"
summary_rows:
  - label: survey scope
    value: "30 HST HUGS clusters · 3,073,765 stars"
    dim: "587,784 proper-motion MS members (P_mem >= 90%) across independent meth1 & meth2 5-band catalogs"
  - label: controls & injections
    value: "3/3 47 Tuc controls <0.10\" · 69.2% K-dwarf WD rec."
    dim: "W42/V1 (10.2 mas), W30/V2 (19.5 mas), W36/AKO 9 (91.5 mas); 1,250 empirical WD injections; 100 shifted-UV trials"
  - label: veto attrition
    value: "1,266 -> 601 -> 109 -> 5 (99.61% rejected)"
    dim: "52.53% removed by 1P/2P modeling, 81.86% by dual-method agreement, 95.41% by PSF quality & blend vetoes"
  - label: ranked survivors
    value: "4 X-ray-quiet new + 1 Chandra-adjacent (separated)"
    dim: "Lead: NGC 0104 R0140243 (+4.04 mag, 26.6 sigma) & NGC 6121 R0000466 (P_superpos=0, Gaia RUWE=1.955)"
  - label: null caveat
    value: "5 observed vs. 3.84 summed null-blend expectation"
    dim: "No aggregate population excess; photometric candidates require RV spectroscopy or multi-epoch HST/UV follow-up"
reproduce:
  command: "python3 findings/code/hst-hugs-globular-uv-companion-survey/reproduce.py"
  files:
    - path: findings/code/hst-hugs-globular-uv-companion-survey/reproduce.py
      label: "Pure-stdlib verification of 30-cluster sums, attrition rates, null expectation, and candidate properties"
    - path: findings/code/hst-hugs-globular-uv-companion-survey/summary.json
      label: "Aggregate 30-cluster funnel, 47 Tuc calibration, and statistical caveat metadata"
    - path: findings/code/hst-hugs-globular-uv-companion-survey/candidates_ranked.csv
      label: "All 5 surviving candidates with coordinates, 5-band meth1/meth2 photometry, centroids, X-ray, and Gaia DR3 data"
    - path: findings/code/hst-hugs-globular-uv-companion-survey/cluster_veto_summary.csv
      label: "Complete per-cluster star counts, MSTO, veto funnel stages, and null-blend expectation across all 30 clusters"
    - path: findings/code/hst-hugs-globular-uv-companion-survey/controls_and_injections.csv
      label: "47 Tuc active-control recoveries and empirical hot-WD synthetic injection completeness strata"
  repo: null
  data_inputs: "MAST HST HUGS HLSP v1 dual-reduction catalogs (meth1 and meth2) and F275W/F336W/F606W/F814W FITS stacks across 30 globular clusters (Piotto et al. 2015; Nardiello et al. 2018), VizieR Chandra catalogs (Heinke+03/05, Bassa+04, Servillat+08, Shishkovsky+18, Bahramian+20, CSC2), 4XMM-DR13, Rivera Sandoval+18, AAVSO VSX, Clement GCVS, and ESA Gaia DR3."
credit:
  observed_by: "NASA/ESA Hubble Space Telescope (HST UV Globular Cluster Survey / HUGS HLSP); Chandra X-ray Observatory; ESA Gaia (DR3)"
  measured_by: "Brian Jordan (@bcjordan), with automated dual-reduction photometric and HST stack centroid verification pipelines"
  found_by: "Brian Jordan (@bcjordan)"
data:
  survey: "HST HUGS HLSP v1; Chandra CSC2; ESA Gaia DR3"
  release: "HUGS v1 (Nardiello et al. 2018); CSC2; Gaia DR3"
  usage_rules: "Public MAST HLSP archival data only; derived summary tables and cutouts."
known_check:
  date: "2026-12-22"
  sources:
    - "13 VizieR CfA catalogs: Heinke+05 (47 Tuc Chandra), Heinke+03 (M80), Bassa+04 (M4), Servillat+08 (NGC 2808), Shishkovsky+18 (M10), Bahramian+20 (ApJ/MNRAS GC X-ray), Rivera Sandoval+18 (47 Tuc CVs), Chandra CSC2, 4XMM-DR13, AAVSO VSX, Clement GCVS, and Gaia DR3"
  result: "4 of 5 surviving candidates (NGC 0104 R0140243, NGC 2808 R0109171, NGC 6121 R0000466, NGC 6254 R0035514) have zero X-ray, CV, or variable-star catalog matches across all 13 VizieR catalogs; NGC 6093 R0091349 lies 1.096 arcsec from Chandra 2CXO J161701.7-225830 and is separated from the X-ray-quiet subset. Caveat: direct SIMBAD TAP/script requests timed out during the run, so a live SIMBAD check is recommended before spectroscopic follow-up."
reported_to: "not yet"
---

## Plain-language summary

Detached white dwarfs orbiting main-sequence stars in globular clusters rarely emit X-rays, so they are missed by X-ray surveys but can stand out as faint ultraviolet excesses on top of ordinary optical stars. Searching 3.07 million stars across 30 Hubble Space Telescope globular clusters shows that chemical subpopulations, photometric noise, and chance blends eliminate 99.6% of apparent UV outliers, leaving 4 crisp X-ray-quiet photometric candidates that require spectroscopic or multi-epoch UV confirmation.

## Introduction

Dense globular clusters host abundant white dwarfs and binary stars, yet photometric searches for X-ray-quiet detached WD+MS binaries are severely confounded by multiple stellar populations (1P/2P CNO/He spreads in `F275W`) and unresolved optical-UV chance superpositions. Quantifying each veto stage across homogeneous five-band HST HUGS photometry (`F275W`, `F336W`, `F438W/F435W`, `F606W`, `F814W`) establishes both realistic candidate lists and empirical false-alarm floors.

## Methods

We calibrated a frozen dual-reduction (`meth1` free-centroid and `meth2` fixed-core PSF) detector on `47 Tuc` (`NGC 0104`) before fanning out to `30` five-band HUGS clusters (`3,073,765` stars; `587,784` proper-motion members with `P_mem >= 90%` on the optical `F606W-F814W` MS ridge). On `47 Tuc`, live Chandra registration (`43` Heinke+05 sources, `Delta RA cos dec = +0.0984"`, `Delta Dec = -0.0432"`) blindly recovered `3/3` active controls within `<0.10"` (`W42/V1` `10.2 mas`, `W30/V2` `19.5 mas`, `W36/AKO 9` `91.5 mas`). Pre-locus empirical hot-WD injections (`1,250` draws from `224` real `47 Tuc` WDs) rose from `0.4%-10.8%` recovery at `Delta F275W = 0.3-1.2 mag` to `52.0%` (`2.0-3.0 mag`) and `69.2%` (`3.0-4.5 mag`) for uncrowded K-dwarf hosts. In `100` shifted-UV full-cluster `47 Tuc` trials (`171,291` chance pairs within `0.08"`), `78` pairs survived (`0.78`/cluster). Every 30-cluster survivor was verified directly on registered HST HUGS FITS stacks (`81x81` px) and cross-matched against `13` VizieR X-ray/CV/variable/Gaia catalogs.

## Results

Across all 30 clusters (`cluster_veto_summary.csv`), `1,266` naive single-population UV outliers (`Z_275 >= 5 sigma`, `Z_336 >= 3 sigma`) drop by `52.53%` under 1P/2P subpopulation modeling (`601`), `81.86%` under dual-method agreement (`109`), and `95.41%` under PSF quality and empirical superposition vetoes (`P_superpos < 1%`), leaving `5` survivors (`99.61%` total attrition; `candidates_ranked.csv`):

| Rank | Cluster & HUGS ID | RA, Dec (deg) | `r` (") | `F606W` | `Delta F275W` | `Z_275` (`m1/m2`) | `F275-F336` | `P_superpos` | HST `dr(275-336)` / `(336-606)` | X-Ray / Gaia Status |
|---:|---|---|---:|---:|---:|---|---:|---:|---|---|
| 1 | `NGC0104 R0140243` | 6.06111, -72.07618 | 45.2 | 21.029 | +4.04 | 26.6 / 45.6 | -0.258 | 0.120% | 9.31 / 4.64 mas | X-ray: None (lead WD+K-dwarf cand.) |
| 2 | `NGC2808 R0109171` | 138.00120, -64.87540 | 46.4 | 20.433 | +1.16 | 10.3 / 11.2 | +0.170 | 0.160% | 11.94 / 5.30 mas | X-ray: None |
| 4 | `NGC6121 R0000466` | 245.91982, -26.54092 | 92.2 | 17.347 | +0.35 | 7.0 / 7.1 | +1.082 | 0.000% | 12.92 / 2.71 mas | X-ray: None; Gaia DR3 `RUWE=1.955` |
| 5 | `NGC6254 R0035514` | 254.25951, -4.09874 | 101.5 | 20.717 | +1.42 | 6.5 / 6.1 | +0.645 | 0.000% | 2.08 / 12.18 mas | X-ray: None (isolated outer field) |
| 3 | `NGC6093 R0091349` | 244.25706, -22.97523 | 10.4 | 20.556 | +0.71 | 7.2 / 9.6 | +0.436 | 0.965% | 7.65 / 11.25 mas | Separated: `1.10"` from CSC2 X-ray |

## Discussion

Summed across all 30 clusters, the empirical shifted-UV flux-sum null expectation is `3.84` chance blends versus `5` observed candidates, so the aggregate sample count does not constitute a population-level detection excess. Priority therefore rests on extreme individual properties—specifically `NGC 0104 R0140243` (`+4.04 mag`, `26.6 sigma`, hot-WD UV slope `F275W-F336W = -0.258`, `4.6 mas` `F336W-F606W` lock) and outer-field `NGC 6121 R0000466` (`P_superpos = 0`, independent Gaia DR3 astrometric wobble `RUWE = 1.955`). Neither dual HST reductions on shared exposures nor Chandra non-detections prove detached binarity; multi-epoch HST UV imaging (to test variability/common proper motion) or radial-velocity spectroscopy is required to rule out sub-10-mas chance blends, quiescent CVs, or epoch-offset optical/UV variability.
