# V377 Andromedae: data, method and limits

`verify.py` (standard library, a few seconds) recomputes the quoted numbers from the tables here. `eclipse_model.py` (needs numpy) holds the model of two round stars on a turning oval orbit and prints depth and place of both eclipses for any year; `--tess` uses the fit to TESS alone.

## Next eclipses, January 2027 (UTC, for an observer on Earth)

- Main eclipse, middle: Jan 2 07:28, Jan 6 09:00, Jan 10 10:31, Jan 14 12:03, Jan 18 13:35, Jan 22 15:07, Jan 26 16:39, Jan 30 18:11. Depth 0.25 mag, about 4.6 hours long.
- Second eclipse, middle: Jan 4 21:53, Jan 8 23:25, Jan 13 00:57, Jan 17 02:28, Jan 21 04:00, Jan 25 05:32, Jan 29 07:03. Depth about 0.013 mag: needs very steady photometry.
- Right ascension 02 36 18.9, declination +40 12 17, magnitude 7.5.

## Tables

| File | Content |
|---|---|
| `eclipse_table.csv` | Depth and place of both eclipses for every telescope and era |
| `hipparcos.csv` | All 106 Hipparcos measurements (Hp), 1989 to 1993, with quality flags |
| `tycho.csv` | Tycho two-colour measurements from the star mapper of the same satellite |
| `tess.csv` | TESS, sectors 18 (Nov 2019) and 85 (Nov 2024), 10-minute means of the SPOC aperture light curves (120 s and 200 s). 0 = median. Sector 58 holds no usable image of the star |
| `gaia.csv` | Gaia DR4 epoch photometry in the blue and red bands, 2014 to 2020. 0 = median outside the eclipses. Several red values are bad (sums over a close double star) |
| `plates.csv` | 3,987 Harvard plates (DASCH DR7), 1888 to 1989, measured against the slow running median of their plate series; 36 plates without a usable time are left out; days to the nearest main and second eclipse of the turning orbit |
| `fit_parameters.csv` | The turning orbit: fit to TESS alone, and to TESS, Hipparcos and Harvard together |
| `turning_model.csv` | Depth and place of both eclipses expected from the two fits, 1888 to 2100 |
| `searches.json` | Catalogue and literature searches |

All times are barycentric Julian dates minus 2,440,000. "Place" is the part of the orbit after the main eclipse on the clock BJD 2458790.94043 + 4.0634699 E, which fits the eight main eclipses of 2019 and 2024 within 10 seconds.

## The clock

- The main eclipse itself moves when the long axis turns. In the model it lies within 0.003 of an orbit of this clock back to 1991 and 0.07 late in 1900. The place 0.737 in 1991 therefore stands for a true distance of 0.735 from the main eclipse of that year. The period adds an error below 0.001 of an orbit in 1991.
- Gaia caught the middle of a main eclipse on 19 February 2017, 0.25 mag deep, on this clock. Its two points of July 2015 at places 0.719 and 0.737, inside the eclipse of the 1990s, show no dimming (0.001 mag).
- Hipparcos has no point within 0.13 day of a main eclipse (which lasts 0.1 day to either side). A search in Hipparcos alone finds 4.0636 days as the best period between 1.5 and 6 days, so the clock does not hang on TESS. The published 2.55428 days is not among the eight best.

## The model

Two round stars, darker towards the edge, one eccentricity, one tilt, one steady turning rate, 12.5% of the light from the companion. In TESS the waves outside the eclipses (up to 0.008 mag at the closest approach, raised by tides) and slow drifts are fitted along with it.

- Fit to TESS alone: ovalness 0.430 ± 0.006, tilt 80.4° ± 0.1°, axis turning by 0.81° ± 0.03° a year. It predicts for spring 1991 a second eclipse of 0.071 ± 0.002 mag at place 0.737 ± 0.002. Hipparcos: 0.074 ± 0.005 mag at 0.737 ± 0.002 (the shape alone gives 0.001; leaving out one of the five eclipses moves the place by up to 0.003). Other assumptions about the companion's light (6 to 13.5%) and the darkening towards the edge move the predicted depth between 0.070 and 0.076 mag.
- Fit to everything: ovalness 0.437 ± 0.002, turning rate 0.804° ± 0.010° a year, one turn in 448 ± 6 years. Other assumptions about the companion's light (6 to 17%) and the darkening towards the edge move this between 445 and 457 years, and the tilt by 0.1°. A separate fit with other code, in which the strength of the tidal waves and a curved drift around each eclipse are free, gives 429 ± 10 years and ovalness 0.429 ± 0.005 from TESS alone, 430 ± 11 years with Hipparcos and the plates, and for 1991 a second eclipse of 0.073 mag at place 0.735. The fair range is therefore 430 to 460 years.
- If the tilt may change too, it does so by 0.003° ± 0.002° a year (0.005° at most under the other assumptions): not needed.
- The sizes of the two stars trade against each other (0.14 and 0.10 of the mean distance fit as well as 0.11 and 0.13). Their sum, 0.24, is firm. Around 2061 the two discs pass at 0.240: whether the second eclipse vanishes altogether or leaves about 0.001 mag is open.
- On the plates both eclipses come early together, by about 0.1 day in 1900 against the orbit fitted to TESS. This common shift is one number in the fit (-0.064 ± 0.006 day times the square of the centuries before mid-2022). An orbit around the companion does that by light travel time; the shift corresponds to an acceleration of 0.002 au per year squared, about a quarter of the largest pull expected from a star of two solar masses 90 au away. Without it the fit is worse by 83 in chi square.

## Plates

Depths come from the shape of the eclipse at the place the model gives; errors are the scatter of the same measurement at 150 other places of the orbit. In 1888-1924 the second eclipse is also the strongest dip in a blind scan of the whole orbit on the TESS clock, at place 0.79: 8 times its error in the table here, while nothing outside the eclipse reaches 2.5 times. Eight stars of similar brightness on the same plates (HIP 11436, 11816, 11833, 12042, 12265, 12335, 12648, 12737) show nothing at that place. With their mean subtracted plate by plate, the second eclipse of 1888-1924 comes out at 0.19 ± 0.02 mag, and these plates alone give 4.0634 to 4.0636 days as the best period between 3.93 and 4.2 days. After 1960 only 14 plates fall into an eclipse, too few for a result. The star is bright for these cameras (magnitude 7.4), which may squeeze depths by up to about 15%. In 1924-1938 the second eclipse comes out at 0.11 ± 0.06 mag where the orbit expects 0.19; with comparison stars it is 0.08 ± 0.03 mag. Few plates lie near its middle, so we leave the difference open.

## What turns the orbit

With the sizes above, masses around 2.5 suns, spins in step with the closest approach and a central concentration (k2) of 0.003 to 0.006, tides and general relativity together turn the axis once in about 350 to 800 years; relativity alone would need about 5,000 years. The observed 450 years need no third star. The stars' inner structure and masses are assumed, not measured.

## The companion

Gaia DR4 resolves it: G = 7.56 and 9.72, 0.28 arcsec apart in its table of resolved pairs (Hipparcos: 0.29 arcsec, 2.0 mag fainter; Washington Double Star catalogue: BAZ 2). It gives 12% of the light, and the main eclipse takes 20%, so the eclipsing stars are in the brighter image. The distance is poorly known (Gaia DR4 parallaxes 2.6 and 3.7 thousandths of an arcsecond, RUWE 4.2 and 5.3, disturbed by the pair), about 300 parsecs, which puts the companion roughly 100 au away on the sky. The joint solution for the pair in Gaia DR4 gives a larger parallax (6.5 ± 0.8, hence 43 au), but at that distance two stars of type B9 would look 1.5 to 2 mag brighter than observed (our estimate). Its pull turns or tilts the inner orbit only over millions of years. The proper motion anomaly in J/A+A/657/A7 is of low significance (3.0) and is expected from the visible companion.
