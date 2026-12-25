---
id: carbon-white-dwarfs-turning-in-colour
name: "Seven cool carbon white dwarfs that swing most in blue-green light"
batch_count: 7
short_description: "Gaia and ZTF independently detected regular swings in seven carbon white dwarfs; ZTF sees them strongest in blue-green."
claim: "Gaia DR4 lists a period for seven cool white dwarfs with carbon in their atmospheres, and ZTF independently finds the same periods in its own data (7.2 to 40 hours; for one star 6.3 hours, twice Gaia's value). In ZTF all seven swing more in g than in r, six of them 1.8 to 2.7 times as much and the seventh 4 to 7 times; carbon-rich patches turning in and out of view would explain it. Four were already listed or published with a period and a larger swing in g, and for one of them, SDSS J0832-0408, a note of December 2026 (doi:10.5281/zenodo.24815787) reports from spectra that the carbon bands deepen as the star fades; for the other six that reading rests on colours alone."
claim_type: measurement
kind: carbon white dwarfs with colour-dependent rotation signals
uat:
  - DQ stars
  - Stellar rotation
  - Starspots
moving: false
discoverer: "Josh Ludan (@JMRLudan), with AI agents (Claude)"
discovered_date: "2026-12-23"
viewer: figure
images:
  cutout: null
  fov_arcsec: 60
  survey: ps1
  figure: "findings/assets/carbon-white-dwarfs-turning-in-colour/figure.webp"
  figure_caption: "ZTF brightness averaged in ten steps per turn and shown twice; lines are fits. Near-infrared light is left out for Gaia J0351+1937 and Gaia J0703+0102, which have fewer than 60 points. Last panel: swing in g divided by swing in r. For J1835+6429 it is 4 to 7, depending on the curve fitted. The grey band is what a plain patch 1,000 K warmer or cooler than the star would give."
coords:
  ra_deg: 189.465349
  dec_deg: 41.941882
  epoch_mjd: null
identifiers:
  - "LP 217-47"
  - "WD 1235+422"
  - "LHS 5222"
  - "NLTT 31347"
  - "WDJ123752.23+415624.69"
  - "Gaia DR4 1534384148897669248"
  - "Gaia DR3 1534384148897669248"
  - "TIC 148719841"
  - "2MASS J12375226+4156245"
  - "SDSS J123752.12+415625.8"
  - "ZTFJ123751.66+415631.0"
  - "SDSS J130031.93+393119.2"
  - "WDJ130031.94+393119.64"
  - "Gaia DR4 1523861990123367808"
  - "Gaia DR3 1523861990123367808"
  - "ZTFJ130031.91+393118.1"
  - "SDSS J090632.17+470235.8"
  - "WD 0903+472"
  - "WDJ090632.20+470235.95"
  - "Gaia DR4 1012210992942502144"
  - "Gaia DR3 1012210992942502144"
  - "WDJ035118.23+193754.81"
  - "Gaia DR4 51090628850761088"
  - "Gaia DR3 51090628850761088"
  - "SDSS J083231.57-040807.7"
  - "GALEX J083231.5-040807"
  - "WDJ083231.55-040806.97"
  - "Gaia DR4 3065744460430556032"
  - "Gaia DR3 3065744460430556032"
  - "WDJ070313.48+010258.89"
  - "Gaia DR4 3114596105649038208"
  - "Gaia DR3 3114596105649038208"
  - "SDSS J183500.21+642917.0"
  - "GALEX J183500.3+642916"
  - "WDJ183500.11+642917.66"
  - "Gaia DR4 2256422164865057536"
  - "Gaia DR3 2256422164865057536"
summary_rows:
  - label: Gaia DR4
    value: "a period for each of the seven"
    dim: "In its public tables, found without ZTF. For Gaia J0351+1937 it is half of the full turn"
  - label: ZTF
    value: "the same periods, 6.3 to 40 hours"
    dim: "Found in its own data in g, r or both. None of 200 shuffled copies comes close"
  - label: Colour
    value: "all seven swing more in g than in r"
    dim: "Six of them 1.8 to 2.7 times as much, SDSS J1835+6429 4 to 7 times, depending on the curve. A plain patch 1,000 K warmer or cooler gives 1.2 to 1.5; five stars clearly exceed that"
  - label: Down to i
    value: "clear in four of seven"
    dim: "Too few i data for two; the main wave of SDSS J1835+6429 is stronger in i than in r"
  - label: Known before
    value: "four of the seven, with a larger swing in g"
    dim: "LP 217-47, SDSS J1300+3931, Gaia J0351+1937 and SDSS J0832-0408. For the other three we found the period only in Gaia DR4"
  - label: Spectra
    value: "carbon bands reported to vary in one star"
    dim: "SDSS J0832-0408, by about 11%, deepest when the star is faint (Myung 2026, doi:10.5281/zenodo.24815787)"
  - label: Stars
    value: "carbon in the spectrum (type DQ), 5,940 to 6,920 K"
    dim: "Gaia J0351+1937 and Gaia J0703+0102 are typed from Gaia's low-resolution spectra only"
viewer_data:
  export_pill: "Seven carbon white dwarfs that swing most in blue-green light, from Gaia DR4 and ZTF"
reproduce:
  command: "python3 findings/code/carbon-white-dwarfs-turning-in-colour/verify.py"
  files:
    - path: findings/code/carbon-white-dwarfs-turning-in-colour/verify.py
      label: "Recomputes the quoted numbers from the tables here (standard library, seconds)"
    - path: findings/code/carbon-white-dwarfs-turning-in-colour/stars.csv
      label: "The seven stars and eight others: positions, types, temperatures, periods, earlier reports, neighbours"
    - path: findings/code/carbon-white-dwarfs-turning-in-colour/results.csv
      label: "Swing in g, r and i with errors for these fifteen stars"
    - path: findings/code/carbon-white-dwarfs-turning-in-colour/ztf_points_seven.csv
      label: "The ZTF measurements of the seven stars"
    - path: findings/code/carbon-white-dwarfs-turning-in-colour/ztf_points_others.csv
      label: "The same for the eight others"
    - path: findings/code/carbon-white-dwarfs-turning-in-colour/blind_search.csv
      label: "Period search in every ZTF colour by itself, with shuffled copies as the control"
    - path: findings/code/carbon-white-dwarfs-turning-in-colour/sample.csv
      label: "All 1,120 carbon white dwarfs considered, with the period in Gaia's tables"
    - path: findings/code/carbon-white-dwarfs-turning-in-colour/other_white_dwarfs.csv
      label: "Swings in g and r of 155 other periodic white dwarfs, from two Skydex tables"
    - path: findings/code/carbon-white-dwarfs-turning-in-colour/searches.json
      label: "Log of the catalogue and literature searches"
    - path: findings/code/carbon-white-dwarfs-turning-in-colour/README.md
      label: "Data, method, limits and acknowledgements in more detail"
  data_inputs: "Gaia DR4 tables (gaia_source, spurious_signal, vari_classifier_feature, vari_summary); ZTF light curves (IRSA and the SNAD viewer); SIMBAD; Pan-STARRS DR1; Montreal white dwarf models"
credit:
  observed_by: "ESA Gaia; Zwicky Transient Facility"
  measured_by: "Josh Ludan, with AI agents (Claude), from public data"
  found_by: "Periods: Gaia DR4 for all seven; earlier or separately, with swings in g and r, for LP 217-47 (Chen et al. 2020, as a suspected variable; Jestin et al. 2026; @joce, in a table of Skydex white-dwarf-periodic-candidates-gaia-dr4-ztf-tess), SDSS J1300+3931 (Chen et al. 2020, as a suspected variable; period also in VSX, credited there to Minrui Ning and Jiashuo Zhang), Gaia J0351+1937 (@joce, Skydex white-dwarf-periodic-candidates-gaia-dr4-ztf-tess, follow-up fainter-batch-g18-19) and SDSS J0832-0408 (Woojae Myung 2026, doi:10.5281/zenodo.24815787, who also reports that its carbon bands vary with the turn). Idea of carbon-rich patches on cool carbon white dwarfs: Vornanen & Berdyugin 2012. Colour comparison: Josh Ludan, with AI agents (Claude)"
data:
  survey: "Gaia; ZTF"
  release: "Gaia DR4; public ZTF data releases to October 2025"
  usage_rules: "Credit ESA/Gaia/DPAC, ZTF, IRSA and SNAD. Acknowledgements are in the README"
known_check:
  date: "2026-12-23"
  sources: ["SIMBAD", "VSX", "VizieR (18 catalogues by position)", "NASA ADS full text", "arXiv", "Zenodo (exact phrases, names and Gaia numbers)", "Skydex"]
  result: "Four of the seven periods were known outside Gaia's tables. SDSS J0832-0408: Myung 2026 (doi:10.5281/zenodo.24815787, 4 December 2026, data and manuscript of a research note) gives 0.300067 d from Gaia, ZTF and Pan-STARRS, 0.130 mag in g, 0.069 in r and almost none in i, and carbon bands that vary by about 11% against the brightness in eleven SDSS exposures and one DESI spectrum. LP 217-47: 0.35654 d in the ZTF suspected-variable list (2020ApJS..249...18C, table 3; 0.151 mag in g, 0.072 in r), 2.80461 per day among white dwarfs vetted with ZTF (2026A&A...712A.243J; 0.181 and 0.111 mag), and 0.35656 d in a table of Skydex white-dwarf-periodic-candidates-gaia-dr4-ztf-tess (0.075 mag in g, 0.038 in r; marked there as already published). SDSS J1300+3931: VSX (0.673764 d, type R, spectral type DQ) and the same suspected-variable list (0.67367 d in g, 2.06 d in r; 0.385 and 0.157 mag). Gaia J0351+1937: 0.130392 d in the Skydex follow-up fainter-batch-g18-19 (0.064 mag in g, 0.031 in r), which already says the full period is twice that. For the other three we found the period only in Gaia DR4's tables. So the larger swing in g was already on record for four; only Myung links it to carbon, and we found no report of it for these stars as a group. Two of our comparison stars are listed elsewhere: WD 0318-074 among 47 periodic white dwarfs (Flanagan 2026, doi:10.5281/zenodo.25340877; none of the seven is there), and LP 618-6 in a table of Skydex magnetic-white-dwarf-periods-gaia-dr4-ztf-atlas (977.18 minutes). Read only as abstracts: three master's theses on variability of carbon white dwarfs (Dupuis 2018, 2018MsT.........14D; Zhu 2024; Adhikari 2024). Zhu gives a rotation period for one cool star, not named in the abstract, which may be one of these. Zenodo's search can miss names that stand only inside files or descriptions, so further records may exist. Not reached: Gaia DR4 light curves (service not responding); the TESS and ATLAS data of these stars. Full log: findings/code/carbon-white-dwarfs-turning-in-colour/searches.json."
reported_to: "not yet"
---

## Plain-language summary

Four of these seven carbon white dwarfs were already listed with a larger swing in blue-green light (g) than in red (r): the magnetic LP 217-47 (Vornanen et al. 2013, A&A 557, A38; suspected variable in Chen et al. 2020, ApJS 249, 18; Jestin et al. 2026, A&A 712, A243; Skydex), SDSS J1300+3931 (also suspected there; VSX), Gaia J0351+1937 (Skydex fainter-batch-g18-19) and SDSS J0832−0408 (Myung 2026, doi:10.5281/zenodo.24815787). We add three with periods we found only in Gaia DR4's tables. All seven behave as if carbon-rich patches came and went as they turn; for SDSS J0832−0408, Myung reports matching changes in its carbon bands.

## Introduction

Hot carbon white dwarfs vary, probably because they spin (Williams et al. 2016, ApJ 817, 27). For cool ones, Vornanen & Berdyugin (2012, A&A 544, L6) modelled such patches but found no dimming in two stars.

## Methods

Of 1,120 carbon white dwarfs in SIMBAD, 17 are cool, visible to ZTF and have a firm period below ten days in Gaia DR4. One is a scanning artefact; for the rest we fitted ZTF data. For these seven, picked for this pattern, we searched each colour for periods from one hour to 20 days, against 200 shuffled copies.

## Results

**ZTF finds every period in its own data,** in g, r or both, with a chance below 10⁻²⁰ in the clearer colour. For J0351+1937, Gaia's 3.13 hours is half a turn: two unequal humps repeat every 6.26 hours.

**All seven swing more in g than in r** (3 to 25 sigma).

| Star | Turn (h) | g (%) | r (%) | i (%) | Known before |
|---|---|---|---|---|---|
| LP 217-47 | 8.557 | 7.3 ± 0.1 | 3.7 ± 0.1 | 1.8 ± 0.2 | 2020, 2026, Skydex |
| SDSS J1300+3931 | 16.170 | 18.2 ± 1.4 | 6.7 ± 0.5 | 1.4 ± 1.0 | 2020, VSX |
| SDSS J0906+4702 | 40.445 | 8.3 ± 1.2 | 4.4 ± 0.3 | −0.3 ± 0.8 | Gaia only |
| Gaia J0351+1937 | 6.259 | 11.7 ± 0.7 | 5.0 ± 0.3 | few data | Skydex |
| SDSS J0832−0408 | 7.202 | 5.9 ± 0.4 | 3.0 ± 0.2 | 0.9 ± 0.6 | Myung 2026, with spectra |
| Gaia J0703+0102 | 8.001 | 4.9 ± 0.5 | 2.7 ± 0.2 | few data | Gaia only |
| SDSS J1835+6429 | 13.925 | 2.5 ± 0.1 | 0.35 ± 0.05 | 0.8 ± 0.1 | Gaia only |

Swings are half the way from faintest to brightest; "few data": under 60 points.

**In i the swing shrinks further for four,** the first three and J0832−0408. J1835+6429 breaks the pattern: r is almost flat; g/r is 4 to 7, depending on the fit.

Nine of the 16 stars have g/r of 1.7 or more (two with large errors), against eight of 155 other periodic white dwarfs in two Skydex tables. This is rough: those were measured differently, many are close binaries, and the limit was set afterwards.

## Discussion

- **Spectra of one star agree.** Myung (2026) measured the carbon (C₂) bands of J0832−0408 in twelve SDSS and DESI spectra: they vary by about 11%, deepest when the star is faint, enough for about 40% of its g swing. This is the only direct evidence for the reading. The band strengths listed there give us about 2 sigma; only one spectrum is near maximum light.
- **For the other six** we have colours alone. The bands lie mostly inside g; if more carbon, or a magnetic field that changes them, turns into view, g dims most.
- **Ordinary patches.** Without carbon, a patch 1,000 K warmer or cooler gives g/r of 1.2 to 1.5. Five stars exceed that by at least 2 sigma; J0906+4702 and J0703+0102 do not. But temperature changes carbon bands too.
- **Turn or orbit?** A close companion remains possible, especially for J0351+1937 (eclipsing in Gaia's classifier) and J1300+3931 (heated companion in VSX). A star with two similar sides would take twice as long.
- **Neighbours** of J0906+4702 and J0703+0102 (within 10″) could raise g/r by under 20%.

The other six need Myung's test, the brightest, LP 217-47, first: do its carbon bands deepen as it fades?
