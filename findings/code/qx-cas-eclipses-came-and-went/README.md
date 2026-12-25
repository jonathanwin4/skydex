# QX Cassiopeiae: data, method and limits

`verify.py` (standard library, about 15 seconds) recomputes the quoted numbers from the tables here and writes `depth_per_era.csv`.

## Tables

| File | Content |
|---|---|
| `plates.csv` | 5,504 Harvard plates (DASCH DR7), 1889 to 1989, with the middle value of up to three neighbour stars on the same plate. 0 = median of the plate series in blocks of five years. Plates whose time is uncertain by more than 0.05 days are left out |
| `comparison_stars.csv` | 36 known eclipsing binaries within 10 degrees: depths on Harvard plates in 1885-1926 and 1934-1955, on sharp and coarse plates, and in Gaia DR4 |
| `same_plate_neighbours.csv` | QX Cas, V0654 Cas and 17 other binaries within 3.5 degrees (period over a day, later depth at least 0.15 mag and five times its error, at least seven early plates in eclipse): main eclipse on the plates of 1899-1924 and 1930-1955 that also show QX Cas |
| `photometry_1979_1982.csv` | The 30 measurements in V published by Moffett and Barnes (1983, IBVS 2413) |
| `tess_light_curve.csv` | Our photometry of TESS full-frame images, sectors 18 (November 2019) and 85 (November 2024), aperture of 2.5 pixels |
| `gaia_dr4_values.csv` | Values copied from the tables of Gaia DR4 |
| `depth_per_era.csv` | Depths for every source and era, written by `verify.py` |
| `searches.json` | Log of the catalogue and literature searches |

## Period and clock

- 6.00467 d, middle of a main eclipse at MJD 31503.20 (Sun-centred), second eclipse 0.364 of a period later: all from the plates of 1936 to 1955. The epoch in the General Catalogue (JD 2435755.0, 1956, 6.00471 d) falls on the same main eclipse within a quarter of an hour, though it is given only to a tenth of a day. The period is good to about 0.00004 d, which adds up to about two hours by 1981 and by 1904.
- The eclipses of 1924 to 1936 come about 1.4 hours early on this clock. With the catalogue period the difference nearly vanishes. Carried back to 1905 the clock may be off by two or three hours, which is why the limit for any clock is quoted too.
- Today the clock is uncertain by several hours. TESS was therefore searched at every phase.
- The second eclipse stays at 0.364 to 0.372 of a period after the main one, so the orbit is oval, and it did not turn noticeably in its own plane between 1924 and 1955.

## Depths

- The dip has a fixed smooth shape of 8 hours. Depth = its best height, after subtracting the middle value of the neighbours (magnitudes 9.6, 10.5 and 11.2 on the plates, 8 to 9 arcminutes away). Only plates with two or three neighbours are used in the table.
- Errors come from redrawing whole orbits, because plates of one night share their faults. Eclipses count, not plates. As a check, the same dip fitted at some 45 places of the orbit without an eclipse scatters by 0.02 to 0.07 mag, about as much as the quoted errors (1930 to 1934: 0.05 mag, a little more).
- **Neighbours alone** on the same clock: between -0.09 and +0.03 mag in every era. In 1924 to 1930 they stand at -0.09 +- 0.02 during the main eclipse; without this correction the main eclipse of QX Cas there is 0.05 +- 0.05 instead of 0.13 mag. This is why the start is given as around 1930.
- From 1936 to 1955 the star is missing on 5 of 61 plates taken near mid-eclipse, so these depths may be slightly too small.
- **Published depths:** the General Catalogue lists V = 10.18 outside, 10.70 and 10.50 in the eclipses, so 0.52 and 0.32 mag, as on our plates. The abstract of 2012 quotes about 0.32 and 0.28 mag from early light curves. Erleksova et al. 1960 (Peremennye Zvezdy 13, 41) plot the 20 photoelectric measurements of 1956 (Sandage 1958): 10.45 to 10.93 mag in B, so 0.48 mag. The light curve of 1969 we have not read, and why the first number of 2012 differs stays open.
- **Other old plates:** the same paper of 1960 gives 327 estimates on Moscow plates of 1937 to 1941: 9.81 mag outside, 10.11 and 10.04 in the eclipses, so 0.30 and 0.23 mag. The same paper has 0.31 and 0.24 mag from Odessa plates of 1952 to 1959, and 0.22 and 0.12 mag from Stalinabad plates of 1941 to 1958, shallower than the photometry of 1956. The authors warn that the scales of their observers differ, so these depths do not test the growth. Its earliest minimum is of October 1933 (Kippenhahn 1955, a small dimming).

## Sharp and coarse plates

- Coarse here means the small patrol cameras (series ac, ai, ay, fa and others) with star images of 70 arcsec or more; on sharp plates they are mostly 17 to 55 arcsec wide.
- Neighbours add little light: Gaia's stars within 40 arcsec have 4% of the star's blue light, within 90 arcsec 8%, within 120 arcsec 18%. The star reads 10.4 mag on sharp and 10.5 mag on coarse plates. Blending would make eclipses shallower, but the same cameras show 0.4 mag after 1936.
- **1938 to 1942:** sharp plates give 0.33 mag, coarse ones 0.46 +- 0.09. The sharp value rests on only three eclipses, in January and February 1941; its small formal error (0.03) does not cover the difference between eclipses. We see no contradiction.
- The 36 steady binaries read the same on both kinds: sharp over coarse 1.05 (typical range 0.91 to 1.17). On plates they typically show 83% of the range that Gaia measures.
- **Sharp plates before 1924** alone: main -0.02 +- 0.14 from 3 eclipses, second -0.10 +- 0.10 from 2. They exclude eclipses as deep as those of the 1940s, but not shallow ones.
- **Chosen by the image itself** (narrower than 60 arcsec, any camera, against the neighbours): main 0.12 +- 0.03 mag from 11 eclipses in 1899-1924, 0.63 +- 0.11 from 3 in 1942-1955. The early value is three times the scatter of the same dip at places of the orbit without an eclipse, but only as large as this scatter (0.05 mag) when the neighbours are left out, and all other plates of 1899-1924 give -0.02 +- 0.03 mag. So it is a hint of a shallow early eclipse at most.

## Before 1924

- On our clock: main 0.04 +- 0.03, second 0.02 +- 0.03 mag; limits (95%) 0.08 and 0.07 mag.
- On any clock (start free, period free by 100 parts per million): limit 0.15 mag for each eclipse. The best pair of dips scores 4.0; shuffled plates reach 3.4 to 5.0. Planted eclipses of 0.20 and 0.15 mag score 11 to 14.
- **No faint points were thrown away:** with no cut at all (no flag, error, depth or time limit), 61 measured plates of 1885-1924 fall in the inner half of the main eclipse. Their median dimming is 0.04 mag, and 2 of them are over 0.3 mag faint, as many as chance gives (6% outside the eclipse). In 1936 to 1955 it is 41 of 65. Only 2 early plates there have no measurement of the star.
- One camera series (ac) covers the whole change: main 0.01 +- 0.02 (1898-1924), 0.22 +- 0.04 (1924-1936), 0.41 +- 0.04 (1936-1955); second 0.01, 0.16, 0.27.
- **V0654 Cassiopeiae**, 0.26 degrees away, also shows no eclipses before 1926 and deep ones today. Stars whose eclipses appear or vanish are rare (5 to 11 among 5,405 binaries that we checked on Harvard plates), so the chance of one so close to QX Cas is only about 1 in 4,000 to 9,000. Two such stars side by side would suggest a fault of the plates. The tests speak against it:
  - **Same plates, same years:** of the plates of 1899-1924 that measure QX Cas, those in eclipse show the seven other binaries of similar brightness (within 1 mag, periods 1.5 to 12.4 days) at 84 to 123% of their later depth: UU Cas (1.0 degrees away) 123 +- 9, Gaia DR3 429613144702666880 (1.8) 115 +- 11, V0375 Cas (1.9) 105 +- 4, QQ Cas (2.0) 89 +- 6, WISE J000544.5+591516 (2.1) 101 +- 8, MU Cas (2.2) 118 +- 12, CzeV4079 (3.1) 84 +- 17. QX Cas shows 7 +- 6%. Seven more of similar brightness show no clear eclipse on the later plates either, so they test nothing. The ten fainter ones agree with 100% within their larger errors, except V0362 Cas (13.0 mag, only 8 plates, 38 +- 29%); V1461 Cas needs a clock of its own in each era, which favours deep values a little. Nine binaries with periods under a day, all fainter, are not in the table because they depend most on an exact clock: six show 85 to 119%, three 47 to 63% (errors 15 to 30%). Their periods are fitted on all plates of 1889-1955.
  - **Times:** the eclipses of UU Cas, WISE J000544.5+591516 and MU Cas keep the same clock to about one hour from 1899 to 1955. So the early plates carry no common error of half a day, and a constant error would not matter for the limit on any clock.
  - **Planted eclipses** of 0.50 and 0.30 mag in the real early points of ten neighbours come back as 0.47 to 0.55 and 0.21 to 0.37 mag.
  - **Right star:** on early and late plates alike the measured image lies 3 to 4 arcsec (median) from QX Cas, at the same brightness (10.47 and 10.49 mag).
  - That QX Cas changes at all does not rest on the plates: TESS and Gaia show no eclipses of a star listed with 0.52 mag. The two stars are not neighbours in space (about 2,700 and 1,600 pc).
- **36 steady binaries within 10 degrees** (`comparison_stars.csv`): the typical one shows 92% of its later depth before 1926. The lowest, IS Cas (49%), probably suffers from a clock that drifted. In V1461 Cas the two eclipses slide against each other within decades; its depth is steady, its timing is not.

## The end

- Harvard, 1955 to 1965: only two plates in eclipse. One, 1.1 hours before the middle of a main eclipse in August 1963, shows normal brightness (-0.04 +- 0.11 mag against the neighbours). The main eclipse may already have been shallower than in the 1940s, but one plate decides nothing.
- Harvard, 1965 to 1980: 0.16 +- 0.09 mag from 5 eclipses; 1980 to 1993: 0.05 +- 0.09 mag from a single main eclipse. Both are weak.
- Moffett and Barnes (1983) took 30 measurements from 1979 to 1982 in V. Outside the eclipses they scatter by 0.026 mag. In December 1979, 1.3 hours after our mid-eclipse, the star was 0.09 mag faint; on 1981 August 5 it faded within five hours from normal to 0.06 and 0.13 mag, the last point 2.2 hours before our mid-eclipse, or 3.6 hours by the phases printed in the paper (the clock is uncertain by about two hours by then). They give no comment on the depth. So a shallow main eclipse was still there in 1981. The measurements near the second eclipse show nothing deeper than about 0.03 mag.
- Guinan et al. (2012): more than 110 nights in five colours, all phases, no eclipses.
- **Gaia DR4:** 97 visits from 2014 to 2020, whole range 0.026 mag in G. Not listed as eclipsing. 17 velocities between -215 and +39 km/s: hot stars with blended lines are difficult for Gaia, so this shows only that the close pair is still there.
- **Kind of stars:** B1 and B1 in SIMBAD, B1 and B3 in the abstract of 2012.
- **TESS:** no dip of 8 hours that repeats with the period is deeper than 0.004 mag at any phase. Neighbours inside the aperture add roughly a tenth of the light. The star varies irregularly by about 1%. Davenport et al. (2021, AJ 162, 189) find a weak wave with the 6-day period, a 1.7-day variation and possible 1.04-day eclipses, perhaps of another star in the same pixels.

## Cause

- Eclipses in an oval orbit that turns in its own plane change their spacing, and near the edge of visibility one grows while the other fades. Here both grew together with fixed spacing. That speaks for a tilting orbit.
- The known way to tilt an orbit within decades is a third star close by. The authors who reported the end named such a star as the more likely cause (abstract of 2009, seen in an extract). It has not been shown.
- Gaia DR4 lists no orbit, acceleration or velocity trend. Its table of multiple stars pairs QX Cas with Gaia DR4 2011888476746983424 (G = 13.7, 3.7 arcsec away, same parallax and motion), about 10,000 au from it at 2,700 pc. Such a wide companion would need far longer than a century.
- **Rough estimate, not a measurement:** an 8-hour eclipse in a 6-day orbit means that the pair eclipses while its orbit lies within about 10 degrees of edge-on. Crossing that band in 55 to 80 years takes 0.25 to 0.37 degrees a year. At this pace a full turn takes centuries (HS Hydrae and SS Lacertae: about 600 years each in the literature). When the eclipses return depends on the direction of the turning axis, which is unknown.

## Credits

- Harvard plates: this work has made use of data provided by Digital Access to a Sky Century @ Harvard (DASCH), which has been partially supported by NSF grants AST-0407380, AST-0909073 and AST-1313370. Work on DASCH Data Release 7 received support from the Smithsonian American Women's History Initiative Pool. Citation: Grindlay et al. 2012, arXiv:1211.1051.
- Photometry of 1979 to 1982: Moffett and Barnes 1983, Information Bulletin on Variable Stars 2413.
- Gaia: ESA, processed by DPAC. TESS: NASA, images through TESScut at MAST. Catalogues: GCVS and VSX, operated at AAVSO, through VizieR.
- Precedents: V907 Sco (Lacy et al. 1999, AJ 117, 541), SS Lac (Torres 2001, AJ 121, 2227), HS Hya (Davenport et al. 2021, AJ 162, 189), V491 Sco (Coolican 2026, Zenodo 24842129), and on Skydex tic-333716609 and gaia-dr4-tic134100174-disappearing-eclipses-quadruple.
