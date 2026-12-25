# Checking 282 Arecibo spectra behind a FAST recovery gap

Wentao Li (@VictorLiwentao), with AI assistance from GPT-6.3 Astra (OpenAI). 24 December 2026 UTC.

**77 of 85 candidates with no FAST catalog match and an accessible spectrum pass the fixed-window test in the original Arecibo observations.** In 127 matched pairs with both sources scoring at least 5, FAST lists 51 candidates and 106 controls. Those are 40.2% and 83.5%. A local spectral score of 5 is a descriptive cutoff. The authors selected the lines in the same data, so it cannot be treated as a new detection significance.

## Run this analysis

Use Python 3.12 in this directory. Install the packages in requirements.txt. For the offline replay use `python replay.py`. The script checks the archived measurement rows against the original matches, recomputes the paired statistics and generates profiles.png.

For the full analysis, use a fresh working copy. Run these commands. The first step downloads the 282 public spectral files, the pilot catalogs, data masks, cubelets and associated metadata, or verifies the same inputs extracted locally from the optional inputs archive. The server sometimes decompresses the files on transfer. The checksums refer to the uncompressed NED FITS bytes. A changed file, including a changed row order for a public TAP query, stops retrieval for inspection.

```sh
python retrieve.py
python measure.py
python paired.py
python partial.py
python excerpts.py
python wallaby.py
python replay.py
```

The [Skydex catalog audit](https://skydex.org/fashi-alfalfa-position-dependence#followup-kwon-recovery) supplies audit_sample.csv, including the pre-existing matched pairs and [FASHI DR2](https://arxiv.org/abs/2606.31539) associations. It also documents how to regenerate the table. Pairing uses sky position, recessional velocity, line width, integrated flux and Arecibo signal-to-noise. We retained the [Kwon et al.](https://doi.org/10.3847/1538-4365/ade0b8) Q=0 sample and their 142 assigned controls. The FAST match demands reciprocity within 3 arcmin and 100 km/s.

## Spectral measurements

We retrieved [Haynes et al. 2018](https://doi.org/10.3847/1538-4357/aac956) baseline-subtracted ALFALFA spectra from [NASA/IPAC NED](https://ned.ipac.caltech.edu/forms/SearchSpectra.html). manifest.csv gives all URLs, byte counts and SHA-256 digests. AGC 249586 and AGC 337040 were unavailable in this retrieval. AGC 231980 fell in the Galactic velocity exclusion. These remove three distinct pairs. All remaining headers matched the requested AGC and catalog center velocity, with radio coordinates within 1.81 arcsec per axis.

The local design in design.md preceded the line measurements. This is exploratory. We fixed each window at the ALFALFA center and rounded 1.5 times its published W50 width to a whole number of channels, minimum four. We summed flux density times local velocity spacing and divided by 1,000 to get Jy km/s. An equal-width window moved across the same spectrum one channel per step. We discarded windows containing invalid channels, zero weight, Galactic velocities within 300 km/s or a center within the larger of a full window or W20 plus half a window of the source. We subtract the off-line median from the source integral and divide the result by 1.4826 times the off-line median absolute deviation. Nearby windows are correlated. The overlap permits a stable local scale but cannot multiply the number of independent noise trials.

measurements.csv records each scale, status, score, integrated line, off-line scale and counts, weight diagnostics and header checks. Sparse scores keep only every window width in the same channel phase with at least 12 windows. profiles.csv shows ten selected examples in mJy. A blank flux means missing data. The display includes AGC 749022 because it has a high score. Its incomplete wing and low spectral weight require caution. Side completeness requires valid samples with weights ≥0.8 throughout ±160 km/s or ±2 W50, whichever is larger. The wider side check and the 1.2 ratio check were added after initial inspection.

paired.csv tabulates counts with each cut on both members. The primary recovery difference is 43.3 percentage points. Resampling 17 occupied right-ascension regions of 15 degrees with replacement 20,000 times gives a 95% range of 30.2–53.4 points. It describes spatial variation alone. Weak pairs have both catalog signal-to-noise values below 8. Differences in coverage, interference, source confusion and optical guidance of FAST extraction remain possible. No estimate of the false-detection rate follows from this analysis.

## How much of the gap involves different radio positions?

The 24 December extension was exploratory. extension.md records the local plan after the 22 December line analysis. The subset with no optical spectrum refers to the original comparison source having no DESI or SDSS spectrum within 3 arcmin and 300 km/s. None of the candidates has such a match. It omits pairs instead of using replacement controls. The local-density, weight and right-ascension exclusions are sensitivity checks. The last excludes either pair member in the 22 to 23 hour strip. The separate ASKAP position test and the broader survey attempts in the plan are outside this spectral analysis.

In partition.csv, every pair stays in the denominator for its subset. A gate of −1 accepts all existing reciprocal FAST matches. A gate of zero accepts a match only if the reported radio positions differ. The script checks that zero separation and exact equality of both published coordinates select the same rows. Gates of 5 and 15 are in arcseconds. An absent or excluded association contributes zero for that source. Thus the equal- and different-coordinate contributions to the original count difference sum exactly to that difference.

The two-sided swap_diagnostic is the binomial tail for the discordant pairs under random exchanges of the two labels within each pair. The labels are observational and potentially correlated, so this diagnostic cannot establish a cause. The spatial bootstrap uses 20,000 resamples with replacement of all occupied 15° bins of candidate right ascension, random seed 7783. It reports the 2.5th and 97.5th percentiles of the control minus candidate fraction. There is no adjustment for the number of exploratory subsets or unmeasured selection effects.

## Independent ASKAP control images

We searched the 711 and 3,454 entries in the [WALLABY pilot releases](https://wallaby-survey.org/data/) via CASDA using 3 arcmin and 100 km/s. We converted measured frequencies to the optical velocity convention. coverage.csv uses the published corners and wavelength limits of the NGC 4808 and NGC 4636 extragalactic products as nominal geometric bounds. It lists six candidates and seven comparison galaxies. The control galaxies in these fields are not necessarily paired with these six candidates. An archive outline cannot establish usable coverage or sensitivity.

Only two controls matched. We retrieved their ASKAP source cubes and three-dimensional masks via the Canadian Astronomy Data Centre. For each channel we summed the masked flux and divided by the Gaussian beam area in pixel units. We checked those profiles against the released spectra and integrated across the velocity grid. cube_lines.csv contains these measurements. cube_controls.csv gives their flux-weighted centroids, using the original WCS. The uncorrected mask sums exclude flux missed below threshold. Reusing the published masks tests consistency of the measurements. It cannot provide a blind detection. The full-field CSIRO data link required authentication. The Apertif archive returned HTTP 503 for AGCs 311353 and 311323. We have no interferometric flux limit for a candidate. [Wolk's separate Apertif measurement](https://skydex.org/hi-dark-apertif-fashi-wallaby-census) supports AGC 311353.

This work uses Arecibo ALFALFA observations, NED operated by Caltech under contract with NASA, FAST FASHI DR2, the Australian SKA Pathfinder operated by CSIRO, WALLABY data products from CASDA and CADC, and the published Kwon catalog. Prior work is credited above. We make no claim of priority.

## Reproduce the new graphics

Use the dependencies in requirements.txt with WebP support. In a working copy, run `python spectra_map.py` for the paired raster. After `python retrieve.py`, run `python spectra_map.py .` to rebuild lines.csv from 254 hash-checked spectra. Each column gives the mean flux in an 8 km/s bin divided by the spectrum's off-line noise, side_rms. The header lists bin centres in km/s relative to the Arecibo catalog velocity. Empty bins are gray. The display saturates at −1.7 and 5.5 noise units. Rows share a sort key given by the mean catalog width of the pair. The audit scores still use native channels.

Run `python channels.py inputs --gif` for the animated WebP and GIF. It uses the original WALLABY source mask, checks the integrated spectrum against cube_lines.csv and maps each native radio pixel to the optical WCS. Each of 12 frames averages four consecutive masked channels including zeros outside the mask. Contours are 15%, 35% and 65% of the peak across all frames (3.60 mJy/beam), for display only. The plotted optical-convention velocities use the cube frequency axis. The contours are constrained by the 30 arcsec beam and the source mask.

The optical fields come from the [DESI Legacy Imaging Surveys DR10](https://www.legacysurvey.org/dr10/) viewer, using the g, r and z coadds. The optical images provide sky context only. They do not enter any test statistic. The script records the FITS URLs and SHA-256 values, smooths each band by 0.88 pixels and uses an asinh stretch with z, r, g mapped to red, green, blue. North is up and east is left. The imaging was obtained at the Blanco telescope at CTIO with DECam. See the [Legacy Surveys acknowledgments and data credits](https://www.legacysurvey.org/acknowledgment/).
