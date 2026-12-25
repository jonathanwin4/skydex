---
id: webb-roman-j174541-lens-candidate
name: "J174541.13-284937.1 (VIRAC2 13521879018723), a gravitational microlensing candidate near the Galactic Centre"
short_description: "Webb and Roman independently detected a brightening of a star near the Galactic Centre, a gravitational lens candidate."
claim: "Webb found the star J174541.13-284937.1, near the Galactic Centre, 2.4 ± 0.2 times brighter than normal on 19 and 20 September 2026; Roman independently found it 1.4 times brighter than normal on 7/8 October and 1.2 times on 19/20 October. On each date the two wavelengths measured show the same change within the errors, as a gravitational lens would cause, and VISTA saw the star steady from 2010 to 2019. It is a microlensing candidate: the rise was not seen, the normal level at 4.8 µm is inferred, and an outburst is not excluded."
claim_type: measurement
status: candidate
kind: gravitational microlensing candidate
uat:
  - Gravitational microlensing
  - Galactic center
  - Transient sources
moving: false
discoverer: "Josh Ludan (@JMRLudan), with AI agents (Claude)"
discovered_date: "2026-12-23"
viewer: data-plot
images:
  cutout: null
  fov_arcsec: 30
  survey: auto
  figure: "findings/assets/webb-roman-j174541-lens-candidate/figure.webp"
  figure_caption: "Top: brightness against the normal level; points of one night are drawn slightly apart. The grey curve is one lens that fits, not a measurement. Middle: the years before, with Webb and Roman at the right. Bottom: the star (circled) at 2.1 µm, north up, east left; the star at the lower right sets the brightness scale of each picture. Images: NASA, ESA, CSA, STScI (Webb) and NASA, STScI (Roman)."
coords:
  ra_deg: 266.42138
  dec_deg: -28.82698
  epoch_mjd: null
identifiers:
  - "VIRAC2 13521879018723"
  - "J174541.13-284937.1"
summary_rows:
  - label: Webb, 2.1 µm
    value: "2.4 ± 0.2 times normal"
    dim: "19 and 20 September 2026; the same at 4.8 µm, where the normal level is inferred"
  - label: Roman, 1.8 and 2.1 µm
    value: "1.4 ± 0.1, then 1.2 ± 0.1 times normal"
    dim: "7/8 and 19/20 October 2026"
  - label: Roman, 1.3 and 1.6 µm
    value: "1.3 ± 0.1 times normal"
    dim: "12 October 2026"
  - label: Normal level
    value: "15.0 mag at 2.1 µm (Ks)"
    dim: "VISTA 2010 to 2019 (220 images), VLT 2015; Hubble 2008 agrees at 1.9 µm"
  - label: Not known
    value: "the rise, the height of the peak, the cause"
    dim: "no public Webb, Roman or VLT image of the rise"
viewer_data:
  export_pill: "J174541.13-284937.1: 2.4 times brighter than normal in September 2026, 1.2 times on 20 October"
  plot:
    mode: timeseries
    title: "Fading towards the normal level, September and October 2026"
    x_label: "Days since 1 September 2026 (points of one night drawn slightly apart)"
    y_label: "Times brighter than normal"
    x_min: 14
    x_max: 54
    y_min: 0.8
    y_max: 3
    y_ref: 1
    legend_pos: top-right
    series:
      - label: "Webb 4.8 µm (normal level inferred)"
        color: "#7a4fd0"
        style: points
        points: [[18.4, 2.54, 0.21], [19.5, 2.38, 0.28], [20.0, 2.37, 0.23]]
      - label: "Webb 2.1 µm"
        color: "#f47230"
        style: points
        points: [[18.7, 2.40, 0.19], [19.8, 2.49, 0.14], [20.3, 2.41, 0.16]]
      - label: "Roman 2.1 µm"
        color: "#c23b22"
        style: points
        points: [[37.2, 1.41, 0.10], [48.9, 1.18, 0.08]]
      - label: "Roman 1.8 µm"
        color: "#257de0"
        style: points
        points: [[36.9, 1.41, 0.08], [49.2, 1.18, 0.08]]
      - label: "Roman 1.6 µm"
        color: "#00a37f"
        style: points
        points: [[41.5, 1.31, 0.10]]
      - label: "Roman 1.3 µm"
        color: "#b03060"
        style: points
        points: [[41.0, 1.28, 0.11]]
reproduce:
  command: "python3 findings/code/webb-roman-j174541-lens-candidate/verify.py"
  files:
    - path: findings/code/webb-roman-j174541-lens-candidate/verify.py
      label: "Recomputes the quoted numbers from the tables here (standard library, seconds)"
    - path: findings/code/webb-roman-j174541-lens-candidate/stars.csv
      label: "The star (first row) and its comparison stars: VLT, Webb, Roman and Hubble brightness"
    - path: findings/code/webb-roman-j174541-lens-candidate/vista.csv
      label: "VISTA light curve of the star, 2010 to 2019"
    - path: findings/code/webb-roman-j174541-lens-candidate/searches.json
      label: "Log of the catalogue, alert and literature searches"
    - path: findings/code/webb-roman-j174541-lens-candidate/README.md
      label: "Data, method, limits and acknowledgements in more detail"
  data_inputs: "JWST programme 10678, NIRCam F212N and F480M catalogues (observations 72, 79 and 80); Roman programme 1054, level 4 catalogues, sky cell 267m27x51y32; GALACTICNUCLEUS (J/A+A/653/A133); VIRAC2 light curve (ESO archive); Hubble Paschen-alpha survey (J/MNRAS/417/114)"
credit:
  observed_by: "NASA/ESA/CSA James Webb Space Telescope (programme 10678, Galactic Center Treasury Survey); NASA Nancy Grace Roman Space Telescope (programme 1054); ESO VLT with HAWK-I (GALACTICNUCLEUS survey); ESO VISTA (VVV and VVVX surveys); NASA/ESA Hubble Space Telescope"
  measured_by: "Josh Ludan, with AI agents (Claude), from public data"
  found_by: "Josh Ludan, with AI agents (Claude)"
data:
  survey: "JWST programme 10678; Roman programme 1054; GALACTICNUCLEUS; VVV and VVVX"
  release: "JWST and Roman public data in MAST, December 2026; GALACTICNUCLEUS DR1; VIRAC2"
  usage_rules: "Public data. Credit NASA, ESA, CSA and STScI for JWST (programme 10678), NASA Roman (commissioning programme CAR-910 Early GBTDS observations, PID 1054), MAST and ESO; full wording in the README"
known_check:
  date: "2026-12-23"
  sources: ["OGLE EWS", "KMTNet", "VSX", "VizieR", "arXiv", "Zenodo", "MAST", "Skydex"]
  result: "We found no report of this brightening. The star itself is in the VISTA and VLT catalogues. It is not in VSX (nearest variable 67 arcseconds away), nor in the variable-star lists of VIVACE, Matsunaga et al. 2009 and Glass et al. 2001, and no Chandra, XMM or eROSITA source lies within 3 to 10 arcseconds. Nearest listed 2026 events: KMTNet 52 arcminutes away, OGLE 53. It is not among the lens candidates of doi:10.5281/zenodo.25547245 (nearest 24 arcminutes away), doi:10.5281/zenodo.25146629 or Skydex (main branch and open pull requests of 23 December 2026). The ESO archive lists no VLT image of this place from 2026 (HAWK-I pointed 10 arcminutes south). Could not be reached: SIMBAD (three servers); the MOA and PRIME alert pages, so an infrared alert by PRIME is not excluded. NASA ADS full text (23 December 2026): no earlier report of this result under any of its names. The Transient Name Server was not queried. The Webb team's own list of variable stars is unpublished (arXiv:2611.24110). Full log: findings/code/webb-roman-j174541-lens-candidate/searches.json."
reported_to: "not yet"
---

## Plain-language summary

The VISTA and VLT surveys had catalogued this star near the centre of the Milky Way, and VISTA saw it steady for nine years. In September 2026 it was 2.4 times brighter; by 20 October almost back to normal. The colours we could compare changed alike, as if another object had passed in front and focused the star's light with its gravity.

## Introduction

A gravitational lens brightens a star equally in every colour, normally only once. Roman's first images of this region gave candidates (Cao et al. 2026, doi:10.5281/zenodo.25146629, and Skydex roman-j175114-290014-bulge-brightening-candidates; Mutch 2026, doi:10.5281/zenodo.25547245). This star is in neither list; Roman alone shows little change. The Webb team reports 37 strongly variable stars, not yet named (Schödel et al. 2026, arXiv:2611.24110).

## Methods

We compared public Webb and Roman brightnesses with the VLT survey GALACTICNUCLEUS of June and July 2015 (Nogueras-Lara et al. 2021, A&A 653, A133). In every image 500 to 1,500 similar stars set the scale; their scatter is the error.

## Results

**Webb and Roman each found the star too bright.** None of Webb's comparison stars is too bright by as much. Without the VLT, the star fades by 0.78 ± 0.08 mag from Webb's to Roman's last date. Roman alone shows 0.20 ± 0.03 mag (2.1 µm) and 0.19 ± 0.04 mag (1.8 µm) in 12 days.

| Date | Telescope | Wavelengths (µm) | Times normal |
|---|---|---|---|
| 2010-2019 | VISTA | 2.1 | 1 (15.0 mag) |
| 19 September 2026 | Webb | 2.1 and 4.8 | 2.4 ± 0.2 and 2.5 ± 0.2* |
| 20 September | Webb | 2.1 and 4.8 | 2.4 ± 0.2 and 2.4 ± 0.3* |
| 7/8 October | Roman | 1.8 and 2.1 | 1.41 ± 0.08 and 1.41 ± 0.10 |
| 12 October | Roman | 1.3 and 1.6 | 1.28 ± 0.11 and 1.31 ± 0.10 |
| 19/20 October | Roman | 1.8 and 2.1 | 1.18 ± 0.08 and 1.18 ± 0.08 |

\* Normal level inferred from the star's colour.

**Same change in both colours.** The pairs agree to 0.00 ± 0.04 mag (1.8 and 2.1 µm, twice), 0.03 ± 0.09 mag (1.3 and 1.6 µm) and about 0.1 mag (2.1 and 4.8 µm).

**Steady before.** VISTA's yearly medians lie between 14.90 and 15.04 mag, without regular variation above 0.05 mag. The larger scatter of 2018 is probably noise from a much brighter star 1.9 arcseconds away. Gaps could hide an earlier brightening of some weeks.

## Discussion

**Does a lens fit?** Yes: the simplest lens fits all 12 values, peaking between 1 and 24 September at 2.3 times normal or more, with a timescale (crossing its Einstein radius) of roughly 17 to 41 days. A plain exponential fading fits equally well: the argument is the equal colours, not the curve.

**What else could it be?** Clearing dust would have shifted Roman's colours by 0.15 to 0.26 mag: excluded. A warm disc, as in young stars' outbursts, would brighten 4.8 µm at least 0.3 mag more than 2.1 µm: not seen. Hot extra light, as from a companion feeding on the star, would shift 1.3 against 1.6 µm by only about 0.15 mag: disfavoured, not excluded. The star looks like an ordinary red clump giant; long-period variables are far more luminous.

**How likely is a lens?** Among about 250,000 stars with a VLT normal level, roughly one lens should stand out, one this strong in every second search. This star is the only candidate; Skydex webb-roman-j174700-lens-candidate was not covered.

**Limits.** The rise was not seen. 30 September is left out (star on a Roman detector's edge). Roman was in commissioning. Dust blocks the red light OGLE and KMTNet observe.

Infrared images from before 19 September 2026, perhaps by PRIME, would help most: a simple lens rises as the mirror image of its fall. A second brightening, observable from February 2027, would speak against a lens.
