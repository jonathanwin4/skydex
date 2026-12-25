# AW Microscopii: files

`python3 verify.py` recomputes the quoted numbers in about a minute (standard library only). Swing always means the full height of the wave, maximum minus minimum.

- `swings.csv`: swing of the old pulse (0.30565 d) per season. `error`: resampled nights. `noise_95_percent`: 95 of 100 fits at 3,000 other periods between 0.22 and 0.48 d stay below this value. In TESS and Gaia the old pulse is fitted beside the other three; `error` there does not include the choice of the three periods, which moves the TESS values by up to 0.002 mag. Upper limits in the entry (2004, 2005, 2008) are the swing plus 1.65 errors, the larger of two selections of the ASAS-3 points. `nights` means visits for Gaia.
- `tess_pulses.csv`: swings of the four pulses, fitted together with one set of periods for all four sectors.
- `hipparcos.csv` (times barycentric), `asas3.csv` (grades A and B, median of each dataset removed), `superwasp.csv` (15-minute medians), `tess.csv` (half-hour averages from full-frame cutouts, circle of 2.5 pixels, slow trends of about a day and longer removed), `harvard.csv` (each plate minus the median of the 31 nearest in time of its series).
- `gaia_dr4.csv`: epoch photometry of Gaia DR4 (times barycentric, TCB), each colour minus its median (G 9.021, BP 9.161, RP 8.758). Empty: no value published.
- `asas3_controls.csv`: swing at 0.30565 d in each of the two ASAS-3 fields of AW Microscopii, of seven steady stars nearby, and of the RR Lyrae star MT Telescopii at its own period.
- `siding_spring_1973.csv`: 162 points read off Figure 1 of Przybylski & Bessell (1974), good to about 0.001 d and 0.001 mag. One bright point of the first night is left out.
- `gaia_dr4_values.csv`: what the tables of Gaia DR4 list for the star.
- `make_figure.py`: draws the figure from these tables.
- `searches.json`: catalogues and papers searched.

## The weak pulses

**Gaia.** The strongest period between 1 hour and 20 days in the G light is 6.8725 h (3.49218 +/- 0.00006 per day; swing 0.0103 mag by itself, 0.011 mag beside the other three waves); none of 300 trials with shuffled visits gives a peak as strong. Its next strong peaks (12.50 and 3.43 per day) are weaker echoes of the visit pattern or the second pulse. With the first wave taken out, 7.00 h (3.4292 per day) is strongest, again unmatched in 300 shuffles. At the other two TESS periods Gaia has waves of 0.002 to 0.005 mag, depending on the weights; at 250 random places none is as strong. Five other stars nearby show no such periods.

**TESS.** With all four periods left free, each sector gives the same ones by itself: 3.492 to 3.494, 3.430 to 3.432, 3.391 to 3.403 and 3.263 to 3.275 per day. Together the four reach a swing of 0.018 to 0.021 mag. Three waves instead of four leave 1.5 to 4 times as much scatter in 2020, 2023 and 2025. The map of the signal over the pixels has its centre within 0.05 pixels (1 arcsecond) of the image of the star.

**ASAS-3, 2001 to 2005.** With the old pulse taken out season by season, the largest wave within 0.0025 per day of Gaia's frequency has a swing of 0.004 to 0.005 mag, which is the noise. Of waves of 0.0103 mag added to the data, none of 200 looked so weak; of 0.007 mag, 0 to 6 per cent, depending on the aperture. This assumes that the pulse kept its period over these years; in 2001 alone, 1 per cent of waves of 0.0103 mag would look so weak. In Hipparcos a wave of 0.01 mag would not be noticed.

**Old period.** 0.305632 +/- 0.000003 d in Hipparcos, 0.305687 +/- 0.000004 d in ASAS-3 of 2001 to 2003 (5 seconds longer), 0.30563 d in Gaia. Such a jump also fits two close periods that drift out of step.

## Limits in more detail

**1973.** Four nights allow several periods: 10.5 h (swing 0.05 mag) fits as well as 7.3 h, and 11.5 h, the value in the paper, fits less well. No single period fits all four nights.

**Harvard plates (DASCH DR7).** The steady RR Lyrae star CS Eridani, equally bright, shows only about 0.65 of its V swing on these plates. The old pulse of AW Microscopii would read about 0.055 mag, as much as chance peaks reach before 1955 (0.06 to 0.11 mag). So the plates cannot say whether it was there. The 123 plates of 1965 to 1992 give 0.11 +/- 0.02 mag at 0.30564 d; chance does that near a given period in 0.3 per cent of trials, for one of six eras looked at. We count it as a hint.

**SuperWASP.** Its light curves were corrected for trends shared by many stars; this can shrink a real swing. For the 6.87-hour pulse it gives about half of what Gaia and TESS (corrected for colour) give.

**TESS.** The brightest other star within 77 arcseconds is 6 magnitudes fainter and could add at most 0.004 mag even if it blinked on and off. Circles of 1.6, 2.5 and 3.5 pixels give the same pulses. A fit of the old period alone gives 0.003 to 0.0045 mag, but that includes the beating with the other three.

**Colour.** RR Lyrae stars of type c in the cluster M3 swing 0.71 +/- 0.17 times as much in I as in V (arXiv:2405.13464). We use this for TESS, whose band is centred on I. The 6.87-hour pulse itself is 0.7 times as large in TESS as in Gaia G.
