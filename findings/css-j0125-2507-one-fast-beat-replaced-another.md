---
id: css-j0125-2507-one-fast-beat-replaced-another
name: "CSS J012514.3+250723: an RR Lyrae star that swapped one fast beat for another"
short_description: "ZTF and ATLAS independently saw an old star swap one fast beat for a slightly slower one between 2018 and 2021"
claim: "ZTF and ATLAS independently show the RR Lyrae star CSS J012514.3+250723 swapping a fast beat of 0.3343 days for one of 0.3400 days. The first swung by 0.40 to 0.47 mag in 2018/19 and at most 0.08 mag from spring 2021 to spring 2025; the second rose from about 0.1 to 0.4 mag. The slow beat of 0.458 days ran on throughout. TESS independently finds both fast beats in October 2019 and only the second in October 2022 and 2024. A hint of the second dates from late 2016."
claim_type: measurement
kind: RR Lyrae star that exchanged one short pulsation period for another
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
  figure: "findings/assets/css-j0125-2507-one-fast-beat-replaced-another/figure.webp"
  figure_caption: "Top and middle: strength of the two fast beats and of the slow beat in ZTF and in ATLAS, each fitted by itself and scaled to green light; bars are 1-sigma errors. In the grey band a wave cannot be told from noise in most seasons. Yellow: autumn 2019. ZTF's last point rests on 23 nights and is not seen by ATLAS on the same dates; one ATLAS season with errors above 0.1 mag is left out. Bottom: strength of all beats near three per day in TESS, each panel on the same scale; the small side peaks come from the short time span."
coords:
  ra_deg: 21.309999
  dec_deg: 25.123301
  epoch_mjd: null
identifiers:
  - "CSS J012514.3+250723"
  - "TIC 18122429"
  - "Gaia DR4 293760232445040512"
  - "Gaia DR3 293760232445040512"
  - "2MASS J01251444+2507234"
  - "AllWISE J012514.38+250723.8"
  - "SDSS J012514.39+250723.8"
  - "USNO-B1.0 1151-0018782"
  - "GSC2.3 NBKB004138"
  - "ZTFJ012514.39+250724.0"
  - "ATO J021.3100+25.1233"
summary_rows:
  - label: Fast beat until 2019
    value: "0.3343 days; 0.47 ± 0.02 mag in 2018/19"
    dim: "ZTF; ATLAS independently 0.40 ± 0.03 mag. At most 0.08 mag from spring 2021 to spring 2025"
  - label: Fast beat since 2020
    value: "0.3400 days; 0.42 ± 0.02 mag in winter 2020/21"
    dim: "ZTF and ATLAS alike; 0.10 and 0.14 mag in 2018/19, then at 0.3408 days"
  - label: Equal strength
    value: "autumn 2019"
    dim: "ZTF, ATLAS and TESS, each by itself"
  - label: Fast beat against slow beat
    value: "0.730, then 0.742"
    dim: "from the rare 'anomalous' two-beat stars to the lower edge of the usual ones"
  - label: Metal content
    value: "[Fe/H] = -1.4 ± 0.3"
    dim: "Measured by us in the SDSS spectrum of September 2015; models of the anomalous stars need -1.0 to -0.5"
  - label: Slow beat, 2005 to 2013
    value: "0.59 mag, every 0.4582 days, alone"
    dim: "Catalina; a steady fast beat of 0.2 mag would have shown"
  - label: Known before
    value: "Star with one slow beat"
    dim: "Catalina and Pan-STARRS catalogues, VSX; the ZTF catalogue of 2020 lists 0.3343 days"
reproduce:
  command: "python3 findings/code/css-j0125-2507-one-fast-beat-replaced-another/verify.py"
  files:
    - path: findings/code/css-j0125-2507-one-fast-beat-replaced-another/README.md
      label: "What each file is, tests and limits in more detail"
    - path: findings/code/css-j0125-2507-one-fast-beat-replaced-another/verify.py
      label: "Recomputes the quoted numbers in under a minute (standard library)"
    - path: findings/code/css-j0125-2507-one-fast-beat-replaced-another/swings.csv
      label: "Period and strength of the three beats per telescope and season"
    - path: findings/code/css-j0125-2507-one-fast-beat-replaced-another/tess_waves.csv
      label: "The three beats in three TESS sectors"
    - path: findings/code/css-j0125-2507-one-fast-beat-replaced-another/sums.csv
      label: "Sum waves of slow and fast beats, and the test for a split family"
    - path: findings/code/css-j0125-2507-one-fast-beat-replaced-another/limits.csv
      label: "Limits from planted waves"
    - path: findings/code/css-j0125-2507-one-fast-beat-replaced-another/alias.csv
      label: "Can one fast beat pass for the other on the real dates?"
    - path: findings/code/css-j0125-2507-one-fast-beat-replaced-another/ztf.csv
      label: "ZTF light in two colours, 2018 to 2025"
    - path: findings/code/css-j0125-2507-one-fast-beat-replaced-another/atlas.csv
      label: "Our photometry of 3,798 ATLAS images, 2015 to 2026"
    - path: findings/code/css-j0125-2507-one-fast-beat-replaced-another/atlas_neighbours.csv
      label: "The same fit for 16 steady neighbours"
    - path: findings/code/css-j0125-2507-one-fast-beat-replaced-another/tess.csv
      label: "Our photometry of three TESS sectors, half-hour averages"
    - path: findings/code/css-j0125-2507-one-fast-beat-replaced-another/gaia_dr4.csv
      label: "Gaia DR4 light, 76 visits, 2014 to 2020"
    - path: findings/code/css-j0125-2507-one-fast-beat-replaced-another/catalina.csv
      label: "Catalina light, 2005 to 2013"
    - path: findings/code/css-j0125-2507-one-fast-beat-replaced-another/spectrum.csv
      label: "SDSS spectrum of 2015, blue part"
    - path: findings/code/css-j0125-2507-one-fast-beat-replaced-another/spectrum_controls.csv
      label: "Metal content of 15 known RR Lyrae stars, ours against SDSS"
    - path: findings/code/css-j0125-2507-one-fast-beat-replaced-another/measure.py
      label: "Makes the tables above (needs numpy, about two minutes)"
    - path: findings/code/css-j0125-2507-one-fast-beat-replaced-another/one_or_two.py
      label: "Two beats or one that drifts; forecast and sum waves in TESS; late 2016 (needs numpy)"
    - path: findings/code/css-j0125-2507-one-fast-beat-replaced-another/make_figure.py
      label: "Draws the figure from these tables"
    - path: findings/code/css-j0125-2507-one-fast-beat-replaced-another/searches.json
      label: "Log of the catalogue and literature searches"
  data_inputs: "ZTF light curves (SNAD copy); ATLAS images from Hawaii, Chile and South Africa (NASA PDS Small Bodies Node, CATCH); TESS full-frame images, sectors 17, 57 and 84 (MAST TESScut); Gaia DR4 epoch photometry; Catalina Surveys light curve; SDSS spectrum (plate 7684, MJD 57286, fibre 746)"
credit:
  observed_by: "Zwicky Transient Facility; ATLAS (University of Hawaii); NASA TESS; ESA Gaia; Catalina Sky Survey; Sloan Digital Sky Survey"
  measured_by: "Josh Ludan, with AI agents (Claude), from public images and light curves"
  found_by: "Slow beat: Catalina Surveys (Drake et al. 2014). Period of 0.3343 days: ZTF catalogue (Chen et al. 2020). Exchange of the fast beats: Josh Ludan, with AI agents (Claude)"
data:
  survey: "ZTF; ATLAS; TESS; Gaia; Catalina; SDSS"
  release: "ZTF light curves, 2018 to 2025; ATLAS images in the NASA PDS, 2015 to 2026; TESS sectors 17, 57 and 84; Gaia DR4; Catalina Surveys, 2005 to 2013; SDSS DR17"
  usage_rules: "Public data. Credit ZTF and SNAD, ATLAS and the NASA PDS Small Bodies Node, NASA/MIT/TESS and MAST, ESA/Gaia/DPAC, the Catalina Surveys and SDSS"
known_check:
  date: "2026-12-23"
  sources: ["VizieR (Harvard mirror)", "VSX (VizieR copy)", "Gaia DR3", "Gaia DR4", "Peremennye Zvezdy", "arXiv", "Zenodo", "web search", "Skydex"]
  result: "Known RR Lyrae star. The Catalina catalogue (J/ApJS/213/9) and VSX (VizieR copy) list a slow beat that waxes and wanes (0.458159 d), Pan-STARRS (J/AJ/153/204) the slow beat (0.45817 d). The ZTF catalogue of periodic variables (J/ApJS/249/18, suspected ones) lists 0.3343 d from 2018 data. ATLAS (J/AJ/156/241) calls the star dubious; Gaia DR4 marks it as variable but has no entry in its RR Lyrae table. We found no report of several beats or of a change: nothing under its names on arXiv and Zenodo, nor by position on Skydex or in the lists of two-beat and beat-changing stars in Peremennye Zvezdy of 2012 to 2026. It is not among the 969 two-beat stars from ZTF (arXiv:2510.07705, J/ApJS/281/38). NASA ADS full text (23 December 2026): no earlier report of this result under any of its names. Not reached: SIMBAD. Full log: findings/code/css-j0125-2507-one-fast-beat-replaced-another/searches.json."
reported_to: "not yet"
---

## Plain-language summary

CSS J012514.3+250723 is an old star that swells and shrinks like a beating heart. Drake et al. (2014, arXiv:1405.4290) listed it with one beat, every 11.0 hours. It also has faster ones: between 2018 and 2021 it swapped a beat every 8.02 hours for one every 8.16 hours.

## Introduction

In the slow beat of an RR Lyrae star all layers swell together; in the fast one, inner and outer layers move in opposite directions. The star's build fixes the ratio of the two. In the Magellanic Clouds the fast beat usually takes 0.742 to 0.748 times as long as the slow one; a rare "anomalous" group has 0.725 to 0.738 (arXiv:1608.00576). This star went from 0.730 to 0.742.

## Methods

We fitted all three beats together, for each season and telescope, to light curves of ZTF, Gaia and Catalina and to our own photometry of 3,798 ATLAS images and three TESS sectors. "Swing" is the full height of a beat's main wave, scaled to green light. Artificial stars on the same dates give the noise and the limits.

## Results

**Two surveys saw the exchange.** In blind searches ZTF and ATLAS each find 0.3343 days as the strongest period of 2018/19 and 0.340 days as that of 2021/22.

| Season | Telescope | 0.3343 days (mag) | 0.3400 days (mag) |
|---|---|---|---|
| 2018/19 | ZTF | 0.47 ± 0.02 | 0.10 ± 0.02 |
| 2018/19 | ATLAS | 0.40 ± 0.03 | 0.14 ± 0.03 |
| Autumn 2019 | ZTF | 0.33 ± 0.03 | 0.32 ± 0.02 |
| Autumn 2019 | ATLAS | 0.26 ± 0.05 | 0.28 ± 0.07 |
| Winter 2020/21 | ZTF | 0.08 ± 0.02 | 0.42 ± 0.02 |
| Winter 2020/21 | ATLAS | 0.12 ± 0.02 | 0.42 ± 0.02 |
| 2024/25 | ZTF | 0.05 ± 0.02 * | 0.44 ± 0.02 |
| 2024/25 | ATLAS | 0.04 ± 0.02 * | 0.38 ± 0.02 |

\* not above the noise. The second beat quickened: 0.3408 days in 2018/19, 0.3398 in 2023/24 (both surveys).

**TESS shows it too:** both fast beats about equally strong in October 2019, only the 0.3400-day beat in October 2022 and 2024.

**All beats belong to one star.** ZTF and TESS also show waves at the sum of the slow and the fast frequency, until 2019 with the first fast beat, since 2020 with the second; in TESS two separate stars would give none. The nearest star brighter than magnitude 20 is 58 arcseconds away. The observing dates do not fake the exchange: 1,200 artificial stars with one fast beat never show it.

**Before 2018** the record is thin. In 2005 to 2013 Catalina finds only the slow beat (0.59 mag); a steady fast beat of 0.2 mag would have shown. In late 2016 ATLAS and Gaia together show the first fast beat at 0.1 mag and hint at the second; by 2017/18 the first reached 0.35 ± 0.02 mag (ATLAS).

## Discussion

**What are the two fast beats?** One mode (the first overtone) at two periods, or two modes: our data cannot tell. In 2019/20 both ran at once; one beat of drifting strength and period does not fit. Regular waxing and waning of one beat usually brings further waves; we see none.

**Similar stars.** OGLE-BLG-RRLYR-10728 went the other way, from 0.7435 to 0.7377, unseen in a gap of over four years (arXiv:1411.2447). Five OGLE stars with three beats (arXiv:2001.00025) differ: their third takes 0.50 to 0.60 of the slow one.

**Limits.** For 2014 to early 2016 we have too few nights. ZTF's last 23 nights, in autumn 2025, hint at the first fast beat again (0.17 ± 0.07 mag); ATLAS does not see it then.

**Metal content.** From an SDSS spectrum of 2015 we measure [Fe/H] of -1.4 ± 0.3. Models of the anomalous stars need -1.0 to -0.5 (arXiv:1608.00576), so 0.742 probably suits it better.

Coming ATLAS seasons will show whether the first beat returns.
