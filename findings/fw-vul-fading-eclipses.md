---
id: fw-vul-fading-eclipses
name: "FW Vul (TIC 216098513), a known binary whose eclipses faded from about 44% of the light to about 9%"
short_description: "ASAS-SN and ZTF independently detected a known double star's eclipses fading; 1950s plates show them 4 times deeper."
claim: "ASAS-SN shows the main eclipse of the known 4.526-day eclipsing binary FW Vul shrinking from about 14% of the light in 2018-2019 to about 9% in 2025-2026; ZTF independently shows it shrinking from about 15% in 2018-2019 to about 11% in 2022-2025 (about 3 sigma), and TESS finds both eclipses about a tenth shallower in 2021-2022 than in 2019. On photographic plates from 1930 to 1991 it took about 44 to 47%, a comparison between blue plates and modern cameras. The orbit is probably tipping out of our line of sight; Gaia's published orbit of a third star makes that star a possible cause, not a proven one."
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
  figure: "findings/assets/fw-vul-fading-eclipses/figure.webp"
  figure_caption: "Top: light lost in the middle of the main eclipse since 1930. Bottom: the main eclipse in four eras, on one scale. Dots are single measurements, black lines the fitted dip. TESS bars allow for its uncertain scale."
coords:
  ra_deg: 295.213536
  dec_deg: 27.217025
  epoch_mjd: null
identifiers:
  - "FW Vul"
  - "TIC 216098513"
  - "Gaia DR4 2025117972507515264"
  - "Gaia DR3 2025117972507515264"
  - "2MASS J19405125+2713014"
  - "AllWISE J194051.21+271301.8"
  - "UCAC4 587-090775"
  - "GSC 02147-01068"
  - "SV* HBV 360"
summary_rows:
  - label: ASAS-SN
    value: "13.9 ± 0.4% of the light in 2018-2019, 8.9 ± 0.7% in 2025-2026"
    dim: "Light lost at the middle of the main eclipse"
  - label: ZTF
    value: "15.5 ± 0.7% in 2018-2019, 11.3 ± 0.4% in 2022-2025"
    dim: "Corrected with seven comparison stars in the same images; the fading is about 3 sigma"
  - label: TESS
    value: "13.2% in 2019, 11.7% in 2021, 12.1% in 2022"
    dim: "The scale is uncertain by 5 to 8% of each depth"
  - label: Photographic plates
    value: "44 ± 4% in 1948-1965 (Hamburg), 47 ± 7% in 1970-1991 (Harvard)"
    dim: "Blue light; colour can explain only a few of these percent"
  - label: Period
    value: "4.526148 d"
    dim: "G = 12.3, about 1,200 pc"
  - label: Cause
    value: "probably a tipping orbit"
    dim: "Gaia lists a third star's orbit of 589 days; the link is not shown"
viewer_data:
  export_pill: "FW Vul: eclipses fading from about 44% of the light to about 9%"
  plot:
    mode: timeseries
    title: "Light lost at the middle of the main eclipse, survey by survey"
    x_label: "Year"
    y_label: "Light lost (%, bars: 1 standard error)"
    x_min: 1928
    x_max: 2030
    y_min: 0
    y_max: 60
    legend_pos: top-right
    series:
      - label: "Harvard plates"
        color: "#257de0"
        style: points
        points: [[1935.0, 43.5, 5.0], [1947.5, 44.7, 9.8], [1981.0, 47.1, 7.1]]
      - label: "Hamburg plates"
        color: "#8a63d2"
        style: points
        points: [[1957.0, 44.0, 3.8]]
      - label: "ASAS-3"
        color: "#f2a600"
        style: points
        points: [[2005.5, 18.8, 4.4]]
      - label: "ASAS-SN"
        color: "#f47230"
        style: points
        points: [[2015.5, 14.1, 0.6], [2016.5, 14.3, 1.9], [2017.5, 13.2, 0.5], [2018.5, 14.2, 0.7], [2019.5, 14.0, 0.5], [2021.5, 12.1, 0.6], [2022.5, 11.7, 0.4], [2023.5, 10.7, 1.1], [2024.5, 11.1, 0.6], [2025.5, 9.9, 1.0], [2026.5, 7.5, 0.6]]
      - label: "ZTF"
        color: "#008a17"
        style: points
        points: [[2019.0, 15.5, 0.7], [2021.0, 12.2, 0.8], [2023.0, 11.4, 0.5], [2025.0, 11.2, 0.8]]
      - label: "TESS"
        color: "#00b894"
        style: points
        points: [[2019.58, 13.2, 0.7], [2021.60, 11.7, 0.6], [2022.56, 12.1, 0.6]]
reproduce:
  command: "python3 findings/code/fw-vul-fading-eclipses/verify.py"
  files:
    - path: findings/code/fw-vul-fading-eclipses/verify.py
      label: "Recomputes the quoted numbers from the tables here (standard library, seconds)"
    - path: findings/code/fw-vul-fading-eclipses/depth_per_season.csv
      label: "Light lost at mid-eclipse for every survey and period, both eclipses, with errors"
    - path: findings/code/fw-vul-fading-eclipses/eclipse_points.csv
      label: "Brightness near both eclipses: plates, ASAS-3, ASAS-SN, ZTF, WISE, Gaia"
    - path: findings/code/fw-vul-fading-eclipses/tess_light_curves.csv
      label: "TESS light curves of FW Vul and two comparison stars near the eclipses"
    - path: findings/code/fw-vul-fading-eclipses/comparison_stars.csv
      label: "The same measurement on comparison stars in ASAS-SN and ZTF"
    - path: findings/code/fw-vul-fading-eclipses/tilt_model.py
      label: "Estimate of the change in tilt from two round stars (needs numpy and scipy)"
    - path: findings/code/fw-vul-fading-eclipses/searches.json
      label: "Log of the catalogue and literature searches"
    - path: findings/code/fw-vul-fading-eclipses/README.md
      label: "Data, method and limits in more detail"
  data_inputs: "DASCH DR7; APPLAUSE DR4; ASAS-3; ASAS-SN Sky Patrol; ZTF light curves (SNAD copy); AllWISE and NEOWISE; Gaia DR4 epoch photometry; TESS full-frame images, sectors 14, 41 and 54 (TESScut); QLP light curves as a check"
credit:
  observed_by: "Harvard College Observatory (DASCH); Hamburg Observatory (APPLAUSE); ASAS; ASAS-SN; ZTF; WISE/NEOWISE; ESA Gaia; NASA TESS"
  measured_by: "Josh Ludan, with AI agents (Claude), from public data"
  found_by: "Binary: Wachmann. Third-star orbit: Gaia; Czavalinga et al. 2023. Fading: Josh Ludan, with AI agents (Claude)"
data:
  survey: "DASCH; APPLAUSE; ASAS-3; ASAS-SN; ZTF; WISE; Gaia; TESS"
  release: "DASCH DR7; APPLAUSE DR4; ASAS-3; ASAS-SN Sky Patrol to 2026; ZTF public data to October 2025; AllWISE and NEOWISE; Gaia DR4; TESS sectors 14, 41 and 54"
  usage_rules: "Public data; credit the surveys and ESA/Gaia/DPAC"
known_check:
  date: "2026-12-23"
  sources: ["VSX", "GCVS", "VizieR", "SIMBAD", "Gaia DR3", "Gaia DR4", "NASA ADS", "arXiv", "Zenodo", "GitHub", "Skydex"]
  result: "Known eclipsing binary (GCVS and VSX: 4.526148 d, 12.7 to 13.4 mag on photographic plates, second eclipse to 12.9, no remark on a change). The ASAS-SN catalogue of variable stars gives a range of only 0.08 mag, with no remark on the difference. The outer orbit is known: Gaia DR3 (621 d), Gaia DR4 (589 d) and the list of triple candidates of Czavalinga et al. 2023 (A&A 670, A75). ADS finds the name in one paper, on identifications (IBVS 4675); SIMBAD lists 12, none on a change by its title. One of them, a catalogue of oval orbits (Kim et al. 2018, ApJS 235, 41), already has the second eclipse slightly off-centre. We found no earlier report that its eclipses change; it is not among the seven binaries of Baum et al. 2025, nor in the open Zenodo records on changing eclipses and Gaia triples that we searched. Not reached: Wachmann's paper of 1964 itself; the Czech O-C gateway (moved) and the BAV light-curve sheets; Zenodo record 25401404 (124 multiple-star candidates, closed), which could contain this star. ATLAS photometry was not used. Full log: findings/code/fw-vul-fading-eclipses/searches.json."
reported_to: "not yet"
---

## Plain-language summary

FW Vul is a known eclipsing binary, described by Wachmann in 1964: two stars that circle each other every 4.5 days and block each other's light in turn. Our finding is only that its eclipses are fading: the main one took about 44% of the light on photographic plates of the 1950s and takes about 9% in 2025 and 2026.

## Introduction

When the orbit of a close pair tips, its eclipses can deepen or fade, as in HS Hydrae (Davenport et al. 2021, AJ 162, 189). FW Vul was catalogued with eclipses of 0.7 and 0.2 magnitudes (Wachmann 1964). Czavalinga et al. (2023, A&A 670, A75) list it as a possible triple, from Gaia's orbit; we found no earlier report that its eclipses change.

## Methods

We fitted the same smooth dip to every survey separately. Period, eclipse times and length (4.6 hours) are shared; in TESS the length is free. ZTF was corrected with seven comparison stars in the same images. The same fit on 11 other ASAS-SN stars shows no comparable fading.

## Results

**ASAS-SN and ZTF each show the main eclipse fading in their own data, and TESS points the same way.** ASAS-SN, with a new filter and cameras from 2018, shows no clear change until 2019 and a fall since, also without 2026. ZTF's drop lies mostly before 2022.

| Years | Survey | Main eclipse (%) | Second eclipse (%) |
|---|---|---|---|
| 1930-1939 | Harvard plates | 44 ± 5 | 12 ± 8 |
| 1948-1965 | Hamburg plates | 44 ± 4 | 15 ± 4 |
| 1970-1991 | Harvard plates | 47 ± 7 | 17 ± 16 |
| 2003-2007 | ASAS-3 | 19 ± 4 | 17 ± 4 |
| 2015-2017 | ASAS-SN | 13.9 ± 0.6 | 8.2 ± 0.9 |
| 2018-2019 | ASAS-SN | 13.9 ± 0.4 | 6.6 ± 0.4 |
| 2025-2026 | ASAS-SN | 8.9 ± 0.7 | 4.1 ± 0.6 |
| 2018-2019 | ZTF | 15.5 ± 0.7 | 8.4 ± 1.6 |
| 2022-2025 | ZTF | 11.3 ± 0.4 | 6.1 ± 0.5 |
| 2019 | TESS | 13.2 ± 0.4 | 8.8 ± 0.1 |
| 2021 | TESS | 11.7 ± 0.1 | 7.8 ± 0.1 |
| 2022 | TESS | 12.1 ± 0.1 | 7.9 ± 0.1 |

Light lost at mid-eclipse, with standard errors (TESS: scatter only, without its uncertain scale).

**The clock is steady.** The catalogue's eclipse of 1953 and its period predict TESS's eclipses to about 11 minutes, so the plates were read at the right moments.

## Discussion

**Limits.** ZTF sees FW Vul near its bright limit; its fading stands about 3 sigma above the scatter of the comparison stars. The large drop rests on comparing blue plates with modern cameras. Colour cannot explain it: Gaia saw one eclipse in 2017 only 1.07 times deeper in blue than in red, and our two-star model allows at most 1.14 times. A star 3.8 arcseconds away adds about 12% of light in ASAS-SN, ASAS-3 and on the plates, making those depths about a tenth too small in every era. ASAS-3 caught only four points in the main eclipse and two in the second. TESS's scale is uncertain by 5 to 8% between visits, nearly as much as its drop; fitted with a fixed shape, its eclipses also shortened by 0.1 to 0.2 hours, whatever the scale. WISE shows no clear trend.

**Cause.** Both eclipses fade, and a tilt changing by roughly 4 to 7° since the 1950s would fit (our estimate). A tipping orbit should also have given longer eclipses then; the plates are too sparse to tell. Gaia DR4 lists an orbit of 589 days for a third star. It could tip the pair fast enough if the two orbits are misaligned by at least about 10° (our estimate), which is not known. TESS's eclipses keep time within 2 minutes, although light travel in this orbit alone would shift them by up to 6. The third star's pull could hide this, but three visits cannot show it, so the link stays open.

Velocities over two years would test the third star: the pair's average velocity should range over about 18 km/s.
