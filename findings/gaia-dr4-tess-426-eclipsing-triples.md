---
id: gaia-dr4-tess-426-eclipsing-triples
name: "TIC 460795140"
batch_count: 426
short_description: "426 eclipsing star pairs whose eclipses run early and late as a third star swings them around"
claim: "In 426 eclipsing binaries, TESS eclipse times follow the light-travel delay predicted by a longer orbit in Gaia DR4, making them candidate hierarchical triple stars; 153 pass stricter tests, and for 263 of the 426 (84 of the 153) I found no earlier report of a third star."
claim_type: link
kind: "hierarchical triple star candidates (eclipse timing)"
uat:
  - Eclipsing binary stars
  - Astrometric binary stars
moving: false
discoverer: "Antoine Boubée (@Ekeichi)"
discovered_date: "2026-12-20"
viewer: data-plot
viewer_data:
  plot:
    mode: scatter
    x_label: "Date (BJD - 2457000, days)"
    y_label: "TIC 460795140: eclipse late by (minutes)"
    series:
      - label: "Measured from TESS"
        points: [[1576.3, -4.73, 0.48], [1590.3, -2.92, 0.51], [1602.7, -1.72, 0.63], [1618.1, 0.45, 0.53], [2314.6, 20.05, 0.4], [2326.3, 18.92, 0.34], [2340.0, 18.27, 0.32], [2353.9, 18.26, 0.31], [3026.7, -2.6, 0.22], [3054.4, -2.91, 0.22], [3753.6, 20.77, 0.35], [3767.8, 20.48, 0.3]]
      - label: "Gaia DR4 orbit (only the amplitude is fitted)"
        points: [[1540.0, -7.7], [1560.0, -6.26], [1580.0, -4.08], [1600.0, -1.26], [1620.0, 1.76], [1640.0, 4.6], [1660.0, 7.09], [1680.0, 9.23], [1700.0, 11.06], [1720.0, 12.64], [1740.0, 14.0], [1760.0, 15.18], [1780.0, 16.2], [1800.0, 17.09], [1820.0, 17.87], [1840.0, 18.54], [1860.0, 19.12], [1880.0, 19.62], [1900.0, 20.04], [1920.0, 20.4], [1940.0, 20.7], [1960.0, 20.94], [1980.0, 21.13], [2000.0, 21.27], [2020.0, 21.36], [2040.0, 21.41], [2060.0, 21.43], [2080.0, 21.4], [2100.0, 21.34], [2120.0, 21.25], [2140.0, 21.12], [2160.0, 20.97], [2180.0, 20.78], [2200.0, 20.57], [2220.0, 20.34], [2240.0, 20.08], [2260.0, 19.79], [2280.0, 19.48], [2300.0, 19.15], [2320.0, 18.8], [2340.0, 18.43], [2360.0, 18.04], [2380.0, 17.63], [2400.0, 17.2], [2420.0, 16.76], [2440.0, 16.29], [2460.0, 15.82], [2480.0, 15.32], [2500.0, 14.81], [2520.0, 14.29], [2540.0, 13.75], [2560.0, 13.19], [2580.0, 12.63], [2600.0, 12.05], [2620.0, 11.46], [2640.0, 10.85], [2660.0, 10.24], [2680.0, 9.61], [2700.0, 8.97], [2720.0, 8.33], [2740.0, 7.67], [2760.0, 7.01], [2780.0, 6.33], [2800.0, 5.65], [2820.0, 4.96], [2840.0, 4.26], [2860.0, 3.56], [2880.0, 2.85], [2900.0, 2.14], [2920.0, 1.43], [2940.0, 0.71], [2960.0, -0.01], [2980.0, -0.73], [3000.0, -1.45], [3020.0, -2.16], [3040.0, -2.87], [3060.0, -3.57], [3080.0, -4.26], [3100.0, -4.94], [3120.0, -5.59], [3140.0, -6.23], [3160.0, -6.83], [3180.0, -7.39], [3200.0, -7.91], [3220.0, -8.36], [3240.0, -8.73], [3260.0, -8.98], [3280.0, -9.08], [3300.0, -8.98], [3320.0, -8.58], [3340.0, -7.77], [3360.0, -6.36], [3380.0, -4.22], [3400.0, -1.44], [3420.0, 1.59], [3440.0, 4.44], [3460.0, 6.96], [3480.0, 9.11], [3500.0, 10.96], [3520.0, 12.55], [3540.0, 13.92], [3560.0, 15.11], [3580.0, 16.14], [3600.0, 17.04], [3620.0, 17.82], [3640.0, 18.5], [3660.0, 19.09], [3680.0, 19.59], [3700.0, 20.02], [3720.0, 20.38], [3740.0, 20.68], [3760.0, 20.93], [3780.0, 21.12], [3800.0, 21.26]]
images:
  cutout: null
  cutout_label: null
  fov_arcsec: 60
  survey: auto
  blink_surveys: []
  scale_label: null
  figure: null
  figure_caption: null
coords:
  ra_deg: 158.605195
  dec_deg: -64.491053
  epoch_mjd: null
identifiers: ["TIC 460795140", "Gaia DR4 5251776887343821696"]
summary_rows:
  - label: "Candidates"
    value: "426"
    dim: "about 41 expected by chance"
  - label: "Stricter tier"
    value: "153"
    dim: "about 2 expected by chance"
  - label: "No earlier report found"
    value: "263"
    dim: "84 in the stricter tier"
  - label: "TIC 460795140"
    value: "pair 1.072 d, outer 1801 d"
reproduce:
  command: python3 findings/code/gaia-dr4-tess-426-eclipsing-triples/check.py
  files:
    - path: findings/code/gaia-dr4-tess-426-eclipsing-triples/check.py
      label: "Refits TIC 460795140 and counts the catalogue"
    - path: findings/code/gaia-dr4-tess-426-eclipsing-triples/triples_catalog.csv
      label: "All systems: orbits, fits, grades and earlier reports"
    - path: findings/code/gaia-dr4-tess-426-eclipsing-triples/lead_times.csv
      label: "Eclipse times of TIC 460795140"
    - path: findings/code/gaia-dr4-tess-426-eclipsing-triples/plot_points.json
      label: "Points of the graph"
  repo: "https://doi.org/10.5281/zenodo.25456683"
  data_inputs: "Gaia DR4 nss_two_body_orbit and eclipsing-binary tables (ESA Gaia Archive); TESS SPOC and QLP light curves (MAST)"
credit:
  observed_by: "ESA Gaia; NASA TESS"
  measured_by: "Gaia DPAC (outer orbits); eclipse times measured by Antoine Boubée, with AI-assisted code (Claude)"
  found_by: "Antoine Boubée. 163 of the systems have earlier reports by others, named per system in the catalogue; see Known check."
data:
  survey: "Gaia; TESS"
  release: "Gaia DR4; TESS light curves available in December 2026"
  usage_rules: "Public data; no proprietary pixels used"
known_check:
  date: "2026-12-24"
  sources: ["Multiple Star Catalog (2026-06)", "VSX", "WDS", "SB9", "Triple-star lists from Kepler, Gaia DR3 and TESS timing (Borkovits et al. 2016, 2026; Czavalinga et al. 2023; Mitnyan et al. 2024)", "SIMBAD references (mirror with data to 2026-10-14; 377 of 426 found)", "Zenodo and arXiv lists of Gaia DR4 triples: Badul, Doos, Islam, Roberts, Taubenheim", "Skydex repository, all entries before 2026-12-20 16:21 UTC, by identifier"]
  result: "32 systems were already listed as multiple stars. 110 more were reported as triples from Gaia DR4 and eclipse timing before this catalogue, most of them by Roberts (doi:10.5281/zenodo.25149326) and Islam (arXiv:2612.32025); 12 more are among the candidates of Doos, and 9 more have a paper on period changes or a possible companion. For the other 263, no earlier report was found, but Roberts had already published a timing amplitude for 61 of them without keeping them as candidates. The eclipses themselves are often already known: those of TIC 460795140 are in VSX (WISE J103425.2-642927)."
reported_to: "Zenodo doi:10.5281/zenodo.25456684 (2026-12-20, not peer reviewed; its count of new systems was too high); corrected in version 2, doi:10.5281/zenodo.25597508 (2026-12-24)"
---

## Plain-language summary
When a pair of eclipsing stars also circles a third star, its eclipses reach us a few minutes early, then a few minutes late, like a clock carried back and forth. In 426 pairs, eclipses seen by TESS keep the timing predicted by an orbit that Gaia measured on its own.

## Introduction
Gaia DR4 gives long orbits for many stars that also host a short-period eclipsing pair. If the orbit belongs to a third star, it fixes the shape and dates of the eclipse delays in advance, and only their size is unknown. Several people had this idea after the release; their earlier results are credited per system.

## Methods
I measured TESS eclipse times for 5,247 systems and fitted them with Gaia's orbit held fixed, leaving one free amplitude. A system is kept if this beats both a constant and a steadily changing period. As a control, the same test was run with wrong orbits, either shifted in phase or taken from other stars. The stricter tier also needs the result to survive removing any single group of times, and fewer than 1% of wrong orbits to pass.

## Results
The 426 candidates include about 41 expected by chance, and the 153 in the stricter tier about 2. In TIC 460795140, a 1.072 day pair on an 1801 day orbit, the eclipses shift by about 26 minutes; chi-square falls from 13,302 for a constant period to 23 with Gaia's orbit, and none of 1,000 wrong orbits passes. Roberts fitted 176 of the same systems with separately measured eclipse times: 173 amplitudes have the same sign and 148 agree within 30%.

## Discussion
These are candidates: the least secure ones, outside the stricter tier, need more eclipse times. What the amplitude says about the masses depends on which star dominates Gaia's light, so I quote none here. The comparison with Roberts shares the TESS data and Gaia orbits, so it tests the measurements and not the signal itself. Some very recent reports may be missing from the known-object check. New eclipse times at an outer phase not yet covered are the decisive test for each system.

## Corrections
- 2026-12-24: credit lines reworded; the use of AI-assisted code is now stated under "measured by". No change to the data or results.
- 2026-12-24: DOI of version 2 of the Zenodo paper added. No change to the data or results.
