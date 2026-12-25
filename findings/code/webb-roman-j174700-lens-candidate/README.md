# J174700.31-283400.8: data, method and limits

RA 266.75128, Dec -28.56690 (ICRS, frame of the Roman images), Galactic l 0.473, b -0.067, 32 arcminutes from Sgr A*.

## Data

- Webb NIRCam, programme 10678 (JWST Galactic Center Treasury Survey), filters F212N and F480M, 1,031 s per filter and visit: observation 116 on 13 September 2026, 04:20 UT, and observation 109 on 13 September, 23:53 UT. Level 3 images and catalogues.
- Roman WFI, commissioning programme 1054 ("CAR-910 Early GBTDS observations"), sky cell 267m27x47y35: F184 on 7 October 2026 (23:29 to 23:32 UT), F213 on 8 October (01:58 to 02:01) and F158 on 12 October (07:20 to 07:23). Three exposures of 60 s per filter, combined into two level 3 images each. The level 3 images of 19/20 October have no data at this place.
- All these images are marked public in MAST (checked on 23 December 2026). MAST has no later public infrared image of this place.
- VLT HAWK-I, GALACTICNUCLEUS survey (Nogueras-Lara et al. 2021, A&A 653, A133), ESO programme 195.B-0283. The ESO archive dates the Ks images that cover this place to 3 June, 24 June and 11 August 2017. The cutout used here comes from the CDS image service (hips2fits), which does not say which of the three it shows.
- VISTA: VIRAC2 source table (Smith et al. 2025, MNRAS 536, 3707). The field was imaged 218 times in Ks between August 2010 and September 2018.

## Method

1. Webb and Roman catalogues were tied together with the bright stars in a box of 140 arcseconds around the star. `stars.csv` lists every star with F212N between 14.3 and 18.6 that both Roman F213 images contain. The Webb values are the catalogue's half-light circle magnitudes (Vega), the Roman values the star-image magnitudes (AB). Only differences are used.
2. Rise: Roman minus Webb for the star, compared with the median of steady stars. Result 2.10 mag (later Webb visit) and 2.14 mag (earlier one).
3. Check without a star-image model: light in circles of 0.09, 0.13 and 0.18 arcseconds around the star and 8 or 9 undisturbed neighbours within 5 arcseconds, in two Webb and two Roman images. Twelve combinations give 2.12 to 2.17 mag (`circle_photometry.csv`). The entry uses 2.13 mag, a factor of 7.1, and rounds it to 2.1 ± 0.1 mag.
4. Narrow against wide filter: F212N is about ten times narrower than F213. For 55 steady stars as red as this one the ratio of the two filters differs from the average by 0.04 mag. This would raise the change slightly and was not applied.
5. Neighbours: the nearest star in the Webb catalogue is 0.88 arcseconds away. Fainter light within 0.5 arcseconds amounts to about a quarter of the star's September light, or 4% of its light on 8 October.
6. Colour: Webb and Roman used different filter pairs, so steady stars link the two. The star's F184 minus F213 on 7/8 October (1.51) is compared with what steady stars of the same F212N minus F480M colour (3.14 on 13 September) show. Difference 0.04 mag, scatter 0.08 mag among the 30 stars closest in colour. Other choices of comparison stars (31 to 260) give differences of 0.01 to 0.03 mag.
7. 12 October: F158 minus F213 follows from F184 minus F213 for steady stars (scatter 0.06 mag, 79 stars, 18 of them close in colour). The star is 0.63 mag fainter in F158 than this relation says; the two F158 images give 0.60 and 0.65 mag. Circle magnitudes instead of star-image magnitudes give 0.70 mag.
8. Magnitudes on the Ks scale come from 140 stars shared with the VLT catalogue (scatter 0.09 mag). A scale through VISTA is 0.03 to 0.05 mag brighter.
9. VLT image of 2017: star images were fitted at the places of the Webb stars. At the star's place there is 0.66 of the light of 13 September. The same measurement scatters by 0.18 at 500 empty places, 18 of which show at least as much; 9 of 99 stars of similar brightness come out at or below the star's share. So this is a weak detection. The survey's catalogue has no star here, but it contains only about 83% of the undisturbed stars of this brightness.

## What the lens numbers rest on

1. On 8 October the star was 7.1 times brighter than on 13 September.
2. If the star was already magnified on 13 September, the magnification on 8 October was larger than 7.1.
3. If part of the light belongs to an unrelated star, the magnification was larger too. So 7 is a lower limit, within the error of 0.1 mag; 4 for 12 October follows from the inferred 0.56.
4. A simple lens (one lens, one star, constant relative speed) brightens and fades symmetrically, and its brightness never changes by a larger factor than the distance between lens and star. The star was 7.1 times brighter on 8 October than on 13 September, so the peak was at least 7.1 times closer in time to 8 October: between 5 and 12 October. It was brighter on 8 than on 12 October, so the peak came before the midpoint of these two, 10 October. Extra light from another star makes these limits tighter, not looser.
5. The duration is hardly limited: anything from about nine days upward fits. No lens was fitted to derive the numbers in the entry.

## Other explanations in numbers

- Dust moving away: 2.13 mag at 2.14 µm would change F184 minus F213 by 0.54 to 0.75 mag, for extinction that falls with wavelength to the power 1.6 to 2.2. Very large dust grains would dim all colours alike.
- Heating: black bodies of 7,000 to 30,000 K are 0.08 to 0.16 mag bluer in F184 minus F213 than one of 4,000 K; mixed with the star's September light, 0.08 to 0.14. The colour therefore excludes clearing dust, but says little about a hot outburst.
- Distance: stars of this Webb colour have H minus Ks of 3.3 to 3.7 in the VLT catalogue. That means about 4 mag of extinction at 2.1 µm. At 8 kiloparsecs the star then has an absolute Ks magnitude of about -0.6 on 13 September and -2.7 on 8 October. That fits a red giant somewhat fainter than the red clump. A cooler star with less dust in front of it is possible.
- Dwarf novae reach about +3 to +5 at maximum (Patterson 2011, MNRAS 411, 2695), more than 100 times fainter than this star on 8 October if it is near the Galactic Centre.
- Flares: the star was bright on 7, 8 and 12 October.
- Novae brighten by about 8 mag or more. The peak could have fallen between 13 September and 8 October, so a nova on its decline is not excluded. Its hydrogen lines at 1.88 and 2.17 µm lie in F184 and F213 and could change the colour either way.
- Long-period variables change by up to about 2 mag at 2 µm over hundreds of days.

## Limits

- Three dates in autumn 2026 cannot separate a lens from every kind of outburst.
- The star stood out in a search. About 40,000 separate stars were cleanly matched between Webb (September) and Roman (October) and bright enough in October; about two thirds of artificially brightened stars were recovered. This is the only real star that rose by more than 1.5 mag. The next one rose by 1.2 mag and changed colour. Among so many stars a rare outburst is conceivable; lenses that magnify seven times are rare too.
- A return to the old brightness fits a finished outburst as well as a lens, so later images can rule out a simple lens but not prove one.
- The value of 12 October assumes that the colour did not change after 8 October.
- The Roman images were taken during commissioning; set-up and calibration can differ from the later survey. Measuring against stars in the same images removes common changes.
- The brightness between 2018 and September 2026 is unknown.
- In the Webb catalogue of observation 116 the star has no F480M entry. In simple circles its F480M brightness is equal in both visits within 0.09 mag, with an error of 0.06.

## Files

- `brightness.csv`: the star on each date; the figure is drawn from it.
- `stars.csv`: positions relative to the star and catalogue magnitudes; the first row is the star.
- `circle_photometry.csv`, `position_check.csv`, `close_neighbours.csv`: checks 3 and 5, and the star's place against that of bright neighbours.
- `roman_exposures.csv`: single exposures, detector and distance from the detector's edge.
- `vlt_similar_stars.csv`, `vlt_empty_places.csv`: check 9.
- `searches.json`: catalogue, alert and literature searches.
- `verify.py`: recomputes the quoted numbers.

## Acknowledgements

This work is based in part on observations made with the NASA/ESA/CSA James Webb Space Telescope. The data were obtained from the Mikulski Archive for Space Telescopes at the Space Telescope Science Institute, which is operated by the Association of Universities for Research in Astronomy, Inc., under NASA contract NAS 5-03127 for JWST. These observations are associated with programme 10678 (JWST Galactic Center Treasury Survey; Schödel et al. 2026, arXiv:2611.24110).

This work is based in part on observations made with the NASA Nancy Grace Roman Space Telescope. Roman is supported by NASA's Science Mission Directorate. The data were obtained from the Mikulski Archive for Space Telescopes at the Space Telescope Science Institute, which is operated by the Association of Universities for Research in Astronomy, Inc., under NASA contract NAS5-26555 for Roman. These observations are associated with the commissioning programme CAR-910 Early GBTDS observations, PID 1054.

Based on data obtained from the ESO Science Archive Facility with DOI https://doi.org/10.18727/archive/9 (GALACTICNUCLEUS, programme 195.B-0283), distributed under CC BY 4.0, and on VISTA data products of the VVV and VVVX surveys. This research has made use of the VizieR catalogue access tool and the hips2fits service, CDS, Strasbourg.
