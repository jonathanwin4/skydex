---
parent: ngc-3621-hsc-44261340-fade
id: vlass-radio-alma-co-and-2008-limits
title: "No radio source at HSC 44261340 at 3 GHz, and too little CO to explain its dust as a smooth foreground cloud"
kind: follow-up
author: "Brian Jordan (@bcjordan)"
date: "2026-12-24"
summary: "Three stacked VLASS visits show nothing at the star (3σ = 242 μJy/beam), which disfavors a long-lived luminous Type IIn supernova. ALMA finds little CO there. A closed 150–200 K dust shell would be about 8 times too bright at 21 μm."
evidence:
  - label: "VLASS 3 GHz, stack of 2019, 2022 and 2024"
    value: "−36.99 ± 80.70 μJy/beam. 3σ = 242.1 μJy/beam, or 1.28 × 10²⁵ erg/s/Hz at 6.64 Mpc. A catalogued source 109″ away came back 9.37% below its published flux."
  - label: "PHANGS-ALMA CO(2–1), 1.82″ beam"
    value: "0.045 ± 0.530 K km/s. Beam-averaged A_V from CO-traced gas is below 0.54 mag (estimate + 3σ). No significant line wings."
  - label: "ALMA 1.3 mm continuum, 1.11″ × 0.90″ beam"
    value: "−55.8 ± 96.9 μJy/beam, 3σ = 290.6 μJy/beam."
  - label: "Closed dust shell of 50,000 L☉"
    value: "Matching F770W needs 153–194 K and gives 183–207 μJy at 21 μm. Webb measured 24.2 ± 3.3 μJy, lower by 48 to 56 times its error."
  - label: "Early 2008"
    value: "CPAPIR on 12 January 2008: J > 18.1 (Vega, 3σ), M_J > −11.1. The single ASAS-3 detection on 29 February 2008 is probably galaxy light."
images:
  figure: findings/followups/ngc-3621-hsc-44261340-fade/assets/vlass-radio-alma-co-and-2008-limits/vlass_alma_ngc3621.webp
  figure_caption: "Top: stacked VLASS 3 GHz image, PHANGS-ALMA CO(2–1) map and ALMA 1.3 mm continuum, each 24″ wide. Bottom: CO spectrum at the star, the radio limit against example supernova fading curves, and closed dust shells against the Webb fluxes."
reproduce:
  command: "python3 findings/followups/ngc-3621-hsc-44261340-fade/code/vlass-radio-alma-co-and-2008-limits/verify.py"
  data_inputs: "The attached tables and numpy. measure.py repeats the image measurements from about 9 MB of public VLASS and ALMA cutouts. cpapir_j.py repeats the J-band limit from one public image."
  files:
    - path: findings/followups/ngc-3621-hsc-44261340-fade/code/vlass-radio-alma-co-and-2008-limits/README.md
      label: "Method, files and run order"
    - path: findings/followups/ngc-3621-hsc-44261340-fade/code/vlass-radio-alma-co-and-2008-limits/verify.py
      label: "Offline check of the reported numbers"
    - path: findings/followups/ngc-3621-hsc-44261340-fade/code/vlass-radio-alma-co-and-2008-limits/measure.py
      label: "Radio, CO and continuum measurements from public cutouts"
    - path: findings/followups/ngc-3621-hsc-44261340-fade/code/vlass-radio-alma-co-and-2008-limits/radiolib.py
      label: "Sampling, beam and noise functions"
    - path: findings/followups/ngc-3621-hsc-44261340-fade/code/vlass-radio-alma-co-and-2008-limits/models.py
      label: "Dust shell and supernova curves"
    - path: findings/followups/ngc-3621-hsc-44261340-fade/code/vlass-radio-alma-co-and-2008-limits/cpapir_j.py
      label: "J-band limit of January 2008"
    - path: findings/followups/ngc-3621-hsc-44261340-fade/code/vlass-radio-alma-co-and-2008-limits/figure.py
      label: "Figure"
    - path: findings/followups/ngc-3621-hsc-44261340-fade/code/vlass-radio-alma-co-and-2008-limits/style.py
      label: "Figure style and map panels"
    - path: findings/followups/ngc-3621-hsc-44261340-fade/code/vlass-radio-alma-co-and-2008-limits/photometry.csv
      label: "Radio and millimeter fluxes at the star"
    - path: findings/followups/ngc-3621-hsc-44261340-fade/code/vlass-radio-alma-co-and-2008-limits/vlass_controls.csv
      label: "VLASS fluxes at 1,441 control positions"
    - path: findings/followups/ngc-3621-hsc-44261340-fade/code/vlass-radio-alma-co-and-2008-limits/positive_control.csv
      label: "Catalogued source used as a check"
    - path: findings/followups/ngc-3621-hsc-44261340-fade/code/vlass-radio-alma-co-and-2008-limits/co21_spectrum.csv
      label: "CO(2–1) spectrum at the star"
    - path: findings/followups/ngc-3621-hsc-44261340-fade/code/vlass-radio-alma-co-and-2008-limits/line_windows.csv
      label: "CO line and wing integrals"
    - path: findings/followups/ngc-3621-hsc-44261340-fade/code/vlass-radio-alma-co-and-2008-limits/wing_scan.csv
      label: "Search for CO line wings"
    - path: findings/followups/ngc-3621-hsc-44261340-fade/code/vlass-radio-alma-co-and-2008-limits/asas3_february_2008.csv
      label: "ASAS-3 rows around 29 February 2008"
    - path: findings/followups/ngc-3621-hsc-44261340-fade/code/vlass-radio-alma-co-and-2008-limits/products.csv
      label: "Public images used"
---

## Result

I checked whether HSC 44261340 could have ended in a supernova that dust hid from optical surveys. Dust does not block 3 GHz radio waves. I also checked where the dust in front of the star was before it faded, and whether a closed dust shell could hide the star today.

- **Radio:** nothing is detected. A long-lived, luminous Type IIn supernova is strongly disfavored. A faint Type II-P supernova would not be seen.
- **CO:** there is too little molecular gas along this line of sight to supply the star's earlier extinction as a smooth cloud. Dust close to the star is the simpler explanation, but not the only one.
- **Dust today:** a closed 150–200 K shell around a star of the original luminosity does not fit the Webb fluxes.

None of this shows that a black hole formed.

## Radio limit

I measured the flux at the fixed star position in the three [VLASS](https://science.nrao.edu/vlass) quick-look images and averaged them by inverse variance. The noise is the scatter at 1,441 positions in the galaxy disk, after clipping.

| Visit | Flux (μJy/beam) | 3σ (μJy/beam) |
|---|---:|---:|
| 2019-07-14 | +86.6 ± 160.9 | 482.8 |
| 2022-02-03 | −84.4 ± 121.2 | 363.6 |
| 2024-09-22 | −67.3 ± 140.4 | 421.1 |
| **Stack** | **−37.0 ± 80.7** | **242.1** |

Two checks support the limit. The same code recovers a catalogued source 109″ away at 4.23 mJy, against 4.67 mJy published. Of 100 fake sources added at five times the noise, 94 came back above 3σ.

A supernova between June 2004 and April 2009 would have been 10 to 20 years old at these visits. The table gives the average luminosity the stack would see, extrapolated from [published radio fits](https://www.physics.usyd.edu.au/sifa/vast/uploads/Main/vast_memo3.pdf). They are examples, not a full population.

| Example | June 2004 event (erg/s/Hz) | April 2009 event (erg/s/Hz) | Seen above 1.28 × 10²⁵? |
|---|---:|---:|---|
| IIn, like SN 1978K | 1.4 × 10²⁸ | 2.4 × 10²⁸ | Yes, by over 1,000 times |
| II-L, like SN 1979C | 6.8 × 10²⁶ | 8.8 × 10²⁶ | Yes, by over 50 times |
| IIb, like SN 1993J | 1.1 × 10²⁵ | 7.3 × 10²⁵ | Only if it was late |
| Faint II-P | 2.7 × 10²³ | 3.8 × 10²³ | No |

I also looked at the RACS images from ASKAP. They failed the same kind of flux check in this field, so I quote no limit from them.

## Where was the dust before the fade?

The [earlier spectral fit](https://skydex.org/ngc-3621-hsc-44261340-fade#followup-vlt-spitzer-jwst-bolometric-collapse) gave about 2 mag of visual extinction before the fade. A smooth molecular cloud supplying all of it would need about 6.1 K km/s of CO(2–1). The [PHANGS-ALMA](https://sites.google.com/view/phangs/home) map has 0.045 ± 0.530 K km/s at the star. With a Galactic CO-to-H₂ conversion and a line ratio of 0.65, that is A_V < 0.54 mag.

This favors dust local to the star, probably circumstellar. It is not proof. The beam is 1.82″, or 59 pc, so a small dense cloud could be diluted. Atomic gas, or molecular gas without CO, could also hold dust.

The CO spectrum shows no convincing high-velocity gas between 50 and 300 km/s from the local velocity. The strongest feature is 2.1σ, and 62% of the positions tested, counting the star, do at least as well. The 1.3 mm limit of 290.6 μJy/beam corresponds to thousands of solar masses of dust at 20–40 K, so it says nothing useful about dust from one star.

## A closed cool shell does not fit

Suppose the star still shines at 50,000 L☉ inside a closed shell with a single temperature. I chose the temperature that gives the measured 8.2 μJy at 7.7 μm, for dust emissivity proportional to frequency to the power β.

| β | Temperature | Predicted 21 μm flux | Excess over 24.2 ± 3.3 μJy |
|---:|---:|---:|---:|
| 0 | 194 K | 183 μJy | 48 times the error |
| 1 | 164 K | 202 μJy | 54 times the error |
| 1.5 | 153 K | 207 μJy | 56 times the error |

At 32,000 L☉ the excess is still 27 to 30 times the error. These figures use only the flux error, not uncertainty in the model. The conclusion is safe because the mismatch is a factor of 5 to 9.

This extends the [earlier 300 K shell test](https://skydex.org/ngc-3621-hsc-44261340-fade#followup-multiband-fade-and-dust-models) to cooler dust. Two ways to hide a star remain. Dust may [cover only part of the sky](https://skydex.org/ngc-3621-hsc-44261340-fade#followup-dust-survival-predictions) as seen from the star. Or most of the light could come from dust near 60 K or colder, with a little warm dust making the Webb flux.

## Two dates in early 2008

- **12 January 2008:** a J-band image from CPAPIR on the CTIO 1.5 m shows no new source. The 3σ limit is J > 18.1 (Vega), or M_J > −11.1, from 165 2MASS stars. It limits an outburst and is too shallow for the star itself.
- **29 February 2008:** ASAS-3 lists one detection, V = 14.3 to 12.3, at a position 24″ from the star. It comes two weeks after the [marginal WFI fade](https://skydex.org/ngc-3621-hsc-44261340-fade#followup-archive-sweep-2004-2013), so it could look like an outburst. I think it is a false alarm. It gets 2 mag brighter as the aperture grows, as extended galaxy light would. ASAS-3 measured nothing there on 27 February or 2 March. The listed Siding Spring frames of 1 March 2008 could settle it.

ASAS-3 marks frames without a measurement as 29.999. Those rows are not upper limits.

## What would help

A calibrated image from the ATCA observations of SN 2024ggi, 2′ away, could go deeper than VLASS. I found the raw files but no public calibrated image.

## Credits

VLASS is a survey by the National Radio Astronomy Observatory, served here by CADC. This work uses ALMA data 2017.1.00886.L (PHANGS). ALMA is a partnership of ESO, NSF and NINS with NRC, NSTC, ASIAA and KASI, in cooperation with Chile. CPAPIR data come from the Observatoire du Mont-Mégantic archive at CADC. ASAS-3 data come from the All Sky Automated Survey. Claude (Anthropic) did the analysis and drafted this text under Brian Jordan's direction. No outside astronomer has checked it.
