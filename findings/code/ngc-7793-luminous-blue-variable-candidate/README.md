# Data, method and limits

The star: RA 359.451186, Dec -32.594082 (J2000), Gaia DR3 and DR4 2313979674432419712, in the galaxy NGC 7793. Distance used: 3.6 million parsecs (published values run from 3.4 to 3.9; at 3.4 all luminosities shrink by 11%). Magnitudes are AB unless a table says Vega. Positive changes mean fainter.

## Images and spectra

All public, no login.

- **Hubble (MAST):** programmes 9042 (6 July 2001: F450W, F814W), 9774 (10 December 2003: F435W, F555W, F814W), 12163 (9 May 2011: F127M, F153M), 13364 (18 January 2014: F275W, F336W, F438W, F555W, F814W), 13773 (7 December 2014 and 8 to 9 January 2015: F547M, F657N), 15330 (15 January 2018: F110W, F128N, F160W), 16316 (7 January 2021 and 25 April 2022: F218W).
- **Webb (MAST):** programme 2130 (20 October 2023: F200W, F444W; 17 July 2023: F1000W, F2100W) and programme 10046 (3 and 4 November 2026: F150W, F187N, F300M, F360M; 8 November 2026: F770W, F1000W, F1130W, F2100W).
- **MUSE (ESO archive):** programme 097.B-0899, 31 May 2016, 3,055 s, cube ADP.2017-06-16T14:34:33.584.
- **DECam (NOIRLab Astro Data Archive):** g, r, i, z, 2017 to 2025; programme of each exposure in `decam.csv`.
- **Euclid (IRSA, DR1):** 8 December 2023, VIS and NISP Y and H.
- **Gaia DR4:** epoch photometry in G, October 2014 to December 2019.

## Changes of brightness

**Gaia** (`gaia_g.csv`). 87 crossings. The medians up to early 2015 and from spring 2018 differ by 1.08 mag. Thirteen stars of similar brightness within 70 arcsec change by -0.01 mag in the median and by at most 0.21 (a close neighbour of a brighter star). Gaia's BP and RP colours are blended with neighbours and were not used.

**Hubble and Webb** (`hubble_webb_stars.csv`). Circles of 0.16 arcsec radius in visible and ultraviolet light, 0.26 in infrared light, with Webb's images blurred to Hubble's sharpness first. The change of the star is compared with that of field stars of like colour, so that the slightly different filters cancel. Hubble alone, 2011 to 2018: 1.35 mag (F153M to F160W) and 1.35 (F127M to F110W); circles from 0.16 to 0.35 arcsec give 1.28 to 1.33. The star's narrower F127M and F128N filters contain Paschen beta, which grew, so they fade less. Webb alone, 2023 to 2026, uses neighbouring filters: F200W to F150W 1.08 mag, F200W to F300M 0.97, F444W to F360M 1.34, with the star's colours of 2026; with its colours of 2018 the first is 1.46. Drawing the star's own spectrum of 2026 through 1.5, 3.0 and 3.6 µm gives 1.3 to 1.45 mag at 2.0 µm and 1.0 to 1.1 at 4.4 µm. No filter was used on both dates, so the entry quotes the range, 1.0 to 1.5 mag. Few field stars are as blue as this star (5 to 11 in the infrared comparisons), and this sets the errors.

**2001.** In the WFPC2 images the star is 0.03 to 0.09 mag brighter than in 2003, with a scatter of 0.06 to 0.14: no change seen. From 2003 to January 2014 it faded by 0.12 to 0.16 mag. The public LEGUS catalogue shows the same (`legus_catalogue.csv`): 0.16 mag in F555W and 0.11 in F814W, while a comparison star stays within 0.04.

**DECam** (`decam.csv`, `decam_i_neighbours.csv`). Seeing blends the star with its neighbours. For each exposure Hubble's image of 2014, without the star and 16 bright neighbours within 18 arcsec, was blurred with a freely fitted profile; the star and these neighbours were fitted singly with the same profile. The zero is the weighted mean of the neighbours, of like colour where there are at least four. From October 2022 to five nights of November and December 2025 the star faded by 0.8 to 0.9 mag in i and 0.76 in r, exposure against exposure; from August 2021 to October 2022 it had brightened by 0.45 to 0.54. The neighbours stay within 0.2 mag. Exposures with fewer than six usable neighbours, a neighbour scatter of 0.15 mag or more, or a fit error above 0.16 mag are listed but not used (marked "no"); this drops all of z.

**Euclid** (`euclid_2023.csv`). Hubble's images were blurred to Euclid's sharpness. The table gives two blurs and two choices of comparison colour.

## The spectrum

The light of the star and of its neighbours was separated in every channel by fitting star images at the places known from Hubble, plus a blurred Hubble image for the fainter stars. `muse_spectrum_2016.csv` is the star's part. The absolute level of the cube is too low by 0.6 to 0.8 mag for all stars, so only relative numbers are used.

- **H alpha:** equivalent width 98 A within 0.8 nm of the line, 118 within 2 nm, 124 within 4 nm; formal errors under 1 A, uncertain by about 10% through the starlight level. Peak 20 times the starlight. A narrow core (about 90 km/s wide) stands on a broad base (about 820 km/s) with half of the light. No blue-shifted absorption dip is seen. The light is centred on the star within 0.04 arcsec and is not extended.
- **Ionised iron:** eight lines from 492 to 646 nm, 4 to 16 sigma each (`verify.py` prints them). Forbidden lines of ionised iron are present too (515.9 nm at 7 sigma, 715.5 nm at 3.7).
- **Oxygen:** no [O III] at 500.7 nm, no [O I] at 630.0 nm (0.0 ± 0.3 A). O I at 777.4 nm is in absorption (2.8 ± 0.3 A) and at 844.6 nm in emission.
- **Ionised calcium:** forbidden lines at 729.1 nm (1.3 ± 0.4 A) and 732.4 nm (0.9 ± 0.3 A), probable but not certain; weak emission of the infrared triplet at 854.2 nm (1.6 ± 0.3 A) and 866.2 nm (2.2 ± 0.6 A).
- Four bright neighbours in the same cube show none of the permitted iron lines.

**H alpha in the bright state.** Hubble's F657N filter contains the line, F547M next to it does not. Against 13 and 17 line-free bright field stars the star has an excess that corresponds to 36 ± 9 A (7 December 2014) and 39 ± 7 A (8 January 2015). The effective width of F657N at the line is 123.8 A. From then to May 2016 the starlight fell by 0.4 (Gaia) to 0.5 mag (MUSE against Hubble), so the line itself became 2.0 to 2.4 times as strong.

**Hydrogen lines in the infrared.** In January 2018 Hubble's F128N filter shows Paschen beta with an equivalent width near 157 A against 52 field stars, and Webb's F187N in November 2026 shows Paschen alpha.

## Temperature and light

`ultraviolet_model.csv`: Castelli & Kurucz (2003) model atmospheres with a third of the Sun's metals were fitted to the five Hubble magnitudes of January 2014 (0.27 to 0.8 µm) for eight amounts of dust in front (Cardelli et al. 1989, E(B-V) from 0 to 0.4). The fits are rough (single filters off by 10 to 20%), as expected for a star with a dense wind. The temperatures are 6,500 to 10,000 K, depending on the dust. All eight predict less light at 0.22 µm than Hubble saw in January 2021, when visible light was about a magnitude lower: the star was 0.5 to 1.1 mag brighter there. So it was hotter in the faint state. From January 2021 to April 2022 the ultraviolet light then fell by 0.34 ± 0.07 mag against 29 field stars. Ultraviolet and visible images were not taken on the same dates: the opposite movement rests on two ultraviolet dates, and the spans overlap only from August 2021 to April 2022. The nearest ultraviolet source lies 0.77 arcsec away, and the star is as sharp as field stars on both dates. A constant hot companion inside its image does not explain the excess: a cool star plus a hot one, fitted to the five magnitudes of 2014, predicts F218W = 22.0 to 22.3, against 21.5 observed in January 2021.

Luminous blue variables are hot when faint and cool when bright in visible light: Weis & Bomans 2020, Galaxies 8, 20 (arXiv:2009.03144). Such stars are rare: Table 1 of Wofford et al. (2020) counts 19 confirmed ones in our galaxy and 25 in others.

The sum of the light between 0.27 and 1.53 µm in the bright state (visible 2014, infrared 2011) is 306,000 Suns without any correction for dust. The best models give 350,000 without dust and 900,000 with E(B-V) = 0.3.

Webb sees a point of 21 µm light within 0.07 arcsec of the star, 300 microjansky in 2023 and 337 in 2026 (`mid_infrared.csv`; calibration not compared in detail, so no change is claimed). Cool dust lies on or near the star; Webb's sharpness there is 0.67 arcsec, 12 parsecs.

## Other explanations

- **Foreground star or distant galaxy nucleus:** the lines of hydrogen and iron lie at +210 to +285 km/s, the speed of NGC 7793. Gaia DR3's quasar candidate at redshift 4.39 most likely comes from H alpha taken for Lyman alpha (121.567 nm x 5.39 = 655.2 nm).
- **Glowing gas cloud:** no [O III], no [S II] and no [N II] at 575.5 nm above the surroundings; the lines are broad at the base.
- **Dust or an eclipse:** the fading is not larger in blue light than in infrared light (g and r 0.68 in June 2017; 1.0 in G and 1.33 at 1.5 µm in January 2018; dust that takes 1.0 mag in G takes about 0.25 at 1.5 µm, Cardelli et al. 1989), H alpha grew, and in January 2021 the ultraviolet was brighter than the colours of 2014 allow.
- **B[e] supergiant:** according to Humphreys et al. (2017, ApJ 836, 64) such stars show [O I] and [Fe II] and mostly warm dust, while confirmed luminous blue variables lack [O I] and warm dust, sometimes show [Fe II], and are defined above all by their swings. Here [O I] is absent, and the light at 7.7 µm (10.6 microjansky) is no stronger than at 3.6 µm (about 11); strong dust light appears only at 21 µm.
- **Yellow (warm) hypergiant:** not excluded without spectra of both states. O I at 777.4 nm in absorption, weak calcium emission and missing helium lines occur there too. Against it: such stars are usually rich in warm dust.

## The candidate of 2020

Wofford et al. (2020, MNRAS 493, 2410, arXiv:2001.10113) print positions only for the 36 candidates inside their MUSE fields. The brightest of the other points in their colour-magnitude figure lies at M_V = -9.02, F438W-F555W = 0.435, F555W-F814W = 0.522 (Vega; read from the figure with axes calibrated on 26 numbered stars, scatter 0.002). The star's entry in the public LEGUS catalogue (Sabbi et al. 2018, ApJS 235, 23), in which the paper says all its candidates are listed, gives -9.021, 0.433 and 0.521 with the paper's distance. The catalogue numbers and the reading are in `candidate_match.csv`. A second, fainter star falls on its own point in the same way.

## What verify.py does not redo

It starts from the tables. Not repeated there: the brightness measurements on the Hubble, Webb, Euclid and DECam images, the separation of the star's spectrum from the MUSE cube, the fits of star models behind `ultraviolet_model.csv`, and the reading of the 2020 figure.

## Acknowledgements

Based on observations made with the NASA/ESA Hubble Space Telescope and the NASA/ESA/CSA James Webb Space Telescope (programmes listed above), obtained from the Mikulski Archive for Space Telescopes at the Space Telescope Science Institute, operated by the Association of Universities for Research in Astronomy, Inc., under NASA contracts NAS 5-26555 (Hubble) and NAS 5-03127 (JWST). We thank the teams of these programmes. Based on data obtained from the ESO Science Archive Facility, from observations made with ESO Telescopes at the La Silla Paranal Observatory under programme 097.B-0899. This work uses data of the ESA mission Euclid and its consortium, through the NASA/IPAC Infrared Science Archive. It uses data obtained with the Dark Energy Camera (DECam), constructed by the Dark Energy Survey collaboration, at the Víctor M. Blanco 4-meter Telescope, Cerro Tololo Inter-American Observatory, NSF NOIRLab, managed by AURA under a cooperative agreement with the U.S. National Science Foundation. It uses data from the ESA mission Gaia, processed by the Gaia Data Processing and Analysis Consortium (DPAC), the LEGUS star catalogue, the Hubble Source Catalog, the filter curves of the SVO Filter Profile Service, VizieR (CDS, Strasbourg), arXiv and Zenodo.
