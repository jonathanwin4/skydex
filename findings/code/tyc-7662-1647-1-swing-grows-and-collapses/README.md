# TYC 7662-1647-1: tables, code, tests and limits

`python3 verify.py` recomputes every quoted number from these tables (standard library, some seconds) and stops with an error if a number or its wording in the entry differs.

| File | What it is |
|---|---|
| harvard.csv, harvard_neighbour.csv | the star and a steady neighbour of the same colour (Gaia DR4 5529559772705767296, 8 arcmin away) on Harvard plates, DASCH DR7; dmag = magnitude minus the median of the plate series |
| harvard_cycle.csv | dates of the collapses on the plates and swing just before them |
| harvard_trials.py, .csv | 300 artificial steady stars with the noise of these plates (needs numpy) |
| asas.csv, asas_neighbour.csv | ASAS-3, V band, grades A and B, aperture 1 |
| bochum.csv | Bochum Galactic Disk Survey, r and i bands, star and two neighbours (GAVO data centre, tables bgds2.lc_r and lc_i); times not corrected to the Sun (at most 0.003 beats) |
| gaia_dr4.csv | Gaia DR4 epoch photometry in G, BP and RP |
| tess.csv, tess_neighbour.csv | our photometry of ten TESS sectors, half-hour averages, three apertures |
| overtone_cepheids.csv | 133 first-overtone Cepheids of Gaia DR4 with distances good to 5% |
| cepheid_kinds.csv, cepheid_kinds.py | brightness of each kind of Cepheid at 1.638 d, from OGLE's lists for the Large Magellanic Cloud, and the script that makes it (numpy) |
| swings.csv | swing by telescope and date, with errors |
| harvard_plates.py, tess_photometry.py, make_figure.py | fetch the plates, measure TESS, draw the figure |

**Swing** is the full height of the wave. TESS: three waves of the beat plus a slope for each orbit, fitted to each sector. The other telescopes: the clock (1.638246 d) and the wave shape are held; only the size and the mean brightness are free. The shape comes from TESS in 2023; its second wave grows with the square of the first, its third with the cube. Factors assumed for the shape alone (swing against TESS light): V 1/0.60, G 1/0.843, BP 1.55, r 1.13, i 0.95. Errors of Gaia's windows of 5 to 11 points come from leaving out one point at a time.

**Growth** is the slope of the natural logarithm of the swing. Windows just before a collapse (late 2005; 2017.0 to 2017.6) lie at or below the line and are not used. With one window more Gaia gives 0.642 (G), 0.606 (BP), 0.641 (RP). Every band is compared only with itself, so no conversion between bands enters. The four rates agree (chi-square 0.6 for 3 degrees of freedom). Bochum and Gaia saw the same rise.

**Exponential or beating.** For the five TESS sectors of 2019 to 2023: exponential 1.1 in chi-square (two free numbers), straight line 954 (two), two steady waves beating against each other at best 478 (four). Gaia's windows of 2014 to 2019, rise and fall together, rule out more: two to six evenly spaced waves miss them by 709, 326, 178, 118 and 70 in chi-square for 18 windows (a separate test, not part of the scripts here). A still longer row of evenly spaced waves can copy any repeating shape; it is another way of writing down a slow modulation shaped like a saw tooth, and the light alone cannot tell this from growth that collapses by itself.

**Collapses.** 2006: weekly to monthly blocks of ASAS-3. 2017: single Gaia visits (two points each in August and December, two in October and November), mean brightness and clock held; if the clock slipped during the fall, these three values change. With a slip of 0.05 beats either way August gives 0.22 to 0.49 mag and December 0.03 to 0.06, so the fall by December is safe but its exact size is not. The low swing of early 2018 rests on seven points and hardly depends on the clock. 2011: Bochum, one night in May (0.14 mag) and two in December (0.04 mag). 2023 to 2025: TESS saw 0.171 mag in late February 2023 and 0.012 mag in late January 2025, not the fall. Harvard: the dates are the best fit for a sudden drop; other choices of plates move them within 1933.0 to 1934.3, 1939.9 to 1940.8, 1945.1 to 1945.4 and 1950.1 to 1951.0. The collapse near 1928 is weak and not quoted.

**Harvard.** A blind search from 0.7 to 20 days finds 1.6383 d as the strongest period; the next ones are its daily echoes. The wave shifts by up to 0.2 beats from one cycle to the next, so each season has its own phase; noise alone then gives a swing of about 1.25 times the error, and seasons with few plates come out too high (1952 and 1953: 13 and 11 plates). The 31 plates of 1951 to 1953 taken together give 0.18 mag, against 0.77 in 1950 (second analysis, below). We do not join the count of beats from 1950 to 2001.

A second analysis from the raw DASCH table, with its own choice of plates (734 of 1924 to 1954) and none of the scripts here, finds the same beat blindly (1.6383 d; also in each half of the years; each of the six plate series shows it) and the same four collapses. Season against season, with no cycle assumed, the drops after 1933, 1939, 1945 and 1950 improve chi-square by 10, 21, 21 and 18; the one after 1933 rests on 14 plates and would come up by chance in about one of 20 such series, the others hardly ever. With a growing swing in each cycle, leaving out any one collapse costs 23 to 140 in chi-square, depending on the collapse and the choice of plates. The growth comes out as 0.50 +- 0.07 a year. Steady stars with white noise, with slow (red) noise of 0.10 mag, with the measured scatter of the neighbour on the same plates and with that of the star itself (200 each) gain at most 27 from a cycle, the star 97; the seasons of the star in random order never fit as well (200 trials). Plates of 1970 to 1989 (81) show the beat but are too few for a cycle.

**Clock 2004 to 2026.** The faintest moment falls between 0.68 and 0.80 of a beat on a clock of 1.638246 d: early in the later years of a cycle, but we see no simple rule.

**Is it a pulsation?** Brightness free of dust W = G - 1.9 (BP - RP) with Gaia's distance: -4.33 mag, 0.12 mag above the line of first-overtone Cepheids (scatter 0.20). For 5,400 to 7,000 K the radius is 35 to 30 solar radii. A spin of 1.638 d would need 930 to 1,090 km/s at the equator, against a break-up speed of about 170 km/s; Gaia DR4 lists a line width of 17.4 +- 0.5 km/s. A companion in such an orbit would circle inside the star (13 solar radii for 10 solar masses). The only stars brighter than G 14.5 within 1.6 arcmin have G 13.6 and 14.4, both 1.3 arcmin away; the light that varies is centred on the star in TESS to 0.1 pixel (2023), and Gaia separates such neighbours. The swing of 0.46 mag rules out a faint hidden neighbour as its source.

The OGLE list of classical Cepheids in the Milky Way (3,700 stars, V473 Lyrae among them) does not contain the star; VSX calls it a spotted star. Its absence says little: OGLE's own survey covers 10.8 < I < 19.5 (arXiv:1810.09489), and the star has 9.56 in the i band of Bochum.

**Which kind of Cepheid?** In OGLE's lists for the Large Magellanic Cloud (`cepheid_kinds.csv`) anomalous Cepheids of this beat are 0.66 mag (first overtone) and 1.30 mag (fundamental) fainter than classical overtones, Type II Cepheids 2.1 mag; our star is 0.12 mag brighter than the overtones of the Milky Way. No anomalous overtone Cepheid there beats slower than 1.2 d. The star also lies only some 50 parsecs from the middle of the Milky Way's disc, where old stars are rare. Classical second overtones are 0.33 mag brighter than first ones, too little to decide; the longest beat among them there is 1.46 d.

**Not settled:** first or second overtone; what drives the growth and the collapse; why the rise since 2025 is slower so far. Within late 2026 alone (sectors 109 to 111) the growth is 0.6 +- 0.2 a year, so the usual pace may be back.
