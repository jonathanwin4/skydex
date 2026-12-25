# VIRAC2 13538264018360: data, method and limits

RA 266.45102, Dec -29.01709 (VIRAC2, epoch 2014.0), motion -7.3 and -9.3 milliarcseconds a year, 1.88 arcminutes from Sgr A*.

## Data

- VISTA: VIRAC2 light curves (Smith et al. 2025, MNRAS 536, 3707), 237 Ks and 17 H measurements of the star, 2010 to March 2019, and 14 neighbours of similar H brightness and red colour within 45 arcseconds.
- Hubble WFC3, F153M: programmes 12182 (14 May 2011), 12663 (23 September 2012), 13049 (6 February 2014).
- JWST NIRCam, F212N and F480M: programme 9257 (10 September 2025).
- JWST MIRI, F560W and F770W: programmes 2491 (20 April 2024), 3571 (19 August 2024), 1266 (21 April 2025).
- Roman WFI, level 3 images of commissioning programme 1054 ("CAR-910 Early GBTDS observations"), sky cell 267m27x51y29: F213 on 16 and 30 September, 8 and 19 October 2026; F184 on 7 and 20 October; F158 on 12 October.

All of these are marked public in MAST. JWST images of 18 August 2026 (programme 5368) are proprietary until September 2027 and were not used.

## Method

1. Hubble and Roman images were tied to VIRAC2 positions with 28 to 50 stars. The JWST images were matched to the Roman image over 7.6 x 7.6 arcseconds with the star itself masked; they needed shifts of 0.06 to 0.23 arcseconds. The columns `frame_shift` in `space_measurements.csv` list them.
2. The star's place in each image follows from its VIRAC2 position and motion. The source found there is within 0.04 arcseconds in all 15 images that show it. Sources as bright as this at 2.1 µm have a density of about 0.15 per square arcsecond nearby, so an unrelated one would lie that close by chance in under 0.1% of cases. Sources as bright as this at 4.8 µm have a density of about 0.06 per square arcsecond: about 0.05% of cases for a distance of 0.05 arcseconds.
3. The star and all JWST F212N sources around it were fitted together with a star image built from each picture. `flux` is that result.
4. Brightness on the VISTA scale uses VISTA stars with Ks 12.6 to 14.6 in the same picture. For very red stars the filters F212N and F213 differ slightly from VISTA's Ks, which adds up to about 0.25 mag; the errors in the entry (0.2 to 0.25 mag) stand for the comparison stars and do not include this.
5. JWST F212N was also converted directly from the calibrated image: 17.03 mag, against 16.94 from three VISTA stars. This assumes that 93% of the light falls inside 0.4 arcseconds. F480M (12.27 mag, about 1.9 mJy) uses the direct conversion, assuming 92% inside 0.6 arcseconds, and a zero point of 153.2 Jy. The tables of the JWST documentation give 89% and 87% instead; the star would then be 0.05 and 0.06 mag brighter, well inside the errors, and the colour stays the same within 0.01 mag.
6. Roman F158: nothing is found at the star's place (0.0 ± 1.6 flux units). Added artificial stars of 5, 10 and 20 units come back as 3.2, 8.2 and 18.2. The limit of 22.7 mag on the VISTA H scale allows for this loss; the scatter of the comparison stars is 0.24 mag. The same fit at 40 other places without a listed star gives at most 10.6 units in 95% of cases, because unlisted faint stars add light. That gives 22.2 mag; a simpler filter with added stars gives about 21.7. The entry therefore says "about 22". Against VISTA's mean H of 16.7 the loss is at least about 5.3 mag, against March 2019 (17.3) at least about 4.7. Dust that takes 4.9 mag at 2.1 µm would take about 9 mag at H. A faint source 0.17 arcseconds to the south of the star is visible in F158 and is not the star.

## Checks

- Twenty stars with Ks 12.6 to 13.7: Roman F213 agrees with VISTA within 0.35 mag for 17. The other three are 0.8, 0.8 and 1.9 mag fainter; the last one has a neighbour 0.7 arcseconds away that is only 1.3 mag fainter.
- Forty-three neighbours as faint as the star is now keep their brightness between JWST (September 2025) and Roman (8 October 2026) with a scatter of 0.2 mag. The star faded by a further 1.3 mag. The different filters do not cause this: the redder neighbours are, if anything, slightly brighter in the wider Roman filter (about 0.08 mag per magnitude of colour between F212N and F480M).
- Between 30 September and 8 October 2026 the star differs by 0.4 mag in Roman F213, while 32 faint neighbours scatter by 0.09 mag. The September image looks smoother, so it may have been taken or processed differently, and we do not stress this change.
- JWST F560W with a simple aperture gives, relative to the bright neighbour 2.8 arcseconds to the north-east, 0.18, 0.36 and 0.60 for the three dates, in line with the fit.
- The JWST F770W measurements lie on bright, uneven nebula light and are less certain.

## Limits

- The Roman F213 image of 16 September 2026 has a patchy background; comparison stars scatter by 0.4 mag there. It was not used.
- VISTA in March 2019 (two images of one night) shows the star 0.4 mag fainter than in 2012; neighbours scatter by 0.16 mag, the largest change being 0.31. In H it is 1.1 mag fainter than in 2010; neighbours: median 0.26, scatter 0.23, largest 0.68. This may be the start of the fading, but it is not proven.
- No 2.1 µm data between March 2019 and September 2025 were used.
- Type and distance: H-Ks was 3.2 in GALACTICNUCLEUS (H 16.39, Ks 13.19) and 3.6 in the VIRAC2 mean. With an assumed intrinsic colour of 0.25 (typical of red giants) and a ratio of 1.84 between dust dimming in H and Ks (Nogueras-Lara et al. 2020, A&A 641, A141), that means 3.5 to 4.0 mag at Ks; GALACTICNUCLEUS gives 2.9 for this direction. At 8.2 kpc the star had an absolute Ks magnitude of about -4.3 to -5.4, right for a red giant and also possible for a young massive star.
- Its motion relative to Sgr A* (-3.16 and -5.59 milliarcseconds a year; Reid & Brunthaler 2020, ApJ 892, 39) is 5.6 milliarcseconds a year, about 220 km/s at that distance, which is normal for stars in the central region. The VIRAC2 parallax (4.5 ± 1.7 milliarcseconds) is not significant and is not used.
- The Spitzer source SSTGC 0547690 is the very red neighbour 2 arcseconds to the south (VIVACE 429919), not this star, so the brightness near 4.5 µm before the fading is unknown.
- The Roman images were taken during commissioning; set-up and calibration can differ from the later survey.

## Files

- `vista_points.csv`: H and Ks points of the star and 14 neighbours.
- `space_measurements.csv`: the star, image by image, with position offsets.
- `comparison_stars.csv`: VISTA stars in the same images.
- `faint_neighbours.csv`: faint stars near it, JWST F212N and Roman F213; positions are offsets in arcseconds from the star's catalogue position.
- `jwst_colours.csv`: F212N and F480M magnitudes (Vega).
- `searches.json`: search log.
- `verify.py`: recomputes the quoted numbers.

## Acknowledgements

This work is based in part on observations made with the NASA Nancy Grace Roman Space Telescope. Roman is supported by NASA's Science Mission Directorate. The data were obtained from the Mikulski Archive for Space Telescopes at the Space Telescope Science Institute, which is operated by the Association of Universities for Research in Astronomy, Inc., under NASA contract NAS5-26555 for Roman. These observations are associated with the commissioning programme CAR-910 Early GBTDS observations, PID 1054.

This work is based in part on observations made with the NASA/ESA/CSA James Webb Space Telescope (programmes 1266, 2491, 3571 and 9257) and the NASA/ESA Hubble Space Telescope (programmes 12182, 12663 and 13049), obtained from the Mikulski Archive for Space Telescopes at the Space Telescope Science Institute, operated by the Association of Universities for Research in Astronomy, Inc., under NASA contracts NAS 5-03127 (JWST) and NAS 5-26555 (Hubble).

Based on data products from observations made with ESO telescopes at the La Silla Paranal Observatory under programme IDs 179.B-2002 (VVV) and 198.B-2004 (VVVX), and on the VIRAC2 catalogue. This work used the VizieR and SIMBAD services of the CDS, Strasbourg, NASA ADS, and VSX of the AAVSO.
