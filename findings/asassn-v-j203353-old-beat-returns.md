---
id: asassn-v-j203353-old-beat-returns
name: "ASASSN-V J203353.02-045457.4: an RR Lyrae star whose old main beat came back"
short_description: "ZTF and ATLAS independently saw an old star's former main beat win back the lead in 2025, after eight years"
claim: "ZTF and ATLAS independently show the RR Lyrae star ASASSN-V J203353.02-045457.4 returning to its former main beat: between the seasons of 2024 and 2025 the beat of 0.3330 days overtook the one of 0.3194 days (ZTF 0.32 against 0.16 mag, ATLAS 0.34 against 0.18 mag). In 2021 it had been down to 0.05 against 0.29 mag. The opposite handover, around the start of 2017, shows independently in ATLAS and ASAS-SN, and Gaia agrees. The lead of 0.45 against 0.08 mag in 2026 rests on ATLAS alone."
claim_type: measurement
kind: RR Lyrae star whose leading pulsation period changed and changed back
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
  figure: "findings/assets/asassn-v-j203353-old-beat-returns/figure.webp"
  figure_caption: "Top and middle: strength of the two main beats in ZTF and in ATLAS, each fitted by itself and scaled to green light; bars are 1-sigma errors, mostly smaller than the symbols. Open symbols: ASAS-SN. In the grey band a wave cannot be told from noise in most seasons. Shaded: the years in which the beat of 0.3194 days leads. Bottom: strength of all beats near three per day on Harvard plates and in TESS, each panel scaled to its highest peak. The bump between the two coloured lines in TESS is the weaker third beat."
coords:
  ra_deg: 308.470869
  dec_deg: -4.915976
  epoch_mjd: null
identifiers:
  - "ASASSN-V J203353.02-045457.4"
  - "TIC 212895313"
  - "Gaia DR4 4218398096516664832"
  - "Gaia DR3 4218398096516664832"
  - "2MASS J20335301-0454573"
  - "AllWISE J203353.00-045457.4"
  - "ZTFJ203353.01-045457.4"
  - "ATO J308.4708-04.9159"
  - "USNO-B1.0 0850-0588110"
  - "UCAC4 426-125192"
  - "GSC 05184-01301"
summary_rows:
  - label: Old beat, 0.3330 days
    value: "0.05 mag in 2021, 0.32 to 0.34 mag in 2025"
    dim: "ZTF and ATLAS alike; 0.45 mag in 2026 (ATLAS alone)"
  - label: Beat of 0.3194 days
    value: "0.29 mag in 2021, 0.16 to 0.18 mag in 2025"
    dim: "ZTF and ATLAS alike; 0.08 mag in 2026 (ATLAS alone)"
  - label: First handover
    value: "around the start of 2017"
    dim: "ATLAS and ASAS-SN, each by itself; Gaia agrees"
  - label: Return
    value: "between the seasons of 2024 and 2025"
    dim: "ZTF and ATLAS, each by itself"
  - label: Before
    value: "0.33299 days on 195 Harvard plates of 1935 to 1942"
    dim: "0.50 ± 0.06 mag in blue light; Pan-STARRS finds the same beat in 2009 to 2014"
  - label: One star
    value: "TESS shows sums of the beats"
    dim: "Two separate stars in one pixel would give none"
  - label: Known before
    value: "RR Lyrae star with one beat"
    dim: "Pan-STARRS, ASAS-SN, VSX, ATLAS and Gaia DR3 list 0.3329 to 0.3330 days, two ZTF catalogues 0.3194 days"
reproduce:
  command: "python3 findings/code/asassn-v-j203353-old-beat-returns/verify.py"
  files:
    - path: findings/code/asassn-v-j203353-old-beat-returns/README.md
      label: "What each file is, tests and limits in more detail"
    - path: findings/code/asassn-v-j203353-old-beat-returns/verify.py
      label: "Recomputes the quoted numbers in under a minute (standard library)"
    - path: findings/code/asassn-v-j203353-old-beat-returns/swings.csv
      label: "Period and strength of the three beats per telescope and season"
    - path: findings/code/asassn-v-j203353-old-beat-returns/strongest.csv
      label: "Strongest single period per telescope and season"
    - path: findings/code/asassn-v-j203353-old-beat-returns/planted.csv
      label: "Can the dates fake a change of the lead? Artificial steady stars"
    - path: findings/code/asassn-v-j203353-old-beat-returns/neighbours.csv
      label: "The same fit for neighbours, ATLAS and Harvard plates"
    - path: findings/code/asassn-v-j203353-old-beat-returns/phases.csv
      label: "Clock of the three beats, 2015 to 2026"
    - path: findings/code/asassn-v-j203353-old-beat-returns/side_waves.csv
      label: "Search for side beats at equal distances"
    - path: findings/code/asassn-v-j203353-old-beat-returns/tess_waves.csv
      label: "The beats and their sums in two TESS sectors"
    - path: findings/code/asassn-v-j203353-old-beat-returns/ztf.csv
      label: "ZTF light in three colours, 2018 to 2025"
    - path: findings/code/asassn-v-j203353-old-beat-returns/atlas.csv
      label: "Our photometry of 4,063 ATLAS images, 2015 to 2026"
    - path: findings/code/asassn-v-j203353-old-beat-returns/asassn.csv
      label: "ASAS-SN light, 2013 to 2018"
    - path: findings/code/asassn-v-j203353-old-beat-returns/gaia_dr4.csv
      label: "Gaia DR4 light, 79 visits, 2014 to 2019"
    - path: findings/code/asassn-v-j203353-old-beat-returns/panstarrs.csv
      label: "Pan-STARRS light in five colours, 2009 to 2014"
    - path: findings/code/asassn-v-j203353-old-beat-returns/tess.csv
      label: "Our photometry of two TESS sectors, half-hour averages"
    - path: findings/code/asassn-v-j203353-old-beat-returns/harvard.csv
      label: "Light on 522 Harvard plates, 1892 to 1989"
    - path: findings/code/asassn-v-j203353-old-beat-returns/harvard_neighbours.csv
      label: "Five neighbours on the same plates"
    - path: findings/code/asassn-v-j203353-old-beat-returns/measure.py
      label: "Makes the result tables above (needs numpy, several minutes)"
    - path: findings/code/asassn-v-j203353-old-beat-returns/make_figure.py
      label: "Draws the figure from these tables"
    - path: findings/code/asassn-v-j203353-old-beat-returns/searches.json
      label: "Log of the catalogue and literature searches"
  data_inputs: "ZTF light curves (SNAD copy); ATLAS images from Hawaii, Chile and South Africa (NASA PDS Small Bodies Node, CATCH); ASAS-SN Variable Stars Database light curve; Gaia DR4 epoch photometry; Pan-STARRS DR2 detections (MAST); TESS full-frame images, sectors 54 and 81 (MAST TESScut); DASCH DR7 (Harvard plates)"
credit:
  observed_by: "Zwicky Transient Facility; ATLAS (University of Hawaii); ASAS-SN; ESA Gaia; Pan-STARRS; NASA TESS; Harvard College Observatory (DASCH)"
  measured_by: "Josh Ludan, with AI agents (Claude), from public images and light curves"
  found_by: "Period of 0.3330 days: Pan-STARRS (Sesar et al. 2017) and ASAS-SN (Jayasinghe et al. 2018 to 2020). Period of 0.3194 days: ZTF catalogue (Chen et al. 2020). Handovers: Josh Ludan, with AI agents (Claude)"
data:
  survey: "ZTF; ATLAS; ASAS-SN; Gaia; Pan-STARRS; TESS; DASCH"
  release: "ZTF light curves, 2018 to 2025; ATLAS images in the NASA PDS, 2015 to 2026; ASAS-SN Variable Stars Database; Gaia DR4; Pan-STARRS DR2; TESS sectors 54 and 81; DASCH DR7"
  usage_rules: "Public data. Credit ZTF and SNAD, ATLAS and the NASA PDS Small Bodies Node, ASAS-SN, ESA/Gaia/DPAC, Pan-STARRS and MAST, NASA/MIT/TESS, and DASCH"
known_check:
  date: "2026-12-23"
  sources: ["VizieR (Harvard mirror)", "VSX (VizieR copy)", "Gaia DR3", "Gaia DR4", "Peremennye Zvezdy", "arXiv", "Zenodo", "web search", "Skydex"]
  result: "Known RR Lyrae star, always listed with one beat, but the catalogues disagree on which: Pan-STARRS (J/AJ/153/204) 0.33301 d, ASAS-SN (II/366) and VSX (VizieR copy, class RRC) 0.33298 d, ATLAS (J/AJ/156/241) 0.33291 d with the automatic class 'modulated sine wave', which can include RR Lyrae stars with several beats (arXiv:1804.02132), Gaia DR3 0.33296 d; two ZTF catalogues (J/ApJS/249/18, J/ApJS/281/38) 0.31940 and 0.31939 d; Gaia DR4 0.33420 d, probably an echo of the observing dates. The ZTF study behind J/ApJS/281/38 (arXiv:2510.07705) does not mark it as one of its 969 two-beat stars. Beyond that class we found no earlier report of several beats or of a change: nothing under its names on arXiv, Zenodo or the web, nor by position on Skydex; not in the lists of two-beat and beat-changing stars in Peremennye Zvezdy. NASA ADS full text (23 December 2026): no paper names the star. Not reached: SIMBAD. Full log: findings/code/asassn-v-j203353-old-beat-returns/searches.json."
reported_to: "not yet"
---

## Plain-language summary

ASASSN-V J203353.02-045457.4 is an old star that swells and shrinks like a beating heart, three times a day. It has several beats of nearly equal length. Around the start of 2017 its main beat, every 7.99 hours, lost the lead to one of 7.67 hours; since 2025 it leads again.

## Introduction

RR Lyrae stars with several beats this close together are known: V36 in the cluster M13 has 0.335, 0.316 and 0.304 days (arXiv:astro-ph/0211042). A change of the leading beat is rarely documented; here the old one came back.

## Methods

For each season and telescope we fitted three beats together: 0.3330, 0.3194 and, weaker, 0.3272 days. The light comes from ZTF, ASAS-SN, Gaia, Pan-STARRS, Harvard plates and our own photometry of 4,063 ATLAS images and two TESS sectors. "Swing" is the full height of a beat's wave, scaled to green light. Artificial stars on the same dates give the errors (at least 0.015 mag).

## Results

**ZTF and ATLAS both saw the return.** In blind searches each finds 0.3194 days in every season from 2017 (ATLAS) or 2018 (ZTF) to 2024, and the old beat (0.3329 days) in 2025.

| Season | Telescope | 0.3330 days (mag) | 0.3194 days (mag) |
|---|---|---|---|
| 1935-1942 | Harvard, blue | 0.50 ± 0.06 | 0.14 ± 0.04 * |
| 2009-2014 | Pan-STARRS | 0.33 ± 0.02 | 0.10 ± 0.02 |
| 2014 | ASAS-SN | 0.28 ± 0.02 | 0.18 ± 0.02 |
| 2016 | ATLAS | 0.26 ± 0.02 | 0.22 ± 0.02 |
| 2017 | ATLAS | 0.17 ± 0.02 | 0.25 ± 0.02 |
| 2018 | ASAS-SN | 0.12 ± 0.02 | 0.31 ± 0.02 |
| 2021 | ZTF | 0.05 ± 0.02 | 0.29 ± 0.02 |
| 2021 | ATLAS | 0.05 ± 0.02 | 0.29 ± 0.02 |
| 2024 | ZTF | 0.19 ± 0.02 | 0.23 ± 0.02 |
| 2024 | ATLAS | 0.17 ± 0.02 | 0.23 ± 0.02 |
| 2025 | ZTF | 0.32 ± 0.02 | 0.16 ± 0.02 |
| 2025 | ATLAS | 0.34 ± 0.02 | 0.18 ± 0.02 |
| 2026 | ATLAS | 0.45 ± 0.02 | 0.08 ± 0.02 |

\* not above the noise. ASAS-SN swings are matched to ATLAS; the ratio of its beats is its own.

**The first handover** shows in ATLAS (small early lead) and ASAS-SN independently. Gaia agrees: 0.26 against 0.18 mag until early 2016, then 0.21 against 0.24.

**The old beat is truly old.** On 195 Harvard plates of 1935 to 1942 the strongest period is 0.33299 days, with 43% of the light changes; after shuffling, none has more than 18%.

**It is one star.** TESS shows waves at the sums of the beats' frequencies, which two separate stars would not give. The old beat had 0.20 of the other's strength in July 2022, 0.84 ± 0.05 in August 2024 (ZTF and ATLAS, same weeks: 0.22 ± 0.03, 0.78 ± 0.05).

**The dates do not fake it.** A beat of a third of a day can trap a telescope at one place, but the ATLAS sites in Hawaii, Chile and South Africa each see it lead in 2025. Two neighbours show at most 0.03 mag. Of 500 artificial stars with steady beats per survey, none changes as much.

## Discussion

**What are the beats?** Their ratio, 0.959, is too close to one for two radial modes, in which the star swells evenly. At least one should be non-radial: some parts rise while others sink. In the cluster Omega Centauri 35 of 81 fast RR Lyrae stars have such close second beats (arXiv:0806.4894).

**Or a Blazhko star?** There the main beat waxes and wanes, which adds side beats at equal distances, sometimes on one side only (arXiv:1812.05409). Here the distances differ (0.053 and 0.075 per day) and no matching side beat exceeds 0.01 mag. ZTF and ATLAS show a weak, unexplained wave of 0.3340 days (0.03 mag in 2025). Two cycles at once are possible; a side beat would then have led for eight years.

**The old beat never stopped.** It kept 0.04 to 0.08 mag in 2020 to 2023, and from 2015 to 2026 its clock wandered by less than half a beat.

**Limits.** The lead in 2026 rests on ATLAS alone. High-resolution spectra could tell which beat is radial.
