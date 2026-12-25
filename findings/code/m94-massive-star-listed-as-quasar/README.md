# Data, method and limits

The star: RA 192.691002, Dec +41.068977 (J2000), Gaia DR2, DR3 and DR4 1527951898500731776, 202 arcsec from the centre of M94 (NGC 4736). Distance modulus used: 28.31 +- 0.08 (Tully et al. 2013, as in arXiv:1901.05277), 4.59 million parsecs. Published distances run from about 4.4 to 5.2 million parsecs; that changes the absolute magnitude by -0.3 to +0.1.

## Changes of brightness

**Gaia** (`gaia_g.csv`). Gaia DR4 epoch photometry, G band, 131 crossings from July 2014 to December 2019. Crossings with fewer than 7 CCD measurements or a flux error above 5% are marked "no". Median of August 2015: 18.72; from spring 2019: 19.24. Six stars of G 18.5 to 19.3 between 9 and 199 arcsec away change by at most 0.015 mag. Further stars of like brightness 178 arcsec and more away lie in the bright inner disc, are blended and were not used. The star itself is clean in Gaia DR3: RUWE 0.99, no double peaks (IPD 0), BP and RP together 1.25 times G, normal for its colour. Its BP minus RP colour changes little (0.53 to 0.58), but the H alpha line sits in RP.

**ZTF** (`ztf_star.csv`, `ztf_neighbours.csv`). Public light curves at IRSA, fitted star images, one field and chip per band, only measurements without flags, with errors under 0.25 mag and chi under 4. Yearly medians in g: 19.30, 19.44, 19.35, 19.15, 19.09, 19.07, 19.23, 19.16 (2018 to 2025). In r the star rose by 0.24 mag from 2019 to 2022. Ratio of the changes in r and g: 0.68; the usual dust law gives 0.69 (Schlafly & Finkbeiner 2011). The growing share of H alpha in r when the star is faint also makes g minus r larger; with a line of constant strength that would be about a third of the change of 0.11 mag. It is not the whole story: in i, without H alpha, the star rose by only 0.15 +- 0.03 mag from 2019 to 2021, in g by 0.29. Thinning dust, a hotter star or both remain possible.

**Before 2014.** The plates behind USNO-A2.0 (epoch 1950.4) and USNO-B1.0 already show the star at blue magnitude about 18.1 to 18.2 and red 18.4 to 18.8. These magnitudes are good to about 0.3 mag and are not used for changes.

## The spectrum

`desi_spectrum_2022.csv` is the public coadded spectrum of DESI DR1 (target 39633095476908100, night of 13 May 2022 in Arizona, one exposure of 973 s, bright programme), read from the file coadd-main-bright-10856. Wavelengths are vacuum values, corrected for the motion of the Earth. No light of the galaxy was subtracted, so weak lines of [N II], [S II] and part of the narrow core of H alpha may come from gas in M94.

- **H alpha:** equivalent width 125 A within 9 A of the line, 154 A within 40 A. Peak 25 times the starlight, core about 155 km/s wide (half height), wings to about 30 A on both sides.
- **The dip:** 146 km/s on the blue side of the peak, about 10 sigma below the shoulder next to it, in two pixels of 0.8 A. H beta shows only a hint of it. It may mark a slow wind. Such dips and broad H alpha wings are known from both types: Humphreys et al. 2017 (arXiv:1611.07986, Table 2) list them for luminous blue variables and also for the B[e] supergiants M33C-15731 (dip) and M33C-6448 (wings). So they do not decide the type.
- **Hydrogen, helium:** H beta 17.7 A, H gamma, H delta, Paschen; He I 587.6 nm 4.4 +- 0.3 A, 706.5 nm 3.6 A, 667.8 nm 1.3 A.
- **Ionised iron:** nine lines, each at least 3 sigma, 0.6 to 1.1 A.
- **Calcium:** triplet 849.8, 854.2, 866.2 nm: 8.7, 11.5, 10.5 A; forbidden pair 729.1 and 732.4 nm: 1.3 +- 0.3 and 1.6 +- 0.3 A. O I 844.6 nm: 5.7 A.
- **Weak or missing:** [O I] 630.0 nm 0.75 +- 0.21 A (gas of the galaxy may contribute), [Fe II] 715.5 nm 0.1 +- 0.2, [O III] 500.7 nm 0.2 +- 0.2, He II 468.6 nm absent (so it is not a hot Of or WN star).
- **Forbidden iron:** 19 lines of [Fe II] added up give 0.1 A, no more than the scatter of the same sum at other speeds (0.1 A).
- **What the lines say about the type:** in Humphreys et al. 2017 (Table 5) none of the confirmed luminous blue variables of M31 and M33 with a red spectrum shows [O I] or [Ca II], and none has warm dust. Their B[e] supergiants show both [O I] and [Fe II]. Our star has the calcium and the dust of the second group, but not its oxygen and iron. A third kind, the warm hypergiant, also shows calcium and dust, but no helium in emission; the clear helium lines speak against it.
- **Speed:** nine strong lines between 310 and 342 km/s, median 322. M94: +308 km/s (Karachentsev et al. 2013). The star lies near the minor axis of the galaxy, where the rotation adds little. The gas of M94 in the same fibre moves alike: [S II] 671.6 nm at 312 +- 7 km/s.

## The wrong redshifts

H alpha at the star's speed stands at 657.2 nm. Read as Lyman alpha this is redshift 4.406. Gaia DR3 gives 4.366 (4.358 to 4.373), which puts the line at 652.3 nm, 5 nm short. Gaia's spectra blur a line over several nm, and the seven known luminous blue variables with this error stand at 4.346 to 4.379 as well, so the reading as Lyman alpha is very likely but not proven. Gaia DR4 gives 1.3476 (1.3456 to 1.3497); H alpha read as the magnesium doublet at 279.9 nm (vacuum, mean) gives 1.348, an exact match. DR4 also marks the star as a source of its celestial reference frame (gaia_crf_source); at this distance its own motion is far too small to matter there. Read as doubly ionised oxygen (500.7 nm) the line gives 0.3122; the pipeline of DESI DR1 gives 0.312281, class galaxy, no warning.

`known_luminous_blue_variables.csv`: 13 stars called luminous blue variables in Massey et al. 2007 (AJ 134, 2474; M31, M33) or in papers on single stars. Three have no Gaia DR3 source within 1 arcsec, one has no redshift there; seven stand near 4.36 and two near 1.34 (H alpha read as magnesium at 280 nm). A small set chosen by us, not a complete sample.

## The prediction from colours

Maravelias et al. 2026 (A&A 709, A218, arXiv:2504.01232) sorted more than a million Spitzer and Pan-STARRS sources in 26 galaxies with a trained classifier. In M94 the public table has 18 sources of the class B[e] supergiant; ours is NGC_4736-120. The method recovers 50 to 80 per cent of the known B[e] supergiants and about 30 per cent of the luminous blue variables (arXiv:2203.08125), so it does not settle the type. It rests on the same infrared colours as our remark on warm dust and is not a second argument for the type.

## Infrared

`infrared.csv`. The SSTSL2 list gives circles of 3.8 and 5.8 arcsec; Khan 2017 (ApJS 228, 5) fits star images. From 3.6 to 8 micron the star gets brighter by a factor of 1.1 to 1.4. A bare hot star would fall to 0.2, a dense ionised wind to about 0.6. At 24 micron it is fainter than at 8, so the dust is warm. Dust of the galaxy inside the circles may add at 8 micron. WISE fluxes used by DESI are lower than Spitzer's; the resolution is poorer and the years differ.

## Hubble

Programme 10402, 19 May 2005, WFPC2 (planetary camera), F439W and F814W: a point 0.115 arcsec wide in F814W (Gaussian width at half height, not corrected for the telescope). The brightest other point, 9.4 arcsec away, is a foreground star (Gaia DR3 1527951898500733056, own motion 14 milliarcsec a year) and measures 0.119. So our star is not resolved. In the two single F814W exposures, before they are combined, the widths are 0.085 and 0.084 against 0.089 and 0.087 (a separate measurement, not part of the scripts here). A width of 0.115 arcsec is 2.6 parsecs at M94. A compact group of stars could hide in it; if one star makes the swing of 0.51 mag, it alone gives at least 37 per cent of the light, about 200,000 Suns. Hubble's ACS images of M94 do not reach this place.

## Light

Foreground dust: E(B-V) 0.0185 (SFD) x 0.86. No dust inside M94 was corrected. Absolute G magnitude -9.63 (August 2015) and -9.11 (2019). Without a bolometric correction this is 560,000 and 350,000 Suns; ultraviolet light and dust in M94 would raise both.

## What verify.py does not redo

The photometry of Gaia and ZTF, the reduction of the DESI spectrum, the widths in Hubble's images and the catalogue fluxes are taken as given in the tables.

## Acknowledgements

This work has made use of data from the European Space Agency (ESA) mission Gaia, processed by the Gaia Data Processing and Analysis Consortium (DPAC). Based on observations obtained with the Samuel Oschin Telescope 48-inch and the 60-inch Telescope at the Palomar Observatory as part of the Zwicky Transient Facility project, supported by the U.S. National Science Foundation and a collaboration of partner institutions; light curves from the NASA/IPAC Infrared Science Archive. This research used data obtained with the Dark Energy Spectroscopic Instrument (DESI), managed by the Lawrence Berkeley National Laboratory for the U.S. Department of Energy, Office of Science; DESI is conducted on Iolkam Du'ag (Kitt Peak), a mountain with particular significance to the Tohono O'odham Nation. Based on observations made with the NASA/ESA Hubble Space Telescope, obtained from the Mikulski Archive for Space Telescopes at the Space Telescope Science Institute, operated by AURA under NASA contract NAS 5-26555. Based in part on observations made with the Spitzer Space Telescope, operated by the Jet Propulsion Laboratory, California Institute of Technology, under a contract with NASA. This research used VizieR (CDS, Strasbourg; DOI 10.26093/cds/vizier) through its copy at Harvard, arXiv, Zenodo and Crossref.
