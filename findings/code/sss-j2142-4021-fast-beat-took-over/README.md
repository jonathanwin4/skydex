# SSS J214230.4-402150: files

`python3 verify.py` recomputes the quoted numbers in about a minute (standard library only), compares them with `swings.csv` and with the text of the entry, and stops with an error if one differs. Swing means the full height of the main wave of a beat, without its overtones. Fast beat: first overtone, 0.352267 d. Slow beat: fundamental mode.

- `catalina.csv`: 278 measurements of the Siding Spring Survey (Catalina), 2005 to 2013; unfiltered images, magnitudes on the V scale.
- `catalina_fits.csv`, `catalina_limits.csv`: made by `tests.py` (numpy, two minutes). Three spans of three years; both periods open (0.3518 to 0.3528 d and 0.4685 to 0.4775 d), one overtone each.
- `second_wave.py`: tests of the second slow wave in 2005 to 2007 and of the growth in ATLAS (numpy, under a minute).
- `gaia_dr4.csv`: 68 visits from the epoch photometry of Gaia DR4. Gaia's own table lists the fast beat only (0.352274 d, class RRc).
- `atlas.csv`: 3,182 images with their names in the NASA PDS. A star profile taken from bright stars of the same image is fitted to the star; the zero point comes from 11 steady stars (G 13.9 to 16.1). 25 outliers are left out. Magnitudes relative to the median per site and filter. The fits divide cyan light by 1.40, the ratio of the fast swings, so all ATLAS swings are given for orange light.
- `atlas_neighbours.csv`: eight steady neighbours (G 15.9 to 17.4), measured and fitted in the same way.
- `tess.csv`: half-hour averages from full-frame cutouts, circle of 1.8 pixels, in per cent of the light in that circle. The large pixels hold light of neighbours, which shrinks both swings alike; only their ratio is used. The nearest source brighter than G 19.5 is 48 arcsec away; in Gaia's light curve it varies slowly, not within hours. That TESS sees strength and timing as ATLAS does shows that both beats belong to this star.
- `swings.csv`: result of `verify.py --write`. Errors: resampled nights (days for TESS). For TESS the last column holds the ATLAS value at the middle of the sector.
- `make_figure.py`: draws the figure (needs numpy, matplotlib, pillow).
- `searches.json`: catalogues and papers searched.

All times are modified Julian dates corrected to the Sun, for TESS to the centre of the chip.

## The change

- **2005 to 2007.** 142 points in 37 nights. 0.4742 d leads a blind search with one wave (0.58 of the scatter explained, next 0.46, a daily echo of the same wave); with both beats fitted the period is 0.47428 d. The slow periods of today fit far worse (chi-square at least 346 with every other period open, against 174). A star without any fast beat shows 0.12 mag of it in 23 per cent of trials, so the fast beat is not detected here. True ratios of 2.0 or less give the observed 4.0 in at most 2.2 per cent of trials.
- **Second slow wave in 2005 to 2007.** With one slow wave the leftover scatter is 0.125 mag, more than the errors of the points (0.08). A second slow wave of 0.4722 d brings it to 0.096 mag (chi-square 188 to 110); 1,000 planted stars with one slow wave never gain as much. The strengths are then 0.53 mag at 0.4743 d, 0.24 mag (0.19 mag if the other periods are held) at 0.4722 d and 0.17 mag for the fast beat; the slow beat waxed and waned in about 110 days, close to the 118 of today. The daily echo of the second wave at 0.3208 d fits slightly better; 0.4722 d is preferred because it is one of today's waves. The limit of 2.0 holds with this wave included: true ratios of 2.0 or less then give the observed one in none of 300 trials.
- **2008 to 2010.** 87 points in 24 nights, best ratio 1.25. The slow beat is found at 0.4724 d; 0.4743 d fits far worse (chi-square 154 against 77). A blind search of these nights alone does not single out the two periods; they are taken from the other years. Neither the old state nor today's fits (0 of 400 trials for today's).
- **2011 to 2013.** 49 points in 13 nights. The best pair of periods, 0.35228 and 0.47219 d, is today's pair, although both were open. A star with equal beats gives such a low ratio in 4.5 per cent of trials. This span alone is weak evidence; Gaia, from September 2014, is firm.
- The change therefore fell into the years after 2007 and before late 2014, most likely 2008 to 2012. All of the old state comes from one telescope. The catalogue of 2015 (arXiv:1410.7653) used the same images: it confirms the period, not the light.

## Today's slow beat

- **Two waves.** 0.47206 d and 0.47396 d, 118 days apart in beat. Both stand in the ATLAS images of every year. A planted star with the first wave only shows at most 0.017 mag of the second in blocks of four to six years (150 trials); the star has 0.037 +/- 0.004 mag in 2017 to 2022 and more later. So the second wave is no yearly echo of the first. In orange light each wave is also the strongest left in a blind search once the fast beat and the other wave are out, over all years and with South Africa alone.
- **TESS follows the ATLAS model.** For each sector the two ATLAS waves of the same year predict how strong the slow beat is and when its light peaks. TESS agrees in strength (mean difference 0.05) and in timing (0.00 to 0.07 of a beat) in all six sectors. In the two sectors of 2026 TESS alone prefers 0.4740 d over 0.4721 d in every one of 100 resamplings. The match does not hang on the same weeks: a fit to the ATLAS images of 1.5 years before and after a sector, without those within 60 days of it, still gives 0.33, 0.32, 0.06, 0.33, 0.12 and 0.34. Light of the slow and of the fast beat falls on the same place of the detector, within 0.2 pixels, and in every sector the slow wave is more than twice as strong as the leftover at 13 other periods from 0.5 to 0.67 d.
- **Gaia.** With the fast beat taken out, 0.47207 d is the strongest of all periods between 0.22 and 0.83 d in 2014 to 2019. The second wave has 0.03 to 0.04 mag, depending on the period taken for the fast beat (0.352274 or 0.352267 d); shuffled light gives as much in 12 or 0.4 per cent of trials, so Gaia alone does not prove it.
- **Growth.** The wave of 0.4740 d rises by 0.026 +/- 0.005 of the fast beat per year, the wave of 0.4721 d falls by 0.014 +/- 0.005. A planted star with constant waves on the same dates never rises by more than 0.05 between 2017-2022 and 2023-2026 (150 trials); the star rose by 0.14. In swings: 0.03 to 0.09 mag from 2017-2019 to 2024-2026, while 400 steady stars rise by at most 0.04 (`second_wave.py`); a separate aperture photometry of the same images gives 0.02 and 0.08. The fast beat keeps its swing, so the brightness scale did not change. At this pace the growing wave would be as strong as the fast beat in about 2054. In 2024 to 2026 Chile gives 0.28 and South Africa 0.31 of the fast beat for the growing wave.
- **Colour.** ATLAS cyan and orange light give the same ratios within 0.04 (0.24 and 0.23, 0.16 and 0.12 in 2017 to 2022), so ratios of different telescopes can be compared.
- **Period ratios.** Fast divided by slow: 0.746 and 0.743. Normal two-beat stars have 0.742 to 0.748 (arXiv:1608.00576), so both waves belong to the slow beat.
- **Old and new periods.** 0.47428 d in 2005 to 2007 is 0.07 per cent longer than the growing wave, 0.4722 d is 0.03 per cent longer than the other. The difference to the growing wave is small but real, if the wave was steady over those three years.

## Not used

One Harvard plate only (the star is too faint). SkyMapper DR4 has 56 measurements in six colours on few nights. ASAS-SN reaches the star only near its limit.
