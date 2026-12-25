# V0654 Cassiopeiae: data, method and limits

`verify.py` (standard library, seconds) recomputes the quoted numbers from the tables here and writes `depth_per_era.csv`.

## Next main eclipses

Middle of the eclipse as seen from Earth, UT, good to about 10 minutes. The whole eclipse lasts about 16 hours, so one site sees only a part; the deepest three hours tell most. V = 10.9 outside the eclipse, about 1.6 mag fainter in the middle. The star never sets north of latitude 29 degrees and stands high on winter evenings. A camera must separate it from a star of V = 13.2 at 27 arcsec.

| East Asia, evening | North America, evening | Europe, evening |
|---|---|---|
| 2026 December 29, 13:51 | 2027 January 23, 06:57 | 2027 February 17, 00:02 |
| 2027 January 3, 12:28 | 2027 January 28, 05:34 | 2027 February 21, 22:39 |
| 2027 January 8, 11:06 | 2027 February 2, 04:11 | 2027 February 26, 21:16 |
| 2027 January 13, 09:43 | 2027 February 7, 02:48 | 2027 March 3, 19:53 |

Others follow every 4.942122 days.

## Tables

| File | Content |
|---|---|
| `plates.csv` | 4,293 Harvard plates (DASCH DR7), 1889 to 1989. 0 = median of the plate series in blocks of five years. Another 52 plates are left out because their time is known only to half a day or worse |
| `european_plates.csv` | The star and neighbours on one plate of the Hamburg astrograph (1929) and four of the Hamburg Schmidt telescope on Calar Alto (1983 to 1986), from APPLAUSE DR4, with the magnitude expected from Gaia in the colour of each plate. Flagged measurements are left out |
| `gaia_dr3_visits.csv` | 50 visits of Gaia, 2014 to 2017, in G, BP and RP |
| `gaia_dr4_values.csv` | Values copied from the tables of Gaia DR4 |
| `tess_folded.csv` | TESS light around both eclipses in sectors 17, 18, 24, 57, 58, 77, 78, 84 and 85, our own photometry of the full-frame images, electrons per second in apertures of 1.5 and 3.5 pixels |
| `tess_eclipse_times.csv` | Time and depth of every eclipse in TESS; also for the control star IS Cas |
| `neighbours.csv` | Gaia DR3 stars within 3 arcmin down to G = 15.5 |
| `comparison_stars.csv` | 68 known eclipsing binaries within 10 degrees, with depths on Harvard plates and in Gaia DR4 |
| `comparison_counts.csv` | 12 known eclipsing binaries within 12 degrees with eclipses of 0.8 mag or more: how often they are over 0.5 mag faint on sharp Harvard plates before 1926, and how often they should be |
| `depth_per_era.csv` | Depths for every source and era, written by `verify.py` |
| `searches.json` | Log of the catalogue and literature searches |

## Period

- 4.942122 d, middle of a main eclipse at 58779.3134 (BJD_TDB minus 2400000.5), from TESS. The Harvard plates of 1934 to 1956 alone give 4.94212 d on the same clock, those of 1965 to 1993 4.94210 d. An error of 0.00001 d adds up to 2 hours by 1910, so the clock holds to a few hours in the early years, unless the period changed. The limit for any clock, below, covers a shifted clock with this period; whatever the period was, the count of faint plates excludes eclipses as deep as today's.
- The GCVS lists 9.884258 d, twice this value, and so did Gaia DR3. In TESS odd and even main eclipses agree within 0.012 mag in all nine sectors, so the short period is right. Gaia DR4, VSX, ASAS-SN and the INTEGRAL-OMC catalogue (4.942089 +- 0.00032 d) give it too.

## Plates and neighbours

- **Sharp plates** have a scale of 60 to 193 arcsec per mm (series a, i, ir, ma, mc, md, mf). In 1889 to 1926 most come from the 8-inch Draper telescope (i, 163 arcsec per mm). On all others 1 mm covers 384 arcsec or more, mostly about 600. This is the coarse group.
- On sharp plates the star has a median of 11.46 mag; its blue magnitude today is 11.48 (APASS). On coarse patrol plates it reads 11.2 and on the coarse plates after 1965 10.6: neighbours are blended in. In blue light six stars within 60 arcsec add 59%, the nearest of them (27 arcsec) 12%.
- With all six blended, today's eclipse of 1.76 mag in blue would look 0.76 mag deep. The coarse plates of 1980 to 1993 show 0.73 +- 0.11 mag. So they allow an eclipse as deep as today's, but do not prove one. The dashed curve in the figure shows this blend.
- **A neighbour measured by mistake?** No: every star within two arcminutes is at least 2.2 mag fainter in blue.
- **Plates too shallow to show the eclipse?** We use only plates whose limit lies at least 1 mag below the star; half of the sharp ones before 1926 reach 13.9 mag or fainter. Of 160 sharp plates before 1926 with a limit at least 1 mag below the star, 10 have no measurement of it; all 10 lie outside the deeper half of the eclipse, so no deep eclipse hides among them.
- Another star of our search lost its eclipses on coarse plates and showed them on sharp ones at all times. This is why the early limit here comes from sharp plates only.

## Early years

- Sharp plates 1889 to 1926: -0.01 +- 0.05 mag from 13 plates in the deeper half of the eclipse, the nearest 0.7 hours before (1899, 11.43 mag) and 0.3 hours after the middle (1925, 11.36 mag). The limit (95%) is 0.15 mag if the clock is right within 6 hours, and 0.22 mag at any clock that puts five or more plates into the eclipse.
- Coarse plates 1889 to 1926: 0.09 +- 0.04 mag. A shallow eclipse of this size is not excluded, and by our simple model below one would be expected towards 1926.
- Count of plates more than 0.5 mag faint: 1 of 137 sharp ones (1 too bright by as much). Eclipses of 1.2 mag would give about 8, of 1.6 mag about 10; the chance of so few is about 0.2% or less. Coarse plates: 8 of 517 (5 too bright), expected 23 to 29.
- Hamburg, 31 August 1929, 2.8 hours from the middle, sharp: normal within 0.1 mag. Today the star is about 0.9 mag faint there.
- 1926 to 1934: only one sharp plate in the eclipse; the coarse ones give 0.01 +- 0.05 mag, blended. From 1934 to 1940 they give 0.20 +- 0.05 mag.
- 1934 to 1956: 0.24 +- 0.08 mag from only 6 sharp plates in the eclipse, 0.18 +- 0.03 mag from 96 coarse ones. The coarse plates carry this step.

## Later years

- **1983 December 9, Calar Alto:** two plates in green light, 86 arcsec per mm, 1.7 and 2.3 hours after the middle on the clock of TESS: 0.67 and 0.60 mag faint, while neighbours on the same plates agree with Gaia within 0.1 mag. In September 1985 and November 1986, outside the eclipse, the star was normal. At the same distances from the middle Gaia sees 1.18 and 1.04 mag. The discovery note puts an eclipse of 1974 one hour early on our clock; if this held in 1983, the plates would lie 2.8 and 3.4 hours from the middle, where today's eclipse is about 0.9 and 0.7 mag deep, and the difference would nearly vanish. In the simple model below, 0.67 mag at 1.7 to 2.7 hours means 0.8 to 1.1 mag in the middle. So the eclipses of 1983 were deep and perhaps still shallower than today, while the blended plates of 1980 to 1993 would allow today's depth. How much the eclipses grew after the 1980s is open.
- **Discovery note (1985):** 389 estimates on Moscow plates of 1964 to 1980, about 15 of them in eclipse. VSX lists 0.5 mag on photographic plates.
- **INTEGRAL, 2002 to 2008:** 10.85 mag outside, 11.86 in the main and 10.91 mag in the second eclipse. The published model has 17% of added light, tilt 79.7 degrees. Taken as neighbours' light, this gives 1.43 mag for the star alone (calculated here).
- **ASAS-SN** lists an amplitude of 1.35 mag, blended. The 0.22 mag of the GCVS fits none of these; we do not know its source.
- **Gaia:** two visits within 10 minutes of the middle, October 2015 and February 2016, both 1.60 mag in G and 1.76 to 1.77 in BP. The table of Gaia DR4 gives 1.53 +- 0.07 mag from its model, a range of 1.61 mag, and 0.10 mag for the second eclipse.
- **TESS:** the depth differs from sector to sector (0.84 to 1.24 mag) because the share of neighbours' light does. The light lost in the widest aperture stays within 5%.

## Comparison stars

- Rule: known eclipsing binaries from our search within 10 degrees, with eclipses found on plates of 1934 to 1955, three or more plates in eclipse before 1926 and an error below 0.1 mag there. All plates, sharp and coarse, best clock in every era.
- Depth before 1926 over depth in Gaia DR4 (blended plates against the star alone): median 80%, lowest 23% (IS Cas, whose value for 1912 to 1926 probably suffers from a wrong clock; it is 72% in 1885 to 1912). V0654 Cas measured the same way has 5%. Against the plates of 1934 to 1955 the median is 96%.
- **Counts without a clock, sharp plates only:** 12 known binaries within 12 degrees, 0.8 mag deep or more on plates of 1934 to 1955, normally brighter than 12.9 mag, are over 0.5 mag faint 94 times on 1,207 sharp plates before 1926. Their eclipses should give 98 (and noise makes them too bright by as much 6 times). So sharp plates of these years do show deep eclipses at the full rate. V0654 Cas: 1 against 10.
- A weaker test: with the clock of 1934 to 1955 carried back on sharp plates alone, the typical neighbour shows about three quarters of its depth, but about a third of them less than half. A clock that has drifted does this, which is why the count above matters more.
- QX Cas, a quarter of a degree away, is left out: on the same plates its own eclipses grow from 0.07 to 0.34 mag, and Gaia sees none. It is a known case of eclipses that stopped (Guinan, Bonaro, Engle and Prsa 2012, JAAVSO 40, 417). Two stars this close that both grow would suggest a fault of the plates, but the next three binaries in the table, 1.0, 1.9 and 2.0 degrees away, have 91 to 103% of their depth of 1934 to 1955 before 1926.

## Third star

- **Gaia DR4** has two rows for this star in `nss_two_body_orbit`: the eclipsing pair (4.94217 d) and an orbit of 566 +- 3 d seen in the star's position, 0.342 +- 0.015 mas in size, eccentricity 0.24 +- 0.07, tilt 102 +- 2 degrees, significance 22.5, goodness of fit 6.9. With the parallax of 0.601 mas the size is 0.57 au, or 0.52 au with the parallax correction proposed in DR4.
- **TESS:** against the best steady clock the main eclipses come 2 to 3 minutes late in late 2019, 7 minutes early in April and May 2020, and within 2 minutes of it from 2022 to 2024. The second eclipses do the same. The control star IS Cas (4 degrees away), measured alike, stays within 0.3 minutes, in April and May 2020 too.
- With all elements as listed in Gaia DR4 and only the size free, the fit improves from chi-square 182 (15 degrees of freedom) to 33 (14) and gives 0.64 +- 0.05 au. The same orbit started at a random date fits as well in about 14% of trials, and with a size between 0.4 and 0.9 au in 3 to 4%. Nearly the whole signal is one month: without sector 24 (April and May 2020) a steady clock already fits with chi-square 17 (13), and the orbit improves this only to 15. So TESS may support the orbit but does not prove it. The pull of the third star can shift the eclipses by another 2 to 3 minutes, which the fit leaves out.
- **Open point:** the fit needs the near and far side of the orbit swapped against the listed one. Positions alone cannot tell the two apart. The table marks that velocities were used, which should fix this; but those of this star are dominated by the 4.94-day motion, so they may not. The match is weaker for it.
- **Four published eclipse times** between 2007 and 2010: 2008.7, 2009.6 and 2010.8 fit this orbit within about 3 minutes, 2007.3 is 17 minutes off.
- **Speed, rough estimates (order of magnitude only):** with 4 to 8 solar masses for the pair the third star has about 1.5 to 2 solar masses, and it could change the tilt by at most 0.16 to 0.23 degrees a year. That is for orbits tilted by 45 degrees against each other. Gaia lists 85 degrees for the pair and 102 for the outer orbit, so they differ by at least 17 degrees; at just 17 the rate would be about 0.1. The needed rate, below, is 0.2 to 0.25. So this third star is enough at best barely, within the errors of such estimates.
- **Tilt of the pair, a simple model (not part of `verify.py`):** two round stars, sizes 0.20 to 0.26 and 0.23 to 0.29 of their distance, fit the Gaia visits at 81 to 90 degrees. Eclipses start at about 61 to 65 degrees, 0.24 mag corresponds to about 71 to 72 and 1.4 mag to about 84 to 87. That is roughly 0.2 to 0.25 degrees a year between 1945 and 2005, and at this pace the eclipses would have begun in the 1910s, too shallow to be seen at first. The tilt is now close to 90 degrees, where the change of depth is slow; beyond it the eclipses shrink again.
- **Other causes:** a turning oval orbit does not fit, since the second eclipse falls half-way (phase 0.502). Added light that fades would have to have been far brighter than the star before 1926, but its brightness on sharp plates is the same as today.
- The main eclipse alone shows the change. The second one is 0.1 mag deep today, below what the plates can show.

## Credits

- Harvard plates: this work has made use of data provided by Digital Access to a Sky Century @ Harvard (DASCH), which has been partially supported by NSF grants AST-0407380, AST-0909073 and AST-1313370. Work on DASCH Data Release 7 received support from the Smithsonian American Women's History Initiative Pool. Citation: Grindlay et al. 2012, arXiv:1211.1051.
- Hamburg and Calar Alto plates: funding for APPLAUSE has been provided by DFG (German Research Foundation, Grant), Leibniz Institute for Astrophysics Potsdam (AIP), Dr. Remeis Sternwarte Bamberg (University Nuernberg/Erlangen), the Hamburger Sternwarte (University of Hamburg) and Tartu Observatory. Plate material also has been made available from Thüringer Landessternwarte Tautenburg, and from the archives of the Vatican Observatory.
- The binary itself: Berdnikov 1985, and VSX, operated at AAVSO. INTEGRAL depths: Zasche 2010, arXiv:0911.2079, from the camera OMC of ESA's INTEGRAL.
- Gaia: ESA, processed by DPAC. TESS: NASA, images through TESScut at MAST.
