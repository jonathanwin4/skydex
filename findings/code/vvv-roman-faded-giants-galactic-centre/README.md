# Data, method and limits

## What was compared

- **VISTA:** the catalogue VIRAC2 (VVV and VVVX surveys, 2010 to 2019, ESO archive tables `safcat.VVVX_VIRAC_V2_SOURCES` and `safcat.VVVX_VIRAC_V2_LC`).
- **Steady stars:** Ks 12.0 to 14.5, detected in at least 70% of the VISTA images, 5th to 95th percentile of Ks within 0.35 mag. 1,024,660 of them lie in 480 Roman sky cells between galactic longitude -1.43 and 1.47 and latitude -0.50 and 0.50 degrees. "Steady" allows small waves: 12 of the 18 stars are long-period variables in VIVACE.
- **Roman:** level 3 images and catalogues of programme 1054 (CAR-910 Early GBTDS observations, commissioning), public at MAST (all file sets used are marked PUBLIC, checked 23 December 2026 without login): F213 of 8 and 19 October 2026, F184 of 7 and 20 October, F158 of 12 October. Exposure times 60 to 154 s.

## The search

1. Catalogue step: at least 1.4 mag fainter in the Roman F213 catalogue than in VISTA: 377 stars. 11 were dropped because their neighbours fade with them; 366 went to the images.
2. Image step: 327 were measured; 39 were not (31 of them because the second brightness in the Roman catalogue shows less fading). In 170 Roman pixels were missing at the star, in 38 pixels in its core were spoiled, 89 were not confirmed, 30 were at least 1.2 mag fainter. Two of the 30 were removed: 13599698012996 lies in a gap of the image, 13460440006946 has the colour of a foreground star and a dead pixel in its core. 28 remain, all at least 1.3 mag fainter.
3. The 28 were measured again in all F213, F184 and F158 images of October (`fluxes.csv`, `fades.csv`).

## How a fade is measured

The brightness scale of each image strip comes from steady VISTA stars in the same strip (Ks 12.4 to 14.7, no missing pixels, less than 0.9 mag off in the Roman catalogue, median, colour term from H-Ks: about -0.02 for F213, -0.45 for F184, -1.07 for F158). The fade is the Roman brightness on this scale minus the VISTA mean. For F158 this equals the fade in VISTA H. Three values are given:

- `fade_0p4`: all light within 0.4 arcsec (used in the entry);
- `fade_0p8`: all light within 0.8 arcsec, a circle as wide as VISTA's image of a star;
- `fade_own_light`: the core (0.14 arcsec) minus the light right around it, for the dust test.

Neighbours scatter by 0.03 to 0.18 mag. Colour terms are extrapolated for stars redder than the neighbours (H-Ks above about 3), which can shift F158 values by up to 0.3 mag.

A star counts as confirmed if it is at least 1.3 mag fainter in F213 within 0.4 and within 0.8 arcsec, at least 1.3 mag fainter in F184, and at least 1.3 mag fainter in F213 than in its faintest VISTA year (`vista_yearly.csv`). The limits are our choice; the number of stars depends on them.

Left out: 13505498002992, 13489116005494 and 13480921003703, whose neighbours supply much of the light within 0.8 arcsec.

Not counted, because they are less than 1.3 mag fainter than in their own faintest VISTA year or are a blend: 13538263024566, 13644754011982, 13562836017779, 13485021009007, 13550550019926 and 13571030003486.

## The 1.6 µm value of 13562838024157

In F158 the star is hardly visible. The light left within 0.4 arcsec, from all sources, gives a fade of at least 3.3 mag; its own light is at the noise of the measurement. If the crowded surroundings are subtracted as sky, the flux becomes negative and a magnitude has no meaning.

## Dust test

The extinction index 2.23 ± 0.05 measured between H and Ks towards the Galactic Centre (arXiv:2007.04401) was folded with flat Roman passbands and a hot, reddened spectrum. It predicts a fade 1.35 times larger in F184 and 1.78 times larger in F158 than in F213; a colourless screen gives 1.0 for both. Pairs of dates one day apart are used for F184 and F213. Sixteen of the 18 stars agree with dust within 2 sigma (typical error of the ratio 0.10 for F184 and 0.15 for F158); for each of them a colourless screen is excluded by 2.6 to 13 sigma. The index was measured from interstellar dust; fresh dust around a star can have larger grains and lower ratios. Deep water bands in cool giants can change the F184 values a little.

## Controls

- `planted.csv`: 477 stars with a made-up bright past and 468 stars planted at empty places went through the search unmarked. Of 463 planted fades of 1.4 mag or more, 429 passed the catalogue step; 50 of 53 tried in the images were found (87% together).
- `brighter_stars.csv`: the same search for stars at least 1.2 mag brighter gave 44. Three lie at the edge of an image and were not measured. All 41 others have one to six pixels in the core with impossible values. The ring around the core, 0.19 to 0.40 arcsec, shows changes of -0.10 to +0.22 mag, so none really brightened. The faded stars have no such pixels in the first F213 image. This tests for false alarms, not for real brightenings: burnt-out centres make steady stars of Ks 13 to 13.5 about 0.5 mag too faint in the Roman catalogue, so a star that brightened to that range can be missed.
- Burnt-out centres: of the 225 different neighbours of Ks 12.4 to 13.5 without missing pixels in `fluxes.csv` (F213), 223 come out at most 0.4 mag too faint (typically 0.07), the other two 0.56 and 0.97 mag. This includes the stars that are 0.9 mag or more off in the Roman catalogue (`set_aside`), which are not used for the scale.

## Other telescopes

- UKIRT (UKIDSS DR6, II/316): K in 2006 or 2007. VLT (GALACTICNUCLEUS, J/A+A/631/A20): Ks between 2015 and 2018, 0.2 arcsec sharp.
- Hubble and JWST (`hubble_jwst.csv`), measured in the same way within 0.35 arcsec: 13538264002560 was bright in 2011, 2012 and 2014 (programmes 12182, 12663, 13049). JWST F212N images of programme 10678 show it 3.2 mag fainter on 18 September 2026, where two equally faint stars 0.18 arcsec apart share the light, and 13493210005469 2.13 ± 0.08 mag fainter on 13 September 2026. The F480M images of the same visits show both stars. For 13538264002560 the 4.8 µm source coincides within 0.01 arcsec with the one of the two that lies 0.03 arcsec from the predicted place; the other lies 0.18 arcsec away and is not seen at 4.8 µm. For 13493210005469 the 4.8 µm core is burnt out, so we give no value.

## Limits

- Between VISTA's last image (September 2018 or March 2019) and September 2026 we have no measurement at 2.1 µm, so the start and shape of the fading are unknown. JWST images of 2022 and 2023 (programme 1939) cover 13542359018265, but their sky positions are off by arcseconds and we could not identify the star. MIRI images of 13493210005469 at 7.7 and 21 µm (programme 2092, March 2023) were not used.
- Most candidates in the catalogue had missing or spoiled Roman pixels at the star. The list is incomplete and gives no rate.
- There are no spectra. At 8 kpc and with 2.5 to 3 mag of dust at Ks the stars have the brightness of red giants.
- The images date from commissioning; set-up and calibration can differ from the later survey.

## Files

- `stars.csv`: the 18 stars, the one with its own entry and the three left out: position, VISTA, UKIRT and VLT brightness, catalogue numbers, status.
- `fades.csv`: all fades. `fluxes.csv`: fluxes of the stars and 3,490 neighbour measurements, plus 17 set aside (image units). The strips around the six stars not counted are included, because their neighbours help to set the colour terms.
- `positions.csv`: distance from the expected place, in milliarcseconds.
- `vista_yearly.csv`: yearly medians in Ks and H.
- `search_counts.json`, `planted.csv`, `brighter_stars.csv`, `hubble_jwst.csv`, `searches.json`.
- `verify.py`: recomputes fades, counts, ratios and controls.

## Acknowledgements

This work is based in part on observations made with the NASA Nancy Grace Roman Space Telescope. Roman is supported by NASA's Science Mission Directorate. The data were obtained from the Mikulski Archive for Space Telescopes at the Space Telescope Science Institute, which is operated by the Association of Universities for Research in Astronomy, Inc., under NASA contract NAS5-26555 for Roman. These observations are associated with the commissioning programme CAR-910 Early GBTDS observations, PID 1054.

This work is based in part on observations made with the NASA/ESA/CSA James Webb Space Telescope (programme 10678) and the NASA/ESA Hubble Space Telescope (programmes 12182, 12663 and 13049), obtained from the Mikulski Archive for Space Telescopes at the Space Telescope Science Institute, operated by the Association of Universities for Research in Astronomy, Inc., under NASA contracts NAS 5-03127 (JWST) and NAS 5-26555 (Hubble).

Based on data products from observations made with ESO telescopes at the La Silla Paranal Observatory under programme IDs 179.B-2002 (VVV), 198.B-2004 (VVVX) and 195.B-0283 (GALACTICNUCLEUS), and on the VIRAC2 catalogue (arXiv:2501.06295). The UKIDSS project is defined in Lawrence et al. (2007, MNRAS 379, 1599); it used the UKIRT Wide Field Camera. This work used the VizieR, SIMBAD and HiPS services of the CDS, Strasbourg, NASA ADS, and VSX of the AAVSO.
