---
id: tic-167692429-eclipses-ending
name: "TIC 167692429, a triple star whose eclipses are fading away on schedule"
short_description: "TESS and ATLAS independently detected a triple star's eclipses shrinking, as a 2020 paper forecast."
claim: "TESS shows the main eclipse of the known triple star TIC 167692429 shrinking from 0.53 mag in 2020/21 to 0.023 mag on 30 December 2025, along a forecast published in 2020, and its second eclipse vanishing in early 2025. ATLAS independently shows the shrinking at the times TESS gives: second eclipse 0.38 mag in January 2022, 0.19 in February 2023, below 0.01 in December 2024; main eclipse still there on 20 January 2026, at 0.03 ± 0.01 mag. Star, turning orbit and forecast were known; whether eclipses still happen today is open."
claim_type: measurement
kind: eclipsing binary in a triple star, eclipses fading
uat:
  - Eclipsing binary stars
  - Trinary stars
moving: false
discoverer: "Josh Ludan (@JMRLudan), with AI agents (Claude)"
discovered_date: "2026-12-24"
viewer: data-plot
images:
  cutout: null
  fov_arcsec: 120
  survey: dss
  figure: "findings/assets/tic-167692429-eclipses-ending/figure.webp"
  figure_caption: "Top: depth of both eclipses in TESS and ATLAS against the forecast of 2020 for the main eclipse (grey). Middle: four main eclipses in TESS on one scale. Bottom left: the main eclipse since December 2024. Bottom right: the last main eclipse seen by TESS and the eight ATLAS images taken three weeks later. Grey is read from a drawing with coarse time steps, so differences of a few months mean nothing."
coords:
  ra_deg: 102.716031
  dec_deg: -63.431113
  epoch_mjd: null
identifiers:
  - "TIC 167692429"
  - "TYC 8899-18-1"
  - "2MASS J06505184-6325519"
  - "Gaia DR4 5286334086804980608"
  - "Gaia DR3 5286334086804980608"
  - "MSC 06509-6326"
  - "UCAC4 133-009414"
  - "AllWISE J065051.84-632551.8"
summary_rows:
  - label: Main eclipse at its deepest
    value: "0.53 mag"
    dim: "TESS, 2020/21. The forecast of 2020 put the deepest eclipses in these data"
  - label: Last one in TESS
    value: "0.023 mag, 30 December 2025"
    dim: "0.021 in the second TESS pipeline (QLP)"
  - label: Last one in ATLAS
    value: "0.03 ± 0.01 mag, 20 January 2026"
    dim: "Eight images; the star is overexposed, see the entry"
  - label: Second eclipse
    value: "faded out in early 2025"
    dim: "0.45 mag in 2020/21, 0.001 in December 2024, below 0.0005 from spring 2025 on (TESS)"
  - label: Forecast
    value: "last eclipses about July 2026"
    dim: "Read from Figure 11 of arXiv:2002.06902; next season from about 2046"
  - label: Third star
    value: "329 ± 1 days (Gaia DR4), 331.5 (2020 paper)"
    dim: "Pair: 10.26 days. V = 10.9"
viewer_data:
  export_pill: "TIC 167692429: eclipses fading as forecast"
  plot:
    mode: timeseries
    title: "Eclipse depth since 2018 and the forecast of 2020"
    x_label: "Year"
    y_label: "Eclipse depth (mag)"
    x_min: 2016
    x_max: 2027.5
    y_min: -0.02
    y_max: 0.66
    legend_pos: top-right
    series:
      - label: "Forecast of 2020, main eclipse"
        color: "#9a9a9a"
        style: line
        points: [[2016.22, 0.007], [2016.75, 0.026], [2017.23, 0.054], [2017.65, 0.119], [2018.67, 0.233], [2019.59, 0.369], [2020.43, 0.517], [2020.94, 0.549], [2021.25, 0.592], [2021.84, 0.566], [2022.88, 0.414], [2023.24, 0.293], [2023.78, 0.22], [2024.25, 0.169], [2024.67, 0.1], [2025.16, 0.081], [2025.57, 0.057], [2025.97, 0.025], [2026.5, 0.022]]
      - label: "TESS, main eclipse"
        color: "#257de0"
        style: points
        points: [[2018.58, 0.231], [2018.75, 0.238], [2018.97, 0.251], [2019.11, 0.258], [2019.25, 0.262], [2019.34, 0.298], [2019.37, 0.346], [2019.39, 0.366], [2019.53, 0.369], [2020.52, 0.512], [2020.66, 0.513], [2020.83, 0.523], [2020.97, 0.528], [2021.19, 0.53], [2021.33, 0.509], [2023.07, 0.306], [2023.21, 0.29], [2023.36, 0.281], [2023.55, 0.276], [2024.98, 0.088], [2025.12, 0.081], [2025.27, 0.078], [2025.43, 0.075], [2025.58, 0.078], [2025.66, 0.044], [2025.71, 0.033], [2025.77, 0.033], [2025.83, 0.03], [2025.88, 0.027], [2025.97, 0.025], [2026.0, 0.023]]
      - label: "TESS, second eclipse"
        color: "#f47230"
        style: points
        points: [[2018.59, 0.113], [2018.76, 0.124], [2018.96, 0.134], [2019.15, 0.142], [2019.32, 0.156], [2019.38, 0.255], [2020.53, 0.436], [2020.7, 0.442], [2020.87, 0.453], [2021.06, 0.453], [2021.23, 0.466], [2021.34, 0.443], [2023.06, 0.198], [2023.23, 0.18], [2023.39, 0.174], [2023.62, 0.162], [2025.0, 0.001], [2025.24, 0.0], [2025.5, 0.0], [2025.95, 0.0]]
      - label: "ATLAS, main eclipse"
        color: "#0b3f80"
        style: points
        points: [[2026.05, 0.029, 0.01]]
      - label: "ATLAS, second eclipse"
        color: "#a83c06"
        style: points
        points: [[2022.05, 0.381, 0.01], [2022.07, 0.368, 0.01], [2023.11, 0.193, 0.01], [2024.97, 0.002, 0.01], [2025.17, 0.0, 0.01]]
reproduce:
  command: "python3 findings/code/tic-167692429-eclipses-ending/verify.py"
  files:
    - path: findings/code/tic-167692429-eclipses-ending/verify.py
      label: "Recomputes the quoted numbers from the tables here (standard library, seconds)"
    - path: findings/code/tic-167692429-eclipses-ending/tess_eclipses.csv
      label: "158 eclipses in TESS, 2018 to 2025: middle, depth, width, two pipelines"
    - path: findings/code/tic-167692429-eclipses-ending/tess_light_curve.csv
      label: "TESS brightness around each eclipse"
    - path: findings/code/tic-167692429-eclipses-ending/tess_second_eclipse_2025.csv
      label: "The place of the second eclipse from December 2024 on"
    - path: findings/code/tic-167692429-eclipses-ending/atlas_images.csv
      label: "Every ATLAS image used, with two neighbour stars and TESS at the same minutes"
    - path: findings/code/tic-167692429-eclipses-ending/atlas_clock.csv
      label: "Middle of each eclipse seen by ATLAS and its source"
    - path: findings/code/tic-167692429-eclipses-ending/atlas_steady_nights_2026.csv
      label: "Every steady ATLAS image of 28 nights of 2026, with the star's distance from the detector's edge"
    - path: findings/code/tic-167692429-eclipses-ending/forecast_2020.csv
      label: "Forecast curve, read from Figure 11 of arXiv:2002.06902"
    - path: findings/code/tic-167692429-eclipses-ending/gaia_dr4_values.csv
      label: "Values listed in the tables of Gaia DR4"
    - path: findings/code/tic-167692429-eclipses-ending/searches.json
      label: "Log of the catalogue and literature searches"
    - path: findings/code/tic-167692429-eclipses-ending/README.md
      label: "Data, method, limits and the next predicted times"
  data_inputs: "TESS light curves of SPOC, TESS-SPOC and QLP, 42 sectors from 1 to 98 (MAST); ATLAS images (PDS Small Bodies Node); Gaia DR4; Figure 11 of arXiv:2002.06902"
credit:
  observed_by: "NASA TESS; ATLAS (University of Hawaii), stations in Chile and South Africa; ESA Gaia"
  measured_by: "Josh Ludan, with AI agents (Claude), from public data"
  found_by: "Triple star, changing eclipses and forecast: T. Borkovits et al. 2020. Fading since 2022 followed by Josh Ludan, with AI agents (Claude)"
data:
  survey: "TESS; ATLAS; Gaia"
  release: "TESS sectors 1 to 98; ATLAS images to 2026 at the PDS; Gaia DR4"
  usage_rules: "Public data; credit NASA TESS and MAST, MIT QLP, ATLAS and the PDS Small Bodies Node, ESA/Gaia/DPAC"
known_check:
  date: "2026-12-23"
  sources: ["arXiv", "Semantic Scholar", "OpenCitations", "Crossref", "VSX (VizieR copy)", "VizieR", "Gaia DR4", "Zenodo", "Skydex"]
  result: "Known triple star with changing eclipses and a forecast of their end (arXiv:2002.06902, 2020). arXiv:2201.01243 (2022) shows the TESS eclipses up to 2021. arXiv:2610.31200 (October 2026) names the star without new data. In the TESS catalogue of eclipsing binaries; not in VSX, GCVS or the ASAS-SN catalogue. Gaia DR4 lists two orbits, 10.26 d and 329 d. arXiv:2503.20900 (2025) times its eclipses in TESS data (sector 80 at the latest) and says nothing on their depths. The other papers citing the discovery, arXiv, Zenodo, web searches under all names, and Skydex (by position and name) give nothing on the eclipses after 2021, and we found no earlier report. NASA ADS full text (23 December 2026): no earlier report of this result under any of its names. Not reached: SIMBAD, ASAS-SN photometry. Full log: findings/code/tic-167692429-eclipses-ending/searches.json."
reported_to: "not yet"
---

## Plain-language summary

TIC 167692429 is a known triple star: two similar stars circle and hide each other every 10.26 days, while a third star travels around both. Its discoverers forecast in 2020 that these eclipses would shrink and then stop for about 20 years (Borkovits et al. 2020, MNRAS 493, 5005). We followed them to January 2026: so far the forecast holds.

## Introduction

We see eclipses only while we look at the pair's orbit nearly edge-on. The third star's path, 331 days long (329 ± 1 in Gaia DR4), is tilted by 27 degrees against it, and its pull swings the pair's orbit around like the axis of a wobbling top, once in about 70 years. Figure 11 of the paper draws two eclipse seasons of about 11 years per turn. A review shows the TESS eclipses up to 2020/21 (Borkovits 2022, arXiv:2201.01243). On the fading since then we found no report.

## Methods

We fitted 158 eclipses in the light curves of the TESS mission pipeline and checked them against a second pipeline. ATLAS images from Chile and South Africa were picked at the eclipse times TESS gives and compared with neighbour stars and images out of eclipse. The forecast is read from the drawing, whose coarse steps blur it by some months.

## Results

| Date (TESS, or ATLAS where named) | Main eclipse (mag) | Forecast for it | Second eclipse (mag) |
|---|---|---|---|
| Jul 2018 to Jul 2019 | 0.23 to 0.37 | fitted to these | 0.11 to 0.26 |
| Jul 2020 to Jun 2021 | 0.51 to 0.53 | 0.52 to 0.59 | 0.44 to 0.47 |
| Jan 2022, **ATLAS** | | | 0.38 and 0.37 |
| Jan to Aug 2023 | 0.31 to 0.27 | 0.35 to 0.24 | 0.20 to 0.16 |
| 11 Feb 2023, **ATLAS** | | | 0.19 ± 0.01 |
| 20 Dec 2024, **ATLAS** | | | 0.00 ± 0.01 |
| Dec 2024 to Apr 2025 | 0.088 to 0.078 | 0.087 to 0.074 | 0.001 to 0 |
| Jun and Jul 2025 | 0.075 to 0.078 | 0.065 to 0.056 | <0.0005 |
| 29 Aug 2025 | 0.044 | 0.050 | <0.0005 |
| Sep to Dec 2025 | 0.033 to 0.023 | 0.045 to 0.025 | <0.0005 |
| 20 Jan 2026, **ATLAS** | 0.03 ± 0.01 | 0.024 | |

**The stars keep to the forecast.** Built on data up to July 2019, it still fits within 5% more than five years later, from December 2024 to April 2025. The real depth falls in steps around the third star's close passes, from 0.078 to 0.044 mag in August 2025, which the drawing smooths; still, the stars are never more than about four months early or late. The second eclipse follows it too: drawn at 0.18 mag in April 2023 and below 0.01 at the end of 2024, seen by TESS at 0.18 and 0.001.

**ATLAS shows the shrinking by itself.** There the second eclipse halves in 13 months and is gone in December 2024. On 11 February 2023 ATLAS and TESS watched the same eclipse and agree within 0.01 mag.

**Still there in January 2026.** Three weeks after the last eclipse TESS saw, all eight ATLAS images show the star 0.01 to 0.05 mag fainter.

## Discussion

**Limits.** The star overexposes ATLAS images, but the spilled light is counted, as the comparison with TESS shows. In January 2026 four images show the star far from the detector's edge; there, 28 steady images with the same pointing dim by at most 0.01 mag, and none of 103 steady images of 2026 by 0.02. The other four, nearer the edge, agree but are noisier. TESS predicted the time; it is no blind detection.

**What comes next.** The last eclipse in the drawing falls in July 2026, the next season starts around 2046. TESS has not observed the star since early January 2026, and later ATLAS images miss the middle of an eclipse or are too noisy, so whether the eclipses have stopped is open. The star is well placed for southern observers now: one night of photometry good to 0.005 mag at a predicted time (README, good to 3 hours) would settle it.
