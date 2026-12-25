# AY Muscae: data, method and limits

`verify.py` (standard library, a few seconds) recomputes the quoted numbers from the tables here.

## Tables

| File | Content |
|---|---|
| `depth_per_era.csv` | Depth of both eclipses for every source and era |
| `tess_eclipses.csv` | Every eclipse time covered by TESS, 2019 to 2026: depth, middle and width. Three photometries: our own with apertures of 1.5 and 2.5 pixels, and the public light curves of the MIT Quick-Look Pipeline (QLP) |
| `tess_light_curve.csv` | Our photometry (1.5 pixels), 10-minute steps in 2026, 30-minute steps before |
| `tess_steady_binaries.csv` | The same growth measurement on four steady binaries within 1.5 degrees, sectors 99 and 100 |
| `spherex.csv` | SPHEREx detector 4 (2.4 to 3.9 micrometres), all clean images of AY Mus and two neighbour stars |
| `spherex_other_stars.csv` | A second, separate measurement of the same detector-4 images: mean dimming per visit with three or more clean images, for 25 other stars of similar infrared brightness (K 9.1 to 10.7) and for AY Mus |
| `plates.csv` | 3,394 Harvard plates (DASCH DR7), 1889 to 1989, after subtracting three neighbours (10.5 to 11.2 mag, 14 to 19 arcminutes away). 0 = median of the plate series in blocks of five years. Plates whose time is uncertain by more than 0.05 days are left out |
| `plate_binaries.csv` | Eclipse depths of eleven known binaries within 3.5 degrees, on the plates that also show AY Mus |
| `asas3.csv` | ASAS-3, quality A and B, 2000 to 2009 |
| `gaia_dr4_values.csv` | Values copied from the tables of Gaia DR4 |
| `searches.json` | Log of the catalogue and literature searches |

## The next eclipses

Clock of 2026 (middle of the fits with both apertures): eclipse 1 at MJD 61050.0728 + 3.205606 n, eclipse 2 at MJD 61051.6721 + 3.205606 n (Barycentric Dynamical Time; errors 0.0003 d and 0.00002 d per orbit). Middle of the eclipses in Universal Time at Earth, good to about 4 minutes; each lasts between four and five hours from start to end:

| Eclipse 1 | Eclipse 2 |
|---|---|
| 2026-12-28 16:33 | 2026-12-27 02:00 |
| 2027-01-04 02:25 | 2026-12-30 06:56 |
| 2027-01-07 07:21 | 2027-01-12 02:40 |
| 2027-01-20 03:04 | 2027-01-15 07:35 |
| 2027-01-23 08:00 | 2027-01-28 03:19 |
| 2027-01-26 12:56 | 2027-01-31 08:15 |

**Expected depth of eclipse 1 in February 2027:** 0.055 mag if the orbit has tipped steadily since the last flat TESS data of May 2023 (the hidden area of a grazing eclipse grows as the 1.5th power of the overlap; a later start gives a deeper eclipse), 0.064 mag if the growth inside the TESS sectors goes on in a straight line. SPHEREx already measured 0.056 mag in July 2026. Hence the quoted range of 0.05 to 0.1 mag. It is an estimate, not a model of the orbit.

## TESS

- **Same method for all sectors:** aperture photometry on the full-frame images, background from the faintest fifth of the pixels, a curved line through the hours before and after each expected eclipse. Neighbours add 0.7% of the star's light in the aperture of 1.5 pixels and 5 to 7% in the one of 2.5 pixels.
- **Times:** the time stamps of cut-out images are corrected for the light path at the middle of the image, not at the star. For this star that is wrong by +42 to +49 seconds in sector 99 and by -27 to -38 seconds in sector 100. Without the repair the period would come out 7 seconds too long. The repair is in the tables; the original image headers of the mission confirm it. The time stamps of the QLP light curves run away from the mission's from MJD 61070 on and are 2 minutes early at the end of sector 100. The eclipses of TU Muscae, a steady binary on the same detectors, keep time on the mission's clock. The middles in the rows "MIT" carry this error; the period uses only our own.
- **Quiet years:** with the clock free by 0.3 days the largest pair of dips is 0.0001 mag in each of 2019, 2021 and 2023; planted pairs of 0.0005 mag come back.
- **Which aperture:** eclipse 1 in sector 99 is 0.0317, 0.0296 and 0.0285 mag deep (1.5 pixels, 2.5 pixels, QLP), in sector 100 0.0350, 0.0310 and 0.0284. Neighbours' light makes eclipses look shallower, so the smallest aperture is quoted, with the spread as the error. A check without neighbours' light, which scales the light lost to the star's own image in the same pixels, gives 0.034 mag in sector 99 and 0.037 in sector 100. QLP shows no step between the two sectors, but it also makes four of five steady binaries 6 to 11% shallower in sector 100 than in sector 99, so nothing follows from that.
- **Growth:** because the step from sector 99 to 100 depends on the aperture, it is not used. Inside each sector camera, pixels and neighbours stay the same, and there both eclipses grow in all three photometries. Relative to the depth, the growth is +0.55 to +1.67 per year in our two apertures (8 values). Three steady binaries give -0.51 to +0.38 (20 values, 14 of them within 0.3). A fourth is too faint to tell (+0.5 +- 0.8 and +1.7 +- 1.9). So the growth is real, its rate is good to a factor of about two. The eclipses also last 1 to 3% longer in sector 100 than in sector 99, in all three photometries; the length does not depend on neighbours' light.
- **Place:** the centre of the lost light lies 0.8 arcseconds (sector 99) and 1.7 arcseconds (sector 100) from the star. Gaia lists stars 4.8, 8.5 and 10.7 arcseconds away, all 10 magnitudes fainter. A star would have to be within 3.7 magnitudes of AY Mus to take 0.035 mag of the light away even if it vanished completely; the nearest such star is the one at 52 arcseconds. The star of G = 12.1 at 52 arcseconds shows only light spilled over from AY Mus (0.002 and 0.009 mag); stars farther away show nothing (within 0.001 mag).
- **Low points off the clock** at MJD 61072.69 to 61072.88, 61092.62 to 61093.07 and 61093.54 to 61093.61 are artefacts: stray light at the end of sector 99, jitter of the spacecraft, and a step in pointing before the gap in sector 100. Neighbour stars change at the same moments.
- **The pair in the quiet years:** all six sectors of 2019, 2021 and 2023 show a wave of 0.001 mag that repeats twice per orbit and is dimmest at the times of the eclipses. A free search gives an orbit of 3.20 to 3.21 d in each sector.
- **Period:** 3.205602 +- 0.00002 d from 29 eclipses, scatter 0.7 minutes, second eclipse at 0.499 of the orbit (0.48 to 0.49 on the plates).

## SPHEREx

- All 490 public images of the place (June 2025 to August 2026) were cut out and measured in a circle of 3 pixels. The dimming is the distance from a smooth spectrum fitted to the star's own images outside the eclipses.
- **Only detector 4 is used.** At 0.75 to 1.65 micrometres (detectors 1 and 2) the star overloads the centre pixels in most images and scatters by 3%; detectors 3, 5 and 6 scatter by 1 to 3% and have no clean image near mid-eclipse except one of 1 July 2025 (0.02 +- 0.03 mag). For the record, detector 1 on 18 July 2026 gives 0.05 mag, in the same direction, with overloaded pixels.
- **18 July 2026, 04:25 to 04:32 UT:** dimmer by 0.052, 0.049, 0.064 and 0.059 mag in four images at 2.52, 2.59, 2.66 and 2.73 micrometres. Twelve variants (two apertures, six shapes of the spectrum) give 0.050 to 0.062 mag; compared directly with images at the same wavelength 0.046 to 0.075 mag. The scatter between other visits is 0.008 mag, the error is rounded up to 0.01.
- **Second measurement** (circle of 2 pixels, spectrum of the fourth degree): 0.054 mag, or 0.048 mag after subtracting the median of 25 other stars in the same images. None of the 296 visits to these stars with three or more clean images reaches 0.04 mag (faintest 0.033, scatter 0.009). So a dip like this by accident in a given visit has a chance below about 1%.
- **Against TESS:** at a constant depth of 0.035 mag the dip would be 2 standard errors too deep. The growth inside the TESS sectors predicts 0.04 to 0.05 mag for that moment. The colour does not explain a difference: both stars are hot, and the darker rim of the stars changes such a depth by only about 5% between red and infrared light (our estimate).
- **Not the detector:** the image of the same day, ten hours later and 114 pixels away, reads -0.005 mag. The neighbour stars read -0.005 and -0.013 mag in the images of the eclipse.
- **8 July 2025:** 0.030 +- 0.01 mag from three images, 27 minutes after mid-eclipse. Two of them carry a flag for an after-image of an earlier exposure. The second measurement gives 0.019 mag from four images, 0.021 to 0.029 against the other stars. A hint that the eclipses were back in summer 2025.
- The eclipse of 5 July 2026 was observed 1.1 hours after its middle, when half the depth is left, only with detectors 2 (overloaded) and 5 (0.01 +- 0.015 mag); it decides nothing.
- The measurement was made at a time predicted by TESS. It is a check at a known clock, not a blind detection.

## Harvard plates

- **Period without help:** 3.20556 d gives by far the best fit to the plates of 1900 to 1942 among all periods from 3.2050 to 3.2062 d. The published epoch of 1931 (JD 2426473.483) falls on our main eclipse within about half an hour.
- **Neighbours alone** on the same clock: within 0.04 mag of zero in the four eras of the entry's table. The same dip fitted at places without an eclipse scatters by 0.02 to 0.08 mag, about as much as the quoted errors.
- **With no cut at all:** of the plates in the inner half of the two eclipses 46 and 43% are more than 0.3 mag faint in 1900 to 1924, 50 and 27% in 1924 to 1936, 25 and 5% in 1936 to mid-1942, but 2 and 4% from mid-1942 to 1956. Outside the eclipses it is 6 to 8%.
- **Not blending:** the camera series "am" has equally wide star images (100 and 95 arcseconds) in 1936-1942 and 1942-1956. It shows 0.21 +- 0.02 and 0.17 +- 0.03 mag up to mid-1942, 0.05 +- 0.05 and 0.04 +- 0.03 after. Eclipses of 0.20 and 0.15 mag planted in the plates of 1942 to 1950 come back as 0.25 +- 0.03 and 0.18 +- 0.02.
- **The end:** eclipse 1 is down to 0.13 to 0.16 mag in 1941 and 1942. Eclipse 2 may have lingered until 1944 (0.20 +- 0.12 mag from four eclipses, mid-1942 to 1943). From 1944 to 1950 at most about 0.1 mag for each.
- **Any clock:** with period and start free, the plates of mid-1942 to 1950 give at best a pair of 0.13 mag, far weaker than the real one of 1936 to 1942 (score 10 against 86).
- **Steady binaries on the same plates:** depth after against before mid-1942 has a middle value of 0.95 (0.65 to 1.29). For example ASAS J112613-6210.2: 0.41, 0.41 and 0.39 mag in 1900-1924, 1924-1942 and 1942-1956; V0350 Cen (3.217 d, 10.4 mag): 0.45, 0.38 and 0.42.
- 1889 to 1900: 0.23 +- 0.07 mag for eclipse 1 from four eclipses, so they were probably there already.

## Published measurements

- IBVS 885 (Söderhjelm 1974): two equal eclipses of about 0.3 mag on photographs of 1924 to 1931, the second at 0.48 of the orbit; in January 1973 nothing deeper than 0.02 mag with ESO's 50-cm telescope, possibly a trace of the main eclipse. He estimated 100 to 900 days for the orbit of a third star.
- Schaefer 1981 (PASP 93, 225): on Harvard plates the star eclipsed with the published period from 1897 to 1943. He measured 14 plates near mid-eclipse (1900 to 1941): 0.2 to 0.4 mag, on average 0.33 +- 0.04 mag in the early 1900s. His plates come from the same archive as ours, so the two are not independent.
- ASAS-3, 2000 to 2009: the deepest pair of dips at any phase is 0.008 mag; planted pairs of 0.02 mag are always found again, of 0.015 mag in 9 of 10 cases.

## What is not settled

- **Which eclipse is which.** With one constant period the present eclipse 2 would fall on the main eclipse of the plates (period 3.20559 d, within the error of the period of 2026). A change of the period by a few seconds in the years between would undo this, so it is not claimed. The numbers 1 and 2 are set anew for 2026: 1 is the deeper one.
- **The cause.** A third star that tips the orbit is the usual explanation. The curved path in Gaia DR4 (acceleration 0.08 milliarcseconds per year squared, 15.8 sigma) needs a companion with an orbit of years or more; a body that tips the pair within a century should have a shorter orbit, so these could be two different bodies.
- **Length of the cycle:** visible for at least 40 years, gone for about 80. A steady swing therefore lasts more than about 120 years. We give no model.
