# LINEAR 3791103: files

`python3 verify.py` recomputes the quoted numbers in under a minute (standard library only) and compares them with `swings.csv` and `pulses_tess.csv`. Swing means the full height of the main wave of a beat, maximum minus minimum, without its overtones. Slow beat: fundamental mode, 0.4458 or 0.441 d. Fast beat: first overtone, 0.329807 d.

- `swings.csv`: both beats per telescope and season, fitted together. `slow_period`: the strongest wave between 0.4398 and 0.4467 d. `*_err`: resampled whole nights. `*_noise95`: 95 of 100 made-up stars with only the other beat, on the same dates and with the same scatter, stay below this value. `ratio_low`, `ratio_high`: 95 per cent range of slow divided by fast.
- `pulses_tess.csv`: the same for three TESS sectors, in TESS light. Neighbours in the large TESS pixels can shrink the swings but not the ratio. `sum_expected`, `sum_found`: sum of the two frequencies, and the strongest leftover wave between 5.0 and 5.6 per day.
- `harvard.csv`: DASCH DR7, 381 plates. Dropped: plates with times uncertain by more than 0.05 d, local scatter above 0.45 mag, limits less than 0.2 mag below the star, or flags for blends and defects. `harvard_neighbours.csv`: four steady stars of like brightness within 12 arcminutes, same cuts.
- `hamburg.csv`: ten plates of the Lippert astrograph in Hamburg, 1916 to 1933 (APPLAUSE DR4), start and end of each exposure. Seven of 1930 to 1933 are used.
- `catalina.csv`, `asas3.csv`, `ptf.csv` (series: colour and field), `gaia_dr4.csv`, `ztf.csv`: light curves. `tess.csv`: half-hour averages from full-frame cutouts, circle of 1.6 pixels, slow drifts fitted along with the beats.
- `make_figure.py`: draws the figure from these tables (needs numpy, matplotlib and Pillow).
- `searches.json`: catalogues and papers searched.

All times are modified Julian dates, corrected to the Sun, except `hamburg.csv` (start and end as listed) and `tess.csv` (corrected to the centre of the chip).

## The two slow periods

On the plates of 1925 to 1955 the slow beat keeps 0.44578 d. LINEAR lists 0.441286 d for 2002 to 2008, Catalina has 0.4413 d in 2005 and 2006, PTF 0.441 d in 2011 and 2012.

**Not an echo of the dates.** The two differ by 0.0228 per day, one cycle in 44 days. That is neither the month nor the year, and the dates of Harvard, Catalina and PTF have no such rhythm. A made-up star with a beat of 0.44578 d is found at 0.4458 or 0.4459 d on the dates of Harvard, Catalina and PTF, one of 0.4413 d at 0.4412 or 0.4413 d.

**A ladder.** With the slow beat taken out, the plates show a second wave at 0.44348 d. It holds 28 per cent of the leftover scatter, against at most 13 per cent in shuffled data, and stands at the same place in 1925 to 1940 and in 1940 to 1955. Its distance from the main wave is one cycle in 86 days, so the beat grew and shrank with that rhythm. One more step of the same size leads to 0.4412 d. A single beat whose three waves changed their relative strength would explain all three periods. This is a likely reading, not proof: on the plates themselves a wave at 0.4412 d has at most about 0.1 mag, no more than the noise.

**A real change?** Between 1925 and 1955 the main period stays the same to 0.00002 d. A change by 1 per cent within the next 50 years would be about 90 days per million years; 0.1 to 0.2 are common in RR Lyrae stars, and 2 were reported for one abrupt change (arXiv:1405.4290). Unlikely, but not excluded: the plates do not show the fast beat, so nobody can tell whether its period moved along.

**The right kind of beat.** Fast period divided by slow period gives 0.740 (0.44578 d), 0.744 (0.44348 d) and 0.747 (0.4413 d). In the cluster M3 six two-beat stars have 0.743 to 0.747 and two have 0.738 and 0.739, one of them V200 (arXiv:astro-ph/0310485). Two-beat stars whose beats grow and shrink mostly have unusual ratios (arXiv:1411.2447). All three waves therefore fit the fundamental mode.

**TESS.** In 2020 the slow wave (3 per cent of the fast one) is no stronger than other leftovers; in 2021 and 2025 it is the strongest between 0.36 and 0.55 d by a wide margin. Its period: 0.4464 +/- 0.0010 d (2020), 0.4444 +/- 0.0004 d (2021) and 0.4456 +/- 0.0004 d (2025). One sector lasts 25 days and cannot separate the steps of the ladder. In the pixels the light of the slow and of the fast wave has the same centre (to 0.02 to 0.06 pixels, about 1 arcsec), and the next star brighter than G = 18.5 is 89 arcsec away: the trace belongs to this star.

## Limits in more detail

- **Catalina 2005 and 2006:** 76 points in 19 nights, too few for a blind search with two beats. The slow beat was looked for at the period of LINEAR. About 1 per cent of random periods fit as well. If the brightness of whole nights is swapped at random, a wave this strong at LINEAR's period turns up in fewer than 1 of 1,000 cases. In 2007 and 2008 the slow period is uncertain.
- **Fast beat before it took over:** section 8 of `verify.py` plants fast beats of known size. On the plates of 1925 to 1955 one of 0.25 mag never looks as weak as the observed one, in Catalina's nights of 2005 and 2006 one of 0.20 mag does so in about 4 per cent. The limit for the plates assumes one steady beat over the 30 years. A beat of today's size is also excluded in each of the three eras alone, even if its period then differed by up to 0.25 per cent. Today the fast beat has 0.45 mag in Gaia's blue light (BP), the closest match to the blue plates.
- **PTF:** with the fast beat removed, the slow beat is the strongest wave between 0.24 and 0.83 d in 2011 and in 2012. In 2010 another period is as strong. The season of 2009 has only five nights in red light and is left out of the table.
- **Catalina and PTF around 2010:** ratios of 0.68 (0.34 to 1.07) and 0.19 to 0.36. Catalina averages three seasons, and the slow beat may differ from season to season. In the season they share (early 2011) Catalina alone gives about 0.4 (0.15 to 0.9), in line with PTF.
- **1963 to 1985:** 54 plates. Two tests give the limit of 0.6 mag: the scatter of 41 blue plates against four neighbours (no period needed; 95 per cent limit 0.58 mag), and planted beats (of 0.6 mag, 2 per cent look as weak as the star). The second assumes a steady period, and with another weighting of the plates its limit is 0.7 mag.
- **1925 to 1955:** the slow beat falls from 0.99 +/- 0.13 to 0.77 +/- 0.06 mag, less than 2 sigma. No decline is claimed for these years.
- **Colour:** RR Lyrae stars swing more in blue light than in red. The fast beat has 0.45 mag in PTF's green and 0.27 mag in its red filter in 2011. Ratios within one telescope avoid this.
- **ASAS-3:** the star is near its limit. Neither beat stands above the noise.
- **Pan-STARRS:** 52 points in five colours show the fast beat but cannot measure the slow one. NSVS and the LINEAR light curve could not be fetched; the public set of 7,010 LINEAR light curves (astroML) lacks this star, because it holds only stars fainter than 14.5 mag. So LINEAR enters with its published period only.
