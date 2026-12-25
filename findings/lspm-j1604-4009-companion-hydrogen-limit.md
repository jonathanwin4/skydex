---
id: lspm-j1604-4009-companion-hydrogen-limit
name: "LSPM J1604+4009 (Gaia DR4 1380153247688639744), companion at the hydrogen-burning limit"
short_description: "Gaia and APOGEE independently detected the pull on a nearby red dwarf from a companion at the brown dwarf-star border"
claim: "Gaia DR4 puts the red dwarf LSPM J1604+4009 on a 34.18-day orbit around an unseen companion, and APOGEE independently shows the star's velocity changing by 13 km/s over four nights in 2015 and 2018, in step with that orbit, though it gives no period by itself. The companion has 74.9 ± 2.2 Jupiter masses if it is dark and 75 to 77.5 (± 2.3) with the faint light that models predict: a brown dwarf candidate in cloud-free models, but more likely one of the lightest stars in cloudy ones."
claim_type: archival candidate
status: candidate
kind: brown-dwarf-candidate
uat:
  - Brown dwarfs
  - Low mass stars
  - Astrometric binary stars
  - Radial velocity
moving: false
discoverer: "Josh Ludan (@JMRLudan), with AI agents (Claude)"
discovered_date: "2026-12-23"
viewer: figure
images:
  cutout: null
  fov_arcsec: 60
  survey: auto
  figure: "findings/assets/lspm-j1604-4009-companion-hydrogen-limit/velocities.webp"
  figure_caption: "The red dwarf's velocity over one 34.2-day orbit. Blue band: predicted by Gaia alone, from its positions and its own velocities (68% and 95%). Orange: APOGEE, four nights. Blue points: Gaia's own spectrometer. Black: best orbit from all data. Zero point removed."
coords:
  ra_deg: 241.068435
  dec_deg: 40.153035
  epoch_mjd: 57936.375
identifiers:
  - "Gaia DR4 1380153247688639744"
  - "Gaia DR3 1380153247688639744"
  - "LSPM J1604+4009"
  - "G 180-25"
  - "NLTT 41903"
  - "PM J16042+4009"
  - "2MASS J16041654+4009193"
  - "APOGEE 2M16041654+4009193"
  - "AllWISE J160416.46+400914.0"
  - "TIC 24088781"
  - "UCAC4 651-055717"
  - "UCAC2 45832513"
  - "USNO-B1.0 1301-00256141"
summary_rows:
  - label: Companion mass
    value: "74.9 ± 2.2 Jupiter masses if dark"
    dim: "75 to 77.5 (± 2.3) with the light that models predict; 78.5 (+4.1, −3.4) if every light the orbit allows is equally likely"
  - label: Orbit
    value: "34.181 ± 0.007 d"
    dim: "Eccentricity 0.21 ± 0.04, inclination 119.1 ± 1.5°, from all data"
  - label: Instruments
    value: "Gaia and APOGEE"
    dim: "Gaia gives the orbit; APOGEE shows the velocity change that goes with it"
  - label: APOGEE
    value: "13.2 km/s over four nights"
    dim: "Scatter 5.45 km/s, or 0.59 after subtracting Gaia's prediction"
  - label: Chance of such a match
    value: "8%"
    dim: "Orbits like Gaia's but with random periastron direction and phase; 17% with random phase only"
  - label: Star or brown dwarf
    value: "depends on the model"
    dim: "Models put the lightest stars at 70.2 or 73.4 Jupiter masses with clouds, 76.5 or 78.5 without. Chance of lying below: 2%, 25%, 77% and 94% if dark; 0.2%, 5%, 28% and 50% with any light allowed"
  - label: Next velocity extremes
    value: "23 March and 13 April 2027 (± 1 d)"
    dim: "Highest and lowest; the companion's lines should stand 36 and 43 km/s from the star's"
reproduce:
  command: "python3 findings/code/lspm-j1604-4009-companion-hydrogen-limit/verify.py"
  files:
    - path: findings/code/lspm-j1604-4009-companion-hydrogen-limit/README.md
      label: "What each file is"
    - path: findings/code/lspm-j1604-4009-companion-hydrogen-limit/verify.py
      label: "Recomputes the quoted numbers in a few seconds (standard library)"
    - path: findings/code/lspm-j1604-4009-companion-hydrogen-limit/fit_orbit.py
      label: "Joint orbit fits: companion dark, its light left free, Gaia alone, and without Gaia's velocities"
    - path: findings/code/lspm-j1604-4009-companion-hydrogen-limit/chance_match.py
      label: "Fit of the APOGEE velocities to Gaia's orbit and to orbits like it with random timing, and of other stars' velocities"
    - path: findings/code/lspm-j1604-4009-companion-hydrogen-limit/mass_test.py
      label: "Best orbit for each fixed companion mass"
    - path: findings/code/lspm-j1604-4009-companion-hydrogen-limit/results.json
      label: "The quoted numbers and what each one is"
    - path: findings/code/lspm-j1604-4009-companion-hydrogen-limit/fit_results.json
      label: "Medians and ranges of every fitted quantity"
    - path: findings/code/lspm-j1604-4009-companion-hydrogen-limit/chance_match.json
      label: "Counts from the chance test"
    - path: findings/code/lspm-j1604-4009-companion-hydrogen-limit/chance_orbits.csv
      label: "How well the orbits with random timing fit"
    - path: findings/code/lspm-j1604-4009-companion-hydrogen-limit/mass_test.csv
      label: "Fit quality and light needed for companions of 0.06 to 0.2 solar masses"
    - path: findings/code/lspm-j1604-4009-companion-hydrogen-limit/companion_light_models.csv
      label: "Light of a 69 to 84 Jupiter mass companion in two published model grids"
    - path: findings/code/lspm-j1604-4009-companion-hydrogen-limit/apogee_visits.csv
      label: "The four APOGEE visits"
    - path: findings/code/lspm-j1604-4009-companion-hydrogen-limit/apogee_common_velocities.py
      label: "Measures the APOGEE visits against 14 common red dwarf spectra, with 18 steady red dwarfs as a test"
    - path: findings/code/lspm-j1604-4009-companion-hydrogen-limit/apogee_common_velocities.csv
      label: "The corrected velocities"
    - path: findings/code/lspm-j1604-4009-companion-hydrogen-limit/apogee_common_shifts.csv
      label: "Shift of each visit against each of the 14 spectra"
    - path: findings/code/lspm-j1604-4009-companion-hydrogen-limit/apogee_common_control.csv
      label: "The 18 steady red dwarfs: difference between two fields, before and after"
    - path: findings/code/lspm-j1604-4009-companion-hydrogen-limit/apogee_plate_zero_point.csv
      label: "20 other stars on the same two plates"
    - path: findings/code/lspm-j1604-4009-companion-hydrogen-limit/fit_results_common.json
      label: "Joint fits with the corrected velocities"
    - path: findings/code/lspm-j1604-4009-companion-hydrogen-limit/draws_dark_common.csv
      label: "2,000 orbits with them, companion dark"
    - path: findings/code/lspm-j1604-4009-companion-hydrogen-limit/draws_light_free_common.csv
      label: "4,000 orbits with them, light left free"
    - path: findings/code/lspm-j1604-4009-companion-hydrogen-limit/gaia_dr4_orbit.json
      label: "Gaia DR4 elements, errors and correlations, masses and validation values"
    - path: findings/code/lspm-j1604-4009-companion-hydrogen-limit/gaia_transits.csv
      label: "Gaia DR4 positions, one average per passage"
    - path: findings/code/lspm-j1604-4009-companion-hydrogen-limit/gaia_velocities.csv
      label: "Gaia DR4 velocities"
    - path: findings/code/lspm-j1604-4009-companion-hydrogen-limit/other_star_velocities.csv
      label: "APOGEE velocities of 72 other stars, for the control"
    - path: findings/code/lspm-j1604-4009-companion-hydrogen-limit/host_star.json
      label: "K magnitude and mass relation of the red dwarf"
    - path: findings/code/lspm-j1604-4009-companion-hydrogen-limit/double_line_catalogue_comparison.csv
      label: "29 steady red dwarfs and whether the double-line catalogue lists them"
    - path: findings/code/lspm-j1604-4009-companion-hydrogen-limit/double_line_catalogue_velocities.csv
      label: "That catalogue's velocities for this star"
    - path: findings/code/lspm-j1604-4009-companion-hydrogen-limit/draws_dark.csv
      label: "2,000 orbits, companion dark"
    - path: findings/code/lspm-j1604-4009-companion-hydrogen-limit/draws_light_free.csv
      label: "4,000 orbits, its light left free (r below 1: it gives light)"
    - path: findings/code/lspm-j1604-4009-companion-hydrogen-limit/draws_gaia_only.csv
      label: "2,000 orbits from Gaia alone"
    - path: findings/code/lspm-j1604-4009-companion-hydrogen-limit/draws_without_gaia_velocities.csv
      label: "2,000 orbits from Gaia's positions and APOGEE, light left free"
    - path: findings/code/lspm-j1604-4009-companion-hydrogen-limit/searches.json
      label: "Log of the catalogue and literature searches"
  data_inputs: "Gaia DR4 non-single-star tables and epoch data (ESA Gaia archive); SDSS DR20 mwm_apogee_allvisit; SDSS DR17 apStar and aspcapStar spectra; 2MASS; model grids BHAC15_iso.GAIA and CBPD2022/Gaia_filters (perso.ens-lyon.fr/isabelle.baraffe)"
credit:
  observed_by: "ESA Gaia; SDSS APOGEE"
  measured_by: "Gaia DPAC and APOGEE pipelines (orbit and velocities); Josh Ludan with AI agents (Claude) (joint fit and tests)"
  found_by: "Binary: APOGEE DR16 catalogue (arXiv:2002.00014). Orbit: Gaia DR4. Joint fit and reading: Josh Ludan, with AI agents (Claude)"
data:
  survey: "Gaia; SDSS APOGEE"
  release: "Gaia DR4; SDSS DR20 (APOGEE visits, DR17 reduction)"
  usage_rules: "Public data; cite ESA/Gaia/DPAC and SDSS"
known_check:
  date: "2026-12-22"
  sources: ["Gaia DR3 and DR4", "OpenOrbit v2.4", "APOGEE binary catalogues", "Robo-AO", "SB9", "WDS", "VizieR", "NASA Exoplanet Archive", "exoplanet.eu", "NASA ADS", "arXiv", "Zenodo", "GitHub", "Skydex", "Telescope archives (NOIRLab, MAST, Keck, ESO, Gemini, Subaru, CADC, TNG, NEID, IRTF)"]
  result: "Known binary with a public orbit: flagged without a period in the APOGEE DR16 catalogue (arXiv:2002.00014); orbit in Gaia DR4, with a companion of 75.3 (64.3 to 88.5) Jupiter masses, and in OpenOrbit. Gaia's own brown dwarf analysis covers it (75 Jupiter masses if dark) but selects no candidate around stars this red (arXiv:2612.06171). We found no test of this orbit with ground-based velocities; the star is not in the public census of 425 candidates (github.com/CraigVG/gaia-dr4-bd-archival-rv), and a test of 12,228 orbits of evolved stars (arXiv:2612.33854) leaves this red dwarf out by its selection. Could not be read: Zenodo 25451894 (closed until July 2027; masses for 14 unnamed Gaia DR4 systems), which may hold this star, and the table of a 2018 pair search (doi:10.1134/S1063773718010024). Besides APOGEE, telescope archives hold one low-resolution spectrum (WIYN Bench Spectrograph, 4 May 2017, 450 s, R about 1,700, programme 17A-0380 of a red dwarf survey, doi:10.1093/pasj/psaa112, whose full tables we could not read) and two-minute TESS light curves (sectors 24 and 51). None in Keck, ESO, Gemini, Subaru, HST, JWST, CFHT and others at CADC, TNG with HARPS-N and NEID by position, or IRTF by name. Not reachable: SOPHIE, ELODIE and CARMENES archives, DACE, SBX. Full log: findings/code/lspm-j1604-4009-companion-hydrogen-limit/searches.json."
reported_to: "not yet"
---

## Plain-language summary

A companion about 75 times as heavy as Jupiter swings a red dwarf 93 light-years away around every 34 days. Some models call such an object one of the lightest stars, others a brown dwarf, so weighing it more precisely would test them.

## Introduction

Models put the lightest stars of solar composition at 76.5 (Morley et al. 2024, ApJ 975, 59) or 78.5 Jupiter masses (Chabrier et al. 2023, A&A 671, A119) without clouds, and 73.4 (Saumon & Marley 2008, ApJ 689, 1327) or 70.2 (Morley et al.) with them. LSPM J1604+4009 is a binary known since 2020 (arXiv:2002.00014), with a public orbit in Gaia DR4.

## Methods

We compared Gaia's published orbit with the four APOGEE visits (May 2015, June 2018; only the zero point and direction of motion free), then fitted the visits together with Gaia's 75 positions and 39 velocities (which scatter 3 km/s beyond their errors). The star has 0.229 ± 0.006 solar masses, from its K brightness (arXiv:1811.06938). Controls: 40,000 orbits like Gaia's with random timing, other orders of the velocities, and those of 72 other stars.

## Results

**APOGEE follows Gaia's orbit.** Subtracting Gaia's prediction lowers the velocity scatter from 5.45 to 0.59 km/s; one orbit fits both (chi-square 2.9 for 3 degrees of freedom). Four visits give no period: 8% of orbits like Gaia's with random periastron direction and phase fit as well, 17% with random phase only. No other order of the velocities does, nor any of 1,128 sets from other stars.

**The mass lies between the models' limits.**

| Companion | Jupiter masses | Below 70.2 | 73.4 | 76.5 | 78.5 |
|---|---|---|---|---|---|
| Dark | 74.9 ± 2.2 | 2% | 25% | 77% | 94% |
| Any light the orbit allows, all equally likely | 78.5 (+4.1, −3.4) | 0.2% | 5% | 28% | 50% |

Each percent of the star's G light that the companion gives adds 3 Jupiter masses; the orbit allows up to 3.3% (95%). Models (arXiv:1503.04107, arXiv:2212.07153) give at most 0.3, 0.7 and 1.0% for 70, 75 and 80 Jupiter masses at 1 to 10 billion years; with that light the mass is 75 to 77.5 (± 2.3).

## Discussion

APOGEE's pipeline used different model spectra for 2015 and 2018. Against common red dwarf spectra, the 2018 velocities fall by 0.5 ± 0.2 km/s relative to 2015, closer to Gaia's prediction; the mass becomes 74.1 ± 2.2 if dark, 77.2 (+3.9, −3.0) with any light, and the chances in the table rise by up to 15 points.

A star of 0.08 solar masses fits if it gives 2.6% of the light; 0.1 is excluded (chi-square worse by 26). The host's metallicity (0 to −0.4 dex) raises the limits by at most 4 Jupiter masses. A third star with 10% of the light would raise the mass to 85, but Gaia sees no acceleration and Robo-AO no star within 4 arcseconds.

A catalogue of double-lined APOGEE spectra lists the star (arXiv:2608.10866), but its models stop at 4,200 K (the star has about 3,200), it lists 25 of 29 comparable steady red dwarfs, and its velocities don't follow the orbit.

High-resolution near-infrared spectra would give the companion's mass and light, best at the star's highest velocity (23 March, 26 April, 30 May 2027) and lowest (13 April, 18 May, 21 June; ± 1 day). The companion's lines should move with an amplitude of 29.9 ± 0.5 km/s, opposite to the star's 9.3.
