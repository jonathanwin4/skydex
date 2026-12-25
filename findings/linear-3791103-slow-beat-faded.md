---
id: linear-3791103-slow-beat-faded
name: "LINEAR 3791103: an RR Lyrae star whose slow beat almost died away while its fast beat took over"
short_description: "Harvard plates, LINEAR and Catalina independently show a star's slow beat, now almost gone; a faster beat took over"
claim: "Harvard plates (1925-1955) show the RR Lyrae star LINEAR 3791103 ruled by a slow beat of 0.4458 days (swing 0.85 ± 0.05 mag in blue light), with its fast beat of 0.3298 days below 0.25 mag. The LINEAR survey (2002-2008) independently lists 0.4413 days as its period, and Catalina independently shows the slow beat there: the stronger one in 2005-2006 (0.31 ± 0.06 mag), it fell below 0.05 mag by 2014-2016, while the fast beat rose from below 0.2 to 0.37 mag. That both slow periods belong to one beat is likely, not proven."
claim_type: measurement
kind: RR Lyrae star that changed its main pulsation mode
uat:
  - RR Lyrae variable stars
  - Stellar pulsations
  - Horizontal branch stars
moving: false
discoverer: "Josh Ludan (@JMRLudan), with AI agents (Claude)"
discovered_date: "2026-12-23"
viewer: figure
images:
  cutout: null
  fov_arcsec: 120
  survey: auto
  figure: "findings/assets/linear-3791103-slow-beat-faded/beats.webp"
  figure_caption: "Top: light of the star over two beats, on Harvard plates (slow beat) and in Catalina (fast beat), on one scale. Bottom: swing of the slow beat (blue) and the fast beat (orange) since 1925, with 1-sigma bars. Open circles do not stand above the noise; the two filled orange points before 1955 pass it only narrowly. Red light, as in TESS and most PTF points, shows smaller swings than green or blue light."
coords:
  ra_deg: 187.764715
  dec_deg: 4.676964
  epoch_mjd: null
identifiers:
  - "LINEAR 3791103"
  - "CSS J123103.5+044037"
  - "USNO-B1.0 0946-0205995"
  - "2MASS J12310355+0440371"
  - "AllWISE J123103.54+044037.1"
  - "UCAC4 474-048401"
  - "GSC 00292-00379"
  - "TIC 388925645"
  - "Gaia DR4 3707762360884979968"
  - "Gaia DR3 3707762360884979968"
  - "ASASSN-V J123103.60+044037.6"
summary_rows:
  - label: Slow beat, 1925-1955
    value: "0.85 ± 0.05 mag, every 0.4458 days"
    dim: "Harvard plates, blue light; the fast beat stayed below 0.25 mag"
  - label: Slow beat, 1963-1985
    value: "at most about 0.6 mag"
    dim: "Harvard plates, blue light"
  - label: Slow beat, 2005-2006
    value: "0.31 ± 0.06 mag, every 0.4413 days"
    dim: "Catalina, at the period LINEAR lists for 2002-2008; still stronger than the fast beat"
  - label: Slow beat, 2014-2016
    value: "below 0.05 mag"
    dim: "Catalina; Gaia DR4 light curve: 0.038 ± 0.006 mag in 2014-2017"
  - label: Fast beat today
    value: "0.37 mag, every 0.3298 days"
    dim: "Catalina and Gaia (0.45 mag in Gaia's blue light); below 0.2 mag in 2005-2006"
  - label: Trace in TESS
    value: "8 to 9% of the fast beat"
    dim: "2021 and 2025; 3% in 2020"
  - label: Known before
    value: "Star with two beats (2014)"
    dim: "Catalina catalogue, arXiv:1405.4290; the change was not noted"
reproduce:
  command: "python3 findings/code/linear-3791103-slow-beat-faded/verify.py"
  files:
    - path: findings/code/linear-3791103-slow-beat-faded/README.md
      label: "What each file is, tests and limits in more detail"
    - path: findings/code/linear-3791103-slow-beat-faded/verify.py
      label: "Recomputes the quoted numbers in under a minute (standard library)"
    - path: findings/code/linear-3791103-slow-beat-faded/swings.csv
      label: "Swing of both beats per telescope and season, with errors and noise"
    - path: findings/code/linear-3791103-slow-beat-faded/pulses_tess.csv
      label: "Both beats in three TESS sectors"
    - path: findings/code/linear-3791103-slow-beat-faded/harvard.csv
      label: "Light on 381 Harvard plates, 1887 to 1985"
    - path: findings/code/linear-3791103-slow-beat-faded/harvard_neighbours.csv
      label: "Four steady stars on the same plates"
    - path: findings/code/linear-3791103-slow-beat-faded/hamburg.csv
      label: "Light on ten Hamburg plates, 1916 to 1933"
    - path: findings/code/linear-3791103-slow-beat-faded/asas3.csv
      label: "ASAS-3 light, 2003 to 2009"
    - path: findings/code/linear-3791103-slow-beat-faded/catalina.csv
      label: "Catalina light, 2005 to 2016"
    - path: findings/code/linear-3791103-slow-beat-faded/ptf.csv
      label: "PTF light in two colours, 2009 to 2015"
    - path: findings/code/linear-3791103-slow-beat-faded/gaia_dr4.csv
      label: "Gaia DR4 light in three colours, 2014 to 2020"
    - path: findings/code/linear-3791103-slow-beat-faded/ztf.csv
      label: "ZTF light, 2018 to 2024"
    - path: findings/code/linear-3791103-slow-beat-faded/tess.csv
      label: "TESS light, half-hour averages, three sectors"
    - path: findings/code/linear-3791103-slow-beat-faded/make_figure.py
      label: "Draws the figure from these tables"
    - path: findings/code/linear-3791103-slow-beat-faded/searches.json
      label: "Log of the catalogue and literature searches"
  data_inputs: "DASCH DR7 (Harvard plates); APPLAUSE DR4 (Hamburg plates); LINEAR catalogue period (VizieR J/AJ/146/101); ASAS-3 V light curve; Catalina Surveys light curve; PTF light curves (IRSA); Gaia DR4 epoch photometry; ZTF light curves (IRSA); TESS full-frame images, sectors 23, 46 and 91 (MAST TESScut)"
credit:
  observed_by: "Harvard College Observatory (DASCH); Hamburg Observatory (APPLAUSE); LINEAR; ASAS; Catalina Sky Survey; Palomar Transient Factory; ESA Gaia; Zwicky Transient Facility; NASA TESS"
  measured_by: "Josh Ludan, with AI agents (Claude), from public data"
  found_by: "Variable star with a period of 0.4413 days: LINEAR (Palaversa et al. 2013). Two beats: Catalina Surveys (Drake et al. 2014). Fading slow beat: Josh Ludan, with AI agents (Claude)"
data:
  survey: "DASCH; APPLAUSE; LINEAR; ASAS-3; Catalina; PTF; Gaia; ZTF; TESS"
  release: "DASCH DR7; APPLAUSE DR4; Gaia DR4; TESS sectors 23, 46 and 91"
  usage_rules: "Public data; credit DASCH, APPLAUSE, LINEAR, ASAS, the Catalina Surveys, PTF and ZTF (IRSA), ESA/Gaia/DPAC and NASA TESS"
known_check:
  date: "2026-12-23"
  sources: ["VizieR (Harvard mirror)", "VSX (VizieR copy)", "Gaia DR3", "Gaia DR4", "arXiv", "Zenodo", "web search", "Skydex"]
  result: "Known RR Lyrae star. The Catalina catalogue (arXiv:1405.4290) and VSX (VizieR copy) list two beats and 0.32977 d; LINEAR lists 0.441286 d and class 'other' (J/AJ/146/101); Pan-STARRS (arXiv:1611.08596), ASAS-SN (II/366), Gaia DR3 and the tables of Gaia DR4 list the fast beat alone, ATLAS (J/AJ/156/241) twice its period. None mentions a change. The Catalina paper also reports six stars that changed their beat within months, five of them unnamed; this star, which stands in its class of two-beat stars, is very probably not one of them. The star is not among those known to have changed their beats, nor in the lists of two-beat stars in Peremennye Zvezdy of 2012 to 2026. Nothing under eight of its names on arXiv, Zenodo or the web, nor by position on Skydex. NASA ADS full text (23 December 2026): no earlier report of this result under any of its names. Not reached: SIMBAD. Full log: findings/code/linear-3791103-slow-beat-faded/searches.json."
reported_to: "not yet"
---

## Plain-language summary

LINEAR 3791103 is a known RR Lyrae star, an old star that swells and shrinks like a beating heart. Drake et al. (2014, arXiv:1405.4290) listed it with two beats. Old photographic plates now show that the slow beat, every 10.7 hours, once ruled the star. It has almost died away, and the fast one, every 7.9 hours, has taken over.

## Introduction

In the slow beat the whole star swells together (fundamental mode). In the fast one its inner and outer layers move in opposite directions (first overtone). The star's structure decides which beat wins, so a star that changes sides tests our models of stellar interiors. By 2016 only six were known to have switched between one beat and two (arXiv:1605.01577).

## Methods

We fitted both beats together, season by season, in light curves from seven surveys. "Swing" is the full height of a beat's main wave. Errors come from resampled nights, noise levels from simulated one-beat stars on the same dates.

## Results

**The slow beat ruled until 1955.** It is the strongest period in blind searches of three separate eras of Harvard plates, 0.4458 days each time. Four neighbours on the same plates do not show it. Seven Hamburg plates follow it too (1% by chance). The fast beat stayed below 0.25 mag; today it has 0.45 mag in blue light (Gaia).

**Catalina watched the fast beat take over.** The LINEAR catalogue (J/AJ/146/101) lists 0.4413 days for 2002 to 2008. At this period Catalina finds the slow beat stronger than the fast one in 2005 and 2006, and lost in the noise by 2014. A blind search finds it beneath the fast beat in PTF's light of 2011 and 2012.

| Years | Telescope | Slow beat (mag) | Fast beat (mag) | Slow / fast |
|---|---|---|---|---|
| 1925-1955 | Harvard, blue | 0.85 ± 0.05 | 0.13 ± 0.05 * | over 3.7 |
| 2005-2006 | Catalina | 0.31 ± 0.06 | 0.11 ± 0.06 * | over 1.2 |
| 2009-2011 | Catalina | 0.19 ± 0.05 | 0.28 ± 0.03 | 0.3 to 1.1 |
| 2011 | PTF, red | 0.064 ± 0.010 | 0.265 ± 0.011 | 0.24 |
| 2014-2016 | Catalina | 0.03 ± 0.01 * | 0.37 ± 0.01 | 0.07 |
| 2014-2017 | Gaia | 0.038 ± 0.006 | 0.377 ± 0.004 | 0.10 |
| 2021 | TESS, red | 0.024 ± 0.002 | 0.280 | 0.08 |
| 2025 | TESS, red | 0.025 ± 0.002 | 0.285 | 0.09 |

\* not above the noise. Ranges are 95% limits. Blue light swings more than red, so compare the last column.

**A trace is left.** TESS also shows a wave at the sum of both frequencies, a sign that both beats belong to one star.

## Discussion

**Is it one slow beat?** On the plates it takes 0.4458 days, unchanged for 30 years. LINEAR, Catalina and PTF put it at 0.441 days, 1% shorter; the dates of the observations cannot fake this. The plates also show a second wave at 0.4435 days, half as strong: the beat grew and shrank every 86 days. The next step of this ladder is 0.4412 days. So it is likely one beat whose side wave became the strongest. But the plates do not show that third wave; a real change of period is not excluded.

**Similar stars.** Two-beat stars whose beats grow and shrink are known (arXiv:1411.2447). In the cluster M3, V200 went from a stronger slow to a stronger fast beat within a year (arXiv:astro-ph/0310485). The 2016 paper knew no two-beat star that kept only the fast one; this star comes close.

**Limits.** After 1955 we have only 54 plates (slow beat at most about 0.6 mag) and nothing from 1986 to 2002, so the start of the fade is open. Catalina's 19 nights of 2005 and 2006 are too few for a blind search; 1% of random periods fit as well as LINEAR's.

A few weeks of nightly photometry good to 0.01 mag each spring would show whether the slow beat vanishes or returns.
