---
id: multi-mission-archival-space-surveys
name: "Multi-Mission Archival Space Survey Synthesis"
batch_count: 4
short_description: "Four archive studies reveal novae in solar glare, particle storms, extended radio disks and glowing gas along six rims."
subtitle: "30 December seasons · 5 solar storms · 169 nearby galaxies · 6 projected H₂ alignments"
claim: "Four archival studies recover three known novae blindly, compare five proton events and measure a median radio-to-aromatic scale ratio of 1.350 in 169 galaxies. Blinded grading finds projected warm H₂ along radio rims in 6/15 preselected Galactic remnant fields versus 0/15 controls."
claim_type: archival survey
status: candidate
kind: archival-survey
uat:
  - Classical novae
  - Solar energetic particles
  - Galaxy structure
  - Supernova remnants
moving: false
discoverer: "Brian Jordan (@bcjordan)"
discovered_date: "2026-12-24"
viewer: figure
coords: null
images:
  figure: findings/assets/multi-mission-archival-space-surveys/hero_multi_mission_synthesis.webp
  figure_caption: "LASCO nova positions and difference image, a 48-hour proton flux record, NGC 3556 and the rim of G82.2+5.3."
  crosshair: false
  cutout_label: "Four archival measurements"
  scale_label: "Angular scales and time intervals are local to each panel"
  cutouts:
    - src: findings/assets/multi-mission-archival-space-surveys/hero_multi_mission_synthesis.webp
      label: "Three known novae in orange, GOES proton flux, NGC 3556 and projected H₂ in G82.2+5.3"
    - src: findings/assets/multi-mission-archival-space-surveys/soho_lasco_30yr_novae.webp
      label: "SOHO LASCO C3 difference images, forced light curves and injection recovery by December season"
    - src: findings/assets/multi-mission-archival-space-surveys/spherex_h2_snrs_radio_rims.webp
      label: "Six clear projected H₂ S(9) and S(11) alignments with radio contours and marked peaks"
    - src: findings/assets/multi-mission-archival-space-surveys/spherex_lotss_pah_and_geiger.webp
      label: "Galaxy scale lengths and exploratory GOES fluence during the November 2025 particle event"
summary_rows:
  - label: SOHO LASCO C3
    value: "3 known novae, 0 uncatalogued"
    dim: "132 persistent sources in 30 seasons, 0 detections with reversed drift"
  - label: Space Geiger
    value: "5 solar proton events"
    dim: "Best matching GOES energies in shared events were 44.8–45.5 MeV for VIS and 59.1–88.4 MeV for TESS"
  - label: Radio / PAH radius
    value: "1.350 in 169 galaxies"
    dim: "1.300 in the nested 74-galaxy sample, with a 95% bootstrap interval of 1.178–1.401"
  - label: Projected H₂
    value: "6/15 clear rims vs 0/15 controls"
    dim: "Preselected fields, one blinded reader, no claim of first identification or shock excitation"
credit:
  observed_by: "ESA/NASA SOHO LASCO, NASA TESS, ESA Euclid, NASA/ESA/CSA JWST, NASA/ESA Hubble, NOAA GOES, NASA SPHEREx, International LOFAR Telescope, CGPS/VGPS, NVSS and SUMSS"
  catalogs: "VSX, Gaia, 2MASS, OGLE, HyperLEDA, Green Galactic remnant catalogue, SNRcat, WISE H II catalogue and SIMBAD"
  analyzed_by: "Brian Jordan (@bcjordan)"
data:
  survey: "LASCO C3, four space telescopes and GOES, SPHEREx, LoTSS and Galactic radio continuum surveys"
  release: "C3 level 0.5 in December 1997–2026, particle events in 2024–2025, SPHEREx DR1 cubes and native Level 2 exposures, LoTSS DR3"
  usage_rules: "Public archival observations. Derived measurements accompany the entry."
known_check:
  date: "2026-12-24"
  sources:
    - "SkyDex findings on upstream main"
    - "Nova catalogues, VSX, Gaia, 2MASS and the OGLE atlas of Mróz et al. (2015)"
    - "Green designations, SNRcat, SIMBAD, VizieR, UWISH2, UKIRT and Spitzer studies"
  result: "No matching SkyDex survey entry found. The novae are known. The remnant audit left priority unresolved for every field. The six alignments are follow-up targets."
reported_to: "not yet"
reproduce:
  command: "python3 findings/code/multi-mission-archival-space-surveys/verify.py"
  data_inputs: "Reduced measurements and blinded grades. The verifier checks summary arithmetic, without refitting images or repeating the literature search."
  files:
    - path: findings/code/multi-mission-archival-space-surveys/catalog.csv
      label: "Four survey results, one row per study"
    - path: findings/code/multi-mission-archival-space-surveys/verify.py
      label: "Offline verification with the Python standard library"
    - path: findings/code/multi-mission-archival-space-surveys/README.md
      label: "Data definitions, calibration tests, display conventions and limitations"
    - path: findings/code/multi-mission-archival-space-surveys/seasons.csv
      label: "LASCO coverage, classifications, nulls and recovery fractions"
    - path: findings/code/multi-mission-archival-space-surveys/photometry.csv
      label: "Daily C3 photometry including excluded epochs"
    - path: findings/code/multi-mission-archival-space-surveys/events.csv
      label: "Five GOES onsets and sampled TESS and VIS maxima"
    - path: findings/code/multi-mission-archival-space-surveys/energy.csv
      label: "Primary GOES fit minima for both shared events"
    - path: findings/code/multi-mission-archival-space-surveys/goes18.csv
      label: "Five-minute proton flux above 100 MeV, November 2025"
    - path: findings/code/multi-mission-archival-space-surveys/galaxies.csv
      label: "Exponential radii, axis ratios and restricted sample membership"
    - path: findings/code/multi-mission-archival-space-surveys/rims.csv
      label: "Six graded rim peaks, sky positions and conditional line fits"
    - path: findings/code/multi-mission-archival-space-surveys/grades.csv
      label: "Fifteen anonymous pairs of blinded morphology grades"
    - path: findings/code/multi-mission-archival-space-surveys/line_tests.csv
      label: "Real and shifted line pairs with independent denominators"
    - path: findings/code/multi-mission-archival-space-surveys/injections.csv
      label: "Filament and partial shell recovery at six brightness levels"
---

## Plain-language summary

A telescope that blocks the Sun’s glare caught two known stellar eruptions weeks before their catalogued discovery dates. Three other archive studies used particle hits on cameras, the radio outlines of galaxies and glowing hydrogen around exploded stars to measure signals that ordinary images can miss.

## Introduction

The central question in each study is how much of the apparent signal the instrument or the selection procedure could produce. We report four survey results together, with separate controls because each measures a different physical quantity.

## Methods

For the December Galactic bulge conjunctions of 1997–2026, we combined 29,011 SOHO LASCO C3 exposures into 687 daily maps, froze the search before 18 unseen seasons and required detections on at least three days. Across five solar storms we compared particle signatures in TESS, Euclid, Webb and Hubble with GOES proton fluxes, using exploratory revisions to the reference intervals. We fitted beam-convolved exponential profiles to SPHEREx DR1 aromatic dust emission (3.3 µm PAH) and LoTSS DR3 radio maps (144 MHz), then separately tested Galactic remnants with native SPHEREx Level 2 spectra and shuffled radio overlays.

## Results

All five LASCO validation gates passed, including blind recovery of V5558 Sgr and V8056 Sgr. V6345 Sgr also passed blindly, while V5582 Sgr required photometry at its known position. The two December light curves precede the [catalogued epochs](https://doi.org/10.1088/0067-0049/219/2/26) by roughly 10–11 weeks.

| Study | Measurement | Control or limitation |
|---|---|---|
| LASCO | 132 persistent sources, zero uncatalogued novae | Zero reversed-drift detections. Recovered 2,303/2,317 injections with third-brightest day V₃ ≤ 7.5. |
| Space Geiger | In two shared storms, GOES energies giving minimum scatter were 44.8–45.5 MeV for Euclid VIS and 59.1–88.4 MeV for TESS | Two Hubble STIS dark ratios exceeded 1.3. All five early Webb NIRSpec groups in November 2025 carried warnings. |
| Galaxies | Median radio/PAH scale ratio 1.350 in 169 galaxies and 1.300 in the restricted 74 | Across 336 simulations the median recovered/input ratio was 0.993. Compact disks showed shape bias. |
| Galactic remnants | One blinded reader found clear projected warm H₂ S(9) and S(11) alignment with radio rims in 6/15 preselected fields versus 0/15 matched controls | Symmetric line-free tests gave 0/354 controls and 0/227 remnants. Real lines passed in 2/352 off-source fields. |

## Discussion

The detector comparisons cannot determine shielding, and projected radio profiles alone cannot establish a vertical halo scale. The six alignments merit follow-up (descriptive paired sign test, p = 0.03125), but automated literature screening could not retrieve eight historical articles behind possible paywalls, leaving priority unresolved. Radial velocities and excitation-sensitive line ratios across the rims and adjacent clouds are needed to distinguish shock heating from unrelated gas along the line of sight.
