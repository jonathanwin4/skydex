# LSPM J1604+4009 (Gaia DR4 1380153247688639744): files

`verify.py` needs only Python 3; the other scripts also need numpy. They run from any folder.

| File | What it is |
|---|---|
| `verify.py` | Recomputes the quoted numbers from the tables here, in a few seconds. Exit code 0 if all agree |
| `fit_orbit.py` | Joint fit of Gaia's positions, Gaia's velocities and APOGEE; writes the `draws_*.csv` files and `fit_results.json`, about two minutes |
| `chance_match.py` | Fits the APOGEE velocities to Gaia's published orbit, to orbits like it with random periastron direction and phase, in other orders, and with velocities of other stars; writes `chance_match.json` and `chance_orbits.csv`, about three minutes |
| `mass_test.py` | Best orbit for each fixed companion mass, light left free; writes `mass_test.csv`, seconds |
| `results.json` | The quoted numbers, their meaning, and what is not recomputed here |
| `fit_results.json` | Medians, 68% and 95% ranges of the four fits |
| `draws_dark.csv`, `draws_light_free.csv`, `draws_gaia_only.csv`, `draws_without_gaia_velocities.csv` | 2,000 or 4,000 orbits each: companion dark; its light left free (`r` = photocentre orbit / star's orbit; above 1 the light would be negative); Gaia alone, dark; Gaia's positions and APOGEE, light free |
| `gaia_dr4_orbit.json` | Gaia DR4 elements, errors and correlations (Orbital, OrbitalAlternative), the separate velocity orbit (SB1), masses and validation values |
| `gaia_transits.csv` | 75 passages: along-scan position, scan angle, parallax factor (average of the CCDs Gaia used for its orbit) |
| `gaia_velocities.csv` | 39 velocities from Gaia's spectrometer |
| `apogee_visits.csv` | Four APOGEE visits (SDSS DR20 table), mid-exposure times |
| `apogee_common_velocities.py` | Measures the four APOGEE visits against 14 common red dwarf spectra, and 18 steady red dwarfs as a test; downloads 52 public SDSS files (100 MB); needs scipy and astropy too; two minutes |
| `apogee_common_velocities.csv`, `apogee_common_shifts.csv`, `apogee_common_control.csv` | Its results: corrected velocities, the shift of each visit for each of the 14 spectra, and the velocity difference between two fields for each steady red dwarf, before and after |
| `apogee_plate_zero_point.csv` | 20 stars of other types on the same two plates in 2015 and 2018, steady within each year, pipeline velocities (DR17) |
| `draws_dark_common.csv`, `draws_light_free_common.csv`, `fit_results_common.json` | The first two fits with the corrected velocities (`fit_orbit.py common`) |
| `other_star_velocities.csv` | APOGEE velocities of 72 other stars, one per night, for the control |
| `chance_orbits.csv` | 8,000 of the 40,000 orbits with random periastron direction and phase, or phase only, and how well each fits (Gaia's own orbit has 2.87) |
| `mass_test.csv` | chi2 and the light needed for companions of 0.06 to 0.2 solar masses |
| `companion_light_models.csv` | G light of companions of 69 to 84 Jupiter masses at 1, 2, 5 and 10 billion years, relative to the star, from two published model grids |
| `host_star.json` | K magnitude and the mass relation |
| `double_line_catalogue_comparison.csv` | 29 steady red dwarfs of similar colour and signal-to-noise, and whether the double-line catalogue lists them |
| `double_line_catalogue_velocities.csv` | That catalogue's velocities for this star |
| `searches.json` | Catalogue and literature searches |

Conventions
- Times are days from J2017.5 (BJD 2457936.875).
- Parallax: Gaia's value minus its tentative bias (-0.062 mas).
- Host mass 0.229 +- 0.006 solar masses in every companion mass.
- APOGEE errors: 0.2 km/s is added in quadrature, because velocities of so cool a star are less certain than their formal errors.
- Gaia's velocities scatter by 3.0 +- 0.8 km/s more than their errors, and its positions by 0.087 mas; both are fitted.
- Gaia's positions alone leave the direction of motion open. Gaia's own velocities and APOGEE choose the same one.

Notes
- Without Gaia's velocities the companion has 79 +- 6 Jupiter masses with its light free and negative light allowed (76 +- 5 with them).
- "Any light the orbit allows": the fit with the companion's light left free, keeping only orbits that need no negative light (`r` of 1 or less). Every light ratio from zero up counts as equally likely, without using how faint such objects are; that gives 78.5 (-3.4, +4.1) Jupiter masses. With negative light allowed, as measurement errors do, the same fit gives 76 +- 5.
- APOGEE's pipeline compared the 2015 visits (field 065+48) and the 2018 visits (field 063+47) with different model spectra (log g 4.50, [Fe/H] -1.61 and log g 3.64, [Fe/H] -2.50). Against 14 common red dwarf spectra the 2018 velocities come out 0.48 km/s lower relative to 2015 (statistical error 0.11, spread over the 14 spectra 0.08). The same method brings 18 steady red dwarfs, each seen in two fields with different model spectra, from 0.31 to 0.19 km/s rms agreement between their fields; this is the 0.2 km/s error quoted. The plates themselves share a zero point: 20 stars of other types on both, steady within each year, differ by 0.03 +- 0.04 km/s in the median (two of them are binaries that moved).
- The quoted main masses use the pipeline's published velocities. With the corrected ones the companion has 74.1 +- 2.2 Jupiter masses if dark (below 70.2, 73.4, 76.5 and 78.5 with 4, 37, 86 and 97%) and 77.2 (-3.0, +3.9) with any light (1, 10, 42 and 64%).
- Hydrogen-burning limits, by model and metallicity, are listed with their sources in `results.json`. For the partly cloudy and cloud-free models of Morley et al. 2024 the limit rises from 70.2 to 72.3 and from 76.5 to 81.7 Jupiter masses between [M/H] 0 and -0.5; for -0.4, the lowest value measured for the star (rounded), that is 1.7 and 4.2 more.
- Expected light: the two model grids are the G magnitudes of BHAC15 (arXiv:1503.04107) and of the 2023 grid with the newer equation of state (arXiv:2212.07153, ATMO, chemical equilibrium). The second grid ends at 0.075 solar masses. Model G magnitudes of such cool objects are uncertain by some tenths of a magnitude, a factor of about 1.3 in light.
- A companion that gives the light of these models leaves the mass at 75 to 77.5 Jupiter masses, with the 2.3 of the orbit on top.
- `chance_match.py`: 8.5% and 17.3% in the run stored here; other random seeds give 8 to 8.5% and 17 to 19%.
- Double-line catalogue (arXiv:2608.10866): this star is listed with a primary of 5,262 K, where Gaia finds 3,125 K and the catalogue's models stop at 4,200 K. The 29 comparison stars have BP-RP 2.85 to 3.05, signal-to-noise 70 to 160, three or more visits and a velocity scatter below 0.5 km/s.
