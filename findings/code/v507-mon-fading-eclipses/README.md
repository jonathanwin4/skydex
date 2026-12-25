# V507 Mon: data, method and limits

`verify.py` (standard library, a few seconds) recomputes the quoted numbers from the tables here and writes `depth_per_season.csv`.

## Tables

| File | Content |
|---|---|
| `eclipse_points.csv` | Brightness within 4 hours of the main eclipse: ASAS-SN (V, g), ZTF (g, r, i), Gaia DR4 (one value per pass, mean of G, BP and RP). 1 = median brightness outside both eclipses, per camera and season (Gaia: per band, all years) |
| `tess_light_curves.csv` | TESS sectors 6, 33, 87 and 111 in electrons per second: V507 Mon (with the neighbour held at its mean brightness) and the star 21 arcsec away (measured with both free). Sectors 87 and 111 are averaged to 10 minutes |
| `depth_per_season.csv` | Light lost at mid-eclipse for every survey and season, written by `verify.py`. Seasons run from July to June |
| `comparison_stars.csv` | The same measurement, on the same clock, for eight stars in ASAS-SN, two in ZTF and four in Gaia (results only) |
| `plates.csv` | Magnitudes relative to the normal brightness on Hamburg plates (APPLAUSE DR4) and Harvard plates (DASCH DR7) |
| `searches.json` | Log of the catalogue and literature searches |

## Method

- Times are BJD_TDB minus 2400000.5 (for the plates good to about a minute). Period 1.0790220 d, middle of a main eclipse at 58204.22704.
- An eclipse is a smooth dip, depth x (1 - (h/H)^2)^1.5, with h the hours from its middle and 2H its full length. There is no star model.
- **Shared between surveys:** period, eclipse time and, for ASAS-SN, ZTF and Gaia, the length of 2.5 hours. Free in every survey and season: the depth and, except for Gaia, the normal brightness. With lengths of 2.0 and 2.8 hours the change per year stays the same within its error (`verify.py` prints it). ASAS-SN by itself and ZTF by itself also give the period: a blind search from 0.6 to 3.3 days puts 1.0790 d on top in both, far above the best of 5 and 22 sets with shuffled nights.
- **TESS:** the star, its neighbour and the field are fitted together in every image with the TESS image models. Between eclipses the light rises and falls by 1.3 to 1.4% either way once per orbit, as expected when the hot star lights up one side of the cool one. This is removed before the eclipse is fitted. Depth, length and centre are free in every sector. Errors come from leaving out one eclipse at a time. In sector 111, images that carry only quality flag 2048 are kept; their background is normal.
- **Gaia:** normal brightness from its 12 passes 1.5 to 4 hours from mid-eclipse.

## Limits

- **TESS scale.** The errors of the depths are scatter only. Without removing the rise and fall between eclipses the depths are 11.4, 9.3, 6.1 and 4.6% instead of 11.1, 9.0, 5.8 and 4.3%, and the lengths 2.42, 2.33, 2.14 and 1.93 hours instead of 2.35, 2.27, 2.05 and 1.81. With the same treatment, public light curves give for December 2018 10.5 to 10.7% (QLP), 10.5 to 10.9% (CDIPS) and 11.5 to 12.2% (TGLC), for December 2020 10.5 to 10.8% (QLP) and for December 2024 6.6 to 6.9% (QLP). So QLP shows almost no change from 2018 to 2020. The Sky Patrol TESS light curves show the 2020 eclipse 16% weaker than the 2018 one. QLP shows the fall to 2024; the others do not cover it. The eclipses shorten in QLP as well: 2.37 ± 0.02, 2.26 ± 0.02 and 2.06 ± 0.03 hours in December 2018, 2020 and 2024. Its rise and fall between eclipses is 15% larger in 2020 than in 2018 (1.57 against 1.36%), so its 2020 scale may be too high. We quote 4 to 5% for late 2026.
- **The neighbour** 21 arcsec away shows no eclipse. In sector 6 it seems to brighten by 2.1 ± 0.4% during the eclipses of V507 Mon, a leak between the two overlapping images; in the other sectors it changes by 0.5% or less.
- **ASAS-SN** blends V507 Mon with some light of its neighbours, so its depths may be somewhat too small in all seasons. It changed from the V to the g filter in 2018; the fading shows within the g data alone (-0.70 ± 0.09% per year), and in V alone only weakly (-0.8 ± 0.5). Seasons with few points are weak: 2026/27 rests on 5 points in 2 eclipses, and in such seasons two comparison stars also stray by about 3 standard errors.
- **ZTF:** the public light curve ends in October 2025.
- **Gaia** caught five passes within an hour of mid-eclipse: two in 2014/15, one in 2018/19, two in 2019/20.
- **Period.** Gaia DR4 lists 2.158 d, twice the true period, in its eclipsing-binary and binary-orbit tables. TESS excludes it: alternate main eclipses are equally deep within 3%, and a shallow second eclipse lies half-way between them. Two stars cannot make four eclipses per orbit. A likely reason for Gaia's value is that the depth changed while Gaia watched.
- **Eclipse times.** The TESS sectors fit one clock within 1.3 minutes by this measurement and within about 3 minutes by a second one from the bare pixels. Eclipses timed in December 2008, January 2009 and December 2010 (IBVS 5889, 5918 and 5960) come 1 ± 5, 6 ± 3 and 3 ± 1 minutes early.
- **Plates.** Eclipse depths, fitted with a dip of 3.2 hours: Hamburg 1948 to 1952 0.35 ± 0.06 mag, 1953 to 1964 0.58 ± 0.05 mag; Harvard 1940 to 1989 0.34 ± 0.09 mag, 1925 to 1939 0.10 ± 0.11 mag. Older plates give 0.45 ± 0.12 mag (Harvard 1888 to 1924) and 0.43 ± 0.13 mag (Hamburg 1929 to 1947), but each value rests on two plates near mid-eclipse. The 1925 to 1939 plates have 10 measurements within 0.8 hours of mid-eclipse and scatter hardly more than the later ones. An eclipse of 0.35 mag added to them comes back as 0.44 mag. The magnitude scale of the plates is uncertain, and they record blue light, in which the hot star counts for more, so the depths do not compare directly with today's.

## Cause

- **For a tipping orbit:** both eclipses became shallower, and the main one shorter. With two round stars on a circular orbit the tilt changed by 5 to 6.5 degrees since 2015, depending on the star sizes. The tilt itself is uncertain by several degrees. Published approximate elements give 76 degrees and a radius of 0.308 of the orbit for the larger star (Svechnikov and Kuznetsova 1990, repeated in Budding et al. 2004, A&A 417, 263).
- **Against added light:** it makes eclipses shallower, not shorter, and it would have lowered the rise and fall between eclipses to 39% as well. That kept 91% of its size.
- **Against a slowly turning oval orbit:** the second eclipse fades together with the main one and stays half-way between main eclipses within about 10 minutes.
- **Third star:** not shown. Gaia's position fit is poor (RUWE 1.66) and its image-shape number is high (ipd_gof_harmonic_amplitude 1.60), which can also mean a wide companion. Gaia DR4 lists no outer orbit, no acceleration and no resolved pair. As an estimate for circular orbits and the most favourable angle, a third star with 10 to 40% of the total mass would have to circle within about 100 to 200 days; it would shift the eclipse times by 0.6 to 4 minutes and the pair's average velocity by roughly 7 to 25 km/s, either way, if its orbit is seen nearly edge-on.
- A fast-spinning, flattened hot star could tip the orbit without a third star. This was not modelled.
- Harvard's plates of 1925 to 1939 may mean that the tilt varied before. We therefore give no date for how the fading goes on.
