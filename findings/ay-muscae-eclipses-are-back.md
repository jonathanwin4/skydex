---
id: ay-muscae-eclipses-are-back
name: "AY Muscae (TIC 318376741), the binary whose eclipses vanished in the 1940s: they are back"
short_description: "TESS and SPHEREx independently caught AY Muscae's eclipses in 2026, some 80 years after they vanished."
claim: "TESS shows both eclipses of the known former eclipsing binary AY Muscae back in January to March 2026, 0.035 and 0.026 mag deep and deepening, after none above 0.0005 mag in 2019, 2021 and 2023. SPHEREx independently shows the star 0.05 to 0.06 mag fainter in infrared light on 18 July 2026, at the time of an eclipse that TESS predicts; this rests on four images of one visit. That the old eclipses, 0.2 to 0.3 mag deep on Harvard plates, had vanished was known; the cause, probably an orbit tipped by a third body, is not settled."
claim_type: measurement
kind: eclipsing binary whose eclipses stopped and returned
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
  figure: "findings/assets/ay-muscae-eclipses-are-back/figure.webp"
  figure_caption: "Top: depth of both eclipses since the 1890s (blue: Harvard plates against three neighbour stars; grey bars: nothing deeper than 0.02 mag; orange: TESS; purple: SPHEREx). Middle: brightness over one orbit in TESS, 2023 and 2026, on one scale (black: middle value). Bottom: clean SPHEREx images near the predicted eclipses. Purple is AY Muscae, open circles are two neighbour stars in the same images, orange is the shape TESS saw in March 2026. One outlying point of a neighbour star lies outside the panel. The few low points between the TESS eclipses of 2026 are stray light and a spacecraft manoeuvre; neighbour stars change at the same moments."
coords:
  ra_deg: 172.917768
  dec_deg: -65.271240
  epoch_mjd: null
identifiers:
  - "AY Mus"
  - "HD 310592"
  - "CPD-64 1669"
  - "TIC 318376741"
  - "Gaia DR4 5237244607815093504"
  - "Gaia DR3 5237244607815093504"
  - "TYC 8980-1540-1"
  - "ASASSN-V J113140.31-651615.1"
  - "ASAS J113140-6516.3"
summary_rows:
  - label: Old eclipses
    value: "0.2 to 0.3 mag, 1900 to 1942"
    dim: "Harvard plates; at most about 0.1 mag from 1944 on"
  - label: Quiet years
    value: "less than 0.02 mag in 1973 and 2000-2009"
    dim: "Published photometry and ASAS-3. TESS: less than 0.0005 mag in 2019, 2021 and 2023"
  - label: Back in TESS
    value: "0.035 and 0.026 mag"
    dim: "February and March 2026; 29 eclipses in two sectors, taken by two different cameras"
  - label: Seen by SPHEREx
    value: "0.05 to 0.06 mag"
    dim: "18 July 2026, 2.5 to 2.7 micrometres, 22 minutes before mid-eclipse; one visit"
  - label: Period
    value: "3.20560 ± 0.00002 d"
    dim: "In 1900-1942: 3.20556 d. V = 10.3, two hot stars (B9), about 1,200 pc"
  - label: Next
    value: "0.05 to 0.1 mag in early 2027"
    dim: "Estimate if the trend goes on; predicted times in the README"
viewer_data:
  export_pill: "AY Muscae: eclipses that vanished in the 1940s are back"
  plot:
    mode: timeseries
    title: "Depth of both eclipses since 1900"
    x_label: "Year"
    y_label: "Eclipse depth (mag, bars: 1 standard error)"
    x_min: 1896
    x_max: 2031
    y_min: -0.1
    y_max: 0.42
    legend_pos: top-right
    series:
      - label: "Harvard plates, eclipse 1"
        color: "#257de0"
        style: points
        points: [[1904.3, 0.328, 0.045], [1912.6, 0.195, 0.047], [1920.4, 0.233, 0.043], [1926.6, 0.253, 0.058], [1933.4, 0.165, 0.075], [1938.2, 0.228, 0.025], [1939.9, 0.207, 0.038], [1941.5, 0.152, 0.028], [1944.4, 0.031, 0.054], [1947.5, 0.061, 0.038], [1951.0, 0.046, 0.046]]
      - label: "Harvard plates, eclipse 2"
        color: "#7db4f0"
        style: points
        points: [[1904.7, 0.214, 0.065], [1913.0, 0.127, 0.063], [1920.8, 0.203, 0.054], [1927.0, 0.278, 0.039], [1933.8, 0.263, 0.052], [1938.6, 0.123, 0.036], [1940.3, 0.185, 0.047], [1941.9, 0.078, 0.069], [1944.8, 0.031, 0.03], [1947.9, 0.036, 0.031], [1951.4, -0.017, 0.061]]
      - label: "Published photometry and ASAS-3 (upper limits)"
        color: "#191919"
        style: points
        points: [[1973.0, 0.0, 0.02], [2005.4, 0.0, 0.02]]
      - label: "TESS, eclipse 1"
        color: "#f47230"
        style: points
        points: [[2019.3, 0.0, 0.0005], [2021.3, 0.0, 0.0005], [2023.3, 0.0, 0.0005], [2026.06, 0.032, 0.002], [2026.13, 0.035, 0.003]]
      - label: "SPHEREx, one visit"
        color: "#7a3fc9"
        style: points
        points: [[2026.54, 0.056, 0.01]]
reproduce:
  command: "python3 findings/code/ay-muscae-eclipses-are-back/verify.py"
  files:
    - path: findings/code/ay-muscae-eclipses-are-back/verify.py
      label: "Recomputes the quoted numbers from the tables here (standard library, seconds)"
    - path: findings/code/ay-muscae-eclipses-are-back/depth_per_era.csv
      label: "Depth of both eclipses for every source and era"
    - path: findings/code/ay-muscae-eclipses-are-back/tess_eclipses.csv
      label: "Every eclipse time in TESS, 2019 to 2026: depth, middle and width, three photometries"
    - path: findings/code/ay-muscae-eclipses-are-back/tess_light_curve.csv
      label: "TESS brightness, eight sectors"
    - path: findings/code/ay-muscae-eclipses-are-back/tess_steady_binaries.csv
      label: "The same growth measurement on four steady binaries nearby"
    - path: findings/code/ay-muscae-eclipses-are-back/spherex.csv
      label: "SPHEREx brightness of AY Mus and two neighbour stars, detector 4"
    - path: findings/code/ay-muscae-eclipses-are-back/spherex_other_stars.csv
      label: "A second SPHEREx measurement: 296 visits to 25 other stars, and AY Mus"
    - path: findings/code/ay-muscae-eclipses-are-back/plates.csv
      label: "Brightness on 3,394 Harvard plates, 1889 to 1989"
    - path: findings/code/ay-muscae-eclipses-are-back/plate_binaries.csv
      label: "Eclipse depths of eleven steady binaries on the same plates"
    - path: findings/code/ay-muscae-eclipses-are-back/asas3.csv
      label: "ASAS-3 brightness, 2000 to 2009"
    - path: findings/code/ay-muscae-eclipses-are-back/gaia_dr4_values.csv
      label: "Values listed in the tables of Gaia DR4"
    - path: findings/code/ay-muscae-eclipses-are-back/searches.json
      label: "Log of the catalogue and literature searches"
    - path: findings/code/ay-muscae-eclipses-are-back/README.md
      label: "Data, method, limits and the next eclipses"
  data_inputs: "TESS full-frame images, sectors 10, 11, 37, 38, 64, 65, 99 and 100 (TESScut), and QLP light curves; SPHEREx data release 1 and quick release 3; DASCH DR7 (Harvard plates); ASAS-3; Gaia DR4; published photometry (IBVS 885)"
credit:
  observed_by: "NASA TESS; NASA SPHEREx; Harvard College Observatory (DASCH); ASAS; ESA Gaia; European Southern Observatory (published photometry, IBVS 885)"
  measured_by: "Josh Ludan, with AI agents (Claude), from public data"
  found_by: "Eclipsing binary: J. Uitterdijk 1932. End of the eclipses: S. Söderhjelm 1974; old plates to 1943: B. E. Schaefer 1981. Return of the eclipses: Josh Ludan, with AI agents (Claude)"
data:
  survey: "TESS; SPHEREx; DASCH; ASAS; Gaia"
  release: "TESS sectors 10 to 100; SPHEREx DR1 and QR3; DASCH DR7; ASAS-3; Gaia DR4"
  usage_rules: "Public data; credit NASA TESS and MAST, SPHEREx and IRSA, DASCH, ASAS and ESA/Gaia/DPAC"
known_check:
  date: "2026-12-23"
  sources: ["VSX (VizieR copy)", "GCVS", "VizieR", "Gaia DR4", "IBVS", "arXiv", "Crossref", "AJ", "Zenodo", "GitHub", "Skydex"]
  result: "Known eclipsing binary (GCVS: EA/DM, 3.205558 d) that is known to have stopped: IBVS 885 (1974) found no eclipse deeper than 0.02 mag in 1973, Schaefer 1981 (PASP 93, 225) found eclipses with the published period on Harvard plates from 1897 to 1943, 0.2 to 0.4 mag deep, and named a turning orbit as the likely cause of their end, arXiv:1709.08087 (2018) and arXiv:2201.01243 (2022) list it, arXiv:2107.10954 (2021) calls it a former eclipsing binary from TESS data of 2019. VSX lists it as non-variable, Gaia DR4 as not variable (data to January 2020). AJ 172, 209 (2026) left it out of a TESS sample because of poor data. arXiv, Crossref, Zenodo, GitHub, three recent tables of binaries with changing eclipses and Skydex (by position and by name) give nothing on a return, and we found no earlier report of one. NASA ADS full text (23 December 2026): no earlier report of this result under any of its names. Not reached: SIMBAD (all servers down on this day), the AAVSO page on the star, ASAS-SN photometry, the longer paper of 1975 on the star. Full log: findings/code/ay-muscae-eclipses-are-back/searches.json."
reported_to: "not yet"
---

## Plain-language summary

AY Muscae is known for a loss. In the 1920s its two hot stars blocked each other's light every 3.2 days; in January 1973 the eclipses were gone (Söderhjelm 1974, IBVS 885), the first such loss on record according to a later review (Borkovits 2022, arXiv:2201.01243). Now they are back: TESS saw none until spring 2023 and both in early 2026, and SPHEREx caught one in July 2026.

## Introduction

Söderhjelm suggested that a third star slowly tips the orbit, and asked for old plates; on Harvard's, Schaefer (1981, PASP 93, 225) found eclipses from 1897 to 1943. TESS data of 2019 were reported without eclipses (Davenport et al. 2021, AJ 162, 189); a later TESS study left the star out because of poor data (Vaňko et al. 2026, AJ 172, 209). Eclipses have come back elsewhere, in V907 Scorpii by 2021 (Borkovits 2022). For AY Muscae we found no earlier report of it.

## Methods

All eight TESS sectors were measured in one way and checked against the public QLP light curves. SPHEREx images were compared with the star's own smooth infrared spectrum and with other stars. On 3,394 Harvard plates the star was measured against three neighbours.

## Results

| Years | Source | Eclipse 1 (mag) | Eclipse 2 (mag) |
|---|---|---|---|
| 1900-1924 | Harvard | 0.24 ± 0.03 | 0.17 ± 0.04 |
| 1924-1936 | Harvard | 0.20 ± 0.07 | 0.26 ± 0.04 |
| 1936-mid 1942 | Harvard | 0.20 ± 0.02 | 0.14 ± 0.03 |
| mid 1942-1950 | Harvard | 0.05 ± 0.03 | 0.03 ± 0.02 |
| 1973 | published | less than 0.02 | less than 0.02 |
| 2000-2009 | ASAS-3 | less than 0.02 | less than 0.02 |
| 2019, 2021, 2023 | TESS | less than 0.0005 | less than 0.0005 |
| Jan-Feb 2026 | TESS | 0.032 ± 0.002 | 0.023 ± 0.002 |
| Feb-Mar 2026 | TESS | 0.035 ± 0.003 | 0.026 ± 0.002 |
| 18 July 2026 | SPHEREx | 0.05 to 0.06 | |

**TESS shows the return.** All 29 eclipses fit one clock within about a minute, in two different TESS cameras. The light is lost within 2 arcseconds of the star, and no other star within 50 is bright enough to cause it.

**SPHEREx independently caught an eclipse.** On 18 July 2026, 22 minutes before the predicted middle, all four images show AY Muscae 0.05 to 0.06 mag fainter. Other stars stay normal, and so does AY Muscae ten hours later on the same part of the detector. None of its 11 other visits dips by more than 0.022 mag, and none of 296 visits to 25 similar stars by 0.04 mag. The growth below predicts 0.04 to 0.05 mag for that moment.

**The eclipses are deepening.** Both grow within each TESS sector, by 0.02 to 0.045 mag a year in our photometry and 0.01 to 0.035 in the public QLP light curves. Steady binaries nearby show false trends of up to half that size, so the rate is rough.

**The same pair.** Today's period differs from that of 1900-1942 by only 4 seconds, and in the quiet TESS years a wave of 0.001 mag kept it. Our plates date the end to 1942-1944, in line with Schaefer; steady binaries keep their eclipses on the same plates.

## Discussion

**Probably a swinging orbit.** The eclipses were visible for at least 40 years and gone for about 80, so a steady swing would take more than a century. Gaia DR4 lists a curved path on the sky (15.8 sigma), so something pulls on the pair. Whether that body tips the orbit is open.

**Limits.** SPHEREx saw one eclipse; a dip of 0.02 to 0.03 mag on 8 July 2025 is only a hint. The return began between June 2023 and January 2026. Which of today's eclipses was the main one before 1942 is not settled.

**A test for this winter.** If the trend goes on, eclipse 1 should be 0.05 to 0.1 mag deep in early 2027. At magnitude 10.3, small southern telescopes can check it.
