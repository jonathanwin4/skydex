# VY Octantis: files

`python3 verify.py` recomputes the quoted numbers in a few seconds (standard library only). "Slow beat" is the fundamental mode (0.46123 d on the plates, 0.46072 d today), "fast beat" the first overtone (0.341871 d). Swing always means the full height of a beat's main wave, twice its amplitude; the whole range of the slow beat is larger (0.92 mag on the plates) because its rise is steep.

- `swings.csv`: both beats in every light curve, with errors (made by `measure.py`). `slow_err`, `fast_err`, `ratio_err`: whole nights (TESS: whole days) redrawn 300 times, on the plates 60 times. `ratio_low95`, `ratio_high95`: one-sided 95 per cent limits. `sum_wave`, `difference_wave`: waves at the sum and the difference of the two frequencies. In TESS, neighbouring sectors differ by up to 0.03 in the ratio, more than the formal errors; the entry quotes 0.02.
- `harvard.csv`: 705 Harvard plates of 1889 to 1989 (DASCH DR7) with `time_accuracy_days` of at most 0.05, no flag for blends, defects or bad calibration, a limit at least 0.2 mag fainter than the star, and three or more of eight neighbour stars on the same plate. `mag_corrected` = magnitude minus the median offset of those neighbours.
- `harvard_neighbours.csv`: the eight neighbours at the period of the slow beat, plates of 1942 to 1951, each against the other seven.
- `harvard_controls.csv`: VY Oct and four other RR Lyrae stars on the plates of `harvard.csv` (DASCH DR7, `magcal_magdep`), 1935 to 1941 and 1942 to 1951: strongest period between 0.23 and 0.9 d and swing at the known period.
- `limits.py`: how strong the slow beat can have been in 2000 to 2012, and the slow beat on each of the two main Harvard cameras alone.
- `asas3_catalina.csv`: ASAS-3 V (grades A and B) and Catalina light curves. `gaia_dr3.csv`: Gaia DR3 epoch photometry. `gaia_dr4_values.csv`: what the tables of Gaia DR4 list.
- `atlas.csv`: our photometry of 834 public ATLAS images (first and last of each night), made by `atlas_photometry.py`, each site and filter relative to its median. `atlas_controls.csv`: the same fit for eight comparison stars and the neighbour 8.6 arcsec away.
- `tess.csv`: our photometry of nine TESS sectors, half-hour averages, made by `tess_photometry.py`, in per cent of the star's average light. `tess_checks.csv`: where each beat comes from on the detector, and four control stars.
- `measure.py`, `tests.py`, `make_figure.py` (need numpy; the figure also matplotlib and pillow); `searches.json`: catalogues and papers searched. Times are Sun-centred.

## Is the slow beat real on the plates?

`tests.py`: among all periods from 0.23 to 0.9 d the strongest on the 202 plates of 1942 to 1951 is 0.46123 d, with 52 per cent of the scatter; shuffled brightnesses reach 11 per cent. Its one-day aliases (0.856 and 0.3155 d) reach 30 and 39 per cent, its one-year aliases 14 and 22 per cent, the period of today (0.46072 d) 3 per cent. The fast beat is no alias of it: 1/0.46123 and 1/0.341871 differ by 0.757 per day. The two main plate series, from two cameras, agree (0.39 and 0.41 mag amplitude on `am` and `rb` plates), and on each of them alone 0.4612 d is the strongest of all periods (`limits.py`). A star with only the fast beat, planted on the same dates in 12 trials, never gives 0.461 d. The GCVS period comes from Sonneberg papers that we could not read; its time of maximum (June 1959) lies in the years 1954 to 1969, for which DASCH has no plate of this field. The eight neighbours have at most 1 per cent at this period.

At the known place of the slow beat, a wave as strong as on the plates of 1970 to 1979 (64 plates) turns up at 2 of 372 other places, on those of 1920 to 1934 (55 plates) at 2, on those of 1889 to 1919 (32 plates) at 22. The fast beat stands out in none of these years. On the 283 plates of 1935 to 1941 neither beat stands out (below about 0.15 mag), and the star varies only half as much on the same two plate series as after 1942. This is not a fault of times or brightness scale: on the very same plates four RR Lyrae stars within 2 degrees have their known period as the strongest of all, with their usual swing, before and after 1942 (`harvard_controls.csv`). So the star itself behaved differently. Also, the 69 plates of 1981 to 1989 decide nothing.

## Why the ratio of the beats

Blue plates show larger swings than red light, TESS adds the light of neighbours, and ASAS-3 blends the star with its neighbour 8.6 arcsec away. All this changes both beats by the same factor. Gaia gives the same ratio in blue (0.22), broad (0.24) and red light (0.23).

## Both beats from one star

In every TESS sector the centres of light of the slow beat, the fast beat and their sum wave agree to 0.01 pixels; the neighbour stands 0.41 pixels off. ATLAS fits star and neighbour separately: the neighbour swings by less than 0.006 mag at either beat. Mixed waves at the sum and difference of the two frequencies are in all TESS sectors and ATLAS years and grow with the slow beat (sum wave 2.9 per cent in 2019, 7.8 per cent in 2026).

TESS and ATLAS also find the slow beat without being told: with the fast beat taken out, 0.4605 to 0.4608 d is the strongest period left in each of the five ATLAS years.

TESS also has a weaker wave near 0.210 d, 0.615 times the fast beat. Many RR Lyrae stars with a fast beat show one like it.

## Limits in more detail

- **ATLAS by parts:** an independent aperture photometry of the same images gives 0.46, 0.53, 0.61, 0.74 and 0.82 for 2022 to 2026. The ratio grows by 0.08 +/- 0.01 a year in the images from Chile alone and by 0.10 +/- 0.02 in those from South Africa alone. The entry uses orange light; the 174 cyan images are too few to show the growth alone (0.53 +/- 0.04 in 2022, 0.73 +/- 0.13 in 2026). A planted star with a constant ratio of 0.60 on the same dates comes out as 0.60 +/- 0.03 in every year; its ratio never changed by more than 0.10 between 2022 and 2026 in 150 trials, VY Octantis's by 0.35.
- **Fast beat steady:** 0.283 to 0.289 mag in ATLAS, 23.0 to 25.1 per cent in TESS. Of the four control stars two keep their swing within 5 and 11 per cent; two eclipsing binaries change by 13 and 40 per cent, probably partly by themselves. The ratio does not depend on this scale.
- **Catalina** alone cannot tell the fast beat from its one-day alias (0.5202 d); ASAS-3, Gaia, ATLAS and TESS can.
- **Slow beat in 2000 to 2012:** with the period of today 0.02 +/- 0.02 mag, below 0.32 of the fast beat (95 per cent; `swings.csv`). But its period in those years is unknown. With every period from 0.4604 to 0.4616 d allowed (`limits.py`) the best slow wave has 0.085 mag, which noise alone reaches in 6 per cent of the trials, and the limit is 0.12 mag or 0.46 of the fast beat. The entry and the figure use this wider limit. So a slow beat as weak as in 2019 (0.30) may have been there all along. In Gaia (2014 to 2017) it is 0.085 mag; at some 250 random periods the same fit never gives more than 0.07 mag.
- **Trend:** a straight line through TESS and ATLAS rises by 0.083 +/- 0.003 a year and reaches 1 in 2028.6; a line through the data since 2022 alone is steeper and does so in 2028.1. It is a description, not a prediction: nothing says that the line stays straight.

**1993 and 1994.** `layden_1998.csv` holds the 12 V measurements of Layden 1998 (AJ 115, 193; VizieR J/AJ/115/193). They span 0.36 mag; `layden_check.py` shows that a slow beat with its old strength (about 0.6 mag in V) would span more on these dates in all but 1 of 8,000 trials. They are too few to say which beat ran then. His adopted period, 0.49155 d, is neither of the two beats.

**Length of the slow beat.** In arXiv:1410.1542 the slow beat of stars with both beats is 11 to 194 seconds shorter than when it runs alone; here it is 44 seconds.
