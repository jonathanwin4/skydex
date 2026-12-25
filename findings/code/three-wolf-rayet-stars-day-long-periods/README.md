# Three Wolf-Rayet stars with steady periods: data, method and limits

`verify.py` (standard library, a few seconds) recomputes the quoted numbers from the tables here.

## Tables

| File | Content |
|---|---|
| `light_curves.csv` | Brightness of the three stars, 1 = median. Gaia DR4: one value per pass. ZTF and ASAS-SN: one mean per night and field or camera (`set`). TESS: 2-hour means after removing slow drifts |
| `blind_search.csv` | Best period in each survey by itself, the runner-up, and the best of the shuffled data sets |
| `periods.csv` | Period from Gaia alone, from the other surveys alone, and from all together |
| `fits.csv` | Strength and timing of the main wave, for all data and season by season, with the strength at half, twice and 1.5 times its frequency |
| `double_period.csv` | What is left after removing the main wave: strongest remaining period, strength at twice the period |
| `tess_sectors.csv` | WR 48-8 in six TESS sectors: period found alone, strength, position of the signal |
| `neighbours_wr48-8.csv` | Gaia light curves of WR 48-8 and 54 neighbours within 61 arcsec, tested at 1.6444 d |
| `figure.py` | Draws the figure from `light_curves.csv` |
| `searches.json` | Log of the catalogue and literature searches |

## Method

- Times are BJD_TDB minus 2400000.5 (ZTF: heliocentric, good to a few seconds). Timing (`phase`) is counted from 58500.
- **Blind searches.** One sine wave at every frequency, periods from 0.17 (ASAS-SN g: 0.33) to 20 days, TESS up to 6.7 days. Shuffled sets keep the dates and mix the values (TESS: blocks of 6 hours). The best shuffled set is far below the real peak in every survey.
- **Joint period.** One sine wave with a common phase and a free strength in every survey: 1.64439, 4.0963 and 1.20024 d.
- **Double period.** The main wave and its first two overtones are removed, then the rest is searched from 0.7 to 33 days.
- **TESS.** 3 x 3 pixels around WR 48-8 from TESScut full-frame images, with the sky from the faintest fifth of the pixels. A curve with a knot every 3 days is fitted together with the wave. The position of the signal comes from fitting an image model to the strength of the wave in every pixel.

## Limits

- **WR 124-2.** ZTF covers only April to October 2020, 114 nights in the i band. By itself it prefers 1.2015 d only slightly to the daily alias at 0.5452 d (power 0.677 against 0.660). In Gaia nothing but 1.2002 d exceeds a power of 0.384 (1.2002 d: 0.824). The double period is seen by Gaia (5 standard errors); ZTF gives 2.4 standard errors with matching timing. After the main wave is removed, 2.40 d is only a little stronger in Gaia than 2.53 or 0.66 d (about nine tenths as strong), so this full cycle is less certain than the other two.
- **WR 123-3.** Fitted with one sine wave, Gaia alone gives 4.0966 d and ZTF alone 4.0959 d, 4 formal errors apart. Fitted with the full shape of the double cycle (four waves) they agree: 4.0965 ± 0.0001 and 4.0964 ± 0.0001 d. We quote 4.096 d. One ZTF night holds 498 exposures; nightly means keep it from dominating. ZTF by itself shows other weak signals as strong as the one at twice the period; at that one period it has 4 standard errors and the timing of Gaia within 0.05 cycles.
- **WR 48-8.** With Gaia's period alone, ASAS-SN g and TESS arrive 0.05 to 0.06 cycles early (2.5 to 3 standard errors); a slightly shorter common period removes this. Season by season the timing stays within 0.09 cycles, which is the noise of single ASAS-SN seasons.
- **Dilution.** Neighbours fill most of the light in TESS (21 arcsec pixels) and ASAS-SN, so the wave measures only 1.3 and 3 to 4% there instead of 14%. By Gaia's red magnitudes WR 48-8 should give 9% of the light in the 3 x 3 TESS pixels, which predicts 1.2%. For ASAS-SN the magnitudes predict a share of about 16% within 16 arcsec and so a wave of 2 to 2.5%, less than the 3 to 4% seen; the sky level is uncertain in this crowded field. The factors 10 and 4 in the figure are chosen to match Gaia, so the figure compares timing and shape, not depth.
- **TESS position.** The mean of six sectors lies 2.3 ± 0.9 arcsec west and 2.3 ± 1.1 arcsec south of WR 48-8. WR 48-9 lies 7.2 arcsec north. The sky coordinates of the images were not corrected.
- **TESS sector 100** has blank pixels at this position (no starlight) and is left out.
- **Colours.** Half amplitude of the main wave in % of the mean light: WR 48-8 BP 13.4 ± 0.6, G 14.0 ± 0.5, RP 14.0 ± 0.7; WR 123-3 G 12.5 ± 0.8, RP 13.0 ± 1.1, ZTF r 14.5 ± 1.0; WR 124-2 G 16.1 ± 0.8, RP 14.7 ± 2.2, ZTF i 15.2 ± 1.0. BP is too faint in the two reddened stars.
- **Orbit size.** Very rough, from Kepler's third law: for assumed total masses of 80, 40 and 30 Suns the two stars would be about 40, 60 and 23 solar radii apart in WR 48-8, WR 123-3 and WR 124-2. Massive stars of 10 to 20 solar radii nearly touch at 23 and 40, not at 60.
- **Flicker.** Errors assume independent measurements. The winds of Wolf-Rayet stars flicker, so real errors are somewhat larger. Redrawing whole groups of neighbouring measurements allows for this (not part of `verify.py`): the wave at twice the period then has about 15 (WR 48-8), 10 (WR 123-3) and 5 (WR 124-2) standard errors in Gaia, and 4.6 (WR 123-3) and 2 (WR 124-2) in ZTF.

## Credits

This work has made use of data from the European Space Agency (ESA) mission Gaia (https://www.cosmos.esa.int/gaia), processed by the Gaia Data Processing and Analysis Consortium (DPAC). ZTF is supported by the National Science Foundation and a collaboration including Caltech, IPAC and partner institutions; light curves from IRSA (Bellm et al. 2019, PASP 131, 018002; Masci et al. 2019, PASP 131, 018003). ASAS-SN Sky Patrol: Shappee et al. 2014, ApJ 788, 48; Kochanek et al. 2017, PASP 129, 104502; Shappee et al., in preparation (Sky Patrol V3). TESS full-frame images: NASA, through TESScut at MAST (Brasseur et al. 2019). This work used the SIMBAD database and the VizieR service of the CDS, Strasbourg, the VSX index of the AAVSO, and the Galactic Wolf-Rayet Catalogue of P. Crowther.
