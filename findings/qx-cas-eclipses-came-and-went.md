---
id: qx-cas-eclipses-came-and-went
name: "QX Cassiopeiae (TIC 326815804), a known binary whose eclipses appeared around 1930 and are gone again"
short_description: "Harvard plates show a star pair's eclipses appearing around 1930; TESS and Gaia independently show them gone today."
claim: "Harvard plates show no eclipses of the known 6.005-day binary QX Cassiopeiae in 1899-1924 (at most about 0.15 mag), then both eclipses growing together to 0.55 and 0.30 mag in the 1940s. TESS and Gaia independently show none today (less than 0.01 mag in 2019 and 2024; Gaia's whole range is 0.03 mag). That the eclipses stopped was known; the start rests on Harvard alone, and a third star that could turn the orbit is not shown."
claim_type: measurement
kind: eclipsing binary whose eclipses appeared and stopped
uat:
  - Eclipsing binary stars
  - Detached binary stars
moving: false
discoverer: "Josh Ludan (@JMRLudan), with AI agents (Claude)"
discovered_date: "2026-12-24"
viewer: data-plot
images:
  cutout: null
  fov_arcsec: 120
  survey: ps1
  figure: "findings/assets/qx-cas-eclipses-came-and-went/figure.webp"
  figure_caption: "Top: depth of both eclipses since 1899, measured against three neighbour stars on the same plates; pale points rest on few eclipses. Black squares: published photometry of 1979 and 1981, not taken at mid-eclipse. Gaia's point is the star's whole range, an upper limit. Middle: the neighbours alone, on the same clock. Bottom: brightness over one orbit in four eras, on one scale (black: middle value of the plates; some plates lie outside the panels). The clock comes from the plates of 1936-1955; by 2024 it is no longer exact."
coords:
  ra_deg: 359.679817
  dec_deg: 61.160984
  epoch_mjd: null
identifiers:
  - "QX Cas"
  - "SVS 969"
  - "CSV 5816"
  - "TIC 326815804"
  - "Gaia DR4 2011888476756645504"
  - "Gaia DR3 2011888476756645504"
  - "TYC 4281-1230-1"
  - "GSC 04281-01230"
  - "2MASS J23584316+6109395"
  - "AllWISE J235843.17+610939.6"
  - "LS I +60 64"
  - "ALS 13338"
  - "Hilt 1251"
summary_rows:
  - label: No eclipses seen
    value: "1899-1924"
    dim: "Harvard plates: at most 0.08 mag on our clock, 0.15 mag on any clock"
  - label: Eclipses grow
    value: "from about 1930"
    dim: "0.18 and 0.21 mag in 1930-1934; the years 1924-1930 are borderline"
  - label: Deepest
    value: "0.55 and 0.30 mag in 1942-1948"
    dim: "Main and second eclipse. The General Catalogue of Variable Stars lists 0.52 and 0.32 mag"
  - label: Gone today
    value: "less than 0.01 mag"
    dim: "TESS, 2019 and 2024. A shallow main eclipse was still there in August 1981 (published photometry)"
  - label: Period
    value: "6.00467 d"
    dim: "Harvard plates of 1936-1955, good to about 0.00004 d. V = 10.2, two hot B stars, about 2,700 pc"
  - label: Cause
    value: "not settled"
    dim: "Probably a tilting orbit; a third star close enough to turn it is not shown"
viewer_data:
  export_pill: "QX Cassiopeiae: eclipses that came and went"
  plot:
    mode: timeseries
    title: "Depth of both eclipses since 1899"
    x_label: "Year"
    y_label: "Eclipse depth (mag, bars: 1 standard error)"
    x_min: 1896
    x_max: 2030
    y_min: -0.1
    y_max: 0.7
    legend_pos: top-right
    series:
      - label: "Harvard plates, main eclipse"
        color: "#257de0"
        style: points
        points: [[1905.1, 0.03, 0.03], [1918.0, 0.04, 0.04], [1927.7, 0.13, 0.05], [1932.0, 0.18, 0.03], [1936.6, 0.36, 0.05], [1940.0, 0.43, 0.06], [1945.7, 0.55, 0.06], [1950.6, 0.50, 0.06], [1974.9, 0.16, 0.09], [1985.8, 0.05, 0.09]]
      - label: "Harvard plates, second eclipse"
        color: "#7db4f0"
        style: points
        points: [[1905.5, 0.03, 0.04], [1918.4, 0.01, 0.05], [1928.1, 0.10, 0.05], [1932.4, 0.21, 0.05], [1937.0, 0.24, 0.03], [1940.4, 0.28, 0.08], [1946.1, 0.30, 0.03], [1951.0, 0.30, 0.04], [1975.3, 0.14, 0.09], [1986.2, 0.02, 0.04]]
      - label: "Published photometry, main eclipse (at least)"
        color: "#191919"
        style: points
        points: [[1979.9, 0.09, 0.03], [1981.6, 0.13, 0.03]]
      - label: "Gaia, whole range (upper limit)"
        color: "#00b894"
        style: points
        points: [[2017.4, 0.03]]
      - label: "TESS, no eclipse"
        color: "#f47230"
        style: points
        points: [[2019.9, 0.0, 0.01], [2024.9, 0.0, 0.01]]
reproduce:
  command: "python3 findings/code/qx-cas-eclipses-came-and-went/verify.py"
  files:
    - path: findings/code/qx-cas-eclipses-came-and-went/verify.py
      label: "Recomputes the quoted numbers from the tables here (standard library, under a minute)"
    - path: findings/code/qx-cas-eclipses-came-and-went/depth_per_era.csv
      label: "Depth of both eclipses for every source and era, with errors and the number of eclipses caught"
    - path: findings/code/qx-cas-eclipses-came-and-went/plates.csv
      label: "Brightness of the star and of three neighbours on 5,504 Harvard plates, 1889 to 1989"
    - path: findings/code/qx-cas-eclipses-came-and-went/comparison_stars.csv
      label: "The same measurement on 36 other known binaries within 10 degrees"
    - path: findings/code/qx-cas-eclipses-came-and-went/same_plate_neighbours.csv
      label: "Eclipse depths of 18 binaries within 3.5 degrees on the very same plates as QX Cas"
    - path: findings/code/qx-cas-eclipses-came-and-went/photometry_1979_1982.csv
      label: "Published photoelectric photometry of 1979 to 1982 (IBVS 2413)"
    - path: findings/code/qx-cas-eclipses-came-and-went/tess_light_curve.csv
      label: "TESS brightness, sectors 18 (2019) and 85 (2024)"
    - path: findings/code/qx-cas-eclipses-came-and-went/gaia_dr4_values.csv
      label: "Values listed in the tables of Gaia DR4"
    - path: findings/code/qx-cas-eclipses-came-and-went/searches.json
      label: "Log of the catalogue and literature searches"
    - path: findings/code/qx-cas-eclipses-came-and-went/README.md
      label: "Data, method and limits in more detail"
  data_inputs: "DASCH DR7 (Harvard plates); Gaia DR4; TESS full-frame images, sectors 18 and 85 (TESScut); published photometry (IBVS 2413); GCVS; VSX"
credit:
  observed_by: "Harvard College Observatory (DASCH); ESA Gaia; NASA TESS; McDonald Observatory (published photometry, IBVS 2413)"
  measured_by: "Josh Ludan, with AI agents (Claude), from public data"
  found_by: "Eclipsing binary: G. A. Lange 1943. End of the eclipses: Kjurkchieva et al. 2007, Guinan et al. 2012. Start of the eclipses: Josh Ludan, with AI agents (Claude)"
data:
  survey: "DASCH; Gaia; TESS"
  release: "DASCH DR7; Gaia DR4; TESS sectors 18 and 85"
  usage_rules: "Public data; credit DASCH, ESA/Gaia/DPAC, NASA TESS, GCVS and AAVSO VSX"
known_check:
  date: "2026-12-23"
  sources: ["SIMBAD", "VSX (VizieR copy)", "GCVS", "VizieR", "Gaia DR3", "Gaia DR4", "arXiv", "Crossref", "AAVSO", "Zenodo", "Skydex"]
  result: "Known eclipsing binary (Lange 1943, as cited in 1960; GCVS and VSX: 6.00471 d, V = 10.18 to 10.70), and known to have stopped eclipsing: the abstract in JAAVSO 40 (2012) reports photometry on more than 110 nights without eclipses and compares it with photometry of 1958 and 1969; it names neither old plates nor a start. TESS data in arXiv:2107.10954 show a weak 6-day wave and no 6-day eclipses. Kjurkchieva et al. 2007 (speeds of both stars) is credited with the end of the eclipses by AJ 170, 331; we could read it only through papers that cite it. AJ 170, 331 (2025) lists the star as a former eclipsing binary and announces a separate paper on it, which we did not find. Gaia DR4 lists no eclipses, no orbit and no close third star. arXiv, Zenodo and Skydex give nothing under its names. Two papers titled QX Cassiopeiae (P. Ahnert 1959, Mitteilungen über Veränderliche Sterne 411; Erleksova et al. 1960, Peremennye Zvezdy 13, 41), read in full, list minima from October 1933 on and do not speak of years without eclipses. We found no earlier report of when the eclipses began. NASA ADS full text (23 December 2026): no earlier report of this result under any of its names. Not reached: the first notes of 1943 and 1954, the light curve of 1969, the paper of 1958 (its photometry is plotted in the one of 1960), the AAVSO page on the star. Full log: findings/code/qx-cas-eclipses-came-and-went/searches.json."
reported_to: "not yet"
---

## Plain-language summary

QX Cassiopeiae has been known as an eclipsing binary since 1943 (Lange, Astronomical Circular 24): two hot stars that circle each other every six days and block each other's light in turn. The eclipses are known to have stopped (Kjurkchieva et al. 2007, MNRAS 382, 835; Guinan et al. 2012, JAAVSO 40, 417). Harvard plates show that they had begun only decades earlier: none before 1924, deep ones in the 1940s.

## Introduction

If the orbit of a close pair slowly turns, its eclipses can start and stop, as in V907 Scorpii (Lacy et al. 1999, AJ 117, 541), SS Lacertae (Torres 2001, AJ 121, 2227) and TIC 333716609 (Skydex tic-333716609). For QX Cassiopeiae we found no earlier report of the start.

## Methods

We folded 4,866 Harvard plates on the period that the plates of 1936-1955 give, 6.00467 days. Both eclipses were measured against three neighbouring stars on the same plates; errors come from redrawing whole orbits.

## Results

**Harvard plates show the eclipses appear. TESS and Gaia independently show none today.**

| Years | Source | Main eclipse (mag) | Second eclipse (mag) | Eclipses caught |
|---|---|---|---|---|
| 1899-1912 | Harvard | 0.03 ± 0.03 | 0.03 ± 0.04 | 12 and 8 |
| 1912-1924 | Harvard | 0.04 ± 0.04 | 0.01 ± 0.05 | 11 and 12 |
| 1924-1930 | Harvard | 0.13 ± 0.05 | 0.10 ± 0.05 | 8 and 8 |
| 1930-1934 | Harvard | 0.18 ± 0.03 | 0.21 ± 0.05 | 9 and 9 |
| 1934-1938 | Harvard | 0.36 ± 0.05 | 0.24 ± 0.03 | 14 and 16 |
| 1938-1942 | Harvard | 0.43 ± 0.06 | 0.28 ± 0.08 | 12 and 4 |
| 1942-1948 | Harvard | 0.55 ± 0.06 | 0.30 ± 0.03 | 10 and 9 |
| 1948-1955 | Harvard | 0.50 ± 0.06 | 0.30 ± 0.04 | 7 and 9 |
| 1965-1980 | Harvard (weak) | 0.16 ± 0.09 | 0.14 ± 0.09 | 5 and 2 |
| 1979-1981 | published, V | at least 0.13 | | 2 |
| 1980-1993 | Harvard (weak) | 0.05 ± 0.09 | 0.02 ± 0.04 | 1 and 4 |
| 2014-2020 | Gaia | at most 0.03 | at most 0.03 | |
| 2019, 2024 | TESS | less than 0.01 | less than 0.01 | |

**None before 1924.** Eclipses deeper than 0.08 mag are excluded on our clock, deeper than 0.15 mag on any clock. One camera series shows 0.01 ± 0.02 mag before 1924 and 0.41 ± 0.04 mag after 1936. The years 1924-1930 are borderline, so we date the start to around 1930.

**The depths hold.** The General Catalogue of Variable Stars lists 0.52 and 0.32 mag, matching our peak. Moscow plates of 1937-1941 independently show both eclipses, 0.30 and 0.23 mag, and photometry of 1956 the main one at 0.48 (Erleksova et al. 1960, Peremennye Zvezdy 13, 41). The abstract of 2012 quotes 0.32 and 0.28 from early light curves, unexplained. The neighbours stay within 0.09 mag of zero. 36 steady binaries nearby typically show 92% of their later depth before 1926.

**The end.** Published photometry (Moffett and Barnes 1983, IBVS 2413) still catches the star 0.13 mag faint in August 1981, two to four hours before mid-eclipse. The pair itself is still there: its velocities in Gaia DR4 spread over 250 km/s.

## Discussion

**Probably a tilting orbit.** Both eclipses grew together and kept their spacing; an oval orbit turning in its own plane would shift them or deepen only one. A third star could tilt the orbit, but none is shown. Gaia DR4 lists only a companion about 10,000 au away, too far to do this within decades. The orbit tips by roughly 0.3 degrees a year; a full turn takes centuries.

**Limits.** The start rests on Harvard alone. Sharper images (under 60 arcsec) give 0.12 ± 0.03 mag before 1924 and 0.63 ± 0.11 in 1942-1955, so a shallow early eclipse stays possible. From 1955 to 1965 only two plates fall in an eclipse. V0654 Cassiopeiae, a quarter of a degree away, gained its eclipses at about the same time (Skydex v0654-cas-eclipses-switched-on). Such a pair is rare (well under 1 in 1,000), but no fault of the plates: in 1899-1924 QX Cas shows 7 ± 6% of its later depth, while on the same plates the seven similarly bright binaries within 3.5 degrees with clear later eclipses show 84 to 123%.

A separate study is announced (Baum et al. 2025, AJ 170, 331). Velocities over one season could reveal a third star.
