---
id: tess-20s-sub10min-compact-binary-survey
name: All-Sky TESS 20-Second Sub-10-Minute Compact Binary Survey
batch_count: 11
short_description: "All-sky TESS 20-sec sweep of 22,389 WDs and hot subdwarfs: 11 unpublished rapid variables and sub-10-min LISA limits."
claim: "An all-sky GPU-accelerated search of 22,389 white dwarfs and hot subdwarfs across 51,274 TESS 20-second light curves (Sectors 27-109) yields 11 pixel-localized, unpublished sub-15-minute compact variable candidates—led by the 0.257 M_sun ELM white dwarf HS 1936+6902 (7.718 min, ZTF 11.7 sigma), the 34.6 pc cool DA white dwarf LP 787-49 (2.577 min), and a 4.833 min Intermediate Polar spin period in a 70.3 pc eROSITA CV—while placing a calibrated 95% CL upper limit of <1.44e-4 on >=5%-amplitude sub-10-minute binaries."
claim_type: archival survey
status: candidate
kind: compact-object-survey
uat:
  - "White dwarf stars"
  - "B subdwarf stars"
  - "Compact binary stars"
  - "Gravitational wave sources"
  - "ZZ Ceti stars"
moving: false
discoverer: "Brian Jordan (@bcjordan)"
discovered_date: "2026-12-22"
viewer: figure
images:
  figure: findings/assets/tess-20s-sub10min-compact-binary-survey/hrd_period_amplitude.webp
  figure_caption: "Gaia DR4 color-magnitude diagram and sub-Nyquist period-amplitude distribution of verified TESS 20-second compact variables across Sectors 27-109."
  crosshair: false
  scale_label: "TESS 20-sec compact-star HRD, period-amplitude landscape, completeness, and 11x11 TPF forensics"
  cutout_label: "TESS 20-second sub-10-minute compact-binary survey diagnostics"
  cutouts:
    - src: findings/assets/tess-20s-sub10min-compact-binary-survey/hrd_period_amplitude.webp
      label: "Gaia DR4 HRD and sub-Nyquist period-amplitude distribution of verified 20-sec survivors"
    - src: findings/assets/tess-20s-sub10min-compact-binary-survey/completeness_heatmap.webp
      label: "Calibrated 160-cell injection-recovery completeness (1,280 real-noise trials across Tmag and P=1.5-14 min)"
    - src: findings/assets/tess-20s-sub10min-compact-binary-survey/verified_discoveries_forensics.webp
      label: "Four-panel TESS 20-sec fold, wide periodogram, 11x11 TPF centroid, and pixel SNR maps for 8 flagship targets"
coords: null
identifiers:
  - "HS 1936+6902"
  - "TIC 264172524"
  - "LP 787-49"
  - "TIC 296782690"
  - "Gaia DR4 5681903877597244032"
  - "Gaia DR4 1816934070031522688"
  - "TIC 219605936"
  - "GALEX J234949.5+225014"
  - "TIC 2054012963"
  - "SDSS J175555.44+395844.3"
  - "TIC 1508597251"
  - "PG 1009+069"
  - "TIC 411184872"
  - "JL 244"
  - "TIC 631694614"
  - "GALEX J130551.3-365700"
  - "TIC 30019744"
  - "PG 1409+605"
  - "TIC 166054500"
  - "FBS 0315+417"
  - "TIC 178081355"
  - "GALEX J074148.9+552451"
  - "TIC 357232133"
summary_rows:
  - label: survey scope
    value: "22,389 compact stars · 51,274 TESS 20s LCs"
    dim: "83 standard sectors (S27-S109; 65,935 all-sky 20s TICs cross-matched to GF21, Culpan+22, and Gaia DR4)"
  - label: controls & nulls
    value: "15/15 real controls · 19/20 synth · 0/40 null FP"
    dim: "Sub-15-min and 15-30-min time-shuffled nulls clean; 4 faint/quiescent controls documented below flux limit"
  - label: Tier-1 discoveries
    value: "11 unpublished pixel-locked rapid variables"
    dim: "HS 1936+6902 (7.72m ELM WD), LP 787-49 (2.58m 35pc DA), 70pc IP spin (4.83m), 2 DAVs, 6 ultra-rapid sdBs (1.40-2.49m)"
  - label: prior-work credit
    value: "LSPM J2310+2652 independently TPF-localized"
    dim: "Previously noted at ~8.65 min on Skydex / first-light.news; confirmed on-pixel (0.62 px, 2 sectors)"
  - label: calibrated limit
    value: "< 1.44e-4 (95% CL) for >=5% sub-10m binaries"
    dim: "20,841 swept WDs + hot sdBs at 100.0% injection completeness (<1.80e-4 among 16,631 WDs); 24 lit recoveries & 27 TPF kills logged"
reproduce:
  command: "python3 findings/code/tess-20s-sub10min-compact-binary-survey/reproduce.py"
  files:
    - path: findings/code/tess-20s-sub10min-compact-binary-survey/reproduce.py
      label: "Offline stdlib verification of counts, controls, upper limits, discoveries, and kill ledger"
    - path: findings/code/tess-20s-sub10min-compact-binary-survey/summary.json
      label: "Survey coverage, funnel metrics, pilot validation, and 160-cell completeness grid summary"
    - path: findings/code/tess-20s-sub10min-compact-binary-survey/tier1_discoveries.csv
      label: "All 11 unpublished Tier-1 discoveries plus credited LSPM J2310+2652 recovery with ICRS coordinates and TPF/ZTF metrics"
    - path: findings/code/tess-20s-sub10min-compact-binary-survey/controls_and_nulls.csv
      label: "All 19 embedded real 20-second LISA binary and rapid pulsator controls (15 recovered, 4 faint/quiescent)"
    - path: findings/code/tess-20s-sub10min-compact-binary-survey/published_and_killed.csv
      label: "Complete ledger of 24 already-published 2020-2026 recoveries missing from VSX and 27 Stage-3 TPF/coherence kills"
  repo: null
  data_inputs: "NASA TESS SPOC 20-second light curves (a_fast-lc.fits) and 11x11 target pixel files (a_fast-tp.fits) across Sectors 27-109 from MAST/STScI, MAST TIC v8.2, ESA Gaia DR4, Gentile Fusillo et al. (2021), Culpan et al. (2022), and IRSA/SNAD ZTF DR23."
credit:
  observed_by: "NASA TESS Mission (SPOC 20-second cadence, Sectors 27-109), ESA Gaia DR4, and Zwicky Transient Facility (ZTF DR23)"
  measured_by: "Brian Jordan (@bcjordan)"
  found_by: "Brian Jordan (@bcjordan)"
data:
  survey: "TESS 20-second cadence (S27-S109), Gaia DR4, ZTF DR23"
  release: "TESS SPOC Sectors 27-109, ESA Gaia DR4, ZTF DR23, TIC v8.2"
  usage_rules: "Public archival data (MAST/STScI, ESA Gaia Archive, IRSA/ZTF); derived summaries and compressed figures only."
known_check:
  date: "2026-12-22"
  sources:
    - "SIMBAD Sesame & TAP"
    - "AAVSO VSX (15 arcsec self and 120 arcsec blend cones)"
    - "VizieR variability and WD/sdB catalogs"
    - "arXiv and ADS 2020-2026 literature audit"
    - "Skydex / first-light.news public archive"
  result: "258 VSX/VizieR cataloged variables and 24 unindexed 2020-2026 published pulsators/magnetic WDs removed; prior Skydex / first-light.news mention of LSPM J2310+2652 explicitly credited; 11 Tier-1 targets show zero prior period publications."
reported_to: "not yet"
---

## Plain-language summary
We searched every published NASA TESS 20-second light curve of 22,389 white dwarfs and hot subdwarfs—breaking past the 6.67-minute Nyquist ceiling of standard 200-second TESS images to probe the sub-10-minute LISA gravitational-wave band. After pixel-level blend vetting and ZTF cross-checks, we report 11 unpublished rapid compact variables—including a 7.72-minute extremely low-mass white dwarf, a 2.58-minute cool white dwarf at 34.6 pc, and a 4.83-minute accreting white dwarf spin period—together with a calibrated upper limit on large-amplitude sub-10-minute binaries.

## Introduction
Ultra-compact double white dwarfs with orbital periods below 10 minutes are the strongest verification sources for the Laser Interferometer Space Antenna (LISA), yet standard 200-second TESS full-frame images suffer severe Nyquist aliasing below 6.67 minutes. The TESS 20-second fast-cadence archive (Nyquist period 40 seconds) now spans 83 standard sectors (S27-S109), enabling a systematic all-sky survey for sub-10-minute binaries, magnetic white dwarf rotators, intermediate polar spins, and ultra-rapid pulsators.

## Methods
We indexed all 162,085 public TESS 20-second light curves across Sectors 27-109 (65,935 unique TICs, excluding anomalous sector script 1751) and cross-matched them against TIC v8.2, Gentile Fusillo et al. (2021; 14,937 white dwarfs in 20 s), Culpan et al. (2022; 4,234 hot subdwarfs), and ESA Gaia DR4 (20,770 matched), selecting 22,390 compact stars (16,631 WDs, 4,210 hot sdBs, 836 blue-locus, 694 faint blue/compact, and 19 embedded real controls). A GPU Kaiser-Bessel NUFFT (`1f+2f` harmonic sum, 32-band geometric-mean noise normalization, multi-sector Gamma-calibrated stacking) plus 48-bin Box Least Squares kernel swept 22,389 stars (51,274 light curves, up to 12 sectors per star) across `P = 1.2-15.0 min` (with a `15-30 min` overlap band), finding zero empirical instrumental frequency spikes. Pilot validation recovered 19/20 (95.0%) synthetic 2-12 min injections, 15/15 (100%) TESS-detectable real controls (with 4 faint/quiescent controls honestly below threshold), and 0/40 (0.0%) false positives on time-shuffled negative controls (`max Z1 = 15.08`, `max BLS = 5.92`). Every raw trigger (599 stars) underwent SAP/PDCSAP consistency and crowding cuts (371 passed), SIMBAD/VSX/VizieR triage (97 uncataloged), `11x11` `a_fast-tp.fits` difference-image centroiding, same-CCD comparison checks, quarterly `O-C` coherence, 1-arcsec ZTF DR23 cross-checks, and a 2020-2026 arXiv/ADS audit.

## Results
Stage-3 pixel forensics eliminated 27 off-target blends (`26-144 arcsec`) and weak/incoherent artifacts, while literature auditing identified 24 already-published 2020-2026 variables absent from VSX (all logged in `published_and_killed.csv`). Eleven zero-literature-hit Tier-1 discoveries survive every check, alongside an independent `11x11` TPF confirmation (`0.62 px`, 2 sectors) of `LSPM J2310+2652` (`TIC 2053969695`, `8.64719 min`, `42.7 pc`), which was previously noted on Skydex / `first-light.news` and is explicitly credited as prior work.

| Target (TIC) | Class / Distance | `P_ref` (min) | `Zm` (`n_sec`) | TPF Off (`core/halo`) | `R_coh` | ZTF DR23 (`n`) | Physical Diagnosis |
|---|---|---:|---:|---:|---:|---:|---|
| `HS 1936+6902` (`264172524`) | `0.257 M_sun` ELM DA WD (`210 pc`) | `7.71818` | `64.4` (`12`) | `0.37 px` (`5.1/2.7`) | `0.960` | `11.68 sigma` (`1,576`) | Single coherent mode; LISA DWD (`15.44m`/`7.72m`) vs ELMV/rotator |
| `LP 787-49` (`296782690`) | Cool `7,451 K` DA5.0 WD (`34.6 pc`) | `2.57691` | `52.7` (`3`) | `0.21 px` (`6.2/3.7`) | `0.950` | `3.26 sigma` (`184`) | Too cool for ZZ Ceti; `154.6 s` magnetic WD rotator vs `5.15m` DWD |
| `Gaia DR4 1816934070031522688` (`219605936`) | eROSITA X-ray CV (`70.3 pc`, `P_orb=4.85h`) | `4.83303` | `28.9` (`2`) | `0.22 px` (`5.2/3.1`) | `0.981` | `12.54 sigma` (`1,871`) | New Intermediate Polar spin period (`P_spin/P_orb = 0.0166`) |
| `GALEX J234949.5+225014` (`2054012963`) | DA WD (`11,899 K`, `138 pc`) | `14.6569` | `67.1` (`1`) | `0.58 px` (`8.1/3.0`) | `0.994` | `5.44 sigma` (`2,784`) | New ZTF-confirmed ZZ Ceti / DAV (`3.11%` amp) |
| `SDSS J175555.44+395844.3` (`1508597251`) | DA WD (`11,385 K`, `113 pc`) | `15.3670` | `71.6` (`5`) | `0.26 px` (`9.0/2.9`) | `0.985` | `5.30 sigma` (`2,974`) | New ZTF-confirmed ZZ Ceti / DAV (15-30m overlap band) |
| Six ultra-rapid `sdOB`/`sdB` (`PG 1009+069`, `JL 244`, `GALEX J130551.3-365700`, `PG 1409+605`, `FBS 0315+417`, `GALEX J074148.9+552451`) | Hot subdwarfs (`G = 12.1-16.7`) | `1.400-2.495` | `24.9-243.0` (`1-4`) | `0.05-0.36 px` | `0.892-0.999` | `12.85 sigma` (`FBS 0315`), `6.68 sigma` (`GALEX J0741`) | 4 coherent single-mode (down to `84.0 s`) + 2 ZTF-confirmed multi-mode `sdBV_r` |

Across 160 injection-recovery cells (1,280 real-noise trials), completeness reaches 100.0% at `>=5.0%` ellipsoidal semi-amplitude across all magnitudes (`>=0.5%` for `T < 14`, `>=2.5%` for `T < 17`). With zero new confirmed `>=5%` sub-10-minute binaries among 20,841 swept WDs and hot subdwarfs, the calibrated 95% CL occurrence upper limit is `f_sub10m(>=5%) < 1.44e-4` (`<1.80e-4` among 16,631 WDs; `<1.52e-4` at `>=2.5%`).

## Discussion
Photometry alone cannot distinguish ellipsoidal double white dwarf orbital modulation from single-star rotation or pulsation: phase-resolved radial-velocity spectroscopy is the decisive next test for `HS 1936+6902` (where a `0.257 M_sun` He-core WD requires binary evolution, making an ultra-compact LISA DWD at `P_orb = 15.44 min` or `7.72 min` a high-value hypothesis) and for `LP 787-49` (3,000 K too cool for ZZ Ceti pulsations, isolating a `154.6 s` magnetic WD rotator versus a `5.154 min` DWD at `34.6 pc`). Single-sector targets (`GALEX J234949.5+225014`, `JL 244`) and southern subdwarfs outside ZTF (`JL 244`, `GALEX J130551.3-365700`) benefit from multi-epoch ground-based high-speed photometry, while lower-priority single-sector pulsator candidates remain deferred pending additional TESS sectors.
