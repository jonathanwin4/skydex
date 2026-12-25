---
id: ultracool-white-dwarf-pair-j0538-2152
name: "J053817.23-215237.5"
short_description: "Rare ultracool white dwarf candidate travelling with a second, heavier-than-usual white dwarf"
claim: "Candidate infrared-faint (ultracool) white dwarf, J053817.23-215237.5, in a wide pair with the white dwarf candidate WDJ053816.57-215234.35: common proper motion of 160 mas/yr, 9.57 arcsec apart (about 1,400 au at 146 pc). Its r - i and i - z colours of -0.45 match the known infrared-faint white dwarfs and no ordinary cooling model. The case rests on DECam photometry and motion; there is no spectrum and no parallax of its own."
claim_type: new discovery
status: candidate
kind: infrared-faint-white-dwarf-candidate
uat:
  - White dwarf stars
  - Wide binary stars
  - Proper motions
moving: false
discoverer: "Wentao Li (@VictorLiwentao)"
discovered_date: "2026-12-24"

viewer: data-plot

coords:
  ra_deg: 84.571812
  dec_deg: -21.877074
  epoch_mjd: 57705.7

identifiers:
  - "NSC DR2 135032_9046"
  - "Gaia DR3 2964315509200377216"
  - "WDJ053816.57-215234.35"

images:
  cutouts:
    - src: "findings/assets/ultracool-white-dwarf-pair-j0538-2152/2015-12.webp"
      label: "Dec 2015, DECam g, r, i"
    - src: "findings/assets/ultracool-white-dwarf-pair-j0538-2152/2018-02.webp"
      label: "Feb 2018, DECam g, r, i"
  fov_arcsec: 28
  survey: legacy
  blink_surveys: []
  scale_label: '9.57" to its partner (about 1,400 au)'
  figure: "findings/assets/ultracool-white-dwarf-pair-j0538-2152/figure.webp"
  figure_caption: "Colours and brightness beside 86 known infrared-faint white dwarfs; line: ordinary hydrogen models, 0.6 Msun"

summary_rows:
  - label: separation
    value: "9.57 arcsec, about 1,400 au projected"
    dim: "at 146 pc (partner's Gaia DR4 parallax 6.86 ± 0.46 mas)"
  - label: motion
    value: "-17.6 ± 6.6, -166.6 ± 6.5 mas/yr"
    dim: "15 DECam images over 3.2 years; partner -19.6, -159.1 (Gaia DR3)"
  - label: colours
    value: "g - r = 0.46, r - i = -0.44, i - z = -0.45"
    dim: "DECam, AB; mean of NSC DR2 and Legacy Surveys DR10, r = 21.15"
  - label: brightness
    value: "M_r = 15.3"
    dim: "at the partner's distance; nearest known twins have 4,600 to 4,950 K and 0.95 to 1.08 Msun"
  - label: partner
    value: "about 6,300 K, 0.9 Msun, cooling for about 5 Gyr"
    dim: "photometric fit, hydrogen atmosphere; no spectrum"
  - label: chance alignment
    value: "below 0.1 expected"
    dim: "white dwarf matches this close, over the whole 83,745-star search"

viewer_data:
  export_pill: "Colour and absolute brightness against known infrared-faint white dwarfs"
  plot:
    mode: scatter
    x_label: "r - i (magnitudes)"
    y_label: "Absolute r magnitude (fainter downward)"
    invert_y: true
    legend_pos: bottom-right
    series:
      - label: "Hydrogen cooling model, 0.95 Msun (line, not data)"
        style: line
        color: "#64748b"
        points:
          - [0.342, 16.082]
          - [0.301, 15.862]
          - [0.258, 15.636]
          - [0.217, 15.416]
          - [0.180, 15.211]
          - [0.120, 14.859]
          - [0.070, 14.564]
          - [0.029, 14.308]
          - [-0.006, 14.077]
          - [-0.036, 13.864]
          - [-0.063, 13.665]
          - [-0.089, 13.479]
          - [-0.112, 13.304]
          - [-0.135, 13.139]
      - label: "Known infrared-faint white dwarfs (Bergeron et al. 2022)"
        style: points
        color: "#1d4ed8"
        points:
          - [0.183, 14.791]
          - [-0.526, 16.343]
          - [0.171, 14.916]
          - [0.147, 14.986]
          - [-0.002, 14.990]
          - [0.251, 15.067]
          - [0.183, 14.572]
          - [0.162, 14.854]
          - [-0.236, 15.260]
          - [0.042, 14.243]
          - [0.096, 14.960]
          - [0.314, 15.297]
          - [-0.142, 15.145]
          - [-0.206, 15.079]
          - [0.147, 14.757]
          - [-0.021, 15.118]
          - [-0.402, 15.337]
          - [-0.121, 15.442]
          - [-0.538, 15.446]
          - [-0.627, 15.584]
          - [0.162, 14.887]
          - [0.202, 14.625]
          - [0.026, 15.100]
          - [0.149, 14.765]
          - [0.273, 15.700]
          - [0.220, 14.737]
          - [-0.486, 16.488]
          - [-0.311, 15.318]
          - [-0.099, 15.180]
          - [0.131, 14.970]
          - [0.043, 14.935]
          - [-0.494, 15.627]
          - [-0.332, 15.115]
          - [-0.060, 15.186]
          - [-0.555, 16.728]
          - [-0.644, 16.130]
          - [0.043, 14.843]
          - [0.240, 14.016]
          - [0.216, 14.820]
          - [0.372, 15.751]
          - [0.372, 15.751]
          - [-0.429, 16.921]
          - [0.039, 14.990]
          - [0.174, 14.536]
          - [-0.347, 15.366]
          - [-0.437, 15.529]
          - [-0.562, 16.301]
          - [0.194, 14.734]
          - [0.210, 14.725]
          - [0.197, 14.178]
          - [-0.008, 14.831]
          - [0.015, 15.052]
          - [-0.225, 15.146]
          - [0.146, 14.814]
          - [-0.126, 15.244]
          - [-0.325, 15.612]
          - [-0.425, 16.124]
          - [0.231, 15.628]
          - [1.748, 16.205]
          - [0.035, 14.917]
          - [0.176, 14.782]
          - [0.151, 14.988]
          - [0.262, 6.617]
          - [-0.292, 15.452]
          - [0.119, 16.083]
          - [0.150, 15.173]
          - [0.136, 14.597]
          - [0.210, 15.029]
          - [0.202, 14.871]
          - [0.249, 15.428]
          - [-0.488, 15.777]
          - [0.212, 14.774]
          - [0.076, 14.643]
          - [-0.346, 15.352]
          - [0.192, 14.968]
          - [0.163, 15.056]
          - [0.092, 14.625]
          - [0.026, 14.765]
          - [0.343, 15.004]
          - [0.211, 14.880]
          - [0.192, 14.593]
          - [-0.161, 15.010]
          - [-0.325, 15.350]
          - [0.152, 14.952]
      - label: "Partner WDJ053816.57-215234.35"
        style: points
        color: "#047857"
        points:
          - [0.074, 14.75, 0.15]
      - label: "J053817.23-215237.5"
        style: points
        color: "#dc2626"
        points:
          - [-0.444, 15.33, 0.15]

reproduce:
  command: "python3 findings/code/ultracool-white-dwarf-pair-j0538-2152/motion_and_colours.py"
  files:
    - path: findings/code/ultracool-white-dwarf-pair-j0538-2152/motion_and_colours.py
      label: "Motion fit and comparison with known infrared-faint white dwarfs"
    - path: findings/code/ultracool-white-dwarf-pair-j0538-2152/positions.csv
      label: "Position on each DECam image, measured against Gaia DR3 stars"
    - path: findings/code/ultracool-white-dwarf-pair-j0538-2152/known_infrared_faint.csv
      label: "Pan-STARRS colours, Gaia parallaxes and published parameters of the comparison stars"
  repo: null
  data_inputs: "Astro Data Lab nsc_dr2.object around Gaia DR3 stars; DECam images from the NOIRLab Astro Data Archive; VizieR J/ApJ/934/36; Pan-STARRS1 DR2 from MAST"

credit:
  observed_by: "The teams that took the public Dark Energy Camera (DECam) images at the CTIO Blanco 4 m telescope, through the NOIRLab Source Catalog DR2, the DESI Legacy Imaging Surveys DR10 and the NOIRLab Astro Data Archive; ESA Gaia (DPAC)"
  measured_by: "NOIRLab Source Catalog DR2 (Nidever et al. 2021); Legacy Surveys DR10 (Dey et al. 2019); Gaia DR3 and DR4; comparison stars from Bergeron et al. 2022 (ApJ 934, 36) with Pan-STARRS1 photometry; positions in the DECam images measured by Wentao Li, with Claude Opus 5.6 (Anthropic)"
  found_by: "Wentao Li (@VictorLiwentao), with Claude Opus 5.6 (Anthropic) running the search"

data:
  survey: "NOIRLab Source Catalog (DECam), Legacy Surveys, Gaia"
  release: "NSC DR2; Legacy Surveys DR10; Gaia DR3 and DR4"
  usage_rules: "All public data. This research uses services or data provided by the Astro Data Lab, part of the Community Science and Data Center (CSDC) Program of NSF NOIRLab, operated by AURA under a cooperative agreement with the National Science Foundation. This project used data obtained with the Dark Energy Camera (DECam), constructed by the Dark Energy Survey (DES) collaboration. This work has made use of data from the European Space Agency (ESA) mission Gaia (https://www.cosmos.esa.int/gaia), processed by the Gaia Data Processing and Analysis Consortium (DPAC, https://www.cosmos.esa.int/web/gaia/dpac/consortium)."

known_check:
  date: "2026-12-24"
  sources:
    - "VizieR (Harvard mirror), all tables at both positions: the companion appears only in large survey catalogues; the partner is in Gentile Fusillo et al. 2021 as a white dwarf candidate, with no companion noted"
    - "Gaia DR4: no source at the companion's position, and the pair is not in the DR4 list of multiple stars"
    - "Bergeron et al. 2022: 105 infrared-faint white dwarfs, not among them"
    - "OpenAlex full-text search for the names of both stars: no match"
    - "Skydex: no entry for either star; the 41 Euclid candidates (euclid-dr1-faint-infrared-faint-white-dwarf-candidates) are other objects"
    - "SIMBAD by name (South African mirror): the partner is a lone white dwarf candidate with no linked objects"
    - "Not checked: SIMBAD by position, which did not answer, and the ADS full-text search"
  result: "Neither the infrared-faint object nor the pair is listed in these sources. Not found means not found in these sources on this date."

reported_to: "not yet"
---

## Plain-language summary
We found a burnt-out star so cold that hydrogen molecules seem to form in its atmosphere and swallow its infrared light, which leaves it oddly blue-green. It crosses the sky side by side with a second, warmer white dwarf, and only about a hundred white dwarfs of this cold kind have been studied in detail.

## Introduction
Infrared-faint white dwarfs are hard to model, so their temperatures, masses and ages are uncertain. A partner fixes the distance and gives a second clock for the same system. About 11 of the 105 studied by Bergeron et al. (2022) have a wide partner in Gaia DR4, and only about four of those partners are white dwarfs.

## Methods
We searched the NOIRLab Source Catalog DR2 for faint stars that share the motion of 83,745 Gaia stars moving 120 to 196 mas/yr, most of them beyond 100 pc. The search gave 37 white dwarf matches within 10,000 au, against 11 in a control ring with three times the area. We then measured this one again in 15 DECam images from 2014 to 2018, and compared its colours with 86 known infrared-faint white dwarfs and with the Montreal cooling models.

## Results
The companion moves with its partner to within 8 mas/yr on each axis, and a source standing still is ruled out (chi-square 354 for two axes between two dates). It is a point source with r = 21.15, r − i = −0.44 and i − z = −0.45. Ordinary hydrogen and helium models fail badly (chi-square 100 and 85 for four bands). Its colours and brightness sit among the known infrared-faint white dwarfs; the three with the nearest colours have published temperatures of 4,600 to 4,950 K, masses of 0.95 to 1.08 Msun and cooling ages of 6 to 7 Gyr. The partner has cooled for about 5 Gyr by our fit, which fits a pair in which the heavier star died first.

## Discussion
The temperature, mass and age of the companion are borrowed from its nearest twins, not measured, and Pan-STARRS and DECam colours differ by a few hundredths of a magnitude. It is too faint for Gaia, so its distance rests on the shared motion. The partner is also a candidate without a spectrum. An optical and near-infrared spectrum on an 8 m telescope would settle the matter: an infrared-faint white dwarf should be much fainter at 2 microns than an ordinary one of the same brightness in red light.
