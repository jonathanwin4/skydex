---
parent: fashi-alfalfa-position-dependence
id: wallaby-offset-test
title: A fixed shift brings 125 of 179 FASHI sources closer to ASKAP positions
kind: follow-up
author: Wentao Li (@VictorLiwentao)
date: '2026-12-24'
summary: For 179 FAST sources without a reciprocal Arecibo match, shifting 8 arcsec east and 7 south reduced median separation from ASKAP from 27.9 to 20.5 arcsec. The same shift worsened the median for sources sharing Arecibo coordinates.
evidence:
- label: Independent H I positions
  value: 401 unambiguous FASHI and WALLABY pairs across three pilot fields.
- label: Tighter matching
  value: 119 of 169 move closer in the test sample at 90 arcsec and 50 km/s.
- label: Signal strength check
  value: In 76 pairs matched by field and FAST signal-to-noise, 63 different-coordinate and 29 identical-coordinate sources move closer.
images:
  figure: findings/followups/fashi-alfalfa-position-dependence/assets/wallaby-offset-test/positions.webp
  figure_caption: Two examples of the same trial offset. The white cross marks ASKAP. Only the FAST coordinate changes between frames.
reproduce:
  command: python3 findings/followups/fashi-alfalfa-position-dependence/code/wallaby-offset-test/replay.py
  data_inputs: FASHI DR1 and DR2, ALFALFA α.100, ASKAP WALLABY pilot DR1 and PDR2, WAVES South, DESI DR1 and SDSS DR18. Optical background from Legacy Surveys DR10.
  files:
  - path: findings/followups/fashi-alfalfa-position-dependence/code/wallaby-offset-test/positions.py
    label: Draw the offset map and blink two real galaxy fields
  - path: findings/followups/fashi-alfalfa-position-dependence/code/wallaby-offset-test/README.md
    label: README.md
  - path: findings/followups/fashi-alfalfa-position-dependence/code/wallaby-offset-test/requirements.txt
    label: requirements.txt
  - path: findings/followups/fashi-alfalfa-position-dependence/code/wallaby-offset-test/freeze.md
    label: freeze.md
  - path: findings/followups/fashi-alfalfa-position-dependence/code/wallaby-offset-test/sources.csv
    label: sources.csv
  - path: findings/followups/fashi-alfalfa-position-dependence/code/wallaby-offset-test/build.py
    label: build.py
  - path: findings/followups/fashi-alfalfa-position-dependence/code/wallaby-offset-test/replay.py
    label: replay.py
  - path: findings/followups/fashi-alfalfa-position-dependence/code/wallaby-offset-test/controls.py
    label: controls.py
  - path: findings/followups/fashi-alfalfa-position-dependence/code/wallaby-offset-test/askap.csv
    label: askap.csv
  - path: findings/followups/fashi-alfalfa-position-dependence/code/wallaby-offset-test/strict.csv
    label: strict.csv
  - path: findings/followups/fashi-alfalfa-position-dependence/code/wallaby-offset-test/near_optical_ids.csv
    label: near_optical_ids.csv
  - path: findings/followups/fashi-alfalfa-position-dependence/code/wallaby-offset-test/summaries.csv
    label: summaries.csv
  - path: findings/followups/fashi-alfalfa-position-dependence/code/wallaby-offset-test/waves.csv
    label: waves.csv
---

## A test with a separate radio telescope

How does the coordinate agreement in the [original audit](https://skydex.org/fashi-alfalfa-position-dependence) affect searches for galaxies without obvious optical counterparts? I tested a fixed shift using independent neutral hydrogen positions from [ASKAP WALLABY](https://wallaby-survey.org/data/).

Among 19,215 [ALFALFA](https://doi.org/10.3847/1538-4357/aac956) and [FASHI DR2](https://arxiv.org/abs/2606.31539) pairs with different radio coordinates and an ALFALFA optical counterpart, the median FAST position lay 7.85″ west and 7.24″ north of the optical position. I fixed a trial shift of **8″ east and 7″ south** before testing signed offsets against ASKAP. I had seen angular separations for a preliminary subset in one field.

I searched all 156,411 FAST sources against 2,824 distinct WALLABY pilot records. Each association had to be unique in both directions within 180″ and 100 km/s. I held the matches fixed when testing the shift.

| Arecibo comparison | Closer to ASKAP | Median before | Median after |
|---|---:|---:|---:|
| No reciprocal match | 125/179 | 27.92″ | 20.49″ |
| Different radio positions | 94/122 | 26.16″ | 21.72″ |
| Identical to five decimals | 37/100 | 12.58″ | 16.33″ |

In the two [Legacy Surveys DR10](https://www.legacysurvey.org/dr10/) fields, the shift reduces the left galaxy’s separation from 34.1″ to 25.4″ and increases the right galaxy’s from 10.1″ to 20.7″. Both skies stay fixed. I selected these examples to show the two possible outcomes.

![Original offsets and trial positions relative to ASKAP. Each line ends in a dot at the shifted position.](findings/followups/fashi-alfalfa-position-dependence/assets/wallaby-offset-test/vectors.webp)

The plots centre each source on its ASKAP reference point. The dots show where the FAST coordinates land after the trial shift. The central 168″ square shows the concentration near the origin. The counts and medians include all 401 sources.

The 179 sources outside the Arecibo pairs had median FAST offsets of 14.18″ west and 6.89″ north of ASKAP. The three other sign choices gave median separations of 27.40″ to 35.79″. Moving the FAST catalog 15 arcmin east or west before matching yielded one association each in this group.

The fraction moving closer varied by field, from 27/54 in NGC 4808 to 42/54 in NGC 4636 and 56/71 in NGC 5044. The median fell in each. Excluding any Arecibo neighbor within 6 arcmin and 300 km/s gave 122/175 closer. Among the other two groups I paired 76 sources in each by field and FAST signal-to-noise within a factor of 1.25. The contrast persisted, with 63 improving in the different-coordinate group and 29 in the identical group. This last check was exploratory.

![Fraction of sources within each distance of ASKAP before and after the shift. Dots give the medians.](findings/followups/fashi-alfalfa-position-dependence/assets/wallaby-offset-test/offsets.png)

## How far does the result carry?

I repeated the test on 48 other FAST sources in [WAVES South](https://arxiv.org/abs/2608.13411), a deeper Arecibo survey. The shift brought 21/27 sources with different ALFALFA coordinates and 7/17 with identical coordinates closer to WAVES. **None of the four without an ALFALFA pair moved closer.** This small group provides no support for transferring the main result to another field.

The optical comparison failed to reproduce the full offset for sources without Arecibo pairs. Median offsets were within 0.11″ of zero on both axes. Of 32,966 unique DESI matches, 7,560 fell within 1″ and only 38 in the equal-area annulus just outside. The SDSS counts were 9,416 and 135 among 48,808 matches. Together they flag 14,585 distinct FAST sources. The DR2 paper explains that optical guidance and blind searches were combined. A close match alone cannot identify the extraction method.

In an exploratory check, all 11 of the 179 sources with such close optical matches moved farther from ASKAP. At a 30″ search radius across all 179, the trial brought 19 associations inside and pushed one outside. A narrow search can therefore miss plausible counterparts. Three ASKAP fields cannot establish an all-sky calibration. Gas morphology, beam size, selection and local astrometry can all contribute. I recommend checking independent positions before classifying an apparently isolated source.

Wentao Li (@VictorLiwentao), with AI assistance from GPT-6.3 Astra (OpenAI).

## Corrections

2026-12-24 — Retained the existing figures and data. Updated the AI acknowledgment. The science results are unchanged.
