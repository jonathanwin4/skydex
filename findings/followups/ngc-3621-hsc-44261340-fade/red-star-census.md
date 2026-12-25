---
parent: ngc-3621-hsc-44261340-fade
id: red-star-census
title: "Only 1 of 1,008 similarly bright red stars in NGC 3621 vanished: HSC 44261340"
kind: follow-up
author: "Will DePue (@0hq)"
date: "2026-12-24"
summary: "Hubble images from 2003 and later show HSC 44261340 is the only one of 1,008 similarly bright red stars that faded by more than 1.5 mag (3σ). A second, fainter star also vanished, but it was missing in 1994–95 too, so it is probably a variable."
evidence:
  - label: "Red stars of similar brightness"
    value: "1,008 stars with V−I > 1.8 (AB) and 2003 F814W flux of 1.5–8 μJy. One faded by more than 1.5 mag at 3σ: HSC 44261340, by 4.1 mag (at least 3.1)."
  - label: "Fainter red stars"
    value: "1,153 stars of 0.8–1.5 μJy. Six faded by more than 1.5 mag at 3σ, none by more than 2.5 mag."
  - label: "Blind recovery"
    value: "The SN 2024ggi progenitor was 1.1 mag fainter in December 2023 than in February 2003, about 15 weeks before the supernova."
  - label: "Second vanished star, HSC 81318511"
    value: "F814W 0.81 μJy in 2003 and 0.04 ± 0.02 μJy in 2023. In 1994–95: F814W 0.03 ± 0.06 μJy, F555W −0.001 ± 0.008 μJy (0.157 in 2003)."
  - label: "HSC 44261340 in red light"
    value: "Lost 0.50 ± 0.13 μJy between 28 January 2004 and 15 February 2008. Suggestive only: 7 of 151 similar stars show a drop as large."
  - label: "HSC 44261340 in Kₛ"
    value: "Gemini stack, December 2024 to February 2026: change since January 2013 of −0.8 ± 0.8 μJy, so no recovery."
images:
  figures:
    - src: findings/followups/ngc-3621-hsc-44261340-fade/assets/red-star-census/red-star-faders.webp
      caption: "Hubble F814W images from February 2003 (top) and December 2023 (bottom), each 2.6″ wide. Orange marks bracket each star. Left to right: HSC 44261340, HSC 81318511, two of the fainter red stars that faded, and the SN 2024ggi progenitor."
    - src: findings/followups/ngc-3621-hsc-44261340-fade/assets/red-star-census/second-star.webp
      caption: "HSC 81318511 is absent in 1994–95, bright in 2003 and absent in 2023. The Webb source at 5.6 μm is tentative. Each panel is 4″ wide."
    - src: findings/followups/ngc-3621-hsc-44261340-fade/assets/red-star-census/before-after.webp
      caption: "HSC 44261340 from the ground. Top: red light in 2004 and 2008, and the difference. Bottom: Kₛ in 2004, 2013 and 2024–26."
  crosshair: false
reproduce:
  command: "python3 findings/followups/ngc-3621-hsc-44261340-fade/code/red-star-census/check.py"
  data_inputs: "The attached tables are enough to repeat the counts. The full analysis uses public images: HST GO 5397, 9492 and 17189, JWST GO 7881, ESO EMMI and WFI, and Gemini South FLAMINGOS-2."
  files:
    - path: findings/followups/ngc-3621-hsc-44261340-fade/code/red-star-census/README.md
      label: "Method, checks and script order"
    - path: findings/followups/ngc-3621-hsc-44261340-fade/code/red-star-census/check.py
      label: "Recount the census from the tables"
    - path: findings/followups/ngc-3621-hsc-44261340-fade/code/red-star-census/census.csv
      label: "All 2,161 red stars, plus HSC 81318511"
    - path: findings/followups/ngc-3621-hsc-44261340-fade/code/red-star-census/second_star.csv
      label: "HSC 81318511 in each image"
---

## What this adds

If many red stars in NGC 3621 had vanished, ordinary variability or dust would be the easy explanation for HSC 44261340. I measured every red star seen in Hubble's February 2003 images again in later images, mostly from December 2023.

## How unusual is the fade?

Of 1,008 red stars about as bright as HSC 44261340 or brighter, it is the only one that faded by more than 1.5 mag at 3σ. Among 1,153 fainter red stars, six did, and none faded by more than 2.5 mag.

Foreground stars that moved between the images were the main source of false alarms. Across all colors, 139 stars brighter than 0.8 μJy seemed to fade by more than 1 mag, and 90 of them matched a star that had shifted. That test wrongly discards about 5% of steady stars as bright as this one and 18% of fainter ones, so the census could have missed a few real faders.

## A second vanished star

HSC 81318511 lies 136″ away, at RA 169.589918, Dec −32.850604. It is slightly too blue for the red sample (V−I = 1.78). It was a fixed point source in exposures three hours apart in 2003, and it had faded by at least 2.2 mag in 2023.

It was also missing in 1994–95, when Hubble was looking for Cepheids. The simplest explanation is a pulsating red giant caught near maximum in 2003. There are too few images to find a period, so this is a candidate explanation. Webb shows a faint source there at 5.6 μm in January 2026 (0.60 ± 0.15 μJy), but 2.5% of random nearby positions are as bright.

## What it means

Ordinary variability is a poor fit for HSC 44261340. It has [stayed faint in 2014–2025](https://skydex.org/ngc-3621-hsc-44261340-fade#followup-decam-2014-2025-and-early-hubble), when a normal pulsating star should have returned. The Kₛ limit disfavors most of the [3.9–10.4 μJy predicted](https://skydex.org/ngc-3621-hsc-44261340-fade#followup-dust-survival-predictions) for a survivor whose light leaks through its dust. A star behind thicker dust would be too faint to see.

HSC 81318511 is still a warning: a star one magnitude fainter can look as if it vanished and probably just varies. The 1994–95 images do not cover HSC 44261340, so the same check is not possible.

## Limits

The red sample includes some foreground stars. I rejected artifacts by eye. SIMBAD and NED queries for HSC 81318511 failed, and VSX lists nothing there. Red or near-infrared images of it spread over one or two years would test the pulsation. None of this shows whether HSC 44261340 collapsed, merged or is hidden by dust.

## Credits

Data come from NASA/ESA Hubble, NASA/ESA/CSA Webb, ESO and Gemini South. Anthropic Claude performed the analysis and prepared the figures, code and text.
