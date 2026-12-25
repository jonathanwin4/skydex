# V2173 Cygni: data, method and limits

`verify.py` (standard library, a few seconds) recomputes the quoted numbers and writes `wave_height.csv`, `minimum_times.csv` and `tilt_model.csv`. `contact_model.py` (numpy, scipy) gives the tilts of touching pairs. `third_star.py` (numpy) tests for a third star with an orbit of months.

## Tables

| File | Content |
|---|---|
| `hipparcos.csv` | 148 measurements in Hp, 1989 to 1993 (Hipparcos Epoch Photometry, ESA). Flags above 2 are not used |
| `tycho.csv` | 216 measurements in B and V by the star mapper of the same satellite (Tycho Epoch Photometry, annex B, "less reliable") |
| `published.csv` | Amplitudes printed by Kallinger et al. (2002) and De Cat et al. (2007). Swing = twice the amplitude |
| `gaia.csv` | Gaia DR4 epoch photometry in G, BP and RP, 2014 to 2020 |
| `tess.csv` | TESS 2-minute light curves of the mission (sum of the pixels, corrected for neighbours' light with the mission's value), averaged over 20 minutes, slow trend removed; sectors 16, 57, 76, 77, 83 and 84 |
| `control_stars.csv` | Whole swing of four other known binaries (TESS magnitude 6.8 to 7.4) in the same or neighbouring sectors |
| `gaia_dr4_values.csv` | Values copied from the tables of Gaia DR4 |
| `wave_height.csv` | The swing in every data set |
| `minimum_times.csv` | Times of minimum against the clock of 2014-2024 |
| `tilt_model.csv` | Swings expected from a steadily tilting pair, 1988 to 2040 |
| `dip_times.csv` | Times of the dips in TESS, one for every 3.2 days: seconds early (-) or late against a slowly drifting clock, and the 86-day orbit |
| `control_dip_times.csv` | The same for 19 other binaries: all in J/ApJS/258/16 within 14 degrees, observed in sectors 15 to 17, brighter than TESS magnitude 10.5, with periods below 3.2 days and dips of 0.07 mag or more, that have mission light curves of at least four sectors, two of them in 2024. Single wild times (beyond 5 times the usual scatter) are left out here, but not for V2173 Cygni; sector 57 of TIC 276914715 is missing |
| `gaia_velocities.csv` | Gaia DR4 velocities and line widths (table RvsEpochParametersSingle), 62 visits |
| `searches.json` | Log of the catalogue and literature searches |

Times are BJD - 2440000.

## Swing

- One turn takes 0.63134 d (15.15 hours) and shows two dips. Swing = height of the wave with half this period (7.6 hours), so that data of every quality and the published amplitudes can be compared. The whole range from brightest to faintest is a little larger, because the dips are pointed and not equally deep: 0.045 mag in Hipparcos, 0.135 mag in 2019 and 0.150 mag in October 2024 in TESS.
- **Hipparcos:** 141 of 142 good measurements on 34 visits; error 0.002 mag from redrawing whole visits. The papers of 2002 and 2007 find 0.0436 and 0.0428 mag in the same data.
- **Tycho:** 0.040 +- 0.006 mag, on the clock of Hipparcos, both colours together. Its own detectors, the same telescope and satellite.
- **October 2000:** 70 points in 6.3 hours with an automatic telescope in Arizona, scatter 1.3 thousandths of a magnitude between the comparison stars. No error is printed; 0.002 mag is our assumption.
- **Mercator:** 0.069 to 0.070 mag in all seven Geneva colours from ultraviolet to yellow. So the passband changes the swing by at most 2%, and Hipparcos, Gaia and TESS can be compared directly. Gaia agrees: 0.113 +- 0.004 mag in BP, 0.114 +- 0.002 in G.
- **Gaia:** brightness scatters by 0.005 mag around the wave, more than the listed errors. The shape is taken from TESS, only its height is fitted. The growth between the halves is 3.3 to 4.5 standard errors, depending on the visits used, the date of the split and the TESS sector that gives the shape; with the shape left free it is 1 to 3.
- **TESS:** the star is near the limit where pixels overflow. Our own photometry of the images with circles of 2 to 5 pixels gives the same growth (10 to 12% of the whole range), and swings that differ by about 5% between the smallest and largest circle. The star of magnitude 10.5 at 49 arcsec adds at most 3% of light, the one of magnitude 13.6 at 20 arcsec 0.2%.
- **Four other binaries** rise by 1.3, 2.2, 2.4 and 3.4% between sector 16 (2019) and sector 83 or 84 (2024). A few per cent of the growth inside TESS may thus be instrumental. The quoted error of 0.003 mag covers this.

## What else could change the swing?

- **Another star's light in 1991.** To shrink today's swing to that of 1991, another star would have had to add 2.2 times the light of the pair, and the total would have been 1.25 mag brighter. The mean is Hp = 6.49 in 1991 and G = 6.56 in Gaia. Such light also leaves the shape of the wave unchanged, but the shape changed: the wave with a quarter of the period has 0.190 of the height of the main wave in 2019, 0.204 in 2022, 0.210 in March and 0.212 in October 2024 (same in every circle of pixels).
- **Pulsation:** the equal swing in seven colours and the second, orbital wave speak against it (De Cat et al. 2007).
- **Swelling or shrinking stars:** no touching pair in our models gives the swing of 1991 at the tilt that it needs for the swing of today.

## Tilt

- Simple rule: swing = K x sin^2(tilt), with the tilt growing steadily. All 12 swings fit (chi-square 6.4 for 9 degrees of freedom): 25 degrees in 1991, 0.8 degrees a year (0.6 to 0.95), 51 degrees today. K is not known independently, so these angles depend on each other.
- Gaia DR4 lists a tilt of 57 +- 2.3 degrees from an automatic model with a very light second star (0.07 of the mass). With this value the rule gives 29 degrees in 1991, 1.1 degrees a year, 65 degrees today.
- Model of touching stars, mass ratios 0.07 to 1: 22 to 38 degrees in 1991, 39 to 62 degrees today, so 0.5 to 0.7 degrees a year. Pairs with a light second star match the pointed dips best. They reach a swing of at most about 0.2 mag even edge-on; equal stars would reach a whole range of 1 mag.
- None of these models has dips as pointed as the observed ones (quarter wave over half wave 0.19 in 2019 and 0.21 in 2024; models up to 0.17). If a third star gives a half to two thirds of the light, models reach 0.2, and all tilts are 10 to 27 degrees larger (second table of `contact_model.py`).
- Both rules give 0.143 to 0.148 mag in 2030.
- In the models the stars already cover each other in part at each dip. When the pair is seen edge-on depends on the model: from about 2050 to after 2100.

## Clock

- Clock of 2014 to 2024: a minimum at BJD 2460381.694, period 0.6313364 d. Against it the minima of 1990.4, 1991.0, 1991.9 and 1992.9 come 168, 156, 147 and 121 minutes early (+- 6 to 11); those of 2001.9 and 2003.9 (from the published phase) -18 and +10 minutes (+- 7); all later ones agree within 13 minutes.
- The offsets depend on the clock: a slightly different weighting of the points of 2014-2024 makes those of 1990-1993 20 to 25 minutes smaller. Hence "two to three hours" in the text.
- The count of turns is safe: the two dips cannot be told apart in old data, so the offsets are known up to 7.6 hours, but both the periods of each data set (0.631356 d in 1989-1993, 0.631353 d in 2001-2004, 0.631334 d in 2014-2020) and the published phase join the points without a jump.
- Read as light travel time, a shift of 170 minutes means that the pair moved by at least about 10 times the Earth-Sun distance along the line of sight. A real shortening of the period is also possible.

## A third star?

- **Far one, hinted:** the clock; and the motion on the sky. The star moved 3.2 mas a year to the east on average between Hipparcos and Gaia, but 5.2 +- 0.3 inside Hipparcos and 5.0 inside Gaia. Kervella et al. (2022, A&A 657, A7) list this difference with 6.5 standard errors, Brandt (2021, ApJS 254, 42) with chi-square 48.
- **It cannot be the one that tilts the pair.** A third star turns the orbit of a pair within about (outer period squared / inner period) times the ratio of all mass to its own mass. For 30 years this is more than a million years. A full turn within some 500 years needs an outer period of roughly half a year or less.
- **Close one: an unconfirmed hint from TESS (`third_star.py`).** 42 dip times, one for every five turns, scatter by 57 seconds around a slowly drifting clock. With an orbit of 85.9 days (eccentricity 0.4) 2.5 seconds remain per free point; the measuring error is 2.0 seconds. The model has 8 free numbers; without an orbit, 8 free numbers (a straight line for each of the four runs of sectors) leave 33 seconds.
- *Rival periods:* 172 days leaves 12 seconds, all others 18 or more. If each run of sectors may have its own offset, 172 days comes closer (3.7 against 2.0 seconds), so twice the period is unlikely but not excluded.
- *Clock of TESS:* the times come from the mission's 2-minute light curves, corrected for the position of this star. We repeated this correction with the track of the spacecraft from JPL Horizons: it agrees to 0.003 seconds in all six sectors. (Cutouts made with TESScut are corrected for the centre of the detector chip instead, wrong by up to about 70 seconds.) Sector 77 has a break of ten days; without its second half the orbit stays the same.
- *Offsets between sectors* alone would prove little, since an orbit can absorb a few of them. But none of the 719 other orders of the six offsets is fitted as well, and the clock bends inside runs of consecutive sectors: by 33 seconds, 9 times the measuring error by a simple rule that gives 0.9 to 3.3 for the 19 other binaries.
- *Random drift:* smooth random drifts with the same scatter around the clock are fitted as well by an orbit in at most 0.3% of the trials. Slower drifts, which leave less scatter, are fitted as well in up to 31%, so a good fit alone proves little. The orbit from the other sectors predicts the curve of sector 57 to 2 seconds and that of sector 16 to 4 (its level is 16 seconds off); for sectors 83 and 84 it is right to 10 of 76 seconds. Without sectors 76 and 77 the period is lost.
- *Not spots or pulsation:* the deeper and the shallower dips shift alike (correlation 0.996), and so do the waves of 7.6, 3.8 and 2.5 hours.
- Read as light travel time, the pair moves by 0.20 times the Earth-Sun distance along the line of sight. For a pair of 4 to 7 Suns the third star has at least 1.7 to 2.3 Suns, and the pair's orbit would turn once in 115 years or more: fast enough for 0.5 to 1.1 degrees a year if the two orbits are inclined to each other.
- **Gaia speaks against it.** The pair would have to move by +- 27 km/s. The 62 velocities of Gaia DR4 show -0.02 +- 0.02 of that. Their lines do come from the pair: their width swings between about 215 and 340 km/s twice in each turn. The motion could stay hidden only if a bright third star, moving the opposite way, balances it almost exactly (its share of the light would have to equal its share of the mass). The pointed dips ask for such light too, see Tilt, but that is no proof. Gaia's own photometry times the dips too coarsely to decide.
- `third_star.py` repeats the fits, the shuffled offsets, the other binaries and the test with Gaia's velocities. The check of the clock, the free offsets, the random drifts, the left-out sectors and the separate timing of deeper and shallower dips were separate runs, not attached.
- **RUWE 7.9 proves nothing.** We fitted the 91 single passes of Gaia DR4 epoch astrometry: they scatter by 1.7 mas, but neighbouring passes within hours do not agree with each other (correlation -0.4 to -0.2), and no single orbit between 5 days and 20 years fits. Of 1,439 Gaia stars with G = 6.50 to 6.63, 3% have a RUWE at least as high. A companion with an orbit of months would move the pair by about half a mas and stay hidden.
- Gaia DR4 1976447987185308160 (G = 10.5) at 49 arcsec has the same parallax and nearly the same motion, about 17,000 times the Earth-Sun distance away. Far too wide to matter here.

## Gaps

- No data between 1993 and 2000 and between 2004 and 2014. MASCARA observed the star from 2015 to 2017 (J/A+A/617/A32); the file could not be reached.
- Harvard plates (6,870 rows): the star is overexposed, listed 1.6 mag too faint with a scatter of 0.3 mag. They give no usable value.

## Credits

- Hipparcos and Tycho: ESA 1997, SP-1200 (epoch data through the ESA web tool and the VizieR copy at Harvard). Gaia: ESA, processed by DPAC. TESS: NASA, light curves of the mission and images (TESScut) from MAST.
- Kallinger, Reegen and Weiss 2002, A&A 388, L37. De Cat et al. 2007, A&A 463, 243 (table: VizieR J/A+A/463/243). De Cat et al. 2005, arXiv:astro-ph/0511209.
- Harvard plates: this work has made use of data provided by Digital Access to a Sky Century @ Harvard (DASCH), which has been partially supported by NSF grants AST-0407380, AST-0909073 and AST-1313370. Work on DASCH Data Release 7 received support from the Smithsonian American Women's History Initiative Pool.
- Catalogues: VSX (AAVSO), GCVS and VizieR (CDS, mirrors at Harvard and IDIA).
