# Four white dwarfs with heated companions: data, method and limits

`verify.py` (standard library, about 20 seconds) recomputes the quoted numbers from the tables here. `TRIALS=1000` runs fewer random clocks and is faster.

| File | Content |
|---|---|
| `stars.csv` | Position, Gaia number, clock from ZTF (time of maximum in MJD, TDB, at the centre of the Solar System), half swings per colour, published temperature and gravity of the white dwarf, its mass (helium core, or carbon-oxygen core for J0835+3155), adopted speeds |
| `exposures.csv` | 41 single exposures: middle of the exposure, lap with its clock error, speeds and strengths of the lines. A gain of 9 or more counts as seen; below that the speed means little |
| `calcium.csv` | The spectra around the three calcium lines, one exposure at a time, divided by their median |
| `halpha_j0835.csv` | Extra H alpha light of J0835+3155 in steps of 75 km/s, after the continuum and the white dwarf's own line are taken out |
| `planted.csv` | Lines planted into the spectra at known speeds, and the speeds that came back |
| `controls.csv` | Calcium in J1611+4017 and in four white dwarfs without known companions |
| `light_curves.csv` | ZTF brightness in twelve steps of the lap |
| `searches.json` | Log of the literature and catalogue searches |

## Clock

One frequency and one time of maximum per star, fitted to all ZTF points (IRSA, g, r and i, own swing in each colour); errors from 100 redraws of the nights. ZTF times are Sun-centred and at mid-exposure; 69.2 s are added for TDB. The error of the lap is listed for every spectrum: at most 0.014 in LB 567, J1541+1209 and Ton 57; 0.096 in 2003 and 0.011 later for J0835+3155. No lap is miscounted. For LB 567 a period twice as long (0.2118 d, as listed in VSX) fits the calcium lines far worse (gain at most 127 against 210, tried in steps of a quarter lap).

## Spectra

SDSS (single exposures inside the DR20 files): plate 1209 and field 15059 (J0835+3155), plate 3830 and field 101284 (LB 567), plate 4886 (J1541+1209), plate 11387 (Ton 57). DESI DR1: tiles and exposures as listed, 1.1 to 24 minutes long. Wavelengths are vacuum and Sun-centred as delivered. Times are moved to the middle of the exposure, to TDB and to the centre of the Solar System.

## Calcium

- Lines at 8500.36, 8544.44 and 8664.52 Angstrom, where these white dwarfs have none. A smooth curve plus three lines of 50 km/s width (sigma, before the instrument's blur), smeared over the exposure, at mean speed minus K times the sine of the lap, with strength following the lit part of the companion. Only points more than 9 sigma off a smooth curve are dropped (4 of 7,486), because a tighter cut can remove the peak of the companion's own line.
- What each survey shows alone in calcium is printed by `verify.py`. SDSS has no useful calcium for J0835+3155; there its part rests on hydrogen.
- Planted lines, 40 per speed at 150 to 300 km/s, with the star's own line taken out first: J0835+3155 and Ton 57 come back within 8 km/s with a scatter of 6 to 11.
- Random clocks (one random start of the lap per observing run), calcium, 20,000 tries: 0 fit as well in J0835+3155 and LB 567, 16 in J1541+1209 and 101 in Ton 57. A second, independently written program gives 0, 0, 14 and 91 of 20,000, and with hydrogen and calcium together 0, 3, 26 and 47 of 20,000.
- The search covered 359 white dwarfs with a known rhythm and single spectra in SDSS or DESI; 91 of them show a clear hydrogen line (gain above 50). At the rate of Ton 57 about half a chance match is expected among them.

## Hydrogen

- Joint fit of H alpha to H delta: the white dwarf's line (wide wings and a narrow core), a smooth continuum and one emission line. Half swings with the strength tied to the lit part, and with a free strength in every spectrum: J0835+3155 204 and 202 km/s, LB 567 209 and 225, J1541+1209 218 and 215, Ton 57 228 and 237. Fit errors are 4 to 11 km/s. Planted lines at 180 and 240 km/s come back within 6 km/s and scatter by 5 to 8.
- `exposures.csv` lists the speed of H alpha in each spectrum by itself, with the white dwarf's line taken from the joint fit. The table in the entry quotes the swing through these single speeds.
- Hydrogen in each survey by itself, strongest single spectrum, H alpha alone: SDSS 5, 25, 15 and 16 sigma and DESI 25, 23, 22 and 25 sigma (J0835+3155, LB 567, J1541+1209, Ton 57); the four SDSS spectra of J0835+3155 that show the line reach 9 sigma together. The same line fitted at 126 to 1,638 places per star and survey without a line gives at most 4.7. The DESI spectrum of Ton 57 has its glow at -25 km/s, where the hydrogen line of the night sky also lies (-24), but the sky line is far too weak: the glow has 5 Angstrom, and H beta, H gamma and calcium show it at the same speed.
- SDSS alone and DESI alone, hydrogen, random clocks that fit as well (one random start of the lap per observing run; one lap position in 100 where there is only one run): J0835+3155 3 of 3,000 and 0 of 3,000; LB 567 19 of 3,000 and 3 of 100; J1541+1209 3 of 100 and 48 of 100; Ton 57 3 of 100 and 9 of 100. The surveys taken alone are thus conclusive in J0835+3155 and, for SDSS, in LB 567; in the other two the clock is tested by both together.

## Controls

- J1611+4017 (published: 229.5 +- 7.0 km/s in calcium, white dwarf 53 +- 11; Myung 2026, doi 10.5281/zenodo.24720702), nine spectra: 210 (210 to 220) in calcium, 224 from the two DESI spectra alone, 188 +- 12 in hydrogen, white dwarf 59 +- 14. We therefore quote the glow of the other stars to 20 km/s, not 10.
- Four white dwarfs of similar temperature (23,800 to 26,100 K) without known companions, SDSS plates 10910, 5852, 3693 and 3694, 16 exposures, each tried with the clocks of all four stars: gains of at most 12 in calcium and 7 in H alpha, against 210 to 595 in calcium for the four stars.

## White dwarf

The glow fills the middle of the white dwarf's lines and can fake or hide a motion. In lines planted into the spectra, a fit that ties the strength of the glow to the lit part of the companion reads the white dwarf's swing up to 30 km/s too low if the real strengths differ from that rule; a fit with a free strength in every spectrum does not. We therefore use the free fits and the single speeds from H beta to H delta. Adopted: J0835+3155 55 +- 25 km/s (single speeds alone: 36 +- 34, no detection by itself), LB 567 65 +- 14 (fits with other cuts and strength rules give 47 to 79), J1541+1209 55 +- 12, Ton 57 85 +- 20 (48 to 110; the low values come from tied strengths).

## Companion masses

- Temperature and gravity of the white dwarfs are published values from the SDSS DR20 tables and from Swan et al. (2026, DESI). LB 567, J1541+1209 and Ton 57 are light enough (0.39 to 0.43 suns) to have helium cores; their mass is the published one from the same fits. J0835+3155 has a gravity too high for a helium core. Its published masses are 0.58 (DESI, Swan et al. 2026), 0.69 +- 0.13 (SDSS spectrum of 2003, Bedard et al. 2020) and 0.35 (SDSS DR20 table, from a spectrum of low quality whose lines are filled by the glow). We take 0.58 +- 0.10. The Gaia parallax (1.46 +- 0.20 mas) agrees: at 32,500 K and G = 19.28 the Montreal tables (Bedard et al. 2020) expect 1.4 mas for 0.58 suns and 0.9 for 0.35.
- The companion's mass is the white dwarf's mass times the ratio of the two speeds. The tilt of the orbit does not enter, so these are neither minimum masses nor averages over the tilt. The tilt follows afterwards from the speeds: about 58, 59, 54 and 63 degrees in the order of the table, each good to about 10. Eclipses of the white dwarf would need more than 79.
- Half swing of the glow used for the masses, between calcium and hydrogen: J0835+3155 215 +- 20 km/s, LB 567 215 +- 20, J1541+1209 208 +- 20, Ton 57 228 +- 20.
- The glow comes from the near side. Its centre may lie anywhere between the companion's centre and its inner edge.
- Medians, 68 and 95 per cent ranges and the share of draws below 0.075 suns are printed by `verify.py`. None of the four is settled as a star or as a brown dwarf.

## Limits

In Ton 57 all SDSS spectra come from one night and show only the approaching half; the turn at full light rests on the DESI spectrum. We did not look for eclipses.

Left out: SDSS J132308.64+055901.0 (2.6828 hours, heated companion noted by Swan et al. 2026). Its glow moves in the same sense, but with the clock error of 0.06 laps in 2011 the half swing is known only to about 50 km/s (230 in calcium, 140 to 225 in hydrogen).

## Acknowledgements

Funding for the Sloan Digital Sky Survey has been provided by the Alfred P. Sloan Foundation, the Heising-Simons Foundation, the National Science Foundation, the U.S. Department of Energy Office of Science and the Participating Institutions. This research used data obtained with the Dark Energy Spectroscopic Instrument (DESI), Data Release 1 (CC BY 4.0), managed by the Lawrence Berkeley National Laboratory. Based on observations obtained with the Samuel Oschin 48-inch Telescope at the Palomar Observatory as part of the Zwicky Transient Facility project; light curves from IRSA. It uses data from the European Space Agency mission Gaia, processed by the Gaia Data Processing and Analysis Consortium (DPAC), the Montreal cooling models and the VizieR catalogue service (CDS, Strasbourg; mirror at the CfA).
