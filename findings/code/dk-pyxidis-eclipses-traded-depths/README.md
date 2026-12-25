# DK Pyxidis: data, method and limits

`verify.py` (standard library, a few seconds) recomputes the depths from the tables here and writes `depths.csv`. `orbit_model.py` (numpy) holds the turning orbit; `python3 orbit_model.py 1991.25 2050` prints the depths for any year.

## Which eclipse is which

"First" is the eclipse that is deeper today, "second" the other one. The second comes 1.81 days before a first eclipse and 4.37 days after the one before. In between, on the short side, the stars pass closest to each other and the pair brightens by about 0.02 mag. IBVS 5681, GCVS and VSX count the other way round: their main eclipse (JD 2448112.955) is our second one.

## Next eclipses, January 2027 (UTC, for an observer on Earth)

- First eclipse (about 0.08 mag), middle: Jan 5 07:29, Jan 11 11:44, Jan 17 16:00, Jan 23 20:19, Jan 30 00:33.
- Second eclipse (about 0.04 mag), middle: Jan 3 12:00, Jan 9 16:19, Jan 15 20:34, Jan 22 00:49, Jan 28 05:08.
- They last about 9 hours. Allow 10 minutes for the times. Magnitude 7.9, right ascension 08 33 24, declination -34 38 55.

## Tables

| File | Content |
|---|---|
| `hipparcos.csv` | All 159 Hipparcos measurements, 1989.9 to 1993.2, with flags. `shape_first` and `shape_second` give the expected form of each eclipse (1 = middle) from the orbit fitted to TESS. `part` says how `verify.py` uses a point; points between the two eclipses on the short side are left out because of the brightening there |
| `asas3.csv` | ASAS-3, V filter, widest aperture, grades A and B, 2000.9 to 2009.9. `dimming_mag`: 0 = median outside both eclipses in the same data set |
| `gaia.csv` | Gaia DR4 epoch photometry, G, 137 transits, with the depth the TESS orbit predicts for each |
| `tess_eclipses.csv` | 71 single eclipses: depth, width, middle, and minutes from the orbit model |
| `tess.csv` | TESS within 10 hours of each eclipse, 20-minute averages, after subtraction of the light level around the eclipse |
| `depths.csv` | Written by `verify.py` |
| `model_depths.csv` | Depths from the turning orbit, 1900 to 2300; errors from redrawing the TESS eclipses |
| `plate_response.csv` | Eleven known binaries of V = 6.5 to 8.8 on Harvard plates |
| `searches.json` | Log of the searches |

## Hipparcos

- Second eclipse: 0.080 ± 0.008, 0.078 ± 0.010 and 0.110 ± 0.015 mag below normal, 1.2 and 0.8 hours before and 1.3 hours after the middle of the eclipse of 9 August 1990. All three have quality flag 0.
- First eclipse: 12 points in four eclipses, 0.007 to 0.054 mag below normal, all but one with flag 0.
- Outside both eclipses: 106 points, the faintest 0.035 mag below normal. Of 51 sets of three points in a row, the best has all three fainter than normal by only 0.007 mag. The star itself does not make a dip of 0.08 mag.
- Blind search: a dip of the same width tried at every place of the 6.18-day cycle is strongest at the second eclipse and next strongest at the first (`verify.py`). In 600 trials with shuffled brightness no place reaches the strength of the second eclipse.
- The errors in the entry include the slow flicker of the star (0.009 mag from one visit to the next), counted once per eclipse.
- The TESS orbit, unchanged, fits the 131 points used with chi-square 145; free depths give 144, today's order of depths 353, no eclipses 347.
- Tycho, the second detector on the same satellite, gives 0.04 ± 0.04 (blue) and 0.14 ± 0.06 (yellow) for the second eclipse, -0.01 ± 0.02 and -0.03 ± 0.03 for the first. The sense is the same, but it decides nothing alone.

## ASAS-3

- The star is near the bright limit of ASAS-3. All five apertures give a deeper second eclipse: 0.044 to 0.055 mag for the first, 0.089 to 0.106 for the second.
- The same fit at 66 other places of the orbit scatters by 0.0055 mag and never exceeds 0.006, so the error is taken as 0.006.
- The 14 and 8 points within one hour of the middle give 0.058 and 0.088 mag without the rest of the eclipse.
- 2000-2004 alone: 0.053 and 0.090 mag; 2005-2009 alone: 0.056 and 0.089. ASAS-3 alone does not show the change.

## TESS

- Own photometry of the raw pixels, aperture radius 2.5 pixels, no trend removed. Each eclipse is fitted with a bell on a parabola through the light within 10 hours. Apertures of 1.6 and 3.6 pixels give the same depths within 0.0015 mag, a shorter baseline moves the 1991 prediction by 0.001 mag.
- Errors come from the scatter of single eclipses (0.001 to 0.003 mag, from the flicker), but are never set below 0.001 mag.
- TESS-SPOC light curves (sectors 61 and 62) agree within 0.001 mag. QLP light curves (seven sectors) give all depths 9 to 11% larger, with the same change, and TGLC (sector 8) gives 13%; they subtract more light as belonging to neighbours. Such a factor is nearly the same for both eclipses and all dates and cannot swap them. With 9% larger depths the orbit gives 0.034 and 0.101 mag for 1991, and 0.055 and 0.080 for 2005.
- The two eclipses keep different clocks, as a turning axis demands: 6.178474 ± 0.000002 d for the first and 6.178444 ± 0.000003 d for the second.
- The first eclipse stays 9.4 to 9.5 hours wide, the second shrinks from 9.1 to 8.9 hours.

## The orbit

- Fitted to the 71 TESS eclipses only: mean period 6.178423 ± 0.000002 d, eccentricity 0.325, axis turning by 0.72 ± 0.04 degrees a year, tilt 74.7 degrees, both radii together 0.30 of the mean distance, nearly equal brightness per area (0.97 ± 0.03). Errors from 200 redraws of the eclipses.
- The sizes of the two stars are assumed equal; ratios of 0.7 to 1.5 and other limb darkening change the turn by at most 0.03 degrees a year. With all telescopes in the fit it is 0.76 ± 0.04.
- A tilt that is allowed to drift comes out at -0.0105 ± 0.0028 degrees a year with all telescopes, mainly because ASAS-3 shows the second eclipse so deep. TESS alone cannot decide: -0.005 ± 0.003 here, and -0.001 to -0.010 (± 0.003 to 0.006) depending on how the light under each eclipse is drawn. If every sector may have its own scale of depths, TESS alone gives -0.008 ± 0.009.
- The dates of 1960, the 2060s, "after 2200" and 2260 hold for a fixed tilt. With a steady drift of -0.01 degrees a year the first eclipse appeared around 1955, the second vanishes around 2060, returns around 2235, and the depths trade back around 2250. The order in 1991, 2005 and today stays the same in every case.
- The brightening at closest approach, the reflection effect and the oval shape of the stars are not in the model; the parabola under each eclipse absorbs them.
- **Earlier measurement of the turn:** Zasche et al. 2018 (A&A 619, A85; arXiv:1811.08471) used twelve eclipse times of 1991 to 2009 from Hipparcos and ASAS. They give one round in 401 ± 97 years (0.90 ± 0.22 degrees a year), eccentricity 0.327 ± 0.011 and tilt 78.4 ± 0.7 degrees. Rate, eccentricity and the direction of the axis (182 ± 7 degrees in 2004, ours 173) agree with our orbit. The tilt differs from our 74.7 because they find two stars of unequal size (0.159 and 0.085 of the mean distance), while we assume equal ones (0.150). They do not mention the depths, but with a fixed tilt their orbit implies the swap: about 0.04 and 0.09 mag for the first and second eclipse in 1991, 0.09 and 0.035 in 2026, equal around 2008 (2000 to 2015 within the error of their axis).
- **Expected speed (estimate):** two stars of 7.5 solar masses in 6.178 days are 35 solar radii apart, so each has 5.2 solar radii. At 20,500 K (Gaia DR4) and 1,300 pc that gives the observed brightness. Relativity turns the axis by 0.07 degrees a year; tides add 0.35 to 0.85, for an inner structure constant log k2 of -2.2 to -2.5 (usual for B stars that have used part of their hydrogen) and rotation between orbital speed and the speed at closest approach.

## Gaia DR4

- First eclipse: 11 transits in the 2015 to 2019 seasons, 1.08 ± 0.04 times the depth expected from TESS. Second eclipse: two transits at its edge, which cannot test the depth of 2014.
- Parallax 0.72 ± 0.01 mas, RUWE 1.01. Not in the DR4 table of eclipsing binaries, nor in the tables of orbits and accelerations. DR3 lists it as an eclipsing binary with a wrong period (1.58 d).

## Harvard plates

The orbit asks for a single eclipse of 0.15 to 0.17 mag before 1955. At its predicted times, 49 usable plates of 1889 to 1955 give 0.01 ± 0.02 mag. That is no contradiction: stars this bright are overexposed. The eclipses of eleven known binaries of similar brightness come out at 0.08 to 0.81 of their true depth, middle value 0.23, so 0.03 to 0.04 mag are expected.
