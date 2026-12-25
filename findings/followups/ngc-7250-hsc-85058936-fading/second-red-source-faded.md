---
parent: ngc-7250-hsc-85058936-fading
id: second-red-source-faded
title: A second red source in the same Hubble field also faded, by at least 2.6 mag
kind: follow-up
author: cenobyte (@cenobyte)
date: 2026-12-24
summary: HSC 66221429, 21 arcsec from HSC 85058936, was steady in late 2013 and undetected in October 2023. Of 162 similar red sources, only these two faded by more than 2 mag. Its nature is unknown.
coords:
  ra_deg: 334.578964
  dec_deg: 40.542091
images:
  figure: findings/followups/ngc-7250-hsc-85058936-fading/assets/second-red-source-faded/figure.webp
  figure_caption: Left, HSC 66221429 in F814W. The circles have a radius of 0.25 arcsec and the scale bars are 0.5 arcsec. Right, brightness in 2023 relative to 2013 for 313 compact sources in the field.
evidence:
  - label: F814W, 2013
    value: 622 ± 19, 573 ± 20 and 567 ± 25 nJy on 5 October, 2 November and 1 December
  - label: F814W, 2023
    value: Not detected in four visits, 17 to 27 October. Forced fits give 16 to 26 nJy with errors of 9 to 11 nJy. The fade is at least 2.6 mag (3σ).
  - label: Color
    value: F350LP detected in all 11 visits of 2013, at 118 to 159 nJy. F555W not detected (7 ± 11 and 17 ± 11 nJy).
  - label: Field control
    value: Two of 162 red sources and none of 151 bluer ones faded by more than 2 mag. The two are HSC 66221429 and HSC 85058936.
reproduce:
  command: python3 findings/followups/ngc-7250-hsc-85058936-fading/code/second-red-source-faded/check.py
  data_inputs: "Attached tables for the quick check. The full run reads public Hubble products (GO 12880 and 17079) and the HSC v3 table from MAST. See README.md."
  files:
    - path: findings/followups/ngc-7250-hsc-85058936-fading/code/second-red-source-faded/README.md
      label: How to repeat the full measurement
    - path: findings/followups/ngc-7250-hsc-85058936-fading/code/second-red-source-faded/check.py
      label: Quick check of the quoted numbers
    - path: findings/followups/ngc-7250-hsc-85058936-fading/code/second-red-source-faded/photometry.csv
      label: Fluxes of HSC 66221429 in 20 Hubble images
    - path: findings/followups/ngc-7250-hsc-85058936-fading/code/second-red-source-faded/field_control.csv
      label: 2023/2013 ratios for the comparison sources
---

## Result

While remeasuring [Craig Vander Galien's finding](https://skydex.org/ngc-7250-hsc-85058936-fading), I found another red source that disappeared from the same Hubble images. It is HSC v3 MatchID 66221429, at RA 334.57896°, Dec +40.54209°.

It was present in every F814W and F350LP visit from 28 September to 11 December 2013. It is missing from all four F814W visits of October 2023. No source within 4″ looks like the same star after moving, and Gaia DR4 has nothing within 5″.

## How unusual is this?

I measured compact HSC sources of similar brightness (F814W 22.5 to 24.9) in the two October 2023 visits processed for this test. I scaled each image to the field median. Of 162 sources with F350LP − F814W of at least 0.9, only this one and HSC 85058936 faded by more than 2 mag. I excluded one bluer source because a bright-star spike spoiled its 2023 fit. It is still visible.

I ran this control after finding the source. It covers part of the field and is not a complete search.

## What it could be

I do not know what the source is. A long-period variable is the simplest explanation, as in [James Guillochon's test](https://skydex.org/ngc-7250-hsc-85058936-fading#followup-timing-lbt-and-pulsation-test) of HSC 85058936. The 2013 visits span only 74 days, too short to show a slow cycle. Two such fades in one field also suggest that large variability, not a rare collapse, may explain both.

## Limits

- No image I used fills the gap between 2013 and 2023. The 2015 F814W image misses the source. In the November 2022 JWST/NIRCam images it falls between the detectors.
- The Hubble Catalog of Variables does not flag it, using the 2013 data alone. The nearest published Cepheid is 14.8″ away (Hoffmann et al. 2016).
- I found no earlier report of this fade in arXiv, Zenodo or Skydex on 24 December 2026. SIMBAD was unavailable for my search.
- Absolute fluxes could be off by about 15%.

A new deep F814W image would test whether the source has returned.

## AI disclosure

Claude (Anthropic) wrote the code, made the measurements and drafted this text under the author's direction. No astronomer has checked it.
