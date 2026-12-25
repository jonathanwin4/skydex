---
id: two-galactic-centre-stars-dimmed-and-returning
name: "Two stars near the Milky Way's centre that lost about 85% of their 2.1 µm light and partly recovered in 2026 (VIRAC2 13513688002714 and VIRAC2 13521881026985)"
batch_count: 2
short_description: "JWST and Roman independently detected the dimming of two stars near the Milky Way's centre; both partly recovered."
claim: "JWST and Roman independently detected the dimming of two stars near the Galactic Centre, VIRAC2 13513688002714 and VIRAC2 13521881026985: against an ESO survey made before 2019, both were about 2.1 mag fainter at 2.1 µm in JWST's images of 20 September 2026 (85 and 86% of the light gone) and still 0.9 and 1.2 mag fainter in Roman's of 8 October. The colours fit dust in front of the second star and point to it, less clearly, for the first; when the dimmings began and what kind of stars these are is unknown."
claim_type: measurement
kind: dimming stars near the Galactic Centre
uat:
  - Galactic center
  - Circumstellar dust
  - Variable stars
  - Red giant stars
moving: false
discoverer: "Josh Ludan (@JMRLudan), with AI agents (Claude)"
discovered_date: "2026-12-23"
viewer: figure
images:
  cutout: null
  fov_arcsec: 30
  survey: auto
  figure: "findings/assets/two-galactic-centre-stars-dimmed-and-returning/figure.webp"
  figure_caption: "Brightness of both stars at 2.1 µm on the same time axis, which is cut between 2025 and September 2026. Higher is brighter. Dashed: each star alone before 2019, from ESO's Very Large Telescope. VISTA's points include the close neighbour, 0.44 or 0.37 arcseconds away. Percentages compare with the dashed level."
coords:
  ra_deg: 266.47359
  dec_deg: -28.76572
  epoch_mjd: null
identifiers:
  - "VIRAC2 13513688002714"
  - "VIRAC2 13521881026985"
summary_rows:
  - label: Star 1
    value: "VIRAC2 13513688002714, RA 266.47359, Dec -28.76572"
    dim: "Ks 14.6 before; 16.7 on 20 September, 15.6 on 8 October, 15.3 on 19 October 2026"
  - label: Star 2
    value: "VIRAC2 13521881026985, RA 266.57235, Dec -28.83002"
    dim: "Ks 13.5 before; 15.7 on 20 September, 15.1 on 30 September, 14.7 on 8 and 19 October 2026"
  - label: Light left
    value: "15 and 14% (JWST), then 42 and 34% (Roman, 8 October)"
    dim: "At 2.1 µm, compared with an ESO survey made before 2019; errors about a tenth of each value"
  - label: Colour in October
    value: "Lost at 1.6 µm: 1.1 ± 0.2 and 2.2 ± 0.2 mag"
    dim: "Dust near the Galactic Centre should give 1.5 and 2.2 (± 0.2): star 2 fits, star 1 lost less"
reproduce:
  command: "python3 findings/code/two-galactic-centre-stars-dimmed-and-returning/verify.py"
  files:
    - path: findings/code/two-galactic-centre-stars-dimmed-and-returning/verify.py
      label: "Recomputes the quoted numbers from the tables here (standard library, seconds)"
    - path: findings/code/two-galactic-centre-stars-dimmed-and-returning/light_curves.csv
      label: "Both stars, telescope by telescope, on one scale"
    - path: findings/code/two-galactic-centre-stars-dimmed-and-returning/vista_points.csv
      label: "VISTA brightness of both stars, with the sharpness of each image"
    - path: findings/code/two-galactic-centre-stars-dimmed-and-returning/star1_neighbours.csv
      label: "Star 1, its close neighbour and 1,807 stars around them: VLT, JWST and Roman"
    - path: findings/code/two-galactic-centre-stars-dimmed-and-returning/star1_roman_exposures.csv
      label: "Star 1: Roman's nine single exposures, with neighbours"
    - path: findings/code/two-galactic-centre-stars-dimmed-and-returning/star1_jwst_exposures.csv
      label: "Star 1: JWST's six single exposures in each filter, with neighbours"
    - path: findings/code/two-galactic-centre-stars-dimmed-and-returning/star2_measurements.csv
      label: "Star 2 and 40 neighbours, image by image, JWST and Roman"
    - path: findings/code/two-galactic-centre-stars-dimmed-and-returning/star2_colour_stars.csv
      label: "Star 2: colours of 745 neighbours, GALACTICNUCLEUS and JWST"
    - path: findings/code/two-galactic-centre-stars-dimmed-and-returning/star2_motion.csv
      label: "Star 2: motions from JWST 2024 to 2026 against Hubble's"
    - path: findings/code/two-galactic-centre-stars-dimmed-and-returning/searches.json
      label: "Log of the catalogue and literature searches"
    - path: findings/code/two-galactic-centre-stars-dimmed-and-returning/README.md
      label: "Data, method, differences between the two measurements, limits and acknowledgements"
  data_inputs: "JWST programmes 2045 and 10678 (NIRCam); Roman programme 1054, level 3 images and level 4 catalogues; VIRAC2 light curves (ESO archive); GALACTICNUCLEUS (J/A+A/653/A133); Hubble motions near the Quintuplet (J/ApJ/939/68)"
credit:
  observed_by: "NASA/ESA/CSA JWST; NASA Nancy Grace Roman Space Telescope; ESO VISTA (VVV and VVVX surveys); ESO Very Large Telescope; NASA/ESA Hubble"
  measured_by: "Josh Ludan, with AI agents (Claude), from public data"
  found_by: "Stars: VVV survey, VIRAC2. Dimmings: Josh Ludan, with AI agents (Claude)"
data:
  survey: "JWST; Roman; VVV and VVVX; GALACTICNUCLEUS; Hubble"
  release: "JWST and Roman public data in MAST, December 2026; VIRAC2"
  usage_rules: "Public data. Credit NASA/ESA/CSA JWST, NASA Roman (commissioning programme CAR-910 Early GBTDS observations, PID 1054), ESO and MAST; full wording in the README"
known_check:
  date: "2026-12-23"
  sources: ["SIMBAD", "VSX", "VizieR", "NASA ADS", "arXiv", "Zenodo", "MAST", "Skydex"]
  result: "Known stars without a known variability: both are in VIRAC2 and GALACTICNUCLEUS, star 2 also in a Hubble catalogue of motions, which gives it no chance of belonging to the Quintuplet cluster. We found no report of either dimming. Neither star is in SIMBAD, VSX, VIVACE, SPICY, or the lists of Galactic Centre variables, Miras and strongly variable VISTA stars that we could open, nor is star 2 among 33 variables near the Quintuplet cluster (arXiv:1607.01795). Two listed variables close by are different stars: NV139 (arXiv:1811.01897), a 'dipper' 4.0 arcseconds from star 1, and VIVACE 433634, 1.5 arcseconds from star 2. The team of JWST programme 10678 reports 37 strongly variable stars near the Galactic Centre without naming them (arXiv:2611.24110); ours could be among them. NASA ADS full text (23 December 2026): no earlier report of this result under any of their names. Also not covered: several older lists that are not in VizieR, and the star catalogue made from the Roman commissioning images (arXiv:2612.19240). Full log: findings/code/two-galactic-centre-stars-dimmed-and-returning/searches.json."
reported_to: "not yet"
---

## Plain-language summary

Two stars near the Milky Way's centre were already in catalogues from VISTA and ESO's Very Large Telescope, neither noted as variable. In September 2026 JWST saw only about 15% of their former near-infrared light; by October Roman saw part of it back. The colours point, more surely for one star, to dust in front of them, probably clearing.

## Introduction

VISTA data revealed 21 "dipping giants" that fade by magnitudes behind dust, most near the Galactic Centre (Lucas et al. 2024, MNRAS 528, 1789), and six brighter stars with shallower dips (Skydex vvv-virac2-six-gc-great-dimmers-and-wc9d). The team behind the 2026 JWST images reports 37 unnamed variables (Schödel et al., arXiv:2611.24110), perhaps including ours.

## Methods

Star 1 is VIRAC2 13513688002714; star 2, 6.5 arcminutes away, is VIRAC2 13521881026985. We put public images from JWST and Roman's commissioning on the scale of GALACTICNUCLEUS (Nogueras-Lara et al. 2021), an ESO survey sharp enough to separate each star from a neighbour 0.44 or 0.37 arcseconds away; both neighbours stayed within 0.15 mag. Star 2 moved as Hubble had measured, so it is the same star.

## Results

| Brightness at 2.1 µm (mag, ± 0.1) | Star 1 | Star 2 |
|---|---|---|
| Before 2019, ESO's Very Large Telescope | 14.6 | 13.5 |
| August 2024, JWST | not observed | 13.5 |
| 20 September 2026, JWST | 16.7 | 15.7 |
| 30 September, Roman | between detectors | 15.1 |
| 8 October, Roman | 15.6 | 14.7 |
| 19 October, Roman | 15.3 | 14.7 |

**What is alike.** In September both were about 2.1 mag below normal; within 17 days star 1 had gained 1.1 mag and star 2 0.9 (± 0.1; less certain for star 2, as its few comparison stars are bluer). The different filters explain at most 0.2. Both had grown redder between 2.1 and 4.8 µm, by 1.35 and 1.5 mag (± 0.2) judging by stars of their former colour, as no earlier image shows them at 4.8 µm; dust should give 1.0 to 1.2, or more if it is warm and glows.

**What differs.** Star 2's return also shows in Roman's images alone: 0.40 ± 0.04 mag from 30 September to 8 October, in one filter, then no change. Star 1 rose there by only 0.1 to 0.3 mag after 8 October, less certain because its neighbour seemed to fade by 0.1 mag. At 1.6 µm star 2 had lost 2.2 mag on 12 October, as dust near the Galactic Centre predicts (Nogueras-Lara et al. 2020); star 1 had lost 1.1, less than the 1.5 expected (all ± 0.2).

## Discussion

**What passed in front?** Dust thrown out by the stars, or dusty discs around companions. Bare companions would change the colours far less; in star 1 a change of the star itself is not excluded. Clearing is inferred from the brightening, not from the colours.

**What kind of stars?** At the Galactic Centre's distance both fit ordinary red giants, 3 and 2 mag too faint for Miras (strongly pulsating giants). Without spectra, hot or young stars remain possible.

**Limits.** Star 1's normal level comes from one survey, supported by VISTA within about 0.3 mag; part of the 0.7 mag still missing on 19 October (a single exposure) could be ordinary variation. JWST saw it on one date only. VISTA, blending each star with its neighbour, shows no deep dip until 2018 or 2019 (perhaps a shallow one of star 1 in May 2018). Start (star 2: after August 2024), full depth and length of both dimmings are unknown.

New 2.1 µm images would show whether both return to normal; carbon monoxide bands in their spectra would mark giants.
