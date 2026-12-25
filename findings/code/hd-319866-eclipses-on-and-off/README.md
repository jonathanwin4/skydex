# HD 319866: data, method and limits

`verify.py` (standard library, under a minute) recomputes the quoted numbers from the tables here and writes `depth_per_era.csv`.

## Tables

| File | Content |
|---|---|
| `plates.csv` | 1,787 Harvard plates (DASCH DR7, 1889 to 1989) and 160 plates of the Bamberg southern patrol (APPLAUSE DR4, 1963 to 1976, stations in South Africa, New Zealand and Argentina). 0 = median of the plate series, for Harvard in steps of five years |
| `asas3.csv` | 904 points of ASAS-3 in visible light, 2001 to 2009, quality A and B |
| `gaia_dr4.csv` | 55 transits of the Gaia DR4 light curve, September 2014 to September 2019, in G, BP and RP. 0 = median outside the eclipses |
| `tess_light_curve.csv` | TESS brightness in sectors 12, 39, 66, 91, 92 and 93, our own photometry of the full-frame images (aperture of 1.5 pixels), averaged to 15 minutes |
| `tess_eclipse_times.csv` | Time and depth of every eclipse in TESS |
| `depth_per_era.csv` | Depths for every source and era, written by `verify.py` |
| `searches.json` | Log of the catalogue and literature searches |

## Clock

- Middle of a main eclipse at 58639.72544 (BJD_TDB minus 2400000.5), period 1.4442096 d, from TESS. The second eclipse falls half-way.
- The Harvard plates of 1932 to 1955 alone give 1.4442096 d (1.4442086 to 1.4442116), so it is the same pair of stars. This period also comes out blindly: between 0.5 and 5 days it is by far the strongest signal on these plates, with a score of 961; the best of 60 searches with shuffled brightness reached 128. The same search finds nothing on the plates of 1889 to 1926 (57 against 50 to 65 when shuffled). `verify.py` repeats a shorter version with the plates of 1936 to 1944. But their eclipses come 3.0 to 3.2 hours early on the clock of TESS, and those on the Bamberg plates of 1963 to 1970 3.0 hours. The Gaia and TESS eclipses since 2015 agree with one clock. So the clock slipped by 3 hours between about 1970 and 2015. A turning orbit can do this, see "Cause".
- For the eras without visible eclipses the clock is therefore unknown. The limits hold for every clock, with the second eclipse half an orbit away and 0.61 times as deep as the main one, as in TESS.
- The count of faint points needs no clock at all.

## Next eclipses

The star is too close to the Sun until about late January 2027. Main eclipses in the morning sky afterwards (UTC at the Earth, good to about 5 minutes): 8 February 09:11 and 21 February 09:06 for South America, 17 February 01:08 for southern Africa (low in the east), 25 February 17:05 for eastern Australia. Second eclipses: 17 February 18:27 for eastern Australia, 22 February 02:26 for southern Africa. Others follow every 1.4442096 days. The main eclipse lasts about 4 hours, 1.9 hours of it below half depth.

## Depths

- The eclipse shape is the average of TESS from 2021 to 2025, and each era is fitted with its own scale. Shallow eclipses are probably shorter than that, so depths read away from the middle are lower limits.
- **Errors on plates and in ASAS-3:** the scatter of the same fit at 120 other times of the orbit, or the formal error if larger.
- **1889 to 1926:** planted eclipses show that a main eclipse of 0.10 mag (1889 to 1912) or 0.18 mag (1912 to 1926) would have stood out in 95% of trials. The direct fit, for any clock at all, gives 0.07 mag as the limit for both eras together and 0.10 and 0.11 mag for each alone. Eclipses as short as grazing ones should be (two thirds as long as today) would be found from 0.12 mag on. We quote about a tenth of the light.
- **Sharp against coarse plates:** star images on the Harvard series a, b and mf are typically 15 to 35 arcsec wide, on the patrol series 40 to 130. Sharp plates alone: main eclipse 0.03 ± 0.03 mag in 1889 to 1926 (206 plates, 9 near the main eclipse; more than 0.11 mag excluded on any clock) and 0.81 ± 0.06 mag in 1936 to 1944 (7 plates near it; 0.72 with a slightly longer eclipse shape). Coarse plates alone: 0.03 ± 0.03 and 0.65 ± 0.03 mag. So blending does not hide the eclipses.
- **Normal brightness:** outside the eclipses the median blue magnitude on series am is 12.09, 12.08, 12.06 and 12.05 (1889 to 1912, 1912 to 1926, 1932 to 1944, 1944 to 1955) and 12.07 on series dsb in the 1980s. To hide an eclipse of 0.7 mag below 0.1 mag, added light would have to make the star almost two magnitudes brighter.
- **1926 to 1932:** 0.16 ± 0.09 mag from two plates; the switch falls here.
- **1963 to 1967, Bamberg:** seven plates of seven nights show the main eclipse: 0.63, 0.60, 0.54, 0.48, 0.29 and 0.12 mag within one hour of the middle, and one in the wing. The 0.12 mag plate of 1966 does not fit. The depth is 0.50 to 0.57 mag, depending on the clock and the weights. Of 96 plates outside the eclipses, three are more than 0.25 mag faint.
- **1970, Harvard:** three cameras exposed at the same moment, in the wing of the main eclipse: 0.28 (yellow), 0.26 (blue) and 0.07 mag (red); together a depth of 0.52 ± 0.15 mag. This is one night, so it only suggests that the eclipses went on.
- **1968 to 1976, Bamberg:** no useful plate near the middle of a main eclipse. One in the wing, 1972, is 0.2 mag bright.
- **1981 to 1989, Harvard:** six plates near the main and five near the second eclipse if the old clock still held, all normal. All but one of the 71 plates come from one wide-field camera (images 30 to 60 arcsec wide). With any clock allowed, the direct fit excludes only more than 0.30 mag. We quote a quarter of the light and let ASAS-3 carry this quiet phase.
- **ASAS-3:** 0.016 ± 0.017 mag (main) in 2001 to 2004, 0.052 ± 0.017 mag (main) and 0.033 ± 0.021 mag (second) in 2005 to 2009. That may be the first sign of the return, but it is too weak to count. On any clock, more than 0.05 mag is excluded before 2005 and more than 0.08 mag (7% of the light) after. All stars that Gaia lists within an arcminute add up to about 9% of the visible light of HD 319866, so today's eclipse would still be about 0.5 mag deep there.
- **Gaia DR4:** second eclipse 0.128 mag in March 2015 (0.2 hours from the middle), 0.159 in March 2016 (0.3 hours) and 0.130 in September 2016 (0.8 hours); main eclipse 0.132 in October 2016 (1.2 hours) and 0.245 in March 2019 (1.0 hour). Blue and red light agree within 0.01 mag. The 41 transits outside the eclipses scatter by 0.01 mag.
- **TESS:** the scatter is below 0.01 mag. Neighbours' light makes the scale uncertain by some percent: the depth falls from 0.57 to 0.41 mag between apertures of 1.5 and 3.5 pixels, because a very red star of G = 14.9 lies 34 arcsec away. We take 0.03 mag as error. The 30-minute exposures of 2019 flatten the eclipse by only 0.01 mag.
- **Count without a clock:** plates with limits at least 0.76 mag fainter than the star. More than 0.25 mag faint: 1889 to 1926 19 of 485 (10 bright by as much), 1932 to 1949 80 of 823, 1981 to 1989 0 of 70; ASAS-3 2 of 904. Eclipses of 0.56 and 0.34 mag would give 46 to 71, 106 to 146, 3 to 13 and 72 to 104. In 1932 to 1949 the number is lower than for today's depth because the eclipses were shallower at the start and the end. The 19 faint points of 1889 to 1926 do not line up at any time of the orbit; 7 of them are plates of series b with the star more than 3.8 degrees from the centre (five of these from the weeks around August 1914), where faint readings are common: 9 of 50 such plates, against 4 of 109 nearer the centre.
- **Colour:** the main eclipse hides the hotter star. By our estimate today's 0.57 mag in the red light of TESS would be about 0.63 mag on a blue plate, near the 0.70 ± 0.03 of 1936 to 1944.

## Which star

- In TESS the light goes missing within 5 arcsec of HD 319866 in all six sectors. Within 35 arcsec Gaia lists stars of G = 15.0 (17 arcsec), 16.0 (23 arcsec) and 14.9 (34 arcsec). Even switched off completely, none could dim HD 319866 (G = 11.67) by more than about 0.06 mag in blue or visible light. Eclipses of 0.5 mag and more are its own, then and now.
- Neighbours can only make eclipses look shallower.

## Cause

- **Model:** two round stars with radii that add up to 0.40 of their distance fit the TESS shape (scatter 0.004 to 0.006 mag) at a tilt of about 84 degrees. Eclipses vanish once the orbit tilts to less than about 66 degrees, 24 degrees from edge-on. The stars themselves have not been measured.
- **The 3.1 hours:** if the orbit turns steadily about a fixed axis, the line of sight meets it at another point in each season, and the eclipse comes earlier or later than a steady clock says. In this simple model (circular orbit) two seasons can differ by almost any part of the orbit, and shifts of several hours are normal. An example that roughly follows the depths: the fixed axis 64 degrees from the line of sight, the pole of the orbit 20 degrees from that axis, one turn in 82.5 years. It puts the old eclipses 3.4 hours early from 1936 to 1966 without drift, and bends the clock of TESS by much less than a minute. So the shift, the steady clock within each season and the same period in both fit a turning orbit. They do not prove it, because the model has enough freedom for other shifts too. V907 Sco is similar: fixed axis about 71 degrees from the line of sight, the two orbits 26 degrees apart, one turn in 63.5 years (Zasche et al. 2023).
- **Other ideas:** added light would need a much brighter star (see "Normal brightness"). An oval orbit whose long axis turns would not weaken both eclipses together while the second stays half-way.
- **Turning at a constant rate:** a scan of the depths of all eras allows a turn of about 85 years as well as much longer ones, and none fits perfectly. We therefore give no period and no date for the next stop.
- **Third star, for:** an orbit turned by a third star is the usual explanation when both eclipses stop and return together, as in V907 Sco.
- **Third star, against or silent:** Gaia DR4 shows no disturbed position (RUWE 0.97) and no orbit or acceleration by a third star. Its solution for this star is an eclipsing-binary fit with a poor quality figure (goodness of fit 32), as expected if the depth changes during the measurements. The TESS eclipses keep to one clock within about two minutes; the spacing between the two kinds of eclipse changes by about 2.5 minutes from 2019 to 2025, which we have not studied further. A third star that shifts the eclipses by less than a minute or two would escape.

## Not used or not reached

- ASAS-SN light curves (the survey's list of eclipsing binaries gives amplitudes of 0.25 mag in V and 0.34 mag in g, without dates; its older list II/366 calls the star an uncertain rotating star with 0.21 mag in V and no period), KELT, SuperWASP and INTEGRAL-OMC light curves. The Bochum survey (2010 to 2015) does not list the star as variable at VizieR; its light curves were not opened.
- WISE single exposures: three points only. AllWISE does not list the star. Tycho-2 is based on four observations; Hipparcos and Tycho-1 do not list it.
- APPLAUSE also has five plates from La Silla (1978 to 1982) and five from other cameras (1961 to 1964): none within 1.5 hours of mid-eclipse.

## Credits

- Harvard plates: this work has made use of data provided by Digital Access to a Sky Century @ Harvard (DASCH), which has been partially supported by NSF grants AST-0407380, AST-0909073 and AST-1313370. Work on DASCH Data Release 7 received support from the Smithsonian American Women's History Initiative Pool. Citation: Grindlay et al. 2012, arXiv:1211.1051.
- Bamberg plates: funding for APPLAUSE has been provided by DFG (German Research Foundation, Grant), Leibniz Institute for Astrophysics Potsdam (AIP), Dr. Remeis Sternwarte Bamberg (University Nuernberg/Erlangen), the Hamburger Sternwarte (University of Hamburg) and Tartu Observatory. Plate material also has been made available from Thüringer Landessternwarte Tautenburg, and from the archives of the Vatican Observatory.
- The binary itself: ASAS-SN (Rowan et al. 2022, MNRAS 517, 2190; Jayasinghe et al. 2018, MNRAS 477, 3145), and VSX, operated at AAVSO.
- ASAS-3: Pojmanski 2002, AcA 52, 397. Gaia: ESA, processed by DPAC. TESS: NASA, images through TESScut at MAST.
