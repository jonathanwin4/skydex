# The light echo of SN 1987A in Hubble and Roman images

`python3 verify.py` recomputes the quoted numbers from the tables in this folder (standard library only). Radii are angular distances from SN 1987A (83.86662, -69.26975; Alp et al. 2018, ApJ 864, 174). Position angles run from true north through east.

## Data

- **Roman:** WFI level 3 images of commissioning programme 1089, "CAR-922: Gap Filling Opportunities 1". F062 was taken on 15 December 2026 from 23:32 UT, F158 on 16 December from 00:42 UT and F213 on 16 December from 01:34 UT. The patch lies in sky cells 082m68x42y36 and 082m68x43y36.
- **Public status, checked on 23 December 2026:** MAST's Roman search gives `access` PUBLIC for all file sets of programme 1089 within 14 arcmin of SN 1987A, and the images download without login. STScI states that Roman data have no proprietary period.
- MAST shows no release date for single files.
- **Hubble:** calibrated, drizzled images of programmes 8059 (WFPC2, 15 February 2001), 11653 (WFC3, 31 January 2010), 13401 (WFC3, 16 August 2014) and 16359 (WFC3, 7 January 2021). See `images.csv`.

## Method

- **Difference:** all images were averaged to pixels of about 0.44 arcsec with a median, which suppresses faint stars. In each sector Hubble was scaled to Roman with a straight-line fit and subtracted. Light that is there now is positive, light that was there then is negative.
- **Radii, first measurement:** centre of light of the peak or trough in the radial profile, telescope coordinates as given.
- **Radii, second measurement:** separate code, stars masked, a bell curve with a sloping background fitted to the profile. Roman and Hubble were first lined up with the stars around each sector; the offsets stand in `radii.csv`. The scatter comes from redrawing parts of the sector 200 times. The entry quotes the mean of the two measurements. With the choice of sector and background, 1 to 1.5 arcsec is a fair error.
- **Signal to noise:** height of the peak or trough against the scatter of the rest of the smoothed profile.
- **The knot of 2021:** the weakest arc, towards the patch, is a small knot at 84.05994, -69.27389. Median within 1 arcsec minus the median 2 to 3.5 arcsec away, stars masked: 0.21 MJy/sr in 2021, but 0.02 in 2014 and 0.03 in 2026 (`knot_2021.csv`). The same test at 56 random places scatters by 0.016.
- **Speeds:** with 1 to 1.5 arcsec per radius, the speed from 2021 to 2026 is good to 0.3 arcsec a year. A flat, face-on sheet at 540 light-years gives 3.6.
- **Geometry:** a distance of 49.59 kpc (Pietrzynski et al. 2019, Nature 567, 200), so 1 arcsec is 0.784 light-years. Time counts from the supernova's greatest brightness, 86 days after 23 February 1987. For a delay t and a distance r from the line of sight, the dust lies (r^2 - t^2) / 2t in front of the supernova (all in light-years). Counting from the explosion instead changes the depths by 4 to 12 light-years.
- **Patch:** its outline is the area where Roman minus Hubble 2014 is above 0.3 MJy/sr. Brightness is the median inside the outline, stars masked, minus the median of a ring 1.2 to 3 arcsec outside it. The same outline and ring serve for every date, filter and exposure.
- **Single exposures:** each of the nine was lined up with the coadded image by its stars. The patch falls on three places on two detectors, over 1,500 pixels apart on the one that sees it twice. Its brightness agrees within 6 percent in each filter.

## Limits

- Hubble's filters (F606W, F625W) differ a little from Roman's F062, so glowing gas does not cancel perfectly.
- The arcs cover only the directions that Hubble imaged earlier. The outer ring is faint and shows best in the difference.
- In F158 and F213 the brightest part of the patch lies 0.5 to 1 arcsec south-west of the ridge seen in F062. Part of the infrared light may be the cloud's own, so the infrared values are upper limits for the echo.
- The dust is not one flat, face-on sheet: the same arc gives slightly different depths on different dates (west side of the outer ring 1,183 and 1,137 light-years). A tilt or some thickness of the sheet would explain it; these images do not separate the two.
- Roman was still in commissioning; calibration can change.

## Files

- `radii.csv`: radius of each arc, two measurements. `profiles.csv`: Roman minus Hubble against radius, second measurement.
- `knot_2021.csv`: the small knot of 2021 on three dates.
- `patch_brightness.csv`, `single_exposures.csv`, `patch_shape.csv`: the patch on three dates, in nine exposures, and its size.
- `positions.csv`, `images.csv`: positions and images used. `searches.json`: search log. `verify.py`: recomputes the quoted numbers.

## Picture credits and acknowledgements

Pictures: NASA, ESA, STScI, MAST (Hubble); NASA, STScI, MAST (Roman). MAST lists NASA mission data as CC0. All three pictures use one brightness scale; Hubble's were scaled to Roman's. In the difference picture stars were masked and filled from their surroundings.

**Roman.** This work is based in part on observations made with the NASA Nancy Grace Roman Space Telescope. Roman is supported by NASA's Science Mission Directorate. The data were obtained from the Mikulski Archive for Space Telescopes at the Space Telescope Science Institute, which is operated by the Association of Universities for Research in Astronomy, Inc., under NASA contract NAS5-26555 for Roman. These observations are associated with the commissioning programme "CAR-922: Gap Filling Opportunities 1", PID 1089 (investigator C. L. Hedges).

**Hubble.** This research is based on observations made with the NASA/ESA Hubble Space Telescope obtained from the Space Telescope Science Institute, which is operated by the Association of Universities for Research in Astronomy, Inc., under NASA contract NAS 5-26555. These observations are associated with programmes 8059 (S. Casertano), 11653 (R. Kirshner), 13401 (C. Fransson) and 16359 (H. Guenther).

This work used arXiv, Crossref, Zenodo and the NOIRLab Astro Data Archive for the searches.
