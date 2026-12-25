# Data, method and limits

## Images

All images are public in MAST (checked 23 December 2026, no login).

- **Hubble:** pipeline mosaics (`drc` and `drz` files) of programmes 6716, 8234, 9299, 9774, 10522, 10579, 10585, 11360, 13364, 14059, 15330, 16316, 17225 and 17747, taken between 1998 and 2026.
- **JWST:** level 3 mosaics of programme 1783 (FEAST; M83 on 6 March 2023, NGC 4449 on 17 May 2023, mid-infrared images of NGC 4449 on 20 May 2024) and programme 3589 (NGC 4449, 18 May 2024). Mid-infrared images of M83 at 10 to 21 µm (programme 2219) do not cover the stars.
- **Gaia DR4:** epoch photometry of star 4 (6175800446347157248).

## The search

`search_counts.json` holds the counts. It is part of a wider search in nearby galaxies; only the two galaxies of the four stars are described here. We compared 4,683 stars of the Hubble Source Catalog in M83 and 3,733 in NGC 4449 with JWST's 1.5 µm images. Among them are 95.7% (M83) and 99.8% (NGC 4449) of the good Hubble stars brighter than 22.5 mag (AB) at 0.8 µm inside the JWST images. There are two tests:

- **Red and yellow stars** (2,499 and 2,653) are flagged when they are at least 1 mag fainter at 1.5 µm than stars of the same Hubble colour. Our four stars were found this way.
- **All others** (2,184 and 1,080), most of them blue or without a known colour, are flagged when they are fainter at 1.5 µm than even a pure hot star could be.

**What the search can miss.** Stars were erased on purpose by looking 1.7 arcsec beside them. The first test flags 97% of them in both galaxies, the second 69% in M83 and 93% in NGC 4449. So the search is not complete. A star without a known colour that faded by 1 to 2 mag can slip through, because the second test asks for more than that. Not every star flagged by the second test has been followed up. The counts give no rate, and nothing follows from them about whether other stars in these galaxies have vanished.

**Known objects.** In M83 the second test flags the disappearing star EQ J133654.7-295302.5 (Coll Rovira 2026, doi:10.5281/zenodo.25109287, CC BY 4.0; first noted in ATel 4723) at rank 2 of 2,184; rank 1 is a foreground star that moved. We knew its name, so it is a control and not a blind find. In NGC 4449 the test flags, without our looking for it, the luminous blue variable J122817.83+440630.8 (Solovyeva et al. 2021, MNRAS 507, 4352, arXiv:2208.05892), 39 arcsec from star 3. None of the four stars of that paper is star 3.

Measured in the same way as our four stars, EQ J133654.7-295302.5 is not detected at 1.15, 1.5 and 2.0 µm (0.12 ± 0.09, 0.11 ± 0.13 and 0.21 ± 0.15 microjansky) and has 26 microjansky at 4.4 µm, in agreement with that work (28 microjansky).

## How a change is measured

Every image is aligned on the stars of the Hubble Source Catalog around the target (typically good to 0.01 arcsec, with 17 to 186 stars in the optical and near-infrared images; fewer in Hubble's infrared images around stars 2 and 4, where 4 to 7 stars agree). The sharper image of a pair is blurred to the sharpness of the other. The light within 0.10 to 0.16 arcsec is measured above a ring around it, for the star and for steady neighbours of similar colour and brightness. `changes.csv` gives the change of the star minus the median change of the neighbours; their scatter is the uncertainty we quote. When fewer than 10 neighbours lie within 0.35 mag in colour, the limit is widened (`max_colour_diff`).

- "Same filter": the star's change needs no colour correction beyond that of the neighbours.
- "Similar filter": 1.15 µm is F110W of Hubble against F115W of JWST; 1.5 µm is F160W of Hubble against F150W of JWST. For star 3 also F200W, F300M and F444W of 2023 against F250M and F480M of 2024.

**Star 3 between May 2023 and May 2024.** The 1.5 µm mosaic of 2024 is smeared, so ordinary aperture values are unreliable. The 2023 image was therefore matched to it with a fitted blurring pattern, leaving out the star itself. The star is 1.0 mag brighter in 2024 than its 30 neighbours; none of these changed by more than 0.34 mag (`star3_1p5um_2023_2024.csv`). The sharp images at 2.5 µm (1.0 to 1.2 mag brighter than at 3.0 and 2.0 µm a year before) and 4.8 µm agree.

**Star 3 in 1998.** The image is a single exposure of 200 s. It was aligned on 145 stars of the same frame. At the star's place there is no point of light; the faint light measured there (2.65 mag below 2005) may belong to neighbours, so it is an upper limit. Empty places nearby scatter by about a quarter of that light, so the factor is 11 with a lower end near 9: the entry says about ten or more. The image at 0.55 µm of the same day shows nothing there either. An image of 1995 (programme 5446) has the place only at the noisy edge of the detector.

## Star, cluster or blend?

In the sharpest images all four are as narrow as other single stars (`positions.csv`). At 4.8 Mpc 0.08 arcsec is 1.9 parsecs, so very compact clusters can't be excluded by the images alone, but a cluster can't lose three quarters of its light in years. The places at 0.8, 1.15 and 1.5 µm agree within 0.01 arcsec. An unrelated source at least 0.7 times as bright as what is left of star 1 would lie within 0.02 arcsec of its place in about 1 of 500 cases. A companion of the star can't be excluded.

## Brightness and power

`brightness.csv` gives fluxes in microjansky and AB magnitudes, good to about 0.15 mag (light outside the aperture is corrected with neighbours and published values). Mid-infrared fluxes are good to about 30%, because the galaxies glow around the stars and the correction for the small aperture is rough. For F560W it was set so that EQ J133654.7-295302.5 gets its published 56.4 microjansky; JWST's own table of the light outside a small circle (jwst_miri_apcorr_0014) gives values about 10% higher. For F770W that table was used. The power output adds up the measured colours and a hot-body tail, corrected only for dust in the Milky Way (A_V 0.18 mag for M83, 0.05 for NGC 4449). Dust in the galaxies themselves would raise it: with 1 mag of dust stars 1 to 3 come out about 40% brighter. The value of star 3 mixes images of 2005 and 2019; in 2023 it was about 9,500 Suns. Distances: M83 4.8 ± 0.1 Mpc (arXiv:0805.1074), NGC 4449 4.0 ± 0.3 Mpc (J/ApJS/235/23).

## Notes on the stars

- **Star 1.** Fading at 2 to 4.4 µm is not measured, because no earlier image exists; its colours there are, within the scatter, those of its red neighbours. At 5.6 µm we find 6.9 ± 3.5 and at 7.7 µm 34 ± 20 microjansky, no detection. Two further measurements at 5.6 µm, with the image aligned again on nearby stars and with other circles, give 4.9 ± 1.9 and 4.9 to 6.5 ± 3. For comparison, EQ J133654.7-295302.5 has 56 microjansky at 5.6 µm. The dust limit assumes that dust gives off the lost power (about 28,000 Suns, our estimate) as a black body: 350 K would give about 21 microjansky at 5.6 µm, 300 K about 12, below our limit of about 17. The further measurements give limits of 11 to 15, so each of the three excludes 350 K. Dust near 1,000 K would shine at 4.4 µm with about 40 microjansky; JWST measured 2.2. Fading by the same amount at 1.15 and 1.5 µm is not what fine interstellar dust does (it would dim 1.15 µm about 1.5 times more). A star that only turned hotter is unlikely: to lose 1.5 mag at 1.5 µm with the same power it would need about 8,000 K, would have lost about 0.4 mag less at 1.15 µm, and would shine in the ultraviolet (0.275 µm), where Hubble saw nothing in February 2026. Only two Hubble dates precede the fading, so slow pulsation can't be excluded.
- **Star 2.** It faded about equally at 0.55 µm (1.2 mag) and 0.8 µm (1.3 mag) from 2004 to 2016. Fine dust would redden it more; coarse grains, patchy dust or light of a neighbour may be the reason. The rise from 2 to 7.7 µm shows warm dust. The source lies within 0.02 arcsec of the star and is almost as narrow as a single star (0.23 arcsec at 5.6 µm, 0.28 at 7.7 µm; a single star has 0.21 and 0.27). It is about ten times stronger than the patches of glow around it. So the dust is at the star or very close to it, though a small cloud there may add to the 7.7 µm light.
- **Star 3.** Its light dips by 0.6 mag at 1.87 µm and 0.4 mag at 3.0 µm compared with 18 red neighbours, which scatter by 0.02 and 0.06 mag. Water vapour absorbs there; such bands are typical of very cool, pulsating stars. No period is known. Its brightness and colour at 1.5 and 2 µm in 2023 lie close to those of the massive giants (AGB stars of about 4 solar masses and more) described from the same JWST images in arXiv:2507.03420; it may be one of them rather than a supergiant.
- **Star 4.** From 2009 to 2016 it brightened by 1.15 mag at 0.8 µm, 0.98 at 0.55 and 0.89 at 0.43, and not at all at 0.34 µm (0.05 ± 0.08 mag). At 1.87 µm (hydrogen, Paschen alpha) it is 0.67 mag brighter than expected from 1.5 and 2.0 µm; neighbours scatter by 0.10 mag, though a few in gas clouds show as much. Light of hydrogen in the red (H-alpha, 2009) is not significant (0.2 ± 0.2 mag). Gaia DR4 classifies the star automatically as a probable Cepheid (98%) but does not list it in its Cepheid table; a Cepheid would vary more in blue than in red light, and would repeat. Gaia's points show no significant period between 10 and 1,500 days: light curves with shuffled values give as strong a peak in about half of all cases. The proper motion in Gaia DR4 is zero within its error, as expected for a star in M83; the parallax is negative (-2.4 ± 0.5 milliarcsec), a sign of crowding. Gaia's points scatter by 0.1 to 0.3 mag, probably because of a neighbour 0.4 arcsec away. Points taken within a day of each other are not independent, so we use one value per visit (32 visits): the star is 0.29 ± 0.12 mag fainter in 2019 than in 2016, and a straight line through all visits since 2016 falls by 0.10 ± 0.02 mag a year. JWST shows the decline as well. In 2016 the star had 57.9 microjansky at 0.8 µm, in 2023 only 14.2 at 1.15 µm. From 0.8 to 1.15 µm the light of even the hottest star falls by no more than a factor of 2.1, so in 2023 the star was at least 0.7 mag fainter at 0.8 µm than in 2016 (0.6 with 10% error in the brightness scale). Compared with stars of its colour in 2016, it had lost about 1.4 ± 0.2 mag.

## Spitzer and ground-based images

Spitzer sees 1.7 arcsec as one spot. At 4.4 µm neighbours within that distance outshine stars 1 and 4 more than tenfold, and star 3 has an equally bright one 1 arcsec away, so Spitzer can't separate them. Star 2 has no such rival. The combined Spitzer image of M83 (Enhanced Imaging Products, IRSA) shows no source at its place, but random spots nearby scatter by about 18 microjansky at 4.5 µm, more than the 14 microjansky JWST found in 2023, so this says little. Ground-based images were not measured.

## Files

- `stars.csv`, `brightness.csv`, `changes.csv`, `neighbours.csv`, `positions.csv`, `colour_indices.csv`, `star3_1p5um_2023_2024.csv`, `star4_gaia.csv`, `search_counts.json`, `searches.json`
- `verify.py`: recomputes the numbers of the entry

Dates before 2009 in `changes.csv` and `brightness.csv` come from the cameras WFPC2 and ACS.

## Acknowledgements

We thank M. Coll Rovira for the open data set and note on EQ J133654.7-295302.5 (doi:10.5281/zenodo.25109287, CC BY 4.0), which served as comparison, as a test of our search and to set the scale at 5.6 µm.

Based on observations made with the NASA/ESA Hubble Space Telescope and the NASA/ESA/CSA James Webb Space Telescope (programmes listed above), obtained from the Mikulski Archive for Space Telescopes at the Space Telescope Science Institute, which is operated by the Association of Universities for Research in Astronomy, Inc., under NASA contracts NAS 5-26555 (Hubble) and NAS 5-03127 (JWST). We thank the teams of the JWST programmes 1783 (FEAST) and 3589. Based on the Hubble Source Catalog, version 3.

This work has made use of data from the European Space Agency (ESA) mission Gaia (https://www.cosmos.esa.int/gaia), processed by the Gaia Data Processing and Analysis Consortium (DPAC). It used the Spitzer Enhanced Imaging Products of the NASA/IPAC Infrared Science Archive, SIMBAD and VizieR (CDS, Strasbourg), NASA ADS and arXiv.
