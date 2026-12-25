# Data, method and limits

## Images

All images are public (checked 23 December 2026, no login): MAST for Hubble and JWST, the Spitzer Heritage Archive at IRSA for Spitzer.

- **Hubble:** NICMOS, programme 7218 (camera 3; frames n4bv31030 and n4bv31060 of 12 August 1998 in F160W, n4bv330g0 and n4bv330j0 of 10 September 1998 in F187N and F190N); WFC3, programme 12206 (3 September 2011: F110W, F128N, F160W, F164N) and programme 13730 (18 October 2014: F130N, 2,398 s, and F128N, 148 s).
- **JWST:** programme 1701 (NIRCam F140M, F164N, F212N, F250M, F335M, F360M; 2, 3 and 13 November and 4 December 2023; MIRI F560W, F770W, F1130W; 13 November 2023) and programme 5627 (MIRI F1500W, F1800W; 9 November 2024). Programme 10046 plans NIRCam images of this field from 1.5 to 3.6 µm; its MIRI images of 4 November 2026 end 12 arcsec from the star.
- **Spitzer:** 3.6 and 4.5 µm mosaics of 2006.6, 2015.2 and 2016.2.

## The fading from 2011 to 2023

JWST's 1.64 µm image was averaged onto Hubble's pixels and matched to Hubble's 1.64 µm image with a freely fitted blurring pattern (radius 4 pixels) and a smooth background over a box 12 arcsec wide; the surroundings of the star (0.6 arcsec) took no part in the fit. The star itself was first removed from JWST's image. What is left in Hubble's image is the star of 2011, measured with the same star shape. `fade_f164n.csv` gives the results for two JWST dates, two pattern sizes and several apertures: 1.74 to 1.99 mag, middle 1.9. Sixty field stars within 5 arcsec, measured alike, give +0.03 mag with a scatter of 0.17 mag, which includes their own variability; the largest fading is 0.40 mag, the largest brightening 0.77 mag. A second method, which blurs JWST's image with a set of Gaussian shapes and fits the star with the measured image of field stars, gives 1.9 to 2.1 mag.

**Why simpler apertures give less.** Light within 0.2 arcsec, compared with the brightest neighbours of the Hubble catalogue, gives 1.6 mag. Tested on JWST's own image blurred to Hubble's sharpness, where nothing has changed, that way underrates the star by 0.35 mag against nine catalogue neighbours: they are partly blends that only JWST separates, and JWST's aperture of 0.2 arcsec collects light of the crowd around the star. Even this value leaves a fading of 2.8 mag (13-fold) since 1998.

**Filters.** F164N of Hubble spans 1.6347 to 1.6555 µm at half power, F164N of JWST 1.6364 to 1.6524 µm (centres 1.6450 and 1.6445 µm). For a spectrum as red as this star's the difference is 0.002 mag.

**Detector effects.** The star reached at most 15,500 electrons per pixel in the F164N exposures and 59,000 in F160W, below saturation (about 78,000). Three F164N exposures on different pixels agree within 4% (`exposures_2011_2014.csv`), so neither afterglow nor cosmic rays explain the brightness of 2011.

## 1998

Camera 3 of NICMOS was out of focus in August 1998, and each star appears as a ring 1.4 arcsec wide. The position written in the file is off by about 0.6 arcsec (1.6 arcsec in September), as others found for this programme (arXiv:2609.16190); we aligned the frames on the field. The Hubble image of 2011 at 1.5 µm, without the star, was matched to the 1998 frame with a fitted ring pattern; the star of 2011 passed through the same pattern then fits the 1998 residual when multiplied by 4.57 and 4.53 in the two frames (scatter at empty places 0.05). The fitted scale agrees with the calibration of both cameras within 3%. Because the NICMOS filter reaches further into the red, where this star is brighter, part of this factor is colour. The star had 425 microjansky at 1.60 µm in August and 900 at 1.90 µm in September 1998; a line between them gives 475 at 1.645 µm, against 160 in 2011. Using the colour of 2011 instead gives the same 1.2 mag. A second method gives 410 to 440 microjansky at 1.60 µm.

The same measurement at 86 bright field stars (`field_stars_1998.csv`; 32 of them in both frames) gives a middle ratio of 1.00 between 1998 and 2011 with a scatter of 0.11 mag and extremes of 0.71 and 1.29; the star stands at 4.2 in this table. Up to sixteen separate patches of the field around the star agree on the position of each 1998 frame within about 0.1 arcsec, and the star then lies within 0.15 arcsec of its present place in all five frames, a third F160W frame (n4bv310f0) included. In focus in September 1998, the star lies within 0.15 arcsec of its present place, and no other bright source is near.

## 2011 to 2014

Only F128N (1.28 µm) exists for both dates, and the image of 2014 is short. The change is 0.75 to 1.3 mag, depending on the method, each with an uncertainty of about 0.25 (`change_2011_2014.csv`). The neighbouring filter F130N of 2014 is deeper, contains no strong line and confirms a drop of 0.8 to 1.5 mag; a star this red should be about 0.14 mag brighter in it. Against its neighbours the star was 0.2 to 0.35 mag fainter in F130N than in F128N in 2014 (scatter 0.16 mag), at most a hint of hydrogen light. A faint gas cloud with hydrogen light lies beside the star and may contribute.

## Emission lines

At the speed of NGC 253 (about 240 km/s) F164N contains the iron line at 1.644 µm and F128N the hydrogen line Paschen beta at 1.282 µm. A star of 3,000 to 20,000 K behind dust, fitted to the wide filters F110W and F160W of 2011, predicts 137 microjansky in F164N and 21 in F128N; a straight line in the logarithms predicts 151 and 25. Measured are 160 ± 10 and 26 ± 3. Lines can therefore supply at most about a quarter of the light. If iron light did so in 2011 and not in 2023, the star itself still faded by 1.6 mag. The fading from 1998 to 2011 was measured in wide filters, where lines matter little.

In September 1998 the star had the same flux on (F187N) and beside (F190N) hydrogen's Paschen alpha line: 658 and 658 microjansky within 0.4 arcsec. An excess of more than about 10% is excluded; strong hydrogen lines, common in luminous blue variables and B[e] supergiants, were absent then.

## One star?

The width at half maximum is 0.078 arcsec at 1.64 µm and 0.089 arcsec at 2.12 µm, like the narrowest tenth of 80 field stars (`places_and_widths.csv`). Compared with the measured image of field stars, any extra width beyond 0.03 arcsec is excluded at 2.12 µm, which is 0.5 parsecs or 1.7 light-years at 3.5 Mpc. Ordinary young clusters are several times wider; a very compact one is not excluded by the image alone. The fading shows that the light that was lost came from one object, which could still sit in such a cluster; the light of 2023 is the upper limit for its companions. A stray star as bright as the point of 2023 would lie within 0.015 arcsec of its place in about 1 of 2,000 cases.

## Dust, power, energy

Mid-infrared fluxes come from small apertures with a rough correction and are good to about 30%; the galaxy glows around the star, most of all at 15 and 18 µm. The sum from 1.4 to 18 µm is 0.9 million Suns at 3.5 Mpc, without a correction for dust in front. Between 3.4 and 11 µm a single temperature of about 700 K fits best; real dust has a range of temperatures.

**The near-infrared light may be dust glow too.** Through the real filter curves, a single black body near 1,090 K fits the two values of 1998, and one near 930 K (900 to 1,000 K, depending on the method) fits all four of 2011 within their errors. Dust of the galaxy in front would raise these temperatures. A star behind dust fits the colours equally well, but the star would then need 10 to 17 million Suns in 1998 if it had 3,000 to 3,500 K (at least about 4 million within twice the errors), and far more if it were hotter, against roughly one million Suns of dust glow in 2023. Dust of constant power that cooled from 1,110 to 700 K would fade by 3.0 mag at 1.64 µm and 2.3 mag at 1.9 µm, as observed; the ratio of the two fadings therefore can't tell cooling dust from thickening dust. The glow can: dust that swallows more light must give it back. It could do so beyond 5 µm, where Spitzer blends the star with the gas clouds beside it, so thickening dust is less likely but not excluded. Between 2011 and 2023 the star lost about 3 mag at 1.4 µm (2011 interpolated between 1.28 and 1.54 µm) against 1.9 mag at 1.64 µm.

The value at 1.9 µm for 2023 is interpolated between 1.64 and 2.12 µm (about 95 microjansky). The fading ratio of 1.23 between 1.64 and 1.9 µm agrees with 1.26 for average interstellar dust (Cardelli et al. 1989, ApJ 345, 245). Hot dust may supply part of the light of 2023 at both wavelengths, so 17 mag of visible dust is a rough value.

The light lost between 1.0 and 2.2 µm since 1998 is about 230,000 Suns if the lines through the measured points are continued.

Spitzer at 3.6 µm within 2.4 arcsec: 4.5 mJy (2006.6), 2.7 (2015.2), 2.9 (2016.2); 18 neighbours scatter by 9%. Another choice of background gives 4.3, 2.9 and 3.1; an image of 2015.8 gives 2.8. JWST's image of 2023, blurred alike, gives 3.0 to 3.3 mJy, of which the star itself supplies 1.8 mJy.

Spitzer at 4.5 µm, measured alike with 11 neighbours that scatter by 6 to 7%: 6.2 mJy (2006.6), 3.0 (2015.2), 3.3 (2016.2). Subtracting the later images from those of 2006 leaves one point at the place of the star, within 0.4 arcsec and as narrow as Spitzer's star images, in both bands, and nothing comparable within 25 arcsec outside the nucleus. It holds about 1.7 mJy at 3.6 µm and 3.1 mJy at 4.5 µm. Because constant neighbours drop out, the star itself faded by more than the totals show. Its colour is that of dust near 670 K; if that holds at all wavelengths, about a million Suns of glow went missing between 2006 and 2015 (rough estimate). There is one visit in 2006, but the two bands were observed with separate detectors.

The Spitzer catalogue J/A+A/587/A121 (Williams & Bonanos 2016) gives 11.59, 11.13, 9.62 and 8.39 mag at 3.6, 4.5, 5.8 and 8.0 µm.

## Other explanations

A nova fades within a few years; this source was bright in 1998, 2006 and 2011 and still shines with roughly a million Suns. We found no infrared image from before 1998 that is sharp enough, so a supernova or a stellar merger that nobody noticed before then can't be excluded. Old supernovae that stay this bright usually shine in X-rays and radio waves as well; the nearest Chandra source lies 7.0 arcsec away, and SIMBAD has no radio source within 6 arcsec. The bright nucleus of a distant galaxy exactly behind the disc is unlikely for the same reason and because of the large change. Pulsating giants of ordinary mass reach only some tens of thousands of Suns.

## Not used

2MASS (00473184-2517424, July 1999, H 14.4 ± 0.4, K 13.16 ± 0.13) blends the star with its neighbours in this crowded field. Hubble's visible images of 2006 (F606W, F814W) show no star at the place, down to about 0.7 microjansky at 0.8 µm, which fits both readings of its spectrum; the Hubble Source Catalog has a faint entry 0.11 arcsec away. Public reduced images of the European Southern Observatory cover the place only in visible light. Raw infrared images of large ground-based telescopes were not searched.

## Files

`brightness.csv`, `fade_f164n.csv`, `field_stars_f164n.csv`, `nicmos_1998.csv`, `field_stars_1998.csv`, `hydrogen_1998.csv`, `change_2011_2014.csv`, `exposures_2011_2014.csv`, `places_and_widths.csv`, `spitzer_3p6um.csv`, `spitzer_4p5um.csv`, `searches.json`; `verify.py` recomputes the numbers of the entry. Fluxes in the two `f164n` tables are in microjansky within the aperture named, without correction for light outside it.

## Acknowledgements

Based on observations made with the NASA/ESA Hubble Space Telescope and the NASA/ESA/CSA James Webb Space Telescope (programmes listed above), obtained from the Mikulski Archive for Space Telescopes at the Space Telescope Science Institute, which is operated by the Association of Universities for Research in Astronomy, Inc., under NASA contracts NAS 5-26555 (Hubble) and NAS 5-03127 (JWST). We thank the teams of these programmes. This work is based in part on observations made with the Spitzer Space Telescope, which was operated by the Jet Propulsion Laboratory, California Institute of Technology, under a contract with NASA. It used the Hubble Source Catalog, the NASA/IPAC Infrared Science Archive, 2MASS, ESA's Gaia archive (Gaia, DPAC), the filter profile service of the Spanish Virtual Observatory, SIMBAD and VizieR (CDS, Strasbourg), Crossref, Zenodo and arXiv.
