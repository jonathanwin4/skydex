---
id: dk-pyxidis-eclipses-traded-depths
name: "DK Pyxidis (HD 72771), a known bright binary whose two eclipses have traded places in depth"
short_description: "Hipparcos and TESS independently detected both eclipses of a star pair; the deeper one then is the shallower one now."
claim: "Hipparcos (1989-1993) measured the two eclipses of the known 6.18-day binary DK Pyxidis at 0.03 and 0.10 mag; TESS independently measures the same two at 0.079 and 0.042 mag in 2026, changing steadily since 2019. ASAS-3 confirms the old order for 2000-2009. The known slow turn of its oval orbit, about 500 years for one round, explains the swap without a third star; Hipparcos caught the deeper eclipse only once."
claim_type: measurement
kind: eclipsing binary whose eclipses traded depths
uat:
  - Eclipsing binary stars
  - Detached binary stars
  - B stars
moving: false
discoverer: "Josh Ludan (@JMRLudan), with AI agents (Claude)"
discovered_date: "2026-12-24"
viewer: data-plot
images:
  cutout: null
  fov_arcsec: 120
  survey: dss
  figure: "findings/assets/dk-pyxidis-eclipses-traded-depths/figure.webp"
  figure_caption: "Top: both eclipses on one scale in three eras; the first is the deeper one today. Pale points: single ASAS-3 measurements; squares: their middle values. TESS curves: averages, grey 2019, coloured 2026. Bottom: depths since 1991. The dashed lines come from a turning orbit fitted to TESS alone; Hipparcos and ASAS-3 were not used for them."
coords:
  ra_deg: 128.350229
  dec_deg: -34.648680
  epoch_mjd: null
identifiers:
  - "DK Pyx"
  - "HD 72771"
  - "HIP 41980"
  - "TIC 393923391"
  - "Gaia DR4 5542734460327485184"
  - "Gaia DR3 5542734460327485184"
  - "TYC 7144-3553-1"
  - "NSV 17921"
  - "SAO 199362"
  - "CD-34 4969"
  - "CPD-34 2651"
  - "2MASS J08332405-3438553"
summary_rows:
  - label: Hipparcos
    value: "0.03 and 0.10 mag in 1989-1993"
    dim: "First eclipse (the deeper one today) and second; the second rests on three points in one eclipse"
  - label: ASAS-3
    value: "0.055 and 0.089 mag in 2000-2009"
    dim: "First and second eclipse, 23 and 16 nights"
  - label: TESS
    value: "0.068 and 0.053 mag in 2019, 0.079 and 0.042 in 2026"
    dim: "First and second eclipse, 71 eclipses in ten sectors"
  - label: Cause
    value: "the long axis of the orbit turns by 0.72 ± 0.04 degrees a year"
    dim: "Fitted to TESS alone: one round in about 500 years; earlier, eclipse times gave 401 ± 97 years"
  - label: Period
    value: "6.17842 d"
    dim: "V = 7.9, two similar B stars, about 1,300 pc"
viewer_data:
  export_pill: "DK Pyxidis: two eclipses that traded depths"
  plot:
    mode: timeseries
    title: "Depth of both eclipses since 1991"
    x_label: "Year"
    y_label: "Eclipse depth (mag, bars: 1 standard error)"
    x_min: 1985
    x_max: 2032
    y_min: 0
    y_max: 0.13
    legend_pos: top-right
    series:
      - label: "Hipparcos, first eclipse"
        color: "#b39ddb"
        style: points
        points: [[1991.2, 0.027, 0.006]]
      - label: "Hipparcos, second eclipse"
        color: "#f5b074"
        style: points
        points: [[1991.2, 0.098, 0.011]]
      - label: "ASAS-3, first eclipse"
        color: "#8e63c7"
        style: points
        points: [[2005.4, 0.055, 0.006]]
      - label: "ASAS-3, second eclipse"
        color: "#e88a3c"
        style: points
        points: [[2005.4, 0.089, 0.006]]
      - label: "TESS, first eclipse"
        color: "#6a3d9a"
        style: points
        points: [[2019.1, 0.0681, 0.001], [2021.1, 0.0719, 0.001], [2023.1, 0.0750, 0.001], [2025.1, 0.0763, 0.001], [2026.9, 0.0791, 0.001]]
      - label: "TESS, second eclipse"
        color: "#d95f02"
        style: points
        points: [[2019.1, 0.0525, 0.001], [2021.1, 0.0515, 0.001], [2023.1, 0.0486, 0.001], [2025.1, 0.0451, 0.001], [2026.9, 0.0420, 0.001]]
reproduce:
  command: "python3 findings/code/dk-pyxidis-eclipses-traded-depths/verify.py"
  files:
    - path: findings/code/dk-pyxidis-eclipses-traded-depths/verify.py
      label: "Recomputes the quoted depths from the tables here (standard library, a few seconds)"
    - path: findings/code/dk-pyxidis-eclipses-traded-depths/depths.csv
      label: "Depth of both eclipses for every telescope and date, with errors"
    - path: findings/code/dk-pyxidis-eclipses-traded-depths/hipparcos.csv
      label: "Hipparcos brightness, 1989 to 1993, with quality flags"
    - path: findings/code/dk-pyxidis-eclipses-traded-depths/asas3.csv
      label: "ASAS-3 brightness, 2000 to 2009"
    - path: findings/code/dk-pyxidis-eclipses-traded-depths/gaia.csv
      label: "Gaia DR4 brightness, 2014 to 2020"
    - path: findings/code/dk-pyxidis-eclipses-traded-depths/tess_eclipses.csv
      label: "Depth, time and width of 71 single TESS eclipses"
    - path: findings/code/dk-pyxidis-eclipses-traded-depths/tess.csv
      label: "TESS brightness near both eclipses, ten sectors, 2019 to 2026"
    - path: findings/code/dk-pyxidis-eclipses-traded-depths/orbit_model.py
      label: "The turning orbit fitted to TESS; prints the depths for any year (needs numpy)"
    - path: findings/code/dk-pyxidis-eclipses-traded-depths/model_depths.csv
      label: "Depths expected from the turning orbit, 1900 to 2300"
    - path: findings/code/dk-pyxidis-eclipses-traded-depths/plate_response.csv
      label: "How deep Harvard plates show the eclipses of eleven other bright binaries"
    - path: findings/code/dk-pyxidis-eclipses-traded-depths/searches.json
      label: "Log of the catalogue and literature searches"
    - path: findings/code/dk-pyxidis-eclipses-traded-depths/README.md
      label: "Data, method, limits and the next eclipses in January 2027"
  data_inputs: "Hipparcos epoch photometry; ASAS-3; Gaia DR4 epoch photometry; TESS full-frame images, sectors 8, 34, 35, 61, 62, 88, 89, 109, 110 and 111 (TESScut); QLP and TESS-SPOC light curves (check); DASCH DR7 (check)"
credit:
  observed_by: "ESA Hipparcos; ASAS; NASA TESS; ESA Gaia; Harvard College Observatory (DASCH)"
  measured_by: "Josh Ludan, with AI agents (Claude), from public data"
  found_by: "Oval eclipsing binary, period and both depths: Otero et al. 2006 (IBVS 5681). Turning orbit, from eclipse times: Zasche et al. 2018 (A&A 619, A85). Traded depths: Josh Ludan, with AI agents (Claude)"
data:
  survey: "Hipparcos; ASAS; TESS; Gaia"
  release: "Hipparcos (1997); ASAS-3; TESS sectors 8 to 111; Gaia DR4"
  usage_rules: "Public data; credit the archives, ESA/Gaia/DPAC and NASA TESS"
known_check:
  date: "2026-12-23"
  sources: ["GCVS", "VSX (VizieR copy)", "IBVS", "VizieR", "Gaia DR3", "Gaia DR4", "arXiv", "Zenodo", "Crossref", "Skydex"]
  result: "Known eccentric eclipsing binary: IBVS 5681 (2006) gives 6.17848 d, V = 7.85 to 7.97 for one eclipse and 7.91 for the other, from ASAS-3 and Hipparcos; GCVS and VSX (VizieR copy) follow it. Its deeper eclipse, dated JD 2448112.955, is the one that is shallower in TESS. The turn of the orbit is known too: A&A 619, A85 (2018, arXiv:1811.08471) gives one round in 401 ± 97 years in its tables, from twelve eclipse times of 1991 to 2009 (Hipparcos and ASAS), and does not mention the depths. The star is also listed in a catalogue of eccentric binaries (J/ApJS/235/41, two times for each eclipse, class D: second eclipse constantly displaced, no turning orbit) and in a TESS search among hot stars (J/A+A/691/A242), both without a change. Gaia DR4 does not list it as an eclipsing binary and has no orbit or companion for it. Zenodo and Skydex have nothing under its names or position; a search of arXiv titles and abstracts for its names finds nothing either. We found no earlier report of the swap. Not reached: SIMBAD's list of 24 papers on the star, KWS and OMC photometry. NASA ADS full text (23 December 2026): no earlier report of this result under any of its names. Full log: findings/code/dk-pyxidis-eclipses-traded-depths/searches.json."
reported_to: "not yet"
---

## Plain-language summary

DK Pyxidis is a bright pair of hot blue stars that eclipse each other every six days; Otero et al. (2006, IBVS 5681) worked out its oval orbit. Around 1991 one of its two eclipses was about three times as deep as the other. Today that eclipse is the shallower one.

## Introduction

On an oval orbit seen slightly from above, the stars are not equally close at both eclipses, so one hides more light than the other. If the orbit's long axis turns, the two depths change in opposite directions. Such turns usually show in eclipse times. Zasche et al. (2018, A&A 619, A85) measured this star's turn that way: one round in 401 ± 97 years, without a word on depths. Here the depths show it.

## Methods

We measured each of 71 TESS eclipses against the light on both sides. We call the eclipse that is deeper today the "first"; the "second" comes 1.8 days before it. Errors include the star's own flicker, about 0.01 mag. A model of two round stars on a turning oval orbit was fitted to TESS alone, then compared with the older data.

## Results

**Hipparcos and TESS each measured both eclipses by itself, and the order is reversed.**

| Date | Telescope | First eclipse (mag) | Second eclipse (mag) |
|---|---|---|---|
| 1989-1993 | Hipparcos | 0.027 ± 0.006 | 0.098 ± 0.011 |
| 2000-2009 | ASAS-3 | 0.055 ± 0.006 | 0.089 ± 0.006 |
| Feb 2019 | TESS | 0.068 ± 0.001 | 0.053 ± 0.001 |
| Jan-Mar 2021 | TESS | 0.072 ± 0.001 | 0.052 ± 0.001 |
| Jan-Mar 2023 | TESS | 0.075 ± 0.001 | 0.049 ± 0.001 |
| Jan-Mar 2025 | TESS | 0.076 ± 0.001 | 0.045 ± 0.001 |
| Oct-Dec 2026 | TESS | 0.079 ± 0.001 | 0.042 ± 0.001 |

**The old order is secure.** Hipparcos has only three points in one second eclipse, all unflagged and 0.08 to 0.11 mag faint; none of its points outside the eclipses is more than 0.04 mag faint. In a blind search of the whole cycle, the strongest dip falls on the second eclipse and the next on the first. ASAS-3 sees the second eclipse deeper on 16 nights. The clock leaves no doubt which eclipse is which: Hipparcos sees the first within half an hour of the predicted time.

**TESS alone foretells the past.** One orbit with a fixed tilt and a turning axis fits the depths, widths and times of all TESS eclipses. For 1991 it gives 0.030 and 0.094 mag, as Hipparcos saw. For 2005 it gives 0.049 and 0.074; the second eclipse in ASAS-3 is deeper than that by 2.6 standard errors. The depths were equal around 2014. Gaia (2014-2020) agrees for the first eclipse; it met the second only at its edge.

## Discussion

**An ordinary cause.** The axis turns by 0.72 ± 0.04 degrees a year, in agreement with Zasche et al. (0.90 ± 0.22), whose orbit implies the swap too. By our estimate, tides and relativity in two B stars of about 7.5 solar masses give 0.4 to 0.9, so no third star is needed.

**What comes next.** If the tilt stays fixed, the second eclipse vanishes in the 2060s, returns after 2200, and the depths trade back around 2260. The first eclipse would have appeared only around 1960. A fit to all telescopes slightly prefers a tilt that drifts by 0.01 degrees a year; these dates could move by about 25 years.

**Limits.** All TESS depths could be about 10% larger, all by nearly the same factor, depending on how neighbouring light is subtracted. Harvard plates cannot test the years before 1955: stars this bright are overexposed and show only about a quarter of an eclipse. The masses are estimates; velocities of both stars would measure them and test the tidal rate.
