# Data, method and limits

## What was compared

- **Older Webb images** (NIRCam, stage 3 images and source lists of the pipeline, public in MAST): programme 2221 (28 August 2022, F212N), 1939 (17 March 2023, F212N), 2092 (19 March 2023, F210M), 2045 (20 August 2023 and 13 August 2024, F212N) and 5365 (7 September 2024, F212N). An image of programme 9257 (September 2025) was compared too, but no star of the entry rests on it.
- **Webb, September 2026:** programme 10678, the NIRCam survey of the Galactic Centre, F212N and F480M, 12 to 20 September 2026 for our stars.
- **Roman:** programme 1054 (CAR-910 Early GBTDS observations, commissioning), F213, 8 and 19 October 2026. 20 of the 25 stars were measured on both dates.
- All Webb and Roman images used are marked PUBLIC in MAST (checked 23 December 2026 without login).

About 53,000 different stars of magnitude 13 to 17.5 (50% aperture; Ks 12.1 to 16.6) were compared, 74,284 pairs of star and visit, in about 83 square arcminutes.

## How a change is measured

- **Webb:** magnitudes in the pipeline's 50% aperture. The change is the difference between new and old, minus the median difference of all sound stars within 12 arcsec in the same two images (`webb_neighbours.csv`, `webb_visits.csv`). The neighbours scatter by 0.04 to 0.09 mag. The pipeline's position of a star can lie a few hundredths of an arcsecond beside its centre; the aperture then misses light and the star seems too faint. For J174540.99, J174553.50 and J174613.64 the values of September 2026 (for the last one also that of 2022) were therefore measured in the images, in a circle of 0.08 arcsec around the star's centre and against clean neighbours; those of 2026 are 0.14 to 0.29 mag brighter than the pipeline's. The faint values of all other stars were checked in the same way: the quoted changes hold within 0.06 mag. Another measurement in the images, made for 21 of the 25 stars, gave changes within 0.15 mag of the quoted ones.
- **Position:** after both lists are brought into line with the neighbours, every star lies within 0.041 arcsec of its older place; the neighbours typically agree within 0.01 arcsec, 95% of them within 0.03. The two largest shifts (J174540.99, J174651.13; 0.041 arcsec) come from the source lists. Measured in the images against the stars around them, both moved by only 0.013 arcsec, no more than many neighbours, so the older and the newer star are the same.
- **Filter:** four older images have F210M instead of F212N. Stars of all colours in those images shift by at most 0.1 mag between the two filters.
- **Scale:** Webb's magnitudes minus 0.86 give Ks as VISTA measures it. Checked with 49 to 251 stars per field in the VLT list GALACTICNUCLEUS: the offsets agree within 0.05 mag in most fields and 0.17 mag at worst.
- **Roman:** where neighbours are close, all stars that Webb sees nearby were fitted together with Roman's own star image; else the pipeline's list was used (`roman_8oct_err` 0.10 is our estimate for these). Neighbours give the scale. J174540.77 is the least certain: the joint fit gives 0.4 mag (8 October) and 0.8 mag (19 October) below Webb's September level, but its neighbours scatter by 0.15 and 0.23 mag, and Webb's September image blurred to Roman's sharpness matches the image of 8 October within 0.1 mag. We therefore do not claim that it faded further.
- **4.8 micron:** F480M magnitudes in the 50% aperture minus 0.75 (all of the star's light, Vega). The colour of the field comes from 117 to 700 stars within 32 arcsec of each star.

## Which stars were kept

`search_counts.json` has the steps. 61 stars changed by 1 mag or more, have steady neighbours and no much brighter star within 0.3 arcsec. 13 are listed as variable in VIVACE (`known_variables.csv`), 47 are not, and one, J174617.36-284948.0, is described separately. Roman confirmed 38 of the 47; four could not be measured well enough, and for five Roman's level differs from Webb's level of September by more than 0.45 mag or from the older one by less than 0.7 mag. Ten were set aside after a second look (among them J174724.17-282448.8, which dimmed by 1.1 mag at 2.1 micron and not at all at 4.8 micron; we cannot explain it), another, J174612.97-284912.9, is described separately, and two (J174544.96-285722.5, J174613.64-284431.3; in `stars.csv` as left out) dimmed in Webb's images, but in Roman's images they lie in the light of much brighter neighbours.

## Earlier history

- **VLT:** Ks from GALACTICNUCLEUS (J/A+A/631/A20), images of 2015 to 2018, 0.2 arcsec sharp. It covers 22 of the 25 stars and lists 18. For J174540.77 its position differs by 0.09 arcsec from Webb's, more than for the others.
- **VISTA:** VIRAC2, 2010 to 2019 (`vista_nights.csv`, median per night). 10 stars have no source there, and for three others neighbours supply part of the light (`vista_note`). Faint stars were often missed: J174651.38 was found in 51 of 218 images. "Looked steady" means: found in at least 60% of the images, and yearly medians (years with three nights or more) within 0.35 mag. For J174543.50 and J174552.55 VISTA's values lie well above Webb's older ones; the sharper VLT images give the same brightness as VISTA (14.72 and 14.18), so this is the star itself and not light of neighbours.
- A search for periods between 100 and 1500 days in the VISTA data gave no secure period. J174651.38 and J174724.05 show slow waves, longer than half of the VISTA record.

## What kind of stars

- `miras_4p5.csv`: 290 Miras with periods of at least 80 days from Matsunaga et al. (2009) with a 4.5 micron value in the Spitzer list of the Galactic Centre (J/ApJS/175/147) within 0.8 arcsec. Their median is 6.9 mag, the faintest has 10.0. Our stars have 10.5 to 14.7 at 4.8 micron in September 2026. J174550.26 is burnt out at 4.8 micron, so it is brighter than that and could be a Mira; J174540.77 (10.5; Spitzer found 9.6 at 4.5 micron) could be one with much dust. The Miras were measured by Spitzer at 4.5 micron, not in these Webb images, and Miras without a Spitzer value are missing. If all of a star's extra redness compared with its surroundings comes from dust in front of it, the star is dimmed by 0.1 to 2.7 mag more than its neighbours at 4.8 micron; corrected for that, 14 of the 20 stars are still at least 1 mag fainter than the faintest Mira, and J174540.77, J174603.91 and J174651.13 would fall among the Miras. The comparison assumes that our stars are about as far away as the Galactic Centre.
- Dust towards the Galactic Centre dims 4.8 micron light 0.39 +- 0.09 times as much as 2.1 micron light (Fritz et al. 2011, table of filters). The five stars with two dates at 4.8 micron give 0.37, 0.39, 0.40, 0.51 (J174651.38) and 0.55 (J174724.05; `change_4p8.csv`). The last two are the stars with slow waves in VISTA's data; pulsation may add to their change.
- SPICY 62466 (class "uncertain") lies 0.6 arcsec from J174552.36. At 4.8 micron our star is the brightest there, so Spitzer's light is probably mostly its own; but the catalogue's near-infrared counterpart is a different star, 0.8 arcsec away.
- The X-ray source CXOGC J174553.4-285146 lies 1.3 arcsec from J174553.50; its position is good to 1.0 arcsec, and in this crowded field a chance match is likely.

## Limits

- Four changes barely reach the limit of 1 mag: J174724.05 and J174555.37 (1.00), J174549.03 (1.03; 1.00 to 1.04 measured around the star's centre) and J174540.77 (1.04; 1.00 to 1.03).
- Two or three dates give no period and no shape. The older level rests on one Webb date.
- Some stars can be among the 37 variables that the survey's team mentions without names (arXiv:2611.24110).
- There are no spectra. The list is incomplete and gives no rate: of 1,680 changes of 0.9 to 3 mag planted in the older lists, the first step of the search found 943 (56%, about the same for fainter and brighter; 84 to 89% for stars brighter than 17 in the 50% aperture, 27% for fainter ones). The later steps lose more.
- The Roman images date from commissioning; set-up and calibration can differ from the later survey.

## Files

- `stars.csv`: the 25 stars and the two left out: positions, brightness in all images, colours.
- `webb_visits.csv`, `webb_neighbours.csv`: changes per visit and the neighbours they rest on.
- `change_4p8.csv`, `vista_nights.csv`, `miras_4p5.csv`, `known_variables.csv`, `planted.csv`, `search_counts.json`, `searches.json`.
- `verify.py`: recomputes the quoted numbers.

## Acknowledgements

This work is based in part on observations made with the NASA/ESA/CSA James Webb Space Telescope. The data were obtained from the Mikulski Archive for Space Telescopes at the Space Telescope Science Institute, which is operated by the Association of Universities for Research in Astronomy, Inc., under NASA contract NAS 5-03127 for JWST. These observations are associated with programmes 1939 (PI J. Lu), 2045 (PI M. Hosek), 2092 (PI S. Longmore), 2221 and 5365 (PI A. Ginsburg) and 10678 (PI R. Schödel). We thank these teams for making their images public.

This work is based in part on observations made with the NASA Nancy Grace Roman Space Telescope. Roman is supported by NASA's Science Mission Directorate. The data were obtained from the Mikulski Archive for Space Telescopes, operated by AURA under NASA contract NAS5-26555 for Roman. These observations are associated with the commissioning programme CAR-910 Early GBTDS observations, PID 1054.

Based on data products from observations made with ESO telescopes at the La Silla Paranal Observatory under programme IDs 179.B-2002 (VVV), 198.B-2004 (VVVX) and 195.B-0283 (GALACTICNUCLEUS), and on the VIRAC2 catalogue (arXiv:2501.06295). The Spitzer values come from observations made with the Spitzer Space Telescope, operated by the Jet Propulsion Laboratory, California Institute of Technology, under a contract with NASA. This work used the VizieR and SIMBAD services of the CDS, Strasbourg, the Gaia archive of ESA, and VSX of the AAVSO.
