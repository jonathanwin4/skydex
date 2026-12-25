---
id: tyc-8548-130-1-brown-dwarf-candidate
name: "TYC 8548-130-1 (Gaia DR4 5484304423857522560), brown dwarf candidate"
short_description: "Gaia and APOGEE independently detected the motion of an old, Sun-like star pulled by a brown dwarf candidate"
claim: "Gaia DR4 puts TYC 8548-130-1 (G = 10.6) on an 80.8-day orbit, and a fit to all data gives its companion, a brown dwarf candidate, 56 ± 4 Jupiter masses if it is dark, or 51 (+11, −6) with its light left free. APOGEE independently shows the star's velocity 3.3 km/s lower on the one of its five nights for which Gaia's orbit predicts such a drop (3.4 ± 0.6 km/s), and GALAH also caught the star low at the predicted time; neither gives the period by itself."
claim_type: archival candidate
status: candidate
kind: substellar-companion
uat:
  - Brown dwarfs
  - Substellar companion stars
  - Astrometric binary stars
  - Radial velocity
moving: false
discoverer: "Josh Ludan (@JMRLudan), with AI agents (Claude)"
discovered_date: "2026-12-22"
viewer: figure
images:
  cutout: null
  fov_arcsec: 60
  survey: auto
  figure: "findings/assets/tyc-8548-130-1-brown-dwarf-candidate/velocities.webp"
  figure_caption: "The star's velocity over one 80.8-day orbit. Blue band: what Gaia's published orbit alone predicts (68% and 95%). Orange: APOGEE, with 5 February 2020 corrected by 0.14 km/s. Green: GALAH, one spectrum, on APOGEE's scale. Blue points: Gaia's own spectrometer, part of Gaia's orbit. Black: best orbit from all data."
coords:
  ra_deg: 100.106495
  dec_deg: -58.203278
  epoch_mjd: 57936.375
identifiers:
  - "Gaia DR4 5484304423857522560"
  - "Gaia DR3 5484304423857522560"
  - "TYC 8548-130-1"
  - "2MASS J06402554-5812116"
  - "TIC 278822869"
  - "UCAC4 159-008233"
  - "GSC 08548-00130"
  - "GALAH 161217004601180"
  - "APOGEE 2M06402554-5812116"
  - "WISEA J064025.55-581211.6"
summary_rows:
  - label: Companion mass
    value: "56 ± 4 Jupiter masses if dark"
    dim: "51 (+11, −6) with its light left free. Star: 1.05 ± 0.05 solar masses"
  - label: Orbit
    value: "80.8 ± 0.1 d"
    dim: "Eccentricity 0.33 ± 0.06, inclination 138 ± 4°, from all data"
  - label: Instruments
    value: "Gaia and APOGEE"
    dim: "Gaia gives the orbit; APOGEE shows the velocity drop. GALAH also caught the star low once"
  - label: APOGEE drop
    value: "3.3 km/s on 5 February 2020"
    dim: "One visit of five. Gaia's orbit predicts 3.4 ± 0.6 km/s"
  - label: GALAH
    value: "1.45 ± 0.22 km/s low on 17 December 2016"
    dim: "Against APOGEE's four other visits, on APOGEE's scale"
  - label: Chance of such a match
    value: "3%"
    dim: "Unrelated orbits with random orientation and phase; 16% with random phase only"
  - label: Gaia's own assessment
    value: "9% probability of a dark companion"
    dim: "Because the star is bright for its colour, which its age can explain"
  - label: Next closest approaches
    value: "5 March 2027 ± 6 days"
    dim: "Then 25 May, 14 August and 3 November 2027"
reproduce:
  command: "python3 findings/code/tyc-8548-130-1-brown-dwarf-candidate/verify.py"
  files:
    - path: findings/code/tyc-8548-130-1-brown-dwarf-candidate/README.md
      label: "What each file is"
    - path: findings/code/tyc-8548-130-1-brown-dwarf-candidate/verify.py
      label: "Recomputes the quoted numbers in a few seconds (standard library)"
    - path: findings/code/tyc-8548-130-1-brown-dwarf-candidate/fit_orbit.py
      label: "Joint orbit fit: companion dark, its light left free, and without GALAH or the low APOGEE visit"
    - path: findings/code/tyc-8548-130-1-brown-dwarf-candidate/chance_match.py
      label: "Fit of the ground velocities to Gaia's orbit and to unrelated orbits"
    - path: findings/code/tyc-8548-130-1-brown-dwarf-candidate/results.json
      label: "The quoted numbers and what each one is"
    - path: findings/code/tyc-8548-130-1-brown-dwarf-candidate/fit_results.json
      label: "Medians and ranges of every fitted quantity"
    - path: findings/code/tyc-8548-130-1-brown-dwarf-candidate/apogee_visits.csv
      label: "The five APOGEE visits"
    - path: findings/code/tyc-8548-130-1-brown-dwarf-candidate/plate_mates.csv
      label: "Other stars on the APOGEE plates of these nights"
    - path: findings/code/tyc-8548-130-1-brown-dwarf-candidate/galah_velocity.json
      label: "The GALAH velocity"
    - path: findings/code/tyc-8548-130-1-brown-dwarf-candidate/galah_same_exposure.csv
      label: "27 steady stars in the same GALAH exposure"
    - path: findings/code/tyc-8548-130-1-brown-dwarf-candidate/gaia_dr4_orbit.json
      label: "Gaia DR4 elements, errors and correlations, masses and validation values"
    - path: findings/code/tyc-8548-130-1-brown-dwarf-candidate/gaia_transits.csv
      label: "Gaia DR4 positions, one average per passage"
    - path: findings/code/tyc-8548-130-1-brown-dwarf-candidate/gaia_velocities.csv
      label: "Gaia DR4 velocities"
    - path: findings/code/tyc-8548-130-1-brown-dwarf-candidate/draws_dark.csv
      label: "2,000 orbits from the fit with a dark companion"
    - path: findings/code/tyc-8548-130-1-brown-dwarf-candidate/draws_light_free.csv
      label: "2,000 orbits from the fit with the light left free"
    - path: findings/code/tyc-8548-130-1-brown-dwarf-candidate/draws_without_galah.csv
      label: "1,000 orbits from the fit without GALAH"
    - path: findings/code/tyc-8548-130-1-brown-dwarf-candidate/draws_without_apogee_drop.csv
      label: "1,000 orbits from the fit without the APOGEE visit of 5 February 2020"
    - path: findings/code/tyc-8548-130-1-brown-dwarf-candidate/chance_orbits.csv
      label: "How well each unrelated orbit fits"
    - path: findings/code/tyc-8548-130-1-brown-dwarf-candidate/companion_star_tests.csv
      label: "What a companion star would show in APOGEE's spectra"
    - path: findings/code/tyc-8548-130-1-brown-dwarf-candidate/third_star.py
      label: "Test for a third star in Gaia's positions"
    - path: findings/code/tyc-8548-130-1-brown-dwarf-candidate/third_star.json
      label: "Result of that test"
    - path: findings/code/tyc-8548-130-1-brown-dwarf-candidate/isochrone.csv
      label: "Mass against brightness for the third star (MIST)"
    - path: findings/code/tyc-8548-130-1-brown-dwarf-candidate/host_star.csv
      label: "One old star against the measured colours, temperature and gravity"
    - path: findings/code/tyc-8548-130-1-brown-dwarf-candidate/searches.json
      label: "Log of the catalogue and literature searches"
  data_inputs: "Gaia DR4 non-single-star tables and epoch data (ESA Gaia archive); APOGEE visit velocities and spectra, SDSS DR17 and DR20; GALAH DR3 (VizieR J/MNRAS/506/150) and DR4 (Data Central)"
credit:
  observed_by: "ESA Gaia; SDSS APOGEE; GALAH"
  measured_by: "Gaia DPAC, APOGEE and GALAH pipelines (orbit and velocities); Josh Ludan with AI agents (joint fit, host mass, tests)"
  found_by: "Josh Ludan, with AI agents (Claude)"
data:
  survey: "Gaia; SDSS APOGEE; GALAH"
  release: "Gaia DR4; SDSS DR20 (APOGEE visits, DR17 reduction); GALAH DR3 and DR4"
  usage_rules: "Public data; cite ESA/Gaia/DPAC, SDSS and GALAH"
known_check:
  date: "2026-12-22"
  sources: ["Gaia DR3 and DR4", "OpenOrbit v2.4", "APOGEE binary catalogues", "SB9", "VizieR", "NASA Exoplanet Archive", "exoplanet.eu", "NASA ADS", "arXiv", "Zenodo", "GitHub", "Skydex"]
  result: "The orbit is public: Gaia DR4 lists it with a companion of 53 (38 to 72) Jupiter masses, and OpenOrbit has it too. Gaia assessed the star and did not select it as a brown dwarf candidate (probability of a dark companion 0.086, arXiv:2612.06171). We found no paper, catalogue or Skydex entry that calls it a brown dwarf candidate or tests its orbit with ground-based velocities. A test of 12,228 Gaia DR4 orbits of evolved stars against APOGEE velocities (arXiv:2612.33854) leaves this star out by its selection; its full table is not public yet. Could not be opened: Zenodo record 25451894 (embargoed to July 2027), masses for 14 unnamed Gaia DR4 binaries with compact or stellar-mass companions; this star can't be excluded. Not checked: DACE, SBX and files inside Zenodo records. Full log: findings/code/tyc-8548-130-1-brown-dwarf-candidate/searches.json."
reported_to: "not yet"
---

## Plain-language summary

An old, Sun-like star 620 light-years away in the constellation Pictor swings back and forth every 81 days, pulled by something too faint to see. It is probably a brown dwarf, heavier than a planet but too light to shine like a star.

## Introduction

Brown dwarfs are rare this close to Sun-like stars. Velocities alone give only a minimum mass; Gaia's orbit adds the tilt and so the mass. Gaia DR4 lists this orbit but did not select the star as a brown dwarf candidate.

## Methods

We compared Gaia's published orbit with all five APOGEE visits (2019 to 2020) and one GALAH spectrum, then fitted them with Gaia's 67 positions and 26 velocities. Controls were 5,000 unrelated orbits, steady stars observed alongside, and artificial second stars in the APOGEE spectra.

## Results

**APOGEE shows a drop where Gaia's orbit predicts one.** On 5 February 2020 the star's velocity was 3.3 km/s below the mean of the other four visits, which agree within 0.22 km/s; Gaia's orbit predicts 3.4 ± 0.6. That night 74 steady stars shifted by only −0.14 km/s (scatter 0.10); corrected for it, the drop is 3.1 km/s. GALAH also caught the star low at the predicted time, on 17 December 2016: 24.46 ± 0.21 km/s on APOGEE's scale, 1.45 ± 0.22 below those four visits; the orbit fitted without it gives 24.8 (+0.3, −0.4).

The drop was caught once by APOGEE and once by GALAH; neither gives a period. Of the unrelated orbits, 3% fit these six velocities as well with random orientation and phase, 16% with random phase only. Gaia's own velocities show the same drop (2.8 ± 0.3 km/s), but belong to its orbit.

| Quantity | Value (all data, dark companion) |
|---|---|
| Period | 80.84 ± 0.11 d |
| Eccentricity | 0.33 ± 0.06 |
| Inclination | 138 ± 4° |
| Velocity half-amplitude | 1.75 ± 0.09 km/s |
| Host mass | 1.05 ± 0.05 solar masses |
| Companion mass | 56 ± 4 Jupiter masses |
| Companion mass, light left free | 51 (+11, −6) Jupiter masses |

## Discussion

Gaia DR4's validation table gives only a 9% probability that the companion is dark, because the star is bright for its colour, as two blended stars would be. Age can explain this too: one metal-rich star of 1.05 solar masses, about 8 billion years old (6 to 11), fits its colour, brightness and temperature, and the surface gravity APOGEE measures from its spectrum (4.2 in DR17; other analyses of the same spectra give 4.0 to 4.4). A second star of 0.2 solar masses or more would show its own lines in APOGEE's spectra and swing the main star by 12 km/s or more, against 3.4 seen. One of 0.1 would move it by 0.18 milliarcseconds; Gaia measures 0.107 ± 0.009.

A third star could dilute the light: if it gave 10 to 30%, the companion would have 62 to 81 Jupiter masses, reaching the smallest stars. Gaia's positions show no extra acceleration (below 0.017 milliarcseconds per year squared), which excludes such a star bound within about 40 astronomical units in 90% of orientations; one farther out remains possible. One orbit fits Gaia and the ground velocities with mild tension (p = 0.02).

A few velocities around the next closest approach, 5 March 2027 ± 6 days, would settle the orbit: a drop of 3.5 km/s in one set of lines would confirm it and tighten the mass.
