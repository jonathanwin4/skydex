# V1032 Monocerotis: data, method and limits

`verify.py` (standard library, under a minute) recomputes the quoted depths, limits and lengths from the tables here and writes `depth_per_era.csv`. `eclipse_model.py` (numpy) holds the model of two round stars.

## Next eclipses, January 2027 (UTC, for an observer on Earth)

- Main eclipse, middle: Jan 1 15:50, Jan 5 09:25, Jan 9 03:00, Jan 12 20:34, Jan 16 14:09, Jan 20 07:44, Jan 24 01:18, Jan 27 18:53, Jan 31 12:28.
- Second eclipse, middle: Jan 4 05:17, Jan 7 22:52, Jan 11 16:26, Jan 15 10:01, Jan 19 03:36, Jan 22 21:10, Jan 26 14:45, Jan 30 08:20.
- They last about 5 hours (main) and 4.3 hours (second). Expect a dip of about 0.25 to 0.3 mag in visible light, and allow about 10 minutes for the time. The main times include the 3 minutes by which the eclipse of December 2026 came late. Magnitude 10.9, right ascension 06 45 44, declination -08 50 35.

## Tables

| File | Content |
|---|---|
| `plates.csv` | 2,174 Harvard plates (DASCH DR7, 1887.9 to 1989) and 134 plates from Bamberg and Hamburg (APPLAUSE DR4, 1928 to 1974). 0 = median of the plate series |
| `asas3.csv` | ASAS-3, V filter, 2000 to 2009. 0 = median outside both eclipses |
| `gaia.csv` | Gaia DR4 epoch photometry, G, 2014 to 2020 |
| `tess.csv` | TESS within 6 hours of either eclipse, sectors 6 (Dec 2018 to Jan 2019), 33 (Dec 2020 to Jan 2021), 87 (Dec 2024 to Jan 2025) and 111 (Dec 2026), our photometry of the raw pixels in apertures of 1.5 and 3.5 pixels, 15-minute averages |
| `eclipse_times.csv` | Published eclipse times and TESS |
| `depth_per_era.csv` | Written by `verify.py`. For the plates, `error_mag` is the scatter alone; the entry adds 0.04 mag in quadrature (see Plates) |
| `tilt_per_dataset.csv` | Tilt that each data set asks for, in degrees from edge-on; not recomputed by `verify.py`. The errors include our allowance for neighbours' light and are partly a judgement |
| `tipping_model.csv` | Depths expected from one steadily tipping orbit |
| `searches.json` | Log of the searches |

All times are MJD (JD minus 2400000.5) at the Sun or the barycentre of the solar system; the difference of about a minute between time systems is ignored.

## What the earlier studies say

- **Martignoni 2013 (IBVS 6100):** discovery; eclipsing binary, 10.85 to 11.50 mag in V, 3.73235 d, second eclipse near phase 0.70; own images and ASAS data, 916 measurements.
- **Zasche et al. 2018 (A&A 619, A85, arXiv:1811.08471):** one of 54 eccentric binaries; tilt 89.85 ± 0.16 degrees, no third light, eccentricity 0.319, eclipse times from December 1999 (NSVS) to 2017. The fitted curve in the printed figure is 0.59 mag (main) and 0.51 mag (second) deep, as we read it from the figure.
- **Zasche et al. 2023 (A&A 670, A39, arXiv:2302.04595):** TESS light curve and 62 spectra; tilt 85.52 ± 0.06 degrees, third light 0.12 ± 0.05, eccentricity 0.308, 2.09 and 1.78 solar masses, axis turning by 0.036 ± 0.011 degrees a year. The printed figure shows 0.36 and 0.31 mag. The authors attribute the third light to neighbours in the large TESS pixels and write that they cannot speculate about a third body, because the eclipse times show no variation.
- **IJspeert et al. 2021 (A&A 652, A120):** TESS catalogue; 31% and 26% of the light, which is 0.40 and 0.32 mag, from one TESS visit at the turn of 2018/19. We measure 0.39 and 0.34.

None of these papers mentions a change of depth. The two tilts of 2018 and 2023 differ as a tipping orbit would make them; but they do not prove it: the 2018 value rests on sparse data from the ground, which the 2023 paper itself calls poor, and assumes no third light.

## Clock

Period 3.7323517 d, middle of a main eclipse at 53456.7548, second eclipse 0.6865 of a period later. Main and second eclipses give the same period within its error (about 0.0000018 d), so the clock could be off by about half an hour in 1890. The turning axis adds little: at 0.036 degrees a year it moves the second eclipse by at most 0.3 hours against the main one in a century, at three times that rate by about 0.9 hours. The plate limits let the eclipses come up to 1.5 hours early or late.

## Plates

- Errors are the scatter of the same fit at 150 other times of the orbit. The limits come from artificial eclipses added at empty times: the depth at which 95% of them look deeper than what is measured. A measured value below zero counts as zero.
- 95% limits for the main eclipse in the five eras 1885-1911, 1912-1925, 1926-1933, 1934-1942 and 1943-1954: 0.06, 0.06, 0.14, 0.12 and 0.06 mag; for the second eclipse 0.04, 0.06, 0.10, 0.18 and 0.06 mag. The text says "at most about 0.2" for all, to cover the plate faults of the next point.
- In 1885-1911 the second eclipse comes out at -0.08 ± 0.02 mag, brighter than normal. That is more than chance should give and shows that plates have errors of a few hundredths of a magnitude which the scatter misses. The entry therefore adds 0.04 mag in quadrature to every plate error.
- **Sharp and coarse plates apart:** on coarse plates a star can blend with its neighbours, and eclipses can get lost. Here they do not. The median brightness before 1955 is 10.98 mag on 273 plates finer than 200 arcsec per mm, 10.95 on 390 plates of 290 to 395 arcsec per mm and 10.94 on 1,297 coarser ones, so neighbours add only about 4% on coarse plates.
- "Sharp" in the entry means finer than 400 arcsec per mm. Sharp plates alone give 0.00 ± 0.05 mag for the main eclipse (30 plates in 21 eclipses) and 0.04 ± 0.05 for the second (18 plates in 17 eclipses). Eclipses of today's depth in blue, 0.30 and 0.26 mag, planted in them always come out deeper than that. The finest plates, below 200 arcsec per mm, say the same with 13 and 8 plates (0.02 ± 0.07 and 0.03 ± 0.07).
- **Before 1926** there are 126 sharp plates. Seven lie in main eclipses and exclude today's depth. Only three lie in second eclipses, and they decide nothing: one of them (29 November 1914, 4 minutes from the middle) is 0.5 mag dim, but it is close to its plate limit and flagged, and on a coarse plate taken 35 minutes later the star is not dimmer than normal. For the second eclipse before 1926 the result rests on 24 coarse plates. From 1926 on, each kind of plate alone excludes both eclipses.
- If the times are left open as well, the sharp plates of 1885 to 1925 alone are too few to exclude even deep eclipses with certainty; sharp and coarse plates together do.
- **Eclipses at another time:** we let one eclipse per orbit fall at any time and the period differ by up to 100 parts per million. The deepest eclipse that still fits is 0.45, 0.45, 0.60, 0.25 and 0.35 mag in the five eras, and 0.15 mag for all plates of 1885-1954 with one steady clock. 15 units of penalty are our threshold, close to four standard errors.
- **Without any clock:** of 1,760 Harvard plates before 1955, 30 are dimmer than normal by more than 0.35 mag and 23 brighter by as much. Two eclipses per orbit of 0.45 and 0.40 mag, lasting 4.8 and 4.2 hours, would give 73 to 104 dim plates.
- **1960 to 1972** is mostly the Bamberg sky patrol. One plate of December 1962 is 0.5 mag dim 0.4 hours from a predicted main eclipse, another of the same night is not. Three plates in January and February 1965, within an hour of the middle, show no dimming beyond 0.1 mag. The limits, 0.34 and 0.48 mag, do not exclude eclipses like today's.
- **1973 to 1989:** nine plates near the middle in seven main eclipses, 0.19 ± 0.10 mag. A hint, no detection.

## Colour

The plates record blue light. With the published temperatures and the TESS depths, today's eclipses would be 0.30 (main) and 0.26 mag (second) deep on blue plates, those of December 2018 about 0.5 and 0.4. Colour makes old eclipses look deeper, not shallower.

## ASAS-3, Gaia, TESS

- **ASAS-3** gives 0.57 mag for the main and 0.48 for the second eclipse when all points of 2000 to 2009 are fitted with one shape. It has three points within half an hour of a main eclipse (0.56, 0.66 and 0.79 mag, with errors of about 0.04) and six for the second (0.44 to 0.59). Alone it does not prove a change between 2000 and 2009.
- **Gaia** saw the second eclipse 0.11 hours before its middle in May 2015 (0.461 mag) and 0.02 hours before it in November 2018 (0.392 mag), and 0.20 hours after it in April 2018 (0.397 mag). Its normal scatter is 0.003 mag, and none of 77 measurements outside the eclipses is off by more than 0.016. The fading in Gaia still rests on one single measurement in 2015, without a colour measurement of the same moment, against two in 2018, whose blue and red values agree. The main eclipse was caught only from 0.9 hours off the middle outward; scaled to the middle this gives 0.47 mag in 2017 and 0.42 mag in late 2018.
- **TESS:** the 2026 visit covers one main eclipse and two second ones. Between the two apertures the depths differ by 24 to 30%, because of neighbours' light, and this ratio varies by about 4% from visit to visit; the depths fall by 40% and 29%. The lengths, measured a tenth of the way down, fall from 5.21 to 4.94 hours (main) and from 4.48 to 4.29 hours (second). The 2018 images are exposures of 30 minutes, which blur the eclipse a little; allowing for that, the eclipses became 14 to 17 and 9 to 10 minutes shorter in three apertures, with errors of 1 to 1.5 minutes. The tilt model gives 17 and 8 minutes. Halfway down, the length stays the same within 3 minutes, as in the model. Added light cannot shorten an eclipse.
- Neighbours in Gaia DR4 within 90 arcsec: the brightest are 12.6 mag at 69 arcsec, 13.6 at 65 and 13.7 at 33.

## Tilt

- One set of stars and one orbit fit all four TESS visits and both eclipses to 0.002 to 0.004 mag when only the tilt changes: 86.2, 85.7, 84.4 and 83.8 degrees with 12% added light. Without added light the values are 0.6 to 0.8 degrees lower and fall almost as fast. That the main eclipse shrinks faster than the second follows from the oval orbit: at the main eclipse the stars are farther apart.
- In our convention the angle of the long axis is -16 degrees, as in the 2018 study (338 degrees). The 2023 paper prints +18 degrees; we take this to be a different convention, since the length of the eclipses requires a negative angle in ours.
- A steady rate of 0.34 degrees a year with an edge-on orbit in 2008 fits plates, ASAS-3, Gaia and TESS. In this model the second eclipse began in the early 1960s and the main one around 1970. TESS alone gives 0.28 to 0.31 degrees a year and an edge-on orbit between 2003 and 2007, depending on the added light. A steady rate is an assumption: a tipping orbit swings to and fro, and the rate may change.
- **Turning axis:** a slowly turning axis makes one eclipse deeper while the other gets shallower. Here both shrink. At today's tilt the deeper of the two would be at least 0.28 mag (blue) for every direction of the axis, at the tilt of 2021 at least 0.37.
- **Future:** at this rate the main eclipse falls below 0.1 mag around 2035 to 2037 and the second around 2039. The main one ends between about 2045 and 2050 and the second several years later. These are estimates and no firm dates.

## Cause

- **Askew spins:** the 2023 paper notes that the axis turns more slowly than relativity alone predicts, and recalls DI Herculis, where spins tilted against the orbit explain this (Albrecht et al. 2009, Nature 461, 373). Such spins also tip the orbit, but the spins carry little of the total rotation: by our own rough estimate (not from a paper) this gives a full swing of at most 2.3 degrees if both stars rotate at 200 km/s, 4.7 at 400 km/s. The plates ask for at least 11 degrees from edge-on before 1955, and ASAS-3 for less than 3 in 2003 to 2009.
- **Wide partner:** a 2019 catalogue of wide pairs from Gaia DR2 (Jimenez-Esteban et al., AJ 157, 78) lists TYC 5378-2053-1 (G 11.5), 192 arcsec away or about 216,000 Earth-Sun distances, as a possible partner. One orbit at that distance takes tens of millions of years, so it cannot tip the pair within a century.
- **Close third star:** not shown. As an order of magnitude, a companion of half a solar mass in an orbit of about eight months, inclined by 30 degrees, would tip the orbit at the observed rate. It would shift the eclipse times by about one minute, less than the published times can show. In December 2026 the main eclipse came 3 minutes late and the second one on time; this is a single eclipse.
- **Gaia DR4:** RUWE 1.06; no entry in the tables of two-body orbits, multiple orbits, accelerations, velocity trends, light-induced motion or multiplicity.

## Not used

Tycho measured the star 121 times from 1989 to 1993, with a scatter of 0.85 mag, too much for this purpose; the star is not in the Hipparcos catalogue. The NSVS server could not be reached. ASAS-SN photometry was not requested; VSX lists 10.86 to 11.42 mag in V with an eclipse of December 2016, which fits the model (0.57 mag).
