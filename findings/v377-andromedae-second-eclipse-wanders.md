---
id: v377-andromedae-second-eclipse-wanders
name: "V377 Andromedae (HD 16097), a known binary whose second eclipse wanders and fades as its oval orbit turns"
short_description: "Hipparcos and TESS independently detected a star pair's second eclipse; on old Harvard plates it was the deep one."
claim: "Hipparcos (1989-1993) and TESS (2019, 2024) each measured the second eclipse of the known 4.06-day eclipsing binary V377 Andromedae: it shrank from 0.074 to 0.014 mag and moved from 0.74 to 0.65 of an orbit after the main one. Harvard plates of 1888-1924 show the roles reversed: 0.20 mag for the second eclipse, 0.04 mag for today's main one. An oval orbit turning once in about 450 years, with fixed tilt, explains all this; fitted to TESS alone, it gives the Hipparcos eclipse correctly. Masses are not measured."
claim_type: measurement
kind: eclipsing binary with a turning oval orbit
uat:
  - Eclipsing binary stars
  - Apsidal motion
  - Detached binary stars
moving: false
discoverer: "Josh Ludan (@JMRLudan), with AI agents (Claude)"
discovered_date: "2026-12-24"
viewer: data-plot
images:
  cutout: null
  fov_arcsec: 120
  survey: ps1
  figure: "findings/assets/v377-andromedae-second-eclipse-wanders/figure.webp"
  figure_caption: "Top: depth of both eclipses since 1888. The curves come from TESS alone (shaded: 1 standard error); Harvard and Hipparcos were not used for them. Below: brightness over one orbit at four dates on one scale, counted from today's main eclipse; shaded strips show where the turning orbit puts the eclipses. Harvard: means of about 40 plates. Hipparcos has no measurement during the main eclipse."
coords:
  ra_deg: 39.078718
  dec_deg: 40.204819
  epoch_mjd: null
identifiers:
  - "V377 And"
  - "V0377 And"
  - "HD 16097"
  - "HIP 12136"
  - "BD+39 577"
  - "TYC 2836-1005-1"
  - "TIC 139460937"
  - "Gaia DR4 335286213943479296"
  - "Gaia DR3 335286213942782208"
  - "2MASS J02361889+4012174"
  - "WISEA J023618.89+401217.4"
  - "WDS J02363+4012"
summary_rows:
  - label: Hipparcos
    value: "0.074 ± 0.005 mag at 0.737 ± 0.002 of the orbit"
    dim: "Second eclipse, 1989-1993: 12 measurements in five eclipses"
  - label: TESS
    value: "0.020 mag at 0.664 (2019), 0.014 mag at 0.648 (2024)"
    dim: "Second eclipse; the main one stays at 0.25 mag"
  - label: Predicted from TESS alone
    value: "0.071 ± 0.002 mag at 0.737 ± 0.002 in 1991"
    dim: "Second eclipse; Hipparcos was not used"
  - label: Harvard plates
    value: "0.20 ± 0.02 and 0.04 ± 0.02 mag in 1888-1924"
    dim: "Second eclipse and today's main one: the roles were reversed"
  - label: Orbit
    value: "one turn of the long axis in about 450 years (430 to 460)"
    dim: "Eccentricity 0.44, tilt 80.4 degrees, period 4.06347 d; TESS alone gives 443 ± 14 years, all data 448 ± 6"
viewer_data:
  export_pill: "V377 And: two eclipses trade places as the orbit turns"
  plot:
    mode: timeseries
    title: "Depth of both eclipses since 1888"
    x_label: "Year"
    y_label: "Depth (mag, bars: 1 standard error)"
    x_min: 1885
    x_max: 2100
    y_min: -0.02
    y_max: 0.3
    legend_pos: top-right
    series:
      - label: "Second eclipse: Harvard, Hipparcos, TESS"
        color: "#d9480f"
        style: points
        points: [[1912.7, 0.20, 0.02], [1931.4, 0.11, 0.06], [1944.9, 0.19, 0.03], [1991.2, 0.074, 0.005], [2019.9, 0.020, 0.001], [2024.9, 0.014, 0.001]]
      - label: "Main eclipse: Harvard, Gaia, TESS"
        color: "#1f6fd0"
        style: points
        points: [[1912.7, 0.04, 0.02], [1931.4, 0.12, 0.04], [1944.9, 0.14, 0.05], [2017.1, 0.25, 0.01], [2019.9, 0.246, 0.002], [2024.9, 0.249, 0.002]]
      - label: "Turning orbit from TESS alone: second eclipse"
        color: "#f4a582"
        style: line
        points: [[1888, 0.240], [1900, 0.230], [1912, 0.217], [1924, 0.201], [1936, 0.183], [1948, 0.162], [1960, 0.138], [1972, 0.112], [1984, 0.086], [1992, 0.070], [2004, 0.047], [2012, 0.033], [2020, 0.021], [2028, 0.012], [2036, 0.006], [2048, 0.001], [2060, 0.000], [2072, 0.001], [2080, 0.003], [2088, 0.007], [2100, 0.018]]
reproduce:
  command: "python3 findings/code/v377-andromedae-second-eclipse-wanders/verify.py"
  files:
    - path: findings/code/v377-andromedae-second-eclipse-wanders/verify.py
      label: "Recomputes the quoted numbers from the tables here (standard library, a few seconds)"
    - path: findings/code/v377-andromedae-second-eclipse-wanders/eclipse_model.py
      label: "The model of two round stars on a turning oval orbit; prints depth and place for any year (needs numpy)"
    - path: findings/code/v377-andromedae-second-eclipse-wanders/eclipse_table.csv
      label: "Depth and place of both eclipses for every telescope and era"
    - path: findings/code/v377-andromedae-second-eclipse-wanders/hipparcos.csv
      label: "Hipparcos brightness, 1989 to 1993"
    - path: findings/code/v377-andromedae-second-eclipse-wanders/tycho.csv
      label: "Tycho two-colour brightness, 1989 to 1993"
    - path: findings/code/v377-andromedae-second-eclipse-wanders/tess.csv
      label: "TESS brightness, sectors 18 (2019) and 85 (2024)"
    - path: findings/code/v377-andromedae-second-eclipse-wanders/gaia.csv
      label: "Gaia DR4 brightness in the blue and red bands, 2014 to 2020"
    - path: findings/code/v377-andromedae-second-eclipse-wanders/plates.csv
      label: "Brightness on 3,987 Harvard plates, 1888 to 1989"
    - path: findings/code/v377-andromedae-second-eclipse-wanders/fit_parameters.csv
      label: "The turning orbit, fitted to TESS alone and to everything"
    - path: findings/code/v377-andromedae-second-eclipse-wanders/turning_model.csv
      label: "Expected depth and place of both eclipses, 1888 to 2100"
    - path: findings/code/v377-andromedae-second-eclipse-wanders/searches.json
      label: "Log of the catalogue and literature searches"
    - path: findings/code/v377-andromedae-second-eclipse-wanders/README.md
      label: "Data, method, limits and the next eclipses in January 2027"
  data_inputs: "Hipparcos and Tycho epoch photometry (I/239); TESS light curves (SPOC and TESS-SPOC), sectors 18 and 85; DASCH DR7 (Harvard plates); Gaia DR4 epoch photometry; Gaia DR4 tables"
credit:
  observed_by: "ESA Hipparcos; NASA TESS; Harvard College Observatory (DASCH); ESA Gaia"
  measured_by: "Josh Ludan, with AI agents (Claude), from public data"
  found_by: "Eclipsing binary and close companion: ESA Hipparcos catalogue (1997). Period of 4.06 days: General Catalogue of Variable Stars and TESS eclipsing binary catalogue (2022). Turning orbit: Josh Ludan, with AI agents (Claude)"
data:
  survey: "Hipparcos; TESS; DASCH; Gaia"
  release: "Hipparcos and Tycho catalogues (1997); TESS sectors 18 and 85; DASCH DR7; Gaia DR4"
  usage_rules: "Public data; credit ESA, NASA TESS, DASCH and ESA/Gaia/DPAC"
known_check:
  date: "2026-12-23"
  sources: ["VSX (VizieR copy)", "GCVS", "VizieR", "Gaia DR3", "Gaia DR4", "arXiv", "Crossref", "Zenodo", "Skydex"]
  result: "Known eclipsing binary (Hipparcos catalogue 1997 and VSX: 2.55428 d; GCVS: 4.06366 d; TESS eclipsing binary catalogue J/ApJS/258/16: 4.06351 d, second eclipse at 0.664, from 2019 data only). None of them remarks on a change, and we found no earlier report of one. The star is not in two catalogues of eccentric eclipsing binaries (J/ApJS/235/41, J/MNRAS/378/179) nor in Zenodo 25292580, 25451082 or 25013090. Gaia DR4 lists neither eclipses nor an orbit for it; its tables resolve the companion (G = 7.56 and 9.72), and its epoch photometry is public. arXiv, Zenodo and Skydex give nothing under its names. Not reached: SIMBAD, the KWS, SuperWASP, KELT and MASCARA light curves. NASA ADS full text (23 December 2026): no earlier report of this result under any of its names. Full log: findings/code/v377-andromedae-second-eclipse-wanders/searches.json."
reported_to: "not yet"
---

## Plain-language summary

V377 Andromedae has been known as an eclipsing binary since the Hipparcos catalogue of 1997: two hot stars block each other's light in turn, every four days. A century ago the eclipse that is now barely visible was the deep one. The oval orbit is slowly turning, and the two eclipses have traded places.

## Introduction

In an oval orbit, an eclipse is deep when the stars are close together at that moment and shallow when they are far apart. If the orbit turns in its own plane (apsidal motion), both eclipses shift and change depth. For this star of magnitude 7.5 we found no earlier report of it.

## Methods

TESS fixes the clock: eight main eclipses of 2019 and 2024 give a period of 4.06347 days. A search in Hipparcos alone gives the same period, not the 2.55 days in its catalogue. All places are counted on this clock from today's main eclipse. We fitted two round stars on an oval orbit, with fixed tilt and a steadily turning long axis, to TESS alone and compared the result with the older data. Plate depths are measured where the orbit fitted to all data puts the eclipses; the deep one of 1888-1924 also stands out blindly. Eight similar stars on the same plates show nothing there.

## Results

**Hipparcos and TESS each show the second eclipse, at different places and depths.** Today's shallow one is clearly excluded in the Hipparcos data at any place between 0.6 and 0.9.

| Years | Telescope | Main eclipse (mag) | Second eclipse (mag) | Its place on today's clock |
|---|---|---|---|---|
| 1888-1924 | Harvard plates | 0.04 ± 0.02 | 0.20 ± 0.02 | 0.79 |
| 1924-1938 | Harvard plates | 0.12 ± 0.04 | 0.11 ± 0.06 | |
| 1938-1955 | Harvard plates | 0.14 ± 0.05 | 0.19 ± 0.03 | 0.78 |
| 1989-1993 | Hipparcos | not observed | 0.074 ± 0.005 | 0.737 ± 0.002 |
| 2019 | TESS | 0.246 ± 0.002 | 0.020 ± 0.001 | 0.664 |
| 2024 | TESS | 0.249 ± 0.002 | 0.014 ± 0.001 | 0.648 |

**One turning orbit explains it all.** Fitted to TESS alone, it predicts 0.071 ± 0.002 mag at 0.737 ± 0.002 for 1991, just what Hipparcos saw, and the reversed roles on the Harvard plates. No change of tilt is needed (less than 0.01° a year).

**Smaller checks.** The star mapper on Hipparcos (Tycho) also shows the second eclipse, 0.09 ± 0.03 mag. Gaia caught the main eclipse on our clock in 2017, and in 2015 saw no dimming at the old place of the second.

## Discussion

**No third star is needed.** The long axis turns once in about 450 years (430 to 460). By our estimate, tides and general relativity in the pair alone give 350 to 800 years; masses and inner structure are assumed. The known companion, 0.3 arcsec away (roughly 100 au), is too distant to turn the orbit. It gives 12% of the light, while the main eclipse takes 20%: the eclipsing pair is the brighter star.

**What comes next.** The second eclipse should shrink to about 0.010 mag in 2030 and 0.006 mag in 2035, all but vanish between about 2050 and 2070, then return. Around 2170 both eclipses will be equally deep, as they were around 1950.

**Limits.** Hipparcos missed the main eclipse, so the place of the second rests on the TESS clock (good to about 0.003 of an orbit). On the plates both eclipses come up to 0.1 day early together; the slow orbit around the companion could cause that. The few plates of 1924-1938 show the second eclipse shallower than expected (0.11 ± 0.06 instead of 0.19 mag). Whether the second eclipse vanishes completely is open: the discs then almost exactly graze.

Photometry of a second eclipse around 2030 would test the forecast; velocities would give the masses.
