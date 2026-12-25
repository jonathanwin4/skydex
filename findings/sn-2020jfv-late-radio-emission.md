---
id: sn-2020jfv-late-radio-emission
name: "SN 2020jfv, candidate late radio counterpart in VLASS and ASKAP"
short_description: "VLASS and ASKAP independently detected radio emission at SN 2020jfv, which is ramming into gas its star once shed."
claim: >-
  At SN 2020jfv (70 Mpc), a stripped supernova that turned into a type IIn, VLASS measured 0.00 ± 0.09 mJy at 3 GHz in 2017 and
  2020 and 0.60 ± 0.11 mJy in 2023 and 2025, and ASKAP independently detects 0.60 ± 0.08 mJy at 1.37 GHz in August 2025
  (0.4 to 0.5 mJy of it at the supernova if the galaxy also emits) and 0.55 ± 0.09 mJy
  at 0.9 GHz from May 2024. Both positions agree with the supernova and exclude the galaxy's nucleus as the main
  source: a candidate late radio counterpart of the collision with surrounding gas.
claim_type: new discovery
kind: radio-supernova-candidate
status: candidate
uat:
  - Radio transient sources
  - Type II supernovae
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
    - src: findings/assets/sn-2020jfv-late-radio-emission/vlass-before.webp
      label: "VLASS 3 GHz · 2017 and 2020"
    - src: findings/assets/sn-2020jfv-late-radio-emission/vlass-after.webp
      label: "VLASS 3 GHz · 2023 and 2025"
  fov_arcsec: 24
  survey: legacy
  scale_label: '5" (about 1.7 kpc)'
  figure: findings/assets/sn-2020jfv-late-radio-emission/figure.webp
  figure_caption: "Radio, infrared and optical light curves of SN 2020jfv, and VLASS and ASKAP images around it."
coords:
  ra_deg: 346.648930
  dec_deg: 0.612140
  epoch_mjd: null
identifiers:
  - "SN 2020jfv"
  - "AT 2020jfv"
  - "ATLAS20lsf"
  - "ZTF20abgbuly"
  - "Gaia20chn"
  - "WISEA J230635.97+003641.9"
  - "AGC 334356"
summary_rows:
  - label: VLASS, 3 GHz
    value: "0.00 ± 0.09 → 0.60 ± 0.11 mJy"
    dim: "2017 and 2020 against 2023 and 2025; change 4.1 times its error"
  - label: ASKAP, 1.37 GHz
    value: "0.60 ± 0.08 mJy"
    dim: "18 August 2025, 7.6 times the noise"
  - label: ASKAP, 0.9 GHz
    value: "0.15 ± 0.14 → 0.55 ± 0.09 mJy"
    dim: "6 images to January 2024 against 15 from May 2024"
  - label: Distance from the supernova
    value: "0.1″ ± 0.3″ (VLASS), 1.0″ ± 0.6″ (ASKAP)"
    dim: "The nucleus is 4.1″ from the supernova"
  - label: Radio luminosity, 3 GHz
    value: "(4.2 ± 0.9) × 10²⁷ erg/s/Hz"
    dim: "October 2025, day 1,999, at 69.7 Mpc"
viewer_data:
  plot:
    mode: timeseries
    title: "Radio flux density at SN 2020jfv"
    x_label: "Days since the adopted explosion date (2020-04-30)"
    y_label: "Flux density (mJy)"
    y_ref: 0
    series:
      - label: "VLASS 3 GHz"
        color: "#257de0"
        style: points
        points: [[-898, -0.00, 0.10], [123, -0.00, 0.18], [1090, 0.44, 0.17], [1999, 0.73, 0.16]]
      - label: "ASKAP 1.37 GHz"
        color: "#00b894"
        style: points
        points: [[254, 0.33, 0.27], [256, 0.29, 0.26], [1690, 1.17, 0.31], [1746, 0.88, 0.27], [1937, 0.60, 0.08]]
      - label: "ASKAP 0.9 GHz"
        color: "#f47230"
        style: points
        points: [[720, 0.13, 0.22], [1163, 0.29, 0.25], [1222, -0.16, 0.47], [1279, 0.16, 0.23], [1342, 0.30, 0.34], [1343, -0.01, 0.27], [1480, 0.49, 0.29], [1504, 0.42, 0.10], [1538, 0.92, 0.36], [1595, 0.49, 0.27], [1652, 0.45, 0.25], [1708, 0.37, 0.28], [1787, 0.36, 0.28], [1884, 0.56, 0.25], [1958, 0.95, 0.34], [2013, 0.60, 0.32], [2092, 0.89, 0.39], [2161, 1.70, 0.28], [2218, 0.34, 0.28], [2282, 0.61, 0.27], [2355, 0.36, 0.28]]
reproduce:
  command: "python3 -I -B findings/code/sn-2020jfv-late-radio-emission/verify.py"
  files:
    - path: findings/code/sn-2020jfv-late-radio-emission/verify.py
      label: "Recomputes the numbers of the entry from the tables below (standard library)"
    - path: findings/code/sn-2020jfv-late-radio-emission/measure.py
      label: "Measures the image cutouts and writes the radio tables"
    - path: findings/code/sn-2020jfv-late-radio-emission/inputs.json
      label: "Position, distance, galaxy and published values, with sources"
    - path: findings/code/sn-2020jfv-late-radio-emission/measurements.json
      label: "All derived numbers"
    - path: findings/code/sn-2020jfv-late-radio-emission/vlass_light_curve.csv
      label: "VLASS flux and position in every epoch"
    - path: findings/code/sn-2020jfv-late-radio-emission/vlass_blank_fits.csv
      label: "VLASS fluxes at 1,500 empty positions, which set the noise"
    - path: findings/code/sn-2020jfv-late-radio-emission/vlass_field_sources.csv
      label: "VLASS field sources: flux scale and Gaia positions"
    - path: findings/code/sn-2020jfv-late-radio-emission/askap_light_curve.csv
      label: "ASKAP flux in 28 images, 855 to 1655 MHz"
    - path: findings/code/sn-2020jfv-late-radio-emission/askap_blank_fits.csv
      label: "ASKAP fluxes at 400 empty positions in the same images"
    - path: findings/code/sn-2020jfv-late-radio-emission/askap_neighbours.csv
      label: "ASKAP field sources that check the flux scale"
    - path: findings/code/sn-2020jfv-late-radio-emission/askap_1367_cutout.csv
      label: "ASKAP image values around the supernova, August 2025"
    - path: findings/code/sn-2020jfv-late-radio-emission/askap_1367_two_component_blanks.csv
      label: "Two-source fits at empty positions"
    - path: findings/code/sn-2020jfv-late-radio-emission/askap_joint_fits.csv
      label: "Fits to the 0.9 GHz images together, at the supernova and at empty positions"
    - path: findings/code/sn-2020jfv-late-radio-emission/field_sources.csv
      label: "Field sources near the supernova"
    - path: findings/code/sn-2020jfv-late-radio-emission/askap_images.csv
      label: "ASKAP images used"
    - path: findings/code/sn-2020jfv-late-radio-emission/optical_infrared.csv
      label: "ZTF and NEOWISE light curves"
    - path: findings/code/sn-2020jfv-late-radio-emission/archive.json
      label: "Archive identifiers of every image used"
    - path: findings/code/sn-2020jfv-late-radio-emission/searches.json
      label: "Log of the literature and catalogue searches"
    - path: findings/code/sn-2020jfv-late-radio-emission/manifest.json
      label: "File sizes and checksums"
  data_inputs: >-
    VLASS Quick Look and Single Epoch images of tile T11t35.J230600+003000, epochs 1.1 to 4.1 (CADC); 28 ASKAP Stokes I continuum images
    from RACS, VAST, FLASH and WALLABY (CASDA); VLA 1.4 GHz survey of Stripe 82 (SkyView); NEOWISE (IRSA); ZTF alerts (ALeRCE).
credit:
  observed_by: >-
    NRAO Very Large Array (VLASS); CSIRO ASKAP (RACS, VAST, FLASH, WALLABY). Discovery of the supernova: ATLAS (2020TNSTR1243);
    classification: ZTF (2020TNSCR1948).
  measured_by: "Josh Ludan (@JMRLudan), with AI agents (Claude)"
  found_by: "Josh Ludan (@JMRLudan), with AI agents (Claude)"
data:
  survey: "VLASS; ASKAP RACS, VAST, FLASH and WALLABY"
  release: "VLASS Quick Look epochs 1.1 to 4.1; public ASKAP images from SB21040 (January 2021) to SB89231 (October 2026)"
  usage_rules: >-
    Public data. The National Radio Astronomy Observatory is a facility of the U.S. National Science Foundation operated
    under cooperative agreement by Associated Universities, Inc. ASKAP is part of the Australia Telescope National Facility,
    managed by CSIRO. We acknowledge the Wajarri Yamaji People as the Traditional Owners and native title holders of
    Inyarrimanha Ilgari Bundara, the CSIRO Murchison Radio-astronomy Observatory.
known_check:
  date: "2026-12-22"
  sources: ["Skydex", "NASA ADS", "arXiv", "Zenodo", "GitHub", "NED", "VizieR (NVSS, FIRST, VLA Stripe 82, RACS, VLASS)", "25 published lists of VLASS, RACS and VAST variables", "published radio samples of supernovae", "GMRT, ATCA and ALMA schedules and archives", "VLA programme lists"]
  result: >-
    2026-12-22. ADS, arXiv, Zenodo and Skydex have no radio detection of SN 2020jfv; its papers and notes are optical, infrared and
    ultraviolet. A public table behind the conference abstract 2026AAS...24731502S (Bright Transient Survey against VLASS) lists 0.06, 0.19
    and 0.45 mJy (noise 0.09 to 0.16) for it in epochs 1 to 3, not marked as a detection, and it is not among that team's 17 supernovae. VLA programme
    26B-294 follows type IIb supernovae detected in VLASS; its targets are not public, so SN 2020jfv may be one. The VLA and MeerKAT
    archives could not be searched, and the TNS website was not queried. Full log: findings/code/sn-2020jfv-late-radio-emission/searches.json.
reported_to: "not yet"
---

## Plain-language summary

A star exploded in a small galaxy 70 Mpc away in 2020, and its debris is still ploughing into gas it had shed. Two radio telescopes now see emission there, which can show when the star lost that gas.

## Introduction

SN 2020jfv began as a hydrogen-poor type IIb and turned into a type IIn, the mark of a shock in dense gas ([arXiv:2107.14503](https://arxiv.org/abs/2107.14503), 2024TNSAN.375). It rebrightened in the optical and infrared, was detected in the ultraviolet ([arXiv:2603.29043](https://arxiv.org/abs/2603.29043)), and a 2026 NEOWISE note mentions optical rebrightening in Rubin data (2026TNSAN.241).

## Methods

We fitted the flux at the supernova in four VLASS epochs and 28 ASKAP images, with positions and flux scales tied to field sources. Errors are the scatter of such fits at 1,500 (VLASS) and 400 (ASKAP) empty positions.

## Results

**Both telescopes detect it.**

| Date | Telescope | GHz | At the supernova (mJy) |
|---|---|---|---|
| 2007 to 2009 | VLA | 1.4 | 0.07 ± 0.08 |
| 2017-11-14, 2020-08-31 | VLASS | 3.0 | 0.00 ± 0.09 |
| 2023-04-24 | VLASS | 3.0 | 0.44 ± 0.17 |
| 2025-10-20 | VLASS | 3.0 | 0.73 ± 0.16 |
| 2021-01 (2 images) | ASKAP | 1.37 | 0.31 ± 0.20 |
| 2024-12, 2025-02 | ASKAP | 1.37 | 1.01 ± 0.20 |
| 2025-08-18 | ASKAP | 1.37 | 0.60 ± 0.08 |
| 2022-04 to 2024-01 (6) | ASKAP | 0.9 | 0.15 ± 0.14 |
| 2024-05 to 2026-10 (15) | ASKAP | 0.9 | 0.55 ± 0.09 |

VLASS shows the source appear: the two later epochs together reach 5.2 times the noise, and the rise is 4.1 times its error. One empty position in a million does both, so chance would give 0.01 such cases among 11,357 transients searched (0.04 for any split of the epochs). The rise within ASKAP is 3.6 times its error, but 2 of 400 empty positions show one as strong, so ASKAP alone does not prove it. A sharp VLA image from 2007 to 2009 shows no compact source there ([arXiv:1103.5749](https://arxiv.org/abs/1103.5749)).

**It sits at the supernova.** VLASS puts it 0.1″ ± 0.3″ from the supernova and 4.1″ from the nucleus; ASKAP 1.0″ ± 0.6″ from the supernova and 3.2″ ± 0.6″ from the nucleus at 1.37 GHz, or 0.7″ ± 1.0″ and 4.2″ ± 1.1″ in the later 0.9 GHz images.

At 3 GHz it reaches (4.2 ± 0.9) × 10²⁷ erg/s/Hz, about 13 times the mean peak of type IIn supernovae but within their wide spread ([arXiv:2011.11737](https://arxiv.org/abs/2011.11737)). VLASS first shows it in April 2023, at 2.6 times the noise, after the optical and infrared maximum of 2022. Its previous image is from August 2020: the radio may have risen earlier. In late 2025 its spectrum was flat or rising (index +0.2 ± 0.3, 1.37 to 3 GHz).

![Light curves and images of SN 2020jfv](assets/sn-2020jfv-late-radio-emission/figure.webp)

## Discussion

A shock in dense gas is the simplest reading. ASKAP's beam also takes in the whole galaxy, whose star formation could give up to 0.5 mJy at 1.4 GHz. At 0.9 GHz that would be 0.7 mJy, but ASKAP saw 0.08 ± 0.17 mJy from the galaxy before 2024-02. Fitting galaxy and supernova together leaves 0.4 to 0.5 ± 0.1 mJy at the supernova.

The August 2025 ASKAP image is flagged “uncertain”, but its field sources agree with the other images. VLASS Quick Look fluxes ran about 15% low in the first epoch and are less certain for faint sources ([arXiv:2102.11753](https://arxiv.org/abs/2102.11753)); ours are uncorrected. Without the 1.7 ± 0.3 mJy image of 31 March 2026, the later 0.9 GHz average is 0.49 ± 0.09 mJy. A pre-explosion 1.5 GHz VLA mosaic ([arXiv:1605.09079](https://arxiv.org/abs/1605.09079)) shows nothing, but recovers under half the flux of sources this faint, so it is no limit.

One VLA observation from 1 to 12 GHz would settle it: a point source at the supernova with a low-frequency turnover means a shock behind absorbing gas, and the turnover measures that gas.
