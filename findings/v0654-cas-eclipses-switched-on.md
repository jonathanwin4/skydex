---
id: v0654-cas-eclipses-switched-on
name: "V0654 Cassiopeiae (TIC 417585921), a known binary whose eclipses appeared in the 20th century"
short_description: "Harvard plates and Gaia show a star pair's eclipses growing from none before 1926 to 77% of the light today."
claim: "Harvard plates show no main eclipse of the known 4.94-day binary V0654 Cassiopeiae in 1889-1926 (at most about 0.2 mag), and growing ones from about 1934. Gaia and TESS independently show deep eclipses today; in Gaia the star loses 77% of its light (1.60 mag). A third star that turns the orbit may be the cause: Gaia DR4 lists a 566-day orbit, and a shift of the eclipse times in TESS may fit it, but the turning itself is not shown directly."
claim_type: measurement
kind: eclipsing binary whose eclipses appeared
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
  survey: ps1
  figure: "findings/assets/v0654-cas-eclipses-switched-on/figure.webp"
  figure_caption: "Top: light lost at the middle of the main eclipse since 1889. Open symbols include neighbours' light, so the true loss is larger. Bottom: brightness around the main eclipse in four eras, on one scale; two plate measurements lie outside the third panel. The grey curve is today's eclipse, dashed with the neighbours' light added."
coords:
  ra_deg: 0.086010
  dec_deg: 60.995304
  epoch_mjd: null
identifiers:
  - "V0654 Cas"
  - "V654 Cas"
  - "SVS 2511"
  - "TIC 417585921"
  - "Gaia DR4 429386885825012608"
  - "Gaia DR3 429386885825012608"
  - "TYC 4014-2993-1"
  - "GSC 04014-02993"
  - "2MASS J00002063+6059431"
  - "AllWISE J000020.64+605943.1"
summary_rows:
  - label: No eclipse seen
    value: "1889-1926"
    dim: "Sharp Harvard plates, 13 of them near mid-eclipse. Limit about 0.2 mag, even if our clock were six hours off"
  - label: Eclipses grow
    value: "about 0.2 mag in 1934-1956, at least 0.7 mag in the 1980s"
    dim: "Harvard plates; the later ones include neighbours' light. The start, about 1926 to 1940, is loose; how much the eclipses grew after the 1980s is open"
  - label: Main eclipse today
    value: "1.60 mag, 77% of the light"
    dim: "Gaia, 2014-2017. In TESS the light lost is steady within 5% since 2019"
  - label: Period
    value: "4.94212 d"
    dim: "Harvard plates of 1934-1956 give the same period and clock as TESS. V = 10.9, about 1,600 pc"
  - label: Cause
    value: "perhaps a third star that turns the orbit"
    dim: "566-day orbit in Gaia DR4; a shift of the eclipse times in TESS may fit it. The turning is inferred"
viewer_data:
  export_pill: "V0654 Cassiopeiae: eclipses that appeared in the 20th century"
  plot:
    mode: timeseries
    title: "Light lost at the middle of the main eclipse since 1889"
    x_label: "Year"
    y_label: "Light lost (%, bars: 1 standard error)"
    x_min: 1886
    x_max: 2031
    y_min: -12
    y_max: 90
    legend_pos: top-left
    series:
      - label: "Harvard, sharp plates (star alone)"
        color: "#257de0"
        style: points
        points: [[1907.5, -0.9, 4.6], [1945.0, 19.8, 5.9]]
      - label: "Harvard, coarse plates (lower limits)"
        color: "#7db4f0"
        style: points
        points: [[1930.0, 0.9, 4.6], [1937.0, 16.8, 3.8], [1942.5, 10.5, 5.0], [1950.5, 17.6, 3.0], [1972.5, 40.8, 16.0], [1986.5, 49.0, 5.2]]
      - label: "INTEGRAL, published (lower limit)"
        color: "#f47230"
        style: points
        points: [[2005.0, 60.6]]
      - label: "Gaia (star alone)"
        color: "#191919"
        style: points
        points: [[2016.0, 77.1, 0.3]]
      - label: "TESS (lower limits)"
        color: "#00b894"
        style: points
        points: [[2019.81, 63.0], [2019.87, 55.5], [2020.33, 53.9], [2022.79, 61.3], [2022.87, 60.2], [2024.26, 68.1], [2024.36, 63.4], [2024.79, 64.0], [2024.85, 65.3]]
reproduce:
  command: "python3 findings/code/v0654-cas-eclipses-switched-on/verify.py"
  files:
    - path: findings/code/v0654-cas-eclipses-switched-on/verify.py
      label: "Recomputes the quoted numbers from the tables here (standard library, seconds)"
    - path: findings/code/v0654-cas-eclipses-switched-on/depth_per_era.csv
      label: "Depth of both eclipses for every source and era, with errors"
    - path: findings/code/v0654-cas-eclipses-switched-on/plates.csv
      label: "Brightness on 4,293 Harvard plates, 1889 to 1989"
    - path: findings/code/v0654-cas-eclipses-switched-on/european_plates.csv
      label: "The star and its neighbours on plates from Hamburg (1929) and Calar Alto (1983 to 1986)"
    - path: findings/code/v0654-cas-eclipses-switched-on/gaia_dr3_visits.csv
      label: "Brightness in Gaia DR3, 2014 to 2017, three colours"
    - path: findings/code/v0654-cas-eclipses-switched-on/gaia_dr4_values.csv
      label: "Values listed in the tables of Gaia DR4: both orbits, eclipse depths, parallax"
    - path: findings/code/v0654-cas-eclipses-switched-on/tess_folded.csv
      label: "TESS brightness around both eclipses, nine sectors, two apertures"
    - path: findings/code/v0654-cas-eclipses-switched-on/tess_eclipse_times.csv
      label: "Time and depth of every eclipse in TESS, and of the control star IS Cassiopeiae"
    - path: findings/code/v0654-cas-eclipses-switched-on/neighbours.csv
      label: "Neighbouring stars within 3 arcminutes from Gaia DR3"
    - path: findings/code/v0654-cas-eclipses-switched-on/comparison_stars.csv
      label: "The same measurement on 68 other known binaries within 10 degrees"
    - path: findings/code/v0654-cas-eclipses-switched-on/comparison_counts.csv
      label: "How often 12 other binaries with deep eclipses are faint on sharp Harvard plates before 1926"
    - path: findings/code/v0654-cas-eclipses-switched-on/searches.json
      label: "Log of the catalogue and literature searches"
    - path: findings/code/v0654-cas-eclipses-switched-on/README.md
      label: "Next eclipses for observers; data, method and limits in more detail"
  data_inputs: "DASCH DR7 (Harvard plates); APPLAUSE DR4 (Hamburg and Calar Alto plates); Gaia DR3 epoch photometry; Gaia DR4; TESS full-frame images, sectors 17, 18, 24, 57, 58, 77, 78, 84 and 85 (TESScut); published INTEGRAL-OMC depths (arXiv:0911.2079); VSX"
credit:
  observed_by: "Harvard College Observatory (DASCH); Hamburg Observatory and Calar Alto (APPLAUSE); ESA Gaia; NASA TESS; ESA INTEGRAL (published values)"
  measured_by: "Josh Ludan, with AI agents (Claude), from public data"
  found_by: "Eclipsing binary: Berdnikov 1985. Orbit of 566 days: Gaia DR4. Growing eclipses: Josh Ludan, with AI agents (Claude)"
data:
  survey: "DASCH; APPLAUSE; Gaia; TESS"
  release: "DASCH DR7; APPLAUSE DR4; Gaia DR3 and DR4; TESS sectors 17 to 85"
  usage_rules: "Public data; credit DASCH, APPLAUSE, ESA/Gaia/DPAC, NASA TESS and AAVSO VSX"
known_check:
  date: "2026-12-23"
  sources: ["SIMBAD", "VSX (VizieR copy)", "GCVS", "VizieR", "Gaia DR3", "Gaia DR4", "arXiv", "Crossref", "Zenodo", "Skydex"]
  result: "Known eclipsing binary (Berdnikov 1985, PZ 22, 248: found on Moscow plates of 1964-1980, 4.94208 d; VSX: 0.5 mag deep on photographic plates). Zasche 2010 (arXiv:0911.2079) gives 1.01 mag for 2002-2008, the INTEGRAL-OMC catalogue (J/A+A/548/A79) V = 10.79 to 11.62 and 4.942089 d, ASAS-SN (II/366) an amplitude of 1.35 mag; none remarks on a change. The GCVS now lists twice the true period and only 0.22 mag. Gaia DR4 lists both the eclipses (1.53 mag from its model, 1.61 mag range) and the 566-day orbit; we found no paper that links them. The star is not among the seven binaries with changing eclipse depth in J/AJ/170/331, nor among the 33 stars of Zenodo record 24842129 (V491 Sco: eclipses that stopped). SIMBAD lists 20 papers; none is about a change by title, and we opened the discovery note, the light-curve paper, a cluster study and four lists of eclipse times. arXiv, Zenodo and Skydex give nothing under its names. NASA ADS full text (23 December 2026): no earlier report of this result under any of its names. Not reached today: Berdnikov 1993 with photoelectric measurements that probably give a depth for about 1990, the Tycho epoch photometry of 1990-1993, the Krakow O-C atlas, ASAS-SN light curves. Full log: findings/code/v0654-cas-eclipses-switched-on/searches.json."
reported_to: "not yet"
---

## Plain-language summary

V0654 Cassiopeiae has been known as an eclipsing binary since 1985 (Berdnikov, Peremennye Zvezdy 22, 248): two stars that circle each other every 4.94 days and block each other's light. We find that these eclipses are young. Harvard plates show none until about 1930; today the star loses 77% of its light.

## Introduction

If a close pair's orbit slowly turns, its eclipses can start or stop, as in V907 Scorpii (Lacy et al. 1999, AJ 117, 541). Those of V491 Scorpii stopped (Coolican 2026, Zenodo 24842129). Zasche (2010, New Astronomy 15, 150) measured eclipses of 1.01 mag for 2002-2008; we found no earlier report that they change.

## Methods

We measured the main eclipse on Harvard and Calar Alto plates, in Gaia and in TESS, which also gives its shape. The field is crowded: six stars within an arcminute add 59% to the star's blue light. Only sharp plates separate them; the early years rest on these alone. We also counted faint plates without any clock and measured nearby binaries alike.

## Results

**Harvard plates alone show the eclipses appear and grow. Gaia and TESS each show them deep today.**

| Years | Source | Main eclipse (mag) | Star alone? |
|---|---|---|---|
| 1889-1926 | Harvard, sharp plates | -0.01 ± 0.05 | yes |
| 1926-1934 | Harvard, coarse plates | 0.01 ± 0.05 | blended |
| 1934-1956 | Harvard, sharp plates | 0.24 ± 0.08 | yes |
| 1934-1956 | Harvard, coarse plates | 0.18 ± 0.03 | blended |
| 1965-1980 | Harvard, coarse plates | 0.57 ± 0.29 | blended |
| 1980-1993 | Harvard, coarse plates | 0.73 ± 0.11 | blended |
| December 1983 | Calar Alto, sharp plates | at least 0.67 (two hours from the middle; Gaia: 1.1 there) | yes |
| 2002-2008 | INTEGRAL (published) | 1.01 | blended |
| 2014-2017 | Gaia | 1.60 ± 0.01 | yes |
| 2019-2024 | TESS | 0.84 to 1.24 | blended |

Blended values are lower limits; without the added light INTEGRAL's is about 1.4 mag. Today's eclipse would read 0.76 mag on the plates of 1980-1993, so growth since then is open.

**None before 1926.** Thirteen sharp plates fall in the deeper half of the eclipse, two within 45 minutes of its middle; together they show no dimming. More than about 0.2 mag would have stood out, even if our clock were six hours off. Only one of 137 plates is over 0.5 mag faint; today's eclipses would leave ten.

**Not an effect of the plates.** On sharp plates the star has today's blue brightness, and no neighbour within two arcminutes gives more than an eighth of its light. Other deep eclipses do show there: twelve nearby binaries are faint 94 times, against 98 expected. On all plates before 1926, 67 nearby binaries typically show 80% of today's depth, never under 23%; V0654 Cas shows 5%. QX Cas, close by, gained eclipses around 1930 too and is known to have lost them (Guinan et al. 2012, JAAVSO 40, 417).

## Discussion

**A third star may turn the orbit.** Gaia DR4 lists a second, 566-day orbit here. It should make eclipses come minutes early or late. In TESS they come 7 minutes early in spring 2020, the only clear shift; a control star stays within half a minute. An orbit 0.64 ± 0.05 times as wide as the Earth's would do this; Gaia gives 0.57. But near and far side must be swapped, although Gaia's table says velocities were used, and a random starting date fits as well in 3 to 4% of trials. We estimate that the pair's orbit tips by a quarter of a degree a year; this third star could manage about 0.2 at best.

**Limits.** The turning is our inference. The start, between about 1926 and 1940, is loose. The second eclipse, 0.1 mag today, is too shallow for plates.

If the tipping goes on, the eclipses should shrink again within decades. Good mid-eclipses for small telescopes (magnitude 10.9): 2027 February 2, 04:11 UT, in North America and February 21, 22:39 UT, in Europe.
