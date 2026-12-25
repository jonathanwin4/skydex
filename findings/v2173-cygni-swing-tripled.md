---
id: v2173-cygni-swing-tripled
name: "V2173 Cygni (HD 208727), a known pair of touching stars whose light swing has tripled since 1991"
short_description: "Hipparcos and TESS independently detected a touching star pair's light swing: it has tripled since 1991 and still grows."
claim: "Hipparcos (1989-1993) shows the 7.6-hour wave of the known close pair V2173 Cygni with a swing of 0.042 ± 0.002 mag; TESS independently shows 0.121 mag in 2019 and 0.133 mag in 2024 (± 0.003 mag). Gaia sees it grow between 2014 and 2020, and two published ground-based values of 2000-2004 fall in between. A pair that steadily tilts towards edge-on fits all of them; the third star that could tilt it is not shown."
claim_type: measurement
kind: contact binary with a growing brightness swing
uat:
  - Contact binary stars
  - Ellipsoidal variable stars
moving: false
discoverer: "Josh Ludan (@JMRLudan), with AI agents (Claude)"
discovered_date: "2026-12-24"
viewer: data-plot
images:
  cutout: null
  fov_arcsec: 120
  survey: ps1
  figure: "findings/assets/v2173-cygni-swing-tripled/figure.webp"
  figure_caption: "Top: brightness over one and a half turns of the pair, in 1989-1993 and in October 2024, on one scale (blue line: smooth fit). Bottom: height of the 7.6-hour wave since 1991; upright bars are 1 standard error, level bars the years covered, black squares published values. Grey: simple rule for a pair that tilts by 0.8 degrees a year. The whole range in the top panel is slightly larger than the wave, because the dips are pointed."
coords:
  ra_deg: 329.259270
  dec_deg: 48.668568
  epoch_mjd: null
identifiers:
  - "V2173 Cyg"
  - "HD 208727"
  - "HR 8377"
  - "HIP 108348"
  - "BD+47 3618"
  - "SAO 51477"
  - "TYC 3609-2650-1"
  - "TIC 371066950"
  - "Gaia DR4 1976448708737194112"
  - "Gaia DR3 1976448708737194112"
  - "2MASS J21570221+4840069"
  - "AllWISE J215702.21+484006.8"
summary_rows:
  - label: Then
    value: "0.042 ± 0.002 mag in 1989-1993"
    dim: "Hipparcos; its star mapper Tycho gives 0.040 ± 0.006"
  - label: In between
    value: "0.060 in 2000, 0.069 in 2001-2004, 0.109 and 0.117 in 2014-2020"
    dim: "Published ground-based photometry; Gaia"
  - label: Now
    value: "0.121 in 2019, 0.133 in 2024"
    dim: "TESS, ± 0.003 mag; the whole range is 0.150 mag"
  - label: The pair
    value: "one turn in 0.63134 d"
    dim: "Hot stars (B8), magnitude 6.5, about 340 pc"
  - label: Cause
    value: "not settled"
    dim: "Probably a tilting orbit; a third star close enough to do it is not shown"
viewer_data:
  export_pill: "V2173 Cygni: a light swing that has tripled"
  plot:
    mode: timeseries
    title: "Height of the 7.6-hour wave since 1991"
    x_label: "Year"
    y_label: "Swing (mag, bars: 1 standard error)"
    x_min: 1987
    x_max: 2030
    y_min: 0
    y_max: 0.16
    legend_pos: top-left
    series:
      - label: "Hipparcos"
        color: "#257de0"
        style: points
        points: [[1991.2, 0.042, 0.002]]
      - label: "Tycho (same satellite)"
        color: "#7db4f0"
        style: points
        points: [[1991.0, 0.040, 0.006]]
      - label: "Published, from the ground"
        color: "#191919"
        style: points
        points: [[2000.8, 0.060, 0.002], [2002.9, 0.069, 0.001]]
      - label: "Gaia"
        color: "#00b894"
        style: points
        points: [[2015.9, 0.109, 0.002], [2018.8, 0.117, 0.002]]
      - label: "TESS"
        color: "#f47230"
        style: points
        points: [[2019.73, 0.121, 0.003], [2022.79, 0.128, 0.003], [2024.23, 0.131, 0.003], [2024.75, 0.133, 0.003]]
reproduce:
  command: "python3 findings/code/v2173-cygni-swing-tripled/verify.py"
  files:
    - path: findings/code/v2173-cygni-swing-tripled/verify.py
      label: "Recomputes the quoted numbers from the tables here (standard library, a few seconds)"
    - path: findings/code/v2173-cygni-swing-tripled/wave_height.csv
      label: "The swing in every data set, with errors"
    - path: findings/code/v2173-cygni-swing-tripled/hipparcos.csv
      label: "Hipparcos brightness, 1989 to 1993"
    - path: findings/code/v2173-cygni-swing-tripled/tycho.csv
      label: "Tycho brightness in two colours, 1989 to 1993"
    - path: findings/code/v2173-cygni-swing-tripled/published.csv
      label: "Amplitudes printed in two papers, 2000 to 2004"
    - path: findings/code/v2173-cygni-swing-tripled/gaia.csv
      label: "Gaia DR4 brightness, 2014 to 2020"
    - path: findings/code/v2173-cygni-swing-tripled/tess.csv
      label: "TESS brightness, six sectors, 2019 to 2024"
    - path: findings/code/v2173-cygni-swing-tripled/control_stars.csv
      label: "Four other binaries in the same TESS sectors"
    - path: findings/code/v2173-cygni-swing-tripled/minimum_times.csv
      label: "Times of minimum against a steady clock"
    - path: findings/code/v2173-cygni-swing-tripled/third_star.py
      label: "Test for a third star: dip times of TESS, rivals and shuffles, 19 other binaries, velocities of Gaia (needs numpy)"
    - path: findings/code/v2173-cygni-swing-tripled/dip_times.csv
      label: "TESS dip times every 3.2 days, seconds late or early, with the 86-day orbit"
    - path: findings/code/v2173-cygni-swing-tripled/control_dip_times.csv
      label: "The same for 19 other binaries nearby"
    - path: findings/code/v2173-cygni-swing-tripled/gaia_velocities.csv
      label: "Gaia DR4 velocities and line widths, 62 visits, 2014 to 2020"
    - path: findings/code/v2173-cygni-swing-tripled/tilt_model.csv
      label: "Swings expected from a steadily tilting pair, 1988 to 2040"
    - path: findings/code/v2173-cygni-swing-tripled/contact_model.py
      label: "Model of two touching stars: swing for every tilt (needs numpy and scipy)"
    - path: findings/code/v2173-cygni-swing-tripled/gaia_dr4_values.csv
      label: "Values listed in the tables of Gaia DR4"
    - path: findings/code/v2173-cygni-swing-tripled/searches.json
      label: "Log of the catalogue and literature searches"
    - path: findings/code/v2173-cygni-swing-tripled/README.md
      label: "Data, method and limits in more detail"
  data_inputs: "Hipparcos and Tycho epoch photometry (ESA 1997); Gaia DR4 epoch photometry and velocities; TESS 2-minute light curves, sectors 16, 57, 76, 77, 83 and 84; published amplitudes (A&A 388, L37; A&A 463, 243)"
credit:
  observed_by: "ESA Hipparcos; ESA Gaia; NASA TESS; University of Vienna automatic telescope in Arizona and the Mercator telescope (published amplitudes)"
  measured_by: "Josh Ludan, with AI agents (Claude), from public data"
  found_by: "Variable star: Hipparcos (ESA 1997). Close pair: P. De Cat and co-authors (2005, 2007). Growing swing: Josh Ludan, with AI agents (Claude)"
data:
  survey: "Hipparcos; Gaia; TESS"
  release: "Hipparcos and Tycho catalogues 1997; Gaia DR4; TESS sectors 16, 57, 76, 77, 83 and 84"
  usage_rules: "Public data; credit ESA Hipparcos, ESA/Gaia/DPAC and NASA TESS"
known_check:
  date: "2026-12-23"
  sources: ["A&A 388, L37", "A&A 463, 243", "VSX (VizieR copy)", "GCVS", "VizieR", "Gaia DR4", "arXiv", "Zenodo", "Skydex"]
  result: "Known variable since Hipparcos and known close pair since 2005 (arXiv:astro-ph/0511209; A&A 463, 243). VSX (VizieR copy) and GCVS still list it as a pulsating star with half the period; TESS catalogues list it as an eclipsing or contact binary (J/ApJS/258/16, J/AJ/167/192), Gaia DR4 as an eclipsing binary. Two papers print a swing larger than that of Hipparcos beside the Hipparcos value (A&A 388, L37: amplitude 30 against 21.8 mmag; A&A 463, 243: 34.6 against 21.4 mmag) without a remark on a change. We found no earlier report that the swing grows, or of a third star close to the pair. arXiv, Zenodo and Skydex (by position) give nothing on it. NASA ADS full text (23 December 2026): no earlier report of this result under any of its names. Not reached: SIMBAD, AAVSO web pages, the MASCARA light curve of 2015-2017 (J/A+A/617/A32). Full log: findings/code/v2173-cygni-swing-tripled/searches.json."
reported_to: "not yet"
---

## Plain-language summary

V2173 Cygni, a hot star of magnitude 6.5, was recognised by De Cat et al. (2005, arXiv:astro-ph/0511209) as two stars so close that they pull each other out of round. Its light swings twice in each 15-hour turn, and this swing has tripled since 1991: we are probably watching the pair tilt towards edge-on.

## Introduction

An oval pair swings most when seen edge-on and hardly at all from above. A third star can tilt a pair within decades, so that eclipses come and go, as in V907 Scorpii (Lacy et al. 1999, AJ 117, 541). Two papers print a larger swing for V2173 Cygni than Hipparcos saw, without a remark on a change (Kallinger et al. 2002, A&A 388, L37; De Cat et al. 2007, A&A 463, 243). We found no earlier report of one.

## Methods

We fitted the 7.6-hour wave in the same way to the public light curves of Hipparcos, its star mapper Tycho, Gaia and TESS. Errors come from redrawing whole visits and, for TESS, from four other binaries.

## Results

**Hipparcos and TESS each show the wave by themselves, three times higher now.**

| Date | Telescope | Swing (mag) |
|---|---|---|
| 1989-1993 | Hipparcos | 0.042 ± 0.002 |
| 1989-1993 | Tycho (same satellite) | 0.040 ± 0.006 |
| October 2000 | Vienna telescope in Arizona (published) | 0.060 |
| 2001-2004 | Mercator (published) | 0.069 ± 0.001 |
| 2014-2017 | Gaia | 0.109 ± 0.002 |
| 2017-2020 | Gaia | 0.117 ± 0.002 |
| September 2019 | TESS | 0.121 ± 0.003 |
| October 2022 | TESS | 0.128 ± 0.003 |
| March 2024 | TESS | 0.131 ± 0.003 |
| September-October 2024 | TESS | 0.133 ± 0.003 |

**It grows inside single telescopes too:** by 10% in TESS, where the four other binaries rise by only 1 to 3%, and by 3 to 4 standard errors in Gaia. Colour is not the reason: Mercator found the same swing in seven colours.

**The dips also became more pointed,** as expected from a tilting pair. Another star's light, fading since 1991, would leave their shape alone and have made the star 1.2 mag brighter then; the average brightness changed by less than 0.1 mag.

## Discussion

**A steady tilt fits all values:** about 0.8 degrees a year (0.6 to 1.1) in a simple rule, 0.5 to 0.7 in our models of touching stars. These put the pair at 22 to 38 degrees in 1991 (0 is seen from above) and 39 to 62 degrees today; Gaia DR4 lists 57 ± 2 degrees from an automatic model. At this pace the swing reaches about 0.145 mag in 2030.

**The cause is open.** Against today's clock the dips of 1990-1993 came two to three hours early, and the star's path across the sky is bent (Kervella et al. 2022, A&A 657, A7). Both hint at a distant third star, but with an orbit of decades it would need roughly a million years to tilt the pair. Only a star with an orbit of months could do it so fast. TESS gives an unconfirmed hint of one: its dips run up to 1.6 minutes early and late, as an orbit of 86 days would make them. Against it speak Gaia's 62 velocities: with this period they swing by at most about ± 2 km/s, where the orbit demands ± 27.

**Limits.** The early value rests on one satellite, though on two detectors. Data are missing for 1993-2000 and 2004-2014. All angles depend on the model: if a third star gives half of the light or more, they grow by 10 to 30 degrees, and the pointed dips fit better.

Spectra over three months would weigh both stars and settle whether a third one circles them.
