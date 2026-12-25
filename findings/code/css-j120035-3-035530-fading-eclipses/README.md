# CSS_J120035.3+035530: data, method and limits

`verify.py` (standard library, a few seconds) recomputes the quoted numbers from the tables here. `catalina_alone.py` (numpy and scipy, two minutes) fits Catalina by itself. `third_star.py` (numpy, a few minutes) redoes the model of the possible third star.

## Tables

| File | Content |
|---|---|
| `eclipse_points.csv` | Brightness within 3 hours of the main eclipse: Catalina, Pan-STARRS, Gaia, ASAS-SN, ZTF. 1 = normal brightness of that season and camera |
| `tess_light_curves.csv` | TESS sectors 46 (December 2021) and 72 (November-December 2023), target and its two brighter neighbours, each divided by its median |
| `depth_per_survey.json` | Light lost at mid-eclipse for each ground-based survey and Gaia, with the shared star sizes and times (written by `verify.py`; TESS is in the next table) |
| `depth_per_season.csv` | The same, all surveys together, season by season. Season = year of the March opposition. Rows 2022 and 2024 are TESS alone (`year` gives the date) |
| `velocities.csv` | Velocities from Gaia DR4, LAMOST and GALAH, used or not |
| `gaia_transits.csv` | Gaia DR4 positions along the scan, one per transit |
| `gaia_transits_field_stars.csv` | The same for six other stars in the field |
| `third_star.json`, `third_star_curve.csv` | Results of the model and the grey curve in the figure |
| `searches.json` | Log of the catalogue and literature searches |

## Method

- Times are BJD_TDB minus 2400000.5. Period 3.172496 d, middle of an eclipse at 53845.3124, with a slow drift of 0.00485 d per (10 years) squared, which seasons follow to within minutes where well measured.
- Eclipse model: two spheres with limb darkening (`eclipse_model.py`). Star sizes, period and eclipse time come from one fit to all surveys; the tilt of the orbit is free in every group of data. Ranges are 95%.
- TESS: the target and its neighbours at 31 and 41 arcsec were fitted together in every frame with the mission's image model. Each eclipse is divided by a straight line through the hours before and after it.

## Limits

- **2006 to 2008:** 16 of the 17 Catalina points within an hour of mid-eclipse were taken before it. The depth rests on five eclipses.
- **Few points:** Pan-STARRS caught one eclipse in each of three seasons, Gaia one in 2014 and one in 2019, ZTF three in 2018-2019. Catalina's four points of 2013-2014 lie about an hour from mid-eclipse.
- **Catalina by itself:** the depths of 40% (2011) and 27% (2013-2014) use star sizes, period and eclipse time from the fit to all surveys. Catalina has no point within 0.42 hours of mid-eclipse in 2011 and none within 0.94 hours in 2013-2014, so both come from the sides of the eclipse. With everything taken from Catalina alone the depths are about 50% (48 to 53) in 2006-2008, 45% (39 to 53) in 2011 and 27 to 30% (20 to 44) in 2013-2014; `catalina_alone.py` repeats these within about 2 points. One unchanging eclipse is worse by chi-square 26 to 41 for 3 parameters, 4.4 to 5.8 sigma for point errors of 0.020 and 0.015. The year 2011 by itself does not differ clearly from 2006-2008. All this assumes that the eclipses keep regular time: if each season may come early or late by about 2 minutes it is 3.3 to 4.1 sigma, by about 4 minutes 2.2 to 2.7. ASAS-SN, Gaia and TESS show the fading without Catalina.
- **TESS, December 2021:** the mean loss in the central 36 minutes is 3.1%. The depth at the very middle comes out at 3.2% (2.9 to 3.5). The ± 0.1 is scatter only: the public TARS and QLP light curves give 2.4% and 3.4%, depending on how the light of the neighbours is removed.
- **TESS, late 2023:** the six eclipses give 1.2, 1.2, 1.2, 0.1, 1.0 and 0.6%. The error of the mean is 0.13% from the same window at 49 other times and 0.18% from the scatter of the six. Two of them, the shallowest, have few measurements before the eclipse. The depth at the very middle comes out at 1.0% (0.7 to 1.3).
- **2025 and 2026:** ASAS-SN alone; it allows up to about 5%, so an eclipse of 1% can neither be seen nor excluded.
- **Velocities:** Gaia marks 15 of its 28 velocities as invalid. They scatter widely and do not follow the orbit; they are listed but not used. The 13 valid ones fit with chi-square 27 for 10 degrees of freedom, with 5 km/s added to their errors. LAMOST on 2014 May 4 (signal-to-noise 9) reads -9 km/s in DR11, +3 in DR5 and +16 in DR2; the orbit predicts +39. LAMOST on 2019 March 2 and GALAH on 2015 April 11 agree with the orbit, but GALAH flags its spectrum as unreliable.
- **Third star:** the positions alone do not fix its period: 159, 36 and 66 days lower chi-square by 43, 42 and 38, and shorter periods near 20 and 16 days by a little less. In 5,000 shuffles of the residuals the largest fall was 28. The return of deep eclipses was worked out for 159 days only. In a simple precession model the pace of the fading fits 159 days about 200 times better than 66 days and 1,000 to 2,000 times better than 36 days; with slightly different errors on the depths these numbers fall to 90 and 600. The model assumes that the third star gives no light, takes the pair's masses (0.84 and 0.57 solar masses) from the brighter star's temperature and velocity, and uses an averaged formula for the tipping, not a full three-body calculation.
- **Comparison stars for the wobble:** the six field stars were compared only near 159 days. There the largest fall among them is 5, or 13 with an extra error set for each star; the target falls by 43 and 36. Over all periods from 12 to 2,500 days one of them, the neighbour at 31 arcsec (Gaia DR4 3893236881430096640), also shows a significant slow wobble: chi-square falls by 25 at the longest period tried, 2,500 days, while 400 shuffles of its own residuals reach 21. So a significant wobble in these data is not unique to the target.
- Gaia DR4 lists a solution with changing acceleration for this star, not an orbit. OpenOrbit (arXiv:2612.30798), an independent set of 4.1 million orbits from the same positions, does not contain it.
