---
id: ztf-dr24-hats-30m-compact-stars-survey
name: "ZTF DR24 HATS 30.24-Million-Star Multi-Channel Survey: Short-Period Variable White Dwarfs, Eclipsing WDs, Microlensing, and Permanent Fading"
batch_count: 11
short_description: "30.24M-star ZTF DR24 GPU search: 11 candidate short-period/eclipsing WDs, microlensing, and a +3.05m fade"
subtitle: "30,241,152 ZTF DR24 stars · 267,309 Northern Gaia WDs/sdBs (100% of 12,364 partitions) · <0.047% null FP · 11 candidates"
claim: "A multi-channel GPU search of 30,241,152 clean multi-band stars in the 8-year ZTF DR24 Enhanced HATS archive—combining 267,309 Northern-sky (Dec > -30 deg) Gaia white dwarfs, hot subdwarfs, and compact binaries across 100% (12,364/12,364) of archive partitions with 29,973,843 broad-field stars across 320 partitions—calibrated to <0.047% empirical false-positive rate across 14,939 time-shuffled real stars and validated by blind recoveries of the known spotted white dwarf SDSS J152934.98+292801.9 (Kilic et al. 2015, arXiv:1511.07320), ZTF J1539+5027 (106.4 sigma), ZTF J2008+4449 (Gandalf), ZTF J1924+3104, ZTF J0139+5245, and ZTF J0328-1219, identifies 11 visually checked candidates with no published match found so far: 5 short-period variable white dwarfs of undetermined origin (4.80-54.53 min), 2 short-period ZZ Ceti pulsators (4.15 and 5.12 min), 2 deeply eclipsing isolated white dwarfs (+0.84 to +1.07 mag), 1 achromatic 2024 Galactic-plane gravitational microlensing event (-1.75 mag), and 1 permanent +3.05 mag multi-band fading star."
claim_type: archival survey
status: candidate
kind: archival-survey
uat:
  - White dwarf stars
  - Compact binary stars
  - Gravitational microlensing
  - Time domain astronomy
moving: false
discoverer: "Brian Jordan (@bcjordan)"
discovered_date: "2026-12-22"
viewer: figure
images:
  figure: findings/assets/ztf-dr24-hats-30m-compact-stars-survey/survey_validation_and_calibration.webp
  figure_caption: "ZTF DR24 HATS 30.24M-star survey scope, blind real controls, calibrated time-shuffled null (<0.047% FP), and synthetic injections"
  crosshair: false
  cutout_label: "ZTF DR24 HATS 30.24M-star survey scope, blind controls, null calibration, and synthetic injections"
  scale_label: "30,241,152 clean multi-band stars · 2018-2026 ZTF DR24 g/r/i"
  cutouts:
    - src: findings/assets/ztf-dr24-hats-30m-compact-stars-survey/survey_validation_and_calibration.webp
      label: "Survey scope (30.24M stars), blind LISA/debris controls, <0.047% time-shuffled null, and injection completeness"
    - src: findings/assets/ztf-dr24-hats-30m-compact-stars-survey/ultra_compact_wd_discoveries.webp
      label: "Five short-period variable white dwarf candidates plus known spotted WD SDSS J1529+2928 (Kilic et al. 2015; P = 4.80-54.53 min) phase-folded across 8 years of ZTF DR24"
    - src: findings/assets/ztf-dr24-hats-30m-compact-stars-survey/eclipsing_wds_and_zz_ceti.webp
      label: "Deeply eclipsing isolated white dwarfs ZTF J1834+2234 and ZTF J0803+0744 plus two short-period ZZ Ceti pulsators"
    - src: findings/assets/ztf-dr24-hats-30m-compact-stars-survey/microlensing_and_fading_discoveries.webp
      label: "2024 Galactic-plane microlensing event ZTF J1901+2236 (-1.75 mag) and permanent +3.05 mag fading star ZTF J0136+6047"
coords: null
summary_rows:
  - label: Stars swept
    value: "30,241,152 clean multi-band stars"
    dim: "267,309 Northern Gaia WDs/sdBs (12,364/12,364 parts) + 29,973,843 broad-field stars (320 parts)"
  - label: Blind controls
    value: "10/14 PASS · Gandalf & J1924+3104 rediscovered"
    dim: "J1539+5027 (106.4 sigma chirp), J1901+5309 (219.3 sigma), J0139+5245, J0328-1219, WD 1856+534 b ingress"
  - label: Null calibration
    value: "< 0.047% FP across all 7 statistics"
    dim: "N = 14,939 time-shuffled real ZTF DR24 stars (0.0000%-0.0469% vs 0.10% gate)"
  - label: Injections
    value: "100% const-P · 96.9% chirping DWD · 84.4% vanish"
    dim: "69.3% narrow WD transits (>=3 in-transit) · 52.8% symmetric self-lensing pulses"
  - label: Candidate harvest
    value: "11 visually checked candidates (+1 known WD)"
    dim: "5 short-period variable WDs, 2 ZZ Ceti, 2 eclipsing WDs, 1 microlensing, 1 +3.05m fade; SDSS J1529+2928 credited to Kilic+2015"
credit:
  observed_by: "Zwicky Transient Facility (ZTF DR24 Enhanced HATS Public Archive via IRSA/IPAC); ESA Gaia DR3/DR4"
  catalogs: "Gentile Fusillo et al. (2021) Gaia EDR3 WD catalog; Culpan et al. (2022) hot subdwarf catalog; Gaia DR4 compact/NSS tables"
  analyzed_by: "Brian Jordan (@bcjordan)"
data:
  survey: "ZTF DR24 Enhanced HATS Parquet Collection"
  release: "s3://ipac-irsa-ztf/ztf/enhanced/dr24/lc/hats/ (5.40B LCs, 8.4 TB, 2018-2026 g/r/i photometry)"
  usage_rules: "All inputs are public non-embargoed archive products (IRSA ZTF DR24 HATS, ESA Gaia DR3/DR4, VizieR, SIMBAD)."
known_check:
  date: "2026-12-22"
  sources:
    - SIMBAD (CfA)
    - AAVSO VSX
    - Gaia DR3 and Gaia DR3 Variability tables
    - Chen et al. (2020) ZTF periodic variable catalog
    - Burdge et al. (2020) ZTF ultra-compact binary catalog
    - OpenAlex and arXiv literature search by coordinates and Gaia DR3 IDs
  result: "ZTF J1529+2928 (Gaia DR3 1273456463234876288, 38.15 min) is previously published spotted rotating white dwarf SDSS J152934.98+292801.9 (Kilic et al. 2015, arXiv:1511.07320) and has been moved to blind controls (see 2026-12-23 erratum), leaving 11 photometric candidates with no prior variability/period/event match found so far; also independently recovered published ZTF J2008+4449 (Gandalf), ZTF J1924+3104, 46 VSX, 24 Gaia DR3 Variability, and 5 Chen+2020 systems."
reported_to: "not yet"
reproduce:
  command: "python3 findings/code/ztf-dr24-hats-30m-compact-stars-survey/reproduce.py"
  files:
    - path: findings/code/ztf-dr24-hats-30m-compact-stars-survey/reproduce.py
      label: Deterministic verification of sweep counts, null gate, blind controls, and candidate tables
    - path: findings/code/ztf-dr24-hats-30m-compact-stars-survey/tier1_discoveries.csv
      label: Archived 12-row catalog (11 candidates plus 1 previously published object, SDSS J1529+2928 / Kilic et al. 2015)
    - path: findings/code/ztf-dr24-hats-30m-compact-stars-survey/blind_controls_and_rediscoveries.csv
      label: All 14 blind real controls, 2 published blind rediscoveries, and 2 verified halo pulsators
    - path: findings/code/ztf-dr24-hats-30m-compact-stars-survey/survey_summary.json
      label: Full sweep telemetry, calibrated null table, synthetic injections, and artifact taxonomy
    - path: findings/code/ztf-dr24-hats-30m-compact-stars-survey/eclipsing_wd_epochs.json
      label: Eclipse-night epoch logs for ZTF J1834+2234 and ZTF J0803+0744, ZTF J1901+2236 fit, and WD 1856+534 b ingress diagnostic
  repo: null
  data_inputs: "Public anonymous S3 archive s3://ipac-irsa-ztf/ztf/enhanced/dr24/lc/hats/ cross-matched with Gaia DR3/DR4 compact-object catalogs."
---

> [!IMPORTANT]
> **Erratum (2026-12-23):** **`ZTF J1529+2928` (`Gaia DR3 1273456463234876288`, `38.15 min`) is not a new discovery.** It is **`SDSS J152934.98+292801.9`**, discovered and published by **Kilic et al. (2015, `arXiv:1511.07320`, *"A Dark Spot on a Massive White Dwarf"*)**, who identified the same `38 min` (`37.7 d^-1`) modulation as a dark spot on a massive rotating white dwarf and ruled out stellar/brown-dwarf binary companions with Gemini radial velocities. It is reclassified from the unpublished list to a blind control recovery, leaving **`11` photometric candidates** (`status` downgraded from `verified` to `candidate`). In addition, the remaining five short-period white dwarfs are relabeled **short-period variable white dwarfs** (rotation, pulsation, or orbital motion—and `2P` harmonics—remain open without spectroscopy).

## Plain-language summary

Using 8 years of public Zwicky Transient Facility (ZTF DR24) multi-band light curves, we searched 30.24 million stars—including every Northern-sky Gaia white dwarf and hot subdwarf—for short-period variable white dwarfs, eclipsing white dwarfs, gravitational microlensing, and permanently fading stars. After null-rate calibration, blind control recovery (including previously published spotted white dwarf SDSS J1529+2928, Kilic et al. 2015), and visual inspection of every finalist, we report 11 photometric candidates across all four regimes.

## Introduction

Ultra-compact double white dwarfs (periods under one hour) are key verification sources for space-based gravitational-wave detectors, yet rapid orbital decay smears constant-period Fourier searches over multi-year baselines, while narrow white dwarf eclipses, Galactic microlensing, and permanent fading events are easily missed in sparse photometry. The 8-year ZTF DR24 Enhanced HATS archive (5.40B light curves, 2018–2026, g/r/i) enables a unified search across both Northern-sky compact stars and tens of millions of broad-field sources.

## Methods

We built a four-channel GPU engine streaming ZTF DR24 Parquet partitions from IRSA S3: (1) 9-tap NUFFT with H=1 GLS and kappa-guarded H=2 Toeplitz-Cholesky statistics on both the coherent 8-year baseline and a 4-chunk semi-coherent stack for chirping binaries; (2) sparse dip-pair exact cBLS (leave-one-out vetoed) plus asymmetric debris-dip excess; (3) an achromatic symmetric positive-pulse detector; and (4) a permanent step-drop changepoint detector (>=1 yr pre/post baselines). We swept 267,309 Northern-sky (Dec > -30 deg) Gaia white dwarfs, hot subdwarfs, and compact/NSS binaries across 100% (12,364/12,364, zero errors) of HATS partitions plus 29,973,843 clean broad-field stars (N_clean >= 60 from 187,282,912 raw rows) across 320 partitions (30,241,152 stars total). Thresholds were calibrated on 14,939 time-shuffled real ZTF stars (<0.047% empirical FP across all seven statistics, vs. 0.10% gate) and validated via synthetic injections (100.0% constant-P DWDs, 96.9% chirping DWDs at ZTF J1539+5027's Pdot, 84.4% vanishing stars, 69.3% narrow WD transits with >=3 epochs, 52.8% positive pulses) plus blind control recoveries of ZTF J1539+5027 (106.4 sigma), ZTF J1901+5309 (219.3 sigma), ZTF J2055+4651 (179.2 sigma), ZTF J2130+4420 (102.9 sigma), PTF J0533+0209 (85.0 sigma), ZTF J1905+3134 (28.8 sigma), Gaia14aae (27.4 sigma), ZTF J2029+1534 (10.6 sigma), ZTF J0139+5245, ZTF J0328-1219, and WD 1856+534 b (three of the four deepest 8-yr epochs at transit ingress, motivating our lowered 0.08 mag dip floor).

## Results

Vetting (alias removal, 4 arcsec deduplication, five-catalog VizieR/SIMBAD/arXiv cross-matching, FP64 phase-coherence/odd-even/Pdot/Paczynski-vs-flare tests, and visual inspection) blindly rediscovered ZTF J2008+4449 ("Gandalf", 6.5558 min), ZTF J1924+3104 (17.9345 min), and the published spotted rotating white dwarf **SDSS J152934.98+292801.9** (Kilic et al. 2015, `arXiv:1511.07320`; `38.1466 min`) alongside 46 VSX, 24 Gaia DR3 Variability, and 5 Chen+2020 variables, leaving 11 visually checked photometric candidates (table retains SDSS J1529+2928 explicitly marked as a known object):

| Designation (Gaia DR3) | Class | Period / Timescale | Amp / Depth | G / M_G / BP-RP | N_clean | Key Signature |
|---|---|---|---:|---|---:|---|
| ZTF J2022+3744 (`2058001302926573568`) | Short-period var. WD | 8.8580 min | 0.192g / 0.107r | 18.38 / 12.42 / +0.285 | 2,109 | GLS=0.464, g-r=0.992 |
| ZTF J2140+2621 (`1800330065758985728`) | Short-period var. WD | 4.7967 min | 0.054g / 0.041r | 17.50 / 10.43 / -0.280 | 2,849 | 27.1 kK hot WD, g-r=0.972 |
| ZTF J0353+4315 (`231728432107379712`) | Short-period var. WD | 26.4809 min | 0.278g / 0.293r | 19.16 / 11.36 / -0.177 | 3,116 | 1.05 Msun, achromatic |
| SDSS J1529+2928 (`1273456463234876288`) | **Known spotted WD (Kilic+2015)** | 38.1466 min | 0.078g / 0.065r | 17.49 / 12.78 / +0.086 | 1,838 | Blind recovery (`arXiv:1511.07320`), 0.96 Msun |
| ZTF J1616+5410 (`1428562506980546688`) | Short-period var. WD | 47.6444 min | 0.085g / 0.048r | 18.24 / 13.38 / +0.385 | 3,842 | Odd/even asym (0.016/0.036m) |
| ZTF J1144+3657 (`4032767376599796992`) | Short-period var. WD | 54.5257 min | 0.211g / 0.593r | 19.91 / 13.01 / +0.363 | 4,030 | Sub-CV-min red-excess |
| ZTF J1748+3237 (`4598170069882787712`) | ZZ Ceti pulsator | 4.1538 min | 0.037g / 0.032r | 17.76 / 11.98 / +0.066 | 2,821 | 249.2 s coherent DAV |
| ZTF J1637+4405 (`1405400126310361216`) | ZZ Ceti pulsator | 5.1169 min | 0.026g / 0.023r | 18.28 / 11.82 / -0.002 | 8,411 | 307.0 s DAV (multi-yr beat) |
| ZTF J1834+2234 (`4535178803913348352`) | Eclipsing WD | 20–30m (18 nights) | +0.85 to +1.07m | 17.22 / 11.72 / -0.004 | 3,252 | 17-pt 20.8m & +1.07m g+r |
| ZTF J0803+0744 (`3145799081711798784`) | Eclipsing hot WD | 15m (6 nights) | +0.837m (54%) | 17.73 / 11.04 / -0.201 | 1,281 | 18-pt 15.0m; 5 repeat nights |
| ZTF J1901+2236 (Galactic plane) | Microlensing | Jun 2024, t_E=17.7 d | -1.75m (A~5x) | 18.41g / 17.32r | 4,893 | 340 g+r pts, pre-peak shoulder |
| ZTF J0136+6047 (`509914494660083584`) | Permanent fade | 2024–2025 (>=1.5 yr) | +3.03g / +3.06r | 17.73 / 5.45 / +1.340 | 2,260 | PM=1.81 mas/yr, 4.5 yr flat |

## Discussion

Visual inspection and Gaia DR3 proper-motion checks rejected high-proper-motion ZTF aperture walk-offs (up to 1,490.9 mas/yr), single-bin harmonic spikes, saturated i-only stars, single-night glitches, overlapping field zero-point offsets, dwarf-nova outbursts, and random three-point cBLS alignments, while two broad-field halo SX Phe/HADS pulsators (ZTF J1509+3253 and ZTF J1604+1327) are archived separately. All 11 remaining objects are photometric candidates (after moving SDSS J1529+2928 to blind controls): ZTF J1834+2234 and ZTF J0803+0744 may have true periods that are integer sub-multiples of 3.069 d and 4.931 d, and phase-resolved spectroscopy of the short-period variable white dwarfs, high-speed eclipse photometry of the two eclipsers, and faint-state spectroscopy of ZTF J0136+6047 are the decisive next tests.
