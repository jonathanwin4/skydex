---
id: webb-roman-25-changed-stars-galactic-centre
name: "25 stars near the Milky Way's centre that dimmed or brightened between Webb images of 2022 to 2024 and 2026 (VIRAC2 13493210000147 and 24 more)"
batch_count: 25
short_description: "Webb and Roman independently show that 25 stars near the Milky Way's centre dimmed or brightened up to 6-fold."
claim: "Webb images of 2022 to 2024 and of September 2026 show that 25 stars near the Galactic Centre changed by 1.0 to 2.0 mag at 2.1 µm: 11 dimmed and 14 brightened. Roman independently confirms this in October 2026: it saw every star at least 0.9 mag from the older level, and 24 of them within 0.4 mag of the new one. The type of the stars and the cause are open, because there are no spectra and only two or three dates; some may be among the 37 variables that arXiv:2611.24110 reports from the same Webb images without names or positions."
claim_type: measurement
kind: stars that changed brightness near the Galactic Centre
uat:
  - Galactic center
  - Variable stars
  - Circumstellar dust
  - Near infrared astronomy
moving: false
discoverer: "Josh Ludan (@JMRLudan), with AI agents (Claude)"
discovered_date: "2026-12-23"
viewer: figure
images:
  cutout: null
  fov_arcsec: 30
  survey: auto
  figure: "findings/assets/webb-roman-25-changed-stars-galactic-centre/figure.webp"
  figure_caption: "Top: three of the stars (circled) before and after, north up, east left. White is the star's own brightness at its brighter time, so grey means a fainter star; the neighbours stay the same. Below: brightness of all 25 stars (Roman: mean of its dates). Images: NASA/ESA/CSA/STScI/MAST (Webb), NASA/STScI/MAST (Roman). VLT values: ESO/GALACTICNUCLEUS."
coords:
  ra_deg: 266.71407
  dec_deg: -28.53179
  epoch_mjd: null
identifiers:
  - "VIRAC2 13493210000147"
  - "VIRAC2 13509592024175"
  - "VIRAC2 13534167018911"
  - "VIRAC2 13534167002884"
  - "VIRAC2 13521880020259"
  - "VIRAC2 13525975001429"
  - "VIRAC2 13480924007824"
  - "VIRAC2 13521880018899"
  - "VIRAC2 13521880023972"
  - "VIRAC2 13509592014633"
  - "VIRAC2 13485018005036"
  - "VIRAC2 13513688010399"
  - "SPICY 62466"
summary_rows:
  - label: Webb, 11 stars
    value: "dimmed by 1.0 to 2.0 mag"
    dim: "2.1 µm, from August 2022 to August 2024 on the one side to September 2026 on the other"
  - label: Webb, 14 stars
    value: "brightened by 1.0 to 1.8 mag"
    dim: "Same comparison; neighbours are typically steady within 0.05 mag"
  - label: Roman, 2.1 µm
    value: "all 25 at least 0.9 mag from the older level"
    dim: "October 2026; 24 within 0.4 mag of Webb's new level, one measured less well"
  - label: VISTA and VLT
    value: "seven stars looked steady from 2010 to 2019"
    dim: "Five of them are now 1.1 to 2.2 mag fainter than the VLT saw them"
viewer_data:
  export_pill: "25 stars near the Milky Way's centre that dimmed or brightened 2.5- to 6-fold in Webb images"
reproduce:
  command: "python3 findings/code/webb-roman-25-changed-stars-galactic-centre/verify.py"
  files:
    - path: findings/code/webb-roman-25-changed-stars-galactic-centre/verify.py
      label: "Recomputes changes, counts, colours and history (standard library, a second)"
    - path: findings/code/webb-roman-25-changed-stars-galactic-centre/stars.csv
      label: "All 25 stars and the two left out: positions, brightness in every image, colours"
    - path: findings/code/webb-roman-25-changed-stars-galactic-centre/webb_visits.csv
      label: "Change of each star in every Webb visit of September 2026"
    - path: findings/code/webb-roman-25-changed-stars-galactic-centre/webb_neighbours.csv
      label: "The steady neighbours that set the scale"
    - path: findings/code/webb-roman-25-changed-stars-galactic-centre/change_4p8.csv
      label: "Change at 4.8 µm for five stars"
    - path: findings/code/webb-roman-25-changed-stars-galactic-centre/vista_nights.csv
      label: "VISTA brightness per night, 2010 to 2019"
    - path: findings/code/webb-roman-25-changed-stars-galactic-centre/miras_4p5.csv
      label: "290 known Miras near the Galactic Centre at 4.5 µm"
    - path: findings/code/webb-roman-25-changed-stars-galactic-centre/known_variables.csv
      label: "13 more stars that changed, but were already listed as variable"
    - path: findings/code/webb-roman-25-changed-stars-galactic-centre/planted.csv
      label: "Planted changes and whether the search found them"
    - path: findings/code/webb-roman-25-changed-stars-galactic-centre/search_counts.json
      label: "How many stars passed each step of the search"
    - path: findings/code/webb-roman-25-changed-stars-galactic-centre/searches.json
      label: "Log of the catalogue and literature searches"
    - path: findings/code/webb-roman-25-changed-stars-galactic-centre/README.md
      label: "Data, method, limits and acknowledgements in more detail"
  data_inputs: "JWST NIRCam images and source lists of programmes 1939, 2045, 2092, 2221, 5365 and 10678 (F212N, F210M, F480M); Roman programme 1054, F213, October 2026 (MAST); VIRAC2 (ESO archive); GALACTICNUCLEUS (J/A+A/631/A20); Spitzer list J/ApJS/175/147"
credit:
  observed_by: "NASA/ESA/CSA JWST (programmes 1939, 2045, 2092, 2221, 5365 and 10678); NASA Nancy Grace Roman Space Telescope; ESO VISTA (VVV and VVVX surveys); ESO VLT (GALACTICNUCLEUS)"
  measured_by: "Josh Ludan, with AI agents (Claude), from public data"
  found_by: "Josh Ludan, with AI agents (Claude). The team of JWST programme 10678 reported 37 unnamed variables from the same images before (arXiv:2611.24110); some may be the same stars"
data:
  survey: "JWST; Roman; VVV and VVVX; GALACTICNUCLEUS"
  release: "JWST and Roman programme 1054 public data in MAST, December 2026; VIRAC2"
  usage_rules: "Public data. Credit NASA/ESA/CSA JWST with the programme numbers, NASA Roman (commissioning programme CAR-910 Early GBTDS observations, PID 1054), MAST and ESO; full wording in the README"
known_check:
  date: "2026-12-23"
  sources: ["arXiv", "Crossref", "Zenodo", "SIMBAD", "VSX", "VizieR", "Gaia DR4", "Skydex"]
  result: "The team of JWST programme 10678 reports 37 high-amplitude variables from the same images without names or positions (arXiv:2611.24110); some of our stars can be among them. None of the 25 is listed as variable in VSX, VIVACE, the lists of Galactic Centre variables and Miras that we could open (Matsunaga et al. 2009 and six others), or among the most variable VVV sources (arXiv:2401.14471; nearest 55 arcsec away). J174552.36 may be the young-star candidate SPICY 62466 (0.6 arcsec away, class uncertain). None is in Gaia DR4, nor in two lists of lens candidates from the same Roman images (doi:10.5281/zenodo.25547245, doi:10.5281/zenodo.25146629). NASA ADS full text (23 December 2026): no earlier report of this result under any of their names. Not reached or not searched: the live VSX site (copy used), the main CDS sites (copies used), OGLE's list J/AcA/63/21, lists that are not in VizieR. Full log: findings/code/webb-roman-25-changed-stars-galactic-centre/searches.json."
reported_to: "not yet"
---

## Plain-language summary

In November 2026 the team behind Webb's survey of the Galactic Centre reported 37 strongly variable stars there, without names or positions (Schödel et al. 2026, arXiv:2611.24110). We compared the same images with older public ones and found 25 stars that became 2.5 to 6 times fainter or brighter within two to four years. Roman confirms them. Some may be the same stars; we add names, positions and earlier history.

## Introduction

Stars near the Galactic Centre change strongly when they pulsate, when dust hides them, or when gas falls onto young stars (VISTA examples: Lucas et al. 2024, MNRAS 528, 1789).

## Methods

We compared about 53,000 stars in Webb images at 2.1 µm: programmes 1939, 2045, 2092, 2221 and 5365 (2022 to 2024) against 10678 (September 2026). Steady neighbours, 34 to 208 per star, set the scale (typical scatter 0.05 mag). Four older images have a slightly different filter (effect at most 0.1 mag).

Of 61 clean changes of 1 mag or more, 13 are known variables in VIVACE (Molnar et al. 2022, MNRAS 509, 2566) and were left out. Roman confirmed 38 of the others; we kept the 25 clearest.

## Results

**Webb shows the changes; Roman confirms them.** In October 2026 it saw every star at least 0.9 mag from its older level, 24 within 0.4 mag of Webb's September level; neighbours disturb J174540.77. Every star stayed in place within 0.05 arcsec.

**Seven stars had looked steady whenever VISTA saw them, from 2010 to 2019.** Five are now 1.1 to 2.2 mag fainter than the VLT saw them. Two had lost about 1 mag by 2023. J174646.54 and J174552.36 were faint in 2023 and have come back, the latter not quite.

| Star | VLT, 2015 to 2018 | Webb, older | Webb, Sep 2026 | Roman, 8 Oct 2026 | Remark |
|---|---|---|---|---|---|
| J174651.38−283154.4 | 16.2 | 16.20 (2023) | 18.22 | 18.58 | 16% of the light left; varied before |
| J174605.58−284506.2 | 16.3 | 16.42 (2022) | 18.11 | 18.25 | steady before |
| J174540.99−285734.5 | 16.1 | 16.16 (2023) | 17.22 | 17.24 | steady before |
| J174543.50−285710.3 | 14.7 | 15.52 (2023) | 16.77 | 16.74 | steady before; fainter by 2023 |
| J174552.55−285214.2 | 14.2 | 15.33 (2023) | 16.38 | 16.40 | steady before; fainter by 2023 |
| J174549.03−285200.7 | 15.1 | 15.43 (2023) | 16.46 | 16.44 | steady before |
| J174540.77−285717.0 | 17.6 | 15.57 (2023) | 16.61 | 17.02 | by far the reddest |
| J174553.02−285136.9 | | 18.41 (2023) | 16.56 | 16.58 | strongest brightening |
| J174603.91−284511.3 | 16.7 | 17.67 (2022) | 16.20 | 16.18 | |
| J174646.54−282824.2 | | 17.74 (2023) | 16.38 | 16.45 | steady before; came back |

Ten of the 25 stars (all: stars.csv), in Ks magnitudes. Errors: Webb 0.1 to 0.2, Roman 0.05 to 0.25. "Before": VISTA.

## Discussion

**What they are is open.** Only J174651.38 and J174724.05 show slow waves of 1 mag in VISTA's data, as long-period variables do. Of 20 stars measured at 4.8 µm, 16 are redder than 97% of their surroundings, a sign of dust. Yet 19 are at least 1 mag fainter than the faintest of 290 known Miras near the Galactic Centre (Matsunaga et al. 2009, MNRAS 399, 1709; Spitzer, 4.5 µm); corrected for dust, 14 still are. At that distance most are hardly ordinary Miras. Fainter giants behind changing dust or young stars are possible; J174552.36 may be the young-star candidate SPICY 62466.

Five stars have two dates at 4.8 µm. All are redder when faint. Three changed 0.37 to 0.40 times as much as at 2.1 µm, as dust predicts (0.39 ± 0.09; Fritz et al. 2011, ApJ 737, 73), the two with slow waves 0.51 and 0.55 times. We left out one star that changed only at 2.1 µm, unexplained.

**Limits.** Four changes barely reach 1 mag (1.00 to 1.04). Two or three dates give neither periods nor shapes. The older level rests on one Webb date, but the VLT saw 10 of the 11 dimmed stars about as bright or brighter. The search is incomplete: its first step found 56% of 1,680 artificial changes.

Spectra from 2.0 to 2.4 µm would settle the type: carbon monoxide absorption means a giant, hydrogen emission a young star.
