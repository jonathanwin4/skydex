# V542 Lyrae: data, method and limits

`verify.py` (standard library, a few seconds) recomputes the quoted numbers from the tables here. `eclipse_model.py` (numpy) holds the model.

| File | Content |
|---|---|
| `depths.csv` | Depth of both eclipses per date and telescope |
| `hipparcos.csv` | All 128 Hipparcos measurements with their flags. The 123 with flag 0, 1 or 2 are used; for these the table adds the place in the orbit, the orbital wave seen by TESS, the shapes of both eclipses and two predictions |
| `tess_eclipses.csv` | Depth, middle and length of both eclipses in eight TESS sectors, from corrected and raw flux, and odd and even eclipses apart |
| `tess_profiles.csv` | Mean course of both eclipses in 6-minute steps, with the model |
| `turning_orbit_model.csv` | Depths expected from the turning orbit, 1950 to 2100. Low and high: other assumptions on limb darkening |

## TESS

Official 2-minute light curves (SPOC) of sectors 14, 26, 40, 41, 53, 54, 80 and 81. Neighbours add less than 1% of light in every sector. Outside the eclipses the star varies by a few thousandths of a magnitude: a wave with the orbit (its oval shape and mutual heating) and pulsations near 1.03 and 1.07 cycles a day. Both were fitted outside the eclipses and removed. The scatter of single eclipses then falls from about 0.001 to about 0.0003 mag. The listed errors come from that scatter; between raw and corrected flux and between neighbouring sectors the depths differ by up to 0.0004 mag, so we quote 0.0003 mag.

Without removing the pulsations the depths are 0.0521 and 0.0205 mag (2019) and 0.0460 and 0.0247 mag (2024): the same change. Our own photometry of the full-frame images with two sizes of masks that follow the star's saturated image gives the same within 0.002 mag in every sector (2019: 0.0517 and 0.0203; 2024: 0.0458 and 0.0245). Larger masks take in neighbours and give shallower eclipses, with the same trend.

Stray light can't cause the change: it would make both eclipses shallower by the same share, but one shrinks while the other grows, and their lengths change in opposite directions too.

## Period

VSX lists 5.823 days, twice the true value. In that time TESS sees two main and two second eclipses; two stars can make only two eclipses per orbit. Odd and even eclipses agree within 0.0005 mag, and Hipparcos saw main eclipses of equal depth in odd and even orbits.

## Hipparcos

Ten measurements in five eclipses lie in the deeper half of the main eclipse. The turning orbit puts the second eclipse at 0.436 of an orbit after the main one in 1991 (0.393 in 2024). Seven measurements in two eclipses lie inside it there, four of them in its deeper half, none within half an hour of its middle. The largest gap in the Hipparcos data near there, 0.37 to 0.40, would only matter if the orbit had not turned.

With a free orbital wave the main eclipse comes out at 0.075 to 0.080 mag, with a local level at 0.081 to 0.085 mag. Tried on TESS data cut to the times of Hipparcos, these ways scatter by 0.003 mag and, once corrected for their bias, put the depth of 1991 between 0.076 and 0.086 mag; we quote 0.083 ± 0.005. The same ways give 0.001 to 0.011 mag for the second eclipse; we quote 0.000 ± 0.008. With a free orbital wave, a second eclipse as deep as in 2022 fits only slightly worse (chi-square higher by about 4), so Hipparcos alone is a weak witness for the second eclipse. Hipparcos and TESS see slightly different colours, which can change the depths by a few thousandths of a magnitude.

Tycho, the second detector on the same satellite, shows the main eclipse in blue (0.10 ± 0.01 mag) and yellow light (0.08 ± 0.01 mag). It is too coarse for the second one.

## Turning orbit

The model has two round stars, one eccentricity (0.162), a fixed tilt (74 degrees) and a long axis that turns steadily. TESS alone gives a turn of 1.67 degrees a year. With the rate held at other values, both TESS and Hipparcos fit best at 1.6 to 1.7; 1.5 and 1.8 fit clearly worse, but the simple model leaves small errors of its own, so the rate may be off by about 0.2. A free change of the tilt is not needed: the fit gives 0.007 degrees a year, about 0.2 degrees since 1991.

A turn like this follows from the tides and the spin of two such stars: with 4.2 and 1.7 solar masses and radii of 3.6 and 1.7 suns it needs an internal structure constant of 0.003 to 0.006, usual for a star of this type. No third star is needed.

The published orbit (Gorza 1971) gives an eccentricity of 0.17 and an angle of 92.5 degrees, the angle that the model reaches around 1971 (1965 to 1975 for rates of 1.5 to 1.8). We could not read the paper itself, and SB9 lists a periastron time in June 1948. The catalogue of eccentric eclipsing binaries (Bulut & Demircan 2007, after Monet 1980) helps: it lists an angle of 15 ± 3 degrees for January 1941 and one lap in 137 ± 2 years. That law reaches 92.5 degrees in mid-1970, so the angle of the 1971 orbit very probably belongs to about 1970.

The listed orbit and ours agree on where the stars stood in 1941 (mean longitude within 1 degree) and on the long-term period (2.91154 days). They disagree on the rate. At 2.6 degrees a year both TESS and Hipparcos fit clearly worse, and the axis would stand at 228 degrees in 2022, where TESS gives 177. Our steady turn gives about 42 to 46 degrees for 1941 instead of 15. We can't explain this gap; the papers of 1950 to 1980 were not read. An angle of 92.5 degrees in 1948 instead of 1970 would need about 1.15 degrees a year, which also fits TESS and Hipparcos clearly worse.

## Harvard plates

The star is far too bright for most plates and comes out about 1.8 mag too faint. The steadiest series (1,640 plates, 1901 to 1958) shows no eclipse at the expected times: -0.1 ± 0.3 times the expected depth. We tested what such plates can show on two eclipsing binaries of the same brightness: WW Aurigae (V = 5.8, eclipses near 0.6 mag) shows 0.15 ± 0.07 of its true depth, AR Aurigae (V = 6.1, near 0.7 mag) 0.05 ± 0.06. For V542 Lyrae about 0.01 mag would be left, far below the noise, so we draw no conclusion.

## Not reached

Gaia DR4 lists the star as variable, but not as an eclipsing binary, and with no orbit and no companion; its single measurements could not be downloaded on 2026-12-23 (server error). KWS was under maintenance.
