---
id: nsvs-5728856-beat-getting-longer
name: "NSVS 5728856, a Cepheid whose 2.5-day beat has grown 4.6 minutes longer since 1935"
short_description: "Harvard plates and TESS independently detected the 2.5-day beat of a Cepheid: it is 4.6 minutes longer than in 1935"
claim: "On Harvard plates (1932-1990) the 2.5-day beat of the known Cepheid NSVS 5728856 grows by 2.9 ± 0.2 seconds a year. TESS independently measures today's beat, 2.51664 days: 4.6 minutes longer than in 1935. One steady growth of 3.18 ± 0.03 seconds a year joins both without a miscount. Such a pace fits a star crossing the pulsation zone for the first time, on its way to becoming a red giant, but does not prove it."
claim_type: measurement
kind: Cepheid with a lengthening beat
uat:
  - Cepheid variable stars
  - Stellar pulsations
  - Stellar evolution
moving: false
discoverer: "Josh Ludan (@JMRLudan), with AI agents (Claude)"
discovered_date: "2026-12-24"
viewer: figure
images:
  cutout: null
  fov_arcsec: 120
  survey: auto
  figure: "findings/assets/nsvs-5728856-beat-getting-longer/figure.webp"
  figure_caption: "Top: how many days the star's beats run behind a clock that kept the pace of 1935. The curve is one steady growth of 3.18 seconds a year, fitted to Harvard and TESS; Gaia was not used in the fit. Bottom: length of one beat, measured in each stretch of years by itself; level bars show the years covered. Errors (1 standard error) are mostly smaller than the symbols."
coords:
  ra_deg: 305.196211
  dec_deg: 38.285191
  epoch_mjd: null
identifiers:
  - "NSVS 5728856"
  - "TYC 3152-1813-1"
  - "TIC 13123877"
  - "Gaia DR4 2061079733630086656"
  - "Gaia DR3 2061079733630086656"
  - "2MASS J20204709+3817066"
  - "AllWISE J202047.07+381706.4"
  - "ASASSN-V J202047.07+381710.5"
  - "UCAC4 642-092159"
  - "USNO-B1.0 1282-0465720"
  - "GSC 03152-01813"
summary_rows:
  - label: Beat in 1935
    value: "2.51343 days"
    dim: "Harvard plates, from the fitted clock"
  - label: Beat today
    value: "2.51664 ± 0.00001 days"
    dim: "TESS, 2019-2024; Gaia DR4 lists 2.51647 for 2014-2020"
  - label: Growth
    value: "3.18 ± 0.03 seconds a year"
    dim: "Harvard plates alone: 2.9 ± 0.2"
  - label: Behind a steady clock
    value: "22 days"
    dim: "Built up since 1935"
  - label: Swing
    value: "0.19 mag on the plates, about 0.11 now"
    dim: "Blue light; today's value converted from TESS"
reproduce:
  command: "python3 findings/code/nsvs-5728856-beat-getting-longer/verify.py"
  files:
    - path: findings/code/nsvs-5728856-beat-getting-longer/README.md
      label: "What each file is, tests and limits in more detail"
    - path: findings/code/nsvs-5728856-beat-getting-longer/verify.py
      label: "Recomputes every quoted number and compares it with the text (standard library, under a minute)"
    - path: findings/code/nsvs-5728856-beat-getting-longer/beat_times.csv
      label: "The 22 timings: 15 stretches of plates, seven TESS sectors"
    - path: findings/code/nsvs-5728856-beat-getting-longer/beat_lengths.csv
      label: "Length of one beat in each stretch of years by itself"
    - path: findings/code/nsvs-5728856-beat-getting-longer/swings.csv
      label: "Swing by years, with the steady Cepheid V402 Cygni beside it"
    - path: findings/code/nsvs-5728856-beat-getting-longer/harvard.csv
      label: "The star on 2,241 Harvard plates, 1889 to 1989"
    - path: findings/code/nsvs-5728856-beat-getting-longer/harvard_v402cyg.csv
      label: "V402 Cygni on 3,609 Harvard plates"
    - path: findings/code/nsvs-5728856-beat-getting-longer/tess.csv
      label: "The star in seven TESS sectors, half-hour averages"
    - path: findings/code/nsvs-5728856-beat-getting-longer/tess_v402cyg.csv
      label: "V402 Cygni in the same sectors"
    - path: findings/code/nsvs-5728856-beat-getting-longer/gaia_values.csv
      label: "Values listed in the tables of Gaia DR3 and DR4"
    - path: findings/code/nsvs-5728856-beat-getting-longer/measure.py
      label: "Fits the clock and the swings, tests other counts of beats (needs numpy and pandas)"
    - path: findings/code/nsvs-5728856-beat-getting-longer/other_counts.py
      label: "Tests other counts of beats, also with a growth that itself changes (needs numpy and pandas)"
    - path: findings/code/nsvs-5728856-beat-getting-longer/harvard_plates.py
      label: "Fetches and selects the plates"
    - path: findings/code/nsvs-5728856-beat-getting-longer/tess_photometry.py
      label: "Measures the TESS images"
    - path: findings/code/nsvs-5728856-beat-getting-longer/make_figure.py
      label: "Draws the figure from these tables"
    - path: findings/code/nsvs-5728856-beat-getting-longer/searches.json
      label: "Log of the catalogue and literature searches"
  data_inputs: "DASCH DR7 (Harvard plates); TESS full-frame images, sectors 14, 15, 41, 55, 75, 81 and 82 (MAST TESScut); Gaia DR3 and DR4 tables"
credit:
  observed_by: "Harvard College Observatory (DASCH); NASA TESS; ESA Gaia"
  measured_by: "Josh Ludan, with AI agents (Claude), from public plate photometry and TESS images"
  found_by: "Variable star and Cepheid: VSX, from the Northern Sky Variability Survey (NSVS); first-overtone Cepheid: Gaia DR3 and DR4. Lengthening beat: Josh Ludan, with AI agents (Claude)"
data:
  survey: "Harvard plates (DASCH); TESS; Gaia"
  release: "DASCH DR7; TESS sectors 14, 15, 41, 55, 75, 81 and 82; Gaia DR3 and DR4"
  usage_rules: "Public data. Credit DASCH (Harvard College Observatory), NASA/MIT/TESS and MAST, and ESA/Gaia/DPAC"
known_check:
  date: "2026-12-23"
  sources: ["VSX (VizieR copy)", "GCVS and NSV (VizieR copies)", "Gaia DR3", "Gaia DR4", "VizieR", "arXiv", "Zenodo", "Skydex"]
  result: "Known Cepheid: VSX (type CEP, 2.51370 d, no error, epoch or source given; our clock has 2.5158 d in 1999-2000, when NSVS observed), Gaia DR3 and DR4 (first overtone, 2.51657 and 2.51647 d; DR4 also lists a 357-day orbit); ASAS-SN (II/366) lists it as irregular. We found no earlier report that its beat changes. It is not in the lists of period changes or binary Cepheids we could read (148 Galactic Cepheids, J/MNRAS/511/2125; VELOCE, J/A+A/686/A177 and J/A+A/690/A284), nor in GCVS or NSV. arXiv (7 names), Zenodo (11 names) and Skydex (by position and 12 names) give nothing. NASA ADS full text (23 December 2026): no earlier report of this result under any of its names. Not reached: SIMBAD, the light curves of NSVS, KELT, SuperWASP and Gaia DR4. Full log: findings/code/nsvs-5728856-beat-getting-longer/searches.json."
reported_to: "not yet"
---

## Plain-language summary

NSVS 5728856, a 10th-magnitude star in Cygnus, is listed by VSX and Gaia as a Cepheid, a giant star that swells and shrinks like a beating heart. Harvard plates and TESS show that its 2.5-day beat now lasts 4.6 minutes longer than in 1935: the star is probably growing as it ages.

## Introduction

A Cepheid's beat gets longer as the star expands. In models, a star's first trip through the pulsation zone, on its way to becoming a red giant, takes only some 16,000 years; a later one takes about 25 times longer (Fadeyev 2015, arXiv:1502.06463). So few stars are caught on the first; Polaris may be one.

## Methods

We timed the star's brightest moments on 1,566 Harvard plates, nearly all blue (DASCH), and on the images of seven TESS sectors. V402 Cygni, a steady Cepheid 2.6 degrees away, was treated alike.

## Results

| Years | Telescope | One beat (days) | Swing (mag) |
|---|---|---|---|
| 1932-1943 | Harvard | 2.51360 ± 0.00008 | 0.17 ± 0.02, blue |
| 1943-1956 | Harvard | 2.51398 ± 0.00008 | 0.21 ± 0.01, blue |
| 1956-1990 | Harvard | 2.51488 ± 0.00002 | 0.19 ± 0.02, blue |
| 2014-2020 | Gaia DR4, its table | 2.51647 ± 0.00003 | 0.081 blue, 0.056 red |
| 2019-2024 | TESS | 2.51664 ± 0.00001 | 0.055 to 0.048, red |

**Harvard alone shows the growth:** 2.9 ± 0.2 seconds a year, which predicts a beat of 2.5164 ± 0.0001 days for 2022. TESS independently measures 2.51664. Its five years are too short to show the growth by themselves (1.6 ± 0.7 seconds a year), but from Gaia's beat to TESS's it is 3.1 ± 0.5.

**One clock fits both.** With 3.18 ± 0.03 seconds a year, all 22 timings agree (chi-square 23 for 19 degrees of freedom). Any other count of beats is worse by more than 200, and so is any steady beat. A changing growth fits no better. Gaia's brightest moments of 2014, not used in the fit, fall on the curve to 0.03 beats. By now the star is 22 days behind a clock that kept the pace of 1935.

**The swing changes too.** In TESS it fell by 12% from 2019 to 2022-2024, while V402 Cygni held steady to 1%. In blue light it is now about 0.11 mag, against 0.19 on the plates since 1932.

## Discussion

**The pace fits a first crossing.** Models with this kind of beat gain 3 to 12 seconds a year on the first trip, but less than 0.1 on a later one (Fadeyev 2014, arXiv:1401.6547, and 2015); our star is at the slow edge. This is no proof: many Cepheids with beats below 3.5 days change about ten times faster than models of later trips allow (Turner et al. 2006, arXiv:astro-ph/0601687), though ours is faster still. Polaris, with a beat of 4.0 days, gains 4.5 to 4.9 seconds a year, and its swing also shrank, then grew again.

**An orbit cannot fake it.** Gaia DR4 lists a 357-day orbit, but that shifts the beats by less than five minutes. A wider orbit would have to speed the star up by 4 km/s every year for 90 years.

**Limits.** We assume steady growth, and nothing covers 1990 to 2014 but VSX's undated 2.5137 days (our clock: 2.5158 in 1999-2000, NSVS's years). Plates before 1932 are not in the fit: those of 1926-1932 follow the same clock with a swing of 0.14 ± 0.03 mag; earlier ones show no wave, though 0.19 would stand out. Our conversion from red to blue light is good to about 20%.

Spectra can test it: before the first red-giant phase, carbon should be undepleted, as found for the similar HD 344787 (Ripepi et al. 2021, arXiv:2101.08553).
