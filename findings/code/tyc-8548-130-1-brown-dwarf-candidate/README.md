# TYC 8548-130-1 (Gaia DR4 5484304423857522560): files

`verify.py` and `third_star.py` need only Python 3; the other two scripts also need numpy. They run from any folder.

| File | What it is |
|---|---|
| `verify.py` | Recomputes the quoted numbers from the tables here, in a few seconds. Exit code 0 if all agree |
| `fit_orbit.py` | Joint fit of Gaia's positions and velocities, APOGEE and GALAH; writes the `draws_*.csv` files and `fit_results.json`, about a minute |
| `chance_match.py` | Fits the ground-based velocities to Gaia's published orbit and to unrelated orbits, 5,000 with random orientation and phase and 5,000 with random phase only; writes `chance_orbits.csv`, half a minute |
| `chance_orbits.csv` | How well each unrelated orbit fits (chi2; Gaia's own orbit has 13.8) |
| `results.json` | The quoted numbers, their meaning, and what is not recomputed here |
| `fit_results.json` | Medians, 68% and 95% ranges of the fit |
| `draws_dark.csv`, `draws_light_free.csv`, `draws_without_galah.csv`, `draws_without_apogee_drop.csv` | 1,000 or 2,000 orbits each: companion dark; its light left free (`r` = photocentre orbit / star's orbit); companion dark, without GALAH or without the APOGEE visit of MJD 58884 |
| `gaia_dr4_orbit.json` | Gaia DR4 AstroSpectroSB1 elements, errors, correlation matrix, masses and validation values |
| `gaia_transits.csv` | 67 passages: along-scan position, scan angle, parallax factor (average of the CCDs Gaia used for its orbit) |
| `gaia_velocities.csv` | 28 Gaia velocities, 26 of them used by Gaia and here |
| `apogee_visits.csv` | Five APOGEE visits (SDSS DR20 table), mid-exposure times |
| `plate_mates.csv` | Other stars seen by APOGEE on MJD 58884 and on the star's other nights |
| `galah_velocity.json`, `galah_same_exposure.csv` | The GALAH DR3 velocity, and 27 stars of the same exposure that APOGEE shows to be steady |
| `companion_star_tests.csv` | For companion stars of 0.1 to 1.0 solar masses: expected swing of the main lines, line separation, share of the H-band light, 3 sigma limit from the APOGEE spectra, and how clearly an added star is found (slowly rotating star) |
| `third_star.py`, `third_star.json`, `isochrone.csv` | Test for a third star: does Gaia's light centre accelerate on top of the orbit, and how close could a bound star that adds light be? `isochrone.csv` gives its mass from its brightness (MIST, [Fe/H] 0.25, 7.9 billion years) |
| `host_star.csv` | One old star against the measurements. Surface gravity was not used in the model; only APOGEE's values come from the spectrum alone |
| `searches.json` | Catalogue and literature searches |

Conventions
- Times are days from J2017.5 (BJD 2457936.875).
- Parallax: Gaia's value minus its tentative bias, 5.296 mas.
- APOGEE: the velocity of MJD 58884 is corrected by +0.144 km/s, and 0.100 km/s is added to its error (74 steady stars).
- GALAH: +0.660 km/s brings it to APOGEE's scale (25 of the 27 steady stars; two differ by more than 3.5 sigma). Its error, 0.21 km/s, joins their scatter (0.19), the error of the zero point (0.05) and the difference between GALAH's own velocity reductions (0.06).
- Host mass 1.05 +- 0.05 solar masses in every companion mass.
