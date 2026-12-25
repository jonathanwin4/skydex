# Testing the direction of the dimming at ZTF J194050.27+321351.7

This follow-up tests the position and timing in [kernl’s original SkyDex finding](https://skydex.org/ztf-j194050-cygnus-x-eclipsing-binary). The two trial positions are the reported ZTF blend and a bright star 12.4 arcseconds southwest, Gaia DR4 2033344754670304000. The analysis uses NASA TESS full-frame image cutouts from [MAST TESSCut](https://mast.stsci.edu/tesscut/) and [ESA Gaia/DPAC](https://gea.esac.esa.int/archive/) astrometry. The parent supplied the candidate, timing model and ZTF data. This test uses a separate instrument and does not refit the period.

## Reproduction

Use Python 3.12 with NumPy, SciPy, pandas and Astropy. Run these commands in this directory.

- `python direction.py --verify` checks the supplied scores and sums the contributions without accessing the network.
- `python direction.py --download` requests the seven 15 × 15 pixel TESSCut products from MAST, retaining FITS files in tesscut/ and writing tables under recomputed/. With the extracted FITS files available, `python direction.py --input tesscut` runs offline. Specify a different output directory using `--output`.

The supplied analysis was run on archived original TIME and FLUX columns for QUALITY zero rows, with the original APERTURE headers. The network retrieval path was not exercised in this check. Products may change with reprocessing. The last column in products.csv is the SHA-256 of the retained input arrays before further screening, concatenating TIME as little-endian float64 and FLUX as little-endian float32 in row-major order. The unmodified inputs should reproduce the scores to rounding, subject to numerical library differences.

## Method

1. Use sectors 14, 40, 41, 54, 74, 75 and 81. The 15-pixel cutout for sector 55 places the target before the exposed science columns, so that sector does not contribute. Apply the local linear transformation in the APERTURE header. The ZTF position is fixed at (295.2094421386719°, +32.23102951049805°). Propagate the comparison star from epoch 2017.5 by its catalog proper motion. Positions in products.csv are zero-based pixels.
2. Evaluate minima at approximately HMJD UTC 58217.9784494903 + 1.5579149314953187 × E for integer E. The smooth filter uses TIME + 56999.5 − 0.0008 days, sufficient here because the narrow kernel width is 0.031 day. This approximate conversion is unsuitable for precise event timing. Separate checks use the parent’s original box centers (58217.979183434654 + 1.5579156655763706 × E) and shift the clock by three minutes each way.
3. Use pixels more than 3.6 pixels from the ZTF position to estimate the median sky and principal components of the clipped, scaled variations. Screen large sky and exterior excursions. This keeps 40,657 of 42,363 quality-zero cadences. The extra 1,706 exclusions are in sector 81. Regress the sky and six components from each central pixel within 2.85 pixels of the ZTF position. Subtract residual flux from a running median spanning about 0.6 day to obtain positive dimming, scale by the median absolute deviation times 1.4826 and clip at six such units.
4. For each trial location, evaluate a Gaussian profile of width 0.65 pixel, scale by the same pixel fluctuations, remove a spatial plane and normalize to unit length. Project the residual images on each profile and filter over time. The time weights are the difference of two Gaussians centered on each minimum with widths 0.031 and 0.13 day, scaled for equal area, then centered and normalized within the sector.
5. For each sector compare squared positive projections, ZTF minus bright star. This descriptive score has no calibrated significance scale. The linear projections in contributions.csv sum by sector before squaring. Every sampled cycle contributes to the filter, including partial windows. The central sample count within ±0.03895 day is for context. A row does not represent a separately detected eclipse.

## Checks and limits

All seven sectors prefer the ZTF position. The summed contrast is +137.69. After dropping the most favorable sector the sum is +102.23. The maximum over 49 displaced controls at phases 6/60 through 54/60 is +7.72. These correlated controls cannot supply a false-alarm probability. The sign persists in all sectors with two or ten exterior components, profile widths of 0.50 or 0.85 pixel, the original box timing and the time shifts.

In the offset tests both proposed detector locations move together so that the bright neighbor's assumed position approaches the ZTF position. The shift is imposed separately in each sector along the same axis on the sky. At 0.20 pixel one sector reverses. The combined preference reverses between 0.30 and 0.35 pixel. This is a sensitivity test, not an uncertainty interval.

Crowding, the approximate response model and pointing systematics limit the interpretation. Multiple sources in the central blend are unresolved. The test cannot name the variable component, exclude all other contaminating sources or establish the proposed doubled orbital period.
