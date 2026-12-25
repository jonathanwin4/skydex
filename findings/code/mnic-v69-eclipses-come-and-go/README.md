# MNIC V69: data, method and limits

`verify.py` (standard library, under a minute) recomputes the quoted numbers from the tables here and writes `depth_per_season.csv`.

## Tables

| File | Content |
|---|---|
| `eclipse_points.csv` | Brightness within 9 hours of either eclipse: ASAS-SN (V, g), WISE (mean of W1 and W2) and Gaia DR4 (G). 0 = median brightness outside both eclipses, for ASAS-SN per camera set and season |
| `plates.csv` | All usable plates: 1,387 from Harvard (DASCH DR7, 1891 to 1989) and 154 from Hamburg, Bamberg, Tartu and Tautenburg (APPLAUSE DR4, 1922 to 1973). 0 = median of the plate series. "small" marks the patrol cameras |
| `tess_light_curve.csv` | TESS brightness within 9 hours of either eclipse, sectors 16, 17, 56, 57, 76, 77, 83 and 84, from the public QLP light curves (flux before detrending), averaged to 10 minutes where the images are more frequent |
| `tess_eclipse_times.csv` | Every eclipse in TESS: minutes later than the clock, from the QLP light curve and from our own photometry of the pixels (aperture of 1.6 pixels) |
| `depth_per_season.csv` | Depths for every survey and season, written by `verify.py`. ASAS-SN seasons run from April to March |
| `comparison_stars.csv` | Yearly change of the eclipse depth of MNIC V69 and 48 other known eclipsing binaries in ASAS-SN, g filter |
| `comparison_stars_plates.csv` | Eclipse depths of 19 other known binaries on Harvard plates, 1885-1939 and 1940-1992 |
| `tess_comparison_star.csv` | Time and depth of every eclipse of the nearby binary MNIC V64 (TIC 422297705) in TESS, from its public QLP light curve |
| `searches.json` | Log of the catalogue and literature searches |

## Clock

- Period 3.693602 d, middle of a main eclipse at 58750.1012 (BJD_TDB minus 2400000.5). The second eclipse comes 0.55 hours later than half-way, so the orbit is slightly oval.
- All TESS eclipses from 2019 to 2024 fall within about 4 minutes of this clock, and the ASAS-SN eclipses of 2015 to 2026 agree with it within about 8 minutes. We see no steady change of the period. The eclipse of June 1999 in VSX comes about 0.3 hours early; its time is given to 0.01 days (0.24 hours).
- The eclipses on the plates of 1925 to 1931 come about 1.5 hours early, a small part of their length. The plate fits therefore let the eclipses shift by up to 1.8 hours either way.
- We also searched the plates at every time of the orbit and with slightly different periods. Nothing stands out: chance gives as good a result in 22% (1940 to 1954), 37% (1955 to 1965) and 65% (1970 to 1989) of shuffled data sets. Artificial eclipses of 0.2 mag were found again in 30, 7 and 28 of 30 trials, of 0.3 mag in 30, 24 and 30, of 0.1 mag in only 6, 2 and 5. This search is not part of `verify.py`.

## Depths

- An eclipse is a smooth dip, depth x (1 - (h/H)^2)^n, with h the hours from its middle. H = 3.4 and n = 2.7 for all surveys except TESS, where length, shape and middle are fitted in every sector.
- **ASAS-SN, WISE:** each error includes 0.03 mag divided by the square root of the number of eclipses, because points of one eclipse share errors. The ASAS-SN depths for 2016, 2017 and 2022 come from one eclipse each, the WISE depth for 2010 too (two points, July 2010).
- **WISE alone** shows the fading at 2.7 (main eclipse) and 2.2 (second eclipse) times its error, 2014-2016 against 2022-2024.
- **ZTF** was not used: the star is near or above its brightness limit. **Gaia** caught two eclipses near the middle: a second eclipse in May 2015, 0.52 mag in G, 0.46 in BP and 0.48 in RP, and a main eclipse in 2018, seen 1.1 hours from its middle.
- **Filter and cameras:** ASAS-SN changed from V to g in 2018. In g alone the main eclipse fades by 0.029 ± 0.003 mag per year, in V alone by 0.044 ± 0.023 (weak).
- **Neighbours:** within 21 arcsec, stars add up to 13% (blue) to 31% (red) of the light of MNIC V69. ASAS-SN blends part of this, so its depths may be about 10% too small in all seasons. The TESS depths use the public light curve, which is scaled to the star's catalogue brightness. Our own photometry of the pixels gives the light lost in electrons per second: it fell to 0.64 of its 2019 value by late 2024 in an aperture of 1.6 pixels, to about 0.7 in one of 3.3 pixels, and to 0.68 in the public light curve. We quote no error for the TESS scale; it is probably 5 to 10% of each depth, and the TESS bars in the plot show scatter only. The length of the eclipses does not depend on it: a tenth of the way down, the main eclipse lasted 5.25 hours in 2019 and 4.99 in 2024, the second 5.26 and 4.95. The images of 2019 were exposed for 30 minutes, those of 2024 for 200 seconds; this explains 0.03 to 0.04 of the 0.26 to 0.31 hours, so the real shortening is about 5%.
- **Comparison star, TESS:** MNIC V64 (0.7 degrees away, 3.63935 d) was measured alike in the same sectors except 56. Its main eclipse takes 37.8% of the light in 2019 and 38.9% in 2024, its second 31.5 and 32.6%; the lengths stay within 0.04 hours (5.92 and 5.90, 5.95 and 5.92). So the public light curves do not produce the fading or the shortening of MNIC V69.
- **Comparison stars, ASAS-SN:** 48 known eclipsing binaries of similar brightness (G 11.4 to 13.4), depth (0.2 to 0.8 mag) and period, from a list of binaries whose eclipses looked shallower than in VSX. Their median change is -0.1% of the depth per year; MNIC V69 changes by -8.3 ± 1.2%. One other star (NSVS 3826535) has a similar rate with a larger error (-7.7 ± 2.9%), and one fades slowly but significantly (-1.9 ± 0.6%).

## Plates

- Errors are the scatter of the same fit at 200 other times of the orbit. The limits come from artificial eclipses added at times without an eclipse: the depth at which 95% of them look deeper than what is measured.
- The small cameras blend close neighbours. Plate by plate the star is about 0.17 mag brighter on them than on the large telescopes, so eclipses were made 15% shallower there when setting the limits.
- 1925 to 1931: nine plates near mid-eclipse, all from larger telescopes, in seven different eclipses. One of them gives 0.99 mag; the others lie between 0.37 and 0.59 mag. Without that plate the fit gives 0.67 mag, and without any one of the seven eclipses 0.67 to 0.75 mag. Of 90 plates from the same telescopes and years outside the eclipses, one is as faint (0.43 mag). At 400 other times of the orbit, with the same freedom to shift, no fit was deeper than 0.44 mag.
- 1932 to 1939 rests mostly on small cameras (0.31 ± 0.09 mag); the larger telescopes caught one eclipse near its middle.
- 1940 to 1989: the plates of 1940 to 1954 give 0.11 ± 0.05 mag and all together 0.10 ± 0.04 mag, more than at any of 200 other times in the orbit. So eclipses of about 0.1 mag may well have gone on; the plates of 1955 to 1965 and of 1970 to 1989 by themselves agree with none. All plates of 1955 to 1989 together give 0.17 ± 0.08 mag and exclude only eclipses deeper than 0.30 mag, so in those years the eclipses could have been as deep as today. Averages over 10 to 20 years could hide a short deeper phase.
- The larger telescopes alone, 1940 to 1954: 0.07 ± 0.20 mag, from three plates near mid-eclipse. Three plates of 1945 to 1947, 1.1 to 2.0 hours before mid-eclipse on the clock of today, where the eclipses of 1925 to 1931 were deepest, give 0.00, 0.02 and 0.23 mag.
- The blending on the small cameras differs from series to series: 0.1 to 0.15 mag for the largest series, about 0.45 mag for the series ai (93 plates). If all small cameras lost 35% of the depth, the limit for 1940 to 1989 would be 0.25 instead of 0.20 mag.
- 1947 to 1954 taken alone allows up to 0.45 mag; the limit for 1940 to 1954 comes mostly from 1940 to 1946.
- Only a few plates near an eclipse exist before 1925: too few for a depth.
- Of 19 other known binaries on Harvard plates, 15 keep their depth within 0.15 mag between 1885-1939 and 1940-1992; the median change is 0.02 mag. The others may have changed or drifted off their clock.

## Colour

From the two eclipse depths, the second star's surface is about 15% fainter than the first in TESS light. For that pair the same main eclipse would be 0.51 mag deep on blue plates, 0.50 in visible light, 0.48 in TESS and 0.46 in WISE. Colour cannot turn 0.5 mag into 0.1 mag.

## Cause

- **For a tipping orbit:** both eclipses became shallower in the same proportion and shorter. Added light would make them shallower, but not shorter. A slowly turning oval orbit would move the two eclipses apart, which TESS does not show beyond about two minutes.
- **Model:** two round stars of equal size (0.1165 of their distance) fit the TESS eclipses with a tilt of 86.1 degrees in late 2019 and 83.9 in late 2024. Other size ratios from 0.8 to 1.2 fit almost as well and give similar changes. The model is an illustration; the stars have not been measured.
- **Third star, for:** in TESS both eclipses run early and late together, by 2.4 to 2.5 minutes between September and late October 2024. Two independent measurements agree (correlation 0.91). A steady clock gives chi-square 224 for 95 eclipse times; one added wobble gives 56 at 189 days and 58 at 94 days. The TESS visits are too far apart to choose between them; those of March and September 2024 are 184 days apart. The same drift shows in March and April 2024 (2.2 and 2.6 minutes in 40 days), less in 2022 (1.2 and 1.5) and not in 2019. MNIC V64, measured alike, changes by 0.1 minutes or less between September and late October 2024 and scatters by 0.24 minutes over all sectors, so the drift does not come from the clock of TESS. Starspots usually shift the two kinds of eclipse in opposite directions (Tran et al. 2013, ApJ 774, 81, for contact binaries); here they move together.
- **Third star, against:** Gaia DR4 shows no disturbed position (RUWE 1.03), no orbit and no acceleration. This is a weak argument: at 1,170 pc a third star with 10% of the mass and a period of 94 days would move the pair by only about 0.05 thousandths of an arcsecond (for a total of three solar masses), probably too little for Gaia to notice.
- **How long a swing would take:** the depth passed 0.3 mag in about 1936 and again in 2024. If both are the same part of one swing, it takes about 90 years; if the eclipses return twice per swing, longer. For scale, a third star with a period of 94 days and 10% of the total mass, or 189 days and 39%, would tip the orbit once in about 90 years. This is an order of magnitude, and we give no date for a next stop.
