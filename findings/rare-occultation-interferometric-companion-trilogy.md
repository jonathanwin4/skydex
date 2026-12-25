---
id: rare-occultation-interferometric-companion-trilogy
name: "Three rare stellar systems: a 1,957-day dust occultation due again in early 2027, the companion of 18 Peg, and a mid-eclipse infrared brightening"
batch_count: 3
short_description: "A star due to go dark for a year in 2027, a hidden companion seen at last, and an eclipse that glowed in infrared"
subtitle: "Next blackout: half-light 19 Feb 2027 if periodic, watch Jan-May 2027 · 18 Peg B = 1.72 Msun dwarf · W2 +23.7% during a 2018 eclipse"
claim: "Archival data identify three candidate rare systems: (A) Gaia DR4 6088716819028539008, an M2.5-M3 dwarf dimmed by dust to 3.67 +/- 0.11% of its optical flux for about 356 d every 1,956.8 d, with the sixth ingress predicted for 2027 February 19 if strictly periodic (95% range February 12 to April 22); (B) the companion of the B3 giant 18 Peg, resolved in archival VLTI/PIONIER data and weighed with Gaia DR4 at 1.72 +/- 0.05 (stat) +/- 0.04 (sys) solar masses, a luminous A/F dwarf and not a lone neutron star; and (C) a +23.7% (13.7 sigma) 4.6 um brightening of the known young dipper Gaia DR4 2082534881979041280 during its 2018 optical eclipse."
claim_type: new discovery
status: candidate
kind: rare-stellar-systems
uat:
  - Occultation
  - Circumstellar dust
  - Astrometric binary stars
  - Long baseline interferometry
moving: false
discoverer: "Brian Jordan (@bcjordan)"
discovered_date: "2026-12-23"
viewer: figure
images:
  figure: findings/assets/rare-occultation-interferometric-companion-trilogy/hero_rare_systems_trilogy.webp
  figure_caption: "Top: labelled geometry renders (A, C) and an 18 Peg sky-plane reconstruction (B). Bottom: real measurements"
  crosshair: false
  cutout_label: "Three rare systems: geometry renders above, real measurements below"
  scale_label: "Renders not to scale; 18 Peg positions to scale"
  cutouts:
    - src: findings/assets/rare-occultation-interferometric-companion-trilogy/hero_rare_systems_trilogy.webp
      label: "Overview: geometry renders (not to scale) and sky-plane reconstruction above the real measurements"
    - src: findings/assets/rare-occultation-interferometric-companion-trilogy/cena_1957d_blackout_forecast.webp
      label: "System A: 27 years of photometry, real VST images, folded eclipses, and the January-May 2027 forecast"
    - src: findings/assets/rare-occultation-interferometric-companion-trilogy/peg18_pionier_gaia_detection.webp
      label: "System B: PIONIER closure phases and visibilities, Gaia DR4 wobble, velocities, and the joint orbit of 18 Peg"
    - src: findings/assets/rare-occultation-interferometric-companion-trilogy/mid_eclipse_w2_flash_anatomy.webp
      label: "System C: WISE difference images, the 2018 optical eclipse, single exposures, and 180 control measurements"
coords: null
identifiers:
  - "Gaia DR4 6088716819028539008"
  - "VHS J132435.56-425103.4"
  - "18 Peg"
  - "HD 209008"
  - "HIP 108612"
  - "Gaia DR4 2721401749600227200"
  - "Gaia DR4 2082534881979041280"
  - "ASASSN-V J201504.29+462719.9"
  - "ZTF18aboksfn"
summary_rows:
  - label: A. When to watch
    value: "19 Feb 2027 if periodic; watch mid-Jan to mid-May"
    dim: "16-25 Mar if the last delay repeats; 21 Apr from optical data alone"
  - label: A. Position
    value: "201.148140, -42.851009 (J2017.5)"
    dim: "G = 19.25, i = 18.35; falls 3.59 mag to i near 21.9; galaxy 4.4 arcsec north"
  - label: A. Period
    value: "1,956.80 d (68% range 1,956.5-1,970.2 d)"
    dim: "eclipse 5 ran 25.5 +/- 4.5 d later than eclipse 4"
  - label: B. 18 Peg companion
    value: "1.72 +/- 0.05 +/- 0.04 solar masses"
    dim: "330.033100, +6.717450 (J2017.5) · 2,190 +/- 3 d orbit · 2.76 +/- 0.11% of the primary's H-band light"
  - label: C. Infrared brightening
    value: "4.6 um +23.7% (13.7 sigma), 3.4 um -8.1% (-5.2 sigma)"
    dim: "303.767915, +46.455527 (J2017.5) · 2018 May 18-20, G 2.76 mag fainter at the time"
credit:
  observed_by: "ESO (VST/OmegaCAM, MPG 2.2 m/WFI, VLT/VIMOS, VISTA; VLTI/PIONIER programs 093.C-0503, 109.23HT, 114.27FM); CTIO Mosaic; SkyMapper; ESA Gaia DR4; NASA WISE/NEOWISE; ZTF"
  prior_work: "18 Peg binary orbit: Irrgang et al. (2016); PIONIER observations and earlier detection limits: Frost et al. (2025). System C dipper and 2018 eclipse: Tzanidakis et al. (2025)"
  analyzed_by: "Brian Jordan (@bcjordan)"
data:
  survey: "ESO, NOIRLab, Gaia DR4, IRSA WISE/NEOWISE, ZTF and Optical Interferometry Database archives"
  release: "Public archival data, 1999-2026"
  usage_rules: "All inputs are public archive products."
known_check:
  date: "2026-12-24"
  sources:
    - "arXiv and web literature searches by name and identifier"
    - "AAVSO VSX, GCVS, ASAS-SN, ATLAS, Gaia DR3 variability, OGLE and TESS eclipsing-binary tables via VizieR (system A, 2026-12-23)"
    - "Existing Skydex findings"
  result: "No earlier report found of the system A eclipses, of a resolved 18 Peg companion, or of the system C infrared brightening. Not completed: SIMBAD and live VizieR (offline on 2026-12-24), the live VSX site (blocked automated access), and OpenAlex, NED and ADS (no usable query). Priority is therefore provisional."
reported_to: "not yet"
reproduce:
  command: "python3 findings/code/rare-occultation-interferometric-companion-trilogy/verify.py"
  files:
    - path: findings/code/rare-occultation-interferometric-companion-trilogy/verify.py
      label: Recomputes fit quality, eclipse dates, predictions and infrared significances
    - path: findings/code/rare-occultation-interferometric-companion-trilogy/catalog.csv
      label: Coordinates, identifiers, ephemerides and key measurements of the three systems
    - path: findings/code/rare-occultation-interferometric-companion-trilogy/cena_photometry.csv
      label: "System A: 324 brightness measurements, including 14 flagged exclusions"
    - path: findings/code/rare-occultation-interferometric-companion-trilogy/cena_fits.csv
      label: "System A: best periodic fit and 300 bootstrap fits"
    - path: findings/code/rare-occultation-interferometric-companion-trilogy/cena_timing_fit.json
      label: "System A: fit with a separate time shift per eclipse"
    - path: findings/code/rare-occultation-interferometric-companion-trilogy/peg18_pionier.csv
      label: "System B: calibrated closure phases and squared visibilities"
    - path: findings/code/rare-occultation-interferometric-companion-trilogy/peg18_positions.csv
      label: "System B: measured and predicted companion positions"
    - path: findings/code/rare-occultation-interferometric-companion-trilogy/peg18_gaia_transits.csv
      label: "System B: Gaia DR4 along-scan positions per transit"
    - path: findings/code/rare-occultation-interferometric-companion-trilogy/peg18_bestfit.json
      label: "System B: best-fit joint orbit"
    - path: findings/code/rare-occultation-interferometric-companion-trilogy/w2_difference_photometry.csv
      label: "System C: two-star difference photometry for 11 same-season visits"
    - path: findings/code/rare-occultation-interferometric-companion-trilogy/w2_field_controls.csv
      label: "System C: 18 field stars measured the same way"
    - path: findings/code/rare-occultation-interferometric-companion-trilogy/w2_exposures.csv
      label: "System C: 26 single exposures of the 2018 May visit"
    - path: findings/code/rare-occultation-interferometric-companion-trilogy/w2_neowise_visits.csv
      label: "System C: infrared visit medians, 2014-2024"
    - path: findings/code/rare-occultation-interferometric-companion-trilogy/w2_optical_eclipse.csv
      label: "System C: Gaia and ZTF photometry around the 2018 eclipse"
  repo: null
  data_inputs: "Public ESO, NOIRLab, Gaia, IRSA, ZTF and Optical Interferometry Database archives"
---

## Plain-language summary

A faint red star near the galaxy Centaurus A goes almost completely dark for about a year, every 5.4 years, and should start fading again between February and April 2027. We also report the hidden companion of the bright star 18 Pegasi, seen directly in archival data, and a young star that brightened in the infrared while dust blocked its visible light.

## Introduction

Long dusty eclipses, unseen companions and infrared echoes each probe material that is normally invisible around stars. All three signals here were already sitting in public archives.

## Methods

**A:** 310 optical and infrared measurements (1999–2026) were fitted with a periodic dust-extinction model, with dates from 300 block-bootstrap fits. **B:** 480 PIONIER closure phases and visibilities from eight nights were fitted jointly with 85 Gaia DR4 transits and 94 velocities. **C:** WISE images were differenced against ten same-season visits while fitting the neighbour 9.1″ away; 18 field stars supplied 180 control measurements.

## Results

| System | RA, Dec (J2017.5) | Key result |
|---|---|---|
| A. Gaia DR4 6088716819028539008 | 201.148140, −42.851009 | P = 1,956.80 d; half-light width 356 d; optical floor 3.67 ± 0.11% |
| B. 18 Peg (HD 209008) | 330.033100, +6.717450 | M₂ = 1.72 ± 0.05 ± 0.04 M☉; P = 2,190 ± 3 d; a = 16.33 ± 0.12 mas |
| C. Gaia DR4 2082534881979041280 | 303.767915, +46.455527 | 4.6 µm +23.7% (13.7σ); 3.4 µm −8.1% (−5.2σ) |

**A:** Half-light ingress is predicted for 2027 February 19 (95% range February 12 to April 22). Eclipse 5 ran 25.5 ± 4.5 d later than eclipse 4 (5.6σ), and a repeat gives March 16–25. **B:** The companion lowers PIONIER χ² from 826 to 172, and Gaia plus velocities alone predict all five measured positions (χ² ≤ 4.4 for two degrees of freedom). Its light matches an A/F dwarf and excludes a lone neutron star or white dwarf. **C:** No control reached the target's 4.6 µm change (maximum +3.6%).

## Discussion

**A:** Eclipses 2 and 3 are thinly sampled, and the occulter could be a warped disk, a dust stream or a clump. Spectra are needed before early February 2027, then weekly resolved imaging to mid-May; a galaxy 4.4″ north demands good seeing. **B:** Three epochs test the orbit but cannot locate the companion alone, and the velocities need instrument offsets or a slow drift. **C:** The 2018 eclipse was a series of dips from February to July, and the infrared visit sampled two days of it. The brightening lasted between 1.8 and 361 days, so "flash" is unproven; warm dust (490–930 K) and CO gas both fit. Panels A and C of the overview are illustrative renders, not images.
