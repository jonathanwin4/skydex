# Seven carbon white dwarfs: data, method and limits

`verify.py` (standard library, a few seconds) recomputes the quoted numbers from the tables here. With `--write` it also writes `results.csv`.

## Tables

| File | Content |
|---|---|
| `stars.csv` | The seven stars (group "seven"), WD 0318-074 ("weak") and seven others ("other"): positions (Gaia DR4, epoch 2017.5), spectral type, temperature and mass (Vincent et al. 2024), period used here, period in Gaia's tables, earlier reports, neighbours |
| `ztf_points_seven.csv`, `ztf_points_others.csv` | ZTF measurements of these 15 stars (`star_number` as in `stars.csv`). Time is MJD (TDB) at mid-exposure as seen from the Sun (see Times); brightness is the percentage above or below the median of its part (one part per ZTF field and quadrant); points more than 5 robust standard deviations out are removed |
| `results.csv` | Swing in g, r and i with errors, written by `verify.py` |
| `blind_search.csv` | Period search in each ZTF colour by itself |
| `sample.csv` | The 1,120 carbon white dwarfs considered and the period in Gaia DR4's `spurious_signal` table, which holds the strongest period of every star, real or not |
| `other_white_dwarfs.csv` | Swings in g and r of 155 other periodic white dwarfs, copied from Skydex white-dwarf-periodic-candidates-gaia-dr4-ztf-tess and its follow-up fainter-batch-g18-19 (stars confirmed there with ZTF, carbon white dwarfs of our sample removed). Those swings were measured with another method, and many of these stars are close binaries, so the comparison is rough |
| `searches.json` | Log of the catalogue and literature searches |

## Times

IRSA's `hjd` is the middle of the exposure as seen from the Sun (it equals `mjd` plus half the exposure plus the travel time of the light), and the times of the SNAD copy are the same as `hjd`. We use these and add only the step from UTC to TDB (69.2 s). Referred to the centre of the Solar System instead, they would differ by a few seconds, which does not matter here.

## Sample

- SIMBAD lists 1,138 objects with a carbon (DQ) white dwarf type, certain or not, and a Gaia number; 1,120 have a row in Gaia DR4.
- For 35 of them Gaia's table gives a chance probability below 1e-5. Of these, 17 are cool (BP-RP above 0.3), lie north of -30 degrees, have a period below ten days and are not classed as cataclysmic variables. This cut was written down after the ZTF data had been looked at; it describes the stars examined, it was not set in advance.
- LSR J0836+2432 is left out: its Gaia signal follows the scan direction (scan signal 29.8). The other 16 were looked at in ZTF.
- GALEX J011154.6-264523 has only 27 g and no usable r measurements. The remaining 15 are in `stars.csv`.
- The seven were then chosen because they show the pattern: a clear period in ZTF and a larger swing in g than in r. For the comparison with other white dwarfs use the 16: nine have g/r of 1.7 or more. The limit of 1.7 was set after looking at the seven. Two of these have large errors: Gaia DR4 5597759970724418688 (4.0 +- 2.2) and Gaia DR4 2968349960959782144 (2.2 +- 0.9). The first is the best candidate for an eighth star: g beats r by 3.7 sigma, but ZTF does not show the period in r.
- One star does the opposite: Gaia DR4 4263706531157421568 (uncertain carbon type) swings 1.8 +- 0.2% in g and 3.5 +- 0.2% in r.
- LP 618-6 (J1333+0016), a magnetic carbon white dwarf, stands with 977.18 minutes (16.29 hours) in the table `periods.csv` of Skydex magnetic-white-dwarf-periods-gaia-dr4-ztf-atlas (Haden Wasserbaech), from Gaia and ZTF. Our own value, 977.40 minutes, comes from ZTF alone and is poorly fixed: the two differ by 0.02%, but that adds up to almost one turn over the years of ZTF data, and the period there fits our r data better. At neither period do our data show a clearly larger swing in g, and that entry gives no larger swing in g either (0.022 mag in g, 0.028 in r).

## Period search

- Each colour by itself, from 0.05 to 24 cycles per day, one wave plus a level per field. The control is 200 copies with the measurements shuffled among the times. This breaks up slow drifts too, so it does not test for them; Gaia, which is not tied to nights, does.
- The strongest period is the listed one in both g and r for LP 217-47, J1300+3931, J0351+1937, J0832-0408 and J0703+0102. For J0906+4702 it is in r; in g a wave of 24.84 hours is slightly stronger. That is the lunar day, and it comes from moonlight, not from the star: around full Moon the faintest stars (J0906+4702 and J1300+3931, both near magnitude 20.4 in g) appear 10 to 20% too bright in g, probably because only upward noise passes the detection limit then. With the age of the Moon fitted as well, 40.4 hours is the strongest period in g too, and the g swings of J0906+4702 and J1300+3931 change by less than their errors (single wave: 8.3 to 8.6% and 18.2 to 17.5%). For J1835+6429 the listed period is in g and barely in i; in r half the period (6.96 hours) is slightly stronger.
- In i the listed period is the strongest only for LP 217-47 and, barely, J1835+6429.
- Daily aliases (one cycle per day away) are weaker than the listed period in every star, and Gaia gives the same period without a daily pattern.
- **Gaia J0351+1937.** Gaia's tables give 0.130392 d. In ZTF a wave at twice that is as strong as the one at Gaia's period (g 6.6%, r 3.1%, more than 10 sigma each), so the pattern repeats every 0.2607837 d. The Skydex follow-up fainter-batch-g18-19 already notes that the full period is twice the listed one. In the other six stars a wave at twice the period stays below 3 sigma.

## Swings

- Every colour of a star is fitted with the same curve (a wave at the period plus one at half of it) times its own swing. The swing is half the way from faintest to brightest. The curve is set by g and r, and by i only with 100 points or more. Errors treat each night as one block; they do not include the uncertainty of the curve itself.
- With a single wave instead, the g/r ratios are 1.95, 2.74, 1.90, 2.00 (at Gaia's 3.13 hours), 1.98, 1.77 and 7.2 in the order of the table.
- The i data of J0351+1937 are 28 points. Those of J0703+0102 are 57 points from two months in 2020. We draw nothing from either.
- J1835+6429: in r the wave at half the turn (0.38%) is as strong as the one at the turn (0.34%), unlike in g. With a curve of its own r swings by 0.63 +- 0.06% and g/r is 4.0 +- 0.4 instead of 7.2, so the ratio is 4 to 7. The wave at the turn is stronger in i than in r (3.7 sigma). Bands that only darken g and r would not do that by themselves.
- ZTF magnitudes are used as delivered, in ZTF's own bands. The patches below are computed for the same bands (479, 642 and 790 nm). In Pan-STARRS bands, whose r lies bluer, the r swings would come out larger by about a tenth of the difference between g and r, and the g/r ratios smaller; do not mix the two.
- Gaia by itself, roughly: for LP 217-47 the scatter in Gaia's blue band (BP) is 1.51 times the typical error, in the red band (RP) 1.04 times (`vari_summary`). That fits a larger swing in blue. The other six are too faint for this. Gaia's own light curves were not available on 2026-12-23 (the service did not respond).

## SDSS J0832-0408: carbon bands reported to vary (Myung 2026)

Woojae Myung published this star on 4 December 2026 (data and manuscript of a research note, doi:10.5281/zenodo.24815787, CC BY 4.0). All credit for its period outside Gaia's tables, its colours and its spectra belongs there.

- Period 0.30006703 +- 0.00000042 d from Gaia, ZTF and Pan-STARRS over 14.7 years. Ours, from ZTF alone, is 0.3000654 +- 0.0000008 d.
- From faintest to brightest 0.130 mag in g and 0.069 in r, with i nearly flat. As half swings that is 6.0 and 3.2%; we find 5.9 +- 0.4 and 3.0 +- 0.2.
- Eleven SDSS exposures of 2007 and one DESI spectrum of 2021 show the carbon bands varying by about 11%, deepest near the faintest phase. The note puts about 40% of the g swing down to the bands and the rest to changes in the blue continuum.
- We compared the twelve summed band strengths listed in the record (`sum_ew_localcont_A`) with the brightness that a curve through the ZTF g points of that record gives for the time of each spectrum. With the scatter between the spectra as the error, the bands change by 8.7 +- 4.2% over the full swing in g: the same sense and size as in the note, at about 2 sigma. The scatter is several times the listed errors. One spectrum was taken near maximum light (phase 0.16; the others lie between 0.65 and 0.91); without it the change is 4.3 +- 2.8%. More spectra near maximum light would settle it. The note also has a second measurement of the bands, used for its figure and its 11%. That one follows the brightness more closely (R squared 0.75, 6.5 sigma between the two extreme spectra) but is not listed spectrum by spectrum, so we could not test it.
- Whether the patch holds more carbon or is only cooler or magnetic is left open there, as here.

## What an ordinary patch would give

For black bodies between 5,500 and 7,000 K, a patch 1,000 K cooler gives a g/r ratio of 1.17 to 1.21 and a patch 1,000 K warmer 1.39 to 1.48. A small patch 6,000 K hotter gives 1.70 to 1.91. For LP 217-47 the measured g/i is 4.0 +- 0.5, against 2.6 for such a hot patch. Pure-helium model atmospheres (Montreal tables, log g = 8, moved to ZTF's bands) give almost the same: 1.20 to 1.22 for 1,000 K cooler, 1.38 to 1.49 for 1,000 K warmer, 1.71 to 2.04 for 6,000 K hotter. None of these contains carbon. In a carbon atmosphere the bands change with temperature too, so a warm or cool patch could also swing more in g than these numbers say; colours cannot tell more carbon from a change of temperature.

## Are the swings possible?

The bands of LP 217-47 overlap from 4,300 to 6,300 Angstrom (Vornanen et al. 2013), so they cover most of g and part of r. Against a black body of the listed temperature, tied to the i band, the average Pan-STARRS colours show 16% (J1835+6429) to about 50% (J1300+3931, J0906+4702) of the g light missing. For the measured g swings this loss must rise and fall by 7 to 19% of itself; for J1300+3931 it would go from about 41 to 59%. This is an estimate: the temperatures come from the same kind of colours. For SDSS J0832-0408 the loss of 25% would have to vary by 18% of itself either way if the bands did it all; Myung gives about 5 to 6% either way, which is a third of that; from the spectra themselves the note gets about 40%. That a patch richer in carbon molecules would show up as dimming was already modelled by Vornanen & Berdyugin (2012, A&A 544, L6), who found none in GJ 1117 and EGGR 78 and in the end thought such spots unlikely there.

## Types

- LP 217-47 (WD 1235+422): 2 to 3% circular polarization in 2010 to 2013 (Vornanen et al. 2013), who call it magnetic without a field strength and ask for better data. Its bands are strong and slightly shifted.
- J0906+4702 and J0832-0408 are listed as DQ by some catalogues and as peculiar DQ by others (Kepler et al. 2019). J1835+6429 is a peculiar DQ (Blouin & Dufour 2019, 6,754 K).
- J0351+1937 and J0703+0102 are typed from Gaia's own low-resolution spectra only (Vincent et al. 2024).
- WD 0318-074 is also in a list of 47 periodic white dwarfs (Flanagan 2026, doi:10.5281/zenodo.25340877): 10.954 hours, 8.2% in g and 5.5% in r. None of the seven is in that list.
- Masses of 0.58 to 0.86 suns (Vincent et al. 2024, from brightness and distance) leave no room for a second white dwarf of similar brightness. A faint companion is not excluded; velocities would tell.

## Neighbours

| Star | Nearest other Gaia DR4 star |
|---|---|
| LP 217-47 | 10.2 arcsec, G = 20.4 |
| SDSS J1300+3931 | none within 20 arcsec |
| SDSS J0906+4702 | 4.6 arcsec, G = 21.0, red |
| Gaia J0351+1937 | 16.9 arcsec, G = 18.6 |
| SDSS J0832-0408 | 10.4 arcsec, G = 15.4 |
| Gaia J0703+0102 | 5.6 arcsec, G = 19.9, red |
| SDSS J1835+6429 | none within 20 arcsec |

In Pan-STARRS r the neighbours of J0906+4702 and J0703+0102 have 19% and 17% of the star's light. If all of it fell on the star and none in g, g/r would rise by that much. ZTF fits stars separately at such distances, so the real effect is smaller.

## Acknowledgements

This work uses data from the European Space Agency mission Gaia, processed by the Gaia Data Processing and Analysis Consortium (DPAC). It is based on observations obtained with the Samuel Oschin 48-inch Telescope at the Palomar Observatory as part of the Zwicky Transient Facility project, supported by the National Science Foundation and a collaboration of partner institutions; ZTF light curves came from IRSA (LP 217-47, SDSS J0906+4702, LP 618-6) and the SNAD ZTF viewer (the others). It uses the SIMBAD database and VizieR catalogue service (CDS, Strasbourg; mirrors in South Africa and at the CfA), the International Variable Star Index (AAVSO), Pan-STARRS DR1, the synthetic white dwarf colours of the Montreal group (https://www.astro.umontreal.ca/~bergeron/CoolingModels) and NASA's Astrophysics Data System. Numbers from Myung (2026) and Flanagan (2026) are quoted from their Zenodo records, both CC BY 4.0.
