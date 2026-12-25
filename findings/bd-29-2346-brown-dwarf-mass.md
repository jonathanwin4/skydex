---
id: bd-29-2346-brown-dwarf-mass
name: "BD+29 2346 (Gaia DR4 1464103812327049984), mass of its brown dwarf companion from Gaia and APOGEE"
short_description: "Gaia and APOGEE independently detected a brown dwarf's pull on a star in the Coma Berenices cluster: 68 Jupiter masses."
claim: "Gaia's positions trace BD+29 2346 around a seven-year orbit with an unseen companion, a known brown dwarf candidate; APOGEE independently shows the star's velocity falling by 1.67 ± 0.08 km/s from 2016 to 2019, where Gaia's positions alone predict 1.66 ± 0.07. With published SOPHIE and ELODIE velocities they give the companion 68.4 ± 2.5 Jupiter masses, for a host of 0.93 ± 0.03 solar masses in the Coma Berenices cluster, 675 ± 100 million years old."
claim_type: measurement
kind: brown-dwarf-companion
uat:
  - Brown dwarfs
  - Substellar companion stars
  - Astrometric binary stars
  - Open star clusters
moving: false
discoverer: "Josh Ludan (@JMRLudan), with AI agents (Claude)"
discovered_date: "2026-12-22"
viewer: data-plot
images:
  cutout: null
  fov_arcsec: 120
  survey: dss2
  figure: "findings/assets/bd-29-2346-brown-dwarf-mass/figure.webp"
  figure_caption: "Grey: velocities allowed by Gaia's positions alone; APOGEE sets the constant velocity and the direction of motion."
coords:
  ra_deg: 194.403539
  dec_deg: 28.979066
  epoch_mjd: null
identifiers:
  - "Gaia DR4 1464103812327049984"
  - "Gaia DR3 1464103812327049984"
  - "Gaia-BDASOI-00803"
  - "BD+29 2346"
  - "TYC 1995-1867-1"
  - "2MASS J12573686+2858448"
  - "TIC 359121291"
  - "UCAC4 595-049660"
  - "AllWISE J125736.85+285844.7"
  - "SAO 82581"
  - "PPM 102274"
  - "AG+29 1305"
  - "GSC 01995-01867"
  - "CB0086"
summary_rows:
  - label: Companion mass
    value: "68.4 ± 2.5 Jupiter masses"
    dim: "95% range 63.8 to 74.0. Models put the hydrogen-burning limit between 70 and 79"
  - label: APOGEE
    value: "velocity down 1.67 ± 0.08 km/s"
    dim: "16 visits, 2016 to 2019. Gaia's positions alone predict 1.66 ± 0.07"
  - label: Orbit
    value: "2,606 ± 14 d, e = 0.840 ± 0.015"
    dim: "Gaia, APOGEE, SOPHIE and ELODIE together. Inclination 114.4 ± 0.8°"
  - label: Host star
    value: "0.93 ± 0.03 solar masses"
    dim: "G = 10.1, 88 pc, member of Coma Berenices"
  - label: Next periastron
    value: "2030 May 12 ± 29 d"
    dim: "The star's velocity should climb by 3.3 ± 0.2 km/s"
viewer_data:
  export_pill: "BD+29 2346: a 68-Jupiter-mass brown dwarf, from Gaia and APOGEE"
  plot:
    mode: timeseries
    title: "Velocity of BD+29 2346 and the orbit from Gaia's positions"
    x_label: "Year"
    y_label: "Velocity of the star (km/s, APOGEE scale)"
    x_min: 2001.5
    x_max: 2020.3
    y_min: -2.2
    y_max: 3.0
    legend_pos: top-right
    series:
      - label: "APOGEE, 16 visits"
        color: "#257de0"
        style: points
        points: [[2016.322, 1.173, 0.062], [2016.328, 0.997, 0.060], [2016.330, 1.068, 0.077], [2016.396, 0.842, 0.062], [2016.399, 0.854, 0.060], [2017.996, -0.292, 0.059], [2017.999, -0.288, 0.064], [2018.119, -0.467, 0.061], [2018.217, -0.357, 0.063], [2018.220, -0.346, 0.063], [2018.337, -0.536, 0.061], [2018.340, -0.489, 0.063], [2018.340, -0.443, 0.062], [2018.343, -0.509, 0.062], [2018.351, -0.503, 0.061], [2019.173, -0.682, 0.061]]
      - label: "SOPHIE, two seasons"
        color: "#f47230"
        style: points
        points: [[2011.178, -0.462, 0.036], [2012.238, -0.677, 0.036]]
      - label: "ELODIE, one spectrum"
        color: "#00b894"
        style: points
        points: [[2002.394, 0.412, 0.081]]
      - label: "Orbit from all data"
        color: "#191919"
        style: line
        points: [[2001.700, -1.234], [2001.727, -1.035], [2001.755, -0.691], [2001.774, -0.342], [2001.790, 0.035], [2001.807, 0.499], [2001.823, 0.937], [2001.840, 1.323], [2001.856, 1.564], [2001.873, 1.692], [2001.892, 1.722], [2001.919, 1.655], [2001.946, 1.539], [2001.988, 1.347], [2002.042, 1.130], [2002.097, 0.951], [2002.179, 0.745], [2002.316, 0.499], [2002.508, 0.268], [2002.782, 0.050], [2003.192, -0.167], [2003.740, -0.364], [2004.561, -0.576], [2004.850, -0.639], [2005.382, -0.747], [2006.219, -0.909], [2007.041, -1.077], [2007.588, -1.207], [2007.999, -1.325], [2008.273, -1.418], [2008.464, -1.487], [2008.601, -1.525], [2008.683, -1.523], [2008.738, -1.492], [2008.793, -1.398], [2008.834, -1.234], [2008.861, -1.035], [2008.889, -0.691], [2008.908, -0.342], [2008.924, 0.035], [2008.941, 0.498], [2008.957, 0.936], [2008.974, 1.323], [2008.990, 1.564], [2009.007, 1.692], [2009.026, 1.722], [2009.053, 1.655], [2009.080, 1.539], [2009.122, 1.347], [2009.176, 1.130], [2009.231, 0.951], [2009.313, 0.745], [2009.450, 0.499], [2009.642, 0.268], [2009.916, 0.050], [2010.326, -0.167], [2010.874, -0.364], [2011.695, -0.576], [2011.985, -0.639], [2012.516, -0.747], [2013.353, -0.909], [2014.175, -1.077], [2014.722, -1.207], [2015.133, -1.325], [2015.407, -1.418], [2015.598, -1.487], [2015.735, -1.525], [2015.818, -1.523], [2015.872, -1.492], [2015.927, -1.398], [2015.968, -1.234], [2015.995, -1.035], [2016.023, -0.692], [2016.042, -0.343], [2016.058, 0.035], [2016.075, 0.498], [2016.091, 0.936], [2016.108, 1.322], [2016.124, 1.563], [2016.141, 1.692], [2016.160, 1.722], [2016.187, 1.655], [2016.214, 1.539], [2016.256, 1.347], [2016.310, 1.130], [2016.365, 0.952], [2016.447, 0.745], [2016.584, 0.499], [2016.776, 0.268], [2017.050, 0.050], [2017.460, -0.167], [2018.008, -0.364], [2018.829, -0.576], [2019.650, -0.747], [2020.100, -0.834]]
      - label: "Gaia's positions alone, 95% range, top"
        color: "#9c9c9c"
        style: line
        points: [[2014.700, -1.166], [2014.722, -1.171], [2015.133, -1.257], [2015.407, -1.317], [2015.598, -1.349], [2015.735, -1.343], [2015.818, -1.299], [2015.872, -1.226], [2015.927, -1.068], [2015.968, -0.837], [2015.995, -0.587], [2016.023, -0.217], [2016.042, 0.129], [2016.058, 0.471], [2016.075, 0.869], [2016.091, 1.234], [2016.108, 1.626], [2016.124, 1.892], [2016.141, 2.061], [2016.160, 2.060], [2016.187, 1.936], [2016.214, 1.765], [2016.256, 1.509], [2016.310, 1.249], [2016.365, 1.044], [2016.447, 0.816], [2016.584, 0.549], [2016.776, 0.302], [2017.050, 0.068], [2017.460, -0.161], [2018.008, -0.350], [2018.829, -0.535], [2019.650, -0.674], [2020.100, -0.741]]
      - label: "Gaia's positions alone, 95% range, bottom"
        color: "#9c9c9c"
        style: line
        points: [[2014.700, -1.349], [2014.722, -1.355], [2015.133, -1.492], [2015.407, -1.611], [2015.598, -1.711], [2015.735, -1.788], [2015.818, -1.827], [2015.872, -1.835], [2015.927, -1.806], [2015.968, -1.721], [2015.995, -1.599], [2016.023, -1.347], [2016.042, -1.058], [2016.058, -0.705], [2016.075, -0.220], [2016.091, 0.325], [2016.108, 0.881], [2016.124, 1.250], [2016.141, 1.456], [2016.160, 1.528], [2016.187, 1.508], [2016.214, 1.427], [2016.256, 1.266], [2016.310, 1.068], [2016.365, 0.896], [2016.447, 0.690], [2016.584, 0.447], [2016.776, 0.223], [2017.050, 0.014], [2017.460, -0.194], [2018.008, -0.400], [2018.829, -0.635], [2019.650, -0.829], [2020.100, -0.931]]
reproduce:
  command: "python3 findings/code/bd-29-2346-brown-dwarf-mass/verify.py"
  files:
    - path: findings/code/bd-29-2346-brown-dwarf-mass/verify.py
      label: "Recomputes every quoted number from the tables here (standard library, seconds)"
    - path: findings/code/bd-29-2346-brown-dwarf-mass/fit_orbit.py
      label: "The orbit fits (needs numpy, about five minutes)"
    - path: findings/code/bd-29-2346-brown-dwarf-mass/chance_match.py
      label: "How often an unrelated companion would match (needs numpy)"
    - path: findings/code/bd-29-2346-brown-dwarf-mass/apogee_visits.csv
      label: "APOGEE visits, times and velocities"
    - path: findings/code/bd-29-2346-brown-dwarf-mass/sophie_elodie_velocities.csv
      label: "Published SOPHIE and ELODIE velocities, with their source rows"
    - path: findings/code/bd-29-2346-brown-dwarf-mass/gaia_transits.csv
      label: "Gaia DR4 positions along the scan, one per transit"
    - path: findings/code/bd-29-2346-brown-dwarf-mass/gaia_transits_wide.csv
      label: "The same with every observation Gaia's main solution used"
    - path: findings/code/bd-29-2346-brown-dwarf-mass/gaia_dr4_orbit.json
      label: "Gaia's published orbit with its correlations, and masses"
    - path: findings/code/bd-29-2346-brown-dwarf-mass/gaia_rvs_velocities.csv
      label: "Gaia's own velocities, not used in the fits"
    - path: findings/code/bd-29-2346-brown-dwarf-mass/draws_joint.csv
      label: "Orbit samples, all data"
    - path: findings/code/bd-29-2346-brown-dwarf-mass/draws_joint_dark.csv
      label: "Orbit samples, companion assumed to give no light"
    - path: findings/code/bd-29-2346-brown-dwarf-mass/draws_joint_wide.csv
      label: "Orbit samples, all data, wider choice of Gaia's observations"
    - path: findings/code/bd-29-2346-brown-dwarf-mass/draws_no_elodie.csv
      label: "Orbit samples, without the ELODIE spectrum"
    - path: findings/code/bd-29-2346-brown-dwarf-mass/draws_gaia_apogee.csv
      label: "Orbit samples, Gaia and APOGEE only"
    - path: findings/code/bd-29-2346-brown-dwarf-mass/draws_gaia_only.csv
      label: "Orbit samples, Gaia's positions alone"
    - path: findings/code/bd-29-2346-brown-dwarf-mass/chance_match.json
      label: "Result of the chance test"
    - path: findings/code/bd-29-2346-brown-dwarf-mass/results.json
      label: "Quoted numbers"
    - path: findings/code/bd-29-2346-brown-dwarf-mass/searches.json
      label: "Log of the catalogue and literature searches"
    - path: findings/code/bd-29-2346-brown-dwarf-mass/README.md
      label: "Data, method and limits in more detail"
  data_inputs: "Gaia DR4 epoch astrometry (EpochAstrometryGoldenSample), nss_two_body_orbit and nss_masses; SDSS DR20 mwm_apogee_allvisit; VizieR J/A+A/616/A7, table rvstdmes"
credit:
  observed_by: "ESA Gaia; SDSS APOGEE; SOPHIE and ELODIE (Observatoire de Haute-Provence)"
  measured_by: "Josh Ludan, with AI agents (Claude), from public data"
  found_by: "Candidate: Quinn (2016 PhD thesis) and Gaia DR4 (Gaia-BDASOI-00803). Joint fit: Josh Ludan, with AI agents (Claude)"
data:
  survey: "Gaia; SDSS APOGEE; SOPHIE; ELODIE"
  release: "Gaia DR4; SDSS DR20 (APOGEE visits reduced for DR17); Soubiran et al. 2018 (VizieR J/A+A/616/A7)"
  usage_rules: "Public data; credit ESA/Gaia/DPAC, SDSS and Soubiran et al. 2018"
known_check:
  date: "2026-12-22"
  sources: ["NASA ADS", "arXiv", "theses", "VizieR", "SIMBAD", "Gaia DR3", "Gaia DR4", "APOGEE binary catalogues", "OpenOrbit", "Zenodo", "GitHub", "telescope archives", "Skydex"]
  result: "Known candidate: a 2016 PhD thesis gives a velocity orbit (object CB0086, minimum mass 61.2 Jupiter masses) and Gaia DR4 lists Gaia-BDASOI-00803. J/A+A/694/A175 instead infers a star of 0.26 ± 0.12 solar masses, without an orbit. No joint fit of Gaia's positions and ground-based velocities was found. A public census (doi:10.5281/zenodo.24885218) fitted the amplitude of archival velocities on Gaia's fixed orbit (1.64 ± 0.13 km/s, 63 Jupiter masses in its first table); after a stricter test its corrected table gives no mass. Both tables call the star \"inconclusive\". Keck took one L' image of the star on 2025 March 19 (NIRC2, programme C353, public since September 2026); no paper on it was found. Apart from APOGEE's spectra and two TESS light curves, the archives of Keck, ESO, Gemini, CADC (CFHT and others), TNG with HARPS-N, NEID and IRTF, each searched with a control star, hold no other observation aimed at it. Not opened: Zenodo record 25451894 (14 unnamed Gaia DR4 systems, closed until 2027-07-01), which may hold this star; closed record 24319325; SIMBAD's pages (names and paper list came through other services); the APOGEE binary table of MNRAS 476, 528; DACE; the current SB9; the SOPHIE, ELODIE and Calar Alto archives. Full log: findings/code/bd-29-2346-brown-dwarf-mass/searches.json."
reported_to: "not yet"
---

## Plain-language summary

A Sun-like star in the Coma Berenices cluster swings around an unseen companion every seven years. At about 68 times Jupiter's mass, the companion is very probably a brown dwarf, too light to keep burning hydrogen; its age is known from the cluster.

## Introduction

Tests of brown dwarf cooling need a mass, an age and a brightness. BD+29 2346 belongs to Coma Berenices, 675 ± 100 million years old (Agüeros et al. 2025, ApJ 993, 144). The companion, without a published brightness, is a known candidate:

- Quinn (2016, PhD thesis) published a velocity orbit, minimum mass 61.2 ± 0.9 Jupiter masses for a host of 1.00 solar masses, and thought a star more likely.
- Gaia DR4 lists Gaia-BDASOI-00803: 58.3 Jupiter masses (46.2 to 70.7) with Gaia's own spectra, 66.5 as a dark companion.
- A public census fitted archival velocities, APOGEE's included, on Gaia's fixed orbit: amplitude 1.64 ± 0.13 km/s, against Gaia's 1.72 ± 0.15. Its first table gives 63 Jupiter masses, its corrected table none; both call the star "inconclusive" (github.com/CraigVG/gaia-dr4-bd-archival-rv).
- Keck imaged the star on 2025 March 19 in a search for brown dwarfs and exoplanets in young moving groups (programme C353); we found no published result.

As far as our searches show, this is the first joint fit of Gaia's positions and ground-based velocities for this star.

## Methods

We fitted one orbit to Gaia's positions (60 transits), 16 APOGEE visits, and published SOPHIE and ELODIE velocities (Soubiran et al. 2018, A&A 616, A7). As a check, Gaia's positions alone predict the APOGEE velocities, up to a constant and the direction of motion.

## Results

**APOGEE shows the motion Gaia predicts.** From 2016 to 2019 the star's velocity fell by 1.67 ± 0.08 km/s; Gaia's positions predict 1.66 ± 0.07. Chi-square is 9.0 for 15 degrees of freedom, against 1,191 for a constant velocity, including the 0.072 km/s scatter of quiet stars on the same plates. APOGEE does not fix the period alone.

**The companion has 68.4 ± 2.5 Jupiter masses.** Gaia's positions alone give 67.5 ± 2.7; the velocities confirm the orbit, fix its period and show no companion light. Models put the hydrogen-burning limit between 70 and 79 Jupiter masses at solar metallicity.

| Quantity | Value |
|---|---|
| Host mass, from stellar models at the cluster's age and metallicity | 0.93 ± 0.03 solar masses |
| Period | 2,606 ± 14 d |
| Eccentricity | 0.840 ± 0.015 |
| Inclination | 114.4 ± 0.8° |
| Velocity amplitude of the star | 1.63 ± 0.10 km/s |
| APOGEE's velocity fall without the correction for plate offsets | 1.57 km/s |
| Companion's light in Gaia's G band | below 0.3% of the star's (95%) |
| Mass from Gaia and APOGEE only | 67.7 ± 2.7 Jupiter masses |
| Mass with a wider choice of Gaia's observations | 65.2 ± 1.7 Jupiter masses |
| Probability of a mass below 78.5, the limit of Chabrier et al. 2023 (A&A 671, A119) | 99.96% |
| Below 73.4, cloudy models of Saumon & Marley 2008 (ApJ 689, 1327) | 97% |
| Below 70.2, partly cloudy models of Morley et al. 2024 (ApJ 975, 59) | 76% |

## Discussion

HD 30246 b, a brown dwarf in the similarly old Hyades, was weighed earlier, at 42 Jupiter masses (Unger et al. 2023, A&A 680, A16).

With APOGEE alone, 4% of unrelated companions with a similar velocity drop would match Gaia's prediction. The mass rises with the eccentricity (72 at 0.864) and the host mass. The period error and the date below rest on one ELODIE spectrum; without it the date is uncertain by 200 days. A second period near 2,497 days (1% probability) would move it to October 2029.

Velocities good to 50 m/s, every few nights from March to June 2030, would settle the mass: periastron is May 12 ± 29 days. The climb should be 3.3 ± 0.2 km/s, or about 4.0 for 78.5 Jupiter masses.
