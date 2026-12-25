---
id: sn-2019mof-late-radio-brightening
name: "SN 2019mof, candidate late radio brightening in VLASS and ASKAP"
short_description: "VLASS and ASKAP independently detected a radio source that brightened at SN 2019mof in the years after it exploded."
claim: >-
  At the broad-lined Type Ic supernova SN 2019mof, VLASS measured 0.46 ± 0.16 mJy at 3 GHz a month before discovery,
  3.69 ± 0.14 mJy in February 2022 and 4.57 ± 0.16 mJy in September 2024, and ASKAP independently shows the same source
  rising from 0.81 ± 0.22 to 4.09 ± 0.22 mJy at 1.37 GHz from December 2020 to November 2024.
  It lies 0.12 ± 0.06″ from the supernova and 0.65 ± 0.07″ from the host galaxy's centre of light: a candidate late
  radio brightening of the supernova, with an off-centre active black hole not excluded.
claim_type: candidate detection
kind: radio-brightening-candidate
status: candidate
uat:
  - Radio transient sources
  - Type Ic supernovae
  - Core-collapse supernovae
  - Circumstellar matter
moving: false
known_host: true
discoverer: "Josh Ludan (@JMRLudan), with AI agents (Claude)"
discovered_date: "2026-12-22"
viewer: data-plot
images:
  cutout: null
  cutouts:
    - src: findings/assets/sn-2019mof-late-radio-brightening/epoch-2019.webp
      label: "VLASS 3 GHz · 2019-07-01, a month before discovery"
    - src: findings/assets/sn-2019mof-late-radio-brightening/epoch-2022.webp
      label: "VLASS 3 GHz · 2022-02-15"
    - src: findings/assets/sn-2019mof-late-radio-brightening/epoch-2024.webp
      label: "VLASS 3 GHz · 2024-09-24"
  fov_arcsec: 60
  survey: legacy
  scale_label: '10" (about 5.5 kpc)'
  figure: findings/assets/sn-2019mof-late-radio-brightening/figure.webp
  figure_caption: "Radio light curve, position of the radio source in the host galaxy, and VLASS and ASKAP images before and after the rise."
coords:
  ra_deg: 1.5210787
  dec_deg: -28.0142974
  epoch_mjd: null
identifiers:
  - "SN 2019mof"
  - "AT 2019mof"
  - "ATLAS19rhi"
  - "2dFGRS TGS200Z067"
  - "WISEA J000605.06-280050.2"
  - "AllWISE J000605.06-280050.2"
  - "CatWISE J000605.04-280050.5"
  - "GALEX J000605.0-280050"
summary_rows:
  - label: VLASS, 3 GHz
    value: "0.46 ± 0.16 → 4.57 ± 0.16 mJy"
    dim: "July 2019, a month before discovery, to September 2024; 3.69 ± 0.14 mJy in February 2022"
  - label: ASKAP, 1.37 GHz
    value: "0.81 ± 0.22 → 4.09 ± 0.22 mJy"
    dim: "December 2020 to November 2024, same field; 24 neighbours changed by 2% (median)"
  - label: Distance from the supernova
    value: "0.12 ± 0.06″"
    dim: "Four VLASS images; supernova position measured on DECam images"
  - label: Distance from the galaxy's centre of light
    value: "0.65 ± 0.07″ (0.36 kpc)"
    dim: "ASKAP alone: 0.73 ± 0.15″"
  - label: Radio luminosity, 3 GHz
    value: "7.5 × 10²⁸ erg/s/Hz"
    dim: "September 2024, day 1,881, at 119 Mpc (H₀ = 70, Ωm = 0.3, z = 0.0272)"
viewer_data:
  plot:
    mode: timeseries
    title: "Radio flux density at SN 2019mof"
    x_label: "Days since discovery (2019-08-04)"
    y_label: "Flux density (mJy)"
    y_ref: 0
    series:
      - label: "VLASS 3 GHz"
        color: "#257de0"
        style: points
        points: [[-34.1, -0.081, 0.277], [-26.1, 0.719, 0.192], [926.3, 3.904, 0.199], [930.3, 3.514, 0.184], [1877.7, 4.209, 0.245], [1883.7, 4.851, 0.216]]
      - label: "ASKAP 1.37 to 1.66 GHz"
        color: "#f47230"
        style: points
        points: [[510.9, 0.811, 0.225], [882.8, 2.875, 0.296], [1926.0, 4.085, 0.219]]
      - label: "ASKAP 0.86 to 0.94 GHz"
        color: "#00b894"
        style: points
        points: [[235.6, -0.800, 0.428], [1000.4, 0.802, 0.239], [1610.9, 2.070, 0.180], [2353.8, 2.633, 0.126]]
reproduce:
  command: "python3 -I -B findings/code/sn-2019mof-late-radio-brightening/verify.py"
  files:
    - path: findings/code/sn-2019mof-late-radio-brightening/verify.py
      label: "Recomputes every number of the entry from the tables below (standard library)"
    - path: findings/code/sn-2019mof-late-radio-brightening/radio_photometry.csv
      label: "13 radio images: flux at the supernova, noise, frame shift and source position"
    - path: findings/code/sn-2019mof-late-radio-brightening/blank_fits.csv
      label: "400 fits at blank positions per image, which set the noise"
    - path: findings/code/sn-2019mof-late-radio-brightening/frame_ties.csv
      label: "Field sources with optical counterparts, which set the positions"
    - path: findings/code/sn-2019mof-late-radio-brightening/field_flux_pairs.csv
      label: "Field sources in two images each, which check the flux scale"
    - path: findings/code/sn-2019mof-late-radio-brightening/wise_light_curve.csv
      label: "Infrared light curve of the host galaxy, 2010 to 2020"
    - path: findings/code/sn-2019mof-late-radio-brightening/measurements.json
      label: "Optical positions, host spectrum, infrared, X-ray and older radio data, with sources"
    - path: findings/code/sn-2019mof-late-radio-brightening/archive.json
      label: "Archive identifiers of every image and spectrum used"
    - path: findings/code/sn-2019mof-late-radio-brightening/searches.json
      label: "Log of the literature and catalogue searches"
    - path: findings/code/sn-2019mof-late-radio-brightening/manifest.json
      label: "File sizes and checksums"
  data_inputs: >-
    VLASS Quick Look images of tiles T03t01.J000647-283000 and T04t01.J000644-273000, epochs 1.2, 2.2 and 3.2 (CADC);
    ASKAP RACS and FLASH Stokes I continuum images (CASDA); DECam i images of 2019-08-11 and 2020-10-12 (NOIRLab);
    ePESSTO+ spectrum (ESO archive); Chandra ObsID 21545; Legacy Surveys DR10, Gaia DR3, CatWISE2020, AllWISE, NEOWISE,
    GALEX and 2dFGRS catalogues; NVSS and TGSS images (SkyView).
credit:
  observed_by: >-
    NRAO Very Large Array (VLASS); CSIRO ASKAP (RACS, FLASH). Optical discovery: ATLAS (2019TNSTR1407).
    Classification: ePESSTO+ (2019TNSCR1441, 2019TNSAN..62).
  measured_by: "Josh Ludan (@JMRLudan), with AI agents (Claude)"
  found_by: "Josh Ludan (@JMRLudan), with AI agents (Claude)"
data:
  survey: "VLASS; ASKAP RACS and FLASH"
  release: "VLASS Quick Look epochs 1.2 to 3.2; ASKAP images SB12460 (RACS-low DR1), 20419, 35247, 40061, 56478, 67830 and 81095"
  usage_rules: >-
    Public data. The National Radio Astronomy Observatory is a facility of the U.S. National Science Foundation operated
    under cooperative agreement by Associated Universities, Inc. ASKAP is part of the Australia Telescope National Facility,
    managed by CSIRO. We acknowledge the Wajarri Yamaji People as the Traditional Owners and native title holders of
    Inyarrimanha Ilgari Bundara, the CSIRO Murchison Radio-astronomy Observatory.
known_check:
  date: "2026-12-22"
  sources: ["Skydex", "NASA ADS", "arXiv", "Zenodo", "NED", "VizieR (NVSS, TGSS, RACS, 2dFGRS, GALEX)", "24 published lists of VLASS and RACS variables", "published late-time radio samples of supernovae", "GMRT schedules", "ATCA, ALMA, HST and JWST archives", "GitHub and web search"]
  result: >-
    2026-12-22. We found no published radio flux for SN 2019mof. A GMRT programme on radio-bright Type Ic-BL supernovae
    (project 50_074) observed it in September 2026. The NRAO archive could not be reached, so VLA observations are not
    excluded. ADS full text finds the supernova only in its discovery and classification reports; arXiv and Zenodo have
    nothing. No entry or open submission on Skydex holds the name or a point within 39 arcminutes, and the radio lists we
    checked do not contain it. The RACS catalogues of 2022 list the source without naming the supernova. SIMBAD did not
    answer, and the TNS website was not queried.
    Full log: findings/code/sn-2019mof-late-radio-brightening/searches.json.
reported_to: "not yet"
---

## Plain-language summary

A star exploded in a small galaxy about 390 million light-years away in mid-2019, and by early 2022 a bright radio source had appeared there. The blast may have run into gas the star shed long before, or a jet not aimed at us may be coming into view.

## Introduction

Broad-lined Type Ic supernovae are the kind seen with long gamma-ray bursts. A few, such as SN 2012ap and PTF11qcj, are radio-bright years later ([arXiv:2106.09737](https://arxiv.org/abs/2106.09737), [arXiv:2605.16495](https://arxiv.org/abs/2605.16495)).

## Methods

SN 2019mof stood out in a check of classified supernovae against VLASS. We fitted its flux in six VLASS and seven ASKAP images, with the noise from 400 blank positions in each. Neighbouring sources tie the images to Gaia and test the flux scale: at 1.37 GHz, 24 changed by 2% (median), with 5.5% scatter. The supernova's position comes from DECam images with and without it.

## Results

**Two telescopes see it brighten.** The rise is 18 times the noise in VLASS and 10 times in ASKAP at 1.37 GHz. The 3 GHz emission may have started at any time between July 2019 and February 2022.

| Date | Survey | GHz | Flux (mJy) |
|---|---|---|---|
| 2019-07-01 and 07-09 | VLASS | 3.0 | 0.46 ± 0.16 |
| 2020-03-27 | ASKAP | 0.89 | below 1.3 |
| 2020-12-27 | ASKAP | 1.37 | 0.81 ± 0.22 |
| 2022-01-03 | ASKAP | 1.66 | 2.88 ± 0.30 |
| 2022-02-15 and 02-19 | VLASS | 3.0 | 3.69 ± 0.14 |
| 2022-05-01 | ASKAP | 0.89 | 0.80 ± 0.24 |
| 2024-01-01 | ASKAP | 0.94 | 2.07 ± 0.18 |
| 2024-09-24 and 09-30 | VLASS | 3.0 | 4.57 ± 0.16 |
| 2024-11-11 | ASKAP | 1.37 | 4.09 ± 0.22 |
| 2026-01-13 | ASKAP | 0.86 | 2.63 ± 0.13 |

The two July 2019 visits differ by 2.4σ. Errors are noise only; flux scales add about 8% (VLASS) and 6% (ASKAP). In early 2022 the flux rose with frequency (spectral index +2.0 ± 0.5 from 0.89 to 1.66 GHz, +0.4 ± 0.25 to 3 GHz). By late 2024 it was flat from 1.37 to 3 GHz (+0.14 ± 0.15), as expected when an expanding source becomes transparent. At 3 GHz it is 7.5 times as luminous as SN 2012ap and two thirds as luminous as PTF11qcj.

**It sits at the supernova, not at the galaxy's centre of light.** VLASS puts it 0.12 ± 0.06″ from the supernova, 0.65 ± 0.07″ from that centre (measured within 3″) and 0.42 ± 0.11″ from the galaxy's brightest part. ASKAP alone gives 0.73 ± 0.15″ from the centre.

![Radio light curve, position in the host galaxy, and images before and after the rise](assets/sn-2019mof-late-radio-brightening/figure.webp)

## Discussion

The main alternative is an active black hole. The small blue host shows no clear sign of one: [N II]/Hα is below 0.16, though [S II] is borderline; the WISE colour W1 − W2 is 0.18 ± 0.13, without unusual variability; and Chandra saw no X-rays in 2018 (below 2 × 10⁴⁰ erg/s). Still, radio-selected black holes in dwarf galaxies mostly lack optical signs and often lie off-centre ([arXiv:1909.04670](https://arxiv.org/abs/1909.04670)). The 2019 images allow a steady source of up to 0.9 mJy (star formation should give 0.05 mJy), which cannot produce the rise.

If self-absorption sets the turnover, the source grew at 2 to 5% of the speed of light on average. That suits a shock in dense gas, but other absorption would allow a larger source, so a jet is not excluded.

A GMRT programme on radio-bright Type Ic-BL supernovae ([project 50_074](https://www.gmrt.ncra.tifr.res.in/gtac/sch/c50webfiles/gtac_50_proposals.pdf)) [observed SN 2019mof in September 2026](https://github.com/jyotirmoydas5392/spotlight_pulsar_search_pipeline/blob/master/outfiles/obs_per_scan_data_status.txt); we found no published flux. Those data, or public ATCA data of 2022 (C3482, 2.1 to 9 GHz), may already hold the answer. The decisive test is a VLA spectrum from 1 to 22 GHz: a peak now below 1.4 GHz with a steep fall above it points to a supernova shock, a flat spectrum to an active nucleus.
