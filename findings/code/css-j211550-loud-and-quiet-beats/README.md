# CSS J211550.4+105257: files

`python3 verify.py` recomputes the quoted numbers in under a minute (standard library only), compares them with the tables and with the text of the entry, and stops with an error if one differs. "Swing" means the full height of the main wave of a beat. "Loud" is the beat of 0.5228 days, "quiet" the one of 0.5197 days, "third" the weak wave near 0.5253 days.

- `atlas.csv`: 5,518 images from Hawaii, Chile and South Africa (series HKO, MLO, CHL, STH), cyan (c) and orange (o), 2015 to 2026. A star profile taken from bright stars of the same image is fitted to the star; steady neighbours give the zero point. Magnitudes relative to the median per site and filter.
- `atlas_neighbours.csv`: two steady stars measured the same way (28 = Gaia DR3 1744774423268259584, G 17.07; 26 = Gaia DR3 1744773568569805568, G 16.90).
- `ztf.csv`: 1,238 measurements in green (zg), red (zr) and infrared (zi) light, April 2018 to September 2025, from the SNAD copy of the ZTF light curves. The 98 infrared ones are not used.
- `gaia_dr4.csv`: 62 visits from the epoch photometry of Gaia DR4 (G). `catalina.csv`: 360 unfiltered measurements, 2005 to 2013.
- `ps1.csv`: 70 Pan-STARRS DR2 detections in five filters, 37 nights, 2009 to 2014. `ptf.csv`: 39 measurements in 22 nights of 2010 and 2011 (series 1 green, 2 red).
- `seasons.csv`, `trio.csv`, `steady.csv`, `gap.csv`, `neighbours_fit.csv`: made by `measure.py` (numpy).
- `make_figure.py`: draws the figure (numpy, matplotlib, pillow). `searches.json`: catalogues and papers searched.

All times are modified Julian dates corrected to the Sun.

## How the beats are measured

One fit per telescope and season: loud beat with up to three overtones, quiet beat with one, the third wave, two sum waves and one zero point per filter and site; with fewer than 200 points a shorter list, with fewer than 75 no third wave (column `waves`). Every period is open within 1.9095 to 1.9170, 1.9205 to 1.9290 and 1.8985 to 1.9075 per day; over more than one season the quiet beat is held within 1.9226 to 1.9285, which keeps out its yearly echoes. A season runs from the end of February to the end of the next.

Swings are given for green light: red of ZTF times 1.40, orange of ATLAS times 1.50, cyan times 1.15. These factors come from ZTF and ATLAS light of the same seasons, loud and quiet, and are good to about 5 per cent (10 per cent in the quiet season of 2018, where they agree with the others). Red and green light of ZTF show the change separately. Factors for Pan-STARRS and PTF are typical values for RR Lyrae stars. Catalina and Gaia are left as measured, so their swings are not directly comparable with the rest. The factors set a common scale; the change within each survey does not depend on them.

Errors: 200 artificial stars per season with the fitted waves and the leftovers of the real light, sign drawn night by night, fitted again. The chance level (`chance95_of_weaker`) is what a star without the weaker beat shows in 95 per cent of trials. Uncertainty of the colour factors is not included.

## Two states

- **Blind.** With one wave and no period assumed, ZTF alone finds 0.5198 days in 2018 and 0.523 days in 2020, ATLAS alone 0.5196 to 0.5197 days in 2016, 2017 and 2018 and 0.5226 to 0.5229 days in every season since 2019. Catalina finds 0.51973 days in 2005 to 2008 and 0.5226 days afterwards, PTF and Pan-STARRS 0.5226 days, Gaia 0.51973 days in 2016 to 2018. In ZTF's thin season of 2019 the strongest single wave is a daily echo of the loud beat (0.3431 days).
- **The takeover was gradual.** In ATLAS the loud beat has 0.04 and 0.02 mag in 2016 and 2017 (noise), 0.13 in 2018, 0.48 in 2019, 0.90 in 2020; the quiet one falls from 0.63 to 0.20 mag.
- **The loud beat drifts** slowly: 0.52285 days in 2020, 0.52256 days in 2026; 0.5226 days in 2009 to 2014.
- **Since 2023** it has weakened, in ATLAS from 0.95 to 0.80 mag in 2026, in ZTF from 0.97 (2022 to 2024) to 0.84 mag in 2025. The value of 2026 rests on ATLAS alone. The quiet beat has grown again from 0.10 mag in 2024 to 0.26 mag in 2026 (ATLAS).

## Could it be something else?

- **The dates.** The two frequencies differ by 0.0110 per day (91 days), close to four per year, so the real dates were tested. Artificial stars that stay loud (0.90, 0.18 and 0.06 mag in the three waves) were put on the dates of the quiet seasons, and stars that stay quiet (0.05, 0.42 and 0.11 mag) on those of the loud ones, with random phases and slightly different periods. On the dates of ZTF and ATLAS the wrong beat never leads in 3,200 trials. A steady Blazhko star therefore does not fake the change. In Catalina, PTF, Pan-STARRS and Gaia it leads in 3 of 1,200 trials, never as clearly as in the real star (`steady.csv`).
- **The photometry.** Two neighbours of similar brightness show at most 0.022 mag at either beat in 2017 to 2026. In 2016, with 122 images from one site, noise reaches 0.08 mag.
- **Another star.** The nearest Gaia source is 3.0 arcseconds away and has G 20.2 (Gaia DR3 1744774663787929984), a twentieth of the light; even if it vanished completely the sum would change by 0.05 mag. The only other one within 15 arcseconds is 5.9 arcseconds away and has G 21.1. Two pulsating stars closer than Gaia can separate would have to trade strength at the same time, twice.
- **Two radial modes** in one star are excluded: the periods differ by 0.6 per cent, those of the two lowest radial modes by about 26 per cent. A second mode would have to be non-radial (such a model for the Blazhko effect: arXiv:1408.0263).

## One modulated beat?

`trio.csv` lists the three waves near two per day. In both quiet phases, eleven years apart, the outer two have the same frequencies: 1.92406 and 1.90365 per day in Catalina, 1.92406 and 1.90354 in ATLAS (errors 0.00002 to 0.0001). In both cases none of 200 other places of the spectrum holds a stronger wave than the third one. Their middle, 1.9138 to 1.9139 per day (0.5225 days), is close to the loud beat, which wanders between 1.9126 and 1.9137. In 2018, the only quiet season in which all three stand out (ZTF and ATLAS together), the distances are 0.0110 and 0.0098 +/- 0.0007 per day.

That is the pattern of the Blazhko effect: a main wave and side waves at equal distances. Half the distance of the outer waves gives a modulation of 98 days in both quiet phases. In the loud state the side waves stay, weaker, and move outwards: 86 to 92 days in 2020, 75 to 77 days in 2024, 73 to 79 days in 2025. Read this way, the star has one beat; in the quiet years its main wave drops out of the average light and the faster side wave leads. The light then runs through a whole extra beat every 98 days.

What speaks against a certain verdict: the distances are equal only within about 15 per cent, the third wave is weak, and in the loud state it stands out clearly in only some seasons. Two waves of nearly equal period in one star look the same in many respects (arXiv:2609.30881 compares the patterns). The entry therefore claims a change of the leading period, which holds in both readings.

For comparison: in 731 Blazhko stars of the Large Magellanic Cloud the stronger side wave typically has 0.15 of the main wave's strength; the extreme case named there has 0.55 (arXiv:astro-ph/0308019, section 4). The Blazhko effect is known to come and go within years (arXiv:1909.02248, arXiv:2504.05434). RR Lyrae itself alternates between periods of 0.56680 and 0.56687 days (arXiv:1405.3854, tables of its periods).

## What the data leave open

- The first quiet state rests on Catalina alone, 148 measurements in 37 nights.
- The return to quiet was not seen. Catalina last shows the loud state in October 2013; the 22 Pan-STARRS points of 2013 and 2014 fit the loud beat better as a whole, but the four nights of 2014 alone decide nothing. 42 ATLAS images of autumn 2015 fit the quiet beat better; no artificial loud star on these dates does so as clearly (300 trials, `gap.csv`).
- The first turn falls in the summer pause of 2008 or in the season after it, when Catalina measures 0.63 and 0.41 mag.
- TESS images were not examined.
