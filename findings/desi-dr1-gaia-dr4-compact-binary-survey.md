---
id: desi-dr1-gaia-dr4-compact-binary-survey
name: DESI DR1 Multi-Epoch Radial Velocity and Gaia DR4 Compact Binary Survey
batch_count: 9
short_description: "DESI DR1 RV + Gaia DR4 + ZTF + TESS survey of 1.47M multi-epoch stars: 7 Tier-1 and 2 Tier-2 unpublished binaries."
claim: "A joint spectroscopic, astrometric, and photometric search of 7,618,216 DESI DR1 Milky Way Survey exposures across 1,472,695 clean multi-epoch stars—paired with Gaia DR4, ZTF DR23, TESS 200-second FFIs, and direct per-exposure DESI cframe cross-correlation vetting—yields 7 Tier-1 and 2 Tier-2 unpublished binary candidates, including LISA-band (2.06-2.82 hr) white dwarf binaries and a joint Gaia DR4 astrometric (i=53.73 deg, P=44.017 d) plus 4-night DESI SB1 dark companion candidate with exact dynamical mass M_2=1.17 M_sun."
claim_type: archival survey
status: candidate
kind: compact-object-survey
uat:
  - "White dwarf stars"
  - "Spectroscopic binary stars"
  - "Astrometric binary stars"
  - "Close binary stars"
  - "Eclipsing binary stars"
moving: false
discoverer: "Brian Jordan (@bcjordan)"
discovered_date: "2026-12-22"
viewer: figure
images:
  figure: findings/assets/desi-dr1-gaia-dr4-compact-binary-survey/survey_overview.webp
  figure_caption: "Gaia DR4 dereddened HR diagram, 389,788-star RV-constant error calibration, and orbital period vs. companion mass landscape for the DESI DR1 compact-binary survey."
  crosshair: false
  scale_label: "DESI DR1 x Gaia DR4 x ZTF DR23 x TESS 200s FFI survey overview and flagship forensics"
  cutout_label: "DESI DR1 and Gaia DR4 spectroscopic+photometric binary survey diagnostics"
  cutouts:
    - src: findings/assets/desi-dr1-gaia-dr4-compact-binary-survey/survey_overview.webp
      label: "Survey overview: dereddened Gaia DR4 HRD, 389,788-star RV control calibration, and P_orb vs. M_2 landscape"
    - src: findings/assets/desi-dr1-gaia-dr4-compact-binary-survey/dark_sb1_j1501_forensics.webp
      label: "J150113.3+015954: DESI DR1 H-gamma spectra, 4-night SB1 orbit at Gaia DR4 P=44.017 d (M_2=1.17 M_sun), and flat ZTF light curve"
    - src: findings/assets/desi-dr1-gaia-dr4-compact-binary-survey/lisa_wd_j1611_forensics.webp
      label: "J161117.5+401703: DESI DR1 H-beta Doppler shift (+101.5 km/s in 19.8 min), ZTF 123.53-min light curve, and periodogram"
coords: null
identifiers:
  - "Gaia DR4 1379988076130545536"
  - "Gaia DR4 1435429403772609920"
  - "Gaia DR4 3226359607186259456"
  - "Gaia DR4 291000256395937408"
  - "WDJ013900.23+240258.42"
  - "Gaia DR4 5457854984457402624"
  - "Gaia DR4 1153413093679559680"
  - "Gaia DR4 1077301256672658176"
  - "Gaia DR4 3575600032434335872"
  - "Gaia DR4 3870058038148960000"
summary_rows:
  - label: survey scope
    value: "7,618,216 exposures · 1,472,695 multi-epoch stars"
    dim: "All 18 DESI DR1 MWS rvpix_exp catalogs (4,316,686 unique stars) x Gaia DR4 x ZTF DR23 x TESS 200s FFIs"
  - label: error calibration
    value: "389,788 bright 2-epoch RV controls (p50=0.654)"
    dim: "+1.5 km/s quadrature floor restores half-normal core (ideal 0.675); 5 bad EXPIDs and 39 exposure-petals masked"
  - label: blind controls
    value: "SDSS J1630+4233 ELM DWD + 8 known binaries"
    dim: "39.8-min ELM control recovered at 8.87 sigma (CCF +492.6 km/s); 8 known eclipsing/PCEB/sdB periods recovered to <1 s"
  - label: Tier-1 & Tier-2
    value: "7 Tier-1 + 2 Tier-2 unpublished binaries"
    dim: "2.06-2.82 hr LISA-band WDs, 6-night ELM WD, 5-epoch sdB, 19-epoch ECL, and Gaia DR4+DESI M_2=1.17 M_sun dark SB1"
  - label: spectral kills
    value: "16 outright cframe CCF kills (+3 automated flags)"
    dim: "Direct DESI cframe-b/r inspection killed emission-line CV velocity blowups (incl. 421 km/s BH impostor) and template flips"
reproduce:
  command: "python3 findings/code/desi-dr1-gaia-dr4-compact-binary-survey/reproduce.py"
  files:
    - path: findings/code/desi-dr1-gaia-dr4-compact-binary-survey/reproduce.py
      label: "Offline stdlib verification of sample counts, Keplerian mass functions, M_2=1.17 M_sun inclination solve, and kill ledger"
    - path: findings/code/desi-dr1-gaia-dr4-compact-binary-survey/summary.json
      label: "DESI DR1 sample statistics, systematic masks, 389,788-star calibration quantiles, and vetting funnel"
    - path: findings/code/desi-dr1-gaia-dr4-compact-binary-survey/tier1_discoveries.csv
      label: "All 7 Tier-1 unpublished spectroscopic+photometric binaries with coordinates, CCF, orbital parameters, and alias caveats"
    - path: findings/code/desi-dr1-gaia-dr4-compact-binary-survey/tier2_candidates.csv
      label: "Both Tier-2 unpublished K-dwarf SB1 binaries with 1P vs. 2P orbital solutions"
    - path: findings/code/desi-dr1-gaia-dr4-compact-binary-survey/controls_and_recoveries.csv
      label: "Blind control recovery (SDSS J1630+4233), 8 known compact-binary recoveries, and 4 PM22-excluded giant binaries"
    - path: findings/code/desi-dr1-gaia-dr4-compact-binary-survey/killed_false_positives.csv
      label: "Complete ledger of 16 outright DESI cframe CCF false-positive kills (12 emission-line blowups, 4 template flips)"
  repo: null
  data_inputs: "DESI DR1 Milky Way Survey exposure-level rvspecfit catalogs (18 rvpix_exp-*.fits) and per-exposure cframe-b/r spectra (data.desi.lbl.gov/public/dr1/), ESA Gaia DR4 TAP (gaia_source, nss_two_body_orbit, nss_masses, bh_two_body_orbit), IRSA ZTF DR23, and AWS S3 TESS 200-second FFI cutouts (Sectors 56-110)."
credit:
  observed_by: "DESI Collaboration (DR1 Milky Way Survey), ESA Gaia DR4, Zwicky Transient Facility (ZTF DR23), and NASA TESS"
  measured_by: "Brian Jordan (@bcjordan)"
  found_by: "Brian Jordan (@bcjordan)"
data:
  survey: "DESI DR1 MWS, Gaia DR4, ZTF DR23, TESS 200-second FFIs"
  release: "DESI DR1 (iron v1.0), ESA Gaia DR4, ZTF DR23, TESS S56-S110"
  usage_rules: "Public archival data (DESI DR1, ESA Gaia Archive, IRSA/ZTF, MAST/TESS); derived measurements and compressed figures only."
known_check:
  date: "2026-12-22"
  sources:
    - "SIMBAD TAP & Sesame"
    - "AAVSO VSX"
    - "VizieR binary and WD catalogs"
    - "ESA Gaia DR4 nss_two_body_orbit and bh_two_body_orbit"
    - "2020-2026 literature audit"
  result: "8 known compact/eclipsing binaries and the ELM DWD control SDSS J1630+4233 were blindly recovered and separated; 4 luminous-giant binaries were excluded as dark-object claims under PM22 optical flux ratios; 7 Tier-1 and 2 Tier-2 binaries have no prior published orbital solutions."
reported_to: "not yet"
---

## Plain-language summary
We mined 7.62 million individual stellar exposures from the DESI Data Release 1 Milky Way Survey and combined them with Gaia DR4 astrometry, ZTF DR23 photometry, and TESS 200-second images to hunt for close compact-object binaries. After verifying radial-velocity shifts directly in raw DESI spectra to reject pipeline artifacts, we identify 7 Tier-1 and 2 Tier-2 unpublished binary candidates—including LISA-band white dwarfs with 2.1-2.8 hour periods and a 44-day single-lined binary whose joint Gaia DR4 inclination and DESI velocity curve yield an exact companion mass of 1.17 solar masses.

## Introduction
Short-period white dwarf binaries, hot subdwarf binaries, and dormant compact-object companions to main-sequence stars are readily missed by photometry alone when inclination is low or eclipses are absent. Exposure-level DESI DR1 Milky Way Survey radial velocities capture 15-to-30-minute velocity swings directly, and pairing them with Gaia DR4 astrometric orbits, 1-arcsec ZTF light curves, and pixel-localized TESS 200-second cutouts breaks both orbital period and inclination degeneracies.

## Methods
We ingested all 18 public DESI DR1 `rvpix_exp-*.fits` catalogs (7,618,216 valid exposures; 4,316,686 stars; 1,472,695 clean multi-epoch stars after masking 5 bad exposures and 39 exposure-petals and applying `RVS_WARN == 0` and leave-one-out single-epoch glitch filters). Calibrating on 389,788 bright two-epoch controls (`G < 17.5`, `RUWE < 1.15`) showed raw formal errors underestimate scatter by ~2.7x, whereas a `1.5 km/s` quadrature floor restores a half-normal core (`p50 = 0.654` vs. `0.675`, `p68.3 = 1.091` vs. `1.000`). Selecting high-significance `dRV` outliers across Population A (141 WDs/sdBs/PCEBs) and Population B (263 giants/high-RUWE/MS SB1s) yielded 404 targets, which we joined to Gaia DR4, ZTF DR23 (with solar, sidereal, and lunar-synodic `n +/- 1/29.53 c/d` alias masking), and TESS `11x11` 200-second cutouts. For 48 shortlisted targets, we measured independent barycentric cross-correlation (CCF) shifts directly from per-exposure DESI `cframe-b/r` spectra alongside emission-line and `TiO 7050 A` checks.

## Results
Blind validation recovered the 39.8-min ELM double white dwarf control `SDSS J1630+4233` (`dRV = 407.0 km/s`, `8.87 sigma`; CCF `+492.6 km/s`) plus 8 known compact/eclipsing binaries to `<1 s` period accuracy. Direct `cframe` inspection eliminated 16 outright false positives (12 emission-line/CV `rvspecfit` velocity blowups—including a `421 km/s`, apparent `f(M) = 6.45 M_sun` BH impostor—and 4 broad-line/noise template flips; full ledger in `killed_false_positives.csv`). Four CCF-verified luminous-giant binaries were excluded as dark-companion claims because Pecaut & Mamajek (2022) optical flux ratios (`FR1 = 0.003-0.29`) permit hidden main-sequence companions.

| Target (Gaia DR4 ID) | Pop / `G` | `n_exp` (`n_nt`) | `dRV` / CCF (`r`) | `P_orb` (Source) | `K_1` (`km/s`) | `f(M)` (`M_sun`) | `M_2,min` / `M_2` (`M_sun`) | Key Diagnosis & Alias Caveat |
|---|---|---:|---|---|---|---|---|---|
| `J161117.5+401703` (`1379988076130545536`) | A1 DA WD (`17.75`) | `2` (`1`) | `101.5` / `+119.1` (`0.98`) | `123.53 m` (ZTF `z=426`) | `109.2 +- 14.2` | `0.0116` | `>=0.18` (`M_1=0.55`) | LISA-band DA WD (`+101.5 km/s` in `19.8 m`); `r>g` favors irradiated BD/dM or `2P=247m` DWD; `-1 c/d` alias at `135.16 m` |
| `J175912.9+611258` (`1435429403772609920`) | A1 ELM WD (`18.20`) | `6` (`6`) | `113.7` / `+109.4` (`0.98`) | `327.25 m` (ZTF `z=94`) | `73.0 +- 11.5` | `0.0092` | `>=0.12` (`M_1=0.31`) | 6-night `0.31 M_sun` ELM WD (`rchi2=1.77`); `+-1 c/d` aliases rejected (`chi2>45`), `-2 c/d` (`423.8 m`) secondary alias |
| `J045013.1-014548` (`3226359607186259456`) | A2 ELM/sdB (`17.76`) | `5` (`4`) | `155.7` / `+66.0` (`0.96`) | `252.42 m` (ZTF `z=31.5`) | `84.0 +- 4.0` | `0.0108` | `>=0.16` (`M_1=0.47`) | Achromatic ellipsoidal ELM/sdB (`rchi2=0.29`); DESI RVs uniquely break `+-1 c/d` ZTF aliases (`dchi2=+26.9`) |
| `J013900.3+240258` (`291000256395937408`) | A1 DA WD (`17.81`) | `2` (`2`) | `208.2` / `+207.3` (`0.96`) | `169.30 m` (ZTF `z=19.8`) | `>=104` (`368` lock) | `>=0.014` | `>=0.20` (`M_1=0.55`) | LISA-band high-`dRV` DA WD (`0.9 km/s` CCF agreement); `n=2` `T0`-lock (`K_1=368`) needs 3rd epoch to test massive WD |
| `J105336.5-263912` (`5457854984457402624`) | A2 ECL (`16.95`) | `19` (`5`) | `78.1` / `+97.7` (`0.93`) | `515.25 m` (ZTF/TESS/DR4) | `35.3 +- 1.2` | `0.0016` | `>=0.08` (`M_1=0.47`) | 19-epoch triple-survey lock (`rchi2=1.00`, TESS `2.2"`, DR4 `i=89.85 deg`); low-`q` compact eclipsing binary |
| `J150113.3+015954` (`1153413093679559680`) | B2 Dark SB1 (`13.40`) | `4` (`4`) | `61.5` / `+62.0` (`0.96`) | `44.0172 d` (DR4 Astro `26.7 sigma`) | `32.4 +- 1.4` | `0.1550` | `M_2=1.17` exact (`M_1=1.13`) | DR4 `i=53.73 deg` (`gof=0.15`, `tuwe=0.92`) + 4-night SB1 (`rchi2=1.60`) + flat ZTF; single MS `FR1=1.35` ruled out -> massive WD or inner binary pair |
| `J103230.7+723142` (`1077301256672658176`) | B3 ECL SB1 (`13.87`) | `3` (`3`) | `178.7` / `+176.2` (`0.94`) | `1.6952 d` (TESS/ZTF) | `94.8 +- 1.5` | `0.1498` | `>=0.84` (`M_1=1.18`) | Bright detached EB (`rchi2=1.99`, TESS `2.6"`); chromatic `g/r` eclipses indicate cooler K-star secondary (`FR1=0.22`) |

Two Tier-2 K-dwarf SB1s (`J115555.7-110639`, `P_phot = 0.6720 d` in ZTF/TESS `3.9"`, `M_2,min = 0.31 M_sun` at `1P` vs. dark `0.81 M_sun` at `2P`; and `J103257.5+093546`, `7` epochs, `P = 5.7340 d`, `M_2,min = 0.64 M_sun`) are documented in `tier2_candidates.csv`.

## Discussion
Two-epoch white dwarf orbits (`J161117.5+401703`, `J013900.3+240258`) retain `+-1 c/d` ZTF sidereal aliases (e.g., `135.16 min` for `J1611+4017`) and phase-span sensitivity, while `J175912.9+611258` admits a `-2 c/d` (`423.8 min`) alias; additional RV epochs resolve these uniquely. For `J150113.3+015954` (which has a resolved `1.49"` `G = 14.7` outer tertiary), high-resolution optical/NIR spectroscopy (`R >= 20,000`) and UV photometry will distinguish a near-Chandrasekhar `~1.17 M_sun` dark white dwarf from an unresolved `2 x 0.59 M_sun` inner main-sequence pair (`FR2 = 0.11`).
