# ASASSN-V J203353.02-045457.4: files

`python3 verify.py` recomputes the quoted numbers in a few seconds (standard library only), compares them with the tables and with the text of the entry, and stops with an error if one differs. "Swing" means the full height of the wave of a beat. "Old" is the beat of 0.3330 days, "new" the one of 0.3194 days, "third" the weaker one of 0.3272 days.

- `ztf.csv`: 1,344 measurements in green (zg), red (zr) and near infrared (zi), 2018 to 2025, from the SNAD copy of the ZTF light curves.
- `atlas.csv`: 4,063 images from Hawaii (two sites), Chile and South Africa, cyan (c) and orange (o), 2015 to 2026. A star profile is fitted to the star and to its neighbours; steady stars in the same image give the zero point. Magnitudes relative to the median per site and filter.
- `asassn.csv`: 242 V-band points, October 2013 to November 2018, from the ASAS-SN Variable Stars Database.
- `gaia_dr4.csv`: 79 visits in G, 2014 to 2019. `panstarrs.csv`: 63 single images in five colours, 2009 to 2014 (Data Release 2).
- `harvard.csv`: 522 Harvard plates, 1892 to 1989 (DASCH Data Release 7), blue light, relative to the median. Plates with a time known to worse than 0.05 days, a limit less than 0.2 mag below the star, or a DASCH quality warning are left out.
- `harvard_neighbours.csv`: the five nearest catalogue stars beyond one arcminute with a similar brightness (within 0.5 mag) and more than 400 plates, chosen by the same rules.
- `tess.csv`: sectors 54 (July 2022) and 81 (August 2024), our photometry of full-frame cutouts, half-hour averages, electrons per second, slow drifts taken out in the same fit as the beats. A star of G 14.9 stands 19 arcseconds away, less than one TESS pixel, so only ratios between beats are used, not magnitudes.
- `swings.csv`, `strongest.csv`, `planted.csv`, `phases.csv`, `side_waves.csv`, `tess_waves.csv`, `neighbours.csv`: made by `measure.py` (numpy, several minutes).
- `make_figure.py`: draws the figure (numpy, matplotlib, pillow). `searches.json`: catalogues and papers searched.

Times are modified Julian dates. Light travel in the solar system shifts them by at most eight minutes, two hundredths of a beat.

## How the beats are measured

One fit per telescope and season: three beats, one zero point per filter and site. The periods are open within 0.3328 to 0.3331, 0.3193 to 0.3195 and 0.3270 to 0.3274 days. Points more than 4.5 times the typical scatter away are left out.

- **Scale.** Swings are turned into green light (ZTF g). The factors 1.41 for ZTF red, 1.82 for ZTF near infrared, 1.14 for ATLAS cyan and 1.50 for ATLAS orange come from all beats above 0.08 mag in shared seasons. Gaia G is multiplied by 1.25, Pan-STARRS r, i, z, y by 1.41, 1.82, 1.97 and 2.03 (taken over from similar filters). ASAS-SN cannot separate the neighbour 19 arcseconds away, which makes its swings too small; the factor 1.36 matches it to ATLAS in 2016 to 2018. So its absolute swings are not independent of ATLAS, but the ratio of its beats, which carries the handover, is. Harvard plates stay in blue light.
- **Errors.** Artificial stars with the measured swings, random phases and the real leftovers (whole nights drawn at random) are measured in the same way, 300 per season. No error is set below 0.015 mag. ZTF and ATLAS, fitted separately, differ by 0.013 mag (old beat) and 0.008 mag (new beat) in their eight shared seasons.
- **Chance level.** The swing that an absent beat still shows in 5 per cent of such stars.

## The two handovers

- **First.** The change is clear in ATLAS and in ASAS-SN; the early lead of the old beat in ATLAS alone is small (0.04 +/- 0.02 mag in 2016). ASAS-SN: old against new 0.28 / 0.18 mag in 2014, 0.25 / 0.20 in 2015, 0.24 / 0.23 in 2016, 0.18 / 0.23 in 2017, 0.12 / 0.31 in 2018. ATLAS: 0.26 / 0.22 in 2016, 0.17 / 0.25 in 2017. Gaia: 0.26 / 0.18 until early 2016, 0.21 / 0.24 from then to 2018; the change is clear, the lead of the new beat in Gaia alone is not (0.03 +/- 0.02 mag).
- **Return.** ZTF: 0.19 / 0.23 mag in 2024, 0.32 / 0.16 in 2025. ATLAS: 0.17 / 0.23 and 0.34 / 0.18, then 0.45 / 0.08 in 2026. ZTF data end in autumn 2025.
- **Blind.** One wave, no period assumed, 0.28 to 0.38 days (`strongest.csv`). ATLAS gives 0.3330 days in 2016, 0.3194 days in 2017 to 2024 and 0.3329 days in 2025 and 2026; ASAS-SN 0.3330 days until early 2016 and 0.3194 days from 2017. In two short data sets one wave alone does not describe three beats: ATLAS in 2015 (48 images in 15 nights, 0.3196 days) and Gaia until early 2016 (33 visits, 0.3309 days).
- **TESS.** Three free waves give 0.31936, 0.32712 and 0.33283 days in July 2022, and 0.31944, 0.33286 and 0.32795 days in August 2024. Old over new is 0.197 +/- 0.005 and 0.836 +/- 0.047. ZTF and ATLAS within 15 days of the TESS sectors give 0.22 +/- 0.03 and 0.78 +/- 0.05.

## The old beat before 2009

- **Harvard plates, 1935 to 1942.** 195 plates in 143 nights: strongest period 0.33299 days, 43 per cent of the light changes. When the brightness values are dealt out anew among the dates, no period reaches more than 18 per cent (100 trials). Swing 0.50 +/- 0.06 mag in blue light. The new beat stays below the chance level of 0.18 mag. The next best period, 0.33329 days, is an echo one year away.
- **1942 to 1956.** 0.33299 days again, 0.46 +/- 0.07 mag. Earlier and later plates are too few for a statement.
- **Neighbours on the plates.** Around 0.3330 days one wave explains 2, 2, 4, 12 and 18 per cent of the light changes of the five neighbours. The star with 18 per cent scatters by 0.34 mag, and its strongest period is one day, the rhythm of the observations.
- **Pan-STARRS, 2009 to 2014.** Strongest period 0.33300 days. The 63 images fall in 32 nights.

## Could it be something else?

- **Sampling.** 0.3330 days is close to a third of a day, so a telescope at one place sees almost the same part of the beat for weeks. In 2025 each of the four ATLAS sites alone shows the old beat ahead (orange light, scaled: 0.35, 0.39, 0.28 and 0.32 mag against 0.17 to 0.19 mag). Two steady stars on the ATLAS images never show more than 0.03 mag at either period (`neighbours.csv`). Steady artificial stars with the mean swings of both seasons never change their lead as much as the star did: 0 of 500 for each of six pairs of seasons (`planted.csv`).
- **Two stars in one pixel.** TESS measures light in linear units, where two separate stars give no wave at the sum of their frequencies. It shows new plus third in July 2022 (3.06 electrons per second, at 45 other places at most 0.83) and old plus new in August 2024 (3.20 against 1.21). Gaia, which separates stars closer than one arcsecond, sees both beats in this star. On ATLAS images the G 14.9 neighbour is fitted together with the star; ignoring it would change the brightness by 0.4 per cent.
- **A star that waxes and wanes regularly (Blazhko effect).** Its side beats stand at equal distances from the main one. Old, third and new lie at 3.0035, 3.0564 and 3.1310 per day: distances 0.053 and 0.075. At the six places where a missing partner would stand, ZTF and ATLAS of 2019 to 2023 show at most 0.003 mag; the strongest leftover wave between 1.2 and 8 per day has 0.0096 mag, at 2.994 per day (`side_waves.csv`). Side beats on one side only do occur (arXiv:1812.05409), so two cycles of 19 and 13 days, or one of 8 days, cannot be ruled out. The claim does not depend on it: with waves added at all six places, the order of the two main beats stays the same in every season of ZTF, ATLAS, ASAS-SN and Gaia but one: in ASAS-SN in 2016 (39 images, during the handover) the two are equal within the errors with or without these waves. The same places show at most 0.01 mag in 2016 to 2018 and in 2024 to 2026.
- **A weak fourth wave.** ZTF and ATLAS, each by itself, show a wave of 0.3340 days (2.994 per day): 0.014 to 0.020 mag in 2022 to 2024 and 0.032 and 0.034 mag in 2025. It stands 0.010 per day from the old beat, at none of the matching distances, and adding it moves the two main beats by at most 0.005 mag. We have no explanation for it.
- **Two radial modes.** Fundamental mode and first overtone have a ratio near 0.74, first and second overtone near 0.80. New over old is 0.959, third over old 0.983. At most one of the three beats can be radial.
- **The same old beat?** Against one steady period the old beat can be followed from 2015 to 2026 in steps of half a season, also in the years when it had only 0.05 mag. Its phase wanders by 0.38 beats in all (`phases.csv`).

## The period in Gaia DR4

The RR Lyrae table of Gaia DR4 gives 0.33420 days. In Gaia's 79 visits a single wave fits 0.3194, 0.3342 and 0.3330 days almost equally well (53, 51 and 50 per cent), and no other telescope shows 0.3342 days. It is probably an echo of Gaia's observing dates: a noise-free artificial star with only the three beats, seen on these dates, gives 0.3342 days about as strongly.

## Similar stars

| Star | Beats (days) | Ratio | Source |
|---|---|---|---|
| This star | 0.3329, 0.3272, 0.3194 | 0.983, 0.959 | |
| V36 in M13 | 0.33497, 0.31584, 0.30441 | 0.943, 0.909 | arXiv:astro-ph/0211042 |
| V31 in M13 | 0.32904, 0.31936 | 0.971 | arXiv:1903.01572 |
| V37 in NGC 6362 | 0.25504, 0.25098 | 0.984 | arXiv:1702.02172 |

None of these papers reports that the lead passed from one beat to another.

## Not covered

Nothing between 1989 and 2009. SuperWASP has no light curve of the star. The Catalina service for single stars and SIMBAD did not answer on 23 December 2026.
