# VIRAC2 13521881016575 = [DWC2011] 5: data, method and limits

RA 266.55405, Dec -28.82024 (VIRAC2, epoch 2014.0), about 35 arcseconds from the middle of the Quintuplet cluster (34.5 from the zero point of the Hubble motion catalogue, 37 from the SIMBAD position of the cluster).

## Data

- JWST NIRCam: programme 2045 (13 August 2024: F212N, twelve exposures on detector NRCB2, and F323N at the same time) and programme 10678 (19 September 2026: F212N, three exposures on NRCB1; 20 September 2026: F212N, six exposures on NRCA2, and F480M).
- Roman WFI, level 3 images of commissioning programme 1054 ("CAR-910 Early GBTDS observations"), sky cell 267m27x50y32: F213 on 30 September, 8 and 19 October 2026; F184 on 7 and 20 October; F158 and F129 on 12 October.
- VISTA: VIRAC2 light curve (Smith et al. 2025, MNRAS 536, 3707): 239 Ks, 22 H and 35 J points, August 2010 to 2019.
- GALACTICNUCLEUS (Nogueras-Lara et al. 2021, A&A 653, A133), made with ESO's Very Large Telescope: J 17.62, H 14.60, Ks 12.83.
- Older single values: Hubble, September 1997, K 12.5 ± 0.06, converted by Dong et al. (2012, MNRAS 425, 884); UKIDSS, July 2006, K 12.68 ± 0.01.

MAST marks all JWST, Hubble and Roman images used here as public.

## What is known about the star

- Dong et al. (2011, MNRAS 417, 114): number 5 of the primary Paschen-alpha list, from Hubble images of February 2008. Dong et al. (2012): equivalent width of the line 34.0 ± 5.7 angstrom. Tanaka et al. (2018, MNRAS 480, 1507): Ks 12.75, "Small 187 excess", from a 1-metre telescope in Chile.
- Hosek et al. (2022, ApJ 939, 68): Q0000473, motion measured by Hubble, cluster membership probability 0.70, the lower edge of what that paper calls likely members.
- We found no spectral type. The star lies outside the field of the spectral catalogue of Liermann et al. (2009, A&A 494, 1137) and is not in the census of Clark et al. (2018, A&A 618, A2).
- Brightness: with 1.9 to 2.4 mag of dust at Ks and 8.2 kpc the star has an absolute Ks magnitude of about -3.7 to -4.2. The Pistol Star has K 7.6 (Dong et al. 2012), 5 mag brighter at the same distance, a factor of about 100. A third luminous blue variable of the region, G0.120-0.048, varied by about 1 mag from 1994 to 1997 (Mauerhan et al. 2010, ApJL 713, L33).

## JWST: method and checks

1. Exposure by exposure (`jwst_exposures.csv`): light inside a circle of 2.5 pixels (0.08 arcseconds), in the calibrated single exposures, for the star and 16 neighbours down to 3.5 mag fainter. Change of the star minus the median change of the neighbours: 1.301 to 1.314 mag in all nine exposures of 2026. The twelve exposures of 2024, at twelve places on the detector up to about 290 pixels apart, agree within 0.008 mag.
2. Catalogue magnitudes of the combined images (`jwst_vista_stars.csv`): 1.36 and 1.33 mag. The entry quotes the mean of the three values, 1.33 ± 0.03 mag.
3. The ring from 2.5 to 7 pixels around the star, without its core, fell by 1.29 mag.
4. Saturation (`jwst_raw_reads.csv`): in 2024 the brightest pixel reached its limit (about 60,000 counts) only in the last of four reads; at the second read it stood at 39,000 to 44,000. The light collected between the first two reads alone gives a drop of 1.26 mag, before correcting the slight non-linearity of the detector, which would make the drop a little larger. The two neighbours nearly as bright as the star (0.3 mag fainter in 2024) seem 0.02 to 0.07 mag brighter in 2026, so the 2024 value may be underestimated by that much. That too would make the drop larger.
5. Control: 167 and 138 VISTA stars of Ks 11.9 to 13.4 within 1 arcminute changed by 0.00 mag in the median between the same images, with a scatter of 0.04. The 31 and 28 of them as bright as our star was in 2024 (F212N within about 0.3 mag) changed by 0.03 and 0.00 mag.
6. Scale: about 250 stars standing alone, Ks 12.6 to 14.7, give Ks minus F212N with a scatter of 0.07 mag, which is the error quoted for the scale. The difference does not depend on brightness: -0.85 for five stars of Ks 11.5 to 12.0, -0.86 for 21 stars of 12.0 to 12.4, -0.87 for 81 stars of 14.2 to 14.7 in the image of 2024.

## Can an emission line do it?

The strong hydrogen lines lie outside F212N and F323N (Brackett-gamma at 2.166 µm, Pfund-delta at 3.297 µm). F212N is about 274 angstrom wide and contains lines of helium (2.112 µm) and of nitrogen and carbon (2.115 µm) that hot stars with strong winds show, and one of molecular hydrogen (2.122 µm). JWST against JWST uses the same filter, so a constant line cancels. If only a line had vanished, it would have had an equivalent width of about 660 angstrom, 19 times that of the star's Paschen-alpha line, which is normally the strongest in this range. Against VISTA the filters differ: for 2024 to look 0.53 mag brighter than VISTA's best nights by a line alone, it would need about 170 angstrom, also far more than Paschen-alpha. In 2026 Roman's wide F213 filter (13.38, 13.39) agrees with JWST's narrow one (13.40, 13.37).

## Longer wavelengths (`jwst_colours.csv`)

Fifty stars that stand alone define how brightness changes with colour H-Ks. Against its GALACTICNUCLEUS brightness the star was 0.76 ± 0.04 mag brighter at 2.1 µm and 1.22 ± 0.09 mag brighter at 3.2 µm in August 2024. The 3.2 µm image comes from another camera channel and another detector, so it confirms the bright state. So in 2024 the star was about 0.45 mag brighter at 3.2 µm, relative to 2.1 µm, than stars of its colour, which hints at a glow of warm dust or gas. This surplus may be a lasting property of the star: no earlier image at 3.2 µm shows it alone.

In September 2026 the star was 0.48 ± 0.07 mag brighter at 4.8 µm, relative to 2.1 µm, than stars of its former colour. Most of those are giants; a hot star of the same H-Ks has a little more dust in front and no molecular bands near 4.6 µm, which may account for about 0.2 mag. A modest glow of warm dust or gas is likely, not proven. Spitzer blends the star with a brighter neighbour 1.6 arcseconds away, so nothing shows whether this glow is recent.

## Roman (`roman_stars.csv`)

All JWST stars in a field of 8 x 8 arcseconds were fitted together with a star image built from the picture itself, and compared with GALACTICNUCLEUS J, H and Ks of 15 to 31 neighbours, allowing for a term in colour. Errors are the scatter of these neighbours.

| Filter | Date (2026) | Scale | Now | Change |
|---|---|---|---|---|
| F129 | 12 October | J | 18.11 | +0.49 ± 0.10 |
| F158 | 12 October | H | 15.03 | +0.44 ± 0.10 |
| F184 | 7 October | H | 15.05 | +0.45 ± 0.10 |
| F184 | 20 October | H | 15.11 | +0.52 ± 0.11 |
| F213 | 30 September | Ks | 13.38 | +0.55 ± 0.11 |
| F213 | 8 October | Ks | 13.39 | +0.55 ± 0.10 |
| F213 | 19 October | Ks | 13.12 | not used |

The F213 image of 19 October has damaged pixels in the core of the star, with single values twice as high as those next to them. With the six damaged pixels replaced by the median of the pixels around them, simple circles put the star within 0.1 to 0.2 mag of its brightness on 8 October instead of 0.3 to 0.4 mag above it. F184 a day later shows no brightening, so the value of 13.12 is not trusted.

Dust near the Galactic Centre dims H 1.84 ± 0.03 times as much as Ks, and J 1.87 ± 0.03 times as much as H (Nogueras-Lara et al. 2020, A&A 641, A141). A loss of 0.55 mag at Ks would mean 1.0 mag at H and 1.9 at J. Large grains dim more evenly and are not excluded. The reference is a single epoch, but a safe one: the star is more than a magnitude fainter than the level at which GALACTICNUCLEUS saturates (about Ks 11.5), and VISTA's sharp nights give the same Ks (12.75 to 12.80 in 2014 and 2015). Neighbours of Ks 11.8 and 12.3, brighter than our star is now, come out unchanged in Roman (0.00 and -0.02 to -0.07 mag), so Roman loses no light of bright stars.

## VISTA (`vista_points.csv`)

On blurred nights light of the neighbours mixes in and the star looks up to 0.3 mag brighter (correlation of brightness with image sharpness -0.70). On nights of 0.8 arcseconds or better it lies between 12.57 and 12.85; the yearly median rises from 12.80 in 2014 to 12.61 in 2018. H and J also brightened by 0.12 and 0.13 mag between 2010 and 2019. The full range of all points, 12.47 to 12.85, is quoted in the entry as the wider one.

## Limits

- One date shows the bright state. MAST holds no image of this place between October 2016 and August 2024 or between August 2024 and September 2026.
- The colour of the full 1.33 mag drop is unknown: J and H exist only for the years before 2019 and for October 2026.
- Cause: Wolf-Rayet stars of carbon type with a massive companion can make dust in bursts, brighten beyond 2 µm and fade again; the Quintuplet itself holds dusty stars of this type. The surplus at 3.2 µm in 2024 would suit this, the weak hydrogen line and the missing spectrum neither support nor exclude it.
- The star is not among the 41 radio sources found around the cluster in deep Very Large Array images (arXiv:2507.21617).
- An eclipse would have to cover at least 19 September to 20 October 2026, and would not explain the bright state of 2024. VISTA observed on 103 nights and saw no point fainter than 12.85, but its last one dates from March 2019.
- The Roman images were taken during commissioning; set-up and calibration can differ from the later survey.

## Files

- `jwst_exposures.csv`: 21 exposures, the star (`STAR`) and 16 neighbours; fluxes in MJy/sr summed over the pixels of the circle and of the ring.
- `jwst_raw_reads.csv`: raw counts of the brightest pixel at each read and light of the star between reads.
- `jwst_vista_stars.csv`: VISTA stars within 1 arcminute with F212N magnitudes on the scale of our star lists; `alone` = no second source within 0.5 arcseconds.
- `jwst_colours.csv`: F212N, F323N and F480M (AB, inside the circle, not corrected for light outside it) of stars within 11 arcseconds.
- `roman_stars.csv`: Roman fluxes (image units) with J, H and Ks of GALACTICNUCLEUS.
- `vista_points.csv`: the VISTA light curve in J, H and Ks.
- `searches.json`: search log. `verify.py`: recomputes the quoted numbers.

## Acknowledgements

This work is based in part on observations made with the NASA Nancy Grace Roman Space Telescope. Roman is supported by NASA's Science Mission Directorate. The data were obtained from the Mikulski Archive for Space Telescopes at the Space Telescope Science Institute, which is operated by the Association of Universities for Research in Astronomy, Inc., under NASA contract NAS5-26555 for Roman. These observations are associated with the commissioning programme CAR-910 Early GBTDS observations, PID 1054.

This work is based in part on observations made with the NASA/ESA/CSA James Webb Space Telescope, obtained from the Mikulski Archive for Space Telescopes at the Space Telescope Science Institute, operated by the Association of Universities for Research in Astronomy, Inc., under NASA contract NAS 5-03127 for JWST. These observations are associated with programmes 2045 ("Testing the Physical Origin of the Initial Mass Function and Circumstellar Disk Destruction with Massive Clusters at the Galactic Center", PI M. Hosek) and 10678 ("The JWST/NIRCam Legacy Survey of the Galactic Center", PI R. Schödel). The team of programme 10678 is itself studying variable stars in this region (arXiv:2611.24110).

Based on data products from observations made with ESO telescopes at the La Silla Paranal Observatory under programme IDs 179.B-2002 (VVV) and 198.B-2004 (VVVX), on the VIRAC2 catalogue and on GALACTICNUCLEUS. Earlier brightness and motion rest on NASA/ESA Hubble Space Telescope observations and on the UKIDSS Galactic Plane Survey. This work used the VizieR and SIMBAD services of the CDS, Strasbourg, and VSX of the AAVSO.
