# S5-HVS1: files

`verify.py` needs only Python 3 and runs from any folder in a few seconds. `fit_vsini.py` needs numpy, scipy, astropy and the public PHOENIX model files; `make_figure.py` needs numpy and matplotlib.

| File | What it is |
|---|---|
| `verify.py` | Recomputes the quoted numbers from the tables here. Exit code 0 if all agree |
| `spectrum.csv` | The star's spectrum around the three calcium lines, three exposures, 1,132 pixels, with model stars at 14 speeds |
| `fit_vsini.py` | The main fit: gives 37.5 km/s, 1 sigma 33.8 to 41.8 |
| `fit_results.csv` | V sin i from every variant of the fit, also those that ran to high speeds, and two control stars |
| `recovery_test.csv` | Speeds planted in the star's own spectrum and what came back |
| `arc_line_widths.csv` | Width of 22 lamp lines in the star's fibre: the blur of the instrument |
| `gaia_points.csv` | Gaia DR4 G-band light, percent from the median; `used` = 0 marks seven points with large errors or offsets |
| `tess_points.csv` | TESS light at the star's place, one-hour averages, slow trends and sky removed; `cos_term` and `sin_term` are the 1.3598-day wave after the same removal |
| `tess_sectors.csv` | The cycle in each TESS sector: part in phase with the joint Gaia and TESS fit, part a quarter cycle off, error |
| `line_points.csv`, `line_curves.csv` | What the figure shows of the control star AC Gru, one calcium line |
| `make_figure.py` | Draws the figure; averages the three lines of S5-HVS1 from `spectrum.csv` |
| `results.json` | The quoted numbers, what is not recomputed here, and values taken from others |
| `searches.json` | Catalogue, archive and literature searches |

Conventions
- `spectrum.csv`: `wave_air` is the observed wavelength in air (angstrom). `speed_kms` is measured from the line at rest, so the star's own 1,011 km/s (1,016 after correcting for Earth's motion) is still in it. Flux and error are divided by the median beside each line. The columns `model_0` to `model_120` hold the best model star at each speed (9630 K, log g 4.23, calcium strength and velocity refitted), blurred by the instrument, before the background is multiplied in.
- Rest wavelengths in vacuum: 8500.35, 8544.44 and 8664.52 angstrom.
- The blur of the instrument is 1.27 pixels (sigma) in the lamp lines and 1.24 to 1.34 in clean sky lines of the same exposures, about 11 km/s.
- The error of 6 km/s is the scatter of the planted 40 km/s. The chi-square curve alone gives 4 km/s.
- "At most about 60 km/s": the 3 sigma limits are 53 km/s with model stars and, without them, 56 (hydrogen lines fitted alongside) or 67 (quartic background). Of 60 planted stars at 60 km/s, one came back at 37.5 or lower.
- The model columns are derived from PHOENIX spectra (Husser et al. 2013, arXiv:1303.5632): mixed, blurred and resampled. Cite that paper when you use them. The AAT spectra need the credit line given in the entry.
- The calcium strength of the best model lies above the richest PHOENIX model (+0.5) and is extrapolated.
- The fits to the control stars are rough: both sit at the coolest model used, 7000 K, and AC Gru has a chi-square of 1.7 per pixel.
- Light: phase 0 is MJD 57936.875 (barycentric), period 1.359817 days. Percentages are half of the full swing.
- AAT frames: runs 23 (lamp), 24 (flat) and 25 to 27 (star) of 1 August 2018, red arm, fibre 145 for the star, 238 for AC Gru.
