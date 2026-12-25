---
id: gaia-dr4-exoplanet-host-companions-ruwe-audit
name: "All-Sky Gaia DR4 Hidden Exoplanet-Host Companions & Roman-Calibrated Sub-Arcsecond RUWE Audit"
batch_count: 528
short_description: "528 new Gaia DR4 exoplanet-host companions, 52 diluted planets, and proof DR4 RUWE > 1.4 misses 90% of <1\" pairs"
claim: "Calibrating all eight ESA Gaia DR4 companion tables against 977 Roman WFI F146 Kepler-host binaries and 400 isolated controls shows that Gaia DR4 resolves 57/70 (81.4%, vs. 62.9% in DR3) companions in 0.5\"-1.5\", Delta F146 < 3.0 mag (92.9% flagged by any indicator), while DR4 RUWE > 1.4 drops to 10.2% true-positive vs. 8.5% false-positive rate (LR = 1.19x) on <1.0\" binaries—missing 90% of close companions that shift into GaiaSourceEnvironment (LR = 7.10x), NSS (2.60x), and IPD (2.42x). Across 13,671 matched exoplanet hosts (4,765 confirmed, 3,595 KOIs, 5,311 TOIs), 528 confirmed hosts gain brand-new <4\" Gaia DR4 companions absent from DR3 (458 listed as single stars, sy_snum = 1), including 52 newly DR4-resolved transiting planets across 45 single-star hosts (0 <= Delta G <= 2.5, 100% <= 1.5\", 88.5% common-proper-motion) requiring >=5% radius inflation (11 absent from Gaia DR3, Furlan+2017 AO, WDS, and Skydex, plus 35 in Furlan+2017 and 6 in WDS still omitted from NEA sy_snum)."
claim_type: archival survey
status: candidate
kind: exoplanet-host-companion-survey
uat:
  - "Exoplanet systems"
  - "Binary stars"
  - "Space astrometry"
  - "Transit photometry"
moving: false
discoverer: "Brian Jordan (@bcjordan)"
discovered_date: "2026-12-22"
viewer: figure
images:
  figure: findings/assets/gaia-dr4-exoplanet-host-companions-ruwe-audit/roman_calibration_ruwe_audit.webp
  figure_caption: "Gaia DR4 companion recovery vs. Roman WFI F146 ground truth (81.4% vs. 62.9% DR3) and sub-1\" RUWE drop (LR = 1.19x vs. 7.10x)."
  crosshair: false
  cutout_label: "Gaia DR4 companion calibration and all-sky exoplanet dilution"
  cutouts:
    - src: findings/assets/gaia-dr4-exoplanet-host-companions-ruwe-audit/roman_calibration_ruwe_audit.webp
      label: "Roman WFI F146 calibration of Gaia DR4 recovery (81.4% vs. 62.9% DR3) and sub-arcsecond RUWE drop (LR = 1.19x)"
    - src: findings/assets/gaia-dr4-exoplanet-host-companions-ruwe-audit/allsky_exoplanet_dilution.webp
      label: "All-sky Gaia DR4 indicators across 13,671 planet hosts, <4\" contrast vs. separation, and diluted planet radii"
coords: null
identifiers:
  - "Kepler-478"
  - "Kepler-1923"
  - "Kepler-1737"
  - "Kepler-1064"
  - "Kepler-1664"
  - "Kepler-1652"
summary_rows:
  - label: Roman F146 calibration
    value: "81.4% resolved (92.9% any flag)"
    dim: "57/70 resolved in 0.5\"-1.5\", dF146<3 vs 44/70 (62.9%) in DR3; env sep residual -1.5 +/- 12.5 mas"
  - label: DR4 RUWE warning
    value: "RUWE > 1.4 misses 90% <1\""
    dim: "10.2% TPR vs 8.54% FPR (LR = 1.19x) vs GaiaSourceEnv 7.10x, NSS 2.60x, IPD 2.42x"
  - label: all-sky census
    value: "13,671 unique planet hosts"
    dim: "4,765 confirmed (2,698 flagged), 3,595 KOIs (1,537), 5,311 TOIs (3,487) across 8 DR4 tables"
  - label: new DR4 companions
    value: "528 confirmed hosts (<4\")"
    dim: "458 listed as sy_snum = 1; 1,297/2,869 companion source_ids absent from Dr3Neighbourhood"
  - label: diluted planets
    value: "52 clean DR4-new (11 uncat.)"
    dim: "45 hosts (0<=dG<=2.5, 100% <=1.5\", 88.5% BOUND_CPM); 11 absent from DR3/Furlan+17/WDS/Skydex"
reproduce:
  command: "python3 findings/code/gaia-dr4-exoplanet-host-companions-ruwe-audit/reproduce.py"
  files:
    - path: findings/code/gaia-dr4-exoplanet-host-companions-ruwe-audit/reproduce.py
      label: "Pure-stdlib verification of Roman calibration, RUWE likelihood ratios, all-sky counts, and dilution catalog"
    - path: findings/code/gaia-dr4-exoplanet-host-companions-ruwe-audit/summary.json
      label: "Stage 1 Roman calibration matrix, Stage 2 cohort counts, shifted nulls, and Furlan+2017/WDS provenance audit"
    - path: findings/code/gaia-dr4-exoplanet-host-companions-ruwe-audit/diluted_transiting_planets.csv
      label: "Complete 950-planet dilution catalog for confirmed transiting exoplanets with <4\" Gaia DR4 companions"
    - path: findings/code/gaia-dr4-exoplanet-host-companions-ruwe-audit/dr4_flagged_exoplanet_hosts.csv
      label: "Complete 2,698-host catalog of confirmed exoplanet hosts with any Gaia DR4 companion indicator"
  repo: null
  data_inputs: "Public ESA Gaia DR4 CDN Parquet archive (GaiaSource, GaiaSourceEnvironment, NssTwoBodyOrbit, NssAccelerationAstro, NssResolvedPair, RvsEpochParametersDouble, RvsTwoBodyOrbit, Cross_match/Dr3Neighbourhood); NASA Exoplanet Archive (pscomppars, cumulative, toi); Roman WFI F146 Kepler neighbor catalog (roman-wfi-kepler-exoplanet-neighbors); Furlan et al. (2017) Table 8 (VizieR J/AJ/153/71); Washington Double Star Catalog (VizieR B/wds/wds)."
credit:
  observed_by: "ESA Gaia Mission (Data Release 4); NASA Nancy Grace Roman Space Telescope Program 1087; NASA Exoplanet Archive (Kepler, K2, TESS, and ground-based transit surveys)"
  measured_by: "Brian Jordan (@bcjordan), with AI-assisted catalog querying, calibration, and vetting pipelines"
  found_by: "Brian Jordan (@bcjordan), with AI-assisted analysis"
data:
  survey: "ESA Gaia Data Release 4 x NASA Exoplanet Archive x Roman WFI F146"
  release: "Gaia DR4 (2026-12), NASA Exoplanet Archive (2026-12-22), Roman Program 1087 Dataset E"
  usage_rules: "Public non-embargoed ESA Gaia, NASA Exoplanet Archive, MAST Roman, and VizieR data; derived tables and compressed WebP figures only."
known_check:
  date: "2026-12-22"
  sources:
    - "ESA Gaia DR4 Cross_match/Dr3Neighbourhood (exact per-source DR3 provenance across 2,869 companion source_ids)"
    - "NASA Exoplanet Archive pscomppars (sy_snum) and cumulative/toi catalogs"
    - "Furlan et al. (2017) Table 8 (VizieR J/AJ/153/71, 2,297 Kepler AO/speckle companions) and Washington Double Star Catalog (VizieR B/wds/wds)"
    - "All 2,119 Skydex entries checked by hostname and Gaia DR4 source_id, explicitly crediting roman-wfi-kepler-exoplanet-neighbors (Roman F146 ground truth & outer triple companions), gaia-dr4-known-planet-hosts-census (epoch-astrometry orbit/acceleration census), roman-gaia-dr4-exoplanet-companion-imaging, and tyche-2026-gaia-dr4-nea-host-accelerations"
    - "Recent Gaia DR4 bright close-pair literature overlap check (G < 13, sep < 250 mas; arXiv:2612.32202)"
  result: "Zero prior Skydex Gaia DR4 resolved-companion entries exist for any of the 45 hosts (52 clean DR4-new diluted planets); 28 appear only as status='none' rows in gaia-dr4-known-planet-hosts-census. Across the 52 clean DR4-new diluted planets (sy_snum = 1, absent from DR3, 0 <= Delta G <= 2.5), 35 (28 hosts) match prior Kepler AO/speckle companions in Furlan et al. (2017) Table 8, 6 (6 hosts) match WDS entries, and 11 (11 hosts, 100% BOUND_CPM) are absent from Gaia DR3, NEA sy_snum, Furlan+2017 Table 8, WDS, and Skydex. Fifty of 54 novel >=5% diluted planets lie outside G < 13, sep < 250 mas."
reported_to: "not yet"
---

## Plain-language summary

Unresolved companion stars inside a planet-hunting telescope aperture dilute transit depths, making planets look systematically smaller than they really are. Calibrating ESA's new Gaia Data Release 4 (DR4) against Roman Space Telescope images of Kepler stars reveals that the standard `RUWE > 1.4` binary test now misses 90% of sub-arcsecond companions—because DR4 instead resolves or routes them into new companion tables, uncovering 528 confirmed exoplanet hosts with brand-new DR4 neighbors within 4 arcseconds.

## Introduction

In Gaia DR3, astrometric excess scatter (`RUWE > 1.4`) was the workhorse proxy for unresolved sub-arcsecond companions around transiting-planet hosts. Gaia DR4 introduces dedicated close-pair and non-single-star products (`GaiaSourceEnvironment`, `NssResolvedPair`, `NssTwoBodyOrbit`, `NssAccelerationAstro`, and double-lined RVS tables), requiring empirical recalibration of companion recovery and false-positive rates before applying DR4 across the full exoplanet catalog.

## Methods

We first calibrated all eight Gaia DR4 companion and astrometric tables against the public Roman WFI `F146` Kepler neighbor catalog (`roman-wfi-kepler-exoplanet-neighbors`), matching `1,375 / 1,377` stars (`977` Roman-companion Kepler hosts across `0.15"–4.0"` and `400` isolated `>=2`-exposure controls) plus `400` positions shifted by `+30"` in RA. We then executed a unified all-sky sweep across `13,671` Gaia DR4-matched planet hosts—`4,765 / 4,877` confirmed exoplanet hosts (`6,488` planets), `3,595 / 3,611` non-false-positive Kepler KOI hosts, and `5,311` non-false-positive TESS TOI hosts—plus `500` `+30"` RA shifted null positions. Exact DR3 provenance was verified for all `2,869` resolved `<4"` confirmed-host companions via `Cross_match/Dr3Neighbourhood` (`1,297` strictly absent from DR3), and every clean newly diluted transiting planet was cross-checked against Furlan et al. (2017) Table 8 (`J/AJ/153/71`), WDS (`B/wds/wds`), and all `2,119` Skydex findings.

## Results

Against Roman `F146` ground truth in the `0.5"–1.5", ΔF146 < 3.0 mag` benchmark (`N = 70`), Gaia DR4 resolves **`57/70` (`81.4%`)**—an `+18.5`-point jump over Gaia DR3 (`44/70 = 62.9%`)—and flags **`65/70` (`92.9%`)** with any indicator; `GaiaSourceEnvironment` matches Roman separations to **`-0.0015" ± 0.0125"`** (`-1.5 ± 12.5 mas` median/MAD). Crucially, comparing `<1.0"` Roman hosts (`N = 118`) against isolated Roman controls (`N = 398`) proves that **`DR4 RUWE > 1.4` drops to `10.2%` true-positive vs. `8.54%` false-positive rate (`LR = 1.19x`)**, missing `90%` of sub-arcsecond binaries because DR4 deblends them into `GaiaSourceEnvironment` (`LR = 7.10x`), `NSS` (`2.60x`), and `IPD` (`2.42x`).

|Gaia DR4 Sub-Arcsecond Indicator|Roman `<1.0"` (`N=118`)|Isolated Controls (`N=398`)|Likelihood Ratio|
|---|---:|---:|---:|
|`GaiaSourceEnvironment` (`0.05"–1.5"`)|**33.9%** (`40/118`)|**4.77%** (`19/398`)|**7.10x**|
|Any `NSS` (`TwoBody`/`Accel`/`ResolvedPair`/`RVS`)|**31.4%** (`37/118`)|12.06% (`48/398`)|**2.60x**|
|`IPD` (`multi_peak >= 2` or `harm_amp > 0.1`)|**47.5%** (`56/118`)|19.60% (`78/398`)|**2.42x**|
|Any DR4 Unresolved Flag|**67.0%** (`79/118`)|29.15% (`116/398`)|**2.30x**|
|`DR4 RUWE > 1.25`|15.3% (`18/118`)|9.80% (`39/398`)|1.56x|
|**`DR4 RUWE > 1.40`**|**10.2%** (`12/118`)|**8.54%** (`34/398`)|**1.19x**|

All-sky, `2,698 / 4,765` (`56.6%`) confirmed hosts, `1,537 / 3,595` (`42.8%`) KOI hosts, and `3,487 / 5,311` (`65.7%`) TOI hosts trigger at least one DR4 indicator, and **`528` confirmed hosts** gain brand-new DR4 `<4"` companions absent from DR3 (**`458`** listed as `sy_snum = 1`). Whereas `+30"` shifted nulls yield `5.8%` (`29/500`) faint field stars `<1.5"` (`20.4%` `<4"`), **100% (`52/52`)** of clean DR4-new diluted confirmed transiting planets (`sy_snum = 1`, absent from DR3, `0 <= ΔG <= 2.5`, `>=5%` primary-orbit inflation across `45` hosts; `45` requiring `>=10%`, out of `950` `<4"` transiting planets with `187` `>=5%` and `133` `>=10%`) lie inside `1.5"` and **`46/52` (`88.5%`)** are common-proper-motion binaries (`BOUND_CPM`). Auditing all `52` against Furlan et al. (2017) Table 8 and WDS isolates **`11` strictly uncatalogued `BOUND_CPM` systems** (`11/11` absent from DR3, NEA `sy_snum`, Furlan+2017, WDS, and Skydex), alongside `35` planets (`28` hosts) matching prior Furlan+2017 AO imaging and `6` matching WDS that remain `sy_snum = 1` in NEA; `12` of the `52` (`13` of `54` including two `ΔG < 0` neighbors) shift radius regime on the primary orbit, and `80` novel-companion planets yield `R_p,comp >= 16 R_⊕` (`70` crossing from `<16 R_⊕`) if the transit originates on the companion.

|Planet|Host `G`|Sep (`"`)|`ΔG`|Kinematics|`R_p,pub -> R_p,prim` (`+%`)|`R_p,comp` (`R_⊕`)|Prior AO/WDS & Architecture|
|---|---:|---:|---:|---|---:|---:|---|
|**Kepler-478 b**|14.13|0.280|+0.17|`BOUND_CPM`|2.71 -> **3.69** (+36.3%)|3.81|Uncatalogued (no Furlan+17/WDS)|
|**Kepler-1923 b**|14.47|0.293|+0.26|`BOUND_CPM`|1.96 -> **2.62** (+33.7%)|2.75|Uncatalogued; **Triple** (+Roman `0.556"`)|
|**Kepler-1737 b**|15.85|0.187|+0.57|`BOUND_CPM`|5.40 -> **6.81** (+26.2%)|7.56|Uncatalogued; **Triple** (+Roman `0.481"`)|
|**Kepler-1064 b**|13.77|0.145|+1.02|`BOUND_CPM`|1.55 -> **1.83** (+18.0%)|2.21|Uncatalogued; Rocky -> Valley|
|**Kepler-1945 b**|14.16|0.207|+0.10|`BOUND_CPM`|1.29 -> **1.78** (+38.3%)|1.82|Furlan+17 AO (`0.206"`); `sy_snum=1`|
|**Kepler-884 b**|13.17|0.368|+0.11|`BOUND_CPM`|1.23 -> **1.70** (+38.0%)|1.73|Furlan+17 AO (`0.381"`); `sy_snum=1`|
|**NGTS-31 b**|13.36|0.304|+0.10|`BOUND_CPM`|18.05 -> **24.97** (+38.4%)|25.42|WDS `05217-3839` (`0.30"`); `sy_snum=1`|
|**Kepler-1652 b**|16.37|0.196|+0.48|`UNBOUND_BG`|1.60 -> **2.05** (+28.1%)|2.24|Furlan+17 AO (`0.164"/0.206"`); check blend|
|**Kepler-84 b–f**|14.83|0.166|+1.22|`RUWE=16.2`|1.38–2.60 -> **+15.1%**|1.99–3.75|Furlan+17 AO (`0.182"`); 5-planet system|

## Discussion

Two `ΔG < 0` systems (`Kepler-1493 b`, `Kepler-938 b`, where the cataloged neighbor is brighter than the matched target) are excluded from the `52`-planet clean subset to avoid primary/secondary swaps, and `4` of the `54` novel `>=5%` planets fall inside the bright close-pair regime (`G < 13`, `<250 mas`) explored by `arXiv:2612.32202`. For every system—especially those matching Furlan et al. (2017) or WDS—individual discovery papers must be verified to confirm whether published radii already incorporated blend corrections, and our optical `ΔG` dilution scales should be converted to bandpass-specific corrections (`Kp`/`TESS`) once companion colors are measured. Decisive follow-up combines multi-band AO/Roman imaging of the `11` uncatalogued `BOUND_CPM` systems (especially hierarchical triples `Kepler-1923` and `Kepler-1737`) with joint Gaia DR4 `GaiaSourceEnvironment`, `NSS`, and `IPD` vetting in place of `RUWE`-only cuts.
