# Four white dwarfs with opposite brightness swings in different colours: data, method and limits

`verify.py` (standard library, about 20 seconds) recomputes the quoted numbers from the tables here.

## Tables

| File | Content |
|---|---|
| `stars.csv` | The four stars and PB 5130 (known magnetic, for comparison): positions (Gaia DR4, epoch 2017.5), type, temperature, mass, period, period in Gaia's tables, neighbours in Gaia DR3 |
| `results.csv` | Swing, peak and shift from g in each ZTF colour. `g_along_this_colour` is the g swing measured at the peak of the other colour (negative: g fades when the other brightens), `this_colour_along_g` the reverse; `opposite_sigma` is the weaker of the two, `opposite_sigma_night_means` the same with one value per night (the entry quotes this one) |
| `other_telescopes.csv` | The same in Pan-STARRS (g against i and z) and in Gaia's own colours (BP against RP), with chance levels |
| `blind_search.csv` | Strongest period in every data set by itself |
| `census.csv` | Largest shift between two ZTF colours for 723 periodic white dwarfs |
| `ztf_points.csv`, `gaia_points.csv`, `panstarrs_points.csv`, `tess_points_J0157.csv` | The measurements. `star_number` as in `stars.csv`; brightness is the percentage above or below the median |
| `searches.json` | Log of the catalogue and literature searches |

## Times

All times are MJD in the TDB scale as seen from the Sun or the centre of the Solar System, at the middle of the exposure. ZTF: IRSA's `hjd` plus 69.2 s. Gaia: `obs_time` minus 19.6 s (TCB to TDB). TESS: the times delivered with the images. Pan-STARRS: `obsTime` corrected for the travel time of light. The few seconds between the Sun and the centre of the Solar System do not matter for turns of hours to days.

## ZTF

- IRSA light curves with `catflags` = 0; fields with fewer than 10 points left out; each field and colour set to its own median; points more than six robust standard deviations out removed.
- Swings come from a single wave in each colour at one common period. The real curves are not exact waves: GALEX J0157+3358 has a sharp maximum and a flat minimum in r. A single wave is a fair summary, and the figure shows curves with a second wave added where there are more than 120 points.
- Period errors are the range in which the fit gets worse by one in chi-square.
- Gaia J0550+3117 has 37 points in i, LSPM J0225+5752 has 52, Gaia J0725-0225 has 69. The g against r comparison does not depend on them.
- Artefacts. Adding the height above the horizon (airmass), the hour angle and the age of the Moon to the fits changes every swing by less than its error (largest: LSPM J0225+5752 in i, 4.4 to 4.8%). Periods one cycle per day away fit worse by at least 99 in chi-square, those one cycle per year away by at least 213. Gaia, which is not tied to nights, has the strongest signal of its light curve at the same period for all four.
- Nights as the unit. ZTF sometimes takes more than 100 exposures of a field in one night (r of Gaia J0725-0225: 262 of 694 points in a single night; also Gaia J0550+3117 and LSPM J0225+5752), and these share one error of the night. `verify.py` therefore also averages each night to one value and adds the scatter from night to night. Opposite colours then stand at 5.3 sigma (GALEX J0157+3358), 4.6 (Gaia J0550+3117) and 6.3 (LSPM J0225+5752) in g against r, and at 4.5 (Gaia J0725-0225) in g against i. Drawing whole nights at random 400 times gives 5.1, 3.9, 6.1 and 4.5.
- In r Gaia J0725-0225 hardly varies: g against r reaches only 2.2 sigma with one value per night, a second wave at half the turn (0.8%) is as strong as the one at the turn, and no period in r stands out (the 0.74 days in `blind_search.csv` come from the crowded nights). Its opposite colours rest on g against i.
- An error shared by all ZTF data would show in other stars. 1,142 other white dwarfs with ZTF light curves were folded on each of the four periods (their own period fitted as well): none shows g opposite to r or i above 2.6 sigma. ZTF's magnitudes carry no colour correction that would mix g and r (the colour coefficient is delivered separately); adding that coefficient to the fits changes no swing by more than its error.
- A star with two similar sides would turn once in twice the listed time. No colour shows a significant wave at twice the period, and the opposite colours do not depend on it.

## Gaia DR4

The archive's light curve service did not answer on 2026-12-23. The light curves were read from the public bulk files of the same release (EpochPhotometry). In G alone the four periods come out at 6.9863, 0.513277, 3.86021 and 0.444544 days, within 1.3 standard errors of ZTF's. G covers both colours, so opposite swings partly cancel in it: Gaia J0725-0225 swings 7.5% in ZTF g but only 1.5% in G. The two colours of Gaia, BP and RP, are too noisy one by one (`other_telescopes.csv`): for LSPM J0225+5752 and Gaia J0725-0225 they lean the same way as ZTF, with chance levels of 1.4 and 0.9%. For the known magnetic EGGR 428, which is brighter, BP and RP alone show opposite swings: 1.4 +- 0.3% and 1.8 +- 0.4%, 0.49 +- 0.05 turn apart.

## Pan-STARRS

- Detections with `psfQfPerfect` above 0.9, at least 1% error added. Exposures come in groups a few minutes apart; each group counts as one measurement, which leaves 4 to 8 per star in g, i and z (11 at most, for PB 5130).
- Carrying ZTF's period back to 2010 to 2014 adds 0.02 to 0.05 turn (`shift_error_from_period`), which is not part of `shift_error`.
- `chance_blue`, `chance_red` and `chance_both`: share of 4,000 shuffles of the measurements among the times that match ZTF's g peak, ZTF's red peak, or both, at least as well. g against i and z was chosen after looking at several combinations of filters, and the chances do not allow for that.
- What each star shows: GALEX J0157+3358, i and z with 16.7 +- 1.8% at ZTF's red peak, g too few points; Gaia J0725-0225, g with 8.1 +- 1.2% at ZTF's g peak, the near-infrared part only at a 7% chance level; LSPM J0225+5752, i and z with 2.8 +- 0.7%, g nothing; Gaia J0550+3117, both parts at a joint chance level of 2%.

## TESS

- GALEX J0157+3358, sectors 17, 18, 58 and 85, 9 x 9 pixel cutouts of the full-frame images. In each half-hour average a star-shaped profile at the Gaia position plus a flat background is fitted; trends longer than 0.8 days are removed.
- The four sectors give 0.40, 0.40, 0.39 and 0.38 electrons per second with peaks within 0.04 turn. Two pixels away in eight directions the same fit gives a quarter of that on average. Without any knowledge of ZTF the strongest period between 4 and 17 hours is 10.669 hours.
- With the catalogue brightness of 19.25 (TESS Input Catalog) the swing is about 13%, between ZTF's r and i.
- Gaia J0550+3117 and LSPM J0225+5752 were tried too: the first shows nothing convincing (a signal in one sector, none in another), the second is lost among brighter neighbours. Gaia J0725-0225 was not tried, because its turn is half a TESS orbit.

## Comparison with 723 other stars

- White dwarfs chosen by colour and brightness in Gaia DR4 for which Gaia's tables give a period with a chance probability below 1e-5, not following the scan direction, whose period ZTF confirms, and whose swing exceeds 4.5 standard errors in at least two ZTF colours. The four stars are among them. Stars set aside for another study are not included. Some are hot subdwarfs or close pairs.
- For each the largest shift between two colours was taken. 712 lie below 0.12 turn, 11 above 0.27; nothing lies in between. The limit was set after seeing this gap.
- Stars with eclipse-like dips (18) and with periods of the Moon or the day (6) were set aside. A separate count that includes them, with other weights and field zero points, finds the same eleven stars out of step, and all others below 0.14 turn.
- Of the 11, seven are magnetic white dwarfs with measured fields, in million gauss: SDSS J1630+2724 35 and GALEX J0319+4628 189 (Jewett et al. 2024, arXiv:2407.04827), PB 5130 about 150 (96 and 258 in other models), EGGR 428 300 to 337 and EGGR 250 100 (Hernandez et al. 2024, arXiv:2401.15158), CSO 572 134 (Kilic et al. 2026, ApJ 1000, 216, arXiv:2602.07246; the fit to its DESI spectrum is in doi:10.5281/zenodo.18332706), ZTF J0146+4914 90 (van Roestel et al. 2025). 446 of the 712 have a spectral type in SIMBAD, 19 of them magnetic; newer lists may add more, so 19 is a lower limit. So strong fields often leave the colours in step, but opposite colours have so far come only with strong fields.
- For EGGR 250 the shift of 0.45 holds for the period from ZTF alone; at Gaia's more exact period (1.33107 days) it is 0.25.
- With a lower limit of 3.5 standard errors two more stars are out of step: SDSS J0732+6623 (34.3 hours; r against i 0.45 turn; magnetic, 99 million gauss, Manser et al. 2023) and WDJ215009.13+471257.26 (3.431 days, a candidate cycle in doi:10.5281/zenodo.23113325; g against r 0.35 turn, r only 0.5 +- 0.1%; uncertain helium type, no field known to us). If its r swing is real, that star is a possible exception to the rule or a further candidate. At 3 standard errors a faint object without a catalogue type is added (85.8 minutes, g against i 0.38 turn), too weak to use.
- Names of the other 712 are left out because these stars are still being studied.

## Is GALEX J0157+3358 a pair?

- CatWISE2020 has no source within 10 arcsec of it, although stars of W1 = 17.8 are detected there at 10 sigma. At 198 parsecs that means an absolute W1 fainter than 11.3. Every red dwarf is brighter; only a brown dwarf of mid-L type or cooler could hide.
- Such a brown dwarf would give only a few per cent of the light in i (estimate from typical brown dwarfs), so neither its shape nor a heated side can cause a swing of 16%. A white dwarf of this size warms a companion at that distance (about 2.6 solar radii) to some 750 K only, and reflected light would stay below 0.2%.
- What remains is light from gas that falls from an unseen brown dwarf onto a magnetic white dwarf, as in ZTF J0146+4914. There the orbit takes 2.06 hours; in a 10.67-hour orbit a brown dwarf is far from filling its Roche lobe, so only a weak wind could feed the star.
- The estimated mass (1.09 solar masses) and temperature (14,000 +- 3,400 K) match four of the seven magnetic stars out of step: PB 5130, CSO 572, GALEX J0319+4628 and SDSS J1630+2724 have 1.01 to 1.06 solar masses and 11,100 to 14,400 K. A single, rotating magnetic white dwarf is therefore the simpler reading.
- No X-ray source is listed in 2RXS or 4XMM at any of the four stars; J0157+3358 lies outside the public half of the eROSITA sky.

## The stars

- Temperatures and masses: Vincent et al. (2024) from Gaia's low-resolution spectra for three; Gentile Fusillo et al. (2021, hydrogen model) for GALEX J0157+3358, with an uncertainty of 3,400 K. Models without a magnetic field were used, so the numbers would shift if the stars are magnetic.
- Vincent et al. type EGGR 428, SDSS J1630+2724 and PB 5130 as featureless (DC), although all three are strongly magnetic. The same type for Gaia J0550+3117 and, uncertain, for LSPM J0225+5752 therefore neither shows nor excludes a field. Gaia J0725-0225 has an uncertain hydrogen type (DA, probability 0.65).
- LSPM J0225+5752 stands in a list of white dwarfs with a tentative infrared excess (doi:10.5281/zenodo.25382203). A red star 5.0 arcsec away can account for that in the wide beam of WISE.
- Neighbours. At the listed periods the star 5.0 arcsec from LSPM J0225+5752 swings by 0.4 +- 0.2% in r and 0.8 +- 0.7% in g; the stars 3.7 and 8.7 arcsec from Gaia J0550+3117 by less than 0.4%; the star 11.3 arcsec from Gaia J0725-0225 by 2.1 +- 0.9% in g, in step with it. None of these is significant.

- ZTF once raised an alert at GALEX J0157+3358 (ZTF24abhhjii, 12 September 2024, r). It has a low reality score and falls on the red maximum of the cycle, so it needs no outburst.

## Acknowledgements

Based on observations obtained with the Samuel Oschin Telescope 48-inch at the Palomar Observatory as part of the Zwicky Transient Facility project, supported by the U.S. National Science Foundation and the ZTF partnership (Bellm et al. 2019; Masci et al. 2019); light curves from the NASA/IPAC Infrared Science Archive. This work has made use of data from the European Space Agency (ESA) mission Gaia, processed by the Gaia Data Processing and Analysis Consortium (DPAC). It includes data collected by the TESS mission (NASA's Science Mission Directorate) and by the Pan-STARRS1 Surveys (Chambers et al. 2016), obtained from the Mikulski Archive for Space Telescopes at the Space Telescope Science Institute; cutouts made with TESScut (Brasseur et al. 2019). It uses data products from the Wide-field Infrared Survey Explorer and NEOWISE, joint projects of UCLA and the Jet Propulsion Laboratory/California Institute of Technology, funded by NASA, in the CatWISE2020 catalogue (Marocco et al. 2021). This research has made use of the SIMBAD database and the VizieR catalogue access tool, CDS, Strasbourg, France, of the International Variable Star Index (VSX) operated at AAVSO, and of the Montreal White Dwarf Database (Dufour et al. 2017).
