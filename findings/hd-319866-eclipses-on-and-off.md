---
id: hd-319866-eclipses-on-and-off
name: "HD 319866 (TIC 163091620), a known binary whose eclipses switched on, off and on again"
short_description: "Harvard plates and TESS independently detected a known star pair's eclipses, which had vanished in between."
claim: "Harvard plates show the known 1.444-day binary HD 319866 without visible eclipses from 1889 to 1926 (at most about 10% of the light), then losing 48% of its light around 1940; Bamberg plates still show eclipses in 1963-1967. None are seen in ASAS-3 from 2001 to 2009 (at most about 7%), nor on the few Harvard plates of 1981-1989 (at most about 25%). Gaia shows them again from March 2015, and TESS independently shows them deep since 2019 (32 to 41%), with the same period; a third star turning the orbit could do this, but none is shown."
claim_type: measurement
kind: eclipsing binary whose eclipses stop and return
uat:
  - Eclipsing binary stars
  - Detached binary stars
moving: false
discoverer: "Josh Ludan (@JMRLudan), with AI agents (Claude)"
discovered_date: "2026-12-23"
viewer: data-plot
images:
  cutout: null
  fov_arcsec: 120
  survey: dss
  figure: "findings/assets/hd-319866-eclipses-on-and-off/figure.webp"
  figure_caption: "Top: light lost at mid-eclipse since 1889. Gaia's triangles show the second eclipse as measured, 0.2 and 0.3 hours from its middle. The point of 1970 is one night. Bottom: brightness around the main eclipse in four eras, on one scale; five plate measurements lie outside the panels. The plates are drawn 3.1 hours later than on the clock of TESS. In the quiet years the true clock is unknown: 1889-1926 is drawn on that of the 1940s, ASAS-3 on that of TESS."
coords:
  ra_deg: 262.523623
  dec_deg: -33.915902
  epoch_mjd: null
identifiers:
  - "HD 319866"
  - "ASASSN-V J173005.67-335457.2"
  - "TIC 163091620"
  - "Gaia DR4 5975971350526917376"
  - "Gaia DR3 5975971350526917376"
  - "TYC 7383-394-1"
  - "2MASS J17300566-3354571"
  - "UCAC4 281-119870"
summary_rows:
  - label: Eclipses seen
    value: "about 1930 to 1967, and since 2015"
    dim: "Harvard and Bamberg plates; Gaia and TESS. One night in 1970 suggests they still went on"
  - label: None seen
    value: "1889-1926, 1981-1989, 2001-2009"
    dim: "Harvard plates, then ASAS-3; the plates of 1981-1989 are few. No data from 1990 to 2000"
  - label: Main eclipse
    value: "48% of the light around 1940, 41% in 2021"
    dim: "Blue plates against red light in TESS: not necessarily two different peaks"
  - label: Period
    value: "1.444210 d in both seasons"
    dim: "The old eclipses come 3.1 hours early on today's clock"
  - label: Cause
    value: "not settled"
    dim: "Probably a turning orbit; a third star is not shown"
viewer_data:
  export_pill: "HD 319866: eclipses that switched on, off and on again"
  plot:
    mode: timeseries
    title: "Light lost at mid-eclipse since 1889"
    x_label: "Year"
    y_label: "Light lost (%, bars: 1 standard error)"
    x_min: 1886
    x_max: 2030
    y_min: -8
    y_max: 60
    legend_pos: top-left
    series:
      - label: "Harvard plates, main eclipse"
        color: "#257de0"
        style: points
        points: [[1900.5, 2.2, 2.5], [1919.0, 3.4, 3.1], [1929.0, 13.4, 7.4], [1934.0, 22.9, 2.8], [1940.0, 47.7, 1.3], [1946.5, 35.7, 3.0], [1952.0, 28.9, 5.6], [1970.5, 38.2, 8.4], [1985.5, 1.6, 5.4]]
      - label: "Bamberg plates, main eclipse"
        color: "#7db4f0"
        style: points
        points: [[1965.5, 41.1, 4.6]]
      - label: "ASAS-3, main eclipse"
        color: "#f47230"
        style: points
        points: [[2003.0, 1.5, 1.5], [2007.5, 4.7, 1.5]]
      - label: "Gaia, second eclipse"
        color: "#191919"
        style: points
        points: [[2015.2, 11.1, 0.9], [2016.2, 13.6, 0.8]]
      - label: "TESS, main eclipse"
        color: "#00b894"
        style: points
        points: [[2019.4, 31.9, 1.9], [2021.4, 40.8, 1.6], [2023.5, 41.3, 1.6], [2025.3, 40.3, 1.6], [2025.4, 40.2, 1.7], [2025.5, 39.5, 1.7]]
reproduce:
  command: "python3 findings/code/hd-319866-eclipses-on-and-off/verify.py"
  files:
    - path: findings/code/hd-319866-eclipses-on-and-off/verify.py
      label: "Recomputes the quoted numbers from the tables here (standard library, under a minute)"
    - path: findings/code/hd-319866-eclipses-on-and-off/depth_per_era.csv
      label: "Depth of both eclipses for every source and era, with errors, counts and limits"
    - path: findings/code/hd-319866-eclipses-on-and-off/plates.csv
      label: "Brightness on 1,947 Harvard and Bamberg plates, 1889 to 1989"
    - path: findings/code/hd-319866-eclipses-on-and-off/asas3.csv
      label: "Brightness in ASAS-3, 2001 to 2009"
    - path: findings/code/hd-319866-eclipses-on-and-off/gaia_dr4.csv
      label: "Brightness in Gaia DR4, three colours, 2014 to 2019"
    - path: findings/code/hd-319866-eclipses-on-and-off/tess_light_curve.csv
      label: "TESS brightness, six sectors, 2019 to 2025"
    - path: findings/code/hd-319866-eclipses-on-and-off/tess_eclipse_times.csv
      label: "Time and depth of every eclipse in TESS"
    - path: findings/code/hd-319866-eclipses-on-and-off/searches.json
      label: "Log of the catalogue and literature searches"
    - path: findings/code/hd-319866-eclipses-on-and-off/README.md
      label: "Data, method, limits and the next eclipses"
  data_inputs: "DASCH DR7 (Harvard plates); APPLAUSE DR4 (Bamberg southern patrol plates); ASAS-3; Gaia DR4 epoch photometry; TESS full-frame images, sectors 12, 39, 66, 91, 92 and 93 (TESScut); VSX"
credit:
  observed_by: "Harvard College Observatory (DASCH); Dr. Karl Remeis Observatory Bamberg, southern sky patrol (APPLAUSE); ASAS; ESA Gaia; NASA TESS"
  measured_by: "Josh Ludan, with AI agents (Claude), from public data"
  found_by: "Binary: ASAS-SN survey, listed in the AAVSO variable star index VSX. Eclipses that stop and return: Josh Ludan, with AI agents (Claude)"
data:
  survey: "DASCH; APPLAUSE; ASAS-3; Gaia; TESS"
  release: "DASCH DR7; APPLAUSE DR4; ASAS-3 to 2009; Gaia DR4; TESS sectors 12 to 93"
  usage_rules: "Public data; credit DASCH, APPLAUSE, ASAS, ESA/Gaia/DPAC, NASA TESS and AAVSO VSX"
known_check:
  date: "2026-12-23"
  sources: ["SIMBAD", "VSX", "VizieR", "Gaia DR3", "Gaia DR4", "NASA ADS", "arXiv", "Zenodo", "Skydex"]
  result: "Known eclipsing binary (VSX and ASAS-SN: type EA, 1.4442 d; Gaia DR3 and DR4: eclipsing binary with the same period). An older ASAS-SN list (II/366) calls it an uncertain rotating star of 0.21 mag amplitude, without a period. SIMBAD lists four papers, all catalogues. ADS full text, arXiv, Zenodo and Skydex give nothing under its names and numbers. Gaia DR4 lists no third star. It is not among the seven binaries with changing eclipse depth of AJ 170, 331. We found no earlier report that its eclipses change or stop. Not reached: light curves of ASAS-SN, KELT, SuperWASP, INTEGRAL-OMC and the Bochum survey, which could date the return more closely. Full log: findings/code/hd-319866-eclipses-on-and-off/searches.json."
reported_to: "not yet"
---

## Plain-language summary

HD 319866 is a known eclipsing binary, found by the ASAS-SN survey: two hot stars that circle each other every 1.44 days and block each other's light in turn. We find that these eclipses switch on and off: none seen until the 1920s, deep ones for about four decades, none seen in the 1980s and 2000s, and deep ones again today.

## Introduction

If the orbit of a close pair slowly turns, its eclipses can stop and return. The best-known star that has done this is V907 Scorpii (Lacy et al. 1999, AJ 117, 541, "A Remarkable Binary Star Whose Eclipses Turn On and Off and On and Off"; Zasche et al. 2023, AJ 165, 81). There a third star turns the orbit, once in about 64 years.

## Methods

We measured both eclipses on Harvard plates, plates of the Bamberg southern patrol, in ASAS-3, Gaia DR4 and TESS, with the eclipse shape taken from TESS. Plate errors are the scatter at other times of the orbit. A blind search of the Harvard plates finds the same period as TESS, but the old eclipses come 3.1 hours early on today's clock. For the quiet eras we therefore allowed any clock, and also counted faint points without one.

## Results

**Harvard plates alone show the eclipses start. ASAS-3 shows them gone, TESS shows them back.** Sharp Harvard plates alone agree: at most 0.11 mag in 1889-1926, about 0.8 mag in 1936-1944.

| Years | Source | Main eclipse (mag) | Second eclipse (mag) | Points near main eclipse |
|---|---|---|---|---|
| 1889-1926 | Harvard | 0.03 ± 0.02 | 0.03 ± 0.02 | 25 |
| 1932-1936 | Harvard | 0.28 ± 0.04 | 0.18 ± 0.05 | 7 |
| 1936-1944 | Harvard | 0.70 ± 0.03 | 0.35 ± 0.03 | 24 |
| 1944-1954 | Harvard | 0.46 ± 0.04 | 0.27 ± 0.03 | 24 |
| 1963-1967 | Bamberg | 0.57 ± 0.09 | 0.19 ± 0.08 | 7 |
| 1981-1989 | Harvard | 0.02 ± 0.06 | -0.04 ± 0.06 | 6 |
| 2001-2009 | ASAS-3 | 0.04 ± 0.01 | 0.00 ± 0.01 | 24 |
| 2015-2016 | Gaia DR4 | | at least 0.13, then 0.16 | |
| 2019 | TESS | 0.42 ± 0.03 | 0.27 ± 0.02 | all |
| 2021-2025 | TESS | 0.55 to 0.58 | 0.34 to 0.35 | all |

**The count without a clock agrees.** Eclipses as deep as today's would leave 72 to 104 clearly faint points in ASAS-3; there are 2. On Harvard plates of 1889-1926 they would leave 46 to 71; there are 19, and 10 are too bright by as much.

**Gaia caught the return:** its second eclipse deepened from 2015 to 2016, and TESS saw it deepen further until 2021. The star itself is eclipsed: it is the brightest within 5 arcminutes, and in TESS the light goes missing within 5 arcseconds of it.

## Discussion

**Limits.** Nothing covers 1990 to 2000. "None seen" excludes, on any clock, main eclipses that take more than about 10% (1889-1926), 25% (1981-1989) and 7% (2001-2009) of the light. The plates of the 1980s are few, so ASAS-3 carries the second quiet phase. After 1954 the old season rests on seven Bamberg plates, one of which disagrees, and on one Harvard night in 1970. Plates record blue light and TESS red, so 0.70 and 0.57 mag need not be two different peaks.

**The cause is not settled.** A third star is our inference. Gaia DR4 shows no sign of one, and the TESS eclipses keep time within about two minutes. The 3.1 hours would be natural for a turning orbit: we then see the eclipse at another point of it, and in a simple model shifts of hours are normal. That proves nothing. Added light cannot have hidden the eclipses: the star's normal brightness on the plates stayed within about 0.1 mag. The two seasons begin roughly 75 to 90 years apart; this is an estimate, not a measured cycle.

At magnitude 11.7 the star suits small telescopes and returns to the morning sky around February 2027 (next eclipses in the README). Its velocity, followed over one season, could reveal a third star.
