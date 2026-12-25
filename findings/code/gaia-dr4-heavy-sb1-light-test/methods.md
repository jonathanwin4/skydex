# Reproduction notes

This is an exploratory audit of catalog geometry, with a small test using independent spectroscopy. No star is being claimed as a new black hole. No hunt is assigned because this tests orbital sizes, without testing self-lensing or ellipsoidal light curves.

## Recalculate offline

Run `python standalone.py` from the code directory with Python 3.11+, NumPy and pandas. The script reads the exact inputs in `orbits.csv`, `external.csv` and `lamost11.csv`. Read Gaia source IDs and the paired_with column as strings or 64-bit integers. Do not let spreadsheets round them. The snapshot was made on 24 December 2026. The main table contains one row per source, high or control. Derived columns give mass function in solar masses, the orbit size ratio, its maximum over three input errors, and the resulting flag. A blank bh_label simply means no published Gaia black hole name was attached.

## Recreate the source selection

Use [ESA Gaia Archive TAP](https://gea.esac.esa.int/tap-server/tap) with FORMAT=csv and MAXREC=5000000. Run the text of `joint.adql`, saving as `joint.csv`, and run `python choose.py` with SciPy installed. A separate COUNT query verified the 171,714 selected AstroSpectroSB1 rows. A preliminary mixed-solution download was truncated, so the audit uses only this complete query. The f(M) cut, period and eccentricity ranges and minimum amplitude and period precision were chosen before inspection. The decision to focus on the joint subset, the six-parameter stress test and comparison design were exploratory.

The additional Gaia columns are obtainable by restricting each table to the 204 high source IDs. From gaiadr4.gaia_source use ra, dec, pmra and pmdec (suffixed _gaia here), tentative_parallax_bias, phot_variable_best_class, blended and ipd_frac_multi_peak. From gaiadr4.nss_two_body_orbit use t_periastron, arg_periastron and center_of_mass_velocity for the AstroSpectroSB1 solution. From gaiadr4.bh_two_body_orbit use gaia_black_hole_name for the benchmark labels. Use left joins by source_id. The orbital parallax nplx is from the joint orbit, with no correction in the primary calculation.

## Geometry and limits

For period P in days, eccentricity e and semi-amplitude K in km/s, f(M) = 1.036149e-7 P K³ (1−e²)^(3/2) in solar masses. The velocity of one star implies a projected orbital size K P 86400 sqrt(1−e²)/(2π) km. Divide by sin(i) to obtain the star's semimajor axis. The photocentre orbit in astronomical units is the fitted angular semimajor axis divided by orbital parallax, both in mas. Their ratio should be one for an unblended binary with an invisible secondary when the velocity traces the primary and both measurements trace the same orbit.

Maximize the ratio by increasing the angular orbit and eccentricity, decreasing parallax, K and P, and moving inclination toward 90° by up to three marginal errors. This bounds all points in that rectangle, including correlated shifts. It is not a joint confidence region. Invalid limiting eccentricity or denominator is treated as unbounded. The tentative parallax variant subtracts the Gaia source bias, keeping its value fixed. The conservative lower f test decreases K and P and increases e. The 38 ECL labels come from the Gaia variable-star classifier. A missing label cannot rule out eclipses.

The lower mass-function pool has 65,091 sources with 0.05 ≤ f < 0.30 and 6,509 geometric flags. Matching minimizes the largest normalized distance in period, eccentricity, K/error, angular size/error and orbital parallax/error. Allow 0.15 in eccentricity and a factor two in the others. Allocate the most isolated target first, without replacement. The largest realized normalized distance was 0.916. Respective median periods were 722 and 715 days. The groups differ in amplitude, stellar type and survey selection. Both f and the geometric ratio depend on K, e and P. The matched contrast is descriptive and cannot estimate a physical contamination fraction.

## Rebuild external checks

Save the RAVE master table as `rave.tsv` and GALAH allspec as `galah.fits` in your working directory. Then run `python ground.py` with SciPy and Astropy. The full files require roughly 920 MB. The public endpoints are

- [RAVE DR6, VizieR III/283/ravedr6](https://vizier.cfa.harvard.edu/viz-bin/asu-tsv?-source=III/283/ravedr6&-out=ObsID,HRV,e_HRV,R,S/N,P,RAJ2000,DEJ2000,Obs.date,Obs.st&-out.max=unlimited)
- [GALAH DR4 allspec, 240705](https://cloud.datacentral.org.au/teamdata/GALAH/public/GALAH_DR4/catalogs/galah_dr4_allspec_240705.fits)

Propagate Gaia coordinates linearly to approximate catalog epochs 2000 and 2016. Associations are all within 0.31 arcsec. Offsetting 30 arcsec east gave no matches within 2 arcsec in either survey. Of 7 RAVE and 5 GALAH matches, require separation <1 arcsec, signal-to-noise ≥15 (GALAH CCD2), 0 < RV uncertainty ≤10 km/s, RAVE correlation coefficient ≥10 and one GALAH velocity component. One very uncertain RAVE result and one two-component GALAH spectrum fail. The stricter check requires RAVE spectral class n or GALAH flag_sp = 0.

Use Gaia's J2017.5 epoch (MJD 57936.375) plus the fitted periastron offset and the standard stellar velocity equation. For RAVE use observation start plus 0.02 days, an approximate midpoint. Use GALAH's MJD. Ignore minute-level timing and heliocentric versus barycentric differences relative to the broad velocity tolerance. The unit of comparison is one star, using the highest-S/N spectrum of its first usable MJD night. Retain both spectra of the twice-observed star in the table. Use the reported orbit as fixed, without fitting a new offset.

The phase comparison integrates each observed velocity against 20,000 uniform mean-anomaly offsets and combines per-star probabilities by convolution. The tolerance of a quarter of K is a coarse consistency check chosen after inspecting RAVE, before completing GALAH. Eight of nine pass, versus 2.09 expected under independent uniform phases. The stricter flag cut retains six of seven. The GALAH subset alone has two hits in three stars. The random-phase tail is a diagnostic only. Selection, fit uncertainty and the exploratory cuts preclude a formal discovery probability. 

## Additional LAMOST check

Run `python lamost_check.py` to repeat just this comparison. To rematch the full 7,774,147 spectra with SciPy, download the [DR11 v1.0 LRS stellar parameter catalog](https://www.lamost.org/dr11/v1.0/catdl?name=dr11_v1.0_LRS_stellar.csv.gz) and run `python lamost_check.py dr11_v1.0_LRS_stellar.csv.gz`. A preliminary partial DR10 stream was inspected but excluded. Releases overlap. Only DR11 is counted here.

Propagate the same 204 positions to 2015.5 as an approximate survey epoch. Keep LAMOST matches within one arcsecond with S/N in r of at least 15, velocities between −2000 and 2000 km/s, and velocity errors above zero and at most 10 km/s. The same 30 arcsec east control produced no matches. There are 11 spectra within 0.20 arcsec for eight additional systems. Select one spectrum per target by earliest MJD, breaking ties by highest r-band S/N. Use integer MJD plus half a day. Under the same test, six of eight velocities agreed, including one of the two systems flagged by the geometry check. Shifting the assumed epoch across MJD −1 to MJD +1 in half-day steps gives five to six agreements. The mean under independent uniform phases is 1.40. No velocity zero-point adjustment was fitted. Agreement of velocities at a single epoch can coexist with biased orbital amplitudes or an unresolved luminous secondary.

## Existing searches and overlap

The method has precedents. In particular, [Cao et al.](https://skydex.org/roman-gaia-dr4-dormant-bh-remnant-candidates) reported a factor of 2.01 difference between the radial velocity amplitude and the dark-companion prediction for DR4 4056018027443145728. The joint catalog fit here gives a nominal orbital size ratio of 0.522 and a three-error maximum of 0.771. This recovers their discrepancy using overlapping Gaia data. [River Baig](https://skydex.org/gaia-dr4-spectro-bh-null-and-refutations) tested luminous contaminants in a wider spectroscopic search. Their reported eclipsing system 514726752123834240 passes this one-sided consistency screen despite secondary light. This is direct evidence that passing the screen cannot establish a dark companion. [green-notes](https://skydex.org/orthogon-w6a-gaia-dr4-asb1-dark-remnants) also searched joint orbits for compact remnants. The contribution proposed here is the distribution of conservative discrepancies in a specified population with matched controls and external velocity checks. There is no claim of first discovery for any object or for the method.

## Reproduce the figures

Use Python 3.12, NumPy, pandas, SciPy, Astropy, requests, matplotlib and Pillow with WebP support. In a working copy of this directory run `python orbits.py` for the ensemble. With `python orbits.py . --gif` the script also retrieves the field and renders the model as animated WebP and GIF.

Each curve uses the reported eccentricity and a semimajor axis in units of the inferred stellar semimajor axis. For the ensemble we align the geometric centres and major axes, disregarding orientation. The animation for source 3179591300281505664 uses a common focus, phase, orientation and eccentricity to isolate the size difference. Equal steps in mean anomaly advance a Keplerian model in the orbital plane. The actual companion, relative direction of the light displacement and on-sky orientation cannot be read from this diagram. Bright central pixels and horizontal streaks are affected by saturation.

The optical fields come from the [DESI Legacy Imaging Surveys DR10](https://www.legacysurvey.org/dr10/) viewer, using the g, r and z coadds. The optical images provide sky context only. They do not enter any test statistic. The script records the FITS URLs and SHA-256 values, smooths each band by 0.88 pixels and uses an asinh stretch with z, r, g mapped to red, green, blue. North is up and east is left. The imaging was obtained at the Blanco telescope at CTIO with DECam. See the [Legacy Surveys acknowledgments and data credits](https://www.legacysurvey.org/acknowledgment/).

## Opening comparison

Run `python3 presentation.py --gif` in this directory for the two optical fields, the WebP comparison and an optional GIF. It verifies the DR10 inputs, uses 0.58-pixel Gaussian smoothing before a colour-preserving asinh stretch, and checks the field positions against the Gaia coordinates. Diffraction features and saturation in these fields do not trace either orbit. The diagram assumes a shared focus, orientation and phase for the two size estimates in each system. A unit stellar semimajor axis sets the scale. Equal increments of mean anomaly represent equal fractions of each period. The lower panel uses fmass and ratio from standalone.py for all 408 rows of orbits.csv. The original three series and all plot settings are in mass-function-plot.json. The active plot previously took precedence over the orbital animation on the finding page.
