# CSS J012514.3+250723: files

`python3 verify.py` recomputes the quoted numbers in under a minute (standard library only), compares them with the tables and with the text of the entry, and stops with an error if one differs. "Swing" means the full height of the main wave of a beat. "Old" is the fast beat of 0.3343 days, "new" the one of 0.3400 days.

- `ztf.csv`: 1,234 measurements in green (zg) and red (zr), June 2018 to October 2025, from the SNAD copy of the ZTF light curves.
- `atlas.csv`: 3,798 images from Hawaii, Chile and South Africa, cyan (c) and orange (o), 2015 to 2026. A star profile taken from bright stars of the same image is fitted to the star; steady neighbours give the zero point. Magnitudes relative to the median per site and filter.
- `atlas_neighbours.csv`: 16 steady stars measured the same way. None shows more than 0.025 mag at either period.
- `tess.csv`: sectors 17, 57 and 84 (October 2019, 2022 and 2024), our photometry of full-frame cutouts in a circle of 1.6 pixels, half-hour averages, electrons per second, slow drifts and background taken out. Swings are not turned into magnitudes, because the faint star shares its pixels with unknown background light; only comparisons between beats are used.
- `gaia_dr4.csv`: 76 visits from the epoch photometry of Gaia DR4 (G). `catalina.csv`: 344 unfiltered measurements, 2005 to 2013.
- `spectrum.csv`: blue part of the SDSS spectrum (eBOSS plate 7684, fibre 746; five exposures on 18 and 21 September 2015), wavelengths in air, shifted to rest by 63 km/s. `spectrum_controls.csv`: the same measurement for 15 RR Lyrae stars of VSX with SDSS spectra.
- `swings.csv`, `sums.csv`, `limits.csv`, `alias.csv`, `tess_waves.csv`: made by `measure.py` (numpy).
- `one_or_two.py`: two beats or one that drifts, forecast for TESS, sum waves in TESS, both fast beats in late 2016 (numpy, a few seconds).
- `make_figure.py`: draws the figure (numpy, matplotlib, pillow). `searches.json`: catalogues and papers searched.

All times are modified Julian dates corrected to the Sun, for TESS to the centre of the chip.

## How the beats are measured

One fit per telescope and season: slow beat with one overtone, two fast beats, one zero point per filter and site. Every period is open: 0.4555 to 0.4605, 0.3333 to 0.3354 and 0.3390 to 0.3413 days. Red swings of ZTF are multiplied by 1.48 and orange ones of ATLAS by 1.42 to match green light. These factors come from the calm years after spring 2021, where slow and new beat agree on them (ZTF 1.53 +/- 0.17 and 1.50 +/- 0.13, ATLAS 1.48 +/- 0.07 and 1.45 +/- 0.07). Cyan light of ATLAS is counted as green. The strong fast beat comes out 1.12 +/- 0.03 times higher in ZTF than in ATLAS in the same seasons, so the ATLAS swings are about a tenth low; no comparison between the two fast beats changes. Errors are the larger of the formal error and the spread of resampled nights. The chance level is what a star without the weaker fast beat shows when the leftovers change sign night by night.

## The exchange

- **Blind.** With one wave and no period assumed, ZTF alone finds 0.3343 days in 2018/19 and 0.3399 days in 2021/22, ATLAS alone 0.3343 and 0.3400 days. In TESS sector 17 the three strongest waves of a free search are the two fast beats and the slow one; in sectors 57 and 84 the two strongest are the new and the slow beat.
- **TESS, October 2019.** The two fast beats lie only 1.1 times the resolution apart (22 usable days), so ZTF and ATLAS carry the periods. Two waves explain at most 42 per cent of the light changes, three 62 per cent. A planted star with one fast beat never shows more than 0.66 electrons per second of the other in 300 trials; the star shows 3.0 and 3.2.
- **The new beat settled as it grew.** Its period fell from 0.3408 days in winter 2018/19 to 0.3398 days in 2022 to 2025, in ZTF and ATLAS alike (`swings.csv`). The old one stayed at 0.3343 days as long as it was strong.
- **Slow beat.** 0.10 to 0.31 mag in 2018 to 2021, 0.3 to 0.4 mag again since 2023.

## Could it be something else?

- **Sampling.** The two frequencies differ by 0.050 per day (20 days): no day, year or moon pattern. No combination of the slow beat, the other fast beat, days and a year (up to four beats and three days) comes within 0.004 per day of either. 1,200 planted stars with one fast beat never prefer the other.
- **Sum or difference of the other beats.** Neither fast beat is a sum, a difference or a multiple of the slow and the other fast beat, nor a daily echo of one (same test).
- **A split beat.** A beat that waxes and wanes regularly has side waves at equal distances. At the slow, the old and the new beat we looked 0.050 per day away on the free sides, in four spans of ZTF and of ATLAS. One of 26 places stands out (ATLAS 2018/19, 5 of 200 other places are stronger); ZTF does not see it in the same months.
- **One beat that drifts.** Two waves close together look like one wave whose strength and phase change within 20 days. ZTF and ATLAS of August 2019 to March 2020 decide it (`one_or_two.py`, 364 points): two steady waves leave a chi-square of 590 with 6 free numbers, one wave with smoothly changing strength and phase 1,753 or more with up to 19. The same fit made without the weeks of TESS forecasts the light TESS saw in October 2019: both waves arrive within about 10 degrees of their phase. TESS alone, with 22 days, could not tell the two cases apart. A beat modulated in strength and phase at once can hide one of its two side waves, so the missing side waves are an argument, not a proof.
- **A neighbour.** ZTF resolves about 2 arcseconds and ATLAS a few. The nearest Gaia source brighter than G 20.5 is 58 arcseconds away (G 16.5, 2.8 TESS pixels, not marked as variable). In TESS the slow beat and the stronger fast beats fall within 0.2 pixels of the star.
- **Sum waves.** ZTF shows 0.07 mag at slow plus old in 2018/19 (2 of 200 other places are stronger) and 0.06 mag in 2019/20 (none); slow plus new 0.07 mag in 2020 to 2022 (2 of 200) and 0.13 mag in 2023 to 2025 (none). ATLAS shows slow plus new with 0.08 and 0.12 mag (none stronger); its data of 2018 to 2020 are too noisy for the old sum. Adding up the light of two separate stars gives a weak sum wave as well once it is turned into magnitudes, but only about 0.02 to 0.03 mag here. TESS measures light in linear units, where two separate stars give no sum wave at all, and it has no daily gaps (from the ground, slow plus old lies three per day from a side wave of the slow beat). It shows 0.81 electrons per second at slow plus old in October 2019, more than at any of 57 other places (at most 0.48), and 0.90 and 1.14 at slow plus new in October 2022 and 2024 (at most 0.36 and 0.33). In 2019 slow plus new has 0.40, within the noise (`one_or_two.py`).

## Before 2018 and after 2025

- **Catalina.** Blind search: 0.45816 days. A steady fast beat above 0.18 mag would have stood out in 2005 to 2013. The slow beat waxed and waned; in single stretches of two or three years a fast beat could have reached 0.2 to 0.5 mag without being recognised.
- **2014 and 2015.** Only 13 nights (11 visits of Gaia, 24 images of ATLAS). They fit well with three beats, but noise alone does as well in 14 to 17 per cent of trials. No statement.
- **Late 2016.** 173 points in 38 nights, ATLAS and Gaia together: 0.10 mag at the old and 0.11 mag at the new period, by chance in none of 200 trials. A stricter test (`one_or_two.py`) compares each beat with the strongest wave in 43 other period ranges of the same width: one of them reaches the old beat, four reach the new one. The old beat, which ruled a year later, is likely; the new one is a hint. ATLAS alone does not prove either beat there (155 points; 11 and 4.5 per cent). In 2017/18 ATLAS alone finds the old beat with 0.35 +/- 0.02 mag, so it ruled for about two years.
- **All of Gaia, 2014 to 2020.** The old beat is the strongest period (0.3343 days), the new one is not seen (below 0.09 mag on average).
- **Autumn 2025.** ZTF has 49 points in 23 nights with 0.17 +/- 0.07 mag at the old period (by chance in 1.5 per cent). ATLAS has 166 images on the same dates and shows 0.03 mag. In 2026 ATLAS finds 0.07 mag, by chance in 10 per cent of trials.

## Metal content

Equivalent widths of the calcium K line and three hydrogen lines, with the line limits and the formula of arXiv:2012.02284 (its table 7, all three hydrogen lines): 2.82, 5.94, 5.56 and 5.20 angstroms give [Fe/H] = -1.42 +/- 0.10 from noise; the calibration scatters by 0.33. The two nights give -1.26 and -1.58. Fifteen known RR Lyrae stars measured the same way come out 0.1 lower than in the SDSS catalogue, with a scatter of 0.15, over the range from -2.3 to -0.3. Interstellar calcium is not taken out; it would make the star slightly poorer in metals still. SDSS lists no metal content of its own for this spectrum (class F0). The models of the anomalous stars are those of arXiv:1608.00576, section 4.

## Period ratios

Old over slow 0.730, new over slow 0.742. Ranges for the Magellanic Clouds: 0.742 to 0.748 usual, 0.725 to 0.738 anomalous (arXiv:1608.00576). OGLE stars with three beats (arXiv:2001.00025, table 2), slow beat, fast beat, third beat in days, and the third over the slow one:

| Star | Slow | Fast | Third | Fast / slow | Third / slow |
|---|---|---|---|---|---|
| OGLE-BLG-RRLYR-24137 | 0.44193 | 0.32064 | 0.21991 | 0.726 | 0.498 |
| OGLE-BLG-RRLYR-38791 | 0.48044 | 0.35989 | 0.28659 | 0.749 | 0.597 |
| OGLE-BLG-RRLYR-57262 | 0.59644 | 0.44651 | 0.35584 | 0.749 | 0.597 |
| OGLE-GD-RRLYR-05935 | 0.42962 | 0.32206 | 0.25617 | 0.750 | 0.596 |
| OGLE-GD-RRLYR-09200 | 0.57587 | 0.42944 | 0.34159 | 0.746 | 0.593 |

None has two fast beats side by side. In the cluster M3 two-beat stars with the usual ratio kept their beats for a century, while those with a low ratio wax, wane and switch (arXiv:1504.06215).
