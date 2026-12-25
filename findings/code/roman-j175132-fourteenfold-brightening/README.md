# J175132.11-280420.2: data, method and limits

RA 267.88377, Dec -28.07228 (ICRS, frame of the Roman images), Galactic l 1.410, b -0.668.

## Data

- Roman WFI, commissioning programme 1054 ("CAR-910 Early GBTDS observations"), level 3 images of sky cell 267m27x34y42, pixels of 0.055 arcseconds. All marked public in MAST (checked on 23 December 2026).
- 7/8 October 2026: F062, F184 and F213, two exposures of 60 s each, detectors WFI13 and WFI15.
- 12 October: F106, F129 and F158, three exposures of 60 s each, detectors WFI13, WFI14 and WFI11.
- 19/20 October: F213 (22:35 UT), F062 (23:36) and F184 (00:33), one exposure of 60 s each, detector WFI10.
- MAST has no other Roman image of this place (none of 16 or 30 September 2026) and no Webb image within 3 arcminutes. The Euclid exposures of March 2025 miss the star by about 2.7 arcminutes.

## Method

1. **Change.** Light in circles of 0.08, 0.11 and 0.14 arcseconds, in the difference between the two dates, and by fitting the early image with the late one plus a free sky level. The zero point comes from steady neighbours in the same images. Nine results (`change_by_method.csv`): -2.78 to -2.95 mag at 2.1 µm (middle -2.92) and -2.70 to -2.87 at 1.8 µm (middle -2.80). The entry uses -2.89 and -2.80.
2. **Error.** An artificial star as faint as this one on 7/8 October was added at 88 places in the early images, the same places in both filters. The recovered light scatters by 0.10 mag (2.1 µm) and 0.07 mag (1.8 µm), because unseen faint stars raise or lower the sky level (`test_stars.csv`). The entry uses 0.1 mag for both. That holds for this star, whose nearest visible neighbour is 0.51 arcseconds away; at random places of the image, many of them more crowded, artificial stars scatter by about 0.16 mag, mostly because unseen light makes a change look too small. Both filters are shifted together, so the colour is known better: 0.04 mag from the test stars, 0.055 mag from the colour changes of 21 neighbours. The entry uses 0.06.
3. **Full brightness.** The Roman catalogue gives 16.49 AB (F213) and 16.61 AB (F184) on 19/20 October. The circles catch only part of the light: in a circle of 0.165 arcseconds the star has 17.27 AB in F213, and the light grows to 16.6 at 0.44 arcseconds. Less 2.9 mag, the brightness on 8 October was 19.4 AB, or about 17.4 on the VISTA Ks scale.
4. **12 October.** Steady stars show how F158, F129 and F106 depend on F184 minus F213. With the star's colour of 7/8 October they give -0.61, -0.61 and -0.58 mag, with a scatter of 0.05, 0.13 and 0.27 mag among 32 stars. The error of the faint level and of the star's own colour come on top, so the entry quotes 0.15 mag. On that day F129 minus F158 and F106 minus F158 match steady stars within 0.03 mag (scatter 0.08 and 0.22).
5. **Position.** Centre of light in seven images against the neighbours: within 0.013 arcseconds (`positions.csv`). The nearest other star seen by Roman is 0.51 arcseconds away; a Gaia star lies 0.75 and a bright VISTA star 1.03 arcseconds away. In all seven images the star is as round and as sharp as its neighbours (`shape.csv`: ratio of long to short axis 1.02 to 1.08, neighbours 1.04 to 1.09 in the middle). Roman had the same orientation on all dates (within 0.2 degrees), so spikes of bright stars point the same way; the nearest star with strong spikes is about 9 arcseconds away and they end well before this star.
6. **Afterglow, fault, asteroid.** On 19/20 October one detector took all three images with the same pointing. The same pixels showed only sky in the six exposures (12 minutes) before each of the two infrared images, at most 2% of the star's peak (`same_pixels_before.csv`), so this is no afterglow. Equal brightness two hours apart would not prove that by itself, because both filters followed the same order of pointings. The star sits on the faint star of 8 October, and three detectors show it brighter on 12 October. An asteroid would have moved in two hours. Two detector pixels near the star are flagged in the images of 19/20 October, a hot one 0.36 arcseconds and an unusable one 0.39 arcseconds from its centre; both lie outside every circle used. The star is not saturated.
7. **F062 (0.62 µm).** Not seen on 7 October (fainter than about 26.6 AB, 3 sigma), about 6 sigma on 19 October (about 25.5 AB). A star 14 times fainter would have been at 28.4 on 7 October, far below the limit. On 19 October the star was 1.5 mag fainter at 0.62 µm than neighbours of its infrared colour, with a scatter of 1.0 mag among 21 of them; other choices of stars give 0.8 to 1.3. So there is no sign of extra blue light, but the test is weak and is not used in the entry.

## Dust, heat and distance

- Clearing dust: 2.9 mag at 2.13 µm would mean 3.7 to 4.1 mag at 1.84 µm, for extinction that falls with wavelength to the power 1.6 to 2.2. Measured 2.8 ± 0.1. Excluded, except for very large grains that dim all colours alike.
- Heat: black bodies of 10,000 to 30,000 K added to a star of 5,500 K, behind the same dust, make F184 minus F213 bluer by 0.06 to 0.10 mag. Measured: 0.10 ± 0.06 mag redder. For a cooler normal star the difference would be larger, for a hotter one smaller. Outburst light of 3,000 to 5,000 K would make the star 0.01 to 0.13 mag redder and fits as well as unchanged colour. Such cool light is known from some outbursts of young stars and from merging stars (V1309 Sco: Tylenda et al. 2011, A&A 528, A114).
- Dust in front: F062 minus F213 is about 8 mag on 19 October, which needs roughly 10 mag of visual extinction, or about 0.6 mag at 2.1 µm. The star therefore lies behind most of the dust on this line of sight, probably in or near the bulge.
- At 8 kiloparsecs its absolute Ks magnitude is about +2.3 normally and -0.6 on 19 October. The Sun has +3.3, so the star would normally be about 2.5 times as bright as the Sun at 2 µm (2.2 to 3.4 times for 0.4 to 0.9 mag of dust; 1.2 to 5 times if the distance is 6 to 10 kiloparsecs).

## A simple lens

- One lens, one star, constant relative speed, four brightness changes, error of the early level common to all. Within two sigma: peak between 19.1 and 20.4 October, time scale at least about 10 days, closest approach at most 0.06 Einstein radii, true magnification on 19 October at least 16. Best chi-square 0.3; three dates can hardly fail this test.
- A peak close to one of the dates is what any lens must show that changes this much in 12 days. It is no argument for or against.
- The two bright images were taken two hours apart, 2.1 µm first. In the lens curves that fit, the star changes in between by anything from about 0.04 mag brighter to 0.15 mag fainter. The whole difference between the two filters (0.10 ± 0.06 mag) can therefore come from the time gap. The two images of 7/8 October, 2.5 hours apart, matter less: 0.01 mag.
- Expected number: a rate of 13.4e-6 per star and year x exp(0.49 (3 - |b|)) (Mróz et al. 2019, ApJS 244, 29, measured farther from the Galactic plane and extrapolated here) gives about 4e-5. With 1e-5 to 5e-5, 60 to 100 million stars that would be bright enough when magnified, and time scales of 10 to 30 days, between about 0.2 and 3.5 changes of 2.8 mag or more are expected between these dates; a separate simulation gives 0.3 to 4. With three in ten found, about 0.1 to 1 of them would be in our list. This is a rough estimate.

## Other explanations

- Flares of small stars last minutes to hours. The star was bright on 19 and 20 October and probably already on 12 October.
- Long-period pulsating stars change by up to about 2 mag at 2 µm, over hundreds of days.
- Dwarf novae reach an absolute magnitude of about +3 to +5 at maximum (Patterson 2011, MNRAS 411, 2695). Behind this dust, at 5 to 8 kiloparsecs, that is at least 11 times fainter than this star on 19 October. Most rise within about a day.
- X-ray binaries, outbursts of young stars, merging stars and slow novae before their peak can brighten over a week or more. Some of them show little colour change at 2 µm. Nothing here excludes them.
- Symbiotic stars contain a red giant, which would be far brighter in the bulge than this star normally is.

## Limits

- One telescope, three dates, one exposure per filter on the bright date.
- The level of 7/8 October need not be the normal one. If the star was already brighter then, the true rise was larger.
- The star stood out in a search of about 17 million stars with F213 between 15.0 and 19.5 AB on the brighter date; artificial changes of 2 to 3.5 mag were recovered in 28 to 31% of cases. In the part of the search that found this star (listed in Roman's catalogue on one date, missing on the other), 41 positions changed by at least 1 mag in both filters. All were examined in the images: 14 are clean stars, this one included, one is a known star used as a control, and 26 are image faults (15 in the halos of saturated stars, 7 diffraction spikes, 3 hot pixels, 1 blank detector block). J175132.11 was tested against such faults (steps 5 and 6). Among the clean stars it changed most at 2.1 µm; at 1.8 µm J174912.84-284902.3 may have changed more (2.99 ± 0.36 mag against 2.80). Comparing stars listed on both dates gave 15 more changes of at least 1 mag in the catalogue values, the largest 2.6 mag.
- The images were taken during commissioning; set-up and calibration can differ from the later survey. Measuring against stars in the same images removes common changes.

## Files

- `brightness.csv`: the star on each date; the figure is drawn from it and from the images.
- `neighbours.csv`: AB magnitudes inside circles of 0.11 arcseconds for the star (first row) and its neighbours; F062 as flux, because many stars are not seen there.
- `change_by_method.csv`, `test_stars.csv`, `positions.csv`, `exposures.csv`: steps 1, 2 and 5 and the single exposures.
- `shape.csv`, `same_pixels_before.csv`: steps 5 and 6. Brightness there is surface brightness in MJy per steradian, as in the level 2 images.
- `searches.json`: catalogue, alert and literature searches.
- `verify.py`: recomputes the quoted numbers.

## Acknowledgements

This work is based on observations made with the NASA Nancy Grace Roman Space Telescope. Roman is supported by NASA's Science Mission Directorate. The data were obtained from the Mikulski Archive for Space Telescopes at the Space Telescope Science Institute, which is operated by the Association of Universities for Research in Astronomy, Inc., under NASA contract NAS5-26555 for Roman. These observations are associated with the commissioning programme CAR-910 Early GBTDS observations, PID 1054.

This research has made use of the VizieR catalogue access tool, CDS, Strasbourg, through its mirror at IDIA.
