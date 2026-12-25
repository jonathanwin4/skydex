# NSVS 1908490: data, method and limits

`verify.py` (standard library, a few seconds) recomputes the quoted numbers from the tables here and writes `depth_per_era.csv`. With `--shuffle` it also repeats the test with shuffled dates (about 2 minutes).

## Next eclipses

Middle of the eclipse as seen from Earth, UT, good to about 5 minutes. V = 11.4 outside the eclipse, 0.3 mag fainter in the middle. A whole eclipse lasts about 5 hours, so it fits into one winter night. The star (declination +59) stands high in the evening and never sets north of latitude 31 degrees. A star 2.5 mag fainter lies 4.2 arcsec away; most small telescopes measure both together, which makes the eclipse only slightly shallower.

| Eclipse | East Asia, evening | North America, evening | Europe, evening |
|---|---|---|---|
| Main | 2027 January 4, 12:07 | 2027 January 2, 02:50 | 2027 January 6, 21:25 |
| Second | 2027 January 7, 11:45 | 2027 January 5, 02:27 | 2027 January 9, 21:03 |
| Main | 2027 January 10, 11:22 | 2027 January 8, 02:04 | 2027 January 12, 20:40 |
| Second | 2027 January 13, 11:00 | 2027 January 11, 01:42 | 2027 January 15, 20:17 |

Others follow every 1.193639 days.

## Tables

| File | Content |
|---|---|
| `plates.csv` | 3,150 measurements on Harvard plates (DASCH DR7), 1889 to 1989. 0 = median of the plate series in blocks of five years. Plates whose time is known only to 0.05 days or worse are left out. The last column is the middle value of three neighbours of like brightness on the same plate |
| `comparison_stars.csv` | The same measurement on 48 known eclipsing binaries, and on this star, era by era |
| `same_plates.csv` | Eleven known binaries within 5 degrees, and this star, measured only on plates that also hold this star |
| `gaia_dr3_visits.csv` | 50 visits of Gaia, 2014 to 2017, in G, BP and RP. Colours are left out for two visits with faulty values |
| `gaia_dr4_values.csv` | Values copied from the tables of Gaia DR4 |
| `tess_folded.csv` | TESS brightness over one orbit, sectors 58 (2022) and 85 (2024), apertures of 1.5 and 3.5 pixels, our own photometry of the full-frame images |
| `tess_eclipse_times.csv` | Time and depth of 80 eclipses in TESS. The depth is that of a fitted cusp, about 0.02 mag deeper than the folded curve |
| `neighbours.csv` | Gaia DR4 stars within 100 arcsec down to G = 16 |
| `depth_per_era.csv` | Depths for every source and era, written by `verify.py` |
| `searches.json` | Log of the catalogue and literature searches |

## Clock

- Middle of a main eclipse at 56646.8895 (BJD_TDB minus 2400000.5), period 1.193639 d, good to about 0.000001 d. This adds up to about an hour by 1885, a fifth of the length of an eclipse. The eclipses of TESS and Gaia follow this clock within 4 minutes.
- **The period may have changed.** On the plates of 1965 to 1993 both eclipses come early, by 40 to 50 minutes at best fit (30 to 60). A slow drift of this kind would add up to several hours before 1955. So the depths on today's clock are not enough by themselves, and we looked for eclipses at every clock.
- In every era we took the strongest pair of equal dips half an orbit apart, at any time in the orbit, for periods within 60 parts per million and for drifts of up to 0.3 orbits at the ends of the era:

| Years | Strongest pair (mag) | At most, 95% | Signal over error | Shuffled dates: median, 95% below | With today's eclipses added: at least |
|---|---|---|---|---|---|
| 1885-1912 | 0.05 | 0.09 | 3.0 | 2.9, 3.7 | 10.9 |
| 1912-1926 | 0.08 | 0.14 | 3.4 | 2.9, 3.9 | 8.0 |
| 1926-1934 | 0.04 | 0.07 | 2.5 | 2.5, 3.3 | 14.5 |
| 1934-1943 | 0.05 | 0.08 | 3.3 | 3.1, 4.0 | 14.0 |
| 1943-1955 | 0.06 | 0.10 | 4.6 | 3.1, 4.0 | 16.1 |
| 1965-1993 | 0.21 | | 9.4 | 3.3, 4.6 | 10.1 |
| 1885-1955 on one clock | 0.04 | 0.05 | 5.0 | 3.6, 4.5 | 33.6 |

- **Test of the limits:** we planted double dips exactly as deep as each limit at random clocks. In four eras the search then finds more than it really found in at least 95% of the cases. For 1943 to 1955 this needs 0.10 mag instead of the 0.09 of the formula, so we quote 0.10.
- **A changing period** that fits TESS, Gaia and the plates of 1965 to 1993, followed back to 1885 as a parabola with all cycle counts, gives 0.03 +- 0.01 mag at most.
- **A faint double dip of 0.04 mag may be real.** It stands slightly above shuffled dates in 1943 to 1955 and in all early years together, two to three hours before today's clock. More than half of it, 0.02 mag, is expected without any eclipse: the two stars are oval, and Gaia and TESS show the wave this makes. The rest may be chance or a grazing eclipse.
- Odd and even eclipses in TESS are equal within 0.002 mag, so the period is not twice or half of the true one.

## Errors on the plates

- 48 known eclipsing binaries of our search have G = 10.7 to 11.8, periods of 0.8 to 1.6 days and Gaia DR4 depths of 0.25 to 0.40 mag. One of them, HD 319866 (ASASSN-V J173005.67-335457.2), has eclipses that come and go; the other 47 are steady.
- The depths of the steady stars scatter from era to era by 1.31 (main) and 0.93 (second eclipse) times their formal errors. All errors for NSVS 1908490 are multiplied by 1.31. They are never smaller than the spread found when whole eclipses are drawn anew.
- **The comparison stars lie elsewhere in the sky** (none within 20 degrees, 20 of them in the south), so they test the archive and not these very plates. For that we took known binaries within 5 degrees with periods of 0.6 to 3 days and Gaia depths above 0.25 mag, and used only plates that also hold this star. Strongest pair of dips at the period of Gaia DR4, in mag (errors 0.02 to 0.06; a dash means fewer than 80 plates):

| Star | Degrees away | Gaia, main | 1885-1925 | 1926-1942 | 1943-1954 | 1965-1992 |
|---|---|---|---|---|---|---|
| ZTF J022141.06+584544.6 | 0.6 | 0.35 | 0.22 | 0.29 | 0.27 | 0.24 |
| NSVS 1916261 | 1.5 | 0.79 | 0.67 | 0.65 | 0.68 | 0.56 |
| NSVS 1917782 | 1.6 | 0.44 | 0.33 | 0.34 | 0.34 | 0.42 |
| NSVS 1908107 | 1.8 | 0.29 | 0.26 | 0.25 | 0.31 | 0.23 |
| V1070 Per | 2.5 | 0.35 | 0.24 | 0.27 | 0.20 | 0.22 |
| GSC 04047-01201 | 3.0 | 0.51 | 0.36 | 0.42 | 0.43 | 0.48 |
| V1166 Cas | 3.2 | 0.60 | 0.57 | 0.57 | 0.58 | 0.57 |
| V1362 Cas | 4.7 | 0.45 | - | 0.38 | 0.34 | 0.34 |
| GPX-TF8A-330 | 4.7 | 0.52 | 0.30 | 0.33 | 0.25 | 0.29 |
| ASASSN-V J021448.94+541330.0 | 4.8 | 0.53 | 0.49 | 0.57 | 0.56 | 0.54 |
| WISE J021150.5+541631 | 4.8 | 0.37 | 0.25 | 0.32 | 0.37 | 0.46 |
| **This star** | 0.0 | 0.32 | 0.05 | 0.04 | 0.05 | 0.21 |

- **No eclipses lost by our cuts.** Of the plates of 1885 to 1955 left out for large errors or shallow limits, 46 and 55 lie within an hour of mid-eclipse; 45 and 60 are expected by chance. Without any cut on quality, 3,512 plates give 0.01 +- 0.02 and 0.00 +- 0.02 mag. Plates that reach magnitude 12.5 but list no star here are not more frequent in eclipse either (8 of 58, 8 expected).
- **Neighbours:** we also measured the star against three neighbours of like brightness on the same plates. This gives the same result, but -0.08 and -0.05 mag in 1912 to 1926. In that era the neighbours themselves happen to be 0.07 mag fainter at these times. The neighbours share only about a fifth of the star's plate errors, so subtracting them adds noise; we quote the star's own brightness.
- **Sharp and coarse plates** (sharp: series a, c, i, ir, j, ma, mc, md, mf, bm, rh, rl): 1885 to 1955 sharp 0.01 +- 0.02 and 0.00 +- 0.02 mag, coarse 0.04 +- 0.02 and 0.02 +- 0.02. The median magnitude is 11.85 to 11.96 on sharp plates, 11.96 to 12.02 on coarse ones and 11.90 after 1965; the blue magnitude today is 11.99 (APASS).
- **Counting faint plates** (0.2 mag or more too faint), with no eclipse shape. Within 75 minutes of mid-eclipse: 18 of 46 plates in 1965 to 1993 and 34 of 452 before 1955. Outside the eclipses: 12 of 222 and 142 of 1,733.
- **The same count without any clock:** before 1955 there are 224 faint and 222 bright plates; today's eclipses would make about 380 faint ones (350 to 410). So this count excludes them whatever the period does. For 1965 to 1993 it is too small to decide alone: 26 plates are faint, about 17 are expected without eclipses and 32 (22 to 43) with today's.
- **1965 to 1993, eclipse by eclipse:** 48 different eclipses are covered to at least half depth, and the star is fainter than normal in 42 of them. With the nights shuffled 400 times the pair of dips never exceeds 0.10 mag; the real one has 0.22.

## Change of cameras

- The cameras that carry the years up to 1955 (series ac, ai, i, rh, a, c) took hardly any after 1965; from then on nearly all plates come from the small Damon cameras (dnb, dnr, dny). Only three sharp plates were taken after 1965.
- The 47 steady stars cross this change without a jump: depth in 1965 to 1993 over depth in 1885 to 1955 is 1.07 (median). Of 40 stars measured to better than 0.06 mag the largest value is 1.36; poorly measured ones reach 2.4. NSVS 1908490: 4.4.
- **European plates** (APPLAUSE DR4) do not help: in 1945 to 1965 they give 0.27 +- 0.20 and 0.32 +- 0.13 mag, too uncertain to set beside Harvard's 1943 to 1955.

## Today

- **Gaia DR4** (table `vari_eclipsing_binary`): 0.321 +- 0.008 and 0.297 +- 0.004 mag, a model of all visits of 2014 to 2020. In the public visits of Gaia DR3 one lies 21 minutes from the middle of a main eclipse (0.31 mag) and one 12 minutes from that of a second (0.29). The depth is the same in blue, green and red light, so colour does not explain why the blue plates show nothing.
- **Gaia DR4** (table `nss_two_body_orbit`): one row, the eclipsing pair itself: 1.193638 d, tilt 76.5 +- 1.8 degrees, about 22,800 and 22,200 K, both radii together 0.56 of the distance between the stars. The table has no orbit of a third star, and the star is not in the tables for accelerated motion, several orbits, resolved pairs or velocity trends. RUWE is 1.05.
- **Distance** about 2,200 parsecs, 2.2 mag of dust in front (Gaia DR4). The spectral type OB- comes from the Hamburg-Case survey (LS V +58 3, Hardorp et al. 1965).
- **TESS:** 0.254 and 0.242 mag in 2022, 0.253 and 0.240 in 2024 in the small aperture, 0.226 to 0.229 and 0.215 to 0.218 in the wide one, which takes in more light of neighbours. Sector 18 (2019) is spoiled by stray light. Apart from the eclipses there is only the wave of the oval stars; any other regular signal is below 0.001 mag.
- **VSX:** V = 11.35 to 11.65, second eclipse 11.63, from observations of December 2013. The eclipses were as deep then as in Gaia.

## Cause, rough estimates only

- **Tilt:** two equal round stars of the listed size give 0.30 mag at 76.5 degrees, as Gaia sees, and no eclipse below 56 degrees. The limits of 1943 to 1955 mean a tilt below about 68 degrees, the plates of 1965 to 1993 about 73. That is 0.15 to 0.2 degrees a year on average.
- **One swing:** a tipping orbit does not tip steadily, it swings to and fro. A single swing with a full turn of 200 to 400 years fits all depths of the table: below 68 degrees until about 1950, fastest (0.3 to 0.4 degrees a year) in the following decades, and near its turning point at about 77 degrees now. Turns of 150 years or less and of 1,000 years or more fit badly; 600 years is just possible. In many of these fits the eclipses get shallower again within the next decades.
- **Third star:** with 16 solar masses for the pair, a full turn of 200 to 400 years needs a third star of 1 solar mass in an orbit of about 45 to 115 days, of 2 in 50 to 140 days or of 8 in 80 to 215 days, for angles of 15 to 75 degrees between the orbits (standard formula for a pair turned by a distant third star; computed in `verify.py`). Wider orbits turn the pair too slowly to have come to a halt by now. AH Cephei and IU Aurigae, hot pairs with periods of 1.8 days, and V0685 Centauri with 1.19 days are known to change their eclipses; Baum et al. 2025 ascribe this to third stars.
- **Not growing at the moment:** between 2022 and 2024 the depth in TESS changes by less than 0.005 mag; 0.2 degrees a year would add about 0.01. A turning orbit slows down near its largest tilt, so this fits the swing described above, but it does not prove it.
- **Added light:** a brighter neighbour or companion could have hidden the eclipses, but the star would have been 0.6 mag (weakest limit, 1912 to 1926) to 2 mag brighter. Its brightness is the same within about 0.1 mag.
- **A wrong star on the plates** is excluded: the images of 1885 to 1955 centre on this star's place (median offset below 1 arcsec, typical distance of a single image 2.6 arcsec) and have its brightness. The only other star within 20 arcsec down to G = 16 is 2.5 mag fainter.

## Credits

- Harvard plates: this work has made use of data provided by Digital Access to a Sky Century @ Harvard (DASCH), which has been partially supported by NSF grants AST-0407380, AST-0909073 and AST-1313370. Work on DASCH Data Release 7 received support from the Smithsonian American Women's History Initiative Pool. Citation: Grindlay et al. 2012, arXiv:1211.1051.
- The binary itself: VSX, operated at AAVSO, with the search of the Northern Sky Variability Survey by J. S. Shaw and co-workers and the period, type and V range by M. Muro (2014). NSVS: Wozniak et al. 2004, AJ 127, 2436.
- Hamburg, Bamberg and other European plates: APPLAUSE DR4.
- Gaia: ESA, processed by DPAC. TESS: NASA, images through TESScut at MAST.
