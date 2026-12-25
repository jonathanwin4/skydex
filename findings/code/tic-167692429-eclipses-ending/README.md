# TIC 167692429: data, method and limits

`verify.py` (standard library, a few seconds) recomputes the quoted numbers from the tables here.

## Tables

| File | Content |
|---|---|
| `tess_eclipses.csv` | All 158 eclipses with good TESS coverage, July 2018 to December 2025: middle, depth, width. `depth_mag` comes from the light curves of the mission's own pipeline (SPOC), corrected for neighbours' light; `depth_qlp_mag` from the separate light curves of the MIT Quick-Look Pipeline (QLP), as published |
| `tess_light_curve.csv` | SPOC brightness within 10.8 hours of each eclipse, 20-minute steps |
| `tess_second_eclipse_2025.csv` | Mean dimming at the place of the second eclipse from December 2024 on, and what 95% of empty places stay below |
| `atlas_images.csv` | Every ATLAS image used, in and out of eclipse, with two equally overexposed neighbour stars measured in the same way, and TESS brightness at the same minutes where it exists |
| `atlas_steady_nights_2026.csv` | The star in 116 steady ATLAS images of 28 nights of 2026, chosen by date only, and in the eight of 20 January: dimming, and distance of the star from the edge of the detector (separate photometry: circle of 6 pixels, 7 to 23 unsaturated neighbours of G 11.8 to 13.8 with a plane across the field, one zero per station and filter) |
| `atlas_clock.csv` | The middle of each eclipse seen by ATLAS and where that time comes from |
| `forecast_2020.csv` | Every pen position of the eclipses in Figure 11 of arXiv:2002.06902, read from the vector drawing; `top` = 1 marks the main eclipses joined to the forecast curve; the lower points in between are the second eclipse |
| `gaia_dr4_values.csv` | Values copied from the tables of Gaia DR4 |
| `searches.json` | Log of the catalogue and literature searches |

## What was known

Borkovits et al. 2020 (MNRAS 493, 5005) found the triple in TESS sectors 1 to 13 and added WASP data of 2008 to 2014: two stars of nearly equal mass in 10.26 days, a third in 331.5 days, the two orbits tilted by 27 degrees. The abstract names the "disappearance of binary eclipses for long intervals". The caption of Figure 11 gives a cycle of about 70 years with two intervals of about 11 years with eclipses. The paper gives no date for the last eclipse; that date is our reading of the drawing. A review (arXiv:2201.01243, Figure 5) shows the TESS eclipses of 2018 to 2021 and explains the flat stretch by central eclipses. arXiv:2610.31200 (October 2026) names the star as one of few triples with very clear changes of depth and a known outer period, without new data.

## The forecast curve

Figure 11 draws the light curve of a whole century, so its time steps are coarse and many drawn eclipses miss their deepest moment. That gives the drawing false waves of 0.4 to 0.7 years. We therefore join the tops of the waves. Steps like those that TESS sees near the third star's close passes are smoothed away by this, so differences of a few months between curve and measurement mean nothing. The reading of the time axis agrees with the paper's own words: the season began at the end of 2015 (first eclipses drawn: early 2016) and the next one ends in 2055 (last ones drawn: 2055.3).

The drawing holds the second eclipse as well, as a lower level between the main ones: 0.120 mag in September 2018 and 0.144 in April 2019, where TESS measured 0.121 and 0.144. After the end of the fitted data it stands at 0.181 in April 2023 (TESS: 0.176) and at 0.004 to 0.006 from the end of October 2024 on (TESS: 0.0011 on 30 December 2024).

The last eclipse in the drawing stands at 2026.53 (mid July 2026), the third star's next closest pass falls on about 11 August 2026 (BJD 2458612.0 + 8 x 331.5 d), and the drawing shows the next eclipses from about mid 2046.

Only sectors 1 to 13 went into the forecast; everything after July 2019 is a test of it. Measured depth divided by the curve: 0.86 to 0.98 in 2020/21, 0.88 to 1.14 in 2023, 0.99 to 1.05 from December 2024 to April 2025, up to 1.38 in July 2025, 0.73 to 0.99 from late August to December 2025.

## TESS

- **Fits:** a bell-shaped eclipse with free depth, middle, width and flatness on a sloping line, 10-minute means, within 0.75 d of each eclipse. SPOC light curves with 2-minute steps, or from the full images (TESS-SPOC) in 2020/21. Four eclipses with incomplete coverage are left out.
- **Two pipelines:** SPOC and QLP differ by up to 7% in 2020 to 2023 and by up to 14% from July 2025 on (0.0234 against 0.0207 mag for 30 December 2025). Our own photometry on the full images sides with SPOC: 0.077 to 0.078 mag in sector 90, 0.043 on 29 August and 0.023 on 30 December 2025. The two also disagree on the small differences between sectors in 2020/21, so nothing is read into those.
- **Second eclipse:** 0.0011 mag on 30 December 2024 and 9 January 2025, 0.0007 in sector 88, 0.0005 in sector 89, and no repeated dimming above 0.0004 mag from 22 March 2025 on. In sector 87 all empty places but one in a hundred stay below 0.0006 mag. It sits 4.21 d after the main eclipse (4.34 d in 2023, 4.74 d in 2018).
- **Steps:** the depth jumped from 0.26 to 0.35 mag in May 2019, when the third star passed closest (known from the paper), and fell from 0.078 to 0.044 mag between 29 July and 29 August 2025, shortly before the pass of about 14 September 2025. The eclipse also became shorter in that month (3.4 h to 2.9 h at half depth), which stray light or a neighbour's light can't imitate.
- **Not an eclipse:** a dip in sector 97 (MJD 60960 to 60962) is stray light; neighbour stars show it too.
- **It is this star:** the lost light lies within 1.4 arcseconds of the star in nine eclipses of 2023 to 2025. Four stars of like brightness within 0.35 degrees stay within 0.003 mag at the same times (TIC 167654320, 167654453, 167692185, 167695480). Gaia lists no star brighter than G = 13 within 3 arcminutes.

## ATLAS

- **Images:** 30-second exposures from Rio Hurtado (Chile) and Sutherland (South Africa), public at the Small Bodies Node of the Planetary Data System, cut to 0.3 degrees. Circle of 5 pixels (7 as a check), 7 to 15 unsaturated comparison stars of G 11.5 to 13.6 with a plane across the field, zero = median of the images out of eclipse.
- **The star is overexposed.** Its brightest pixels are cut off near 43,000 counts, and charge spills along the column. The circles contain that spill, and the test says it is counted correctly: on 11 February 2023 ATLAS and TESS read the same at the same minutes, 0.188, 0.199, 0.194, 0.191 against 0.188, 0.189, 0.192, 0.195 mag. A second test: the star out of eclipse and three other overexposed stars (G 10.5 to 11.6) come out within 0.05 mag of the brightness that Gaia and the unsaturated neighbours imply, the star itself within 0.03. A fit to unsaturated pixels only gives 0.20 +- 0.01 mag for that night; for 2026 it is too noisy to help.
- **20 January 2026** (04:52 to 05:24 UT, filter c, eight images): two pointings alternate, with the star near opposite edges of the field, so each is compared with its own steady images. First pointing: 0.022, 0.018, 0.030, 0.047 mag, mean 0.029; the 28 steady images of seven other nights reach at most 0.008 mag, their nightly means 0.003. Second pointing: 0.010, 0.029, 0.020, 0.038 mag, mean 0.024; its steady nights scatter by up to 0.02 mag. Two overexposed neighbours read +0.005 and -0.004 mag in the first pointing, and both +0.012 to +0.013 in the second. The quoted 0.03 +- 0.01 mag covers all this.
- **Against nights chosen by date only:** 116 steady images of 28 nights from January to May 2026. In the 103 images with the star at least 200 pixels (6 arcminutes) from the edge of the detector none dims by 0.02 mag; the nightly means scatter by 0.003 mag and none dims by more than 0.004. Large errors occur only near the edge (five of 13 images stray by 0.027 to 0.105 mag). In this photometry the first pointing of 20 January, 290 pixels from the edge, reads 0.022, 0.019, 0.030 and 0.047 mag (mean 0.030), the second, 117 to 196 pixels from the edge, 0.015, 0.029, 0.022 and 0.021 mag (mean 0.022). The dip stands at a time predicted by TESS; it is not a blind detection.
- **Second eclipse:** the four images of 20 December 2024 were taken 0.3 to 0.9 h after the middle, those of 2 March 2025 1.6 to 2.3 h after it, when an eclipse with the shape of 2023 would still show more than half its depth.
- **At least this deep:** the images of 21 August 2022, 17 January 2023 and 12 February 2024 missed the middle, or its time is known only to an hour.
- 17 January 2022 and 28 January 2022 fall in a gap of TESS; the middle is interpolated and good to about 1.5 h, so the true depth may be slightly larger.
- **After January 2026:** ATLAS has images of 22 March and 2 April 2026 during further main eclipses. Counted with the 10.259 d between eclipses that TESS saw at the same stage of the third star's orbit a year earlier, the four of 22 March were taken 1.4 to 2.0 h after the middle and read 0.00 +- 0.01 mag. On 2 April four images show the star near the edge of the detector and scatter by 0.05 mag; the other four were taken 1.3 to 1.9 h after the middle and also read 0.00 +- 0.01 mag. At such times an eclipse like that of December would dim the star by only 0.003 to 0.010 mag. Neither decides anything. No main eclipse from May to 13 November 2026 was caught.

## Gaia DR4

Two orbits are listed: the pair (velocities of both stars, 10.2635 +- 0.0012 d) and an orbit of the pair's image on the sky with 329.1 +- 1.1 d, eccentricity 0.59 +- 0.04, inclination 88.1 +- 1.5 degrees. The paper of 2020 gives 331.5 d, 0.56 and about 86 degrees. Gaia DR4 marks the star as not variable and does not list it as an eclipsing binary.

## The next eclipses, if they still happen

Main eclipse at MJD 61039.681 + 10.2621 n (Barycentric Dynamical Time). The third star shifts the times by up to 2 h at each close pass, and one happened in August 2026: allow 3 h.

| Date | Universal Time |
|---|---|
| 2026-12-24 | 20:30 |
| 2027-01-04 | 02:45 |
| 2027-01-14 | 09:05 |
| 2027-01-24 | 15:20 |
| 2027-02-03 | 21:40 |
| 2027-02-14 | 03:55 |

In December 2025 the eclipse lasted 2.5 h at half depth and about 4 h in all. If the forecast holds there is nothing to see. Magnitude 10.9 (V), far south (declination -63).
