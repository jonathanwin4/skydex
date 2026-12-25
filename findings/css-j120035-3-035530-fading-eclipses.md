---
id: css-j120035-3-035530-fading-eclipses
name: "CSS_J120035.3+035530 (TIC 376786966), a known binary whose eclipses faded from half the light to about 1%"
short_description: "Catalina and ASAS-SN independently detected a double star's eclipses fading, from half its light to about 1% in TESS."
claim: "Catalina shows the main eclipse of the known 3.17-day binary CSS_J120035.3+035530 shrinking from 49% of the light in 2006-2008 to about 40% in 2011 and about 27% in 2013-2014; ASAS-SN independently shows it shrinking from 25% in 2013-2014 to 9% in 2018-2019 and at most about 5% since 2021, and Gaia, ZTF and TESS each see the fading too, TESS down to about 3% in December 2021 and 1% in late 2023. The orbit is probably tipping out of our line of sight; a wobble in Gaia's positions points to a small third star as a possible cause, a candidate whose period is not settled."
claim_type: measurement
kind: eclipsing binary with fading eclipses
uat:
  - Eclipsing binary stars
  - Detached binary stars
  - Trinary stars
moving: false
discoverer: "Josh Ludan (@JMRLudan), with AI agents (Claude)"
discovered_date: "2026-12-23"
viewer: data-plot
images:
  cutout: null
  fov_arcsec: 120
  survey: ps1
  figure: "findings/assets/css-j120035-3-035530-fading-eclipses/figure.webp"
  figure_caption: "Top: the main eclipse at six times, on one scale. In 2006-2008 it was caught almost only on the way down. Bottom: light lost at mid-eclipse. Grey: possible small third star (a model)."
coords:
  ra_deg: 180.147081
  dec_deg: 3.925009
  epoch_mjd: null
identifiers:
  - "CSS_J120035.3+035530"
  - "CRTS J120035.3+035530"
  - "TIC 376786966"
  - "Gaia DR4 3893236881430097024"
  - "Gaia DR3 3893236881430097024"
  - "2MASS J12003530+0355305"
  - "AllWISE J120035.30+035530.2"
  - "SDSS J120035.33+035530.4"
  - "UCAC4 470-046183"
  - "EPIC 201716734"
summary_rows:
  - label: Catalina
    value: "49% of the light in 2006-2008, about 27% in 2013-2014"
    dim: "Light lost at mid-eclipse. 95% ranges 48 to 49 and 22 to 32"
  - label: ASAS-SN
    value: "25% in 2013-2014, 9% in 2018-2019"
    dim: "95% ranges 21 to 29 and 8 to 11. At most about 5% since 2021"
  - label: TESS
    value: "3.1 ± 0.1% in December 2021, 0.9 ± 0.2% in late 2023"
    dim: "Mean loss in the central 36 minutes, 8 and 6 eclipses"
  - label: Period
    value: "3.1725 d"
    dim: "G = 14.0, about 350 pc"
  - label: Possible third star
    value: "candidate, period not settled"
    dim: "159 d fits Gaia's positions best; 36 and 66 d are not excluded"
viewer_data:
  export_pill: "CSS_J120035.3+035530: eclipses fading from half the light to about 1%"
  plot:
    mode: timeseries
    title: "Light lost at mid-eclipse, survey by survey"
    x_label: "Year"
    y_label: "Light lost (%, bars: 95% range)"
    x_min: 2005
    x_max: 2027.5
    y_min: -2
    y_max: 54
    legend_pos: top-right
    series:
      - label: "Catalina"
        color: "#257de0"
        style: points
        points: [[2007.03, 48.6, 0.5], [2011.33, 40.0, 2.9], [2013.71, 27.1, 5.1]]
      - label: "ASAS-SN"
        color: "#f47230"
        style: points
        points: [[2013.80, 24.8, 3.9], [2015.63, 18.1, 2.1], [2018.76, 9.1, 1.5], [2022.22, 2.6, 2.6], [2025.17, 2.1, 2.1]]
      - label: "TESS"
        color: "#00b894"
        style: points
        points: [[2021.95, 3.20, 0.30], [2023.90, 1.00, 0.30]]
      - label: "Gaia"
        color: "#f2a600"
        style: points
        points: [[2014.59, 22.9, 1.0], [2015.03, 20.8, 1.6], [2019.58, 8.9, 1.5]]
      - label: "Pan-STARRS"
        color: "#ee7fac"
        style: points
        points: [[2010.48, 45.1, 2.2], [2011.20, 38.9, 1.6], [2012.15, 28.4, 7.9]]
      - label: "ZTF"
        color: "#008a17"
        style: points
        points: [[2018.82, 11.1, 3.5], [2022.20, 1.4, 1.4]]
      - label: "Possible small third star (model)"
        color: "#9c9c9c"
        style: line
        points: [[2006, 49.0], [2007, 48.9], [2008, 48.1], [2009, 46.7], [2010, 43.3], [2011, 39.1], [2012, 34.7], [2013, 30.2], [2014, 26.0], [2015, 21.9], [2016, 18.1], [2017, 14.7], [2018, 11.7], [2019, 8.9], [2020, 6.6], [2021, 4.6], [2022, 3.0], [2023, 1.7], [2024, 0.8], [2025, 0.2], [2026, 0.0], [2027, 0.0]]
reproduce:
  command: "python3 findings/code/css-j120035-3-035530-fading-eclipses/verify.py"
  files:
    - path: findings/code/css-j120035-3-035530-fading-eclipses/verify.py
      label: "Recomputes the quoted numbers from the tables here (standard library, seconds)"
    - path: findings/code/css-j120035-3-035530-fading-eclipses/eclipse_model.py
      label: "The eclipse model used for every survey"
    - path: findings/code/css-j120035-3-035530-fading-eclipses/catalina_alone.py
      label: "Catalina by itself, all star sizes and times free (needs numpy and scipy, two minutes)"
    - path: findings/code/css-j120035-3-035530-fading-eclipses/third_star.py
      label: "Model of the possible third star (needs numpy, a few minutes)"
    - path: findings/code/css-j120035-3-035530-fading-eclipses/eclipse_points.csv
      label: "Brightness near the main eclipse, five surveys"
    - path: findings/code/css-j120035-3-035530-fading-eclipses/tess_light_curves.csv
      label: "TESS light curves of the star and its two brighter neighbours"
    - path: findings/code/css-j120035-3-035530-fading-eclipses/depth_per_survey.json
      label: "Light lost at mid-eclipse, survey by survey"
    - path: findings/code/css-j120035-3-035530-fading-eclipses/depth_per_season.csv
      label: "Light lost at mid-eclipse, season by season"
    - path: findings/code/css-j120035-3-035530-fading-eclipses/velocities.csv
      label: "Velocities from Gaia, LAMOST and GALAH, used or not"
    - path: findings/code/css-j120035-3-035530-fading-eclipses/gaia_transits.csv
      label: "Gaia DR4 positions along the scan, one per transit"
    - path: findings/code/css-j120035-3-035530-fading-eclipses/gaia_transits_field_stars.csv
      label: "The same for six other stars in the field"
    - path: findings/code/css-j120035-3-035530-fading-eclipses/third_star.json
      label: "Results of the third-star model"
    - path: findings/code/css-j120035-3-035530-fading-eclipses/third_star_curve.csv
      label: "The grey curve in the figure"
    - path: findings/code/css-j120035-3-035530-fading-eclipses/searches.json
      label: "Log of the catalogue and literature searches"
    - path: findings/code/css-j120035-3-035530-fading-eclipses/README.md
      label: "Data, method and limits in more detail"
  data_inputs: "Catalina Surveys DR2; Pan-STARRS DR2 detections; Gaia DR4 epoch photometry, velocities and astrometry; ASAS-SN Sky Patrol; ZTF light curves (IRSA); TESS full-frame images, sectors 46 and 72 (TESScut); LAMOST DR11 (V/162); GALAH DR3 (J/MNRAS/506/150)"
credit:
  observed_by: "Catalina Sky Survey; Pan-STARRS; ESA Gaia; ASAS-SN; ZTF; NASA TESS; LAMOST; GALAH"
  measured_by: "Josh Ludan, with AI agents (Claude), from public data"
  found_by: "Binary: Catalina surveys (Drake et al. 2014). Fading: Josh Ludan, with AI agents (Claude)"
data:
  survey: "Catalina; Pan-STARRS; Gaia; ASAS-SN; ZTF; TESS; LAMOST; GALAH"
  release: "Catalina DR2; Pan-STARRS DR2; Gaia DR4; ASAS-SN Sky Patrol to December 2026; ZTF public data; TESS sectors 46 and 72; LAMOST DR11; GALAH DR3"
  usage_rules: "Public data; credit the surveys and ESA/Gaia/DPAC"
known_check:
  date: "2026-12-23"
  sources: ["SIMBAD", "VSX", "VizieR", "Gaia DR3", "Gaia DR4", "OpenOrbit", "TESS eclipsing binary catalogue", "NASA ADS", "arXiv", "theses", "Zenodo", "GitHub", "telescope archives", "Skydex"]
  result: "Known eclipsing binary (Catalina catalogues of 2014 and 2018; VSX: type EA, 3.17246 d, no remark on the depth). We found no report that its eclipses change or that it has a third star. It is not in the lists of triple stars, of binaries with changing depth or inclination, or of ZTF, ASAS-SN, TESS and Kepler eclipsing binaries that we could open, nor in the Zenodo search for changing eclipse depths among Gaia DR4 binaries (doi:10.5281/zenodo.25292580), which relies on ZTF from 2018 on. The archives of Keck, Gemini, NOIRLab, CADC and MAST hold no observation aimed at it. Not opened: Zenodo record 25401404 (124 multiple-star candidates among known eclipsing binaries, closed until 2030-12-17), which could contain this star; the ESO archive, whose query service did not answer; DESI and SDSS spectra; ATLAS photometry. Full log: findings/code/css-j120035-3-035530-fading-eclipses/searches.json."
reported_to: "not yet"
---

## Plain-language summary

Two stars circle each other every 3.17 days, and around 2007 one of them blocked about half of their light at every pass. By late 2023 it blocked only about 1%, probably because their orbit is slowly tipping out of our line of sight, perhaps pulled by a small third star.

## Introduction

A third star can tip the orbit of a close pair, so that eclipses deepen, fade or cease, as in HS Hydrae (Davenport et al. 2021, AJ 162, 189) and TIC 333716609 (Skydex tic-333716609). CSS_J120035.3+035530 is a known eclipsing binary (Drake et al. 2014, ApJS 213, 9; Papageorgiou et al. 2018, ApJS 238, 4); we found no report that its eclipses change.

## Methods

We folded public brightness measurements from six surveys on one period and fitted the same eclipse model to each survey separately, with only the tilt of the orbit free. Star sizes, period and eclipse time come from one fit to all six. In TESS, the star and its two brighter neighbours, 31 and 41 arcseconds away, were measured together. As a check, the TESS measurement was repeated on the neighbours and at 49 other times in the orbit.

## Results

**Catalina, ASAS-SN, Gaia, ZTF and TESS each show the fading in their own data; Pan-STARRS caught it partway.** From 2013 on, every survey that caught an eclipse rules out the old depth.

| Survey | Light lost at mid-eclipse (95% range) |
|---|---|
| Catalina | 2006-2008: 49% (48 to 49); 2011: about 40% (37 to 43); 2013-2014: about 27% (22 to 32) |
| ASAS-SN | 2013-2014: 25% (21 to 29); 2015-2016: 18% (16 to 20); 2018-2019: 9% (8 to 11); 2021-2023: at most 5%; 2024-2026: at most 4% |
| Gaia | 2014: 23% (22 to 24); 2019: 9% (7 to 10) |
| ZTF | 2018-2019: 11% (8 to 15); 2021-2023: at most 3% |
| Pan-STARRS | 2010: 46% (43 to 48); 2011: 39% (37 to 41); 2012: 29% (20 to 36) |
| TESS, mean of the central 36 minutes | December 2021: 3.1 ± 0.1%; November-December 2023: 0.9 ± 0.2% |

In TESS the neighbours show no dip above 0.2%, and the same window at other times scatters by 0.13%.

**The pair is still there.** Gaia's 13 valid velocities follow the eclipse period, with an amplitude of about 62 km/s; 15 that Gaia marks as invalid do not. LAMOST in 2019 agrees with this orbit (-41 km/s, predicted -33), as does GALAH in 2015 (-34, predicted -32), although GALAH flags that spectrum as unreliable. A very noisy LAMOST spectrum of 2014 disagrees (-9, predicted +39).

## Discussion

**Limits of the measurements.** The 2006-2008 eclipses were caught almost only on the way down: 16 of 17 points precede mid-eclipse. Catalina's depths for 2011 and 2013-2014 come from the sides of the eclipse and depend on the model: with star sizes, period and eclipse time from Catalina alone they are about 45% (39 to 53) and 27 to 30% (20 to 44). Those data still rule out an unchanging eclipse at 4.4 to 5.8 sigma, if the eclipses keep regular time. ASAS-SN, Gaia and TESS show the fading without Catalina. Data from 2025 and 2026 can neither show nor exclude an eclipse of 1%.

**What depends on a model.** The orbit's tilt changed by about 0.4° a year from 2014 to 2021. Gaia's positions show a significant wobble that a small, unseen third star could explain; this star is a candidate. A period of 159 days fits best and suits the pace of the fading, but the positions do not exclude 36 or 66 days. At 159 days it would have about 0.16 solar masses. Neither Gaia DR4 nor OpenOrbit (arXiv:2612.30798) lists an orbit. If its period is 159 days, deep eclipses are not expected back for a decade or more.

Velocities of the pair over one season would test this: its average velocity should swing by about 4, 10 or 25 km/s either way for 159, 66 or 36 days.
