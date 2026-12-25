---
id: sn-2021kos-late-radio-brightening
name: "SN 2021kos, candidate late radio source in VLASS and ASKAP"
short_description: "VLASS and ASKAP independently detected a radio source that appeared at SN 2021kos after the star exploded."
claim: >-
  At the Type Ib supernova SN 2021kos in IC 719 (29 Mpc), VLASS measured 0.14 ± 0.10 mJy at 3 GHz before the explosion
  and 0.78 ± 0.11 mJy in January 2023 and November 2025, and ASKAP independently shows the flux there 1.8 ± 0.1 mJy higher at
  888 MHz between October 2024 and June 2026 than in 2022 to 2024, and rising by 1.7 ± 0.4 mJy at 1367 MHz between January 2021 and October 2024.
  VLASS puts the source 0.4″ from the supernova and 8.0″ from the galaxy's nucleus: a candidate late radio counterpart of the supernova.
claim_type: new discovery
kind: radio-brightening-candidate
status: candidate
uat:
  - Radio transient sources
  - Type Ib supernovae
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
    - src: findings/assets/sn-2021kos-late-radio-brightening/vlass-before.webp
      label: "VLASS 3 GHz · 2018 and 2020, before the explosion"
    - src: findings/assets/sn-2021kos-late-radio-brightening/vlass-after.webp
      label: "VLASS 3 GHz · 2023 and 2025"
  fov_arcsec: 24
  survey: ps1
  scale_label: '5" (about 0.7 kpc)'
  figure: findings/assets/sn-2021kos-late-radio-brightening/figure.webp
  figure_caption: "Radio light curves, and VLASS and ASKAP images around the supernova (circle) and the galaxy's nucleus (cross)."
coords:
  ra_deg: 175.079208
  dec_deg: 9.010472
  epoch_mjd: null
identifiers:
  - "SN 2021kos"
  - "AT 2021kos"
  - "ZTF21aawmdxw"
  - "Gaia21ccl"
  - "IC 719"
summary_rows:
  - label: VLASS, 3 GHz
    value: "0.14 ± 0.10 → 0.78 ± 0.11 mJy"
    dim: "2018 and 2020 against 2023 and 2025; change 4.3 times its error"
  - label: ASKAP, 888 MHz
    value: "+1.79 ± 0.13 mJy"
    dim: "11 images from October 2024 to June 2026 against 11 from March 2022 to August 2024"
  - label: ASKAP, 1367 MHz
    value: "+1.7 ± 0.4 mJy"
    dim: "3 January 2021 to 30 October 2024, same field, flux scales included"
  - label: Distance from the supernova
    value: "0.4″ (VLASS), 1.3″ (ASKAP)"
    dim: "The nucleus is 8.0″ away in VLASS and 6.4″ to 7.8″ in ASKAP"
  - label: Radio luminosity, 3 GHz
    value: "9 × 10²⁶ erg/s/Hz"
    dim: "November 2025, day 1,676, at 29.4 Mpc"
viewer_data:
  plot:
    mode: timeseries
    title: "Radio flux density at SN 2021kos"
    x_label: "Days since the first ZTF detection (2021-04-19)"
    y_label: "Flux density or change (mJy)"
    y_ref: 0
    series:
      - label: "VLASS 3 GHz, flux"
        color: "#257de0"
        style: points
        points: [[-1202, 0.21, 0.14], [-271, 0.05, 0.15], [646, 0.69, 0.15], [1676, 0.88, 0.15]]
      - label: "ASKAP 888 MHz, above the 2022 to 2024 mean"
        color: "#00b894"
        style: points
        points: [[343, 0.11, 0.22], [386, 0.10, 0.23], [785, -0.35, 0.27], [802, -0.35, 0.24], [807, -0.23, 0.24], [863, -0.06, 0.29], [920, 0.47, 0.31], [986, 0.07, 0.27], [1094, 0.12, 0.33], [1151, -0.09, 0.32], [1213, 0.45, 0.32], [1277, 1.61, 0.29], [1341, 2.62, 0.30], [1399, 1.82, 0.32], [1455, 0.74, 0.34], [1512, 1.16, 0.32], [1584, 2.07, 0.29], [1640, 1.67, 0.39], [1697, 2.08, 0.39], [1761, 2.09, 0.29], [1817, 2.16, 0.31], [1874, 1.52, 0.32], [1930, 0.64, 0.31]]
      - label: "ASKAP 1367 MHz, change since January 2021"
        color: "#f47230"
        style: points
        points: [[1290, 1.74, 0.37]]
reproduce:
  command: "python3 -I -B findings/code/sn-2021kos-late-radio-brightening/verify.py"
  files:
    - path: findings/code/sn-2021kos-late-radio-brightening/verify.py
      label: "Recomputes the numbers of the entry from the tables below (standard library)"
    - path: findings/code/sn-2021kos-late-radio-brightening/vlass_epochs.csv
      label: "VLASS flux at the supernova in every epoch"
    - path: findings/code/sn-2021kos-late-radio-brightening/vlass_controls.csv
      label: "500 blank positions per VLASS epoch, which set the noise"
    - path: findings/code/sn-2021kos-late-radio-brightening/vlass_before.csv
      label: "VLASS image values around the supernova, 2018 and 2020"
    - path: findings/code/sn-2021kos-late-radio-brightening/vlass_after.csv
      label: "VLASS image values around the supernova, 2023 and 2025"
    - path: findings/code/sn-2021kos-late-radio-brightening/askap_888_epochs.csv
      label: "26 ASKAP epochs at 842 to 943 MHz with flux scale, flux and change"
    - path: findings/code/sn-2021kos-late-radio-brightening/askap_888_difference.csv
      label: "ASKAP 888 MHz difference image"
    - path: findings/code/sn-2021kos-late-radio-brightening/askap_1367_difference.csv
      label: "ASKAP 1367 MHz difference image"
    - path: findings/code/sn-2021kos-late-radio-brightening/neighbours.csv
      label: "Field sources that check the flux scale"
    - path: findings/code/sn-2021kos-late-radio-brightening/measurements.json
      label: "Positions, distance, host data and published values, with sources"
    - path: findings/code/sn-2021kos-late-radio-brightening/archive.json
      label: "Archive identifiers of every image used"
    - path: findings/code/sn-2021kos-late-radio-brightening/searches.json
      label: "Log of the literature and catalogue searches"
    - path: findings/code/sn-2021kos-late-radio-brightening/manifest.json
      label: "File sizes and checksums"
  data_inputs: >-
    VLASS Quick Look images of tiles T13t18.J114216+093000 and T13t18.J114212+083000, epochs 1.1 to 4.1 (CADC); 29 ASKAP
    Stokes I continuum images from RACS, VAST, FLASH and SMART (CASDA); FIRST and NVSS images (SkyView); NEOWISE (IRSA);
    Pan-STARRS DR2 (MAST).
credit:
  observed_by: >-
    NRAO Very Large Array (VLASS); CSIRO ASKAP (RACS, VAST, FLASH, SMART). Optical discovery and classification: ZTF
    (2021TNSTR1375, 2021TNSCR1379).
  measured_by: "Josh Ludan (@JMRLudan), with AI agents (Claude)"
  found_by: "Josh Ludan (@JMRLudan), with AI agents (Claude)"
data:
  survey: "VLASS; ASKAP RACS, VAST, FLASH and SMART"
  release: "VLASS Quick Look epochs 1.1 to 4.1; public ASKAP images from SB13584 (April 2020) to SB88807 (September 2026)"
  usage_rules: >-
    Public data. The National Radio Astronomy Observatory is a facility of the U.S. National Science Foundation operated
    under cooperative agreement by Associated Universities, Inc. ASKAP is part of the Australia Telescope National Facility,
    managed by CSIRO. We acknowledge the Wajarri Yamaji People as the Traditional Owners and native title holders of
    Inyarrimanha Ilgari Bundara, the CSIRO Murchison Radio-astronomy Observatory.
known_check:
  date: "2026-12-22"
  sources: ["Skydex", "NASA ADS", "arXiv", "Zenodo", "NED", "VizieR (NVSS, FIRST, RACS, VLASS)", "25 published lists of VLASS, RACS and VAST variables", "published radio samples of supernovae", "GitHub", "GMRT schedules", "ATCA, ALMA, HST, JWST and X-ray archives"]
  result: >-
    2026-12-22. ADS full text finds SN 2021kos only in its discovery and classification reports; arXiv and Zenodo have
    nothing on it. Skydex and its open submissions do not mention it, and no published list of radio variables or radio
    supernovae that we hold includes it. GMRT project 50_037, a volume-limited survey of stripped-envelope supernovae, observed
    it on 2026-05-17; we found no published flux. The public files behind 2026AAS...24731502S, a search of VLASS epochs 1 to 3
    for ZTF supernovae, give peak-pixel values of 0.17, 0.17 and 0.52 mJy here (noise 0.12 to 0.14), not marked as a detection; it is not among
    their 17 supernovae. The NRAO archive could not be reached, so VLA observations are not excluded. SIMBAD did not answer,
    and the TNS website was not queried. Full log: findings/code/sn-2021kos-late-radio-brightening/searches.json.
reported_to: "not yet"
---

## Plain-language summary

A star that had already lost its hydrogen exploded in the galaxy IC 719 in April 2021, and within two years a radio source had appeared there. The blast may be running into gas the star shed before it died.

## Introduction

A few Type Ib supernovae, such as SN 2004dk and SN 2012au, are bright in the radio years later, which points to dense shells or a young pulsar ([arXiv:2106.09737](https://arxiv.org/abs/2106.09737)).

## Methods

We fitted the flux at the supernova in four VLASS epochs, with the noise from 500 blank positions in each. The 29 ASKAP images were matched in beam, position and flux scale, and subtracted to remove the steady galaxy. A 6.5 mJy field source changed by 0.09 ± 0.13 mJy over the same period.

## Results

**Two telescopes see the source appear.**

| Date | Telescope | GHz | At the supernova (mJy) |
|---|---|---|---|
| 2018-01-03 | VLASS | 3.0 | 0.21 ± 0.14 |
| 2020-07-22 | VLASS | 3.0 | 0.05 ± 0.15 |
| 2023-01-25 | VLASS | 3.0 | 0.69 ± 0.15 |
| 2025-11-20 | VLASS | 3.0 | 0.88 ± 0.15 |
| 2021-01-03 to 2024-10-30 | ASKAP | 1.37 | rise of 1.7 ± 0.4 |
| October 2024 to June 2026, against 2022 to 2024 | ASKAP | 0.89 | rise of 1.79 ± 0.13 |

The two later VLASS epochs together reach 7.4σ. The change is 4.3σ, matched by 1 in 10,000 blank positions. We measured 11,357 supernovae and tidal disruption events in VLASS, so about one such change is expected by chance; the 7.4σ source in the later epochs together with the ASKAP rise carries the case. In March 2011 the VLA saw nothing in the galaxy above 0.2 mJy per beam at 1.39 GHz ([arXiv:1609.02145](https://arxiv.org/abs/1609.02145)), so a steady source would need a steeply rising spectrum (index +1.8).

**It sits at the supernova.** VLASS puts it 0.4″ away (Quick Look accuracy 0.5″) and 8.0″ from the nucleus. ASKAP alone puts the 888 MHz rise 1.3″ from the supernova and 6.4″ from the nucleus (statistical errors 0.5″ to 0.7″).

At 3 GHz it reaches 9 × 10²⁶ erg/s/Hz, about a third of SN 2004dk and SN 2012au in VLASS. The spectral index in late 2025 was −0.6 to −1.0.

![Radio light curves and images around the supernova and the nucleus](assets/sn-2021kos-late-radio-brightening/figure.webp)

## Discussion

A shock in dense gas is the simplest reading; a jet or a pulsar is not excluded. VLASS saw the source 21 months before the 888 MHz rise, as if absorption cleared later at low frequency. The nucleus is not the 3 GHz source; it was below 0.08 mJy at 5 GHz a decade earlier ([arXiv:1602.05579](https://arxiv.org/abs/1602.05579)). At 888 MHz, a fit with both positions gives 1.43 ± 0.16 mJy at the supernova and 0.44 ± 0.16 at the nucleus.

The 888 MHz level of 2022 to 2024 may already include 0.4 to 1.1 mJy from the supernova, judging by an April 2020 image, though the extended galaxy blurs this. By 1 August 2026 only 0.6 ± 0.3 mJy of the rise was left; the image of 27 September is poor (−1.10 ± 0.37 or 0.05 ± 0.60 mJy, depending on the background). Scintillation could cause this and the extra 0.4 mJy scatter, but is not proven. VLASS Quick Look fluxes run 10 to 15% low, uncorrected.

A GMRT programme on nearby stripped-envelope supernovae (project 50_037) observed it in May 2026; we found no published flux. With a VLA spectrum from 1 to 12 GHz, those data would show whether the source is fading or only scintillating.
