---
id: young-white-dwarf-red-dwarf-ngc-3532
name: "Gaia DR4 5338666510964837248 in NGC 3532"
short_description: "Red dwarf paired with a hot dead star as heavy as the Sun, inside a young star cluster"
claim: "Candidate white dwarf plus red dwarf binary in the open cluster NGC 3532 (about 385 Myr old). The Gaia DR4 astrometric orbit (300 d, about 1 au) and a sevenfold ultraviolet excess separately give a companion of about 1 Msun; together 1.03 (+0.10, -0.11) Msun, near 20,600 K, cooling for about 250 Myr. No spectrum yet."
claim_type: new discovery
status: candidate
kind: white-dwarf-red-dwarf-binary-candidate
uat:
  - White dwarf stars
  - M dwarf stars
  - Astrometric binary stars
  - Open star clusters
moving: false
discoverer: "Wentao Li (@VictorLiwentao)"
discovered_date: "2026-12-24"

viewer: data-plot

coords:
  ra_deg: 165.886223
  dec_deg: -59.186377
  epoch_mjd: 57936.4

identifiers:
  - "Gaia DR4 5338666510964837248"
  - "Gaia DR3 5338666510964837248"
  - "VPHASDR2 J110332.7-591111.0"
  - "2MASS J11033270-5911110"

images:
  cutout: "findings/assets/young-white-dwarf-red-dwarf-ngc-3532/story.webp"
  cutout_label: "VPHAS+ i, r, g, u images beside a sibling, then the measured orbit (illustration)"
  crosshair: false
  fov_arcsec: 16
  survey: auto
  blink_surveys: []
  scale_label: null
  figure: null
  figure_caption: null

summary_rows:
  - label: companion mass
    value: "1.03 Msun"
    dim: "+0.10, -0.11; light alone 0.98 ± 0.18, orbit alone 1.22 (+0.57, -0.26)"
  - label: orbit
    value: "300 d, about 0.98 au"
    dim: "89 Gaia DR4 epochs; eccentric at about 3 sigma, best fit 0.6"
  - label: ultraviolet excess
    value: "7.5 times in u"
    dim: "against 68 cluster siblings, whose scatter is 0.16 mag; none exceeds 0.5 mag"
  - label: temperature
    value: "about 20,600 K"
    dim: "+3,400, -2,600; hydrogen atmosphere assumed, from u, g, r, i only"
  - label: cooling age
    value: "254 Myr"
    dim: "+35, -31"
  - label: birth mass
    value: "4.3 to 5.5 Msun"
    dim: "for a cluster age of 350 to 430 Myr"
  - label: red dwarf
    value: "0.39 ± 0.03 Msun"
    dim: "from its 2MASS Ks at 474 pc"

viewer_data:
  export_pill: "Ultraviolet against near-infrared brightness of NGC 3532 red dwarfs"
  plot:
    mode: scatter
    x_label: "i, near infrared (magnitudes)"
    y_label: "u, ultraviolet (magnitudes, brighter upward)"
    invert_y: true
    legend_pos: bottom-left
    series:
      - label: "Red dwarfs of NGC 3532 (VPHAS+)"
        style: points
        color: "#1d4ed8"
        points:
          - [16.55, 21.02]
          - [16.47, 20.99]
          - [16.61, 20.86]
          - [16.92, 21.14]
          - [16.71, 21.20]
          - [16.76, 21.10]
          - [16.89, 21.40]
          - [16.42, 21.08]
          - [16.78, 21.42]
          - [16.94, 21.14]
          - [16.47, 20.55]
          - [16.64, 21.24]
          - [16.59, 21.17]
          - [16.65, 20.88]
          - [16.72, 21.16]
          - [16.87, 21.23]
          - [16.77, 21.16]
          - [16.70, 20.90]
          - [17.02, 20.87]
          - [17.62, 21.12]
          - [16.57, 20.96]
          - [16.55, 21.00]
          - [16.88, 21.21]
          - [16.55, 20.72]
          - [16.48, 20.71]
          - [16.46, 21.09]
          - [16.54, 20.97]
          - [16.46, 21.24]
          - [16.43, 20.79]
          - [16.62, 21.23]
          - [16.53, 21.19]
          - [16.65, 21.05]
          - [16.87, 21.26]
          - [16.63, 21.16]
          - [16.61, 20.96]
          - [16.58, 20.98]
          - [16.66, 20.98]
          - [16.65, 21.44]
          - [16.55, 21.15]
          - [17.29, 21.28]
          - [17.10, 21.23]
          - [17.11, 21.08]
          - [16.48, 20.68]
          - [16.44, 21.02]
          - [17.02, 21.22]
          - [16.43, 21.04]
          - [16.73, 20.97]
          - [16.89, 21.51]
          - [16.69, 21.16]
          - [16.67, 21.18]
          - [16.82, 21.10]
          - [16.99, 21.11]
          - [16.42, 20.71]
          - [17.11, 21.28]
          - [16.50, 20.96]
          - [16.52, 21.02]
          - [16.75, 21.01]
          - [16.43, 20.68]
          - [16.44, 21.23]
          - [16.53, 21.10]
          - [16.88, 21.05]
          - [16.87, 21.13]
          - [16.47, 20.84]
          - [16.58, 20.58]
          - [17.01, 21.10]
          - [16.60, 21.20]
          - [16.77, 21.26]
          - [16.76, 20.83]
      - label: "Gaia DR4 5338666510964837248"
        style: points
        color: "#dc2626"
        points:
          - [17.11, 19.03, 0.10]

reproduce:
  command: "python3 findings/code/young-white-dwarf-red-dwarf-ngc-3532/analyse.py"
  files:
    - path: findings/code/young-white-dwarf-red-dwarf-ngc-3532/analyse.py
      label: "Orbit fit, light split, joint masses and ages"
    - path: findings/code/young-white-dwarf-red-dwarf-ngc-3532/results.json
      label: "Every number quoted here"
    - path: findings/code/young-white-dwarf-red-dwarf-ngc-3532/gaia_positions.csv
      label: "Gaia DR4 epoch positions, one row per transit"
    - path: findings/code/young-white-dwarf-red-dwarf-ngc-3532/cluster_photometry.csv
      label: "VPHAS+ and Gaia photometry of cluster red dwarfs"
    - path: findings/code/young-white-dwarf-red-dwarf-ngc-3532/white_dwarf_models.csv
      label: "Montreal hydrogen-atmosphere cooling models used"
    - path: findings/code/young-white-dwarf-red-dwarf-ngc-3532/mist_lifetimes.json
      label: "Stellar lifetimes from MIST isochrones"
    - path: findings/code/young-white-dwarf-red-dwarf-ngc-3532/known_white_dwarfs_check.csv
      label: "Same method on five lone cluster white dwarfs with spectra"
  repo: null
  data_inputs: "Gaia DR4 epoch astrometry and nss_two_body_orbit; VPHAS+ DR2 (VizieR II/341) and its ESO archive images; 2MASS; CCATS DR4 cluster members (Zenodo 25562149)"

credit:
  observed_by: "ESA Gaia (DPAC); VPHAS+ survey on the VLT Survey Telescope (ESO); 2MASS"
  measured_by: "Gaia DR4 epoch astrometry; VPHAS+ DR2 (Drew et al. 2014, 2016); cluster members from CCATS DR4; orbit and light fits by Wentao Li, with Claude Opus 5.6 (Anthropic)"
  found_by: "Wentao Li (@VictorLiwentao), with Claude Opus 5.6 (Anthropic) running the search"

data:
  survey: "Gaia, VPHAS+, 2MASS"
  release: "Gaia DR4; VPHAS+ DR2"
  usage_rules: "All public data. This work has made use of data from the European Space Agency (ESA) mission Gaia (https://www.cosmos.esa.int/gaia), processed by the Gaia Data Processing and Analysis Consortium (DPAC, https://www.cosmos.esa.int/web/gaia/dpac/consortium). Based on data products from observations made with ESO Telescopes at the La Silla Paranal Observatory as part of the VST Photometric Halpha Survey of the Southern Galactic Plane and Bulge (VPHAS+, www.vphas.eu)."

known_check:
  date: "2026-12-24"
  sources:
    - "Zenodo and OpenAlex full-text searches for the Gaia number: no match; OpenAlex also for the 2MASS and VPHAS+ names: no match"
    - "White dwarf plus main-sequence candidates in clusters (Grondin et al. 2024) and white dwarfs in clusters and their tails (arXiv 2607.11299, 2510.24877): not in their text or printed tables"
    - "VPHAS+ white dwarf search in this cluster (Raddi et al. 2016): not listed"
    - "Gaia DR4 census of NGC 3532 (Zenodo 25571178, 23 December 2026), Gaia DR4 lists of dark companions (Zenodo 25344574, 25541131) and of cool stars with white dwarf light (Zenodo 25250427): not listed"
    - "The GAMS catalogue of Gaia DR4 orbits contains the orbit among its automatic entries, without singling it out"
    - "SIMBAD by Gaia number (South African mirror): no object"
    - "Skydex list of findings: no entry"
    - "Not checked: ADS full text, and the machine-readable tables of the papers above"
  result: "No earlier report of this pair found in these sources on this date."

reported_to: "not yet"
---

## Plain-language summary
A faint red star in the cluster NGC 3532 shines seven times too brightly in ultraviolet light, and it wobbles every 300 days. Both clues point to the same hidden partner: a hot dead star as heavy as the Sun, born with about five times the Sun's mass.

## Introduction
White dwarfs with a known birth date show how much mass stars lose before they die, and clusters supply that date. Pairs like this one also test what happens when a giant star swells past a small neighbour.

## Methods
We matched 1.5 million Milky Way cluster members to the two-body orbits in Gaia DR4 and compared the light of the heavy-companion systems with that of their cluster siblings. For this star we refitted the 89 Gaia epoch positions and split its u, g, r, i light into a red dwarf, taken from its siblings, and a hydrogen white dwarf model. As a check, the same method on five lone white dwarfs of NGC 3532 with published spectra gives masses within 0.09 Msun and temperatures within 3 to 28 percent.

## Results
The star is 2.2 mag brighter in u than siblings of the same i brightness, and no ordinary red dwarf among the 68 measured in u comes within 1.7 mag of it. The light gives a companion of 0.98 ± 0.18 Msun and the orbit gives 1.22 (+0.57, −0.26) Msun; the joint fit gives 1.03 (+0.10, −0.11) Msun and a cooling age of 254 (+35, −31) Myr. With a cluster age of 385 Myr the dead star lived about 130 Myr, which means a birth mass near 4.9 Msun. Lone white dwarfs in the cluster with about 0.95 Msun have similar temperatures and ages.

## Discussion
The orbit is a puzzle. A 5 Msun giant would have reached beyond the present 1 au, yet on a simple energy budget a 0.39 Msun star spiralling in could not have thrown off its envelope (the usual efficiency parameter would have to be about 30 or more), and an eccentric orbit is not expected after such an event. The eccentricity rests on a chi-square gain of 12 for two parameters, and VPHAS+ u is only good to about 0.1 mag, so temperature and age are provisional. A blue spectrum should show broad hydrogen lines, and red spectra through one orbit should show the red dwarf moving by about 20 km/s either way.
