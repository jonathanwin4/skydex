---
id: nsvs-1908490-eclipses-switched-on
name: "NSVS 1908490 (TYC 3698-64-1), a known hot binary whose eclipses appeared in the 20th century"
short_description: "Harvard plates and Gaia show a star pair whose eclipses appeared: none seen in 1885-1955, two in every orbit today."
claim: "Harvard plates of 1885-1955 show no eclipses of the known 1.19-day binary NSVS 1908490: at most 0.07 to 0.14 mag per era, where today's would read 0.25. Harvard plates of 1965-1993 show both, about 0.2 mag deep; Gaia and TESS independently show both today (0.32 and 0.30 mag in Gaia). The early absence rests on Harvard alone. A tipping orbit is the likely cause, not proven."
claim_type: measurement
kind: eclipsing binary whose eclipses appeared
uat:
  - Eclipsing binary stars
  - Early-type stars
moving: false
discoverer: "Josh Ludan (@JMRLudan), with AI agents (Claude)"
discovered_date: "2026-12-24"
viewer: data-plot
images:
  cutout: null
  fov_arcsec: 120
  survey: ps1
  figure: "findings/assets/nsvs-1908490-eclipses-switched-on/figure.webp"
  figure_caption: "Top: depth of both eclipses since 1885. Middle: Harvard plates show the eclipses of 47 similar stars elsewhere in the sky in every era, before and after the change of cameras. Bottom: brightness over one orbit in four eras, on one scale; some plate measurements lie outside the panels."
coords:
  ra_deg: 34.439296
  dec_deg: 58.994531
  epoch_mjd: null
identifiers:
  - "NSVS 1908490"
  - "LS V +58 3"
  - "ALS 7051"
  - "TYC 3698-64-1"
  - "TIC 348142795"
  - "Gaia DR4 459181417551676672"
  - "Gaia DR3 459181417551676672"
  - "2MASS J02174543+5859404"
  - "AllWISE J021745.49+585939.7"
  - "GSC 03698-00064"
  - "UCAC4 745-020649"
summary_rows:
  - label: No eclipses seen
    value: "1885-1955"
    dim: "2,785 Harvard plates covering 177 main and 167 second eclipses; at most 0.07 to 0.14 mag per era on any clock"
  - label: Eclipses seen
    value: "about 0.2 mag in 1965-1993"
    dim: "Harvard plates from other cameras: 0.20 ± 0.05 and 0.17 ± 0.04 mag"
  - label: Today
    value: "0.32 and 0.30 mag"
    dim: "Gaia DR4. TESS: 0.25 and 0.24 mag, neighbours' light included, the same in 2022 and 2024"
  - label: Test of the plates
    value: "47 similar stars show their eclipses"
    dim: "They keep 81% of their Gaia depth before 1955 (median, lowest 58%); this star 15%. On its own plates, 11 other binaries show theirs"
  - label: Cause
    value: "probably a tipping orbit"
    dim: "Not proven; no third star is known. V = 11.4, about 2,200 pc"
viewer_data:
  export_pill: "NSVS 1908490: eclipses that appeared in the 20th century"
  plot:
    mode: timeseries
    title: "Depth of both eclipses since 1885"
    x_label: "Year"
    y_label: "Depth (mag, bars: 1 standard error)"
    x_min: 1885
    x_max: 2030
    y_min: -0.1
    y_max: 0.4
    legend_pos: top-left
    series:
      - label: "Harvard plates, main eclipse"
        color: "#257de0"
        style: points
        points: [[1900.5, 0.020, 0.033], [1919, -0.011, 0.044], [1930, 0.007, 0.027], [1938.5, 0.024, 0.024], [1949, 0.047, 0.022], [1972.5, 0.150, 0.109], [1985, 0.218, 0.053]]
      - label: "Harvard plates, second eclipse"
        color: "#7db4f0"
        style: points
        points: [[1901.5, 0.053, 0.029], [1920, 0.016, 0.039], [1931, -0.025, 0.024], [1939.5, -0.004, 0.029], [1950, 0.008, 0.022], [1973.5, 0.197, 0.062], [1986, 0.153, 0.045]]
      - label: "Gaia DR4, main and second"
        color: "#00b894"
        style: points
        points: [[2017, 0.321, 0.008], [2017.5, 0.297, 0.004]]
      - label: "TESS, main and second"
        color: "#f47230"
        style: points
        points: [[2022.9, 0.254, 0.005], [2023.3, 0.242, 0.005], [2024.9, 0.253, 0.005], [2025.3, 0.240, 0.005]]
reproduce:
  command: "python3 findings/code/nsvs-1908490-eclipses-switched-on/verify.py"
  files:
    - path: findings/code/nsvs-1908490-eclipses-switched-on/verify.py
      label: "Recomputes the quoted numbers from the tables here (standard library, seconds)"
    - path: findings/code/nsvs-1908490-eclipses-switched-on/depth_per_era.csv
      label: "Depth of both eclipses for every source and era, with errors and limits"
    - path: findings/code/nsvs-1908490-eclipses-switched-on/plates.csv
      label: "Brightness on 3,150 Harvard plates, 1889 to 1989"
    - path: findings/code/nsvs-1908490-eclipses-switched-on/comparison_stars.csv
      label: "The same measurement on 48 known binaries of like brightness, period and depth"
    - path: findings/code/nsvs-1908490-eclipses-switched-on/same_plates.csv
      label: "11 known binaries within 5 degrees, measured on the same plates as this star"
    - path: findings/code/nsvs-1908490-eclipses-switched-on/gaia_dr3_visits.csv
      label: "Brightness in Gaia DR3, 2014 to 2017, three colours"
    - path: findings/code/nsvs-1908490-eclipses-switched-on/gaia_dr4_values.csv
      label: "Values listed in the tables of Gaia DR4: depths, tilt, temperatures, distance"
    - path: findings/code/nsvs-1908490-eclipses-switched-on/tess_folded.csv
      label: "TESS brightness over one orbit, 2022 and 2024, two apertures"
    - path: findings/code/nsvs-1908490-eclipses-switched-on/tess_eclipse_times.csv
      label: "Time and depth of 80 eclipses in TESS"
    - path: findings/code/nsvs-1908490-eclipses-switched-on/neighbours.csv
      label: "Neighbouring stars within 100 arcseconds from Gaia DR4"
    - path: findings/code/nsvs-1908490-eclipses-switched-on/searches.json
      label: "Log of the catalogue and literature searches"
    - path: findings/code/nsvs-1908490-eclipses-switched-on/README.md
      label: "Next eclipses for observers; data, method and limits in more detail"
  data_inputs: "DASCH DR7 (Harvard plates); Gaia DR3 epoch photometry; Gaia DR4; TESS full-frame images, sectors 58 and 85 (TESScut); VSX"
credit:
  observed_by: "Harvard College Observatory (DASCH); ESA Gaia; NASA TESS"
  measured_by: "Josh Ludan, with AI agents (Claude), from public data"
  found_by: "Eclipsing binary: J. S. Shaw and co-workers (NSVS); period: M. Muro (VSX, 2014). Appearing eclipses: Josh Ludan, with AI agents (Claude)"
data:
  survey: "DASCH; Gaia; TESS"
  release: "DASCH DR7; Gaia DR3 and DR4; TESS sectors 58 and 85"
  usage_rules: "Public data; credit DASCH, ESA/Gaia/DPAC, NASA TESS and AAVSO VSX"
known_check:
  date: "2026-12-23"
  sources: ["VSX", "VizieR", "GCVS (VizieR copy)", "Gaia DR3", "Gaia DR4", "arXiv", "Crossref", "Zenodo", "Skydex"]
  result: "Known eclipsing binary (VSX: EA/KE, V = 11.35 to 11.65, 1.193639 d, OB-; found in NSVS data, period and range from observations of December 2013). Gaia DR3 and DR4 list it as an eclipsing binary; DR4 gives depths of 0.32 and 0.30 mag and a tilt of 76.5 degrees, and no third star. No source remarks on a change of the eclipses, and we found no earlier report of one. The star is not in the GCVS, the ZTF catalogue of periodic variables (J/ApJS/249/18) or the ASAS-SN catalogue (II/366), nor among the seven binaries with changing eclipse depth in J/AJ/170/331, nor in the tables of two Zenodo studies of changing depths in Gaia DR4 eclipsing binaries (records 25292580 and 25013090). arXiv, Zenodo and Skydex give nothing under its names or position. NASA ADS full text (23 December 2026): no earlier report of this result under any of its names. Not reached today: SIMBAD (no answer from the mirrors), the NSVS light curves of 1999 and 2000, the Gaia DR4 light curve, ASAS-SN light curves. Full log: findings/code/nsvs-1908490-eclipses-switched-on/searches.json."
reported_to: "not yet"
---

## Plain-language summary

NSVS 1908490 is a known eclipsing binary: J. S. Shaw and co-workers found it in the Northern Sky Variability Survey, and M. Muro measured its period (VSX, 2014). Two hot stars circle each other every 28.6 hours and block each other's light twice per orbit. We find that these eclipses are young: Harvard's photographic plates show none from 1885 to 1955.

## Introduction

When the orbit of a close pair tips, its eclipses can start or stop, as in V907 Scorpii (Lacy et al. 1999, AJ 117, 541) and HS Hydrae (Davenport et al. 2021, AJ 162, 189). It also happens in hot, tight pairs such as AH Cephei (Baum et al. 2025, AJ 170, 331). For NSVS 1908490 we found no earlier report of a change.

## Methods

We measured both eclipses on 3,129 Harvard plates, in Gaia and in TESS. The errors on the plates come from 47 steady binaries of like brightness, period and depth, measured the same way. We also looked for dips on every other clock, steady or slowly drifting.

## Results

**Harvard plates show no eclipses before 1955 and both after 1965. Gaia and TESS each show both today.**

| Years | Source | Main eclipse (mag) | Second eclipse (mag) | Any clock, at most (95%) |
|---|---|---|---|---|
| 1885-1912 | Harvard plates | 0.02 ± 0.03 | 0.05 ± 0.03 | 0.09 |
| 1912-1926 | Harvard plates | -0.01 ± 0.04 | 0.02 ± 0.04 | 0.14 |
| 1926-1934 | Harvard plates | 0.01 ± 0.03 | -0.03 ± 0.02 | 0.07 |
| 1934-1943 | Harvard plates | 0.02 ± 0.02 | 0.00 ± 0.03 | 0.08 |
| 1943-1955 | Harvard plates | 0.05 ± 0.02 | 0.01 ± 0.02 | 0.10 |
| 1965-1980 | Harvard plates | 0.15 ± 0.11 | 0.20 ± 0.06 | |
| 1980-1993 | Harvard plates | 0.22 ± 0.05 | 0.15 ± 0.04 | |
| 2014-2020 | Gaia DR4 | 0.32 ± 0.01 | 0.30 ± 0.01 | |
| 2022 and 2024 | TESS | 0.25 | 0.24 | |

**The plates would have shown them.** The 47 steady stars keep 81% of their Gaia depth on plates before 1955, and none less than 58%; this star shows 15%. Today's eclipses would read about 0.25 mag there. On the star's own plates, 11 known binaries within 5 degrees show theirs. Sharp and coarse plates agree, and the star was as bright as today.

**A wrong clock is not the reason.** The deepest pair of dips that any clock finds in 1885-1955 is 0.04 ± 0.01 mag. The oval shape of the two stars alone should make about 0.02.

**Nor is the change of cameras.** No camera covers both states well, but the steady stars cross the same gap without a jump: after 1965 their eclipses are 1.07 times as deep as before (median), this star's 4.4 times.

**The later eclipses are real.** After 1965, 39% of the plates near mid-eclipse are at least 0.2 mag too faint, against 5% outside the eclipses. Before 1955 both shares are 8%.

## Discussion

**A tipping orbit is the likely cause.** Gaia DR4 lists a tilt of 76.5 ± 1.8 degrees. By our rough estimates it was below about 68 before 1955; one slow swing with a full turn of 200 to 400 years, now near its turning point, fits every depth; and a third star in an orbit of 50 to 200 days could drive it. None is known: Gaia DR4 lists only the pair itself. Extra light that once hid the eclipses would have made the star 0.6 to 2 mag brighter, which the plates exclude.

**Limits.** The early absence rests on Harvard alone. The start is not dated: it lies between about 1943 and the 1970s. TESS sees no growth from 2022 to 2024 (less than 0.005 mag), where steady tipping would add about 0.01. So the swing has slowed, or the cause is another.

At magnitude 11.4, a small telescope can follow a whole five-hour eclipse in one winter night (dates in the README). Precise eclipse times over a year, or spectra, would show whether a third star is there.
