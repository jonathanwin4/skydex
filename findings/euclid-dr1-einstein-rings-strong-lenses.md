---
id: euclid-dr1-einstein-rings-strong-lenses
name: "85 Space-Resolved Strong Gravitational Lens & Einstein Ring Candidates"
batch_count: 85
short_description: "Euclid images reveal possible rings and arcs around 85 galaxies. In 46 fields, DESI sees two redshifts."
subtitle: "39 deep-field imaging candidates and 46 selected with DESI spectra"
claim: "Euclid DR1 imaging at 0.16″ resolution yields 39 independently regraded deep-field candidates and 46 distinct DESI DR1 fiber selections. Of the latter, 28 have estimated angular radii below 1″."
claim_type: archival survey
status: candidate
kind: strong-lens-candidates
uat:
  - Strong gravitational lensing
  - Einstein rings
  - Galaxy spectroscopy
moving: false
discoverer: "Brian Jordan (@bcjordan)"
discovered_date: "2026-12-24"
viewer: figure
coords: null
images:
  figure: findings/assets/euclid-dr1-einstein-rings-strong-lenses/hero_einstein_ring_wall.webp
  figure_caption: "Sixteen Euclid DR1 imaging candidates in 5.3″ fields. VIS intensity with relative NISP J and H contrast. Bars span 2″."
  crosshair: false
  cutout_label: "Euclid DR1 VIS and NISP imaging"
  scale_label: "VIS resolution 0.16″ · 2″ scale bars"
  cutouts:
    - src: findings/assets/euclid-dr1-einstein-rings-strong-lenses/hero_einstein_ring_wall.webp
      label: "Sixteen deep-field ring and arc candidates"
    - src: findings/assets/euclid-dr1-einstein-rings-strong-lenses/euclid_gold_a_complete_atlas.webp
      label: "All 39 Gold-A imaging candidates in 6.9″ fields"
    - src: findings/assets/euclid-dr1-einstein-rings-strong-lenses/euclid_desi_subarcsec_lenses.webp
      label: "Twelve Euclid fields and the redshifts and estimated radii of all 46 DESI selections"
    - src: findings/assets/euclid-dr1-einstein-rings-strong-lenses/lensing_geometry_and_calibration.webp
      label: "Idealized lens geometry, Q1 recovery, null samples and radius calibration"
summary_rows:
  - label: Imaging sample
    value: "39 Gold-A candidates"
    dim: "36 Euclid photometric redshifts, five flagged. Two DESI and one SDSS foreground spectra."
  - label: Fiber sample
    value: "26 grade A and 20 grade B"
    dim: "Emitter redshift estimates span 0.292–1.449. Median angular radius 0.895″."
  - label: Visual recovery
    value: "147 of 253 Q1 grade A systems"
    dim: "58.1% at the review cut, below the 80% target."
  - label: Lens models
    value: "No certified radii"
    dim: "Eight of ten published Q1 radii recovered within 15%."
credit:
  observed_by: "ESA / Euclid Consortium, DESI Collaboration and Sloan Digital Sky Survey"
  catalogs: "Euclid Q1 Strong Lensing Discovery Engine, Q1 Golden Lenses, Bergamini et al. cluster tables, ECLIPSE and Lenscat"
  analyzed_by: "Brian Jordan (@bcjordan)"
data:
  survey: "Euclid, DESI and SDSS"
  release: "Euclid DR1 VIS, NISP, MER and PHZ products, DESI DR1 coadded spectra and SDSS DR17 spectroscopy"
  usage_rules: "Derived measurements and display cutouts from public survey releases. Original survey attribution and data policies apply."
known_check:
  date: "2026-12-24"
  sources:
    - "Euclid Q1 discovery catalog and supplements, Golden Lenses and cluster Tables 1 and A.1"
    - "ECLIPSE DR1, AgileLens, Lenscat, SuGOHI, GLUE and COWLS"
    - "DESI single-fiber search, DR1 strong lensing catalog and DR2 outliers"
  result: "No deep-field selection lies within 30″ of a checked center in the 101,144-row compilation or 83 Q1 cluster centers. No fiber selection matches the earlier 80,335 rows within 10″. The Li et al. faint DR1 list was unavailable. Priority remains uncertain."
reported_to: "not yet"
reproduce:
  command: "python3 findings/code/euclid-dr1-einstein-rings-strong-lenses/verify.py"
  files:
    - path: findings/code/euclid-dr1-einstein-rings-strong-lenses/catalog.csv
      label: "85 positions, survey IDs, redshifts, grades, flags and exploratory angular radii"
    - path: findings/code/euclid-dr1-einstein-rings-strong-lenses/radius_controls.csv
      label: "Published Q1 and simulated reference radii paired with fitted values"
    - path: findings/code/euclid-dr1-einstein-rings-strong-lenses/verify.py
      label: "Column notes, spherical duplicate check, sample statistics and radius calibration"
  repo: null
  data_inputs: "Euclid DR1 tile and object IDs or ICRS positions, DESI DR1 TARGETIDs and SDSS DR17 matches. Verification uses the derived tables and recorded aggregate counts."
---

## Plain-language summary

A foreground galaxy can bend the light of a more distant galaxy into arcs or even a ring. We found 85 places to test that interpretation in Euclid images, including 46 where a single DESI spectrum shows evidence for two galaxies at different distances.

## Introduction

A nearly complete ring like the one suggested around E17 offers a way to measure the mass enclosed by the images once the geometry is known. Partial arcs are harder to interpret because spiral arms, tidal debris and unrelated companions can trace similar curves.

## Methods

A neural network scored 1,671,270 Euclid DR1 deep-field targets at 0.16″ VIS resolution. After grouping detections within 2″ and excluding listed centers within 10″, we reviewed the highest-scoring 1,800 eligible targets alongside controls. Separately, we searched 185,907 DESI DR1 galaxy spectra for multiple emission lines or a resolved [O II] doublet more than 0.10 in redshift behind the foreground, then inspected 163 priority fields, including known systems, before and after subtracting galaxy light.

## Results

A second AI reviewer, with labels masked, judged 89 of 91 original imaging grade A systems plausible or better (97.8%) and assigned 41 the highest visual grade. A retrospective 30″ screen against 101,144 entries and 83 [Q1 cluster centers](https://doi.org/10.1051/0004-6361/202554577) removed two, leaving 39 Gold-A candidates without secure source redshifts. The DESI search retained 46 candidates with estimated radii of 0.27–1.48″, including 28 below 1″, and no pair in the combined catalog lies within 10″.

| Control | Frozen threshold | Review cut |
|---|---:|---:|
| [Q1 grade A](https://zenodo.org/records/15025832) detected | 232/253 | 220/253 |
| Q1 grade A detected and visually graded A or B | 153/253 | 147/253 |
| Simulated lenses detected | 576/1,189 | 433/1,189 |
| Spirals graded A or B | Incomplete | 8/110,437 (0.007%) |
| Shifted fields graded A or B | 0/1,183 | 0/1,183 |

## Discussion

Including visual grading reduced Q1 recovery below the 80% target at both cuts, and the final Gold-A selection lacks matched controls, so the null rates cannot establish purity. Single-component singular isothermal ellipsoid fits recovered only 8/10 [published radii](https://zenodo.org/records/21345571) within 15% despite a median absolute error of 1.42%, and only 3/10 among detected simulations, leaving all radii exploratory. Independent image review found no unambiguous lens among the 26 DESI grade A candidates, so spatially resolved spectra should test whether opposing arcs share the same emission lines before mass modeling.
