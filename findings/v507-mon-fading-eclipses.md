---
id: v507-mon-fading-eclipses
name: "V507 Mon (TIC 301597239), a known binary whose eclipses faded from about 14% of the light to 4 to 5%"
short_description: "ASAS-SN and TESS independently detected a known double star's eclipses fading: 14% of its light in 2015, now 4 or 5%."
claim: "ASAS-SN shows the main eclipse of the known 1.079-day eclipsing binary V507 Mon shrinking from about 14% of the light in 2014/15 to about 4% in 2025/26; TESS independently shows it shrinking from about 11% in December 2018 to 4 to 5% in late 2026, and ZTF and Gaia each see the fading too. In TESS the eclipses also became shorter and the smaller second eclipse faded with the main one, as if the orbit is tipping out of our line of sight; the cause is unknown."
claim_type: measurement
kind: eclipsing binary with fading eclipses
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
  figure: "findings/assets/v507-mon-fading-eclipses/figure.webp"
  figure_caption: "The main eclipse in four TESS visits, on one scale. The slow rise and fall of the light between eclipses is removed. The depths are good to 5 to 15% of their value."
coords:
  ra_deg: 101.745131
  dec_deg: 1.326193
  epoch_mjd: null
identifiers:
  - "V507 Mon"
  - "V0507 Mon"
  - "HBV 449"
  - "TIC 301597239"
  - "Gaia DR4 3125738423345810048"
  - "Gaia DR3 3125738423345810048"
  - "2MASS J06465883+0119342"
  - "AllWISE J064658.77+011934.5"
  - "UCAC4 457-022580"
summary_rows:
  - label: ASAS-SN
    value: "13.5 ± 0.4% of the light in 2014/15, 4.3 ± 0.7% in 2025/26"
    dim: "Light lost at the middle of the main eclipse. Seasons run from July to June"
  - label: TESS
    value: "11% in December 2018, 9% in 2020, 6% in 2024, 4 to 5% in late 2026"
    dim: "The scale is uncertain by 5 to 15% of each depth"
  - label: Length of the main eclipse
    value: "2.35 to 1.8 hours, December 2018 to late 2026"
    dim: "TESS"
  - label: Period
    value: "1.0790220 d"
    dim: "G = 13.6, about 2,000 pc"
  - label: Cause
    value: "unknown"
    dim: "A tipping orbit would fit; no third star is shown"
viewer_data:
  export_pill: "V507 Mon: eclipses fading from about 14% of the light to 4 to 5%"
  plot:
    mode: timeseries
    title: "Light lost at the middle of the main eclipse, survey by survey"
    x_label: "Year"
    y_label: "Light lost (%, bars: 1 standard error)"
    x_min: 2014
    x_max: 2027.8
    y_min: 0
    y_max: 18
    legend_pos: top-right
    series:
      - label: "ASAS-SN"
        color: "#f47230"
        style: points
        points: [[2015.08, 13.5, 0.4], [2015.98, 11.7, 1.1], [2016.96, 9.8, 0.9], [2018.03, 11.8, 0.7], [2018.95, 9.5, 0.6], [2019.90, 9.6, 0.9], [2021.07, 8.2, 0.9], [2022.16, 7.4, 0.8], [2023.04, 6.7, 0.8], [2024.12, 6.2, 0.5], [2025.03, 5.9, 0.4], [2025.93, 4.3, 0.7], [2026.79, 2.1, 1.5]]
      - label: "ZTF"
        color: "#008a17"
        style: points
        points: [[2018.27, 10.8, 1.2], [2018.88, 11.1, 0.7], [2020.03, 10.3, 0.7], [2021.04, 8.8, 0.4], [2021.95, 9.8, 0.8], [2022.85, 6.8, 0.6], [2025.00, 5.6, 0.5]]
      - label: "Gaia"
        color: "#f2a600"
        style: points
        points: [[2015.00, 15.1, 0.7], [2019.37, 10.0, 1.3], [2019.89, 10.2, 0.8]]
      - label: "TESS"
        color: "#00b894"
        style: points
        points: [[2018.98, 11.1, 0.1], [2021.00, 9.0, 0.1], [2025.00, 5.8, 0.1], [2026.92, 4.3, 0.1]]
reproduce:
  command: "python3 findings/code/v507-mon-fading-eclipses/verify.py"
  files:
    - path: findings/code/v507-mon-fading-eclipses/verify.py
      label: "Recomputes the quoted numbers from the tables here (standard library, seconds)"
    - path: findings/code/v507-mon-fading-eclipses/depth_per_season.csv
      label: "Light lost at mid-eclipse for every season and survey, with errors"
    - path: findings/code/v507-mon-fading-eclipses/eclipse_points.csv
      label: "Brightness near the main eclipse: ASAS-SN, ZTF, Gaia"
    - path: findings/code/v507-mon-fading-eclipses/tess_light_curves.csv
      label: "TESS light curves of V507 Mon and the star 21 arcseconds away"
    - path: findings/code/v507-mon-fading-eclipses/comparison_stars.csv
      label: "The same measurement on comparison stars: eight in ASAS-SN, two in ZTF, four in Gaia"
    - path: findings/code/v507-mon-fading-eclipses/plates.csv
      label: "Brightness on Hamburg and Harvard photographic plates"
    - path: findings/code/v507-mon-fading-eclipses/searches.json
      label: "Log of the catalogue and literature searches"
    - path: findings/code/v507-mon-fading-eclipses/README.md
      label: "Data, method and limits in more detail"
  data_inputs: "ASAS-SN Sky Patrol; ZTF light curves (IRSA); Gaia DR4 epoch photometry; TESS full-frame images, sectors 6, 33, 87 and 111 (TESScut); APPLAUSE DR4; DASCH DR7"
credit:
  observed_by: "ASAS-SN; ZTF; ESA Gaia; NASA TESS; Hamburg Observatory (APPLAUSE); Harvard College Observatory (DASCH)"
  measured_by: "Josh Ludan, with AI agents (Claude), from public data"
  found_by: "Binary: Wachmann 1966 (HBV 449). Fading: Josh Ludan, with AI agents (Claude)"
data:
  survey: "ASAS-SN; ZTF; Gaia; TESS; APPLAUSE; DASCH"
  release: "ASAS-SN Sky Patrol to December 2026; ZTF public data to October 2025; Gaia DR4; TESS sectors 6, 33, 87 and 111; APPLAUSE DR4; DASCH DR7"
  usage_rules: "Public data; credit the surveys and ESA/Gaia/DPAC"
known_check:
  date: "2026-12-23"
  sources: ["SIMBAD", "VSX", "GCVS", "VizieR", "Gaia DR3", "Gaia DR4", "NASA ADS", "arXiv", "Zenodo", "GitHub", "Skydex"]
  result: "Known eclipsing binary (GCVS and VSX: 1.0790233 d, 13.7 to 14.3 mag on photographic plates, no remark on a change). The ASAS-SN catalogue of variable stars gives the same period but a range of only 0.09 mag, with no remark on the difference. SIMBAD lists 11 papers, none about a change by title. ADS finds the name in three papers and the Gaia number in one, which shows the December 2018 TESS light curve as a detached eclipsing binary (Bouma et al. 2019, ApJS 245, 13). We found no report that its eclipses change. It is not among the seven binaries with changing eclipse depth of Baum et al. 2025, nor in the open Zenodo records on eclipses and triple stars that we searched. Gaia DR4 lists it as an eclipsing binary with twice the true period (2.158 d) and lists no third star. Not reached: Wachmann's paper of 1966 itself; Zenodo record 25401404 (124 multiple-star candidates, closed), which could contain this star; the 2026 TESS binary list in ApJS 285, 5; the light-curve sheets of the German variable-star association BAV, which may show the eclipses of 2008 and 2009; ATLAS photometry. Full log: findings/code/v507-mon-fading-eclipses/searches.json."
reported_to: "not yet"
---

## Plain-language summary

V507 Mon is a known star and a known eclipsing binary: two stars that circle each other every 1.079 days and block each other's light in turn. Our finding is only that its eclipses are fading: the main one took about 14 to 15% of the light in 2014/15 and 4 to 5% in late 2026.

## Introduction

When the orbit of a close pair tips, its eclipses can deepen or fade, as in HS Hydrae (Davenport et al. 2021, AJ 162, 189); Baum et al. 2025 (AJ 170, 331) list seven binaries with changing depth. V507 Mon (HBV 449) has been known as eclipsing since Wachmann (1966); we found no report that its eclipses change.

## Methods

We fitted a smooth dip to public ASAS-SN, ZTF and Gaia measurements, separately for every survey and season. These fits share the period, the eclipse time and a fixed length of 2.5 hours, but no star model; 2.0 or 2.8 hours give similar trends. In TESS, the slow rise and fall between eclipses is removed first, length and centre are free too, and the star 21 arcseconds away was measured alongside. Comparison stars were measured alike: eight in ASAS-SN, two in ZTF, four in Gaia.

## Results

**ASAS-SN, ZTF, Gaia and TESS each show the fading in their own data,** by 0.8 to 1.0% of the light per year. No comparison star shows a significant trend.

| Season (July to June) | ASAS-SN | ZTF | Gaia | TESS |
|---|---|---|---|---|
| 2014/15 | 13.5 ± 0.4 |  | 15.1 ± 0.7 |  |
| 2015/16 | 11.7 ± 1.1 |  |  |  |
| 2016/17 | 9.8 ± 0.9 |  |  |  |
| 2017/18 | 11.8 ± 0.7 | 10.8 ± 1.2 |  |  |
| 2018/19 | 9.5 ± 0.6 | 11.1 ± 0.7 | 10.0 ± 1.3 | 11.1 ± 0.1 |
| 2019/20 | 9.6 ± 0.9 | 10.3 ± 0.7 | 10.2 ± 0.8 |  |
| 2020/21 | 8.2 ± 0.9 | 8.8 ± 0.4 |  | 9.0 ± 0.1 |
| 2021/22 | 7.4 ± 0.8 | 9.8 ± 0.8 |  |  |
| 2022/23 | 6.7 ± 0.8 | 6.8 ± 0.6 |  |  |
| 2023/24 | 6.2 ± 0.5 |  |  |  |
| 2024/25 | 5.9 ± 0.4 | 5.6 ± 0.5 |  | 5.8 ± 0.1 |
| 2025/26 | 4.3 ± 0.7 |  |  |  |
| 2026/27 | 2.1 ± 1.5 |  |  | 4.3 ± 0.1 |

Percent of the light lost at mid-eclipse, with standard errors (TESS: scatter only).

**The eclipses also became shorter.** In TESS the main eclipse shrank from 2.35 ± 0.01 to 1.81 ± 0.03 hours (scatter only). The second one faded from 1.6 to 0.4%, still about half-way between main eclipses. Added light from another star would not shorten eclipses, and would also have flattened the light's rise and fall between them, which kept about 90% of its size.

**Old plates, a side note.** Hamburg plates (1948 to 1964) and Harvard plates (1940 to 1989) show deeper eclipses, about 0.3 to 0.6 mag, roughly a quarter to 40% of the light. But Harvard plates of 1925 to 1940 show no clear eclipse (0.1 ± 0.1 mag). Either the depth varied before, or some plates mislead.

## Discussion

**Limits.** Gaia caught only five passes through an eclipse. ASAS-SN changed filter and cameras in 2018; its newer data alone show the fading clearly, the older only weakly. TESS depths depend by 5 to 15% on how neighbouring light is removed: from 2018 to 2020 one public reduction (QLP) shows almost no change, another (Sky Patrol) a drop of 16%. QLP too shows shortening eclipses, and 6 to 7% by 2024.

**The cause is unknown.** An orbit tipping by about 5 to 6.5° since 2015 (our estimate) would explain shorter, shallower eclipses. A slowly turning oval orbit fits badly, because both eclipses fade together. A third star could do the tipping: Gaia finds the star's position disturbed (RUWE 1.66), but lists no third star; TESS eclipse times, steady to about 3 minutes, neither show nor exclude one.

Velocities over one season would test this: a third star with 10 to 40% of the total mass, close enough to tip the orbit this fast, could swing the pair's average velocity by roughly 7 to 25 km/s (our estimate).
