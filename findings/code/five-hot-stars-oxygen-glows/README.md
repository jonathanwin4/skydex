# Five very hot stars in faint oxygen glows: files behind the entry

`python3 verify.py` recomputes the quoted numbers from these tables and compares them with `results.json` (standard library, a few seconds).

PG 0834+501 is measured in the same way and stays in the tables, marked as not counted in `stars.csv`, `picture.csv`, `gas_speed.csv` and `regions.csv`: the gas there is real, its link to the star is not shown.

| File | Content |
|---|---|
| `stars.csv` | Positions and parallaxes (Gaia DR4), types and published temperatures with their sources. Distance = 1000 / (parallax minus the listed bias). `counted` is no for PG 0834+501 |
| `picture.csv` | Our NSNS measurements: mean 5007 brightness within 6 arcmin of the star minus the mean 16 to 30 arcmin away, its scatter over the field, and a round Gaussian fitted to the glow (peak, centre, width) |
| `picture_rings.csv` | 5007 and H-alpha brightness in rings around each star, in rayleighs as published |
| `spectra_glows.csv`, `spectra_no_line.csv`, `spectra_empty_1.csv`, `spectra_empty_2.csv` | One row per spectrum: instrument, plate or tile, distance and direction from the centre, brightness of the 5007 and 4959 lines with errors, in 1e-17 erg/s/cm2/arcsec2 (1.35 rayleighs at 5007) |
| `no_line.csv` | The three glows whose spectra show no line: brightness in the picture and the 5007 brightness it predicts (1 rayleigh = 0.742 of the units above) |
| `control_wavelengths.csv` | The same inside-minus-outside difference at 38 wavelengths without a line. Its scatter sets the error of the line |
| `lamost.csv` | 5007 brightness from LAMOST spectra at four of the five stars, WDJ0524+1832, two known nebulae and LAMOST J0450-0315, and from DESI and SDSS with the same fit and radius. Not used in the entry's numbers |
| `lines_by_instrument.csv` | 5007, 4959, H-beta, H-alpha and [N II] 6583 by position and instrument, errors already scaled |
| `mean_spectra.csv` | Mean spectra of the figure, 3 angstrom bins, vacuum wavelengths |
| `gas_speed.csv` | Speed of the 5007 line relative to the Sun |
| `regions.csv` | Centres, radii, what each region is and how the empty positions were chosen |
| `search_scores.csv` | Brightness score of every searched star and random spot. Part 1: 118 very hot white dwarfs. Part 2: 1,045 more hot white dwarfs and hot subdwarfs. Part 3: 31 close pairs with a hot star. Only the five stars and PG 0834+501 are named; PG 0834+501 is in parts 1 and 3 |
| `random_fields.csv` | For 54 fields of 3.75 degrees: cells with a contrast at least as high as each glow, and cells that also have the centre of such a blob as close as the star has |
| `results.json`, `searches.json` | The quoted numbers; catalogue and literature searches |

## Pictures and licence
No NSNS picture or pixel map is included. NSNS pictures are under CC BY-NC-SA 4.0 and Skydex content is under CC BY 4.0, so the figure is drawn from our own measurements of DESI and SDSS spectra. The pictures can be seen at https://simg.de/nebulae3/dr0_2/ (Northern Sky Narrowband Survey, S. Ziegenbalg).

## NSNS
- Data release 0.2, linear files. Faint light sits close to the floor of the files, which squeezes low values.
- Brightness is good to a factor of 2: along each glow the spectra show 0.7 to 2.0 times the light the picture shows, and the instruments differ by as much on the two known nebulae.
- The score in `search_scores.csv` comes from the survey's 8-bit pictures: mean within 1 to 5 arcmin minus the brightest of eight sectors 12 to 24 arcmin away, in grey levels. Above 4 counts as a clear glow.
- The five come from all three parts: PG 0046+078 and HS 0615+6535 from part 1, WDJ0809+1924 and TON 353 from part 2, PG 1629+081 from part 3, where 8 of 31 stars and 0 of 31 random spots pass. Many of the stars that pass sit in known nebulae.
- In part 2 a second set of spots, 1.2 degrees from each star, passes 20 times out of 1,045.

## Which glows were checked with spectra
We looked at spectra near 20 stars that sit in a glow.

| Outcome | Stars |
|---|---|
| Line clearly there, counted | 5: PG 0046+078, WDJ0809+1924, PG 1629+081, TON 353, HS 0615+6535 |
| Line clearly there, not counted | 1: PG 0834+501 |
| Line there, already listed by others | 3: LAMOST J045044.80-031518.9 (HASH 34308), PG 0906+597 (PaElPos J0910.3+5930 on AstroBin), PG 0948+534 (WPS 54) |
| No line, although the picture led us to expect one | 3: WDJ0228+1520 (HASH 22327, 'new candidate'), WDJ1705+2120, WDJ1739+3708 |
| Too few or too noisy DESI and SDSS spectra to tell | 8: WDJ0505+0158, WDJ0513+1147, WDJ1825+7755, WDJ2048+3951 (HASH 22474, 'new candidate'), KPD 0552+1903, WDJ2251+3300 (not blank: 2.7 sigma), and two already listed by others, WDJ1756-0722 (KinPau 1) and WDJ0524+1832 (HASH 34319) |

The three without a line, 5007 brightness in 1e-17 erg/s/cm2/arcsec2 with the picture's prediction (good to a factor of 2) in brackets: WDJ0228+1520 0.10 +- 0.06 (0.27), WDJ1705+2120 0.03 +- 0.06 (0.26), WDJ1739+3708 -0.03 +- 0.08 (0.22). At WDJ0228+1520 the glow in the picture is itself only 1.8 times the scatter of its field. If the pictures overstate these glows by the full factor of 2, a line too faint for these spectra is not excluded.

LAMOST spectra are not used. Our fit to them gives 1.3 sigma at PG 0046+078, 1.0 at WDJ0809+1924, 1.2 at PG 1629+081, 0.7 at TON 353 and 0.5 at WDJ0524+1832, which has no DESI or SDSS spectra. Nearly all are spectra of stars and their flux scale is not fixed, so a faint line can be lost: at the known nebula PG 0948+534, where SDSS and DESI show the line at 11.5 sigma, LAMOST gives 1.5.

LAMOST is not blind to such light: at the brighter known nebula EGB 6 it gives 3.3 sigma. Its errors don't cover what is lost: taken at face value, LAMOST's brightness is far below that from DESI and SDSS at PG 0046+078 (0.07 +- 0.05 against 0.59) and at PG 0948+534 (0.11 +- 0.07 against 0.67). At these two there are too few LAMOST spectra farther out to subtract. `lamost.csv` holds the numbers; its radii, up to 13 arcmin, and its line fit are not those of the main measurement, so its DESI and SDSS values differ from the entry's.

## Spectra
- DESI DR1; SDSS DR17 (SDSS and BOSS spectrographs) and DR20 (SDSS-V). The fibres sit on other targets; the line comes from gas in the same direction. The target's own lines are masked, starlight is removed with templates made from stars outside the region.
- For each instrument: weighted mean inside minus weighted mean 22 to 60 arcmin away on the same plates or tiles, then the instruments are combined by weight.
- `SDSS` in the entry's table means all three SDSS spectrographs together.
- PG 1629+081 has DESI spectra only; a random 80 of those inside the glow were taken, 51 of them usable. HS 0615+6535 has DESI and one SDSS-V spectrum too noisy to count.
- PG 0834+501 (not counted): 7.2 sigma, nearly all of it from BOSS, on four plates that each show it; DESI alone reaches 2.1 sigma.
- TON 353: BOSS (6.5 sigma), SDSS-V (4.6) and DESI (4.2) show the line, the oldest SDSS spectra don't (0.5). The DESI value depends on how the line is fitted, 2.6 to 4.2 sigma, so the entry says 3 to 4. The instruments disagree on its brightness by more than their errors.
- 4959 is below 3 sigma in four of the five. Only PG 0046+078 (4.4 sigma) and the sum show it clearly.
- Controls: 41 empty positions, of which 8 were drawn at random without looking at the picture and 33 were kept only where the picture shows no glow. Two known nebulae, EGB 6 (19 sigma) and Hewett 1 (103 sigma).
- H-alpha is also brighter near all five stars, not at PG 0834+501.

## Chance alignments
`random_fields.csv` uses fields around randomly drawn stars of the search, with known nebulae and the inner 15 arcmin left out; 50 of the 54 have enough usable sky. The shares are scaled to 1,163 stars. Expected accidental matches as strong and as close: PG 0834+501 3.2, TON 353 1.2, the others 0.3 or fewer. For PG 1629+081, found among 31 pairs, the expected number is far smaller.

## The stars
- Temperatures are published values from spectra. PG 0046+078: Napiwotzki 1999 and Rauch 1999. WDJ0809+1924: Kepler et al. 2019, Bedard et al. 2020. PG 1629+081: Nemeth et al. 2012, Luo et al. 2021. TON 353: Gianninas et al. 2011 (70,180 K), Kepler et al. 2019 (85,244 K). HS 0615+6535: Gianninas et al. 2011 (77,780 K), Filiz et al. 2024 (83,000 K); older papers give up to 110,000 K. PG 0834+501: Gianninas et al. 2011 (64,070 K), Filiz et al. 2024 (90,000 K, from ultraviolet and visible spectra).
- PG 0046+078 is a helium-rich white dwarf (type DO) with a reported red dwarf companion (Huegelmeyer et al. 2006). TON 353 is a probable binary and PG 0834+501 a close one (Brown et al. 2011). PG 1629+081 has a cool companion; its published speeds range from -78 to +27 km/s, so they can't be compared with the gas.
- Other hot stars nearby: a white dwarf of about 47,600 K 11 arcmin from HS 0615+6535, fainter and farther away; a blue star of unknown temperature (G = 19.6) 11 arcmin from PG 0834+501; a far more distant subdwarf 14.6 arcmin from WDJ0809+1924.
- The bright star 27.6 arcmin south of PG 0046+078 and two stars of magnitude 8.7 near HS 0615+6535 add haze to the pictures. They can't make the lines in the spectra.

## Estimates that verify.py does not recompute
- Light needed for the oxygen glow: a uniform ball of gas at 10,000 K with all its oxygen doubly ionised, against published star models without metals, good to a factor of 2 to 3. Light given over light needed: PG 0046+078 37 to 92, WDJ0809+1924 45, PG 1629+081 13 to 18, TON 353 24 to 37, HS 0615+6535 29 to 35. Cooler gas needs more: at 8,000 K the ratios are a bit under half as large. The model for PG 0046+078 is rich in hydrogen while the star is rich in helium, so its number is the least certain. With normal helium and metals PG 1629+081 would give 10 to 100 times too little light above 35 eV.
- Light needed for the hydrogen light in the rings of `picture_rings.csv`, out to 22 arcmin: here the stars give only 4 to 6 times what is needed (PG 0046+078, WDJ0809+1924, TON 353) or 1.4 to 2.3 times (HS 0615+6535, PG 1629+081). Part of that hydrogen light may have nothing to do with the star.
- Speeds of the stars: PG 0834+501 is a close binary (period 1.28 days, swing 58 +- 9 km/s) with a mean speed of -13 +- 5 km/s (Brown et al. 2011, ApJ 730, 67), about -25 after correction for gravity; the gas has -43 +- 10. TON 353 is a probable binary (speeds scatter by 91 km/s, same paper), so one DESI spectrum does not give its mean speed. HS 0615+6535 has about -19 +- 6 after correction for gravity, from one DESI spectrum; the gas has +1 +- 8.
- Gas at PG 0046+078, WDJ0809+1924, PG 1629+081 and HS 0615+6535 moves as ordinary gas near the Sun does in those directions. A more distant moving cloud at PG 0834+501 is not excluded.

## Credit and acknowledgements
Northern Sky Narrowband Survey DR0.2 (S. Ziegenbalg, CC BY-NC-SA 4.0). ESA/Gaia/DPAC. Catalogues through VizieR and SIMBAD (CDS). LAMOST DR12 v2.0 (National Astronomical Observatories, Chinese Academy of Sciences).

This research used data obtained with the Dark Energy Spectroscopic Instrument (DESI). DESI construction and operations is managed by the Lawrence Berkeley National Laboratory. This material is based upon work supported by the U.S. Department of Energy, Office of Science, Office of High-Energy Physics, under Contract No. DE-AC02-05CH11231, and by the National Energy Research Scientific Computing Center, a DOE Office of Science User Facility under the same contract. Additional support for DESI was provided by the U.S. National Science Foundation (NSF), Division of Astronomical Sciences under Contract No. AST-0950945 to the NSF's National Optical-Infrared Astronomy Research Laboratory; the Science and Technology Facilities Council of the United Kingdom; the Gordon and Betty Moore Foundation; the Heising-Simons Foundation; the French Alternative Energies and Atomic Energy Commission (CEA); the National Council of Humanities, Science and Technology of Mexico (CONAHCYT); the Ministry of Science and Innovation of Spain (MICINN), and by the DESI Member Institutions: www.desi.lbl.gov/collaborating-institutions. The DESI collaboration is honored to be permitted to conduct scientific research on I'oligam Du'ag (Kitt Peak), a mountain with particular significance to the Tohono O'odham Nation. Any opinions, findings, and conclusions or recommendations expressed in this material are those of the author(s) and do not necessarily reflect the views of the U.S. National Science Foundation, the U.S. Department of Energy, or any of the listed funding agencies.

Funding for the Sloan Digital Sky Survey V has been provided by the Alfred P. Sloan Foundation, the Heising-Simons Foundation, the National Science Foundation, and the Participating Institutions. SDSS acknowledges support and resources from the Center for High-Performance Computing at the University of Utah. SDSS telescopes are located at Apache Point Observatory, funded by the Astrophysical Research Consortium and operated by New Mexico State University, and at Las Campanas Observatory, operated by the Carnegie Institution for Science. The SDSS web site is www.sdss.org. SDSS is managed by the Astrophysical Research Consortium for the Participating Institutions of the SDSS Collaboration, listed at www.sdss.org. Funding for the Sloan Digital Sky Survey IV has been provided by the Alfred P. Sloan Foundation, the U.S. Department of Energy Office of Science, and the Participating Institutions. Funding for SDSS-III has been provided by the Alfred P. Sloan Foundation, the Participating Institutions, the National Science Foundation, and the U.S. Department of Energy Office of Science. Funding for the SDSS and SDSS-II has been provided by the Alfred P. Sloan Foundation, the Participating Institutions, the National Science Foundation, the U.S. Department of Energy, the National Aeronautics and Space Administration, the Japanese Monbukagakusho, the Max Planck Society, and the Higher Education Funding Council for England.
