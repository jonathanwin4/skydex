---
id: tic-447960604-transit-candidate
name: TIC 447960604 (planet candidate, 109 days)
batch_count: null
short_description: A Jupiter-sized object may circle an orange star every 109 days; its mass is still unknown
claim: 'TIC 447960604 (V = 13.6, K dwarf) shows three TESS transits on a 109.035-day period, giving a companion radius of 0.83 +/- 0.04 Jupiter radii. It is a candidate: Gaia DR4 limits the mass to below 24.6 Jupiter masses (3 sigma, circular orbit, transit on the Gaia star, no hidden light), so a brown dwarf is not excluded.'
claim_type: link
status: candidate
kind: exoplanet-candidate
uat:
- Exoplanets
- Transit photometry
- Brown dwarfs
moving: false
discoverer: Andrew Butz (@andrewbutz22-cosmic)
discovered_date: '2026-11-20'
viewer: data-plot
images:
  cutout: null
  cutout_label: null
  fov_arcsec: 120
  survey: auto
  blink_surveys: []
  scale_label: null
  figure: findings/assets/tic-447960604-transit-candidate/transits.png
  figure_caption: 'Three TESS transits. Grey: single images. Blue: 30-minute averages. Line: fitted model.'
coords:
  ra_deg: 136.071666
  dec_deg: -42.97414
  epoch_mjd: 57388.0
identifiers:
- TIC 447960604
- Gaia DR3 5428033927017968512
summary_rows:
- label: period
  value: 109.0349 d
  dim: +/- 0.0002 d, from the first and third transits
- label: first transit
  value: BJD_TDB 2458522.861
  dim: +/- 0.004 d
- label: duration
  value: 7.64 h
  dim: +0.13 / -0.11 h
- label: radius
  value: 0.83 Rjup
  dim: +/- 0.04, limb-darkened fit, 4% floor on the stellar radius
- label: mass limit
  value: < 24.6 Mjup
  dim: 3 sigma, circular orbit, transit on the Gaia star, no hidden light
- label: middle transit
  value: 70 +/- 7 min early
  dim: 70 to 77 min depending on the aperture
- label: source position
  value: 2.3 +/- 1.4 arcsec from the star
  dim: difference images
- label: star
  value: 0.771 Rsun, 0.834 Msun, 5035 K
  dim: Gaia DR3 models, no spectrum
- label: next transit
  value: 2027-03-02, about 07:11 UTC
  dim: allow 1.5 h either way
viewer_data:
  plot:
    mode: scatter
    x_label: Hours from mid-transit
    y_label: Relative flux (ppt), neighbours’ light not removed
    series:
    - label: Sector 8, Feb 2019, 30-minute averages
      points: [[-11.86, 0.02, 2.25], [-11.36, -2.12, 2.25], [-10.86, 4.99, 2.25], [-10.36, 1.05, 2.25], [-9.86, -0.62, 2.25], [-9.36, 0.55, 2.25], [-8.86, -0.44, 2.25], [-8.36, 2.07, 2.25], [-7.86, -2.66, 2.25], [-7.36, -2.89, 2.25], [-6.86, -1.65, 2.25], [-6.36, -0.69, 2.25], [-5.86, -0.51, 2.25], [-5.36, -0.08, 2.25], [-4.86, -3.53, 2.25], [-4.36, 2.33, 2.25], [-3.86, 3.54, 2.25], [-3.36, -8.03, 2.25], [-2.86, -8.46, 2.25], [-2.36, -11.19, 2.25], [-1.86, -14.08, 2.25], [-1.36, -15.35, 2.25], [-0.86, -15.4, 2.25], [-0.36, -15.53, 2.25], [0.14, -12.92, 2.25], [0.64, -11.73, 2.25], [1.14, -11.35, 2.25], [1.64, -11.62, 2.25], [2.14, -16.02, 2.25], [2.64, -11.33, 2.25], [3.14, -6.99, 2.25], [3.64, -3.05, 2.25], [4.14, 0.64, 2.25], [4.64, 0.24, 2.25], [5.14, 3.12, 2.25], [5.64, -0.75, 2.25], [6.14, -4.72, 2.25], [6.64, -1.56, 2.25], [7.14, 0.17, 2.25], [7.64, 1.7, 2.25], [8.14, -1.49, 2.25], [8.64, 2.44, 2.25], [9.14, -0.72, 2.25], [9.64, -2.13, 2.25], [10.14, -1.87, 2.25], [10.64, 1.79, 2.25], [11.14, 5.9, 2.25], [11.64, 2.0, 2.25]]
    - label: Sector 36, Mar 2021, 30-minute averages
      points: [[-11.72, 0.93, 1.83], [-11.22, -3.49, 1.83], [-10.72, -3.67, 1.83], [-10.22, -2.45, 1.83], [-9.72, -0.6, 1.83], [-9.22, -2.66, 1.83], [-8.72, 1.2, 1.83], [-8.22, -3.53, 1.83], [-7.72, 2.27, 1.83], [-7.22, 1.42, 1.83], [-6.72, -0.46, 1.83], [-6.22, -1.3, 1.83], [-5.72, 0.62, 1.83], [-5.22, 1.91, 1.83], [-4.72, 4.14, 1.83], [-4.22, -0.71, 1.83], [-3.72, -1.85, 1.83], [-3.22, -6.01, 1.83], [-2.72, -11.95, 1.83], [-2.22, -11.08, 1.83], [-1.72, -12.6, 1.83], [-1.22, -12.24, 1.83], [-0.72, -10.69, 1.83], [-0.22, -13.48, 1.83], [0.28, -11.41, 1.83], [0.78, -12.31, 1.83], [1.28, -14.65, 1.83], [1.78, -13.83, 1.83], [2.28, -10.02, 1.83], [2.78, -12.27, 1.83], [3.28, -5.65, 1.83], [3.78, -2.68, 1.83], [4.28, -1.96, 1.83], [4.78, 1.0, 1.83], [5.28, 1.43, 1.83], [5.78, 0.32, 1.83], [6.28, -0.59, 1.83], [6.78, -0.15, 1.83], [7.28, 0.87, 1.83], [7.78, -2.88, 1.83], [8.28, -1.94, 1.83], [8.78, -0.5, 1.83], [9.28, -0.45, 1.83], [9.78, -2.11, 1.83], [10.28, 1.96, 1.83], [10.78, -3.47, 1.83], [11.28, 2.03, 1.83], [11.78, -1.45, 1.83]]
    - label: Sector 110, Nov 2026, 30-minute averages
      points: [[-11.75, -2.94, 1.77], [-11.24, 4.59, 1.67], [-10.75, -0.16, 1.77], [-10.24, 0.5, 1.67], [-9.75, -0.85, 1.77], [-9.24, -0.99, 1.67], [-8.75, -3.12, 1.77], [-8.24, 1.12, 1.67], [-7.75, 1.43, 1.77], [-7.24, -1.37, 1.67], [-6.75, -0.67, 1.77], [-6.24, 1.78, 1.67], [-5.75, -0.52, 1.77], [-5.24, 0.57, 1.67], [-4.75, -0.17, 1.77], [-4.24, -1.87, 1.67], [-3.75, 3.02, 1.77], [-3.24, -7.72, 1.67], [-2.75, -10.75, 1.77], [-2.24, -12.61, 1.67], [-1.75, -10.8, 1.77], [-1.24, -11.41, 1.67], [-0.75, -12.57, 1.77], [-0.24, -16.04, 1.67], [0.25, -14.05, 1.77], [0.76, -13.08, 1.67], [1.25, -12.2, 1.77], [1.76, -12.51, 1.67], [2.25, -11.27, 1.77], [2.76, -10.17, 1.67], [3.25, -6.72, 1.77], [3.76, -0.27, 1.67], [4.25, 2.06, 1.77], [4.76, 0.94, 1.67], [5.25, 1.49, 1.77], [5.76, 2.05, 1.67], [6.25, -4.98, 1.77], [6.76, -6.16, 1.67], [7.25, -0.93, 1.77], [7.76, 0.58, 1.67], [8.25, 2.13, 1.77], [8.76, -0.18, 1.67], [9.25, -2.01, 1.77], [9.76, 4.29, 1.67], [10.25, -6.2, 1.77], [10.76, 0.91, 1.67], [11.25, 0.09, 1.77], [11.76, 2.86, 1.67]]
reproduce:
  command: cd findings/code/tic-447960604-transit-candidate && bash fetch.sh && for s in 8 36 110; do python3 photometry.py 447960604 $s && python3 dilution.py 447960604 $s; done && python3 transit_fit.py main 4000 447960604
  files:
  - path: findings/code/tic-447960604-transit-candidate/fetch.sh
    label: Download of the public TESS pixels and archive light curves
  - path: findings/code/tic-447960604-transit-candidate/photometry.py
    label: Aperture photometry
  - path: findings/code/tic-447960604-transit-candidate/dilution.py
    label: Share of the light from the target, from a scene of Gaia stars
  - path: findings/code/tic-447960604-transit-candidate/transit_fit.py
    label: Limb-darkened fit (batman, emcee)
  - path: findings/code/tic-447960604-transit-candidate/period_aliases_and_depths.py
    label: Transit times, depths and tests of shorter periods
  - path: findings/code/tic-447960604-transit-candidate/difference_images.py
    label: Position of the dimming source
  - path: findings/code/tic-447960604-transit-candidate/gaia_mass.py
    label: Second calculation of the Gaia DR4 mass limit
  - path: findings/code/tic-447960604-transit-candidate/observability.py
    label: Velocity and transit dates
  - path: findings/code/tic-447960604-transit-candidate/injection_and_archive_checks.py
    label: Fake-transit tests and archive light curves
  - path: findings/code/tic-447960604-transit-candidate/period_aliases.txt
    label: Transit times, depths, tests of shorter periods
  - path: findings/code/tic-447960604-transit-candidate/difference_images.txt
    label: Source position in each transit
  - path: findings/code/tic-447960604-transit-candidate/gaia_mass_limits.txt
    label: Second mass-limit calculation
  - path: findings/code/tic-447960604-transit-candidate/fit_447960604.json
    label: Fitted values
  - path: findings/code/tic-447960604-transit-candidate/fit_variants.md
    label: Eleven versions of the fit, and the tests
  - path: findings/code/tic-447960604-transit-candidate/transit_windows.csv
    label: Light curve around the three transits used in the fit
  - path: findings/code/tic-447960604-transit-candidate/gaia/nb447.csv
    label: Gaia DR3 neighbours
  repo: null
  data_inputs: TESScut cutouts from MAST (fetched by fetch.sh). Gaia DR4 epoch astrometry and epoch radial velocities from the Gaia archive, saved as Parquet, for gaia_mass.py.
credit:
  observed_by: NASA TESS; ESA Gaia
  measured_by: Andrew Butz, with AI models (Claude, Anthropic), from TESS full-frame images served by MAST TESScut and Gaia DR4 epoch data
  found_by: 'First transit listed as a single event by Roth et al. 2026 (doi:10.7910/DVN/CWEUGW). Other transits, period and vetting: Andrew Butz. AI models (Claude, Anthropic) did the analysis under Andrew Butz’s direction.'
data:
  survey: NASA TESS; ESA Gaia
  release: TESS Sectors 8, 9, 35, 36, 62, 89 and 110 (TESScut); Gaia DR3 and DR4
  usage_rules: Public archive data
known_check:
  date: '2026-12-22'
  sources:
  - ExoFOP TOI table (8,183 rows) and CTOI table (5,139 rows), by TIC
  - Roth et al. 2026 single-transit table
  - Skydex findings, by TIC and Gaia identifiers
  - GitHub eumemic/exoplanets and Foundation-0/exoplanets-frontier, by TIC and Gaia identifiers (control TIC 219329329 found in both)
  - ESO raw-data archive, for spectra
  - NASA Exoplanet Archive ps and toi tables, by position (control pi Men)
  - AAVSO VSX, within 72 arcsec (control FU Pup)
  - Zenodo, by TIC and Gaia identifiers (control TIC 219329329)
  - arXiv, by TIC number (control TIC 470710327)
  - Gaia DR4 exoplanet-candidate table, by source identifier
  result: 'The first transit is in Roth et al. 2026 as a single event. VSX lists the star itself as a rotating variable (type ROT, G 13.37 to 13.40), found by Gaia. No other report of a transit or companion in the sources above. Not searched: SIMBAD, paper full texts.'
reported_to: not yet
---

## Plain-language summary
Something about the size of Jupiter appears to cross an orange star every 109 days. We do not yet know its mass, so it could be a giant planet or a brown dwarf, an object between a planet and a star.

## Introduction
Few transiting giants are known on orbits this long, because TESS usually watches a field for about 27 days at a time. The first of these transits was already listed as a single event by [Roth et al. (2026)](https://doi.org/10.7910/DVN/CWEUGW); this entry adds two more, a period, and a mass limit.

## Methods
We measured seven TESS sectors from the public images and fitted the three transits with a limb-darkened model, using the Gaia stellar density as a prior and removing neighbours' light. We measured the depth at every time that shorter periods predict, located the dimming star with difference images, and put 200 fake transits into the same data. AI models (Claude, by Anthropic) did the analysis under Andrew Butz's direction. A second AI session with its own code agreed on the main numbers, but that is not independent confirmation.

## Results
The radius is 0.83 ± 0.04 Jupiter radii and the transit lasts 7.6 hours. Periods from P/2 to P/13 are ruled out, and the three transits share no longer period. Gaia DR4 positions and velocities put the companion below 24.6 Jupiter masses (3σ, circular orbit, transit on the Gaia star, no hidden light). That rises to 28, 34 and 52 at eccentricity 0.3, 0.5 and 0.8.

| Sector | Mid-time (BTJD) |
|---|---|
| 8 | 1522.861 ± 0.004 |
| 36 | 2286.057 ± 0.004 |
| 110 | 4357.769 ± 0.003 |

## Discussion
This is a candidate. No high-resolution image rules out a hidden star within about 0.5 arcsec, and any hidden light would raise both the radius and the mass limit. The Sector 36 transit came about 70 minutes early, for an unknown reason. The star is catalogued as a rotating variable, with a range of 0.03 magnitudes in Gaia's G band, so starspots could affect the velocities. Three more dips, at BTJD 1566.27, 3746.73 and 4369.66, all fall near the ends of sectors and are unconfirmed. We have not looked at Sectors 111 and 112, because our predictions for them were [sealed beforehand](https://doi.org/10.5281/zenodo.24424565).

The decisive test is velocities. The star moves 48 m/s for each Jupiter mass, with extremes near 2027-02-03 and 2027-03-29 for a circular orbit.
