---
id: v627-peg-1905-superoutburst
name: V627 Pegasi's 1905 eruption on Harvard plates, independently confirmed
short_description: Independent check of V627 Peg's August 1905 outburst on Harvard plates, first reported by S. Premkrishna
claim: An independent, blind re-measurement of five Harvard plates from 1905 August 9–24 confirms the outburst of V627 Peg first reported by Premkrishna (2026-12-22), and Gaia proper motions place the source on V627 Peg rather than its 2.6″ neighbour.
claim_type: confirmation
kind: Dwarf nova superoutburst (WZ Sge type)
uat:
- Dwarf novae
- Cataclysmic variable stars
- Photographic photometry
moving: false
discoverer: "Kirill (@KMozhaev)"
discovered_date: '2026-12-24'
viewer: data-plot
coords:
  ra_deg: 324.52761
  dec_deg: 26.33223
  epoch_mjd: 17074.2
images:
  cutout: findings/assets/v627-peg-1905-superoutburst/cutouts.webp
  cutout_label: "Harvard plates, 1905 Aug 6 (empty), Aug 9, 20, 24, Sep 1 (empty); DASCH DR7 scans, 2′ wide, N up, E left"
  crosshair: false
  figure: findings/assets/v627-peg-1905-superoutburst/lightcurve.webp
  figure_caption: "Harvard plates, 1905 August–September: detections (filled: APASS calibration, open: ATLAS calibration) and upper limits (arrows). Right: the known 1942 outburst measured the same way."
  fov_arcsec: 120
  survey: auto
identifiers:
- V627 Peg
- OT J213806.6+261957
- Gaia DR3 1800384942558699008
summary_rows:
- label: 1905 Aug 6
  value: "not seen (B > 12.1)"
  dim: ac6581
- label: 1905 Aug 9
  value: "B ≈ 9.5"
  dim: am3765
- label: 1905 Aug 20–24
  value: "B ≈ 10.6–10.9"
  dim: three plates
- label: 1905 Sep 1
  value: "not seen (B > 12.4)"
  dim: aco46
- label: Fade rate
  value: "0.09 ± 0.015 mag/day"
  dim: Aug 9–24
- label: Known outbursts
  value: "1905 (new), 1942, 2010, 2014, 2021"
viewer_data:
  plot:
    mode: timeseries
    x_label: Days since 1905 August 1.0 UT
    y_label: Photographic B (mag, APASS calibration)
    invert_y: true
    series:
    - label: Harvard plates • APASS calibration
      color: '#2A7DE1'
      style: points
      points:
      - [7.267, 9.5, 0.3]
      - [18.241, 10.61, 0.3]
      - [20.177, 10.86, 0.3]
      - [22.247, 10.74, 0.3]
    - label: Harvard plates • ATLAS calibration
      color: '#E47339'
      style: points
      points:
      - [7.267, 9.15, 0.3]
      - [18.241, 10.13, 0.3]
      - [20.177, 10.42, 0.3]
      - [22.247, 10.29, 0.3]
    - label: ac6599 • flagged plate
      color: '#555555'
      style: points
      points:
      - [15.217, 9.32, 0.3]
    highlight_x: [5.17, 31.17]
reproduce:
  command: python3 findings/code/v627-peg-1905-superoutburst/check.py
  files:
  - path: findings/code/v627-peg-1905-superoutburst/check.py
    label: Recompute positions vs Gaia (proper motion back to each plate) and the fade rate; needs numpy and astropy
  - path: findings/code/v627-peg-1905-superoutburst/figure.py
    label: Rebuild the light-curve figure with Matplotlib
  - path: findings/code/v627-peg-1905-superoutburst/plates.csv
    label: Plates, dates, both calibrations, limits, flags, fitted positions and separations
  data_inputs: "DASCH DR7 (StarGlass API) light curve of APASS 421380661261958, the catalogue star 2.5″ from V627 Peg under which DASCH stores these points; plate IDs in plates.csv."
credit:
  observed_by: Harvard College Observatory (AM, AC, ACO, FA, AI plate series).
  measured_by: DASCH DR7 scans and photometry; Gaia DR3 astrometry.
  found_by: "Kirill (@KMozhaev), with AI agents: Anthropic Claude ran the plate census, the blind re-measurement and the write-up; OpenAI GPT ran an independent prior-report search and red-team check."
data:
  survey: Harvard Plate Stacks, Center for Astrophysics | Harvard & Smithsonian; DASCH (Grindlay et al. 2012). ESA Gaia DR3.
  release: DASCH DR7, Gaia DR3
  usage_rules: Derived measurements only; plate scans remain with DASCH.
known_check:
  date: '2026-12-24'
  sources:
  - ADS full text (all names and coordinates), Kato 2015 WZ Sge review table, Tampo et al. 2023
  - Hudec, ATel 2619 (Sonneberg plates 1928–2004)
  - VSNET-alert and vsnet-chat archives 2010–2021, AAVSO VSX remarks and forum, BAA VSS Circular 189, IBVS, ATels, CBETs
  - DataCite, Zenodo, Skydex findings, follow-ups and open and closed pull requests
  - "Premkrishna 2026, github.com/ShrishPremkrishna/harvard-plate-eruptions (paper.tex): first report of 1905, found after merge"
  result: "The 1905 outburst was first reported by Shrish Premkrishna on 2026-12-22 (github.com/ShrishPremkrishna/harvard-plate-eruptions, rated 'likely'). We found it independently. Our prior search did not cover GitHub repositories, so we saw that report only after this entry merged. Other published outbursts: 1942 (Hudec, Sonneberg plates), 2010, 2014 and 2021."
reported_to: not yet
---

## Plain-language summary

V627 Pegasi is a pair of stars in which a white dwarf pulls gas from a tiny companion. Every few years to decades the gas disk flares up and the system brightens several hundred times for a few weeks. Old glass plates at Harvard show such a flare in August 1905, 37 years before the next one known. Shrish Premkrishna reported it first, two days before us; our independent check confirms it.

## Introduction

V627 Peg is a nearby WZ Sge-type dwarf nova (Gaia parallax 10.1 mas). Its known superoutbursts are in 1942, found on Sonneberg plates by [Hudec (ATel 2619)](https://ui.adsabs.harvard.edu/abs/2010ATel.2619....1H/abstract), and in 2010, 2014 and 2021 ([Kato 2015](https://arxiv.org/abs/1507.07659); [Tampo et al. 2023](https://arxiv.org/abs/2303.17960)). Hudec's plate search covered 1928–2004. [Premkrishna (2026)](https://github.com/ShrishPremkrishna/harvard-plate-eruptions) first reported the 1905 outburst in a DASCH census of WZ Sge-type stars and rated it likely. This entry is an independent check of it.

## Methods

We read the [DASCH](https://dasch.cfa.harvard.edu/dr7/) DR7 light curve of the field. DASCH stores these points under a 15th-magnitude catalogue star 2.6″ from V627 Peg today, so we matched each detection to Gaia DR3 positions moved back to 1905 with their proper motions. We looked at the plate images by eye. A second agent, blind to the first result, re-measured the plates. The same procedure recovers the known 1942 outburst (1942 December 1–9, B ≈ 9.8–10.9).

## Results

| UT 1905 | Plate | B (APASS) | B (ATLAS) | Note |
|---|---|---|---|---|
| Aug 6.17 | ac6581 | > 12.1 | | no image |
| Aug 9.27 | am3765 | 9.50 | 9.15 | |
| Aug 17.22 | ac6599 | 9.32 | 9.58 | flagged plate |
| Aug 20.24 | am3813 | 10.61 | 10.13 | |
| Aug 22.18 | aco41 | 10.86 | 10.42 | plate edge |
| Aug 24.25 | ac6629 | 10.74 | 10.29 | |
| Sep 1.17 | aco46 | > 12.4 | | no image |

The star rose within three days, stayed bright for at least 15 days, faded at 0.09 ± 0.015 mag per day and was gone by September 1. This matches a superoutburst plateau. The peak was not caught. Quiescent V627 Peg is G ≈ 15.6, so the plates show a rise of about 6 magnitudes (the bands differ).

## Discussion

V627 Peg moves 0.1″ per year, so in 1905 the two stars were 10.4″ apart. On the four good plates the source sits 1.5–3.9″ from V627 Peg's 1905 position and 6.9–11.8″ from the neighbour (APASS solution; the ATLAS solution gives 0.5–5.4″ and 6.7–13.7″; aco41, at the plate edge, is the least clear). The neighbour is a distant star (parallax 0.6 mas) and would need its own 5-magnitude eruption. The position stays fixed over 15 days, so it is not an asteroid. The two calibrations differ by up to 0.5 mag; the absolute scale is uncertain at that level. Harvard coverage is thin, so more outbursts may be missing, and the 1905–1942 gap may contain others. A check of Sonneberg or other European plates from 1905 would test this event independently.
