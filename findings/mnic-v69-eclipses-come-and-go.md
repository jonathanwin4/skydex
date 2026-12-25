---
id: mnic-v69-eclipses-come-and-go
name: "MNIC V69 (TIC 421860644), a known binary whose eclipses faded in the 1930s, came back and are fading again"
short_description: "ASAS-SN and TESS independently detected a known double star's eclipses fading, as they did once before in the 1930s."
claim: "ASAS-SN shows the main eclipse of the known 3.69-day eclipsing binary MNIC V69 shrinking from 40% of the light in 2016 to 21% in 2026; TESS independently shows it shrinking from 35% in 2019 to 24% in 2024, and getting shorter. On Harvard plates it took about half of the light in 1925-1931; from 1940 to 1989, with plates from Hamburg and Bamberg added, it took on average only about 9% (at most 17%). The orbit is probably tipping to and fro; a third star could do that, but none is shown."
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
  figure: "findings/assets/mnic-v69-eclipses-come-and-go/figure.webp"
  figure_caption: "Top: light lost at mid-eclipse over a century. The open diamond is the depth in the star index VSX, drawn at the time of its listed eclipse; the depth may come from another year. Bottom: the main eclipse in four eras, on one scale; five plate measurements above the top edge are not shown. On the older plates it comes about 1.5 hours early."
coords:
  ra_deg: 334.899026
  dec_deg: 57.385713
  epoch_mjd: null
identifiers:
  - "MNIC V69"
  - "TIC 421860644"
  - "Gaia DR4 2198515972683388928"
  - "Gaia DR3 2198515972683388928"
  - "ASASSN-V J221935.74+572308.7"
  - "ATO J334.8990+57.3857"
  - "2MASS J22193576+5723086"
  - "AllWISE J221935.77+572308.5"
  - "UCAC4 737-084095"
summary_rows:
  - label: ASAS-SN
    value: "40% of the light in 2016, 21% in 2026"
    dim: "Light lost at the middle of the main eclipse. Errors 2 to 3 points"
  - label: TESS
    value: "35% in 2019, 28% in 2022, 24% in 2024"
    dim: "The eclipse also shortened, from 5.25 to 4.99 hours"
  - label: Old plates
    value: "about 48% in 1925-1931, 23% in 1932-1939, about 9% in 1940-1989"
    dim: "Harvard; from 1940 also Hamburg and Bamberg. 1940-1989: more than 17% on average is excluded"
  - label: Period
    value: "3.693602 d"
    dim: "G = 12.4, about 1,170 pc"
  - label: Cause
    value: "not settled"
    dim: "Probably a tipping orbit; a third star is not shown"
viewer_data:
  export_pill: "MNIC V69: eclipses that faded in the 1930s, came back and are fading again"
  plot:
    mode: timeseries
    title: "Light lost at the middle of the main eclipse over a century"
    x_label: "Year"
    y_label: "Light lost (%, bars: 1 standard error)"
    x_min: 1922
    x_max: 2030
    y_min: -8
    y_max: 60
    legend_pos: top-right
    series:
      - label: "Harvard plates"
        color: "#257de0"
        style: points
        points: [[1928.5, 47.7, 5.9], [1936.0, 23.3, 5.9], [1947.5, 9.8, 4.5], [1980.0, 11.3, 8.6]]
      - label: "Hamburg and Bamberg plates"
        color: "#338ced"
        style: points
        points: [[1960.5, 7.3, 13.4]]
      - label: "WISE"
        color: "#191919"
        style: points
        points: [[2010.52, 42.8, 3.5], [2015.51, 36.5, 1.2], [2018.74, 35.6, 2.5], [2020.8, 28.8, 1.9], [2023.49, 27.9, 3.1]]
      - label: "ASAS-SN"
        color: "#f47230"
        style: points
        points: [[2016.82, 39.8, 1.8], [2017.4, 39.2, 1.8], [2018.72, 35.6, 1.4], [2019.56, 33.5, 1.0], [2020.69, 31.1, 1.2], [2021.62, 30.7, 1.3], [2022.73, 28.2, 2.1], [2023.67, 25.2, 1.2], [2024.75, 25.0, 1.2], [2025.9, 20.4, 2.1], [2026.52, 20.8, 2.1]]
      - label: "TESS"
        color: "#00b894"
        style: points
        points: [[2019.73, 35.7, 0.2], [2019.8, 34.7, 0.2], [2022.71, 28.6, 0.2], [2022.79, 28.1, 0.2], [2024.2, 25.1, 0.2], [2024.27, 25.4, 0.2], [2024.72, 24.1, 0.2], [2024.79, 23.9, 0.2]]
reproduce:
  command: "python3 findings/code/mnic-v69-eclipses-come-and-go/verify.py"
  files:
    - path: findings/code/mnic-v69-eclipses-come-and-go/verify.py
      label: "Recomputes the quoted numbers from the tables here (standard library, under a minute)"
    - path: findings/code/mnic-v69-eclipses-come-and-go/depth_per_season.csv
      label: "Depth of both eclipses for every survey and season, with errors and limits"
    - path: findings/code/mnic-v69-eclipses-come-and-go/eclipse_points.csv
      label: "Brightness near both eclipses: ASAS-SN, WISE, Gaia"
    - path: findings/code/mnic-v69-eclipses-come-and-go/plates.csv
      label: "Brightness on Harvard, Hamburg, Bamberg and other plates, 1891 to 1989"
    - path: findings/code/mnic-v69-eclipses-come-and-go/tess_light_curve.csv
      label: "TESS brightness near both eclipses, eight sectors"
    - path: findings/code/mnic-v69-eclipses-come-and-go/tess_eclipse_times.csv
      label: "Time of every eclipse in TESS, measured in two ways"
    - path: findings/code/mnic-v69-eclipses-come-and-go/comparison_stars.csv
      label: "The same measurement on 48 other known binaries in ASAS-SN"
    - path: findings/code/mnic-v69-eclipses-come-and-go/comparison_stars_plates.csv
      label: "The same on 19 other known binaries on Harvard plates"
    - path: findings/code/mnic-v69-eclipses-come-and-go/tess_comparison_star.csv
      label: "Eclipse times and depths of the nearby binary MNIC V64 in TESS"
    - path: findings/code/mnic-v69-eclipses-come-and-go/searches.json
      label: "Log of the catalogue and literature searches"
    - path: findings/code/mnic-v69-eclipses-come-and-go/README.md
      label: "Data, method and limits in more detail"
  data_inputs: "DASCH DR7 (Harvard plates); APPLAUSE DR4 (Hamburg, Bamberg and other plates); AllWISE and NEOWISE; ASAS-SN Sky Patrol; TESS full-frame images, sectors 16, 17, 56, 57, 76, 77, 83 and 84 (QLP light curves, TESScut); Gaia DR4 epoch photometry; VSX"
credit:
  observed_by: "Harvard College Observatory (DASCH); Hamburg and Bamberg observatories (APPLAUSE); WISE/NEOWISE; ASAS-SN; NASA TESS; ESA Gaia"
  measured_by: "Josh Ludan, with AI agents (Claude), from public data"
  found_by: "Binary: listed in the AAVSO variable star index VSX under the name MNIC, the AAVSO observer code of N. Mishevskiy. Changing eclipses: Josh Ludan, with AI agents (Claude)"
data:
  survey: "DASCH; APPLAUSE; WISE; ASAS-SN; TESS; Gaia"
  release: "DASCH DR7; APPLAUSE DR4; AllWISE; NEOWISE to 2024; ASAS-SN Sky Patrol to December 2026; TESS sectors 16 to 84; Gaia DR4"
  usage_rules: "Public data; credit the surveys, AAVSO VSX and ESA/Gaia/DPAC"
known_check:
  date: "2026-12-23"
  sources: ["VSX (VizieR copy)", "SIMBAD", "VizieR", "Gaia DR3", "Gaia DR4", "NASA ADS", "arXiv", "Zenodo", "VarAstro", "GitHub", "Skydex"]
  result: "Known eclipsing binary (VSX: type EA, 3.693605 d, 12.45 to 13.10 mag in V, eclipse timed in June 1999). The ASAS-SN catalogue of variable stars lists it with a wrong period (0.761 d) and 0.35 mag. Gaia DR4 lists it as an eclipsing binary with half the true period, and lists no third star. SIMBAD does not have the star. ADS full text, arXiv, Zenodo, GitHub and Skydex give nothing under its names and numbers. It is not in the lists of TESS, ZTF, Gaia, multiple and doubly eclipsing binaries that we could open, nor among the seven binaries with changing eclipse depth of Baum et al. 2025. We found no earlier report that its eclipses change. Not reached: the live VSX page and its revision history; the light curve behind the VSX depth; the NSVS server; the Czech O-C gateway; Zenodo record 25401404 (124 multiple-star candidates among known eclipsing binaries, closed), which could contain this star; ATLAS photometry. Full log: findings/code/mnic-v69-eclipses-come-and-go/searches.json."
reported_to: "not yet"
---

## Plain-language summary

MNIC V69 is a known eclipsing binary, listed in the star index VSX: two stars that circle each other every 3.69 days and block each other's light in turn. We find that its eclipses come and go: deep around 1928, shallow for decades from 1940, deep again by 2010, and now fading again.

## Introduction

When the orbit of a close pair tips to and fro, its eclipses can fade, stop and return. Known cases are SS Lacertae (Milone et al. 2000, AJ 119, 1405) and HS Hydrae (Davenport et al. 2021, AJ 162, 189). VSX lists MNIC V69 with eclipses 0.65 mag deep; we found no earlier report that they change.

## Methods

We folded public measurements on one period and fitted one eclipse shape to every survey and era, with depth free; in TESS, length and time too. Plate errors are the scatter found at 200 other times in the orbit; artificial eclipses show how deep a missed one could be. One clock fits all TESS eclipses within about 4 minutes; on it the plate eclipses of 1925-1931 come about 1.5 hours early, so the plate fits allow 1.8 hours of shift. For comparison, 48 known binaries in ASAS-SN, 19 on Harvard plates and one in TESS were measured alike.

## Results

**ASAS-SN and TESS each show today's fading in their own data; WISE shows it more weakly.** None of the 48 comparison binaries fades as clearly, and in TESS the nearby binary MNIC V64 keeps its depth and length.

| Years | Telescope | Depth of the main eclipse (mag) | Light lost | Deeper than this is excluded (95%) |
|---|---|---|---|---|
| 1925-1931 | Harvard plates | 0.70 ± 0.12 | 48% |  |
| 1932-1939 | Harvard plates | 0.29 ± 0.08 | 23% | 0.50 |
| 1940-1954 | Harvard plates | 0.11 ± 0.05 | 10% | 0.25 |
| 1955-1965 | Hamburg, Bamberg plates | 0.08 ± 0.16 | 7% | 0.45 |
| 1970-1989 | Harvard plates | 0.13 ± 0.10 | 11% | 0.30 |
| 1940-1989 | All plates together | 0.10 ± 0.04 | 9% | 0.20 |
| 2010 | WISE | 0.61 ± 0.07 | 43% |  |
| 2014-2016 | WISE | 0.49 ± 0.02 | 37% |  |
| 2022-2024 | WISE | 0.36 ± 0.05 | 28% |  |
| 2016 | ASAS-SN | 0.55 ± 0.03 | 40% |  |
| 2021 | ASAS-SN | 0.40 ± 0.02 | 31% |  |
| 2026 | ASAS-SN | 0.25 ± 0.03 | 21% |  |
| Late 2019 | TESS | 0.47 | 35% |  |
| 2022 | TESS | 0.36 | 28% |  |
| Late 2024 | TESS | 0.30 | 24% |  |

**The second eclipse fades too,** in TESS from 30% to 21% of the light, and both became about 5% shorter.

**From 1940 to 1989 the plates give 0.10 ± 0.04 mag on average.** Such shallow eclipses may never have stopped. Harvard's larger telescopes alone show the fall too: 0.70 ± 0.13 mag before 1932, 0.04 ± 0.10 mag from 1932 to 1954.

## Discussion

**Limits.** The depth of 1925-1931 rests on nine plates in seven eclipses. All nine are clearly faint; of 90 such plates outside the eclipses, one is. The plates after 1954 alone allow eclipses as deep as today's. The return is poorly dated: VSX gives an eclipse time in 1999, but not its data; our first deep measurement is one WISE eclipse in 2010. ASAS-SN's depth for 2016 also comes from one eclipse. Plates record blue light, which changes the depth by only about 0.05 mag (our estimate). ASAS-SN changed filter and cameras in 2018; its newer data alone show the fading. Neighbours' light makes the TESS depths uncertain, but could not shorten the eclipses.

**The cause is not settled.** An orbit tipping by roughly half a degree a year (a simple model) would explain shallower, shorter eclipses, and a third star could do the tipping. In 2024 both eclipses drift together by two to three minutes within weeks, unlike those of MNIC V64. A third star could cause this, but its period stays open (94 and 189 days fit equally well), and Gaia shows no sign of it (a light one could escape). If the 1930s and today are the same part of one swing, it takes roughly 90 years, perhaps longer.

Eclipse times and velocities over one season would test this: a third star would shift both with one period.
