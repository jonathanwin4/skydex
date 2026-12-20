---
id: gaia-083726-001811-candidate-triple
name: Candidate co-moving third star near 2MASS J08372671+0018119
short_description: A faint blue source may belong to a known wide pair.
claim: Gaia DR4 3078230862366830848 (B) is a candidate co-moving companion to 3078230858072354432 (A) and possible third member of the published pair with 3078230931087078016 (C).
claim_type: link
kind: candidate co-moving companion
moving: false
discoverer: Jonathan Win (@jonathanwin4)
discovered_date: '2026-12-13'
coords:
  ra_deg: 129.3613350721
  dec_deg: 0.3031529033
identifiers:
- Gaia DR4 3078230858072354432
- Gaia DR4 3078230862366830848
- Gaia DR4 3078230931087078016
- 2MASS J08372671+0018119
- 2MASS J08372496+0018059
- WISEA J083726.71+001811.6
viewer: data-plot
images:
  survey: legacy
  fov_arcsec: 70
  cutout: null
summary_rows:
- label: Inner separation
  value: 0.784 arcsec
- label: Projected outer separation
  value: 8,000 AU
  dim: assuming 300 pc
viewer_data:
  plot:
    mode: scatter
    x_label: PSF template (same image per band)
    y_label: Fitted A-B separation (arcsec)
    series:
    - label: Subaru HSC g
      points:
      - - 1
        - 0.7781
      - - 2
        - 0.7775
      - - 3
        - 0.7792
      - - 4
        - 0.7791
      - - 5
        - 0.7786
    - label: Subaru HSC r
      points:
      - - 1
        - 0.785
      - - 2
        - 0.7833
      - - 3
        - 0.7817
      - - 4
        - 0.7794
      - - 5
        - 0.7856
reproduce:
  command: python3 findings/code/gaia-083726-001811-candidate-triple/analyze.py
  files:
  - path: findings/code/gaia-083726-001811-candidate-triple/analyze.py
    label: Astrometry and two-source fit
  - path: findings/code/gaia-083726-001811-candidate-triple/stars.csv
    label: Gaia measurements of A, B and C
  - path: findings/code/gaia-083726-001811-candidate-triple/field.csv
    label: Gaia comparison field
  - path: findings/code/gaia-083726-001811-candidate-triple/fits.csv
    label: Subaru target and control fits
  - path: findings/code/gaia-083726-001811-candidate-triple/inputs.json
    label: Queries, image URL and original checksums
  - path: findings/code/gaia-083726-001811-candidate-triple/motion.py
    label: Motion and projection tests
  - path: findings/code/gaia-083726-001811-candidate-triple/vis.csv
    label: Visit means
  - path: findings/code/gaia-083726-001811-candidate-triple/ccd.csv
    label: Derived along-scan positions
  - path: findings/code/gaia-083726-001811-candidate-triple/cov.csv
    label: Catalogue covariance blocks
  - path: findings/code/gaia-083726-001811-candidate-triple/paired.csv
    label: Matched A and B scans
  - path: findings/code/gaia-083726-001811-candidate-triple/controls.csv
    label: Field control sums
  - path: findings/code/gaia-083726-001811-candidate-triple/notes.txt
    label: Methods, limitations and reproduction
  data_inputs: Gaia DR4 source and epoch data, Subaru HSC PDR3 via Legacy Surveys
credit:
  observed_by: ESA Gaia / DPAC, Subaru HSC-SSP via Legacy Surveys, Pan-STARRS and DESI
  measured_by: Survey teams and Jonathan Win with OpenAI Codex assistance (GPT-6.3 Astra)
  found_by: Jonathan Win (@jonathanwin4)
data:
  survey: Gaia and Subaru HSC-SSP
  release: Gaia DR4 and HSC PDR3
  usage_rules: Public survey data. Credit Gaia/DPAC and HSC-SSP. Original image linked at source.
known_check:
  date: '2026-12-20'
  sources:
  - SkyDex
  - SIMBAD
  - WDS
  - MSC
  - El-Badry et al.
  - Shariat et al.
  - Gaia DR4 NSS
  - ExoFOP
  - VSX
  - OpenAlex
  - arXiv
  - Zenodo
  - NED
  result: All three sources and A-C are known. No prior explicit A-B association or triple found in the records checked. Priority unresolved.
reported_to: not yet
uat:
- Multiple stars
- Astrometry
---

## Plain-language summary

A faint blue source sits less than an arcsecond from one member of a known wide pair. Five years of Gaia measurements suggest the source moves with its close neighbor.

## Introduction

[El-Badry et al.](https://vizier.cds.unistra.fr/viz-bin/VizieR?-source=J/MNRAS/506/2269) and [Shariat et al.](https://zenodo.org/records/17957444) already link A and C. The proposed addition is B, blended with A in 2MASS.

## Methods

We fitted two sources to [Subaru images](https://www.legacysurvey.org/viewer?ra=129.361335&dec=0.303153&layer=hsc-dr3&zoom=18) using five nearby stars as alternative image profiles. We tested shared motion on 51 Gaia scans measuring both stars, withholding groups of scans in turn.

## Results

Subaru gives 0.7775–0.7856 arcsec across g and r templates, consistent with Gaia’s 0.784 arcsec. B moves relative to A by +0.38 ± 0.54 east and +0.06 ± 0.37 north in mas per year (jackknife errors). Shared motion predicts withheld positions with 2.75 mas RMS error versus 37.95 mas for a background source with zero proper motion.

## Discussion

Blending could bias B’s motion, and C’s positions vary with scan angle. The inferred outer speed depends on the fit, so gravitational binding remains uncertain. Resolved velocities and independent imaging over time could test binding and distinguish a moving interloper.
