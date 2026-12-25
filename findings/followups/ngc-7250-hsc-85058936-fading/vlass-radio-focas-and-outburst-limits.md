---
parent: ngc-7250-hsc-85058936-fading
id: vlass-radio-focas-and-outburst-limits
title: "No radio source or bright 2009–2015 outburst at HSC 85058936, and the 2014 Subaru frames miss it"
kind: follow-up
author: "Brian Jordan (@bcjordan)"
date: "2026-12-24"
summary: "Three stacked VLASS visits show nothing at the star (3σ = 244 μJy/beam). Pan-STARRS1 and LCOGT show no outburst brighter than about M = −13 to −14 on the nights sampled. The star falls 1–2″ off the detector in the 2014 Subaru images."
evidence:
  - label: "VLASS 3 GHz, stack of 2019, 2021 and 2024"
    value: "+19.79 ± 81.28 μJy/beam. 3σ = 243.9 μJy/beam, or 1.14 × 10²⁶ erg/s/Hz at 19.8 Mpc and 5.48 × 10²⁵ at 13.7 Mpc."
  - label: "Subaru/FOCAS, 31 July 2014"
    value: "Star fits to the SMOKA previews put the target 1.5–1.9″ off the right chip in I and 1.2–1.6″ off in R. It is 18–19″ off the left chip."
  - label: "Pan-STARRS1, 2009–2014"
    value: "No outburst in the usable frames. 90% recovery limits: M = −13.0 to −14.0 in i and z, −14.1 to −14.7 in y."
  - label: "LCOGT 1 m, May 2014 to September 2015"
    value: "17 frames on 13 nights, largest |S/N| 1.7. 90% recovery limits: M = −12.8 to −14.2 in i and r."
  - label: "Distance"
    value: "19.8 Mpc (μ = 31.48) is close to the Cepheid distances. The Tully–Fisher distance of 13.7 Mpc (μ = 30.68) lowers every luminosity by 2.09 times, or 0.32 in log L."
images:
  figure: findings/followups/ngc-7250-hsc-85058936-fading/assets/vlass-radio-focas-and-outburst-limits/vlass_focas_ngc7250.webp
  figure_caption: "Top: stacked VLASS 3 GHz image, a diagram of the target in the FOCAS chip gap, and the radio limit against example supernova fading curves. Bottom: outburst limits from Pan-STARRS1 and LCOGT, and the 2013 luminosity at two distances."
reproduce:
  command: "python3 findings/followups/ngc-7250-hsc-85058936-fading/code/vlass-radio-focas-and-outburst-limits/verify.py"
  data_inputs: "The attached tables and numpy. measure.py in the companion follow-up on NGC 3621 repeats the VLASS measurement for both galaxies from public cutouts."
  files:
    - path: findings/followups/ngc-7250-hsc-85058936-fading/code/vlass-radio-focas-and-outburst-limits/README.md
      label: "Method, files and limits of each check"
    - path: findings/followups/ngc-7250-hsc-85058936-fading/code/vlass-radio-focas-and-outburst-limits/verify.py
      label: "Offline check of the reported numbers"
    - path: findings/followups/ngc-7250-hsc-85058936-fading/code/vlass-radio-focas-and-outburst-limits/models.py
      label: "Supernova curves"
    - path: findings/followups/ngc-7250-hsc-85058936-fading/code/vlass-radio-focas-and-outburst-limits/figure.py
      label: "Figure"
    - path: findings/followups/ngc-7250-hsc-85058936-fading/code/vlass-radio-focas-and-outburst-limits/photometry.csv
      label: "VLASS fluxes at the star"
    - path: findings/followups/ngc-7250-hsc-85058936-fading/code/vlass-radio-focas-and-outburst-limits/vlass_controls.csv
      label: "VLASS fluxes at 140 control positions"
    - path: findings/followups/ngc-7250-hsc-85058936-fading/code/vlass-radio-focas-and-outburst-limits/ps1_limits.csv
      label: "Pan-STARRS1 limits by frame"
    - path: findings/followups/ngc-7250-hsc-85058936-fading/code/vlass-radio-focas-and-outburst-limits/lco_limits.csv
      label: "LCOGT limits by frame"
    - path: findings/followups/ngc-7250-hsc-85058936-fading/code/vlass-radio-focas-and-outburst-limits/focas_edges.csv
      label: "FOCAS star fits and distances from the chip edges"
    - path: findings/followups/ngc-7250-hsc-85058936-fading/code/vlass-radio-focas-and-outburst-limits/products.csv
      label: "Public VLASS images used"
---

## Result

These checks add no sign of an explosion at HSC 85058936, and they close one open archive lead. They cannot tell a pulsating star from one that vanished. The [pulsating-star explanation](https://skydex.org/ngc-7250-hsc-85058936-fading#followup-timing-lbt-and-pulsation-test) stands.

## Radio limit

I measured the flux at the fixed star position in three [VLASS](https://science.nrao.edu/vlass) quick-look images and averaged them by inverse variance. The noise is the scatter at 140 positions in the galaxy disk, after clipping.

| Visit | Flux (μJy/beam) | 3σ (μJy/beam) |
|---|---:|---:|
| 2019-05-19 | −44.1 ± 136.5 | 409.4 |
| 2021-10-24 | +123.6 ± 122.8 | 368.3 |
| 2024-05-25 | −29.0 ± 118.9 | 356.6 |
| **Stack** | **+19.8 ± 81.3** | **243.9** |

Adding the small positive excess over the disk median gives a more cautious limit of 280 μJy/beam. All 100 fake sources added at five times the noise came back above 3σ.

An explosion between December 2013 and October 2015 would have been about 4 to 10 years old at these visits. Extrapolated [published radio fits](https://www.physics.usyd.edu.au/sifa/vast/uploads/Main/vast_memo3.pdf) for SN 1978K (IIn), SN 1979C (II-L) and SN 1993J (IIb) lie above the limit. A faint Type II-P lies over 100 times below it. A later explosion would be less well tested, because some visits could come before it.

## The Subaru lead is closed

An [earlier follow-up](https://skydex.org/ngc-7250-hsc-85058936-fading#followup-multiband-hst-and-archive-audit) listed Subaru/FOCAS images from 31 July 2014 as a priority once the SMOKA archive returned. SMOKA is back. The observers put the 10th-magnitude star TYC 3203-450-1 in the gap between the two chips, and the target fell in the gap with it.

I matched 79 to 97 Pan-STARRS1 stars per chip to the preview images, with 0.4–0.5″ scatter. The target is **1.2–1.9″ outside the right chip** in R and I. I did not fit B and V, but their pointings agree within 0.3″. Preview pixels are 0.8″, so the target could touch the last pixel or two. It would still be lost in the bright star's halo.

SMOKA lists no Hyper Suprime-Cam, MOIRCS or IRCS data within 20′, which answers the other Subaru question in that follow-up.

## No bright outburst on the nights sampled

The target is 8.8″ from the bright star. I subtracted the star's average halo, took the noise from other positions at the same radius, and added fake stars. The limits below are where at least 90% of the fakes were recovered.

| Dates | Data | Limit (AB) | Absolute limit at 19.8 Mpc |
|---|---|---|---|
| 2010-09 to 2014-11 | Pan-STARRS1 i, z | 17.75–18.75 | −14.0 to −13.0 |
| 2009-09 to 2012-12 | Pan-STARRS1 y | 17.0–17.5 | −14.7 to −14.1 |
| 2014-05-26 to 2015-09-13 | LCOGT i, r | 17.5–19.0 | −14.2 to −12.8 |

This excludes a normal supernova near peak on those nights. Most luminous red novae would be missed, and so would the star itself, which was near M = −7.4 in 2013.

- **One false positive:** two Pan-STARRS1 frames from 16 June 2014 show a signal at S/N 22 and 36, near i = 17. The images show a diffraction spike there. LCOGT saw nothing to i = 18.0 on 27 May and 18.25 on 23 June.
- **Calibration:** the Pan-STARRS1 i and z frames had no suitable stars nearby, so I used header zero points. Those limits could be about 0.2 mag too deep.
- **Gaps:** nothing covers December 2012 to August 2013, and most nights between the sampled ones are empty.
- **Palomar Transient Factory:** I tried 153 frames. The bright star was off its expected position in 123, and its halo swamped the rest. I quote no limit.

## How much the distance matters

Other follow-ups here use 19.8 Mpc. That is close to the Cepheid distances: μ = 31.50 ± 0.08 from [SH0ES in 2016](https://arxiv.org/abs/1604.01424) and 31.63 ± 0.13 from [SH0ES in 2022](https://arxiv.org/abs/2112.04510). Papers on SN 2013dy also quote [13.7 ± 3.0 Mpc](https://arxiv.org/abs/1310.5188) from the Tully–Fisher relation.

| Quantity | 19.8 Mpc | 13.7 Mpc |
|---|---:|---:|
| Distance modulus | 31.48 | 30.68 |
| log L/L☉ of the star in 2013 | 4.70–4.86 | 4.38–4.54 |
| VLASS 3σ (erg/s/Hz) | 1.14 × 10²⁶ | 5.48 × 10²⁵ |

I prefer the Cepheid distance. At the shorter one, the star would be an ordinary luminous AGB star rather than a borderline red supergiant. The outburst limits would become 0.8 mag deeper.

## What would settle it

New deep imaging, not more archive work. A return to the 2013 brightness would show that the star survived.

## Credits

VLASS is a survey by the National Radio Astronomy Observatory, served here by CADC. Other data come from the Pan-STARRS1 archive at STScI, the Las Cumbres Observatory archive and the SMOKA archive of the National Astronomical Observatory of Japan. The FOCAS panel is a diagram, not a Subaru image. Claude (Anthropic) did the analysis and drafted this text under Brian Jordan's direction. No outside astronomer has checked it.
