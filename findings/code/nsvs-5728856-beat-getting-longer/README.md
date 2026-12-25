# NSVS 5728856: files

`python3 verify.py` recomputes every quoted number from the tables here and compares it with the text of the entry (standard library, under a minute). "Swing" is the full height of the star's 2.5-day wave, twice its amplitude; "beat" is the pulsation period. All times are JD minus 2,400,000, Sun-centred.

- `harvard.csv`, `harvard_v402cyg.csv`: the star and the steady Cepheid V402 Cygni (4.36 days) on Harvard plates (DASCH DR7, `magcal_magdep`), made by `harvard_plates.py`. Plates with `time_accuracy_days` above 0.05, local scatter above 0.45 mag, flags for defects, blends or bad calibration, or a limit less than 0.2 mag fainter than the star are left out. `dmag`: magnitude minus the median of the plate series; `err`: scatter of the series.
- `tess.csv`, `tess_v402cyg.csv`: both stars on the full-frame images of seven sectors, half-hour averages, circles of 1.5, 2.0 and 2.5 pixels, made by `tess_photometry.py`.
- `gaia_values.csv`: what the tables of Gaia DR3 and DR4 list. We could not reach the DR4 light curve.
- `beat_times.csv`: the 22 timings. `late`: by how much of a beat the brightest moment comes after the clock of the entry. `beat_lengths.csv`: the beat of each stretch of years by itself, and what the clock gives for its middle. `swings.csv`: swings by years, errors from redrawing the plates 300 times.
- `measure.py` (numpy, pandas) makes these three tables; `other_counts.py` tests other counts of beats and the phases of V402 Cygni (numpy, pandas, 15 seconds); `make_figure.py` draws the figure; `searches.json` lists what was searched.

## The clock

Number of beats since JD 2448000.0 (April 1990) = x/P - D x^2/(2 P^2), with P = 2.515467 +- 0.000004 d and D = 1.0086e-7 days per day = 3.183 +- 0.022 seconds a year. The entry rounds the error up to 0.03. Chi-square 22.9 for 19 degrees of freedom.

- **Red and blue light.** Cepheids are brightest a little later in red light. Gaia DR4 lists the maximum in RP 0.017 beats after BP for this star, and plates are bluer than BP; the fit allows 0.020 +- 0.015 beats between TESS and plates and finds 0.023.
- **Kinds of plates.** 54 of the 1,566 plates belong to the red and yellow series `dnr` and `dny`. Without them nothing changes (growth 3.19, swing 0.19). Leaving out the largest series, `rh` or `ac`, gives 3.17 and 3.19. V402 Cygni keeps a steady beat on the same plates: its phases in eight stretches of years scatter by 0.007 beats, never more than 0.015, and the larger series agree to 0.02 beats. So neither the cameras nor the emulsions shift the times enough to matter.
- **Counting beats.** Between the last plates (1989) and 2019 the fit has no data. `measure.py` tries every beat length from 2.5138 to 2.5172 d and every growth from -3 to +9 seconds a year on the single plates and the seven sectors. The next best count of beats is worse by 227 in chi-square, the best steady beat by 293 (with the 22 timings in `verify.py`: 266 and 392). `other_counts.py` repeats this with a growth that may itself change steadily: the change found is zero within the errors (0.2 +- 0.3 seconds a year per century), and the next best count is worse by 103. With the errors of all plates doubled it is still worse by 64 (steady growth) and 29 (changing growth). A sudden jump of the beat between 1990 and 2014 cannot be excluded.
- **Gaia as a test.** The brightest moments listed by Gaia DR4 (2014.8) and DR3 (2014.8) fall 0.010 and 0.027 beats from the clock, and DR4's beat, 2.516470 +- 0.000025 d, equals the clock's value for the middle of its data (2.51647 d). DR3 lists 2.516566 +- 0.000074 d, two of its errors longer. From DR4's beat (mean date 2017.6) to that of TESS (2022.4) the growth is 3.1 +- 0.5 seconds a year, from DR3's (about 2016.0) 1.0 +- 1.0.
- **Harvard alone:** 2.88 +- 0.14 seconds a year, two errors below the common value; the entry quotes +- 0.2. The best steady beat is worse by 134 in chi-square.
- **TESS alone:** steady 2.516640 +- 0.000007 d; a growth of 1.6 +- 0.7 seconds a year with circles of 2 pixels (0.9 to 1.9 with others) is not significant and two errors below the common value. TESScut corrects times to the centre of the chip, which is wrong by up to about 70 seconds here; the sectors scatter by 6 to 8 minutes, more than that, probably because of slow drifts of the background.

## Orbit

Gaia DR4 lists an orbit twice, from velocities (357.4 d, K = 18.1 km/s, eccentricity 0.34) and from positions (357.0 d, inclination 79 degrees). The light's way across it shifts the beats by at most 4.7 minutes to either side, 0.0013 of a beat. Correcting the TESS times for it changes none of the results. To fake a growth of 3.18 seconds a year, a second, wide orbit would have to change the star's velocity by 4.4 km/s every year, in one direction, for 90 years. The orbit also explains why DR3's distance is too short: its parallax was 1.27 mas, DR4 with the orbit gives 0.96.

## Models

Fadeyev (2014, arXiv:1401.6547, eq. 6) gives for a first crossing log D = -7.57 + 2.15 log P, in a band 0.6 wide: 6.2 seconds a year at 2.5165 d, from 3.1 to 12.3. The second crossing has a shrinking beat; the third gives 0.05 seconds a year (0.03 to 0.08).

The equation uses the beat a model star really has, and the paper does not say in which mode. Its 6-solar-mass star runs from 1.89 to 2.65 days on the first crossing; in Fadeyev (2015, arXiv:1502.06463, figures 3 and 5) stars of nearly this mass pulsate in the first overtone below 2.3 days and in the fundamental mode only above 3.1 days. So at 2.5 days the equation describes first-overtone stars, as ours is according to Gaia, and no conversion is needed. Read off figure 5 of the 2015 paper, first-overtone stars of 2.5 days gain about 6 to 7 seconds a year on the first crossing and 0.07 on the third. If one insisted on the fundamental mode instead (about 3.55 days, and 0.71 of its rate), the first crossing would give 9 seconds a year (4.6 to 18), and our star would be slower than the band. The same models run about twice too fast for Polaris, less with more mixing in the core (figure 6 there).

## Swing

- Plates give 0.17 to 0.21 mag for 1932-1943, 1943-1956 and 1956-1990. Within the last stretch the 114 plates of 1956-1970 give only 0.10 +- 0.03, the 208 later ones 0.23 +- 0.03. So the swing goes up and down; it does not simply shrink.
- TESS gives 0.055 mag in 2019, 0.051 in 2021, 0.048 to 0.049 in 2022-2024. V402 Cygni stays at 0.320 to 0.327 mag. Its swing on the plates (0.58 to 0.89 mag, middle value 0.70) is 2.16 times that in TESS. This turns today's 0.048 to 0.055 into 0.10 to 0.12 mag of blue light.
- **1926 to 1932.** These 228 plates are not in the fit, but show the wave at the time the clock gives (0.015 +- 0.029 beats late) with 0.14 +- 0.03 mag (0.10 +- 0.03 with a second, separate choice of plates). Added to the fit they change the growth to 3.19, and that of the plates alone to 3.02 +- 0.11 seconds a year. The 447 plates before 1926 show nothing: the largest wave at any beat from 2.508 to 2.520 d has 0.08 mag, shuffled plates give 0.09 +- 0.02, a planted swing of 0.19 mag comes back as 0.20 +- 0.03 and never below 0.11 (200 trials, a separate test).
- **All plates before 1932** together give 0.05 +- 0.02 mag on the clock. With the beat left free (2.508 to 2.520 d) the largest wave has 0.08 mag, no more than shuffled plates give (0.07 +- 0.01), while a planted swing of 0.19 mag comes back as 0.20 +- 0.03 and never below 0.15. A change of cameras is not the reason: on the series `ac` alone, which runs from 1899 to 1952, the star has 0.03 +- 0.02 mag before 1932 and 0.17 +- 0.04 after, V402 Cygni 0.77 +- 0.02 and 0.74 +- 0.02. Plates of equal depth show the same. The difference is still only three to four standard errors, so the entry mentions it as a limit, not as a result.

## Neighbours

The brighter star TYC 3152-1901-1 (magnitude 7.5) stands 104 arcsec away, five TESS pixels. In every sector the 2.5-day wave is centred on our star to 0.12 pixels and, relative to the light, at least 70 times weaker at the neighbour (a separate look at the images, not part of the scripts here). Gaia sees our star alone, with the same beat. On coarse plates light of the neighbour can only make the swing smaller.

## Other limits

TESS shows no wave of twice the beat (5.03 d): at most 0.001 mag, no more than at other places. So the 2.5 days are not half the orbit of a close pair (a separate look at the light curves, not part of the scripts here).

VSX lists 2.51370 d without error, epoch or source; our clock gives 2.5158 d for 1999-2000, when NSVS observed. One season of NSVS cannot fix a beat of so small a swing better than to about 0.0015 d. The original NSVS light curve was out of reach. Tycho's 161 measurements of 1989-1993 have errors of 0.2 to 0.5 mag each and are too coarse.
