# J1812-1926: code and tables
Quick check: `python3 check.py` (standard library).

Full run needs numpy, scipy, pandas and astropy. Download the cutouts in `ztf_urls.txt` to `cut/`, and those in `neowise_urls.txt` to `wcut/` (w1) and `wcut2/` (w2), keeping the file names. Save the Pan-STARRS DR2 stack catalogue within 0.032 degrees as `dl/ps1f.csv` (MAST API), and the AllWISE catalogue within 75 arcsec as `dl/aw.tsv` (RA, Dec, W1, W2, tab separated).

- `ztf_stack.py zg` / `zr`: yearly stacks and fits at fixed positions.
- `neowise_difference.py wcut` / `wcut2`: visit medians minus the mean of all visits.
- `neowise_controls.py`: the same measurement on catalogued field stars, and the flux scale.

`neowise.csv`: Vega fluxes, zero point 22.5, relative to the 2018-2021 mean. The errors are noise only. The flux scale is rough: see `neowise_scale.py`, which gives a W1 drop of 0.76 to 1.13 times the Spitzer flux for different calibration stars. `ps1.csv`: magnitudes, field-star offsets and change relative to normal (d). The scripts are as used, not a polished package.
