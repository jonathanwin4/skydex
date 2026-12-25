# Data, method and limits

The star: RA 359.475445, Dec -32.601739 (J2000), Gaia DR4 2313979399554487040, one arcminute from the centre of NGC 7793. Distance used: 3.6 million parsecs (published values run from 3.4 to 3.9; at 3.4 all luminosities shrink by 11%).

## Images

All images are public (checked 23 December 2026, no login).

- **Hubble (MAST):** programme 13364 (18 January 2014: F438W, F555W, F814W), 15330 (15 January 2018: F110W, F160W). Programme 8599 (19 April 2001, F814W) through the Hubble Source Catalog.
- **Webb (MAST):** programme 2130 (NIRCam F200W and F444W, 20 October 2023; MIRI F1000W and F2100W, 17 July 2023) and programme 10046 (NIRCam F187N, F335M, F360M on 3 November and F150W, F300M on 4 November 2026; MIRI F770W, F1000W, F1130W, F2100W on 8 November 2026).
- **Euclid (IRSA, DR1):** 8 December 2023, VIS and the NISP single-visit stacks in Y and H. In the merged mosaic of the survey missing pixels cut into the star; its H image then makes the star look 1.2 to 1.3 mag fainter instead of 0.95, and was not used. In J missing pixels come close to the star in the single-visit stack too, so J was left out.
- **Blanco Telescope (NOIRLab Astro Data Archive):** DECam i band, 2017 to 2025 (programmes 2016B-0124, 2017A-0260, 2019A-0305, 2022B-297190, 2023B-851374, 2025A-729671, 2025B-240381), and Mosaic II I band, 12 December 2004.
- **Spitzer (IRSA):** nine 3.6 µm mosaics, June 2004 to October 2019.
- **Gaia DR4:** 81 brightness measurements, October 2014 to November 2019. **VISTA:** VIKING catalogue (II/343), October 2010.

## 1.5 µm: Hubble 2018 against Webb 2026

Webb's F150W image was blurred to the sharpness of Hubble's F160W image and sampled on Hubble's pixels; star and field stars were then measured in the same apertures in both. 192 field stars have the star's F110W-F160W colour within 0.15 mag. The star is 2.19 mag fainter than they are, with a scatter of 0.08. Three blurs and four apertures (0.21 to 0.51 arcsec) give 2.17 to 2.29 mag (`hubble_webb_apertures.csv`): centre and halo agree, so saturation or a misplaced aperture plays no role. The star was re-centred in every image; it lies within 5 mas of the place expected from its neighbours. Among the 192 field stars the largest fading is 0.48 mag. Two much fainter stars outside this range of colours faded more, by 1.9 and 1.4 mag (RA 359.47560, Dec -32.59258 and RA 359.47015, Dec -32.59658), probably long-period variables. A second analysis with a freely fitted blur gives 2.15 mag for our star. The filters differ slightly (1.40 to 1.68 µm against 1.33 to 1.67 µm); the colour slope of the field is 0.1 mag per magnitude.

## Webb alone, 2023 to 2026

Programme 2130 used F200W (1.99 µm), programme 10046 the neighbouring narrower filter F187N (1.87 µm). Against 273 field stars with the star's colours of 2026 (F150W-F187N and F300M-F360M within 0.15 mag) the star lost 1.16 mag (scatter 0.10); against the 88 brighter ones 1.10 (0.08). A straight line between its own values at 1.87 and 3.0 µm in 2026 gives the same loss at 1.99 µm. Water vapour in a cool star weakens light near 1.9 µm, but in 2026 the star's F150W-F187N colour was that of its neighbours. At 4.4 (2023) and 3.6 µm (2026) the star fell by 0.8 mag against 1,151 field stars; the filters differ more, so this is only a cross-check.

## Blanco Telescope

Seeing blurs the star with its neighbours from the ground. For each exposure Hubble's F814W image of 2014, without the star, was blurred with a freely fitted pattern plus a smooth sky (field 48 arcsec wide, the star's surroundings left out of the fit); then the star's brightness was fitted with the same pattern. The median of 40 field stars measured alike stays within 0.06 mag of zero on every date; single stars scatter by 0.1 to 0.3 mag. Exposures in i whose field stars scatter by more than 0.5 mag were dropped (one, taken through cloud on 28 August 2021). `blanco_i.csv` gives magnitudes below the state of January 2014. In r and z (`blanco_r_z.csv`) the zero depends on colour, so only changes count: from 2017 to October 2022 the star fell by about 0.3 mag in r, 0.2 in i (June 2017 as start) and 0.5 in z (August 2017 as start). Visible light did not redden the way fine dust would make it.

How much of the faded star's light is left in a blurry image depends on how much of its halo is counted as star; this makes the 1.05 mag uncertain by about 0.1. A second analysis with a full star image gives 1.11. Without any Hubble image, blurring the DECam image of November 2025 to the sharpness of August 2019 and subtracting it leaves a loss of 46% in a circle of 1 arcsec radius that still holds all neighbours: at least 0.67 mag, 45 times the noise.

## Euclid

Hubble's 2018 images were blurred to Euclid's sharpness and sampled on its 0.3 arcsec pixels. H against F160W: 0.93 to 1.00 mag fainter in most settings, Y against F110W: 1.03 to 1.18 (`euclid_2023.csv`). VIS against Hubble's F814W of 2014: 0.8 ± 0.1 mag fainter than 39 isolated neighbours of the same F555W-F814W colour.

## Spitzer

Ten faint stars within 2 arcsec, with 47 microjansky together, blend with the star. Webb's F360M image of 2026, without the star, was blurred to match each Spitzer mosaic and the star fitted as above. Six control stars scatter by 4 to 13 microjansky. All values are on the scale of Webb's F360M image, so Spitzer and Webb compare directly. How the sky next to the star is treated moves its level by 10 to 25 microjansky on all dates; a second analysis gives 95 to 104 in 2004 and 183 in early 2018. The 0.8 mag since 2018 is therefore uncertain by 0.15.

## Warm dust

At 10 µm the point is as sharp as a single star and lies within 50 mas of the star (image of 2026). The rough absolute flux is 170 microjansky (good to about 15%); 2026 over 2023 is 0.96 to 0.98, and 13 other sources have a median of 0.96 (scatter 0.09). The brightness at 7.7, 10 and 11.3 µm (80, 170, 165) has the hump of silicate grains, as around cool supergiants. At 21 µm a gas cloud half an arcsecond away blends in.

**How far away is that dust?** At 335,000 Suns, black grains have 250 K at 700 astronomical units (4 light-days), grains twice as hot as black ones at 2,900 (17 light-days). Such dust feels a change of the star within weeks. From October 2023 to November 2026 the star lost two thirds of its light near 2 µm; had the dust received half as much light as before, its 10 µm glow would have dropped by more than half. This argument fails if the 10 µm light comes from another object: Webb's sharpness at 10 µm is 0.33 arcsec, 19 light-years.

## Temperature and light

The values of early 2018 at 1.15, 1.54 and 3.6 µm fit a black body of 3,260 K within 3%. Dust cannot be that hot, so this was starlight. In 2026 the values from 1.5 to 3.6 µm look like 1,800 K: redder, by starlight seen through dust, hot dust, or both. The light sent our way, summed from 0.43 to 21 µm with straight lines between the points, was about 335,000 Suns near 2018 (visible light of 2014, when the star was some 0.35 mag fainter there than in January 2018) and about 86,000 in 2026 (visible light of the end of 2025). No correction for dust in front; expect errors of 15 to 20%.

## Not the nucleus of a distant galaxy

Gaia's automatic classifier, which sees only the slow changes of brightness, prefers a galaxy nucleus (0.79), and Gaia DR3 lists the star among its galaxy candidates with an automatic redshift of 0.32. Everything else speaks for a star: Webb sees a point, the spectrum peaks near 1.5 µm like a surface of 3,260 K and drops steeply to the blue (22.9 mag in F438W, 19.0 in F814W), the silicate hump stands at its rest wavelength near 10 µm, and the nearest X-ray source of the XMM-Newton catalogue is 9.6 arcsec away.

## Fine dust in front?

Average interstellar dust (Cardelli et al. 1989, ApJ 345, 245) that takes 0.97 mag at 1.77 µm takes 3.6 mag at 0.8 µm. By December 2023 the star had lost about 1.1 mag there since January 2018. Larger grains, a cloud that covers only part of the star, or starlight scattered around the cloud could explain the difference. From 1.5 to 3.6 µm the fading shrinks to 0.35 of its size, close to average dust (about 0.3).

## Motion

Star images fitted in Hubble's F814W image of 18 January 2014 and Webb's F150W image of 4 November 2026, field aligned on 96 neighbours within 25 arcsec: +0.22 ± 0.13 mas a year east, +0.09 ± 0.16 north. An independent measurement against 66 neighbours gave +0.32 ± 0.14 and +0.07 ± 0.17, and found the known motion of a foreground star in the same images. Gaia DR4 lists -0.77 ± 0.20 mas a year in declination, which these images do not confirm, and a parallax of 0.91 ± 0.43 mas (2.1 sigma), which was not measured again; at that distance our motion would mean less than about 2 km/s sideways, so crowding is the likely cause of both.

## A catalogue trap

The Hubble Source Catalog lists two F555W values for this star that differ by 1 mag. Both come from the same exposure of 18 January 2014; the fainter one belongs to a blue neighbour 0.2 arcsec away. In our fits that neighbour has 23.2 mag in F555W, against 21.1 for the star.

## Files

`brightness.csv` (every date and telescope), `field_stars_2018_2026.csv`, `hubble_webb_apertures.csv`, `field_stars_webb_2023_2026.csv`, `blanco_i.csv`, `blanco_r_z.csv`, `gaia_g.csv`, `spitzer_3p6um.csv`, `euclid_2023.csv`, `warm_dust_10um.csv`, `motion.csv`, `searches.json`; `verify.py` recomputes the numbers of the entry. Fluxes in the field star tables are in microjansky within the aperture, without light outside it.

## Acknowledgements

Based on observations made with the NASA/ESA Hubble Space Telescope and the NASA/ESA/CSA James Webb Space Telescope (programmes listed above), obtained from the Mikulski Archive for Space Telescopes at the Space Telescope Science Institute, operated by the Association of Universities for Research in Astronomy, Inc., under NASA contracts NAS 5-26555 (Hubble) and NAS 5-03127 (JWST). We thank the teams of these programmes. This work uses data of the ESA mission Euclid and its consortium, and is based in part on observations made with the Spitzer Space Telescope, which was operated by the Jet Propulsion Laboratory, California Institute of Technology, under a contract with NASA; both through the NASA/IPAC Infrared Science Archive. It uses data obtained with the Dark Energy Camera (DECam), constructed by the Dark Energy Survey collaboration, and with Mosaic II, at the Víctor M. Blanco 4-meter Telescope, Cerro Tololo Inter-American Observatory, NSF NOIRLab, managed by AURA under a cooperative agreement with the U.S. National Science Foundation. It uses data from the ESA mission Gaia, processed by the Gaia Data Processing and Analysis Consortium (DPAC), the VISTA VIKING survey (ESO programme 179.A-2004), the Hubble Source Catalog, VizieR (CDS, Strasbourg), arXiv and Zenodo.
