---
id: vvv-galactic-centre-star-faded-roman
name: "VIRAC2 13538264018360, a star near the Milky Way's centre, now about 90 times fainter at 2.1 µm but bright at 4.8 µm in 2025"
short_description: "JWST and Roman independently detected the deep fading of a star near the Milky Way's centre, probably hidden by dust."
claim: "JWST and Roman independently detected the deep fading of the star VIRAC2 13538264018360, 1.9 arcminutes from Sgr A*: VISTA had it at Ks 13.0 to 13.5 from 2010 to 2019, JWST found it about 3.8 mag fainter at 2.1 µm in September 2025 and Roman about 4.9 mag fainter in October 2026. JWST saw it bright at 4.8 µm on the same day in 2025, so it had not gone out then, and dust is the likely cause. When the fading began, where the dust comes from and what type of star it is (no spectrum) are open."
claim_type: measurement
kind: fading star near the Galactic Centre
uat:
  - Galactic center
  - Circumstellar dust
  - Red giant stars
  - Stellar mass loss
moving: false
discoverer: "Josh Ludan (@JMRLudan), with AI agents (Claude)"
discovered_date: "2026-12-23"
viewer: data-plot
images:
  cutout: null
  fov_arcsec: 30
  survey: auto
  figure: "findings/assets/vvv-galactic-centre-star-faded-roman/figure.webp"
  figure_caption: "Top: brightness at 2.1 µm. Below: the same patch of sky, aligned on neighbouring stars, north up, east left, each picture scaled to the comparison star. Circles: where the star's own motion puts it. Hubble has no 2.1 µm image, so 1.5 µm is shown. The 4.8 µm picture dates from September 2025, a year before Roman's."
coords:
  ra_deg: 266.45102
  dec_deg: -29.01709
  epoch_mjd: null
identifiers:
  - "VIRAC2 13538264018360"
  - "VIVACE 429920"
summary_rows:
  - label: VISTA
    value: "Ks 13.0 to 13.3 in 2010-2018, 13.5 in March 2019"
    dim: "237 images. Hubble at 1.5 µm: steady to about 0.1 mag, 2011-2014"
  - label: JWST, 2.1 µm
    value: "16.9 ± 0.2 in September 2025"
    dim: "About 30 times fainter than before"
  - label: Roman, 2.1 µm
    value: "17.7 on 30 September, 18.1 on 8 and 19 October 2026"
    dim: "± 0.25. About 90 times fainter than before"
  - label: Roman, 1.6 µm
    value: "fainter than about 22"
    dim: "12 October 2026. VISTA H before: 16.7"
  - label: JWST, 4.8 µm
    value: "about 12.3, still bright"
    dim: "September 2025, same day as 2.1 µm"
viewer_data:
  export_pill: "VIRAC2 13538264018360: about 90 times fainter at 2.1 µm, bright at 4.8 µm in 2025"
  plot:
    mode: timeseries
    title: "Brightness at 2.1 µm"
    x_label: "Year"
    y_label: "Magnitude (VISTA Ks scale)"
    x_min: 2009
    x_max: 2028
    y_min: 12.5
    y_max: 18.8
    invert_y: true
    legend_pos: bottom-left
    series:
      - label: "VISTA (yearly medians)"
        color: "#257de0"
        style: points
        points: [[2010.62, 13.04, 0.03], [2011.68, 13.06, 0.03], [2012.49, 13.09, 0.03], [2013.50, 13.18, 0.03], [2014.52, 13.17, 0.04], [2015.52, 13.19, 0.04], [2016.55, 13.31, 0.04], [2017.49, 13.28, 0.05], [2018.56, 13.17, 0.05], [2019.18, 13.51, 0.05]]
      - label: "JWST"
        color: "#f47230"
        style: points
        points: [[2025.69, 16.9, 0.2]]
      - label: "Roman"
        color: "#00b894"
        style: points
        points: [[2026.75, 17.7, 0.25], [2026.77, 18.1, 0.25], [2026.80, 18.1, 0.25]]
reproduce:
  command: "python3 findings/code/vvv-galactic-centre-star-faded-roman/verify.py"
  files:
    - path: findings/code/vvv-galactic-centre-star-faded-roman/verify.py
      label: "Recomputes the quoted numbers from the tables here (standard library, seconds)"
    - path: findings/code/vvv-galactic-centre-star-faded-roman/vista_points.csv
      label: "VISTA brightness of the star and 14 neighbours"
    - path: findings/code/vvv-galactic-centre-star-faded-roman/space_measurements.csv
      label: "Hubble, JWST and Roman measurements of the star, image by image"
    - path: findings/code/vvv-galactic-centre-star-faded-roman/comparison_stars.csv
      label: "The same measurement for VISTA stars in the same images"
    - path: findings/code/vvv-galactic-centre-star-faded-roman/faint_neighbours.csv
      label: "Neighbours as faint as the star is now, JWST and Roman"
    - path: findings/code/vvv-galactic-centre-star-faded-roman/jwst_colours.csv
      label: "JWST brightness at 2.1 and 4.8 µm, 46 neighbours and the star"
    - path: findings/code/vvv-galactic-centre-star-faded-roman/searches.json
      label: "Log of the catalogue and literature searches"
    - path: findings/code/vvv-galactic-centre-star-faded-roman/README.md
      label: "Data, method, limits and acknowledgements in more detail"
  data_inputs: "VIRAC2 light curves (ESO archive); Hubble programmes 12182, 12663, 13049; JWST programmes 9257 (NIRCam), 2491, 3571, 1266 (MIRI); Roman programme 1054, level 3 images; GALACTICNUCLEUS (J/A+A/653/A133); Hubble Paschen-alpha survey (J/MNRAS/417/114)"
credit:
  observed_by: "ESO VISTA (VVV and VVVX surveys); NASA/ESA Hubble; NASA/ESA/CSA JWST; NASA Nancy Grace Roman Space Telescope"
  measured_by: "Josh Ludan, with AI agents (Claude), from public data"
  found_by: "Star: VVV survey, VIRAC2; listed as variable in VIVACE. Fading: Josh Ludan, with AI agents (Claude)"
data:
  survey: "VVV and VVVX; Hubble; JWST; Roman"
  release: "VIRAC2; Hubble, JWST and Roman public data in MAST, December 2026"
  usage_rules: "Public data. Credit ESO, NASA/ESA Hubble, NASA/ESA/CSA JWST, NASA Roman (commissioning programme CAR-910 Early GBTDS observations, PID 1054) and MAST; full wording in the README"
known_check:
  date: "2026-12-23"
  sources: ["SIMBAD", "VSX", "VizieR", "NASA ADS", "arXiv", "Zenodo", "MAST", "Skydex"]
  result: "Known star, listed as a probable long-period variable in VIVACE (429920, listed period 1066 days, a wave of about 0.06 mag, from VISTA data before the fading). We found no report of the fading. It is not in SIMBAD, VSX, SPICY, or the lists of strongly variable VISTA stars and Galactic Centre variables that we could open; the closest of the 222 stars of arXiv:2401.14471 is 3.8 arcminutes away. Not covered: 2MASS and Spitzer do not separate it from its neighbours; three variable-star tables are not in VizieR; JWST images of August 2026 (programme 5368) are not public until September 2027. A JWST team reports 37 strongly variable stars near the Galactic Centre without naming them (arXiv:2611.24110); this star could be one of them. Full log: findings/code/vvv-galactic-centre-star-faded-roman/searches.json."
reported_to: "not yet"
---

## Plain-language summary

A star close to the centre of the Milky Way shone almost steadily for years and is now about 90 times fainter in near-infrared light. It had not gone out in September 2025: JWST saw it shine brightly at longer wavelengths, so a dust cloud has probably moved in front of it.

## Introduction

Some giant stars near the Galactic Centre fade by several magnitudes when dust hides them; a search of VISTA data lists 21 "dipping giants", 18 of them there (Lucas et al. 2024, MNRAS 528, 1789). The VISTA variable-star catalogue VIVACE (Molnar et al. 2022, MNRAS 509, 2566) lists this star (429920) as a probable long-period variable: about 0.06 mag in 1066 days.

## Methods

We aligned public Hubble, JWST and Roman images on neighbouring stars and measured the star together with its neighbours at the place predicted by its own motion (11.8 milliarcseconds a year). Brightness is relative to VISTA stars in the same images. As a check, Roman puts 17 of 20 stars of its former brightness within 0.35 mag of VISTA and the worst 1.9 mag off, so burnt-out centres do not explain 4.9 mag.

## Results

**JWST and Roman each show the fading in their own data.** The star lies within 0.04 arcseconds of the predicted place in all 15 images that show it. Chance would put an unrelated, equally bright 4.8 µm source there in about 1 of 2,000 cases.

| Date | Telescope | Wavelength | Brightness (mag) |
|---|---|---|---|
| 2010-2018 | VISTA | 2.1 µm | 13.0 to 13.3 |
| March 2019 | VISTA | 2.1 µm | 13.5 |
| September 2025 | JWST | 2.1 µm | 16.9 ± 0.2 |
| September 2025 | JWST | 4.8 µm | 12.3 ± 0.2 |
| 30 September 2026 | Roman | 2.1 µm | 17.7 ± 0.25 |
| 8 and 19 October 2026 | Roman | 2.1 µm | 18.1 ± 0.25 |
| 12 October 2026 | Roman | 1.6 µm | fainter than about 22 (VISTA before: 16.7) |

**The colours point to dust.** Between 2.1 and 4.8 µm the star differs by 4.8 mag; 46 neighbours differ by at most 3.1. Roman does not see it at 1.6 µm, a loss of at least about 5 mag; dust predicts about 9, so this fits but proves nothing alone. Warm dust may add its own glow at 4.8 µm and beyond, so the colours do not give the amount of dust.

**The star is still changing.** At 5.6 µm it became three times brighter between April 2024 and April 2025, while four comparison stars stayed within 0.2 mag. At 2.1 µm it lost a further 1.3 mag from September 2025 to October 2026; 43 equally faint neighbours, red ones included, scatter by 0.2 mag.

## Discussion

**What could it be?** A dust cloud thrown out by the star fits best. An eclipse by a dusty disc would give similar colours but should repeat. A star that really went out should be dark at 4.8 µm too, and the end of a long outburst would not make a star this red.

**Limits.** VISTA's March 2019 dip is barely larger than some neighbours show, so the start of the fading is unknown. We have no image beyond 2.1 µm after September 2025. Filter differences can change the losses by about 0.25 mag. Before the fading its colour implied 3.5 to 4 mag of dust at 2.1 µm (about 2.9 is typical here): it probably lies near the Galactic Centre and already had some dust of its own. There it would match a red giant or a young massive star. The Roman images date from commissioning; their calibration can be non-standard.

We found no spectrum; one from 2 to 5 µm (JWST) would settle the type: carbon monoxide bands mean a giant, hydrogen or helium emission a young massive star.
