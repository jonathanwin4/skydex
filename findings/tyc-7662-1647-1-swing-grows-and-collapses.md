---
id: tyc-7662-1647-1-swing-grows-and-collapses
name: "TYC 7662-1647-1, a star whose heartbeat builds up for years, collapses and starts again"
short_description: "Gaia, ASAS-3 and TESS independently detected a likely Cepheid whose beat builds up for years, then collapses"
claim: "ASAS-3 (2000-2009) and Gaia (2014-2020) each watched the 1.638-day beat of TYC 7662-1647-1, a probable overtone Cepheid, grow for years and then lose most of its swing within about four months, in 2006 and 2017. TESS followed the next rise to 2023 and found it collapsed by 2025. All three rises double the swing every 1.1 years within the errors. Harvard plates independently show the same cycle, with collapses about 1934, 1940, 1945 and 1950. The rise since 2025 is slower so far, leaving the next collapse uncertain."
claim_type: measurement
kind: Cepheid with a swing that grows and collapses
uat:
  - Cepheid variable stars
  - Stellar pulsations
moving: false
discoverer: "Josh Ludan (@JMRLudan), with AI agents (Claude)"
discovered_date: "2026-12-23"
viewer: figure
images:
  cutout: null
  fov_arcsec: 120
  survey: auto
  figure: "findings/assets/tyc-7662-1647-1-swing-grows-and-collapses/figure.webp"
  figure_caption: "Top: full swing of the 1.638-day beat on a logarithmic scale, where growth at a steady rate is a straight line. Each telescope sees another colour, so heights differ from one to the next; slopes do not. The fitted lines run on a little past the last point used. Open triangles are upper limits, bars 1 standard error. Bottom left: the beat in TESS light at a high and a low time, same scale. Bottom right: swing on Harvard plates, season by season; the curves grow at the rate measured by TESS and drop at the four dates shown."
coords:
  ra_deg: 128.489047
  dec_deg: -38.527783
  epoch_mjd: null
identifiers:
  - "TYC 7662-1647-1"
  - "TIC 185024046"
  - "ASAS J083357-3831.7"
  - "Gaia DR4 5529523007785725824"
  - "Gaia DR3 5529523007785725824"
  - "2MASS J08335737-3831400"
  - "AllWISE J083357.38-383140.0"
  - "ASASSN-V J083357.47-383140.3"
  - "GDS_J0833573-383140"
  - "UCAC4 258-030804"
  - "USNO-B1.0 0514-0151211"
  - "GSC 07662-01647"
summary_rows:
  - label: Beat
    value: "1.6382 days"
    dim: "Strays by at most 0.06 beats from one clock, 2004 to 2026"
  - label: Growth of the swing
    value: "doubles every 1.1 years"
    dim: "ASAS-3, Gaia with Bochum, and TESS, three rises"
  - label: Collapse of 2006
    value: "0.46 to 0.10 mag"
    dim: "ASAS-3, January to May, green-yellow light"
  - label: Collapse of 2017
    value: "0.3 to 0.05 mag"
    dim: "Gaia, August to December, all visible light"
  - label: Cycle
    value: "about five to six years"
    dim: "Harvard: 1934, 1940, 1945, 1950. Today: 2006, 2011, 2017, 2023-2025"
reproduce:
  command: "python3 findings/code/tyc-7662-1647-1-swing-grows-and-collapses/verify.py"
  files:
    - path: findings/code/tyc-7662-1647-1-swing-grows-and-collapses/README.md
      label: "What each file is, tests and limits in more detail"
    - path: findings/code/tyc-7662-1647-1-swing-grows-and-collapses/verify.py
      label: "Recomputes every quoted number and compares it with the text (standard library, some seconds)"
    - path: findings/code/tyc-7662-1647-1-swing-grows-and-collapses/swings.csv
      label: "Swing by telescope and date, with errors"
    - path: findings/code/tyc-7662-1647-1-swing-grows-and-collapses/asas.csv
      label: "ASAS-3 light, 2000 to 2009"
    - path: findings/code/tyc-7662-1647-1-swing-grows-and-collapses/asas_neighbour.csv
      label: "The steady neighbour in ASAS-3"
    - path: findings/code/tyc-7662-1647-1-swing-grows-and-collapses/bochum.csv
      label: "Bochum light in two colours, 2011 to 2017, with two neighbours"
    - path: findings/code/tyc-7662-1647-1-swing-grows-and-collapses/gaia_dr4.csv
      label: "Gaia DR4 light in three bands, 2014 to 2020"
    - path: findings/code/tyc-7662-1647-1-swing-grows-and-collapses/tess.csv
      label: "Our photometry of ten TESS sectors, half-hour averages"
    - path: findings/code/tyc-7662-1647-1-swing-grows-and-collapses/tess_neighbour.csv
      label: "The steady neighbour in the same sectors"
    - path: findings/code/tyc-7662-1647-1-swing-grows-and-collapses/harvard.csv
      label: "The star on 972 Harvard plates, 1890 to 1989"
    - path: findings/code/tyc-7662-1647-1-swing-grows-and-collapses/harvard_neighbour.csv
      label: "The steady neighbour on 755 Harvard plates"
    - path: findings/code/tyc-7662-1647-1-swing-grows-and-collapses/harvard_cycle.csv
      label: "Dates of the collapses on the plates"
    - path: findings/code/tyc-7662-1647-1-swing-grows-and-collapses/harvard_trials.csv
      label: "300 artificial steady stars on the same plates"
    - path: findings/code/tyc-7662-1647-1-swing-grows-and-collapses/harvard_trials.py
      label: "Makes that table (needs numpy)"
    - path: findings/code/tyc-7662-1647-1-swing-grows-and-collapses/overtone_cepheids.csv
      label: "133 overtone Cepheids of Gaia DR4 for comparison"
    - path: findings/code/tyc-7662-1647-1-swing-grows-and-collapses/cepheid_kinds.csv
      label: "Brightness of each kind of Cepheid at this beat (OGLE, Large Magellanic Cloud)"
    - path: findings/code/tyc-7662-1647-1-swing-grows-and-collapses/cepheid_kinds.py
      label: "Makes that table (needs numpy)"
    - path: findings/code/tyc-7662-1647-1-swing-grows-and-collapses/harvard_plates.py
      label: "Fetches and selects the plates"
    - path: findings/code/tyc-7662-1647-1-swing-grows-and-collapses/tess_photometry.py
      label: "Measures the TESS images"
    - path: findings/code/tyc-7662-1647-1-swing-grows-and-collapses/make_figure.py
      label: "Draws the figure from these tables"
    - path: findings/code/tyc-7662-1647-1-swing-grows-and-collapses/searches.json
      label: "Log of the catalogue and literature searches"
  data_inputs: "ASAS-3 light curves; Gaia DR4 epoch photometry; Bochum Galactic Disk Survey (GAVO data centre); TESS full-frame images, sectors 8, 34, 35, 61, 62, 88, 89, 109, 110 and 111 (MAST TESScut); DASCH DR7 (Harvard plates); OGLE lists of Cepheids in the Large Magellanic Cloud"
credit:
  observed_by: "ASAS (University of Warsaw, Las Campanas); ESA Gaia; NASA TESS; Bochum Galactic Disk Survey (Ruhr University Bochum); Harvard College Observatory (DASCH)"
  measured_by: "Josh Ludan, with AI agents (Claude), from public light curves and TESS images"
  found_by: "Variable star: ASAS and VSX; first-overtone Cepheid: Gaia DR3 and DR4. Growth and collapse of the swing: Josh Ludan, with AI agents (Claude)"
data:
  survey: "ASAS-3; Gaia; TESS; Bochum Galactic Disk Survey; Harvard plates (DASCH)"
  release: "ASAS-3, 2000 to 2009; Gaia DR4; TESS sectors 8 to 111; Bochum survey, 2011 to 2017; DASCH DR7"
  usage_rules: "Public data. Credit ASAS, ESA/Gaia/DPAC, NASA/MIT/TESS and MAST, the Bochum Galactic Disk Survey and GAVO, OGLE, and DASCH (Harvard College Observatory)"
known_check:
  date: "2026-12-23"
  sources: ["VizieR (all tables by position)", "VSX (VizieR copy)", "Gaia DR3", "Gaia DR4", "OGLE list of Milky Way Cepheids", "VELOCE Cepheids (VizieR)", "arXiv", "Zenodo", "Crossref", "Skydex"]
  result: "Known variable star. VSX (VizieR copy) lists it as a spotted star (RS, 1.63821 d), Gaia DR3 and DR4 as a first-overtone Cepheid (1.63802 and 1.63825 d), ASAS-SN (II/366) as irregular without a period; each gives one swing. The OGLE list of Milky Way Cepheids and the VELOCE tables (J/A+A/686/A177, J/A+A/690/A284) do not contain it. We found no earlier report that its swing grows or collapses: nothing under its names on arXiv (8 names) and Zenodo (13 names), nor by position on Skydex; it is not named in the Gaia DR4 Cepheid paper (arXiv:2612.03559) or in the TESS study of overtone Cepheids (arXiv:2510.05017). NASA ADS full text (23 December 2026): no earlier report of this result under any of its names. Not reached: SIMBAD, KELT and SuperWASP light curves. Full log: findings/code/tyc-7662-1647-1-swing-grows-and-collapses/searches.json."
reported_to: "not yet"
---

## Plain-language summary

TYC 7662-1647-1 is an 11th-magnitude star in Vela. VSX lists it as a spotted, spinning star, Gaia as a Cepheid, a giant that swells and shrinks like a beating heart. Its 1.638-day beat builds up from almost nothing for years, collapses within about four months, and starts again.

## Introduction

Most Cepheids beat with much the same strength for as long as anyone has watched. This star is one of a handful in the Milky Way known to change strongly. Others are V473 Lyrae, in cycles of 3.3 and 14.5 years (arXiv:1406.0494), ASAS J160125-5150.3, every 3.4 years (Berdnikov et al. 2017, doi:10.1007/s10509-017-3088-x), and ASAS J103158-5814.7 (Shetye et al. 2024, arXiv:2405.19840).

## Methods

We measured the full swing of the beat in light curves from ASAS-3, Gaia and the Bochum survey, on the images of ten TESS sectors, and on 788 Harvard plates of 1924 to 1953. A neighbour of the same colour, treated alike, stays below 0.03 mag in ASAS-3 and below 0.001 mag in TESS.

## Results

| Years | Telescope | Swing grows (mag) | Growth a year | Collapse |
|---|---|---|---|---|
| 1924-1953 | Harvard, blue | to about 0.6 | 0.55 ± 0.10 | 1934, 1940, 1945, 1950 |
| 2000-2009 | ASAS-3, green-yellow | 0.03 to 0.46 | 0.60 ± 0.04 | 2006 |
| 2011-2017 | Bochum, red | 0.02 to 0.32 | 0.63 ± 0.03 | 2011, from three nights |
| 2014-2020 | Gaia, all visible | 0.08 to 0.30 | 0.63 ± 0.04 | 2017 |
| 2019-2026 | TESS, red | 0.013 to 0.17 | 0.635 ± 0.008 | 2023-2025, fall not seen |

**The growth is steady.** At a rate of 0.63 the swing doubles every 1.1 years, or gains 0.3% with each beat. The rises of 2001-2005, 2013-2017 and 2019-2023 share this rate within the errors; Bochum and Gaia saw the same one. In TESS a steady rate fits, while a straight-line rise misses by far. So do two close beats drifting in and out of step, which would also fade as slowly as they rise.

**The collapse is quick.** In ASAS-3 the swing fell from 0.46 mag in January 2006 to 0.10 ± 0.02 around the start of May. In Gaia it fell from 0.3 in August 2017 to 0.05 in December (two points each) and 0.02 in February.

**Harvard shows the same cycle.** The plates by themselves yield a beat of 1.6383 days. Its swing dropped from 0.54 ± 0.06 mag in 1939 to 0.13 ± 0.06 in 1941. Each collapse except that of 1934 stands out by itself; dates are good to about a year. They came every five to six years, much as now. None of 300 artificial steady stars imitates this.

## Discussion

**A pulsation, not spots.** By Gaia's distance the star is 30 to 35 times as wide as the Sun. To turn once in 1.638 days it would need some 1,000 km/s, over five times the speed that would tear it apart, and a companion would orbit inside it. Its true brightness matches overtone Cepheids of the same beat to 0.1 mag; older kinds of Cepheid would be 0.7 to 2 mag fainter.

**Limits.** We have no spectra. The OGLE list of Milky Way Cepheids lacks the star, which is too bright for OGLE's own survey. Whether it beats in the first or second overtone is open, and so is the cause of the cycle; a slow, lopsided modulation would look the same. The present rise looks slower: from 0.011 mag in early 2025 to 0.022 in late 2026, only 0.37 a year. Either the lowest point came after early 2025, or this rise differs.

At the usual pace the swing would reach 0.10 mag in red light in 2029 and collapse around 2030 or 2031; at today's slower pace, two to three years later. Nightly measurements then could catch a whole collapse.
