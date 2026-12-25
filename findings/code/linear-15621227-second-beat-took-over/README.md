# LINEAR 15621227: files

`python3 verify.py` recomputes the quoted numbers in a few seconds (standard library only), compares them with the tables and with the text of the entry, and stops with an error if one differs. "Swing" means the full height of the main wave of a beat. "Old" is the beat of 0.2828 days that led until 2021, "new" the one of 0.2881 days that has led since 2022, "small" the third one of 0.2871 days. "New" means new in the lead: the beat itself is already in the LINEAR data of 2003 to 2008.

- `ztf.csv`: 1,680 measurements in green (zg), red (zr) and near infrared (zi), March 2018 to September 2025, from the SNAD copy of the ZTF light curves.
- `atlas.csv`: 3,542 images from Haleakala, Mauna Loa, Chile and South Africa, cyan (c) and orange (o), 2015 to 2026. A star profile taken from bright stars of the same image is fitted to the star; steady neighbours give the zero point. Magnitudes relative to the median per site and filter.
- `atlas_steady_stars.csv`: two steady stars of G 15.7 (target: 15.2), 2 and 4 arcminutes away, measured on the same images and not used for the zero point.
- `gaia_dr4.csv`: epoch photometry of Gaia DR4 in G, BP and RP, 2014 to 2020 (magnitudes without zero point). `panstarrs.csv`: 64 single images of Pan-STARRS DR2 in five colours, 2010 to 2014. `linear.csv`: 100 unfiltered LINEAR images, 2003 to 2008.
- `seasons.csv`, `steady_stars.csv`, `earlier.csv`, `tests.csv`, `further_waves.csv`, `mirror.csv`, `factors.csv`: made by `measure.py` (numpy, about a minute in all).
- `make_figure.py`: draws the figure (numpy, matplotlib, pillow). `searches.json`: catalogues and papers searched.

All times are modified Julian dates corrected to the Sun, for Gaia to the centre of the solar system.

## How the beats are measured

One fit per survey and season (November to October): the old and the new beat with one overtone each, the small beat, one zero point per filter and field or site. Every period is open by 0.00016 days. Points more than 4.5 sigma off are left out; with those of large error and four images of 2015 that is 23 of 5,222.

Errors come from artificial stars: the fitted beats plus the leftovers, with the sign of the leftovers drawn night by night, 200 per season. `chance95_of_weaker` is what a star without the weaker beat shows in 95 per cent of such trials.

**One factor per filter.** The wave of one beat is higher in green than in red light. From the star itself (`factors.csv`): red ZTF light shows 0.70 +/- 0.02 of the green swing, ZTF's near infrared 0.53 +/- 0.04, orange ATLAS light 0.76 +/- 0.03 of the cyan one, with no trend over the years. Cyan ATLAS light shows 0.84 of the green ZTF swing, all beats and all common seasons taken together. This last number ties ATLAS to ZTF, so the agreement of the two in overall size is partly by construction. It is one number for both beats and all years: the rise, the fall, the crossing and the ratio of the beats in ATLAS do not depend on it. Gaia's G swings are multiplied by 1.28; the Pan-STARRS factors are those of the template swings listed for this star in J/AJ/153/204.

## The takeover

- **Each survey alone, blind.** Among periods from 0.25 to 0.33 days a single wave fits best at 0.2828 days in every season until 2021 (four of ZTF, six of ATLAS) and at 0.2881 days in every season since 2023 (three and four). In 2022 ZTF prefers the new, ATLAS the old one: they are equally strong. In a wider search (0.2 to 1 day) the daily echo of the old beat, 0.2203 days, fits ZTF's 79 points of 2018 slightly better than the beat itself, and comes within a hair of it in 2020; all other seasons give the beat itself.
- **Timing.** At common periods ZTF and ATLAS see the peaks of the old beat within 1 to 3 minutes of each other in 2018 to 2022 and within 7 and 9 minutes in 2023 and 2024, those of the new beat within 0.4 to 3.3 minutes in 2021 to 2025. The two surveys share neither telescope nor site nor software.
- **Nearly steady periods.** The new beat has 0.28805 days in LINEAR (2003 to 2008), 0.28806 in Pan-STARRS and 0.28806 to 0.28810 in every season of ZTF and ATLAS (0.28810 in both in 2019, when it was weak). The old one stays between 0.28277 and 0.28278 days from LINEAR to 2023. What changes is the strength.
- **Pace.** The old beat lost about 0.02 mag a year until 2022 and 0.05 mag a year after that. The new beat grew by less than 0.05 mag a year until 2021, by 0.05 to 0.10 mag a year from 2022 to 2025, and by 0.03 mag in 2026 (ATLAS alone).

## Could it be something else?

- **Sampling.** The frequencies differ by 0.065 per day (15.4 days): no day, month or year pattern. `tests.csv`: stars with steady beats of 0.23, 0.05 and 0.13 mag never show the new beat in the lead (3,800 trials) and never above 0.08 mag; a star with only one of the two beats never shows more than 0.035 mag of the other (7,600 trials).
- **Mirror waves in the fit.** A strong beat with side beats on both sides could shift strength between neighbouring waves. With waves at the mirror places of both beats (2 old - new, 2 new - old) added to every season, no swing of ZTF or ATLAS changes by more than 0.005 mag and the order of the two beats stays the same; 2022 stays a tie in ATLAS (0.190 against 0.195 mag) and nearly one in ZTF (0.178 against 0.193) (`mirror.csv`). Five further waves (those two, and three side places of the small beat) change the order nowhere either. In LINEAR the lead of the old beat in 2006 to 2008 shrinks from 0.27 against 0.16 to 0.26 against 0.20 mag.
- **The instrument.** The two steady stars show at most 0.027 mag at either period in 2016 (95 images) and at most 0.014 mag since 2017.
- **A neighbour.** The nearest source in Gaia DR3 (to G 20.5) is 11.2 arcseconds away and has G 20.3, five magnitudes fainter; even if it went on and off completely it would change the light by one per cent. The next ones are 34 arcseconds away or more. Gaia sees a single, point-like source (RUWE 1.01 in DR4).
- **Two pulsating stars in one point of light.** Both beats would then simply add up. In linear light such a sum has no wave at the sum of the two frequencies. `further_waves.csv` is therefore measured in linear light: 0.029 mag (ZTF) and 0.024 mag (ATLAS) in 2021 and 2022, 0.035 and 0.030 mag since 2023, more than at any of 300 other places in each case (at most 0.017). Before 2021, when the new beat was weak, only ATLAS shows it (0.013 mag).

## Side beats or two modes?

- **A beat that waxes and wanes (Blazhko effect)** has side beats, ideally one on each side at equal distances. The new beat lies 0.065 per day below the old one. At the mirror place above the old one we find 0.004 mag (ZTF) and 0.005 mag (ATLAS) before 2021, no more than elsewhere, while the new beat had 0.04 to 0.08 mag. A mirror image of the fading old beat, below the new one, appears in 2025: 0.018 mag in ATLAS (none of 300 other places is as strong) and 0.014 mag in ZTF (21 of 300 are). In 2023 and 2024 neither survey shows it, in 2026 ATLAS has 0.009 mag (noise). This is a hint for the reading as side beats.
- One-sided side beats exist: in the OGLE study of 607 such stars of type RRc some have side beats on one side only (arXiv:1812.05409). In three stars with two beats in the cluster M3 a side beat of the fundamental mode became stronger than the main one while the overtone was active (arXiv:1504.06215, stars V13, V44 and V79). So this reading stays possible.
- **Two modes.** Two radial modes cannot lie so close together (ratio 0.982). One of the two would have to be non-radial. Close second frequencies in RRc stars have been read this way since arXiv:astro-ph/0005361.
- **The cycle of 82 days.** The small beat (0.11 to 0.15 mag until 2023, 0.08 mag in 2026) lies 0.0122 per day above the new one. Since 2021 there is a weak wave at the same distance above the old one (ZTF 0.018, then 0.036 mag; ATLAS 0.020, then 0.029 mag), and since 2023 one at the same distance below the new one (0.016 and 0.031 mag). Both strong beats seem to wax and wane with this period; the takeover is a separate, much slower change.

## Earlier years

Fit with periods open by 0.00005 days, for LINEAR by 0.00003 (`earlier.csv`). Pan-STARRS and Gaia show the old beat well ahead. In LINEAR the new beat is ahead in 2003 to 2005 (0.20 +/- 0.01 against 0.15 +/- 0.02 mag, 18 nights) and the old one in 2006 to 2008 (0.27 +/- 0.02 against 0.16 +/- 0.02 mag, 14 nights). Over all six years they are equal, and the best single period is 0.28805 days, the one in the LINEAR catalogue. An artificial star with only one of the beats never shows more than 0.07 mag of the other on LINEAR's dates, so both were there. So few nights cannot prove an earlier change of the lead, and the entry claims only the one of 2022. LINEAR swings are in unfiltered light and not scaled.

## Limits

- 2016, 2017 and 2026 rest on ATLAS alone, 2016 on 95 images in 25 nights.
- TESS observed the star in sector 51 (April and May 2022, close to the time of equal strength). Those images are not used. With at most four weeks they could just separate the old from the new beat, but not the new from the small one.
- Ground-based noise hides waves below about 0.01 mag.
