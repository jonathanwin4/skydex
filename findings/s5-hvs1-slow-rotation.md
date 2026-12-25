---
id: s5-hvs1-slow-rotation
name: "S5-HVS1: the star thrown out by our galaxy's central black hole seems to turn slowly (Gaia DR4 6513109241989477504)"
short_description: "AAT spectra suggest a known star thrown out by our galaxy's black hole turns slowly; Gaia and TESS see a 1.36-day cycle"
claim: "Public AAT spectra give the known hypervelocity star S5-HVS1 a V sin i (the part of its spin we see) of 38 ± 6 km/s, at most about 60. This fits the 30 to 40 km/s predicted for stars torn from a close pair, but about 1 in 10 ordinary stars of its mass would show as little. Gaia DR4 lists a 1.3598-day light cycle; independent TESS data recover it at about half the size, though a held-back part narrowly missed one of two noise checks. Its cause is open."
claim_type: characterization
kind: hypervelocity-star
uat:
  - Hypervelocity stars
  - Stellar rotation
  - A stars
  - Galactic center
moving: false
discoverer: "Josh Ludan (@JMRLudan), with AI agents (Claude)"
discovered_date: "2026-12-23"
viewer: figure
images:
  cutout: null
  fov_arcsec: 60
  survey: auto
  figure: "findings/assets/s5-hvs1-slow-rotation/spin.webp"
  figure_caption: "Top left: the three calcium lines of S5-HVS1 in AAT spectra, averaged, with model stars turning at 0, 38 and 120 km/s (V sin i). Top right: one of these lines in AC Gru, a control star in the same exposures (rough fit, 15 km/s). Bottom: the light of S5-HVS1 over the 1.3598-day cycle; Gaia is corrected for scan angle. Bars: 1 sigma."
coords:
  ra_deg: 343.715377
  dec_deg: -51.195607
  epoch_mjd: 57936.875
identifiers:
  - "Gaia DR4 6513109241989477504"
  - "Gaia DR3 6513109241989477504"
  - "TIC 161355564"
  - "HE 2251-5127"
  - "S5-HVS1"
summary_rows:
  - label: V sin i
    value: "38 ± 6 km/s (AAT)"
    dim: "The part of the spin we see; at most about 60 km/s"
  - label: Prediction
    value: "30 to 40 km/s"
    dim: "Average for stars of 3 solar masses torn out of a pair, arXiv:0711.1164"
  - label: Ordinary stars of this mass
    value: "about 9% below 40 km/s"
    dim: "Our calculation from arXiv:1201.2052"
  - label: Light cycle
    value: "1.3598 days"
    dim: "0.4% in Gaia, 0.2% in TESS; the period is listed in Gaia DR4's own tables"
  - label: One turn per cycle?
    value: "possible, not proven"
    dim: "Needs a view about 31 degrees from pole-on"
reproduce:
  command: "python3 findings/code/s5-hvs1-slow-rotation/verify.py"
  files:
    - path: findings/code/s5-hvs1-slow-rotation/README.md
      label: "What each file is"
    - path: findings/code/s5-hvs1-slow-rotation/verify.py
      label: "Recomputes the quoted numbers in a few seconds (standard library)"
    - path: findings/code/s5-hvs1-slow-rotation/spectrum.csv
      label: "The spectrum around the three calcium lines, with model stars at 14 speeds"
    - path: findings/code/s5-hvs1-slow-rotation/fit_vsini.py
      label: "The main fit, from the spectrum and public PHOENIX models"
    - path: findings/code/s5-hvs1-slow-rotation/fit_results.csv
      label: "V sin i from every variant of the fit, and two control stars"
    - path: findings/code/s5-hvs1-slow-rotation/recovery_test.csv
      label: "Planted speeds and what came back"
    - path: findings/code/s5-hvs1-slow-rotation/arc_line_widths.csv
      label: "Blur of the instrument, from 22 lamp lines"
    - path: findings/code/s5-hvs1-slow-rotation/gaia_points.csv
      label: "Gaia DR4 light"
    - path: findings/code/s5-hvs1-slow-rotation/tess_points.csv
      label: "TESS light, one-hour averages, seven sectors"
    - path: findings/code/s5-hvs1-slow-rotation/tess_sectors.csv
      label: "Size of the cycle in each TESS sector"
    - path: findings/code/s5-hvs1-slow-rotation/line_points.csv
      label: "Figure: measured line of the control star"
    - path: findings/code/s5-hvs1-slow-rotation/line_curves.csv
      label: "Figure: model curves for the control star"
    - path: findings/code/s5-hvs1-slow-rotation/make_figure.py
      label: "Draws the figure from these tables"
    - path: findings/code/s5-hvs1-slow-rotation/results.json
      label: "The quoted numbers, and what is not recomputed here"
    - path: findings/code/s5-hvs1-slow-rotation/searches.json
      label: "Log of the catalogue and literature searches"
  data_inputs: "AAT archive at AAO Data Central, 2dF/AAOmega frames of 1 August 2018 (1700D grating); Gaia DR4 epoch photometry (ESA Gaia archive); TESS full-frame images, sectors 1, 28, 68, 95, 102, 103 and 104 (MAST TESScut); PHOENIX model spectra (Goettingen Spectral Library)"
credit:
  observed_by: "Southern Stellar Stream Spectroscopic Survey (S5) at the Anglo-Australian Telescope; ESA Gaia; NASA TESS"
  measured_by: "Gaia DPAC (fluxes, variability flag, frequency); Josh Ludan with AI agents (line width, TESS light, tests)"
  found_by: "Star, its speed and origin: Koposov et al. 2020. Frequency: Gaia DR4. Line width and TESS recovery: Josh Ludan, with AI agents (Claude)"
data:
  survey: "AAT 2dF/AAOmega; Gaia; TESS"
  release: "AAT archive, programme A/2018B/09; Gaia DR4; TESS sectors 1 to 104"
  usage_rules: "Public data. Based in part on data acquired by the Anglo-Australian Telescope (AAT), under program A/2018B/09. Cite also ESA/Gaia/DPAC, NASA/MIT/TESS, the S5 discovery paper (arXiv:1907.11725) and the PHOENIX library (arXiv:1303.5632)"
known_check:
  date: "2026-12-23"
  sources: ["NASA ADS", "arXiv", "Zenodo", "Skydex", "SIMBAD", "Gaia DR4", "S5 DR1"]
  result: "The star, its speed and its origin were known (arXiv:1907.11725), and so was the 1.3598-day frequency: Gaia DR4 flags the star VARIABLE and lists 0.7354024 per day in vari_classifier_feature. We found no earlier measurement of its spin. ADS full text finds 73 papers that name it; the 13 that also use rotation terms were read at those places and none gives a spin for it (the table in arXiv:2101.10878 leaves its V sin i blank), nor do the discovery paper, the S5 DR1 table or Gaia DR4 (vbroad not valid). A December 2026 paper on Gaia DR4 spectra of hypervelocity stars (arXiv:2612.25759) does not either. Skydex names the star only as a known fast star or a control. An arXiv search by name finds 10 papers, none on its spin. Not reached: OpenAlex (rate limit). Not checked: the other 60 papers in full, theses and observing logs. Full log: findings/code/s5-hvs1-slow-rotation/searches.json."
reported_to: "not yet"
---

## Plain-language summary

S5-HVS1 is a known star that our galaxy's central black hole threw out about five million years ago (Koposov et al. 2020, arXiv:1907.11725). Public spectra from 2018 suggest that it turns slowly, as predicted for a star torn from a close partner.

## Introduction

When the black hole tears a close pair apart, it keeps one star and hurls the other away. Stars in such pairs tend to turn slowly, so Hansen (2007, arXiv:0711.1164) predicted about 30 to 40 km/s for ejected A stars; single ones often exceed 100 km/s. We found no earlier measurement of this star's spin.

## Methods

Spin widens a star's spectral lines. We compared three infrared calcium lines in Anglo-Australian Telescope (AAT) spectra of 1 August 2018 (3 × 40 minutes) with model stars turning at different speeds. The instrument's own blur, about 11 km/s, was measured on lamp and sky lines and built into the models. As controls we planted known speeds in the star's data and measured two others from the same exposures. We also fitted its Gaia and TESS light.

## Results

**AAT:** V sin i is 38 ± 6 km/s and at most about 60 (3-sigma limits of 53 to 67, depending on the method). This is only the part of the spin we see: if we look near its pole, the star turns faster. Planted speeds came back, and the control stars gave about 15 and 25 km/s. The radial velocity, 1016 km/s, matches the published 1017.0 ± 2.7.

**Gaia** shows a 1.3598-day light cycle, which Gaia DR4's own tables list. Independent **TESS** observations recover it with consistent timing and about half the size. The TESS observations held back for a test showed a weak signal at the predicted time and narrowly missed one of two required noise checks.

| Quantity | Value |
|---|---|
| V sin i, three lines together | 38 ± 6 km/s |
| Each line (8527, 8571, 8692 Å) | 39, 40, 33 km/s |
| Each exposure | 34, 42, 32 km/s |
| Without model stars, hydrogen lines fitted alongside | 38 km/s, at most 56 |
| Planted: 0, 40, 72, 120, 200 km/s | came back as 4, 39, 68, 116, 190 |
| Planted: 60 km/s, came back as low as measured | 1 of 60 trials |
| Light cycle, Gaia | 0.38 ± 0.05% either side of average |
| Light cycle, TESS | 0.21 ± 0.04% |

## Discussion

The spin agrees with the prediction, but this is weak evidence: one star on one night, and by our calculation from Zorec & Royer (2012, arXiv:1201.2052) about 9% of ordinary stars of this mass show less than 40 km/s, and 15% less than 60. A stars can also be slow because they are chemically peculiar (Am, Ap) or slowed by tides. Hansen's value is an average for 3 solar masses (this star has 2.35); near this star's ejection speed (1,800 km/s) his Figure 2 gives about 33 km/s.

Spin and light cycle fit together, but the spectrum does not prove that one cycle is one turn. That needs a view about 31 degrees from pole-on (15% by chance). One turn in 2.72 days with two bumps fits as well, and slow pulsation is not excluded.

The calcium lines are stronger than in the models, so we extrapolated. If they are naturally wider, the true speed is lower: the upper limit is the firmest number. All rests on the narrow calcium cores. Gas pressure broadens the hydrogen lines beside them so much that they barely feel the spin: fits led by them ran to 300 km/s, the edge of our search, or allowed any speed, depending on the star's gravity. Backgrounds too stiff to follow them gave 50 to 270 km/s and matched clearly worse.

Sharper spectra through 2.72 days on an 8-metre telescope could decide: spots would change the lines in step with the light.
