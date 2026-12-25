---
id: aw-microscopii-pulse-almost-gone
name: "AW Microscopii (HD 202759): reported as constant, it still pulses weakly after its 7.3-hour pulse faded"
short_description: "TESS and Gaia independently show that AW Microscopii, reported as no longer variable, still pulses every 6.9 hours"
claim: "TESS (2018-2025) and Gaia DR4 (2014-2019) independently show weak pulses of 6.87 and 7.00 hours, each of 0.006 to 0.011 mag, in the known RR Lyrae-type star AW Mic, which a 2021 paper reported as no longer variable. Its old 7.3-hour pulse fell from 0.09 mag in Hipparcos (1989-1993) to at most 0.005 mag in TESS, most steeply in 2001-2003 (ASAS-3). The 6.87-hour pulse has probably grown since 2001-2005; whether the old one will return is open."
claim_type: measurement
kind: weakly pulsating star whose main pulse faded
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
  figure: "findings/assets/aw-microscopii-pulse-almost-gone/pulse.webp"
  figure_caption: "Top: the 6.87-hour pulse of AW Microscopii in TESS and in Gaia, with the other three waves taken out (brighter is up). Middle: nine days of TESS light: four weak pulses drift in and out of step. Bottom: swing of the old 7.3-hour pulse since 1973, with 1-sigma bars; the 1973 value is read off a published figure."
coords:
  ra_deg: 319.77465
  dec_deg: -33.91887
  epoch_mjd: null
identifiers:
  - "AW Mic"
  - "HD 202759"
  - "HIP 105249"
  - "TYC 7481-15-1"
  - "TIC 266636711"
  - "Gaia DR4 6782827484463541760"
  - "Gaia DR3 6782827484463541760"
  - "2MASS 21190589-3355078"
  - "AllWISE J211906.00-335508.7"
  - "1SWASP J211905.91-335507.9"
  - "ASASSN-V J211906.01-335506.9"
summary_rows:
  - label: Weak pulses today
    value: "6.87 and 7.00 hours"
    dim: "TESS: 0.007 to 0.009 mag each in all four visits; Gaia DR4: 0.006 to 0.011 mag. Two weaker ones at 7.07 and 7.33 hours"
  - label: 6.87-hour pulse, 2001-2005
    value: "below 0.007 mag"
    dim: "ASAS-3, five years together, 95% limit"
  - label: Old pulse, 1989-1993
    value: "0.09 mag"
    dim: "Hipparcos: 0.094 ± 0.011 and 0.078 ± 0.014 mag, every 7.3 hours"
  - label: Old pulse, 2001
    value: "0.045 ± 0.003 mag"
    dim: "ASAS-3; 0.016 ± 0.003 mag in 2003"
  - label: Old pulse, 2014-2025
    value: "0.001 to 0.005 mag"
    dim: "TESS, four visits, fitted beside the other pulses, in redder light; Gaia DR4: 0.004 ± 0.001 mag"
  - label: Known before
    value: "Loss of the pulse reported in 2021"
    dim: "As a star that no longer varies, doi:10.32374/atom.2020.2.2. Two automatic TESS tables list a wave near 0.29 days without comment"
reproduce:
  command: "python3 findings/code/aw-microscopii-pulse-almost-gone/verify.py"
  files:
    - path: findings/code/aw-microscopii-pulse-almost-gone/README.md
      label: "What each file is, and the limits in more detail"
    - path: findings/code/aw-microscopii-pulse-almost-gone/verify.py
      label: "Recomputes the quoted numbers in about a minute (standard library)"
    - path: findings/code/aw-microscopii-pulse-almost-gone/swings.csv
      label: "Swing of the old pulse in every season, with error and noise"
    - path: findings/code/aw-microscopii-pulse-almost-gone/tess_pulses.csv
      label: "Swings of the four pulses in each TESS visit"
    - path: findings/code/aw-microscopii-pulse-almost-gone/hipparcos.csv
      label: "Hipparcos light, 1989 to 1993"
    - path: findings/code/aw-microscopii-pulse-almost-gone/asas3.csv
      label: "ASAS-3 light, 2000 to 2009"
    - path: findings/code/aw-microscopii-pulse-almost-gone/superwasp.csv
      label: "SuperWASP light, 2006 and 2007, 15-minute medians"
    - path: findings/code/aw-microscopii-pulse-almost-gone/tess.csv
      label: "TESS light, half-hour averages, four sectors"
    - path: findings/code/aw-microscopii-pulse-almost-gone/gaia_dr4.csv
      label: "Gaia DR4 light in three colours, 79 visits, 2014 to 2019"
    - path: findings/code/aw-microscopii-pulse-almost-gone/asas3_controls.csv
      label: "ASAS-3 field by field, seven steady stars and one steady pulsator"
    - path: findings/code/aw-microscopii-pulse-almost-gone/siding_spring_1973.csv
      label: "Light on four nights of 1973, read off the published figure"
    - path: findings/code/aw-microscopii-pulse-almost-gone/harvard.csv
      label: "Light on 2,161 Harvard plates, 1889 to 1989"
    - path: findings/code/aw-microscopii-pulse-almost-gone/gaia_dr4_values.csv
      label: "Values listed in the tables of Gaia DR4"
    - path: findings/code/aw-microscopii-pulse-almost-gone/make_figure.py
      label: "Draws the figure from these tables"
    - path: findings/code/aw-microscopii-pulse-almost-gone/searches.json
      label: "Log of the catalogue and literature searches"
  data_inputs: "Hipparcos epoch photometry (ESA 1997); ASAS-3 V light curve; SuperWASP DR1 (CERIT archive); TESS full-frame images, sectors 1, 28, 68 and 95 (MAST TESScut); Gaia DR4 tables and epoch photometry; DASCH DR7 (Harvard plates); Figure 1 of doi:10.1086/129623"
credit:
  observed_by: "ESA Hipparcos; ASAS; SuperWASP; NASA TESS; ESA Gaia; Harvard College Observatory (DASCH); Siding Spring Observatory (Przybylski & Bessell)"
  measured_by: "Josh Ludan, with AI agents (Claude), from public data; Gaia DPAC (6.87-hour frequency in the DR4 tables)"
  found_by: "Variability: Przybylski & Bessell (1974). 7.3-hour period: Hipparcos catalogue. Loss of the pulse: Bernard (2021). Weak pulses and timing of the fade: Josh Ludan, with AI agents (Claude)"
data:
  survey: "Hipparcos; ASAS-3; SuperWASP; TESS; Gaia; DASCH"
  release: "Hipparcos 1997; SuperWASP DR1; TESS sectors 1, 28, 68, 95; Gaia DR4; DASCH DR7"
  usage_rules: "Public data; credit ESA/Hipparcos, ASAS, the WASP consortium and CERIT-SC, NASA TESS, ESA/Gaia/DPAC and DASCH"
known_check:
  date: "2026-12-23"
  sources: ["PASP", "Astronomy Theory, Observations and Methods", "arXiv", "Crossref", "Zenodo", "VSX (VizieR copy)", "GCVS (VizieR copy)", "ASAS-SN variable stars (VizieR copy)", "all VizieR tables by position (Harvard mirror)", "Hipparcos catalogue", "Gaia DR3", "Gaia DR4", "Skydex"]
  result: "Known variable (GCVS and VSX: RRC:, V = 9.04 to 9.13; 0.479 d in the GCVS, 0.305684 d in VSX, 0.31 d in the Hipparcos catalogue). The loss of the pulse is known: a 2021 paper (doi:10.32374/atom.2020.2.2) concludes from its own data of 2020, ASAS-3 and SuperWASP that the star does not vary and has not for at least twenty years. Two automatic searches of TESS for binary stars list a wave near 0.29 days for the star, as an orbital period with score zero and without comment (0.2922 d in VizieR J/MNRAS/522/29, arXiv:2211.06194; 0.2902 d in J/A+A/691/A242). We found no earlier report that it still pulsates, of its separate weak pulses, or of when the old pulse faded. Gaia DR4 flags the star VARIABLE and lists 3.4922 per day (6.87 hours) in vari_classifier_feature, without a pulsating class; it is not in its RR Lyrae table. The ASAS-SN catalogue of variable stars has it as unclassified (VAR, 0.31 mag, 529 days). Not among the RR Lyrae stars studied with TESS in arXiv:2109.07329. Nothing on arXiv, Zenodo or Skydex by name, nor on Skydex by position. NASA ADS full text (23 December 2026): no earlier report of this result under any of its names. Not reached: SIMBAD. Full log: findings/code/aw-microscopii-pulse-almost-gone/searches.json."
reported_to: "not yet"
---

## Plain-language summary

AW Microscopii is a known pulsating star. Przybylski & Bessell (1974, PASP 86, 403) found its variations; Bernard (2021, doi:10.32374/atom.2020.2.2) reported that it no longer varies. TESS and Gaia show that it still does, weakly: two pulses of 6.87 and 7.00 hours each change its light by nearly 1 per cent. Its old 7.3-hour pulse, ten times as strong in 1990, has almost died away.

## Introduction

The star (magnitude 9.1, about 500 parsecs away) shines like 50 to 60 Suns. It is old and poor in metals, like RR Lyrae stars, but at about 7,500 K (Kinman et al. 2000, arXiv:astro-ph/0006179) it sits at the hot edge of the zone where such stars pulsate. On four nights in 1973 it varied by up to 0.08 mag, with more than one period at work. Two automatic TESS tables list a wave near 0.29 days, without comment.

## Methods

We searched TESS and Gaia blindly for periods and fitted the old period of 0.30565 days to each season of Hipparcos, ASAS-3 and SuperWASP. Errors come from resampled nights, noise from fits at other periods.

## Results

**TESS and Gaia each show the weak pulses.** In Gaia's 79 visits of 2014 to 2019 the strongest period is 6.87 hours (0.010 ± 0.001 mag), the next 7.00 hours. TESS independently shows both in 2018, 2020, 2023 and 2025, at 0.007 to 0.009 mag, beside weaker waves of 7.07 and 7.33 hours. No neighbour is bright enough to cause this. The 7.33-hour wave is probably what remains of the old pulse; Gaia has it too (0.004 ± 0.001 mag).

**The old pulse faded quickly.** It is the strongest period anywhere in Hipparcos and in ASAS-3 of 2001. By 2003 its swing had fallen by about two thirds. Two separate ASAS-3 fields agree, and none of seven nearby stars shows such a wave. From 2002 on it is measured at the known period.

| Year | Telescope | Swing (mag) | Noise reaches (95%) |
|---|---|---|---|
| 1990.7 | Hipparcos | 0.094 ± 0.011 | 0.068 |
| 1992.5 | Hipparcos | 0.078 ± 0.014 | 0.048 |
| 2001.5 | ASAS-3 | 0.045 ± 0.003 | 0.014 |
| 2002.7 | ASAS-3 | 0.020 ± 0.006 | 0.017 |
| 2003.7 | ASAS-3 | 0.016 ± 0.003 | 0.009 |
| 2004.6 | ASAS-3 | not seen, below 0.03 | 0.013 |
| 2005.7 | ASAS-3 | not seen, below 0.02 | 0.012 |
| 2006.6 | SuperWASP | 0.003 ± 0.001 | 0.002 |
| 2007.6 | SuperWASP | 0.004 ± 0.001 | 0.003 |
| 2008.4 | ASAS-3 | not seen, below 0.02 | 0.013 |
| 2016.6 | Gaia | 0.004 ± 0.001 | 0.002 |
| 2018 to 2025 | TESS | 0.001 to 0.005 | below 0.001 |

The drop since Hipparcos is 26-fold, or about 18-fold after allowing for the redder light of TESS, where such swings are about 0.7 times as large (arXiv:2405.13464, I band).

**The 6.87-hour pulse has probably grown.** ASAS-3 of 2001 to 2005 shows none above 0.007 mag; one as strong as in Gaia would have stood out. SuperWASP shows it at 0.005 mag in 2006 and 2007. Hipparcos could not have seen it.

## Discussion

Pulses in which the whole star swells and shrinks have periods much further apart, so at most one of the four can be of that kind. The others are probably waves running over parts of the star; the pair at 7.00 and 7.07 hours could also be one pulse of changing strength.

Will the old pulse return? In V338 Bootis one pulse vanished in 2022 and soon came back (arXiv:2411.09739). Two strong pulses of nearly equal period drifting out of step would also look like a fade. Slow ageing of the star should take far longer.

**Limits.** The 1973 nights fit a 7.3-hour swing of 0.05 mag, but 10.5 hours fits as well; Harvard plates are too coarse to help. SuperWASP's trend removal may shrink real swings.

A few weeks of photometry good to 0.002 mag each year, or the next TESS visit, would show whether the old pulse returns.
