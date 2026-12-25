---
id: linear-15621227-second-beat-took-over
name: "LINEAR 15621227: an RR Lyrae star whose leading beat handed over to another"
short_description: "ZTF and ATLAS independently saw an old star's main beat fade while a second beat grew tenfold and took the lead"
claim: "ZTF and ATLAS independently show the RR Lyrae star LINEAR 15621227 changing its leading beat. The beat of 0.2828 days fell from 0.25 to 0.05 mag in ZTF (2018 to 2025) and from 0.28 to 0.02 mag in ATLAS (2016 to 2026); the beat of 0.2881 days rose from 0.04 to 0.43 mag and from 0.05 to 0.46 mag. Each survey alone finds the two equally strong in spring 2022, and both agree on the timing of the beats. The seasons 2016, 2017 and 2026 rest on ATLAS alone."
claim_type: measurement
kind: RR Lyrae star whose leading pulsation period changed
uat:
  - RR Lyrae variable stars
  - Stellar pulsations
  - Horizontal branch stars
moving: false
discoverer: "Josh Ludan (@JMRLudan), with AI agents (Claude)"
discovered_date: "2026-12-24"
viewer: figure
images:
  cutout: null
  fov_arcsec: 120
  survey: auto
  figure: "findings/assets/linear-15621227-second-beat-took-over/figure.webp"
  figure_caption: "Top and middle: strength of the two beats and of a small third one in ZTF and in ATLAS, each season and each survey fitted by itself and scaled to green light. The 1-sigma errors (0.003 to 0.012 mag) are smaller than the symbols. Bottom: strength of a wave at every frequency near the two beats in 2019 and in 2025, ZTF as a line and ATLAS dashed, after the small third beat was taken out; the low ripples come from the gaps between the nights."
coords:
  ra_deg: 239.052434
  dec_deg: 2.364704
  epoch_mjd: null
identifiers:
  - "LINEAR 15621227"
  - "Gaia DR4 4411275770588961152"
  - "Gaia DR3 4411275770588961152"
  - "TIC 272873951"
  - "2MASS J15561258+0221530"
  - "AllWISE J155612.58+022152.9"
  - "UCAC4 462-055219"
  - "USNO-B1.0 0923-0365519"
  - "GSC2.3 N3N1000325"
  - "GSC 00357-00384"
  - "ASASSN-V J155612.50+022152.2"
  - "ZTFJ155612.58+022153.0"
  - "ATO J239.0524+02.3647"
summary_rows:
  - label: Beat that led until 2021
    value: "0.2828 days; 0.25 mag in 2018, 0.05 mag in 2025"
    dim: "ZTF; ATLAS independently 0.25 and 0.05 mag, and 0.02 mag in 2026 (not above the noise)"
  - label: Beat that leads since 2023
    value: "0.2881 days; 0.04 mag in 2018, 0.43 mag in 2025"
    dim: "ZTF; ATLAS independently 0.05 and 0.43 mag, and 0.46 mag in 2026"
  - label: Equal strength
    value: "spring 2022"
    dim: "2022.33 ± 0.06 (ZTF) and 2022.37 ± 0.09 (ATLAS)"
  - label: Timing
    value: "same in both surveys to 9 minutes"
    dim: "each beat, in every season in which it exceeds 0.1 mag"
  - label: Earlier record
    value: "0.2828 days led from 2010 to 2020"
    dim: "Pan-STARRS and Gaia DR4; in LINEAR's images of 2003 to 2008 both beats are about equally strong"
  - label: Known before
    value: "RR Lyrae star with one beat"
    dim: "LINEAR and VSX list 0.28805 days; Pan-STARRS, ASAS-SN and Gaia 0.2828 days"
reproduce:
  command: "python3 findings/code/linear-15621227-second-beat-took-over/verify.py"
  files:
    - path: findings/code/linear-15621227-second-beat-took-over/README.md
      label: "What each file is, tests and limits in more detail"
    - path: findings/code/linear-15621227-second-beat-took-over/verify.py
      label: "Recomputes the quoted numbers in under a minute (standard library)"
    - path: findings/code/linear-15621227-second-beat-took-over/seasons.csv
      label: "Period, strength and timing of the three beats per survey and season"
    - path: findings/code/linear-15621227-second-beat-took-over/tests.csv
      label: "Artificial stars with steady beats, and with one beat alone, on the real dates"
    - path: findings/code/linear-15621227-second-beat-took-over/further_waves.csv
      label: "Sum waves, overtones and side beats, with noise levels"
    - path: findings/code/linear-15621227-second-beat-took-over/mirror.csv
      label: "The two beats when mirror waves join the fit"
    - path: findings/code/linear-15621227-second-beat-took-over/steady_stars.csv
      label: "The same fit for two steady stars in ATLAS"
    - path: findings/code/linear-15621227-second-beat-took-over/earlier.csv
      label: "The beats in LINEAR, Pan-STARRS and Gaia"
    - path: findings/code/linear-15621227-second-beat-took-over/factors.csv
      label: "Size of the same wave in different filters"
    - path: findings/code/linear-15621227-second-beat-took-over/ztf.csv
      label: "ZTF light in three colours, 2018 to 2025"
    - path: findings/code/linear-15621227-second-beat-took-over/atlas.csv
      label: "Our photometry of 3,542 ATLAS images, 2015 to 2026"
    - path: findings/code/linear-15621227-second-beat-took-over/atlas_steady_stars.csv
      label: "Two steady stars on the same ATLAS images"
    - path: findings/code/linear-15621227-second-beat-took-over/gaia_dr4.csv
      label: "Gaia DR4 light in three colours, 2014 to 2020"
    - path: findings/code/linear-15621227-second-beat-took-over/panstarrs.csv
      label: "64 Pan-STARRS images, 2010 to 2014"
    - path: findings/code/linear-15621227-second-beat-took-over/linear.csv
      label: "100 LINEAR images, 2003 to 2008"
    - path: findings/code/linear-15621227-second-beat-took-over/measure.py
      label: "Makes the tables above (needs numpy, about a minute)"
    - path: findings/code/linear-15621227-second-beat-took-over/make_figure.py
      label: "Draws the figure from these tables"
    - path: findings/code/linear-15621227-second-beat-took-over/searches.json
      label: "Log of the catalogue and literature searches"
  data_inputs: "ZTF light curves (SNAD copy); ATLAS images from Hawaii, Chile and South Africa (NASA PDS Small Bodies Node, CATCH); Gaia DR4 epoch photometry; Pan-STARRS DR2 detections (MAST); LINEAR light curve"
credit:
  observed_by: "Zwicky Transient Facility; ATLAS (University of Hawaii); ESA Gaia; Pan-STARRS; LINEAR (MIT Lincoln Laboratory)"
  measured_by: "Josh Ludan, with AI agents (Claude), from public images and light curves"
  found_by: "Variable star of 0.28805 days: LINEAR (Palaversa et al. 2013). Period of 0.2828 days: Pan-STARRS, ZTF, ASAS-SN and Gaia catalogues. Change of the leading beat: Josh Ludan, with AI agents (Claude)"
data:
  survey: "ZTF; ATLAS; Gaia; Pan-STARRS; LINEAR"
  release: "ZTF light curves, 2018 to 2025; ATLAS images in the NASA PDS, 2015 to 2026; Gaia DR4; Pan-STARRS DR2; LINEAR, 2003 to 2008"
  usage_rules: "Public data. Credit ZTF and SNAD, ATLAS and the NASA PDS Small Bodies Node, ESA/Gaia/DPAC, Pan-STARRS and MAST, and LINEAR"
known_check:
  date: "2026-12-23"
  sources: ["VizieR (Harvard mirror)", "VSX (VizieR copy)", "Gaia DR3", "Gaia DR4", "Peremennye Zvezdy", "arXiv", "Zenodo", "web search", "Skydex"]
  result: "Known RR Lyrae star, always listed with one beat. LINEAR (J/AJ/146/101) and VSX (VizieR copy) give 0.288051 d; Pan-STARRS (J/AJ/153/204), ASAS-SN (II/366), Gaia DR3 and DR4 give 0.28277 or 0.28278 d, as does the ZTF catalogue of 2020 in green light (J/ApJS/249/18; it adopts 0.39472 d, a daily echo). ATLAS (J/AJ/156/241) calls the star dubious. We found no report of a second beat or of a change. A search of 39,322 RR Lyrae stars in ZTF for second beats (J/ApJS/281/38) includes the star at 0.28277 d and does not mark it as a two-beat star. It is not among the 228 Blazhko stars from LINEAR and ZTF (J/AJ/169/310), a study that asked for 150 LINEAR points; this star has 100. Not in the lists of two-beat and beat-changing stars in Peremennye Zvezdy of 2012 to 2026. Nothing under its names on arXiv, Zenodo or the web, nor by position on Skydex. NASA ADS full text (23 December 2026), under its names and by position: no earlier report of this result. Not reached: SIMBAD. Full log: findings/code/linear-15621227-second-beat-took-over/searches.json."
reported_to: "not yet"
---

## Plain-language summary

LINEAR 15621227 is an old star that swells and shrinks like a beating heart. It has two main beats of almost the same length, 6.79 and 6.91 hours. For years the shorter one led; since 2022 the longer one does, and two surveys each watched it happen.

## Introduction

In RR Lyrae stars of type RRc inner and outer layers swing in opposite directions. Some have a side beat close to the main one, in 85% of 607 cases with less than half its strength (arXiv:1812.05409). A side beat that grows until it leads is rarely documented.

## Methods

We fitted all beats together, for each season and survey, to 1,680 ZTF measurements and our own photometry of 3,542 ATLAS images. "Swing" is the full height of a beat's main wave, scaled to green light with one fixed factor per filter. Artificial stars on the same dates give the errors.

## Results

**Each survey shows the whole takeover.** Among periods from 0.25 to 0.33 days, each survey finds 0.2828 days strongest in every season until 2021 and 0.2881 days in every season since 2023.

| Season | ZTF: 0.2828 days | ZTF: 0.2881 days | ATLAS: 0.2828 days | ATLAS: 0.2881 days |
|---|---|---|---|---|
| 2016 | – | – | 0.28 ± 0.01 | 0.05 ± 0.01 |
| 2017 | – | – | 0.27 ± 0.01 | 0.04 ± 0.01 |
| 2018 | 0.25 ± 0.01 | 0.04 ± 0.01 | 0.25 ± 0.01 | 0.05 ± 0.01 |
| 2019 | 0.23 ± 0.01 | 0.06 ± 0.01 | 0.23 ± 0.01 | 0.06 ± 0.01 |
| 2020 | 0.22 ± 0.01 | 0.08 ± 0.01 | 0.23 ± 0.01 | 0.08 ± 0.01 |
| 2021 | 0.20 ± 0.01 | 0.12 ± 0.01 | 0.20 ± 0.01 | 0.12 ± 0.01 |
| 2022 | 0.18 ± 0.01 | 0.19 ± 0.01 | 0.19 ± 0.01 | 0.20 ± 0.01 |
| 2023 | 0.16 ± 0.01 | 0.27 ± 0.01 | 0.15 ± 0.01 | 0.25 ± 0.01 |
| 2024 | 0.11 ± 0.01 | 0.35 ± 0.01 | 0.12 ± 0.01 | 0.35 ± 0.01 |
| 2025 | 0.05 ± 0.01 | 0.43 ± 0.01 | 0.05 ± 0.01 | 0.43 ± 0.01 |
| 2026 | – | – | 0.02 ± 0.01 * | 0.46 ± 0.01 |

\* not above the noise. In mag; errors rounded, at least 0.01.

The two beats were equally strong in 2022.33 ± 0.06 (ZTF) and 2022.37 ± 0.09 (ATLAS). Whenever either exceeds 0.1 mag, the surveys agree on the time of its peaks to 9 minutes.

**The dates do not fake it.** Among 3,800 artificial stars with unchanging beats the lead never changed. Two steady stars on the same ATLAS images show at most 0.03 mag at either period. Adding mirror waves to the fit shifts no swing by more than 0.005 mag.

**It is one star.** Since 2021 both surveys also show a wave at the sum of both frequencies (0.030 to 0.035 mag since 2023), measured in linear light, where two separate stars would give none. The nearest Gaia neighbour, 11 arcseconds away, is a hundred times fainter.

**Earlier years.** The 0.2828-day beat led in Pan-STARRS (2010 to 2014, 0.38 mag) and Gaia (2014 to 2017, 0.28 mag). The other beat is not new: LINEAR's 100 images of 2003 to 2008 hold both beats at 0.19 mag (its catalogue lists 0.28805 days), too few to say which led.

## Discussion

**Side beats or two modes?** In many RR Lyrae stars a beat waxes and wanes (Blazhko effect), which adds side beats. Here one would have outgrown the main beat, as in three two-beat stars of the cluster M3 (arXiv:1504.06215). Before 2021 the 0.2881-day beat had no mirror image on the other side of the first (below 0.01 mag), but side beats can be one-sided (arXiv:1812.05409), and in 2025 ATLAS shows a faint mirror image of the fading beat (0.02 mag; ZTF only a hint). Or the star swings in two modes, one perhaps non-radial. Our data cannot decide.

**A third beat** of 0.2871 days and, since 2021, a weak companion of the 0.2828-day beat point to a cycle of 82 days in both.

**Limits.** 2016, 2017 and 2026 rest on ATLAS alone. TESS observed the star in spring 2022 (not used here).

A month of unbroken photometry good to 0.002 mag would show whether side beats stand evenly around the new leader, as for one modulated beat.
