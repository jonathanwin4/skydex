---
id: vy-octantis-changes-its-beat
name: "VY Octantis, an RR Lyrae star that swapped its slow beat for a fast one, and whose slow beat is now growing back"
short_description: "TESS and ATLAS independently detected an old star's slow beat growing back beside the fast one that had overtaken it"
claim: "TESS (2019-2026) and ATLAS (2022-2026) independently show the 11.06-hour beat of the RR Lyrae star VY Octantis growing: from 30 to 84 per cent of the strength of its steady 8.20-hour beat in TESS, from 46 to 81 per cent in ATLAS. Harvard plates of 1942-1951 show the slow beat at least three times as strong as the fast one; ASAS-3 and Catalina (2000-2012) show the fast one at least twice as strong, so the star's main beat changed between 1951 and 2000. Whether the slow beat will take over again is open."
claim_type: measurement
kind: RR Lyrae star that changed its pulsation mode
uat:
  - RR Lyrae variable stars
  - Stellar pulsations
  - Horizontal branch stars
moving: false
discoverer: "Josh Ludan (@JMRLudan), with AI agents (Claude)"
discovered_date: "2026-12-23"
viewer: figure
images:
  cutout: null
  fov_arcsec: 120
  survey: auto
  figure: "findings/assets/vy-octantis-changes-its-beat/figure.webp"
  figure_caption: "Top: brightness of VY Octantis over one and a half beats, folded on the slow beat (Harvard plates, 1942-1951, blue light) and on the fast beat (Catalina, 2005-2012, visible light); brighter is up. Bottom: strength of the slow beat against the fast one since 1942, all telescopes, on a logarithmic scale; arrows mark 95% limits, upright bars 1 standard error (for TESS and ATLAS smaller than the symbols)."
coords:
  ra_deg: 286.538036
  dec_deg: -75.714795
  epoch_mjd: null
identifiers:
  - "VY Oct"
  - "TIC 387132280"
  - "Gaia DR4 6365825742440241024"
  - "Gaia DR3 6365825742440241024"
  - "2MASS J19060913-7542533"
  - "AllWISE J190609.11-754253.2"
  - "ASASSN-V J190609.03-754253.4"
  - "SSS J190609.2-754252"
  - "UCAC4 072-037039"
  - "USNO-B1.0 0142-0180944"
  - "GSC 09458-00914"
summary_rows:
  - label: Slow beat
    value: "11.06 hours (0.46072 d)"
    dim: "44 seconds longer on the plates of 1942-1951"
  - label: Fast beat
    value: "8.20 hours (0.34187 d)"
    dim: "Steady: 0.28 to 0.29 mag in every ATLAS year"
  - label: Slow against fast, 1942-1951
    value: "more than 3.4 times as strong"
    dim: "Harvard plates, 95% limit"
  - label: Slow against fast, 2000-2012
    value: "less than half as strong"
    dim: "ASAS-3 and Catalina, 95% limit"
  - label: Slow against fast, 2019 to 2026
    value: "30% to 84%"
    dim: "TESS; ATLAS independently: 46% in 2022, 81% in 2026"
reproduce:
  command: "python3 findings/code/vy-octantis-changes-its-beat/verify.py"
  files:
    - path: findings/code/vy-octantis-changes-its-beat/README.md
      label: "What each file is, tests and limits in more detail"
    - path: findings/code/vy-octantis-changes-its-beat/verify.py
      label: "Recomputes the quoted numbers in a few seconds (standard library)"
    - path: findings/code/vy-octantis-changes-its-beat/swings.csv
      label: "Strength of both beats in every light curve, with errors"
    - path: findings/code/vy-octantis-changes-its-beat/harvard.csv
      label: "Light on 705 Harvard plates, 1889 to 1989"
    - path: findings/code/vy-octantis-changes-its-beat/harvard_neighbours.csv
      label: "Eight neighbour stars on the same plates"
    - path: findings/code/vy-octantis-changes-its-beat/harvard_controls.csv
      label: "Four other RR Lyrae stars on the same plates, before and after 1942"
    - path: findings/code/vy-octantis-changes-its-beat/limits.py
      label: "Limit on the slow beat in 2000 to 2012 (needs numpy)"
    - path: findings/code/vy-octantis-changes-its-beat/asas3_catalina.csv
      label: "ASAS-3 and Catalina light, 2000 to 2012"
    - path: findings/code/vy-octantis-changes-its-beat/gaia_dr3.csv
      label: "Gaia DR3 light, 38 visits, 2014 to 2017"
    - path: findings/code/vy-octantis-changes-its-beat/gaia_dr4_values.csv
      label: "Values listed in the tables of Gaia DR4"
    - path: findings/code/vy-octantis-changes-its-beat/atlas.csv
      label: "Our photometry of 834 ATLAS images, 2022 to 2026"
    - path: findings/code/vy-octantis-changes-its-beat/atlas_controls.csv
      label: "The same fit for nine other stars on the ATLAS images"
    - path: findings/code/vy-octantis-changes-its-beat/atlas_photometry.py
      label: "Measures the ATLAS images"
    - path: findings/code/vy-octantis-changes-its-beat/tess.csv
      label: "Our photometry of nine TESS sectors, half-hour averages"
    - path: findings/code/vy-octantis-changes-its-beat/tess_checks.csv
      label: "Where both beats come from on the TESS detector, and four control stars"
    - path: findings/code/vy-octantis-changes-its-beat/tess_photometry.py
      label: "Measures the TESS images"
    - path: findings/code/vy-octantis-changes-its-beat/measure.py
      label: "Fits both beats to every light curve, with errors (needs numpy)"
    - path: findings/code/vy-octantis-changes-its-beat/tests.py
      label: "Tests of the Harvard plates: chance, shuffles, aliases (needs numpy)"
    - path: findings/code/vy-octantis-changes-its-beat/make_figure.py
      label: "Draws the figure from these tables"
    - path: findings/code/vy-octantis-changes-its-beat/searches.json
      label: "Log of the catalogue and literature searches"
  data_inputs: "DASCH DR7 (Harvard plates); ASAS-3 V light curve; Catalina Surveys light curve; Gaia DR3 epoch photometry (VizieR I/355) and Gaia DR4 tables; ATLAS images from Chile and South Africa (NASA PDS Small Bodies Node, CATCH); TESS full-frame images, sectors 13, 66, 67, 93, 94 and 100 to 103 (MAST TESScut)"
credit:
  observed_by: "Harvard College Observatory (DASCH); ASAS; Catalina Surveys; ESA Gaia; ATLAS (University of Hawaii); NASA TESS"
  measured_by: "Josh Ludan, with AI agents (Claude), from public images and light curves"
  found_by: "Variable star: C. Hoffmeister (1963). Slow beat: H. Gessner and I. Meinunger (1974), as cited in the GCVS. Fast beat: Drake et al. (2017) and the catalogues of ASAS-SN and Gaia. Change of beat and return of the slow one: Josh Ludan, with AI agents (Claude)"
data:
  survey: "TESS; ATLAS; Harvard plates (DASCH); ASAS-3; Catalina; Gaia"
  release: "TESS sectors 13 to 103; ATLAS images in the NASA PDS, January 2022 to November 2026; DASCH DR7; Gaia DR3 and DR4"
  usage_rules: "Public data. Credit NASA/MIT/TESS and MAST, ATLAS and the NASA PDS Small Bodies Node, DASCH (Harvard College Observatory), ASAS, the Catalina Surveys and ESA/Gaia/DPAC"
known_check:
  date: "2026-12-23"
  sources: ["GCVS (VizieR copy)", "VSX (VizieR copy)", "VizieR", "Gaia DR3", "Gaia DR4", "Peremennye Zvezdy", "arXiv", "Zenodo", "Skydex"]
  result: "Known RR Lyrae star. The GCVS lists only the slow beat (RRAB, 0.461 d, epoch 1959, from Sonneberg papers of 1963 and 1974); VSX, the ASAS-SN catalogue (II/366), Catalina (J/MNRAS/469/3688) and Gaia DR2, DR3 and DR4 list only the fast one (RRc, 0.3419 d); the tables of Layden 1998 (J/AJ/115/193) give a third period, 0.49155 d, from 12 measurements. We found no earlier report that the star changed its beat or has two. It is not in the lists of double-beat or beat-changing RR Lyrae stars we could read (Khruslov 2012 to 2026; Szczygiel & Fabrycky 2007; TESS, J/ApJS/258/8; OGLE), and arXiv, Zenodo (22 names of the star) and Skydex (by position) give nothing. NASA ADS full text (23 December 2026): no earlier report of this result under any of its names. Not reached: SIMBAD, the GEOS database, the Gaia DR4 light curve. Full log: findings/code/vy-octantis-changes-its-beat/searches.json."
reported_to: "not yet"
---

## Plain-language summary

VY Octantis is an old star that swells and shrinks like a beating heart. In the 1940s it beat once in 11 hours; by 2000 a faster beat of 8 hours had taken over. TESS and ATLAS now show the slow beat growing back beside the fast one.

## Introduction

The star is known, but its catalogues disagree: the General Catalogue of Variable Stars (GCVS) gives a period of 0.461 days, from papers of 1963 and 1974, while Catalina, ASAS-SN and Gaia give 0.342 days. Both are right, at different times.

In the slow beat of an RR Lyrae star all layers swell together; in the fast one, inner and outer layers move in opposite directions. Most of these stars keep their beat for as long as anyone has watched. Khruslov (2026, Peremennye Zvezdy 46, No. 2) lists fewer than ten well-documented exceptions.

## Methods

We fitted both beats together to every public light curve, and measured the TESS and ATLAS images ourselves. A swing is the full height of a beat's wave; TESS gives it in per cent of the star's light. Blue plates show larger swings than red light, so we compare the two beats with each other: their ratio hardly depends on colour. Harvard values are corrected with neighbour stars on each plate.

## Results

**TESS and ATLAS each show the slow beat growing.** With the fast beat taken out, it is the strongest period left in every ATLAS year. The ATLAS sites in Chile and South Africa each show the growth alone.

| Years | Telescope | Swing, slow beat | Swing, fast beat | Slow / fast |
|---|---|---|---|---|
| 1942-1951 | Harvard | 0.77 ± 0.04 mag | below 0.22 | above 3.4 |
| 2000-2012 | ASAS-3, Catalina | below 0.12 mag | 0.25 ± 0.03 | below 0.46 |
| 2014-2017 | Gaia | 0.09 ± 0.02 mag | 0.35 ± 0.01 | 0.24 ± 0.05 |
| 2019 | TESS | 7% | 25% | 0.30 ± 0.02 |
| 2022 | ATLAS (orange light) | 0.13 mag | 0.28 | 0.46 ± 0.02 |
| 2023 | TESS | 13% | 24% | 0.55 ± 0.02 |
| 2023 | ATLAS | 0.15 mag | 0.29 | 0.53 ± 0.02 |
| 2024 | ATLAS | 0.18 mag | 0.29 | 0.64 ± 0.03 |
| 2025 | TESS | 17% | 23% | 0.74 ± 0.02 |
| 2025 | ATLAS | 0.21 mag | 0.29 | 0.74 ± 0.04 |
| 2026 | TESS | 20% | 24% | 0.81 to 0.84 |
| 2026 | ATLAS | 0.23 mag | 0.28 | 0.81 ± 0.03 |

**From 1942 to 1951 only the slow beat shows.** On 202 Harvard plates 0.46123 days is the strongest of all periods, also with either main camera alone; none of eight neighbour stars shows it. The GCVS gives the same period independently, with a maximum in June 1959, when Harvard has no plates. Plates of 1970 to 1979 still favour the slow beat, but weakly. By 1993 the strong slow beat was gone: 12 measurements of 1993 and 1994 (Layden 1998, AJ 115, 193) span only 0.36 mag.

**Both beats belong to one star.** They mix: waves at the sum and the difference of their frequencies grow along with the slow beat. In TESS both come from the same spot to 0.01 pixels, while the nearest neighbour is 0.41 pixels away. The period ratio, 0.742, is normal for stars with both beats (arXiv:2612.03525).

## Discussion

The ageing star may be crossing the narrow zone where either beat can run, or its beats may trade strength in a slow cycle; our data cannot tell. The closest match we know is V79 in the star cluster M3, which went from the slow beat to both, and by 2007 back (Soszyński et al. 2014, arXiv:1410.1542).

If the trend goes on, both beats will be equally strong around 2028.

**Limits.** On plates of 1935 to 1941 neither beat stands out and the star varies only half as much. The plates are sound: four RR Lyrae stars nearby show their usual beats on them. We cannot explain it, and no second telescope covers those years. The change itself falls into a gap before 1993.

ATLAS photometry of the next three years will show whether the slow beat takes the lead or turns back.
