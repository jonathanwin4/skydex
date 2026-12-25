---
id: gaia-dr3-6392332562602474368-infrared-outburst
name: "Gaia DR3 6392332562602474368"
short_description: "Sun-like star whose warm dust flared up for about a year while the star did not brighten"
claim: "The G-type star Gaia DR3 6392332562602474368 is a candidate extreme debris disk. NEOWISE shows an infrared outburst from late 2019 to late 2020 with a peak of 0.19 mag at 3.4 μm and 0.23 mag at 4.6 μm above its usual level, with no optical brightening in TESS."
claim_type: candidate
kind: infrared-excess candidate
uat:
  - Debris disks
  - Circumstellar dust
  - Infrared excess
moving: false
discoverer: "SputnikKaputtnik (@SputnikKaputtnik)"
discovered_date: "2026-12-23"
viewer: data-plot
coords:
  ra_deg: 343.367650
  dec_deg: -65.985410
  epoch_mjd: 57388.0
identifiers:
  - "Gaia DR3 6392332562602474368"
  - "AllWISE J225328.24-655907.4"
  - "2MASS J22532826-6559075"
  - "TIC 277773490"
summary_rows:
  - label: Star
    value: "G 13.70, 509 pc, 5440 K"
    dim: "Gaia"
  - label: Outburst peak, October 2020
    value: "0.19 mag (W1), 0.23 mag (W2)"
    dim: "scatter of control stars 0.004 and 0.008 mag"
  - label: Excess in 2010
    value: "0.34 mag (W2), 1.32 mag (W3)"
    dim: "AllWISE"
  - label: Mean SPHEREx excess, 3.8–5 μm
    value: "71 %"
    dim: "2025/26, highest of 14 control stars 7 %"
  - label: Fractional luminosity
    value: "about 0.02–0.03"
    dim: "two blackbodies, data from different years"
viewer_data:
  plot:
    mode: timeseries
    title: "NEOWISE brightness, 2014-2024"
    x_label: "Year"
    y_label: "Magnitude relative to the mean"
    invert_y: true
    y_ref: 0
    series:
      - label: "W2 (4.6 μm)"
        points: [[2014.33, -0.042, 0.008], [2014.83, 0.048, 0.006], [2015.33, 0.040, 0.005], [2015.82, -0.034, 0.006], [2016.33, 0.039, 0.005], [2016.80, 0.020, 0.006], [2017.33, -0.017, 0.007], [2017.79, -0.015, 0.005], [2018.35, 0.032, 0.005], [2019.33, 0.080, 0.007], [2019.78, -0.117, 0.006], [2020.33, -0.155, 0.010], [2020.78, -0.185, 0.010], [2021.34, -0.018, 0.008], [2022.33, 0.086, 0.006], [2022.78, 0.050, 0.008], [2023.33, 0.048, 0.008], [2023.78, 0.046, 0.017], [2024.32, 0.094, 0.007]]
      - label: "W1 (3.4 μm)"
        points: [[2014.33, -0.011, 0.004], [2014.83, 0.026, 0.003], [2015.33, 0.029, 0.004], [2015.82, 0.010, 0.006], [2016.33, 0.022, 0.005], [2016.80, 0.019, 0.004], [2017.33, -0.009, 0.005], [2017.79, -0.006, 0.004], [2018.35, 0.025, 0.003], [2019.33, 0.055, 0.004], [2019.78, -0.086, 0.007], [2020.33, -0.126, 0.005], [2020.78, -0.162, 0.005], [2021.34, -0.011, 0.006], [2022.33, 0.046, 0.003], [2022.78, 0.036, 0.008], [2023.33, 0.038, 0.005], [2023.78, 0.040, 0.005], [2024.32, 0.064, 0.004]]
      - label: "Faintest of 25 control stars (W2)"
        points: [[2014.33, 0.017], [2014.83, 0.019], [2015.33, 0.018], [2015.82, 0.015], [2016.33, 0.010], [2016.80, 0.010], [2017.33, 0.014], [2017.79, 0.017], [2018.35, 0.013], [2018.80, 0.005], [2019.33, 0.015], [2019.78, 0.025], [2020.33, 0.018], [2020.78, 0.043], [2021.34, 0.015], [2021.79, 0.012], [2022.33, 0.021], [2022.78, 0.011], [2023.33, 0.018], [2023.78, 0.017], [2024.32, 0.013]]
      - label: "Brightest of 25 control stars (W2)"
        points: [[2014.33, -0.014], [2014.83, -0.018], [2015.33, -0.017], [2015.82, -0.019], [2016.33, -0.014], [2016.80, -0.010], [2017.33, -0.015], [2017.79, -0.019], [2018.35, -0.013], [2018.80, -0.004], [2019.33, -0.013], [2019.78, -0.021], [2020.33, -0.023], [2020.78, -0.017], [2021.34, -0.010], [2021.79, -0.010], [2022.33, -0.016], [2022.78, -0.015], [2023.33, -0.015], [2023.78, -0.020], [2024.32, -0.017]]
reproduce:
  command: "python findings/code/gaia-dr3-6392332562602474368-infrared-outburst/analyze.py"
  files:
    - path: findings/code/gaia-dr3-6392332562602474368-infrared-outburst/analyze.py
      label: "Recomputes the infrared numbers"
    - path: findings/code/gaia-dr3-6392332562602474368-infrared-outburst/target.json
      label: "AllWISE magnitudes of the star"
    - path: findings/code/gaia-dr3-6392332562602474368-infrared-outburst/neowise_visits.csv
      label: "NEOWISE visit means of the star and 25 controls"
    - path: findings/code/gaia-dr3-6392332562602474368-infrared-outburst/spherex_photometry.csv
      label: "SPHEREx aperture photometry of the star and 14 controls"
    - path: findings/code/gaia-dr3-6392332562602474368-infrared-outburst/comparison_stars.csv
      label: "WISE photometry of the 2,000 most similar stars"
    - path: findings/code/gaia-dr3-6392332562602474368-infrared-outburst/allwise_fields.csv
      label: "AllWISE sources for the background estimate"
    - path: findings/code/gaia-dr3-6392332562602474368-infrared-outburst/tess_sectors.csv
      label: "TESS brightness in four sectors"
  data_inputs: "NEOWISE single exposures from the public AWS mirror of IRSA, SPHEREx DR1 level 2 images, AllWISE, Gaia"
credit:
  observed_by: "ESA Gaia and DPAC, NASA WISE and NEOWISE, NASA SPHEREx, NASA TESS"
  measured_by: "SputnikKaputtnik using Python with OpenAI Codex and Anthropic Claude assistance"
  found_by: "SputnikKaputtnik"
data:
  survey: "AllWISE, NEOWISE, SPHEREx, Gaia, TESS"
  release: "AllWISE, NEOWISE 2014–2024, SPHEREx DR1, Gaia DR3 and DR4"
  usage_rules: "Public archive data."
known_check:
  date: "2026-12-23"
  sources: ["VizieR J/ApJ/910/27, J/ApJS/225/15, J/ApJS/212/10, J/AJ/153/165, J/AJ/150/95, J/MNRAS/448/3679", "Marton et al. 2016 and 2019", "VSX", "arXiv:2403.18941, arXiv:2402.15438, arXiv:2607.06684", "OpenAlex", "GitHub code search", "Skydex"]
  result: "No earlier report of an infrared excess or outburst found. VSX lists the star as a rotational variable. SIMBAD was only reachable through a name service that did not know this Gaia number; ADS was not searched."
reported_to: "not yet"
---

## Plain-language summary

This Sun-like star appears to be surrounded by warm dust that brightened in infrared light for about a year and then faded, while the star itself did not get brighter. A collision between rocky bodies could release such a cloud of hot dust.

## Introduction

A few Sun-like stars carry so much warm dust that it must have been made recently, and its brightness can change within months. We found this star in a search of about 1.9 million Gaia stars for a joint excess at 4.6 and 12 μm.

## Methods

We averaged the NEOWISE exposures of each half-yearly visit and removed trends shared by 25 equally bright control stars in the same sky tile. We compared the AllWISE colours with the 200 most similar stars, and we measured SPHEREx DR1 images against 14 nearby stars. TESS full-frame images from July and August 2020 test whether the star brightened as well.

## Results

Three visits between October 2019 and October 2020 are up to 19 % brighter in W1 and 23 % in W2 than the median of the other 16 visits. The varying light has the colour of a 1475 K blackbody (1010–1660 K, 95 %), much cooler than the star. In TESS the star was 0.06–0.08 mag fainter than in 2018 and as bright as in 2023, so the outburst most likely came from the dust and not from the star. SPHEREx still shows a 71 % excess at 3.8–5 μm in 2025/26.

## Discussion

A variable active galaxy behind the star remains possible. None of 979 AllWISE point sources of matching W3 brightness in 13.6 square degrees fits the excess, which limits chance matches in the whole search to fewer than 0.1–0.2 (95 %). The TESS check rests on two comparison stars that disagree by up to 0.09 mag, and two NEOWISE visits have too few exposures. The age is open: TESS hints at rotation in about 2 days and Gaia DR4 lists 1.57 days, which suggests youth, whereas a space velocity of 64 km/s suggests an old star. A mid-infrared spectrum would show whether the dust contains fresh silicate grains.
