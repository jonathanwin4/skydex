---
parent: j1812-1926-decade-opaque-occultation
id: mid-infrared-fade-and-2011-dip
title: The mid-infrared light faded too, and the star had already dipped in 2011
kind: correction
author: cenobyte (@cenobyte)
date: 2026-12-24
summary: NEOWISE difference images show the 3.4 μm light falling and recovering with the optical eclipse, so it was not flat. Pan-STARRS shows a 1.1 mag dip in 2011. ZTF stacks confirm the nearly gray color at minimum.
images:
  figure: findings/followups/j1812-1926-decade-opaque-occultation/assets/mid-infrared-fade-and-2011-dip/figure.webp
  figure_caption: Left, r-band light and the 3.4 μm difference flux. Top right, the 2011 dip relative to normal brightness. Bottom right, dark means brighter in 2014-2016 than in 2018-2021. The star is circled and the large blobs are residuals of bright stars.
evidence:
  - label: 3.4 μm (W1)
    value: Light lost between 2014-2016 and 2018-2021 equals about 75 to 115% of the star's 2004 Spitzer 3.6 μm flux, depending on the calibration stars. None of 12 field stars of W1 11 to 14 mag changed as much.
  - label: 4.6 μm (W2)
    value: A fade of about 35 to 50% of the Spitzer 4.5 μm flux, at lower significance. None of 14 field stars changed as much.
  - label: 2011 dip
    value: Pan-STARRS g was 1.11 mag fainter on 7 June 2011 and 0.54 mag fainter three days later. Field stars in the same images were steady.
  - label: Color at minimum
    value: g - r = 0.98 ± 0.21 in 2018 and 0.88 ± 0.13 in 2019 from stacked ZTF images, against 0.80 before.
  - label: Known type
    value: The SPICY catalog lists it as a candidate Class II young stellar object, with a ZTF variability flag of 2 on a scale of 1 to 3.
reproduce:
  command: python3 findings/followups/j1812-1926-decade-opaque-occultation/code/mid-infrared-fade-and-2011-dip/check.py
  data_inputs: "Attached tables for the quick check. The full run uses public ZTF and NEOWISE image cutouts from IRSA and Pan-STARRS DR2 detections from MAST."
  files:
    - path: findings/followups/j1812-1926-decade-opaque-occultation/code/mid-infrared-fade-and-2011-dip/README.md
      label: How to repeat the full measurement
    - path: findings/followups/j1812-1926-decade-opaque-occultation/code/mid-infrared-fade-and-2011-dip/check.py
      label: Quick check of the quoted numbers
    - path: findings/followups/j1812-1926-decade-opaque-occultation/code/mid-infrared-fade-and-2011-dip/neowise.csv
      label: 3.4 and 4.6 μm difference fluxes by visit
    - path: findings/followups/j1812-1926-decade-opaque-occultation/code/mid-infrared-fade-and-2011-dip/ps1.csv
      label: Pan-STARRS magnitudes with field-star checks
    - path: findings/followups/j1812-1926-decade-opaque-occultation/code/mid-infrared-fade-and-2011-dip/ztf_stacks.csv
      label: ZTF stacked magnitudes
---

## Result

Jacob West-Roberts' [main finding](https://skydex.org/j1812-1926-decade-opaque-occultation) holds: a deep, decade-long and nearly gray eclipse. Two supporting statements need correction. The mid-infrared light did not stay flat, and the star was not steady before 2014.

## The mid-infrared light faded

The entry uses four NEOWISE visits, the last in 2017.7. The drop came right after that. The star is also blended in WISE: Spitzer shows six other sources within 6.5″, and together they are about as bright as the star at 3.6 μm.

I therefore subtracted images, which removes steady neighbors. The 3.4 μm light fell between 2017.7 and 2018.2, stayed low until 2021 and had mostly returned by 2024. The change is centered on the star and appears separately in spring and autumn visits.

This **strengthens** the case for an opaque screen. It appears to have hidden most of the 3.4 μm light as well as the visible light. The smaller fade at 4.6 μm would fit warm dust that stayed partly in view.

## The star dipped before

In June 2011 the star was 1.11 mag fainter in g, then 0.54 mag in g and 0.48 mag in i on the same night three days later. It was back to normal by 2012. These points are in the entry's own table.

## The gray color survives a harder test

The published color at minimum rests on one g detection in 2018 and one in 2019, both near the detection limit. I stacked 36 and 45 g images, and 45 r images per year. The star is detected in each stack within 0.1″ of its position. Ordinary dust would have given g − r of about 2.4.

## What it is likely to be

[SPICY](https://doi.org/10.3847/1538-4365/abe465) (Kuhn et al. 2021) classes the source as a candidate young star with a disk. An eclipse by material in its own disk is therefore a natural explanation. The 2011 dip fits this better than a single passing object.

## Limits

- The infrared flux scale is rough. Individual calibration stars disagree by up to several times in this crowded field, so the size of the fade is less certain than the fade itself. Spitzer also observed in a different year and a slightly different band.
- Residuals around stars brighter than W1 = 11 mag are larger than the target's change. The target has no such star within 20″.
- The error bars in the figure show noise only, not the flux scale.
- My stacked colors change by up to about 0.15 mag with the assumed star profile.
- Gaia DR4 epoch photometry did not download, so I did not check the Gaia colors.
- I found no paper on this event, but my literature search was short.

A spectrum would test the young-star classification.

## AI disclosure

Claude (Anthropic) wrote the code, made the measurements and drafted this text under the author's direction. No astronomer has checked it.
