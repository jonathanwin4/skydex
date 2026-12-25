---
id: quintuplet-emission-line-star-faded
name: "VIRAC2 13521881016575, a hydrogen emission-line star near the Quintuplet cluster, 3.4 times fainter at 2.1 µm than in 2024"
short_description: "JWST and Roman independently detected the fading of a hydrogen emission-line star near the Milky Way's centre."
claim: "JWST and Roman independently detected the fading of VIRAC2 13521881016575, a known hydrogen emission-line star 35 arcseconds from the Quintuplet cluster. JWST found it 1.33 ± 0.03 mag (3.4 times) fainter at 2.1 µm in September 2026 than in August 2024, in the same filter; Roman, which has no image of the bright state, found it about 0.5 mag below its level before 2019 in J, H and Ks, and at Ks fainter than in any VISTA image from 2010 to 2019. That loss is equal in the three colours, unlike ordinary dust; the star's type (no spectrum), the cause and the colour of the larger drop since 2024 are open."
claim_type: measurement
kind: fading emission-line star near the Galactic Centre
uat:
  - Galactic center
  - Emission line stars
  - Massive stars
  - Variable stars
moving: false
discoverer: "Josh Ludan (@JMRLudan), with AI agents (Claude)"
discovered_date: "2026-12-24"
viewer: data-plot
images:
  cutout: null
  fov_arcsec: 30
  survey: auto
  figure: "findings/assets/quintuplet-emission-line-star-faded/figure.webp"
  figure_caption: "Top: brightness at 2.1 µm; higher is brighter. On blurred VISTA nights light from neighbouring stars mixes in. Below: the same patch of sky, north up, east left; the circle marks the star."
coords:
  ra_deg: 266.55405
  dec_deg: -28.82024
  epoch_mjd: null
identifiers:
  - "VIRAC2 13521881016575"
  - "[DWC2011] 5"
  - "UGPS J174612.97-284912.8"
summary_rows:
  - label: VISTA
    value: "Ks 12.5 to 12.85 from 2010 to 2019"
    dim: "239 points. On sharp nights a slow rise from 12.80 (2014) to 12.61 (2018)"
  - label: JWST, 2.1 µm
    value: "12.03 in August 2024; 13.40 and 13.37 on 19 and 20 September 2026"
    dim: "Same filter: 1.33 ± 0.03 mag fainter. 167 and 138 neighbours of Ks 11.9 to 13.4: 0.00 mag"
  - label: Roman, 2.1 µm
    value: "13.38 and 13.39 ± 0.11 on 30 September and 8 October 2026"
    dim: "0.55 mag below the ESO survey GALACTICNUCLEUS"
  - label: Colours
    value: "0.49 mag lost in J, 0.44 in H, 0.55 in Ks (each ± 0.1)"
    dim: "October 2026 against years before 2019. Ordinary dust: 1.9, 1.0, 0.55"
  - label: Before
    value: "Hydrogen line Paschen-alpha seen by Hubble in 2008"
    dim: "No spectral type published that we found. 70% likely a member of the cluster"
viewer_data:
  export_pill: "VIRAC2 13521881016575: 3.4 times fainter at 2.1 µm in 2026 than in 2024"
  plot:
    mode: timeseries
    title: "Brightness at 2.1 µm"
    x_label: "Year"
    y_label: "Magnitude (Ks scale)"
    x_min: 2009
    x_max: 2028
    y_min: 11.7
    y_max: 13.8
    invert_y: true
    legend_pos: bottom-left
    series:
      - label: "VISTA (yearly medians, sharp nights)"
        color: "#257de0"
        style: points
        points: [[2010.62, 12.79, 0.03], [2011.66, 12.79, 0.03], [2012.45, 12.76, 0.03], [2013.47, 12.80, 0.03], [2014.55, 12.80, 0.03], [2015.54, 12.75, 0.03], [2016.55, 12.69, 0.03], [2017.49, 12.65, 0.03], [2018.62, 12.61, 0.03], [2019.18, 12.62, 0.03]]
      - label: "JWST"
        color: "#00b894"
        style: points
        points: [[2024.617, 12.03, 0.07], [2026.716, 13.40, 0.07], [2026.720, 13.37, 0.07]]
      - label: "Roman"
        color: "#f47230"
        style: points
        points: [[2026.745, 13.38, 0.11], [2026.767, 13.39, 0.11]]
reproduce:
  command: "python3 findings/code/quintuplet-emission-line-star-faded/verify.py"
  files:
    - path: findings/code/quintuplet-emission-line-star-faded/verify.py
      label: "Recomputes the quoted numbers from the tables here (standard library, seconds)"
    - path: findings/code/quintuplet-emission-line-star-faded/jwst_exposures.csv
      label: "The star and 16 neighbours in 21 single JWST exposures"
    - path: findings/code/quintuplet-emission-line-star-faded/jwst_vista_stars.csv
      label: "VISTA stars within 1 arcminute, JWST 2024 and 2026"
    - path: findings/code/quintuplet-emission-line-star-faded/jwst_raw_reads.csv
      label: "Raw detector reads of the star, for the saturation check"
    - path: findings/code/quintuplet-emission-line-star-faded/jwst_colours.csv
      label: "Neighbours at 2.1, 3.2 and 4.8 µm with their colours"
    - path: findings/code/quintuplet-emission-line-star-faded/roman_stars.csv
      label: "The star and its neighbours in seven Roman images, with J, H and Ks from GALACTICNUCLEUS"
    - path: findings/code/quintuplet-emission-line-star-faded/vista_points.csv
      label: "VISTA brightness of the star, with the sharpness of each image"
    - path: findings/code/quintuplet-emission-line-star-faded/searches.json
      label: "Log of the catalogue and literature searches"
    - path: findings/code/quintuplet-emission-line-star-faded/README.md
      label: "Data, method, limits and acknowledgements in more detail"
  data_inputs: "JWST programmes 2045 and 10678 (NIRCam); Roman programme 1054, level 3 images; VIRAC2 light curve (ESO archive); GALACTICNUCLEUS (J/A+A/653/A133); Hubble Paschen-alpha survey (J/MNRAS/417/114); Hubble motions near the Quintuplet (J/ApJ/939/68)"
credit:
  observed_by: "NASA/ESA/CSA JWST; NASA Nancy Grace Roman Space Telescope; ESO VISTA (VVV and VVVX surveys) and Very Large Telescope; NASA/ESA Hubble"
  measured_by: "Josh Ludan, with AI agents (Claude), from public data"
  found_by: "Star and its hydrogen line: Hubble Paschen-alpha survey (J/MNRAS/417/114). Fading: Josh Ludan, with AI agents (Claude)"
data:
  survey: "JWST; Roman; VVV and VVVX; GALACTICNUCLEUS; Hubble"
  release: "JWST and Roman public data in MAST, December 2026; VIRAC2"
  usage_rules: "Public data. Credit NASA/ESA/CSA JWST, NASA Roman (commissioning programme CAR-910 Early GBTDS observations, PID 1054), ESO and MAST; full wording in the README"
known_check:
  date: "2026-12-23"
  sources: ["SIMBAD", "VSX", "VizieR", "arXiv", "Zenodo", "MAST", "Skydex"]
  result: "Known star: [DWC2011] 5, a hydrogen emission-line source of the Hubble Paschen-alpha survey, listed again in 2012 and 2018, each time without a spectral type. We found no report of variability or fading. It is not in VSX, VIVACE, the lists of Galactic Centre variables and Miras, or two VISTA searches for variables around the Quintuplet cluster. NASA ADS full text (23 December 2026): no earlier report of this result under any of its names. Not covered: the Roman commissioning star catalogue (arXiv:2612.19240) and the second release of GALACTICNUCLEUS (arXiv:2510.11966). The team of JWST programme 10678 reports 37 strongly variable stars near the Galactic Centre without naming them (arXiv:2611.24110); this star could be one of them. Full log: findings/code/quintuplet-emission-line-star-faded/searches.json."
reported_to: "not yet"
---

## Plain-language summary

A Hubble survey published in 2011 picked out this star near the centre of the Milky Way because it glows in the light of hydrogen, as hot stars with gas around them do. In August 2024 it outshone every VISTA image of it from 2010 to 2019. Two years later it was 3.4 times fainter, below all of them.

## Introduction

The star is number 5 in the list of Dong et al. (2011, MNRAS 417, 114); Tanaka et al. (2018, MNRAS 480, 1507) saw its hydrogen excess again. We found no spectral type. It lies 35 arcseconds from the Quintuplet, a cluster of massive young stars, and by its motion is a member with 70% probability (Hosek et al. 2022, ApJ 939, 68).

## Methods

We measured the star and its neighbours in JWST images taken through the same narrow filter, set on VISTA's scale. Roman's images were compared with GALACTICNUCLEUS (Nogueras-Lara et al. 2021, A&A 653, A133), an ESO survey made years earlier. Between the JWST images some 150 VISTA stars of Ks 11.9 to 13.4, our star's range, changed by 0.00 mag in the median (scatter 0.04).

## Results

**JWST and Roman each show the fading.** JWST compares its own images. Roman, without an image of the bright state, finds the star half a magnitude below the ESO survey and VISTA's faintest point.

| Date | Telescope | Wavelength | Brightness (mag) |
|---|---|---|---|
| 2010-2019 | VISTA | 2.1 µm | 12.5 to 12.85 |
| 13 August 2024 | JWST | 2.1 µm | 12.03 ± 0.07 |
| 19 and 20 September 2026 | JWST | 2.1 µm | 13.40, 13.37 ± 0.07 |
| 30 September and 8 October 2026 | Roman | 2.1 µm | 13.38, 13.39 ± 0.11 |
| 12 October 2026 | Roman | 1.6 µm | 15.03 ± 0.10 (before: 14.60) |
| 12 October 2026 | Roman | 1.3 µm | 18.11 ± 0.10 (before: 17.62) |

**The bright state is real.** The twelve exposures of 2024 agree within 0.01 mag, and the drop shows even in light collected before any pixel saturated. At 3.2 µm, recorded simultaneously on another detector, the star was bright too. The star's hydrogen lines lie outside both filters, so a change in them cannot explain the drop.

**Ordinary dust does not fit.** Compared with the ESO survey the star lost 0.4 to 0.55 mag at all three wavelengths. Dust dimming 2.1 µm by 0.55 mag would take 1.0 mag at 1.6 µm and 1.9 at 1.3 µm (Nogueras-Lara et al. 2020, A&A 641, A141). The colour of the larger drop since 2024 is unknown.

## Discussion

**What dimmed it?** Perhaps the star itself changed: gas in a wind or disc around a hot star adds light that can come and go. Fresh dust, which some Wolf-Rayet stars with a companion make in bursts, could have glowed in 2024 and, if its grains are large, now dim all colours alike; extra light at 3.2 µm in 2024 and 4.8 µm in 2026 hints at a glow. An eclipse by a companion could be colourless, but must have lasted a month or more and leaves the bright state unexplained. The data do not decide.

**Probably no luminous blue variable.** The nearby Pistol Star and qF362 are such stars, known for large swings. Ours is about 100 times fainter at 2.1 µm than the Pistol Star.

**Limits.** The bright state rests on one date; we found no image between August 2024 and September 2026. Roman's images date from commissioning; its 2.1 µm image of 19 October (13.1 mag) has damaged pixels on the star and is left out; at 1.8 µm the star was no brighter a day later.

A 2 µm spectrum would show the type: broad helium or carbon lines mean a Wolf-Rayet star, narrow hydrogen lines point to a gas disc.
