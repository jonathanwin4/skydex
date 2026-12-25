# Checking extreme Gaia DR4 velocities

Wentao Li (@VictorLiwentao), with AI assistance from GPT-6.3 Astra (OpenAI).

## Reproduce the measurements

From this directory, run `python reproduce.py` for the catalog comparison and speed screen, then `python figure.py` for the plot. Both work offline. Tests used Python 3.12.14, NumPy 2.3.5, pandas 2.2.3, SciPy 1.17.0, Astropy 8.0.3, Matplotlib 3.10.8 and Requests 2.34.2. A rate row gives total, discrepant count and marginal 95% Wilson limits. Two-sided Fisher tests are descriptive. Multiple cuts, shared footprints and instrumental systematics preclude a simple interpretation as global false-alarm probabilities.

To repeat the three illustrative line checks, `python lines.py` downloads nine public DR11 spectra and replaces lines.csv. Each row gives observation ID, header MJD, Balmer line, usable pixel count, fitted velocity, depth and Gaussian width. The model fits an absorption profile plus a linear continuum to masked, heliocentric vacuum spectra. Five starting velocities span −900 to +900 km/s. These are coarse checks on the same LAMOST observations that yielded the catalog values. They can distinguish gross discrepancies without delivering precise systemic velocities.

For a full rebuild, copy fetch.py into an empty directory and run `python fetch.py` there. The script uses the ESA Gaia Archive, VizieR and LAMOST. It caches public files locally and writes the three comparisons tables and counts.json. Allow for large network transfers. If ESA times out, retry the failed job after removing its cached .url file. Check row counts before using a new reduction. A partial LAMOST download requires a new download. The archive source-ID batches and fields are explicit in the query. Selection on file order presumes the DR11 v1.0 order served on 24 December 2026.

## Sample and split

The original search required independent support for a candidate faster than 600 km/s in the Galactocentric frame. A preliminary 50,000-row capped Gaia query and a reverse APOGEE search motivated this Gaia-selected audit. The capped table never enters the final join. Five complete source-ID intervals available when we fixed the split cover 26/64 of the numeric range, with uneven sky coverage. Archive timeouts precluded an all-sky analysis. Additional Gaia intervals outside the fixed sample do not enter the statistics.

The absolute Gaia radial velocity cut of 400 km/s, score ceiling 0.05 and discrepancy threshold of 100 km/s preceded the first Gaia-led match. We chose the expected signal-to-noise split of 3 after examining the first sample. We recorded the split locally before testing the next two million LAMOST rows. We then extended it unchanged to all remaining rows. The split was never externally preregistered.

* Stage 0 includes APOGEE DR17, GALAH DR3 and LAMOST DR11 low-resolution stellar file rows 1–2,000,000.
* Stage 1 uses rows 2,000,001–4,000,000. Stage 2 uses rows 4,000,001–7,774,147. Each contributes only previously unseen Gaia sources. The samples share selection effects and sky coverage.
* Ground velocity errors must be positive and below 10 km/s. APOGEE also requires FlRV = 0 and SNR > 20. GALAH requires redflag = 0. LAMOST requires snrr > 20 and |RV| < 3,000 km/s. counts.json gives usable ground rows before matching.
* Match each ground row to the nearest selected Gaia source. Propagate Gaia J2017.5 linearly to J2000 for APOGEE (2 arcsec), to J2015.5 for GALAH (1 arcsec) and use the supplied positions for LAMOST (1 arcsec). Missing motion is treated as zero. High proper motions can be missed. Repeat with ground declination increased by 30 arcsec to estimate chance overlap. This control misses physical blends.
* Keep the lowest quoted ground velocity error per source within its earliest stage. Ties use observation ID. Later observations of earlier sources inform only repeat checks. Exclude missing scores from the low-score sample. A difference above 100 km/s is the endpoint. It does not identify which measurement is in error.

## Column key and sensitivity tests

Each comparisons file includes all matched observations before deduplication. Read source_id and ob as strings. hold is the stage, shift and sep are in arcseconds. same_ID compares the supplied ground-catalog Gaia identifier numerically to the DR4 identifier. IDs can change between releases. v and e are ground velocity and uncertainty in km/s. Gmag, SNR, Nvis, s_HRV and mjd are available ground metadata. Remaining fields come from Gaia DR4. ra and dec are degrees, parallax, ep and bias are in mas, pmra and pmdec in mas/year, g is the G magnitude, sn is rv_expected_sig_to_noise and score is rv_single_outlier_probability. rv and erv are Gaia velocity and uncertainty in km/s, nrv the number of transits and bad the unreliable_astrometry flag. CSV floating-point values are stored to nine significant digits. LAMOST velocities and errors pass through float32.

The tight check requires matching numerical identifiers, separation below 0.5 arcsec, RUWE below 1.4, neither unreliable astrometry nor a blend flag, at least ten Gaia RV transits and Gaia RV error below 30 km/s. The repeat subset requires a ground range below 20 km/s and either two dates, two surveys or multiple APOGEE visits with scatter below 10 km/s. The comparison includes alternative expected signal-to-noise thresholds of 5 and 10.

For the speed screen we require the same Gaia quality criteria without the tight separation or identifier cuts, velocity agreement within the larger of 20 km/s and three combined standard errors, available motion and parallax minus tentative bias above five reported errors. Missing bias is set to zero. We transform the inverse corrected parallax and ground velocity with Astropy's default Galactocentric frame. A second diagnostic increases parallax by twice the sum of 1.2 times the reported error and 0.03 mas. This is a stress test. Neither calculation models distance posteriors or escape probabilities.

## Data and credit

This work has made use of data from the European Space Agency mission [Gaia](https://www.cosmos.esa.int/gaia), processed by the Gaia Data Processing and Analysis Consortium (DPAC). Funding for DPAC has been provided by national institutions, in particular the institutions participating in the Gaia Multilateral Agreement. See the [DR4 data model](https://gea.esac.esa.int/archive/documentation/GDR4/Gaia_archive/chap_datamodel/sec_dm_main_source_catalogue/ssec_dm_gaia_source.html#gaia_source-rv_single_outlier_probability).

Guoshoujing Telescope (the Large Sky Area Multi-Object Fiber Spectroscopic Telescope, LAMOST) is a National Major Scientific Project built by the Chinese Academy of Sciences. Funding for the project has been provided by the National Development and Reform Commission. LAMOST is operated and managed by the National Astronomical Observatories, Chinese Academy of Sciences. See [DR11 v1.0](https://www.lamost.org/dr11/v1.0/catalogue).

We thank SDSS-IV/APOGEE, GALAH and the VizieR catalogue access tool, CDS, Strasbourg, France. See [APOGEE DR17](https://vizier.cds.unistra.fr/viz-bin/VizieR?-source=III/286), Abdurro'uf et al. 2022, ApJS 259, 35, and [GALAH DR3](https://vizier.cds.unistra.fr/viz-bin/VizieR?-source=J/MNRAS/506/150), Buder et al. 2021, MNRAS 506, 150.

## Displaying the spectra

Run `python3 presentation.py --gif` in the code directory with NumPy, pandas, SciPy, matplotlib, Astropy, Pillow and requests. Omit the flag for WebP alone. The script verifies the downloaded Legacy Surveys DR10 FITS fields and the nine LAMOST DR11 coadds by digest. It checks the pixel counts against lines.csv. Wavelengths are heliocentric and in vacuum. The velocity coordinate is c times the fractional wavelength offset from the line centre in lines.py. The two fields are centred at the matched coordinates for observation IDs 184401168 and 140807178. Only the spectra and tabulated survey measurements enter the comparison.
