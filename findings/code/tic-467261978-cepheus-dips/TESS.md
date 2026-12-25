# TESS timing check for TIC 467261978

At the fitted times of minimum light, 689 of 723 usable cycles show a positive flux deficit. Moving the comparison forward by a quarter of the dip spacing gives 347 of 720. Median deficits are positive in all 13 sectors at the predicted times. These counts describe the observations. The clock was fitted on TESS data, and nearby cycles can share noise. The counts cannot establish a false-alarm probability or identify which star fades.

## Reproduce from MAST

Use Python 3 with NumPy and Astropy. From the folder containing the script, run the following command. It requests about 140 MB of [TESSCut](https://mast.stsci.edu/tesscut/docs/) ZIP files in total and saves one ZIP per sector. Omit `--fetch` to use an existing download. Choose a fresh filename for `--events`.

```sh
python3 tess_check.py cutouts --fetch --events new_events.csv > new_sectors.csv
```

The samples used here were retrieved on 23 December 2026. The numerical check used the TIME, QUALITY and FLUX values from those cutouts. The command above supplies a download and FITS-reading recipe for the same inputs. The public data service can reprocess images.

For a manual download, use [this sector 15 request](https://mast.stsci.edu/tesscut/api/v0.1/astrocut?ra=307.79754638671875&dec=60.5964241027832&sector=15&x=11&y=11&units=px) and save it as `cutouts/s15.zip`. Set the sector number, dimensions and corresponding filename for each row group.

| Sector numbers | x and y, pixels |
| --- | ---: |
| 15, 24, 55, 76, 83 | 11 |
| 16, 17, 56, 57, 75, 77, 82, 84 | 7 |

The field center is the ZTF catalog position, 307.79754638671875°, +60.5964241027832°. In sector 41 the position falls in readout columns outside the science area.

## Measurement

Keep finite quality-zero images and use the central 7 × 7 pixels of every cutout. Take the median sky more than 2.3 pixels from (3.5, 3.5) in zero-based coordinates and a Gaussian aperture of width 0.85 pixel. Positive depth means less flux near the predicted minimum. Reject extreme sky or aperture measurements beyond ten median absolute deviations scaled by 1.4826.

Use the fitted dip spacing 0.4199259637661 day and even-indexed reference minimum HMJD UTC 59000.19413089. The extra digits specify the fit for replay. This quick test uses TIME + 56999.5 − 69.184/86400 as an approximate date for placing broad windows. It omits direction-dependent timing corrections. It should not be used to measure precise eclipse times. In a sensitivity check replacing these times with target-specific heliocentric values, the count changed by one to 688 of 723.

For each cycle, compare the mean flux within 0.038 cycle of minimum to the equally weighted means of two flanking windows, 0.11–0.18 cycle from minimum on either side. All three windows need at least one sample. The control adds 0.25 cycle to the predicted times, using the same cuts. It reuses some exposures.

- **tess_events.csv** lists each usable cycle and its deficit in aperture-weighted electrons per second. A shift of zero is the primary test. A shift of 0.25 is the control.
- **tess_sectors.csv** lists each sector’s counts and medians. Odd and even medians refer to the integer dip index, with the reference minimum numbered zero. Odd medians exceed even medians in 9 of 13 sectors. This descriptive split alone cannot establish an orbital period.

The measurements use NASA TESS mission full-frame images processed by the Science Processing Operations Center and accessed at the Mikulski Archive for Space Telescopes at STScI. Cutout service credit goes to [Brasseur et al. (2019), Astrocut](https://ui.adsabs.harvard.edu/abs/2019ascl.soft05007B/abstract).
