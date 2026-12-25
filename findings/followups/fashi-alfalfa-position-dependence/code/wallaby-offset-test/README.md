# Do FASHI DR2 coordinates show a directional offset against ASKAP?

Wentao Li (@VictorLiwentao), with AI assistance from GPT-6.3 Astra (OpenAI). 24 December 2026 UTC.

## Reproduce

Use Python 3.12 and install the versions in requirements.txt. In this directory run the following.

```sh
python -m pip install -r requirements.txt
python replay.py
```

This offline check starts with the two ASKAP pair tables. It uses Astropy to recompute the separations and apply the trial shift on the sphere, checks them against the tangent-plane computations within 0.05 arcsec and verifies that all signs of improvement agree. It also checks the matched group summaries, compares fields, runs the exploratory controls in controls.py and produces offsets.png. The optical counts come from the distributed summaries. To regenerate every table, including optical counts and displaced controls, use a separate working copy.

```sh
python build.py
python replay.py
```

If the optical databases are unavailable, run `python build.py --radio-only` then `python replay.py`. This rebuilds the associations for all radio surveys, including Arecibo optical counterparts used to choose the trial. It retains DESI and SDSS summary rows and the near_optical_ids.csv flags already supplied. The optical queries can time out or return service errors. The main ASKAP test requires neither optical database.

The full script downloads about 127 MiB into cache. To use existing downloads, pass the directory as the first argument to build.py. sources.csv holds the official download links or full TAP/SQL queries and SHA-256 hashes. The VizieR service inserts a new timestamp on each request, so its hash covers the 56 data rows of Table A1 after trimming trailing whitespace, joined with newline characters. For DESI, SDSS and WALLABY queries we sort the complete response lines bytewise and join them with newline characters to tolerate a change of row order. The other hashes cover entire responses. A changed hash stops the script for inspection.

## Design and data

The earlier [Skydex audit](https://skydex.org/fashi-alfalfa-position-dependence) counted repeated coordinates. This follow-up measures signed offsets against a separate radio telescope using a shift chosen from other sources. freeze.md records the local plan, including the preliminary look at angular distances in part of NGC 4808. The design was exploratory and had no external preregistration. The preliminary comparison of the Arecibo subset and the ASKAP validation sample share sky regions. The 179 FAST sources used for the main test are outside the training pairs by construction.

* We use all 31,502 [ALFALFA α.100](https://doi.org/10.3847/1538-4357/aac956) records and 156,411 [FASHI DR2](https://arxiv.org/abs/2606.31539) records. The first match uses the nearest angular neighbor on each side among associations within 180 arcsec and 100 km/s. It gives 28,438 reciprocal pairs, of which 9,079 have identical H I coordinates to five decimal places. Separation below one microarcsecond identifies those pairs. Of 19,359 other pairs, 19,215 have published optical coordinates in ALFALFA. Their median FAST minus optical offsets are 7.85 arcsec west and 7.24 north. Rounding and reversing these gave the fixed trial.
* The [WALLABY](https://wallaby-survey.org/data/) pilot DR1 and PDR2 source catalogs from CASDA contain 4,165 rows in total. We keep the last record for identical right ascension, declination and frequency, preferring PDR2, leaving 2,824 rows. Optical velocity in km/s is 299792.458 times (1420405751.79 / observed frequency in Hz − 1).
* We require exactly one eligible counterpart in each direction when comparing FAST with ASKAP, DESI or SDSS, separately. We first use 180 arcsec and 100 km/s. The tighter 90 arcsec and 50 km/s ASKAP test recomputes uniqueness. No translation changes the selected pairs. For chance controls, displace the FAST catalog by ±15 arcmin east along a parallel at fixed velocity and rerun matching. Field clustering precludes interpreting the displaced counts as exact false-match rates.
* As a subsequent check we used 56 sources from Partík et al., [WAVES South Table A1](https://vizier.cds.unistra.fr/viz-bin/VizieR?-source=J/A+A/713/A284), with the same broad gate and uniqueness rule. The 48 FAST pairs in waves.csv share no FAST IDs with the ASKAP test. The reference coordinates and velocity in this file come from WAVES. Both WAVES and ALFALFA used Arecibo. The 27 pairs with different ALFALFA positions can overlap the training sample. This check is exploratory.
* The optical checks use 410,355 [DESI DR1](https://data.desi.lbl.gov/doc/releases/dr1/) primary galaxy redshifts with ZWARN zero and DELTACHI2 above 40, −16° to 68° declination and 0 ≤ z < 0.07, using mean fiber coordinates. We also use 499,038 [SDSS DR18](https://www.sdss.org/dr18/) SpecObj galaxies with zWarning zero and −0.015 ≤ z ≤ 0.12. Optical velocity is cz. These surveys overlap. DR2 used both optical catalogs in extraction, so neither is independent ground truth.
* After inspecting the optical distributions, we split the sample by the presence of a unique optical match within one arcsec in either catalog. We also paired the equal- and different-coordinate groups by WALLABY field and FAST signal-to-noise ratio, using linear assignment without replacement to maximize pair count then minimize absolute log ratios. Limits of 1.10, 1.25 and 1.50 apply in either direction. This check leaves differences in morphology, extent and sky location uncontrolled. Counts for several illustrative matching radii are exploratory.

## Output definitions

askap.csv and strict.csv give the broad and tight pairs. Coordinates are degrees, velocities km/s and separations arcsec. The reference columns are from ASKAP. The signed velocity difference v is reference minus FAST. East and north offsets are FAST minus reference, including the cosine of FAST declination. Translated is separation after adding (+8, −7) arcsec on the tangent plane. c1, c2, c3 use (+8, +7), (−8, +7), (−8, −7). The variable clear excludes any Arecibo neighbor within 360 arcsec and 300 km/s. DR1 flags a [FASHI DR1](https://arxiv.org/abs/2312.06097) association within the initial gate. The near_opt flag appears in the broad table. near_optical_ids.csv lists the 14,585 FAST IDs within one arcsec in either optical test. This is a list of close associations, not a classification of extraction methods.

summaries.csv gives counts and medians. The labels Same, Distinct and Unpaired refer to the FAST versus Arecibo H I position comparison. Values le1, le30 and le60 count pairs within those arcsecond radii. The optical annulus is from one to √2 arcsec, with the same nominal area as the inner circle. Neither optical selection nor aperture geometry exactly reproduces the DR2 survey paper.

These data come from FAST, Arecibo, WAVES South via CDS VizieR, the Australian SKA Pathfinder operated by CSIRO, WALLABY through CASDA, DESI via NOIRLab Astro Data Lab and SDSS via SkyServer. The measurements concern relative catalog positions. No pointing error, change to individual coordinates or claim of first priority follows.

## Reproduce the new graphics

Run `python positions.py` in a working copy for the three offset maps. Each segment runs from the east and north offsets in askap.csv to the trial coordinates, plotted in a tangent plane. The counts and medians use the full table, including points beyond the central 168 arcsec square.

Run `python positions.py . --gif` to retrieve the two optical fields and render the coordinate comparison in WebP and GIF. We chose FASHI 20260117401 and 20260123993 to illustrate improvement and worsening. The marker positions are projected through each image's world coordinate system. The script checks both initial and trial angular separations against the table to within 0.05 arcsec. The optical images remain fixed through the animation.

The optical fields come from the [DESI Legacy Imaging Surveys DR10](https://www.legacysurvey.org/dr10/) viewer, using the g, r and z coadds. The optical images provide sky context only. They do not enter any test statistic. The script records the FITS URLs and SHA-256 values, smooths each band by 0.88 pixels and uses an asinh stretch with z, r, g mapped to red, green, blue. North is up and east is left. The imaging was obtained at the Blanco telescope at CTIO with DECam. See the [Legacy Surveys acknowledgments and data credits](https://www.legacysurvey.org/acknowledgment/).
