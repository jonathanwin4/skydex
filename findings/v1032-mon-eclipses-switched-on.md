---
id: v1032-mon-eclipses-switched-on
name: "V1032 Monocerotis (TYC 5378-1590-1), a known binary whose deep eclipses appeared after 1954 and are fading again"
short_description: "TESS and Gaia independently detected a known double star's eclipses fading; plates before 1955 show none this deep."
claim: "TESS shows both eclipses of the known 3.73-day eclipsing binary V1032 Monocerotis shrinking from 2018 to 2026, the main one from 0.39 to 0.24 mag, and getting shorter; Gaia independently shows the second one shrinking, from 0.46 mag in 2015 (one measurement) to 0.39 mag in 2018 (two). Harvard plates of 1888-1954 show no eclipse as deep as today's at the predicted times, while ASAS-3 saw about 0.6 mag in 2001-2009; eclipses shallower than about 0.2 mag are not excluded. The orbit is probably tipping; a close third star could do that, but none is shown."
claim_type: measurement
kind: eclipsing binary with changing eclipses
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
  survey: ps1
  figure: "findings/assets/v1032-mon-eclipses-switched-on/figure.webp"
  figure_caption: "Top: depth of the main eclipse since 1888; orange and green points are single measurements, and plate bars include 0.04 mag for faults of single plates. Grey: one steadily tipping orbit in visible light, dashed as TESS sees it (redder, with neighbours' light). Bottom: the main eclipse then (dark blue: sharp plates) and now; three plate points lie outside the panel."
coords:
  ra_deg: 101.433141
  dec_deg: -8.843198
  epoch_mjd: null
identifiers:
  - "V1032 Mon"
  - "TYC 5378-1590-1"
  - "TIC 120023539"
  - "Gaia DR4 3098543961740082688"
  - "Gaia DR3 3098543961740082688"
  - "2MASS J06454395-0850355"
  - "AllWISE J064543.95-085035.5"
  - "GSC 05378-01590"
  - "UCAC4 406-017746"
summary_rows:
  - label: TESS
    value: "0.39 mag in 2018, 0.36 in 2021, 0.27 in 2025, 0.24 in 2026"
    dim: "Main eclipse; it also became about 15 minutes shorter"
  - label: Gaia
    value: "0.46 mag in 2015, 0.39 and 0.40 in 2018"
    dim: "Second eclipse, three single measurements near its middle"
  - label: ASAS-3
    value: "about 0.6 mag in 2001-2009"
    dim: "Main eclipse; single measurements near its middle: 0.56 to 0.79"
  - label: Harvard plates
    value: "-0.01 ± 0.04 mag in 1888-1954"
    dim: "Main eclipse at the predicted times: 90 plates, 72 eclipses; the 30 sharp plates alone give 0.00 ± 0.05"
  - label: Cause
    value: "not settled"
    dim: "Probably a tipping orbit; a close third star is not shown"
viewer_data:
  export_pill: "V1032 Mon: deep eclipses that appeared after 1954 and are fading again"
  plot:
    mode: timeseries
    title: "Depth of the main eclipse since 1888"
    x_label: "Year"
    y_label: "Depth (mag, bars: 1 standard error)"
    x_min: 1885
    x_max: 2032
    y_min: -0.15
    y_max: 0.9
    legend_pos: top-left
    series:
      - label: "Harvard plates"
        color: "#257de0"
        style: points
        points: [[1900, -0.002, 0.046], [1919, -0.029, 0.058], [1930, -0.028, 0.065], [1938.5, 0.001, 0.07], [1949, 0.009, 0.044], [1981.5, 0.189, 0.106]]
      - label: "Bamberg and Harvard plates"
        color: "#338ced"
        style: points
        points: [[1966.5, 0.115, 0.095]]
      - label: "ASAS-3 (single measurements)"
        color: "#f47230"
        style: points
        points: [[2001.9, 0.56, 0.04], [2002.97, 0.66, 0.04], [2009.23, 0.79, 0.04]]
      - label: "Gaia"
        color: "#00b894"
        style: points
        points: [[2017.85, 0.47, 0.02]]
      - label: "TESS"
        color: "#191919"
        style: points
        points: [[2018.99, 0.392, 0.012], [2021.0, 0.357, 0.011], [2025.0, 0.273, 0.008], [2026.93, 0.235, 0.007]]
reproduce:
  command: "python3 findings/code/v1032-mon-eclipses-switched-on/verify.py"
  files:
    - path: findings/code/v1032-mon-eclipses-switched-on/verify.py
      label: "Recomputes the quoted depths and limits from the tables here (standard library, under a minute)"
    - path: findings/code/v1032-mon-eclipses-switched-on/depth_per_era.csv
      label: "Depth of both eclipses for every instrument and era, with errors and limits"
    - path: findings/code/v1032-mon-eclipses-switched-on/plates.csv
      label: "Brightness on 2,300 Harvard, Bamberg and Hamburg plates, 1888 to 1989"
    - path: findings/code/v1032-mon-eclipses-switched-on/asas3.csv
      label: "ASAS-3 brightness, 2000 to 2009"
    - path: findings/code/v1032-mon-eclipses-switched-on/gaia.csv
      label: "Gaia DR4 brightness, 2014 to 2020"
    - path: findings/code/v1032-mon-eclipses-switched-on/tess.csv
      label: "TESS brightness near both eclipses, four sectors, two apertures"
    - path: findings/code/v1032-mon-eclipses-switched-on/eclipse_times.csv
      label: "Eclipse times: published (1999 to 2017) and TESS"
    - path: findings/code/v1032-mon-eclipses-switched-on/tilt_per_dataset.csv
      label: "Tilt of the orbit that each data set asks for"
    - path: findings/code/v1032-mon-eclipses-switched-on/tipping_model.csv
      label: "Depths expected from one steadily tipping orbit, 1885 to 2055"
    - path: findings/code/v1032-mon-eclipses-switched-on/eclipse_model.py
      label: "The model of two round stars; prints the expected depths (needs numpy)"
    - path: findings/code/v1032-mon-eclipses-switched-on/searches.json
      label: "Log of the catalogue and literature searches"
    - path: findings/code/v1032-mon-eclipses-switched-on/README.md
      label: "Data, method, limits and the next eclipses in January 2027"
  data_inputs: "DASCH DR7 (Harvard plates); APPLAUSE DR4 (Bamberg and Hamburg plates); ASAS-3; Gaia DR4 epoch photometry; TESS full-frame images, sectors 6, 33, 87 and 111 (TESScut); published eclipse times and light curves (arXiv:1811.08471, arXiv:2302.04595, IBVS 6100)"
credit:
  observed_by: "Harvard College Observatory (DASCH); Bamberg and Hamburg observatories (APPLAUSE); ASAS; ESA Gaia; NASA TESS"
  measured_by: "Josh Ludan, with AI agents (Claude), from public data"
  found_by: "Binary: M. Martignoni (IBVS 6100, 2013). Orbit, masses and sizes: P. Zasche and co-authors (2018, 2023). Changing eclipses: Josh Ludan, with AI agents (Claude)"
data:
  survey: "DASCH; APPLAUSE; ASAS; Gaia; TESS"
  release: "DASCH DR7; APPLAUSE DR4; ASAS-3; Gaia DR4; TESS sectors 6, 33, 87 and 111"
  usage_rules: "Public data; credit the archives and ESA/Gaia/DPAC"
known_check:
  date: "2026-12-23"
  sources: ["SIMBAD", "VSX", "VizieR", "Gaia DR3", "Gaia DR4", "NASA ADS", "arXiv", "Zenodo", "IBVS", "GitHub", "Skydex"]
  result: "Known eccentric eclipsing binary (IBVS 6100, 2013: 10.85 to 11.50 mag in V; VSX: EA, 3.7323 d, 10.86 to 11.42) with two published studies (arXiv:1811.08471 and arXiv:2302.04595) and an entry in the TESS list J/A+A/652/A120. None of them mentions a change of the eclipses, and we found no earlier report of one. Gaia DR4 lists the star in its table of eclipsing binaries with the right period and depths of 0.50 and 0.40 mag in G, without a remark on a change; the fading can be read from its public epoch photometry. It is in none of the DR4 tables of companions that we checked. A 2019 catalogue of wide pairs (J/AJ/157/78) lists TYC 5378-2053-1, 192 arcsec away, as a possible partner. It is not among the seven binaries with changing eclipse depth in J/AJ/170/331. Not reached: the NSVS server (light curves of 1999 and 2000), the single Tycho measurements of 1989-1993, ASAS-SN photometry, the main site of VizieR. Full log: findings/code/v1032-mon-eclipses-switched-on/searches.json."
reported_to: "not yet"
---

## Plain-language summary

V1032 Monocerotis is a known pair of hot stars. Martignoni (2013, IBVS 6100) recognised it as an eclipsing binary, and Zasche et al. (2023, A&A 670, A39) measured both stars and their oval 3.73-day orbit. Our finding is only that the eclipses come and go: old photographic plates show no deep ones, in the 2000s the main one took nearly half of the light, and now they are fading.

## Introduction

When the orbit of a close pair tips, its eclipses can start, fade and stop, as in V907 Scorpii (Zasche et al. 2023, arXiv:2302.04613) and HS Hydrae (Davenport et al. 2021, AJ 162, 189). For V1032 Monocerotis we found no earlier report of a change.

## Methods

One period fits all TESS and published eclipse times since 1999 within 15 minutes. Plate errors are the scatter at 150 other times in the orbit, plus 0.04 mag for plate faults; eclipses added to the plate data show how deep a missed one could be. A model of two round stars turns depths into tilts.

## Results

**TESS alone shows the fading: both eclipses became shallower and shorter,** by about 15 and 10 minutes (± 2). A tipping orbit does both; neighbours' light (about 12%) can make an eclipse shallower, never shorter. **Gaia independently caught the second eclipse near its middle,** once in 2015 and, shallower, twice in 2018.

| Years | Telescope | Main eclipse (mag) | Second eclipse (mag) |
|---|---|---|---|
| 1888-1925 | Harvard plates | -0.01 ± 0.05 | -0.05 ± 0.05 |
| 1926-1954 | Harvard plates | 0.00 ± 0.04 | 0.03 ± 0.04 |
| 1960-1972 | Bamberg, Harvard plates | 0.12 ± 0.09 | 0.13 ± 0.11 |
| 1973-1989 | Harvard plates | 0.19 ± 0.11 | 0.10 ± 0.11 |
| 2000-2009 | ASAS-3 | about 0.6 | about 0.5 |
| 2015-2018 | Gaia | 0.47 (2017) | 0.46 (2015), 0.39 (2018) |
| Dec 2018 | TESS | 0.39 | 0.34 |
| Jan 2021 | TESS | 0.36 | 0.32 |
| Jan 2025 | TESS | 0.27 | 0.27 |
| Dec 2026 | TESS | 0.24 | 0.24 |

**From 1888 to 1954 the plates show no eclipse as deep as today's at the predicted times:** at most about 0.2 mag in each of five eras; today's would be about 0.3 mag in blue light. Blending is not the reason: the star is equally bright on sharp and coarse plates, and each kind alone excludes today's eclipses; only the second eclipse before 1926 rests on coarse plates. At any other time, a steady clock through all years allows 0.15 mag; single eras allow 0.45 mag, 1926-1933 even 0.6.

**The published studies fit in.** Their figures show main eclipses of 0.59 mag (2018 study, sparse older data) and 0.36 mag (2023 study, TESS), with tilts of 89.85° and 85.52°; the tilts alone prove no change.

## Discussion

**One steadily tipping orbit fits all eras:** 0.34° a year, edge-on around 2008; TESS alone gives about 0.3°. The oval orbit alone cannot do it: its long axis turns by only 0.036° a year (2023 study), and at today's tilt one eclipse would stay at least 0.28 mag deep whichever way it points.

**Limits.** The deep eclipses began between 1955 and December 1999 (first timed eclipse, 2018 study); 1973-1989 gives only a hint, from nine plates.

**The cause is open.** A close third star could tip the orbit, but the 2023 study saw none in the eclipse times, and Gaia DR4 lists no companion (RUWE 1.06). A possible wide partner (2019AJ....157...78J) is far too distant. The 2023 study compared the star with DI Herculis, whose stars spin askew. By our rough estimate, askew spins could tip this orbit by only 2° to 5°; about 10° are needed.

If the rate holds, both eclipses drop below 0.1 mag around 2040 and end around mid-century (rough estimate). At magnitude 10.9, small telescopes can follow them this winter (dates in the README); precise eclipse times and velocities would test for a third star.
