---
id: v542-lyrae-eclipses-changing
name: "V542 Lyrae (HD 176318), a naked-eye star whose main eclipse is fading while its second one grows"
short_description: "Hipparcos and TESS independently detected a naked-eye star's main eclipse, now fading while a second one grows."
claim: "Hipparcos measured the main eclipse of the known 2.91-day binary V542 Lyrae at 0.083 ± 0.005 mag in 1990-1993; TESS independently shows it at 0.051 mag in 2019 and 0.045 mag in 2024. A second eclipse grows from 0.020 to 0.023 mag in TESS; Hipparcos saw none there (0.000 ± 0.008 mag). An oval orbit whose long axis turns by about 1.7 degrees a year explains both; older spectra had already shown a turn, but a faster one."
claim_type: measurement
kind: eclipsing binary with changing eclipses
uat:
  - Eclipsing binary stars
  - Apsidal motion
  - B stars
moving: false
discoverer: "Josh Ludan (@JMRLudan), with AI agents (Claude)"
discovered_date: "2026-12-24"
viewer: data-plot
images:
  cutout: null
  fov_arcsec: 120
  survey: ps1
  figure: "findings/assets/v542-lyrae-eclipses-changing/figure.webp"
  figure_caption: "Top: both eclipses in 1990-1993 (Hipparcos, single measurements) and 2024 (TESS, mean course), on one scale; the star's own slow waves are removed. For Hipparcos, zero hours in the right panel is where the turning orbit puts the second eclipse. Bottom: depth of both eclipses since 1990 and the expectation from one turning oval orbit (lines), fitted to TESS and Hipparcos; TESS alone gives practically the same lines. The Hipparcos bars hold for one way of removing the slow waves; other ways widen them to 0.005 and 0.008 mag."
coords:
  ra_deg: 284.507908
  dec_deg: 38.266188
  epoch_mjd: null
identifiers:
  - "V542 Lyr"
  - "HD 176318"
  - "HR 7174"
  - "HIP 93104"
  - "TIC 120258315"
  - "Gaia DR4 2100107208087937152"
  - "Gaia DR3 2100107208087937152"
  - "BD+38 3373"
  - "SAO 67642"
  - "TYC 3119-2541-1"
  - "2MASS J18580189+3815582"
  - "AllWISE J185801.89+381558.3"
  - "KIC 3094033"
summary_rows:
  - label: Main eclipse
    value: "0.083 mag in 1990-1993, 0.051 in 2019, 0.045 in 2024"
    dim: "Hipparcos, then TESS. It also became 2 minutes shorter from 2019 to 2024"
  - label: Second eclipse
    value: "0.000 ± 0.008 mag in 1990-1993, 0.020 in 2019, 0.023 in 2024"
    dim: "Hipparcos, then TESS. It became 3 minutes longer from 2019 to 2024"
  - label: Period
    value: "2.91154 d"
    dim: "As in the orbit of 1971; the 5.823 d in VSX is twice the true value"
  - label: Orbit
    value: "oval (eccentricity 0.16), turning by about 1.7° a year"
    dim: "Fixed tilt of 74°; one full turn takes roughly 190 to 240 years. Older spectra gave 137 years"
  - label: Next
    value: "both eclipses equally deep around 2036"
    dim: "The main one drops below 0.01 mag around 2060, if the model holds"
viewer_data:
  export_pill: "V542 Lyrae: one eclipse fades, the other grows"
  plot:
    mode: timeseries
    title: "Depth of both eclipses since 1990"
    x_label: "Year"
    y_label: "Eclipse depth (mag, bars: 1 standard error)"
    x_min: 1988
    x_max: 2028
    y_min: -0.012
    y_max: 0.1
    legend_pos: top-right
    series:
      - label: "Hipparcos, main eclipse"
        color: "#257de0"
        style: points
        points: [[1991.4, 0.083, 0.005]]
      - label: "TESS, main eclipse"
        color: "#7db4f0"
        style: points
        points: [[2019.6, 0.0511, 0.0003], [2020.5, 0.0496, 0.0003], [2021.6, 0.0485, 0.0003], [2022.5, 0.0476, 0.0003], [2024.5, 0.0446, 0.0003]]
      - label: "Hipparcos, second eclipse (not seen)"
        color: "#191919"
        style: points
        points: [[1991.4, 0.0, 0.008]]
      - label: "TESS, second eclipse"
        color: "#f47230"
        style: points
        points: [[2019.6, 0.0195, 0.0003], [2020.5, 0.0202, 0.0003], [2021.6, 0.0211, 0.0003], [2022.5, 0.0218, 0.0003], [2024.5, 0.0231, 0.0003]]
reproduce:
  command: "python3 findings/code/v542-lyrae-eclipses-changing/verify.py"
  files:
    - path: findings/code/v542-lyrae-eclipses-changing/verify.py
      label: "Recomputes the quoted depths, lengths and comparisons from the tables here (standard library, a few seconds)"
    - path: findings/code/v542-lyrae-eclipses-changing/depths.csv
      label: "Depth of both eclipses per date and telescope"
    - path: findings/code/v542-lyrae-eclipses-changing/hipparcos.csv
      label: "All 128 Hipparcos measurements with flags, place in the orbit and predictions"
    - path: findings/code/v542-lyrae-eclipses-changing/tess_eclipses.csv
      label: "Both eclipses in eight TESS sectors: depth, middle, length, odd and even"
    - path: findings/code/v542-lyrae-eclipses-changing/tess_profiles.csv
      label: "Mean course of both eclipses in each TESS sector, with the model"
    - path: findings/code/v542-lyrae-eclipses-changing/turning_orbit_model.csv
      label: "Depths expected from the turning orbit, 1950 to 2100"
    - path: findings/code/v542-lyrae-eclipses-changing/eclipse_model.py
      label: "The model of two round stars on a turning oval orbit (needs numpy)"
    - path: findings/code/v542-lyrae-eclipses-changing/searches.json
      label: "Log of the catalogue and literature searches"
    - path: findings/code/v542-lyrae-eclipses-changing/README.md
      label: "Data, method and limits in more detail"
  data_inputs: "Hipparcos and Tycho epoch photometry (ESA 1997); TESS 2-minute light curves (SPOC) and full-frame images (TESScut), sectors 14, 26, 40, 41, 53, 54, 80 and 81; spectroscopic orbit from SB9 (Gorza 1971); older turning rate from Bulut & Demircan (2007, J/MNRAS/378/179); DASCH DR7 (Harvard plates)"
credit:
  observed_by: "ESA Hipparcos; NASA TESS"
  measured_by: "Josh Ludan, with AI agents (Claude), from public data"
  found_by: "Spectroscopic orbits: P. Bacchus (1950), D. P. Hube (1970), W. L. Gorza (1971). Turn of the axis, from spectra: D. G. Monet (1980), as listed by Bulut & Demircan (2007). Eclipses: Hipparcos catalogue (ESA 1997). Changing eclipses: Josh Ludan, with AI agents (Claude)"
data:
  survey: "Hipparcos; TESS"
  release: "Hipparcos catalogue (I/239); TESS sectors 14 to 81"
  usage_rules: "Public data; credit ESA Hipparcos, NASA TESS/MAST, SB9, DASCH and VizieR"
known_check:
  date: "2026-12-23"
  sources: ["VSX", "GCVS", "Hipparcos", "SB9", "Catalogue of eccentric eclipsing binaries", "Bright Star Catalogue", "WDS", "VizieR", "Gaia DR4", "arXiv", "Crossref", "Zenodo", "Skydex"]
  result: "Known spectroscopic binary (Bacchus 1950, Ann. Astrophys. 13, 89; Hube 1970, JRASC 64, 98; Gorza 1971, JRASC 65, 277; in SB9: 2.9116 d, eccentricity 0.17, axis at 92.5°) and eclipsing binary (Hipparcos; VSX (VizieR copy): EA, 5.823 d, twice the true period). A turn of the axis is known from spectra: the notes of SB9 say that Gorza found it possible, and the catalogue of eccentric eclipsing binaries (Bulut & Demircan 2007, J/MNRAS/378/179) lists a lap of 137 ± 2 years after Monet (1980, ApJ 237, 513). TESS lists give 2.911 d and two eclipses (J/ApJS/258/16, J/A+A/652/A120, J/A+A/691/A242) without a remark on a change. Gaia DR4 lists it as variable, but not among its eclipsing binaries, orbits or companions (RUWE 0.94). arXiv, Zenodo (including 25292580, 25451082 and 25013090) and Skydex give nothing on this star. We found no earlier report of changing eclipses. NASA ADS full text (23 December 2026): no earlier report of this result under any of its names. Not reached: SIMBAD and its list of papers, the texts of the papers of 1950 to 1980, KWS, single Gaia measurements. Full log: findings/code/v542-lyrae-eclipses-changing/searches.json."
reported_to: "not yet"
---

## Plain-language summary

V542 Lyrae, a star of magnitude 5.9 just visible to the naked eye under a dark sky, has been known as a close pair since at least 1950 (Bacchus, Ann. Astrophys. 13, 89), and Hipparcos found that the pair eclipses. One of its two eclipses is now fading while the other grows, because the pair's oval orbit slowly swings around.

## Introduction

In an oval orbit the two eclipses happen at different distances between the stars. If the orbit's long axis turns, the depths of both eclipses change. Spectra of V542 Lyrae had already shown such a turn, one lap in 137 years (Bulut & Demircan 2007, MNRAS 378, 179, after Monet 1980, ApJ 237, 513). We found no earlier report that its eclipses change.

## Methods

We measured 133 single eclipses in eight TESS sectors, after removing the star's own small pulsations, and fitted a model of two round stars on a turning oval orbit. That model, fitted to TESS alone, was then compared with the 123 usable Hipparcos measurements.

## Results

**Hipparcos and TESS each measured the main eclipse. It has lost almost half of its depth.**

| Date | Telescope | Main eclipse (mag) | Second eclipse (mag) |
|---|---|---|---|
| 1990-1993 | Hipparcos | 0.083 ± 0.005 | 0.000 ± 0.008 |
| 2019 | TESS | 0.0511 ± 0.0003 | 0.0195 ± 0.0003 |
| 2020 | TESS | 0.0496 ± 0.0003 | 0.0202 ± 0.0003 |
| 2021 | TESS | 0.0485 ± 0.0003 | 0.0211 ± 0.0003 |
| 2022 | TESS | 0.0476 ± 0.0003 | 0.0218 ± 0.0003 |
| 2024 | TESS | 0.0446 ± 0.0003 | 0.0231 ± 0.0003 |

**TESS alone shows the trade.** From 2019 to 2024 the main eclipse also became 2 minutes shorter and the second one 3 minutes longer. Stray light would change both depths by the same share and no length.

**The past fits.** Traced back to 1991, the TESS model gives 0.082 and 0.005 mag, matching Hipparcos (chi-square 101 for 123 points; 276 if the eclipses had stayed as in 2022).

**The period is 2.9115 days,** as in the orbit of 1971. VSX lists twice that, but then each orbit would hold four eclipses.

## Discussion

**One orbit explains the eclipses:** eccentricity 0.16, a fixed tilt, and a long axis turning by about 1.7° a year (uncertain by about 0.2°). The 1971 orbit (Gorza, JRASC 65, 277) gives an eccentricity of 0.17 and an axis angle of 92.5°, which our model reaches around 1971. Tides between two such stars, helped by their spin, can drive this turn; no third star is needed, and none is known within an arcsecond.

**The older rate does not fit.** A lap in 137 years means 2.6° a year; TESS and Hipparcos both fit clearly worse with it. The catalogue that lists it also gives an angle of 15° for 1941, where our steady turn gives about 42°. We can't explain that gap.

**The companion shines.** The Bright Star Catalogue noted that it "may be neutron star". Its eclipse shows that it gives roughly a tenth of the light: an ordinary, smaller star.

**Limits.** The missing second eclipse of 1991 rests on seven measurements in two eclipses, none at its very middle; a very shallow one, as the model expects, stays possible. Harvard plates overexpose the star and settle nothing: there the equally bright WW Aurigae shows only about a sixth of its true eclipse depth.

**What comes next.** Both eclipses should be equally deep, about 0.03 mag, around 2036; around 2060 the main one should drop below 0.01 mag. New spectra would decide between the two rates: for 2027 ours puts the axis near 185°, the older one near 240°.
