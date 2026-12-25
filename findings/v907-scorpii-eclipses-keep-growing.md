---
id: v907-scorpii-eclipses-keep-growing
name: "V907 Scorpii (HD 163302): its returned eclipses keep growing as forecast, in jumps set by a third star"
short_description: "TESS and SPHEREx independently detected the eclipses of V907 Scorpii. In TESS they jump when a third star swings by."
claim: "TESS shows the main eclipse of the known triple star V907 Scorpii deepening from 0.06 mag (2021) to 0.16 (2023) and 0.29 (June 2025), close to the forecast in arXiv:2302.04613. SPHEREx independently shows the eclipses in infrared light at the times TESS predicts, about 0.3 mag deep. In May 2025 TESS caught a forecast jump: within three weeks the eclipses grew 8% deeper and came almost nine minutes later. By TESS timing the third star comes closest every 144.0 days, not 142.01 as published; Gaia DR4 lists 143.6."
claim_type: measurement
kind: eclipsing binary in a triple star, with eclipses that return and grow
uat:
  - Eclipsing binary stars
  - Trinary stars
  - Eclipsing binary minima timing method
moving: false
discoverer: "Josh Ludan (@JMRLudan), with AI agents (Claude)"
discovered_date: "2026-12-24"
viewer: data-plot
images:
  cutout: null
  fov_arcsec: 120
  survey: dss
  figure: "findings/assets/v907-scorpii-eclipses-keep-growing/figure.webp"
  figure_caption: "Top: depth of the main eclipse in TESS; SPHEREx saw mostly the second eclipse, which is equally deep. Diamonds are the published forecast, read from its Fig. 10. Middle: how late the eclipses came in spring 2025, against a steady clock. Bottom: main eclipses in TESS on one scale, and the six SPHEREx visits that fell into an eclipse, main or second; the scatter of the 30 visits outside eclipse is smaller than the symbols."
coords:
  ra_deg: 269.231509
  dec_deg: -34.750340
  epoch_mjd: null
identifiers:
  - "V907 Sco"
  - "V0907 Sco"
  - "HD 163302"
  - "CD-34 12293"
  - "TIC 261030551"
  - "Gaia DR4 4042267470644838784"
  - "Gaia DR3 4042267470644838784"
  - "TYC 7386-1185-1"
  - "2MASS J17565556-3445011"
  - "AllWISE J175655.55-344501.1"
  - "UCAC4 277-140995"
  - "USNO-B1.0 0552-0610272"
  - "ASASSN-V J175655.79-344501.3"
summary_rows:
  - label: Main eclipse in TESS
    value: "0.001, 0.06, 0.16, 0.29 mag"
    dim: "2019, 2021, 2023 and June 2025; the published forecast has 0.28 for 2025"
  - label: Eclipses in SPHEREx
    value: "0.27, 0.35, 0.33 mag (± 0.05)"
    dim: "September 2025, March 2026, August and September 2026, scaled to mid-eclipse; six eclipses, five of them the second, equally deep one"
  - label: Jump of May 2025
    value: "9 minutes later, 8% deeper"
    dim: "Within three weeks, as the third star passed closest (4 May 2025)"
  - label: Third star
    value: "closest every 144.0 ± 0.1 days"
    dim: "From TESS timing. Gaia DR4 lists 143.61 ± 0.03, the paper of 2023 142.01 ± 0.05"
  - label: Next jump
    value: "about 24 April to 15 May 2027"
    dim: "Main eclipse then about 0.43 mag; 0.6 mag in 2030"
viewer_data:
  export_pill: "V907 Scorpii: eclipses that keep growing"
  plot:
    mode: timeseries
    title: "Depth of the eclipses"
    x_label: "Year"
    y_label: "Eclipse depth (mag, bars: 1 standard error)"
    x_min: 2018.5
    x_max: 2031.5
    y_min: -0.03
    y_max: 0.68
    legend_pos: top-left
    series:
      - label: "TESS, main eclipse"
        color: "#257de0"
        style: points
        points: [[2019.5, 0.001, 0.0005], [2021.45, 0.057, 0.003], [2023.45, 0.158, 0.012], [2025.32, 0.265, 0.01], [2025.4, 0.285, 0.02], [2025.45, 0.288, 0.017]]
      - label: "SPHEREx (mostly second eclipses)"
        color: "#f47230"
        style: points
        points: [[2025.68, 0.267, 0.05], [2026.23, 0.352, 0.05], [2026.69, 0.333, 0.05]]
      - label: "Published forecast (2023)"
        color: "#8a8a8a"
        style: points
        points: [[2022.5, 0.1], [2025.5, 0.28], [2030.5, 0.58]]
reproduce:
  command: "python3 findings/code/v907-scorpii-eclipses-keep-growing/verify.py"
  files:
    - path: findings/code/v907-scorpii-eclipses-keep-growing/verify.py
      label: "Recomputes the quoted numbers from the tables here, with its own three-body integration (standard library, seconds)"
    - path: findings/code/v907-scorpii-eclipses-keep-growing/tess_eclipses.csv
      label: "All 66 eclipses in TESS, 2021 to 2025: time, depth and tilt, two reductions, both orbits"
    - path: findings/code/v907-scorpii-eclipses-keep-growing/tess_light_curve.csv
      label: "TESS brightness, six sectors, 2019 to 2025"
    - path: findings/code/v907-scorpii-eclipses-keep-growing/tess_difference_images.csv
      label: "Light lost against the star's own light, per eclipse"
    - path: findings/code/v907-scorpii-eclipses-keep-growing/tess_steady_binaries.csv
      label: "Clock and depth of three steady binaries on the same detectors"
    - path: findings/code/v907-scorpii-eclipses-keep-growing/spherex_images.csv
      label: "SPHEREx brightness of V907 Sco and five other stars, 3.8 to 5.0 micrometres, two methods"
    - path: findings/code/v907-scorpii-eclipses-keep-growing/spherex_depths.json
      label: "SPHEREx depth per season"
    - path: findings/code/v907-scorpii-eclipses-keep-growing/three_star_orbits.json
      label: "Our orbit of the three stars and the published one, with starting positions"
    - path: findings/code/v907-scorpii-eclipses-keep-growing/outer_period_scan.csv
      label: "Quality of the fit against the outer period"
    - path: findings/code/v907-scorpii-eclipses-keep-growing/forecast_main_eclipse.csv
      label: "Time and depth of every main eclipse, 2021 to 2031"
    - path: findings/code/v907-scorpii-eclipses-keep-growing/gaia_dr4_values.csv
      label: "Values listed in the tables of Gaia DR4"
    - path: findings/code/v907-scorpii-eclipses-keep-growing/searches.json
      label: "Log of the catalogue and literature searches"
    - path: findings/code/v907-scorpii-eclipses-keep-growing/README.md
      label: "Data, method, limits and the next eclipses"
  data_inputs: "TESS full-frame images, sectors 13, 39, 66, 91, 92 and 93 (TESScut), and QLP light curves; SPHEREx data release 1 and quick releases; Gaia DR3 and DR4; 2MASS; velocities published in arXiv:2302.04613"
credit:
  observed_by: "NASA TESS; NASA SPHEREx; ESA Gaia; 2MASS; CTIO/SMARTS (published velocities)"
  measured_by: "Josh Ludan, with AI agents (Claude), from public data"
  found_by: "Triple star and its on-and-off eclipses: C. H. S. Lacy et al. 1999. Return of the eclipses: T. Borkovits 2022. Forecast: P. Zasche et al. 2023. Growth to 2026, jump of May 2025: Josh Ludan, with AI agents (Claude)"
data:
  survey: "TESS; SPHEREx; Gaia; 2MASS"
  release: "TESS sectors 13 to 93; SPHEREx DR1 and quick releases to September 2026; Gaia DR4"
  usage_rules: "Public data; credit NASA TESS and MAST, SPHEREx and IRSA, ESA/Gaia/DPAC and 2MASS"
known_check:
  date: "2026-12-23"
  sources: ["arXiv", "OpenCitations", "Crossref", "VSX (VizieR copy)", "VizieR", "Gaia DR4", "Zenodo", "Skydex", "web search"]
  result: "The triple star, its on-and-off eclipses, their return and the forecast tested here are known: AJ 117, 541 (1999), arXiv:2201.01243 (2022), arXiv:2302.04613 (2023, TESS to 2021 and ground-based data of 2022). Gaia DR4 lists both orbits. Three papers citing the forecast could be identified: two name the star only as an example, one studies seven other binaries. arXiv, Zenodo, web search and Skydex (by position and by name) give no eclipse depth or time after 2022, and we found no earlier report of one. NASA ADS full text (23 December 2026): no earlier report of this result under any of its names. Not reached: SIMBAD, AAVSO. Full log: findings/code/v907-scorpii-eclipses-keep-growing/searches.json."
reported_to: "not yet"
---

## Plain-language summary

V907 Scorpii is the star whose eclipses switch on and off (Lacy et al. 1999, AJ 117, 541), and in 2023 Zasche et al. forecast how the present season would grow. Later data prove them right: the eclipses are now five times deeper than in 2021, and TESS caught the third star giving the pair a sudden push.

## Introduction

Two hot stars circle each other every 3.78 days, and a third, Sun-like star circles both on a tilted path. Its pull slowly swings the pair's orbit, like a wobbling plate, and we see eclipses only while the plate is nearly edge-on. The forecast (AJ 165, 81; arXiv:2302.04613) says 0.10 mag in 2022, 0.28 in 2025 and 0.58 in 2030, with eclipses until about 2049. It also predicts jolts whenever the third star swings close: in the tilt, and in the timing, there "not detected yet" in 2023.

## Methods

We measured 66 eclipses in TESS. Images taken in and out of eclipse isolate the star's own light, so neighbours cannot fake a change: that light agrees within 1.4% in all five sectors since 2021. Three steady binaries on the same detectors served as controls. In SPHEREx we used only images at 3.8 to 5.0 micrometres, where the star does not overload the detector.

## Results

| When | Telescope | Eclipse depth (mag) | Second reduction |
|---|---|---|---|
| July 2019 | TESS, main eclipse | 0.001 | |
| June 2021 | TESS, main eclipse | 0.057 | 0.060 |
| June 2023 | TESS, main eclipse | 0.158 | 0.171 |
| April 2025 | TESS, main eclipse | 0.265 | 0.275 |
| June 2025 | TESS, main eclipse | 0.288 | 0.305 |
| September 2025 | SPHEREx, one second eclipse | 0.27 ± 0.05 | 0.31 |
| March 2026 | SPHEREx, one main and two second | 0.35 ± 0.05 | 0.33 |
| August and September 2026 | SPHEREx, two second | 0.33 ± 0.05 | 0.41 |

**SPHEREx sees the eclipses by itself.** In all six clean visits that TESS timing places in eclipse, V907 Scorpii is 0.15 to 0.25 mag fainter; the table scales this to mid-eclipse with the shape TESS saw. None of 30 other visits reaches 0.03, and five other stars show no common dimming. Five of the six are second eclipses, as deep as the main ones.

**TESS caught a jump.** In May 2025 both eclipses came 8 to 9 minutes later and grew 8% deeper within three weeks (12 to 14% in the second reduction). The steady binaries kept time within 0.4 minutes and, from April to May, depth within 1%. June 2021 shows the same delay setting in, ten orbits earlier.

**The third star needs longer.** With the published numbers the jump should have come about two weeks earlier. One orbit fits all eclipse times since 2021, typically to 5 seconds, and the published velocities too, if the third star comes closest every 144.0 ± 0.1 days instead of 142.01. Gaia DR4 independently lists 143.61 ± 0.03 days from a fixed ellipse; fitted that way, our slowly turning orbit gives 143.9 ± 0.2.

## Discussion

**What this changes.** The slow growth runs as forecast; the calendar of jumps slips by two days with every passage. The published velocities have a gap at the closest passage; refitted by us, they allow 143.5 ± 1.1 days.

**Limits.** We kept the published masses and sizes of the stars. TESS depths depend on the reduction by about 6%. SPHEREx confirms the eclipses, but with one to three per season it cannot show the growth.

**The next test.** The third star passes closest around 24 April 2027. By mid-May the eclipses, then about 0.43 mag deep, should again come eight to nine minutes late; with 142.01 days this would happen three weeks earlier. At magnitude 8.6, small southern telescopes can decide it.
