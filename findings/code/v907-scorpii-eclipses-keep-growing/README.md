# V907 Scorpii: data, method and limits

`verify.py` (standard library, seconds) recomputes the quoted numbers from the tables here. It also integrates the three stars with its own code, our orbit from 21 May 2021 and the published one from 5 April 2025, and compares the eclipse times with TESS. It does not repeat the fits themselves: photometry, orbit, period scan, refit of the published velocities and the Gaia simulation. Their results stand in the tables and below.

## Tables

| File | Content |
|---|---|
| `tess_eclipses.csv` | 66 eclipses, sectors 39 to 93. Middle (MJD, Barycentric Dynamical Time), depth without neighbours' light in a circle of 2.5 pixels and of 1.5 pixels, tilt of the pair's orbit, the same from the public QLP light curves, and the values of both orbits. `delay_min` counts from the steady clock MJD 60804.3416 + 1.88811365 n; even n is the main eclipse. `used` = 0: seven eclipses cut by gaps or stray light |
| `tess_light_curve.csv` | Our photometry without neighbours' light, 10-minute steps, 30-minute steps in 2019; flagged = 1 where the mission marks the data |
| `tess_difference_images.csv` | For each eclipse: the star's own light, the light lost within 43 minutes of the middle, and the offset of the lost light from the star |
| `tess_steady_binaries.csv` | V1721 Sgr, HD 162887 and V906 Sco, on the same detectors in the same sectors |
| `spherex_images.csv` | Dimming in every image without a flagged pixel, detectors 5 and 6, for V907 Sco and five other stars. Two methods: a circle of 2 pixels, and a fit of all stars in the image together |
| `spherex_depths.json` | Depth per season (one main and five second eclipses), scaled to mid-eclipse with the shape TESS saw in June 2025 |
| `three_star_orbits.json` | Our orbit, the one from the published numbers, and starting positions for both |
| `outer_period_scan.csv` | Everything fitted again with the outer period held at 15 values |
| `forecast_main_eclipse.csv` | Every main eclipse, May 2021 to mid-2031: time, tilt, depth, and the delay in both orbits |
| `gaia_dr4_values.csv` | Values copied from the tables of Gaia DR4 |

## The published forecast

Zasche et al. 2023 (AJ 165, 81; arXiv:2302.04613) used TESS up to 2021 and the 30-cm FRAM telescope in 2022.
- **Depth, their Fig. 10** (the only place where it is given): 0.10 mag in 2022, 0.28 in 2025, 0.58 in 2030, 0.68 in 2035. No month and no error are stated. It is for the main eclipse.
- **Season:** the tilt rises to nearly 90 degrees "for the next decade", eclipses until "about 2049". One full swing of the orbit takes 63.5 (+3.3, -2.6) years.
- **Jolts:** Fig. 6 shows the tilt rising in steps, Fig. 11 the eclipse times swinging by more than 10 minutes with every orbit of the third star, "expected, but not detected yet".
- **Third star:** period 142.01 +- 0.05 d, eccentricity 0.467 +- 0.019, mass 1.06 (+0.11, -0.10) Suns, from velocities of March to October 2022.

## TESS

- **Neighbours.** The field is crowded. The image taken out of eclipse minus the one taken in eclipse shows only the star that changes. With this image as the star's shape, and with the neighbours' brightness from Gaia, the full image gives the star's own light: 71,060 to 72,050 electrons per second in five sectors, on three chips of two cameras. The circle of 2.5 pixels holds 8% foreign light in every sector (7.98 to 8.53%), so its changes cannot produce the growth. The lost light lies typically 2 to 4 arcseconds (at most a fifth of a pixel) from the star.
- **Second reduction.** QLP removes neighbours' light with catalogue brightnesses and gives depths 4 to 9% larger. Its times agree with ours within 10 to 30 seconds.
- **Shape alone.** Fitted with free extra light, every sector asks for the same amount within 0.05, and the growth stays.
- **The jump is not a change of camera.** Within sector 91 alone the second eclipse deepens by 7% up to 3 May. The three steady binaries have the same depth in sectors 91 and 92 within 0.5%. In sector 93 HD 162887 reads 4% shallower and in sector 66 6%, V1721 Sgr and V906 Sco 1%.
- **Times.** The time stamps of cut-out images hold for the centre of the image chip. We recomputed them for the star (-17 to +16 seconds).
- **2019.** Main eclipse 0.0009 +- 0.0001 mag, second eclipse 0.0001 +- 0.0001 mag.
- **Second eclipse.** It comes 15 minutes before the half-way point in 2021, 21 in 2023 and 25 in 2025. The pair's own orbit is slightly elongated and turns; our orbit reproduces this.

## The orbit of the three stars

- **Model.** Three point masses under gravity, with the travel time of light. The eclipse shape comes from two round stars with the published radii (2.53 and 2.68 Suns), masses (2.56 and 2.74 Suns) and brightnesses. Twelve orbit parameters are free, with a constant for the velocities and one for the difference between main and second eclipse. Data: 59 eclipse times and tilts, 66 published pairs of velocities, four published tilts of 2022.
- **Result.** Times fit to 0.07 minutes (typical) and 0.19 (root mean square), tilts to 0.04 degrees, velocities to 0.7 km/s. The third star has 1.13 Suns, eccentricity 0.46, its orbit is tilted by 25 degrees against the pair's. All this agrees with the published values.
- **Outer period.** 144.04 days is the mean time between two closest approaches. The error of 0.1 days covers the range in which the misfit rises by about 10. At 142 days the times miss by 2.2 minutes and the misfit is 780 instead of 92. A second, separately written fit with its own photometry gives 144.04 as well, from three different starting orbits, and changing the masses of the pair by 2% moves it by less than 0.01 days. Without any model of the orbit: the curve of eclipse times of 2025, moved back by ten orbits, falls on the times of June 2021 for 143.9 +- 0.1 days per orbit, and misses them by 1.4 minutes for 142.01. TESS without any velocities, with the published shape of the outer orbit, gives the same period.
- **Against Gaia DR4.** Gaia fitted a fixed ellipse to 27 velocities between 2014 and 2020 and lists 143.611 +- 0.026 days. Our orbit turns by 1.3 degrees per year (the paper of 2023 expects 1.35), so its period depends on the definition: 143.8 days against the sky, 144.0 between closest approaches. A fixed ellipse fitted to 27 simulated velocities of our orbit (random dates in the same years, errors of 1 km/s) gives 143.86, two thirds of the trials between 143.66 and 144.02. Gaia's value lies 1.4 such errors lower; its listed error is small for 27 velocities.
- **How early the published orbit is.** Its paper does not print the time of closest approach. From its velocities, with 142.01 days, we find MJD 59793.2 +- 1.0 (August 2022); they have a gap from 12 June to 3 August 2022. Seven orbits of 142.01 days later is 22 April 2025, 12 days before the real passage on 4 May; the curve of eclipse times fits best if it is moved by 17 days. Hence "about two weeks".
- **Which star is hidden.** The published velocities say that the lighter star is behind at the main eclipse; the text of the paper says it is in front. We follow the velocities. For the depth this matters by 3%.

## SPHEREx

- 341 public images of August 2025 to September 2026. At 0.75 to 3.8 micrometres the star overloads its pixels or has too few clean images; detectors 5 (3.8 to 4.4) and 6 (4.4 to 5.0) are used, without any flagged pixel.
- The dimming is the distance from the star's own spectrum, fitted to its images outside the eclipses at neighbouring wavelengths. Each detector is compared only with itself.
- **Six visits in eclipse:** 0.145 to 0.249 mag. **30 visits outside:** at most 0.022, scatter 0.011. That the six dimmest of 36 visits are the six in eclipse has a chance of 1 in 1.9 million. The second method gives 0.16 to 0.29 mag against at most 0.11 (35 visits).
- **Other stars in the same images:** five red giants of similar brightness, -0.11 to +0.10 mag at the six visits, mean -0.005. They vary by themselves by 0.04 to 0.07.
- The errors of the seasonal depths (0.05) come from the difference between the two methods and from the scatter of the visits about the eclipse shape (0.03), not from the noise.
- Five of the six are second eclipses, one (March 2026) is a main eclipse. In TESS both were equally deep within 1% in June 2025.
- The eclipses were looked for at times predicted by TESS. It is a check at a known clock, not a blind detection.

## Next

| Main eclipse (MJD, at the Sun's position) | Delay, our orbit (min) | Delay, published orbit (min) |
|---|---|---|
| 61499.178 (4 April 2027) | 15.3 | 26.5 |
| 61518.060 (23 April 2027) | 16.8 | 26.7 |
| 61525.616 (30 April 2027) | 21.2 | 26.1 |
| 61533.170 (8 May 2027) | 24.3 | 25.5 |
| 61544.499 (19 May 2027) | 24.2 | 24.6 |

Our orbit: the delay grows by 9 minutes between 10 April and 10 May. Published orbit: nothing changes then, because its jump is over by early April.

Our orbit gives 0.60 mag for the start of 2030 and 0.64 for mid-2030 (published: 0.58 for 2030). It uses no data from before 2019, so for the end of the season the published value (about 2049) is the better one.

## What is not settled

- The depths of the two TESS reductions differ by 4 to 9%.
- The masses and sizes of the stars are the published ones; a new fit with the deeper eclipses could improve them.
- SPHEREx holds one to three eclipses per season and cannot show the growth.
- ATLAS was not used: at magnitude 8.6 the star is too bright for it.
