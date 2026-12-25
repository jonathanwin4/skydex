# Data and checks for the as09c2b follow-up

James Mifflin first linked the 17 ITF positions in case K. MLJ01 is our local name for that linkage. We matched the exact MPC80 lines against the parent ITF file on 22 December 2026. The five labels are as09c2b, K705608, K1054c1, j1c126b and j2075c3. The 17 observations occupy eight nights. The original ITF astrometry remains credited to the observing teams. The original report, including the WFI stack, is at https://skydex.org/jupiter-itf-2011-2026.

## Reproduce

In a checkout of macrogrants/skydex, run the following from the repository root. Python 3.10 or later suffices for the first command. The other commands use NumPy, SciPy, Astropy with its bundled IERS tables, jplephem and Matplotlib.

    python3 findings/followups/jupiter-itf-2011-2026/code/as09c2b-cfht-decam/audit.py
    python3 findings/followups/jupiter-itf-2011-2026/code/as09c2b-cfht-decam/project.py --kernel de440s.bsp
    python3 findings/followups/jupiter-itf-2011-2026/code/as09c2b-cfht-decam/figure.py

The first command checks membership, motion, selection sensitivity and prediction errors on saved data. The second propagates the parent's published orbit without fitting, using [JPL DE440s](https://ssd.jpl.nasa.gov/ftp/eph/planets/bsp/de440s.bsp) with SHA-256 c1c7feeab882263fc493a9d5a5b2ddd71b54826cdf65d8d17a76126b260a49f2. Use --step 0.25 for a finer ephemeris grid and --out new.csv for separate results. The figure uses case-k.csv. Neither the camera reductions nor the alternative orbit fits are re-run by these commands. Source and control images, frame identifiers, timestamps, observing programmes, links to the archive cutouts and full recorded solutions are provided for independent remeasurement.

## February 2003 triptych

Save the first three CADC cutouts linked in frames.csv as 691381p.fits, 691385p.fits and 691391p.fits in a directory named cutouts. Rebuild the image with Astropy, NumPy, SciPy, Matplotlib and Pillow with WebP support.

    python3 findings/followups/jupiter-itf-2011-2026/code/as09c2b-cfht-decam/cfht.py cutouts --out cfht.webp

The script checks the archived file digest. CADC may rewrite the packaging date in the first FITS card. If the full digest differs, a second digest permits just that timestamp to vary (zero-based byte interval [44,72) in a Java FITS SIMPLE card). All pixels and the rest of the header must match. Each exposure midpoint from MJD-OBS and EXPTIME must agree with the listed UTC to within 2 ms.

The header WCS alone has a large field offset. The field-star solution uses Pan-STARRS1 and four Gaia ties per exposure. The coefficients in cfht-plates.csv map the zero-based WCS coordinates to the detector with x′ = x + offset_x + x dx_dx + y dx_dy and y′ = y + offset_y + x dy_dx + y dy_dy. The code checks the measured pixel coordinates against the recorded centroids. The three frames use one fixed sky grid, north up and east left. A Gaussian with σ = 1.7 detector pixels smooths each image for display. The display limits span −1.6 to +5.3 robust local noise units above the median. No coaddition or motion shift is applied. Gold arcs of radius 1.4″ locate the fixed K forecast. The radius is a visual marker. The PSF signal-to-noise ratios and astrometry come from the individual unsmoothed exposures.

On 24 February the measured displacement was 8.0736″ versus 8.1453″ from the published K orbit. Subtracting the first measured-minus-predicted vector from the last gives a 0.1642″ discrepancy. For the first two frames alone these numbers are 3.4502″, 3.4975″ and 0.1122″. The separate motion.csv uses the local 17-position orbit.

## Selection sensitivity and withheld seasons

The main measurement log covers 72 frames on 20 UTC dates. Search used a ±2″ square around the local forecast to find a common moving peak per night. Within each image the PSF centroid could move ±0.85″ per axis from that peak. There was no term pulling it towards the ephemeris. The accepted sample includes a cut of 0.60″ from the common peak. A night's positions can share errors.

Apply the S/N cuts to the retained frames using the unrounded selection.csv values before counting positions by UTC date. The RMS below is per exposure relative to the same fixed K orbit throughout.

| Selection | Positions | Nights | Radial RMS |
|---|---:|---:|---:|
| Adopted | 33 | 11 | 0.481″ |
| S/N ≥ 3 | 29 | 11 | 0.484″ |
| S/N ≥ 3.5 and at least two per night | 19 | 6 | 0.499″ |

The following tests compare predictions of each omitted ITF season with and without the archive measurements. Both fits omit the same group. The resolved model includes Jupiter’s J2 and J4 and the four Galilean moons. Values are radial RMS in arcseconds.

| Omitted season | Count | Point mass, ITF | Point mass, extended | Resolved, ITF | Resolved, extended |
|---|---:|---:|---:|---:|---:|
| 2011 | 5 | 0.373 | 0.539 | 0.490 | 0.696 |
| 2022 | 8 | 0.333 | 0.341 | 1.237 | 0.220 |
| 2024 | 2 | 0.195 | 0.331 | 0.309 | 0.427 |
| 2025 | 2 | 0.213 | 0.289 | 0.410 | 0.470 |
| Pooled by position | 17 | 0.321 | 0.404 | 0.907 | 0.461 |

The resolved model's pooled gain comes from the 2022 group alone. The point-mass errors increased for all four groups. The original ITF solution informed the archival selection, so holding out a season at refit time cannot remove that dependence. Neither comparison establishes a general gain in forecast accuracy.

## What the columns mean

* case-k.csv stores observed minus computed offsets in arcseconds against the fixed K state. The 17 original positions control the propagation, 33 additions test it and one tentative exposure is reported separately. UTC MJD and station distinguish repeated labels. The inputs in the parent folder are observations.csv and orbits.json. On our system the largest difference from the 17 published residual vectors was under 0.00001 arcsec. Halving the Hermite spacing from 0.5 to 0.25 day changed the recorded offsets by less than 0.000001 arcsec. This is numerical agreement only.
* The code independently implements the effective Jupiter quadrupole prescription and constants in [Mifflin's model](https://github.com/JM12344321/ObjectStorage/blob/52dbaded9e9de8badd140265c974fad95f74c30bba1229105b900c6edbbae836/refit.py). It integrates the published Jupiter-centred ICRF state at MJD 59845.655906228494 TDB under the Sun and eight planet systems, with topocentric observers constructed from MPC observatory parallax constants, Earth orientation and DE440s. Iteration accounts for the one-way light time. The state is fixed throughout.
* additions.csv contains one measured position per exposure, UTC midpoint, RA and Dec in degrees, uncertainties used in the local fit, residuals before and after inclusion, photometry, reference-star counts and individual PSF scores. Row numbers refer to the combined 50-position series. The trkSub entries here are local labels. The columns itf_only refer to our 17-point solution. The K prediction is in case-k.csv. Both fits started from the same ITF observations. They differ in force model and handling of the astrometry. Residual statistics are radial RMS per position. The weights and formal covariance describe a selected branch.
* frames.csv contains the 33 science images and five additional comparisons. comparison-fields.csv identifies the comparison displayed for each target and additional stationary-sky tests. Use the [illustrated report](https://sso.fullnode.pro/n-sats/mlj01/MLJ01_report.pdf) for image orientation, markers and cutouts. The amber rings denote our local ITF forecast. The new K comparison uses a different forecast. The displayed data are linked by exposure ID. Four DECam images from 2022 already under K705608 were excluded from the additions.
* selection.csv records the 72 measured frames of the main search. The 39 reserve measurements were omitted. The nights with marginal groups appear in excluded-nights.csv. These are records of the search decisions. They are not upper limits on flux. We searched near the ITF prediction for a common moving peak, then fitted a stellar PSF and a free position with a local sky gradient in each frame. The selected region and initial peak constrain the search. Tests on images selected this way are retrospective. The main trial retained at least two qualifying measurements per night, with individual PSF scores at least 2.7, stable interior centroids, small background residuals and checks on same-sky and difference images. Screening choices were developed on this case.
* motion.csv records end-to-end motion on the 11 nights. The per-night vector mismatch differs from the difference between two lengths. The six 26 March 2017 positions give a displacement of 39.00 arcsec over 134.9 min versus 39.10 arcsec predicted locally. The vector mismatch is 0.24 arcsec. weak-checks.csv removes individual uncertain measurements. Four PSF scores are below 3. The starting peak for the series containing 692059o is sensitive to its omission. The remaining 49 positions predict it within 0.205 arcsec.
* Local fits used PyRoOrb 0.9.4 with ASSIST and DE440, six heliocentric state components, light time, EFCC18 on the ITF input, per-axis weight floors and a cap on nightly weight. Reproduce this branch with the 17-point seed in fits.json or the [interactive fit](https://sso.fullnode.pro/orbit-fit/n-sats/mlj01). Unseeded fits can reach another solution. The full-precision recorded fit has radial RMS 0.3041 arcsec and maximum residual 0.7264 arcsec. Values from a rounded MPC80 replay may differ. The local period is osculating at a different epoch from Mifflin's.
* local-residuals.csv covers all 50 positions. withheld.csv contains refits that exclude one night, season or station at a time. Here a season starts after a gap longer than 140 days. matched-tests.csv compares the same held-out groups of the original 17 positions with and without the additional 33. The third branch retains 19 stricter additions, using at least two measurements at S/N of 3.5 or above per night. In fits.json, resolved_dynamics repeats the matched tests with Jupiter J2 and J4 and four resolved Galilean moons. The pooled comparisons weight each omitted position once. The 50-point in-sample RMS for that model is 0.315 arcsec. These checks do not quantify the probability of a false association.
* wfi-frames.csv lists 16 frames from 22 May 2009 in ESO programme 083.A-9203(A). This is also the programme and epoch of Mifflin's motion test. Matching frame count and mean time do not establish individual image membership in his reduction. We count the two analyses as overlapping. wfi-controls.csv and wfi-subtractions.csv give rate, split and displaced-track checks. A control grid translated the track by multiples of 2.5 arcsec out to 20 arcsec, avoiding the central 5 arcsec. Shared pixels and reference images correlate the scores. None of these 16 frames enters the fit.
* tentative.csv gives the isolated DECam exposure 1026168 from 17 August 2021, including its measured centroid. The original ITF prediction is pred_ra and pred_dec. The separation from the 50-position solution is diff_from_joint. The i magnitude uncertainty is random only. single-checks.csv includes two comparison fields. Using only reference 1134876 gives a difference score of 3.35. Adding 1026572 gives 2.67, equalled or exceeded by two of 276 offset controls. Exposure 734877 on 13 April 2018 scores only 1.60 after subtraction and is also excluded. [See both images](https://sso.fullnode.pro/n-sats/mlj01/DECam-checks.png).
* The 19 MegaCam measurements are on an approximate Pan-STARRS r scale. DECam VR values use NSC DR2 reference photometry. The two passbands differ. Centroid uncertainty, field calibration, selection and shared systematics matter especially for the four low-S/N frames. Use the CSV flags before inferring variability or size.

## Remaining leads and limits

* subaru-fields.csv uses the positions of contemporaneous observations as a proxy for HSC coverage. The pair from 2 December 2024 is already in the ITF set. HSCA34399400 and HSCA34400200 from 3 December merit checking against the actual detector geometry. The two 24 February 2017 pointings HSCA10352200 and HSCA10355400 have weaker coverage evidence. No HSC pixel detection is claimed.
* depth.csv records sample sky depths in 2019 and later. The 2019 r samples reach about 21.4 and 22.2, well short of the predicted 24.4 and 24.9. The sample magnitude column is a brightness proxy. Use tentative.csv for the measured 2021 i estimate. The short WFI series on 24 May 2009 reached only about 22.1 to 22.2 per frame.
* rubin-cut.json covers a limited local sample of 600,967 detections at 689 epochs. No match appeared within 30 arcsec. This does not cover all Rubin pixels. The closest usable pointing centres in our HST and GMOS metadata screens were 3.25 and 5.01 arcmin away respectively. We did not use missing coverage or a missed forecast to reject the candidate.

## Credit

Original linkage and published K solution by James Mifflin. Archive measurement and follow-up analysis by Anton Sibilev with OpenAI Codex. The imaging is from the original observing teams at CFHT/MegaCam through CADC, Blanco/DECam at CTIO through NSF NOIRLab, and WFI at the MPG/ESO 2.2 m telescope at La Silla. See the observer and programme columns of frames.csv, the [credits](https://sso.fullnode.pro/n-sats/#sources) and individual source records. We thank the Indigenous Hawaiian community for the privilege of observing from Maunakea. Candidate labels remain informal.
