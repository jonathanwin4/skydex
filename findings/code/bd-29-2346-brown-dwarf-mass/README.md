# BD+29 2346: files behind the entry

`python3 verify.py` recomputes every quoted number from these files and compares it with `results.json` (standard library, under ten seconds).
`python3 fit_orbit.py` repeats the orbit fits and `python3 chance_match.py` the chance test (both need numpy, about five minutes and half a minute).

| File | Content |
|---|---|
| `apogee_visits.csv` | The 16 usable APOGEE visits (SDSS DR20, table mwm_apogee_allvisit; reduced for DR17) |
| `sophie_elodie_velocities.csv` | 15 SOPHIE velocities and one ELODIE velocity, as published |
| `gaia_transits.csv` | Gaia DR4 epoch astrometry, one weighted mean position along the scan per transit (60 transits) |
| `gaia_transits_wide.csv` | The same with every observation that Gaia's main astrometric solution used (86 transits) |
| `gaia_dr4_orbit.json` | Gaia's published orbit, errors and correlations (both forms), parallax and masses |
| `gaia_rvs_velocities.csv` | 29 velocities from Gaia's own spectrograph, not used in the fits |
| `draws_*.csv` | Samples of the orbit from the six fits |
| `chance_match.json` | Result of the chance test |
| `results.json` | The quoted numbers |
| `searches.json` | Catalogue and literature searches |

## Data
- **APOGEE.** Times are mid-exposure, BJD_TDB. DATE-OBS is the start of a visit; the barycentric correction of the pipeline comes out to 0.02 m/s at start plus half the exposure time. `plate_correction_kms` is the median offset of 103 to 173 steady stars on the same plate and is subtracted. The largest, 0.083 km/s, belongs to the one visit of 2019; without corrections the drop from 2016 to 2019 is 1.57 instead of 1.67 km/s. Single visits of quiet G dwarfs on these plates scatter by 0.072 km/s, used as an error floor in the comparison with Gaia; the fits let the extra scatter vary and find 0.056 km/s.
- **SOPHIE and ELODIE.** Soubiran et al. 2018 (A&A 616, A7), VizieR J/A+A/616/A7, table rvstdmes, star TYC1995-01867-1; `vizier_recno` is the row. They enter as season means with errors of 0.036 km/s, mostly for star spots. `shift_kms` puts them on one scale, measured on the other standard stars of the same table: SOPHIE 2012 by -0.021, ELODIE by +0.066 km/s. The ELODIE error, 0.081 km/s, is mostly the 0.073 km/s scatter of that scale.
- **Gaia positions.** Epoch astrometry (EpochAstrometryGoldenSample) with a very small correction for the star's changing perspective, observations flagged as good, outliers clipped at three times the scatter within a transit, at least five observations per transit. Position in mas along the scan, scan angle from north through east.
- **Choice of Gaia observations.** The 60 transits hold 472 observations; Gaia's own orbit solution counts 468 good ones. With every observation that Gaia's main astrometric solution used (86 transits, `gaia_transits_wide.csv`) the joint fit gives 65.2 +- 1.7 Jupiter masses, e = 0.815 +- 0.009 and an amplitude of 1.53 +- 0.06 km/s. That is 3 Jupiter masses lower than the quoted mass and close to the curve of the 2016 thesis.
- **Gaia spectra.** With the shape of Gaia's orbit held, the 29 velocities (errors 0.6 to 1.2 km/s) give an amplitude of 1.61 +- 0.31 km/s, as in the joint fit. The most deviant point, late in 2015, lies about three times its error low.

## Fits
- Time zero is J2017.5 = BJD 2457936.875. The parallax is corrected by Gaia's tentative_parallax_bias (-0.057 mas).
- `kappa` is the star's orbit from velocities over the orbit of the light centre from positions. A companion that shines pulls the light centre inwards and makes it larger than 1. The fit gives 0.96 +- 0.04, so no light is seen. Letting the light ratio take negative values the 95% limit is 0.12% of the star's light; allowing only positive ones it is 0.3%, the number quoted.
- Mass, by treatment: 68.4 +- 2.5 from the light centre's orbit in the joint fit (quoted), 67.0 +- 2.0 if the fit assumes no light, 65.4 +- 2.4 from the star's orbit as the velocities give it, 67.7 +- 2.7 without SOPHIE and ELODIE, 67.5 +- 2.7 from Gaia's positions alone. All use a host of 0.93 +- 0.03 solar masses and scale with the host mass to the power 2/3.
- **Period.** Gaia and APOGEE alone give 2,720 +- 160 d. SOPHIE makes it 2,660 +- 105 d, and the ELODIE spectrum of 2002 narrows it to 2,606 +- 14 d. Without ELODIE the next periastron is uncertain by about 210 d. A second solution near 2,497 d, with that spectrum on the steep climb before periastron, keeps 1.3% of the probability; the mass is the same there, the next periastron would be in October 2029.
- The velocities published as a plot in the 2016 thesis (69 spectra) are not used. Its curve has an amplitude of 1.52 km/s and an eccentricity of 0.83.

## APOGEE against Gaia's prediction
The orbit fitted to Gaia's positions alone gives the velocities on the APOGEE dates. The covariance holds the visit errors with the 0.072 km/s floor and the uncertainty of the prediction. Free are a constant and the sign: positions leave the direction of motion along the line of sight open, and the opposite sign gives a chi2 above 1,700. Gaia's published orbit with its covariance gives the same result (1.67 +- 0.08 km/s, chi2 8.9). The drop compares the mean of the five visits of April and May 2016 with the single visit of March 2019. APOGEE alone: chi2 1,191 for a constant, 41.5 for a line, 11.8 for a parabola, so its visits show the motion and its curvature but leave the period open.

## Hydrogen-burning limit
Published limits for solar metallicity, and the probability that the companion lies below each: 78.5 (Chabrier et al. 2023, A&A 671, A119) 99.96%; 76.5 (Morley et al. 2024, ApJ 975, 59, cloud-free) 99.8%; 73.4 (Saumon & Marley 2008, ApJ 689, 1327, cloudy, 0.070 solar masses) 97%; 70.2 (Morley et al. 2024, hybrid clouds) 76%. The mass from the star's orbit as the velocities give it, 65.4 +- 2.4, lies below 70.2 with 97%.

## Chance test
Ten million simulated companions with the periods of Sun-like binaries. Of those whose velocity drops by as much as here, 4.1% follow Gaia's prediction within its 95% range at the APOGEE dates and 0.11% when SOPHIE and ELODIE are added.

## Credit
Gaia data: ESA/Gaia/DPAC. APOGEE: SDSS. SOPHIE and ELODIE: Observatoire de Haute-Provence, velocities published by Soubiran et al. 2018.
