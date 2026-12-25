---
id: dso0004-distant-comet-candidate
name: DSO0004
short_description: Candidate comet active 18 au from the Sun, far beyond Saturn, seen by TESS and DECam
claim: 'Candidate distant comet DSO0004: a diffuse moving source with a short tail, on a near-parabolic orbit with q about 17.9 au (e about 1.000, i 55.1 deg, perihelion 2021-09-30), seen in TESS stacks of 2019, 2021 and 2023 and in three DECam single exposures of 2019-2020. Independent red team: about 85% likely a real comet. No known comet or object matches.'
claim_type: new discovery
status: candidate
kind: comet
uat:
- Comets
- Long period comets
- Astrometry
moving: true
discoverer: Frank Liao (@AMongolNamedFrank), with Claude (Anthropic)
discovered_date: '2026-12-17'
viewer: solar-orbit
coords:
  ra_deg: 132.078096
  dec_deg: -20.520793
  epoch_mjd: 58528.14181
identifiers:
- DSO0004 (MPC trkSub)
summary_rows:
- label: orbit
  value: q 17.89 au, e 1.0001 +- 0.0010, i 55.10 deg
  dim: barycentric two-body fit, 24 TESS + 4 DECam head positions; perihelion 2021-09-30
- label: activity
  value: coma and short tail to the W/NW, no point-like nucleus
  dim: DECam 2019-02-14 i, 2019-02-24 r, 2020-02-01 g, each 9 sigma
- label: positions sent
  value: 3 DECam single exposures + 24 TESS stack positions
  dim: TESS (C57) rows may need MPC SARC approval
- label: red team
  value: holds with caveats (about 85% real comet)
  dim: independent fit and pixel check, 2026-12-17
viewer_data:
  export_pill: DSO0004 · candidate comet active at 18 au · q 17.9 au
  dots:
  - - 132.0781
    - -20.52079
    - 18.0
  - - 131.70038
    - -20.20733
    - 18.0
  - - 139.01791
    - -17.73498
    - 18.0
  - - 132.47588
    - -20.77573
    - 18.0
  - - 132.38264
    - -20.72211
    - 18.0
  - - 132.28733
    - -20.66541
    - 18.0
  - - 132.19101
    - -20.60358
    - 18.0
  - - 132.08665
    - -20.53148
    - 18.0
  - - 131.8359
    - -20.32959
    - 18.0
  - - 131.70888
    - -20.21751
    - 18.0
  - - 131.62144
    - -20.1339
    - 18.0
  - - 144.93612
    - -14.09326
    - 18.0
  - - 144.84365
    - -14.03058
    - 18.0
  - - 144.74926
    - -13.96434
    - 18.0
  - - 144.65202
    - -13.89651
    - 18.0
  - - 144.48979
    - -13.76966
    - 18.0
  - - 144.27607
    - -13.58298
    - 18.0
  - - 144.18564
    - -13.50347
    - 18.0
  - - 144.09528
    - -13.41828
    - 18.0
  - - 157.11609
    - -6.72261
    - 18.0
  - - 156.9674
    - -6.60824
    - 18.0
  - - 156.8035
    - -6.49063
    - 18.0
  - - 156.61944
    - -6.33214
    - 18.0
  - - 156.47199
    - -6.20514
    - 18.0
  - - 156.31636
    - -6.07815
    - 18.0
  - - 163.65534
    - -4.00253
    - 18.0
  - - 163.95875
    - -4.05199
    - 18.0
  default_r_au: 18.0
reproduce:
  command: null
  files:
  - path: findings/code/dso0004-distant-comet-candidate/DSO0004_submitted_W84_C57.psv
    label: ADES PSV exactly as sent to the MPC (3 DECam single exposures, 24 TESS stack positions)
  repo: null
  data_inputs: TESS full-frame images (sectors 8, 35, 62, 72, MAST); Legacy Surveys DR11 DECam single exposures; ZTF season stacks (IRSA)
credit:
  observed_by: TESS; DECam archival programmes at CTIO (NOIRLab); ZTF
  measured_by: F. Liao, with Claude (Anthropic)
  found_by: 'F. Liao, with Claude (Anthropic): TESS shift-and-stack search'
data:
  survey: TESS (C57), DECam (W84), ZTF
  release: TESS FFIs (MAST); Legacy Surveys DR11
  usage_rules: Public archival data
known_check:
  date: '2026-12-23'
  sources:
  - MPC CometEls.txt
  - MPC Distant.txt
  - MPChecker
  - MPC isolated tracklet file
  - JPL SBDB and sb_ident
  - SkyBoT
  - Skydex main and open pull requests
  result: No match. The largest q among known comets on 2026-12-17 was 14.1 au (C/2025 D1).
reported_to: 'MPC, submitted 2026-12-17 by F. Liao (submission ID 2026-12-17T06:22:21.430_0000CQCW); CBAT notified 2026-12-17 and 80-column astrometry sent on request; not yet designated'
---

## Plain-language summary
We found what looks like a comet that was active about 18 times farther from the Sun than Earth is, well beyond Saturn, where water ice cannot evaporate. If confirmed it would have one of the largest perihelion distances of any known comet.

## Introduction
Comets active beyond 15 au are rare and tell us which ices drive activity far from the Sun. The largest perihelion among known comets is about 14 au.

## Methods
A TESS shift-and-stack search found a moving source in sector 8 (2019, 39.8 sigma), and its orbit predicted detections in sectors 35, 62 and 72. Difference imaging of DECam single exposures at the predicted places shows a diffuse source with a tail to the west in three frames (2019-02-14 i, 2019-02-24 r, 2020-02-01 g, about 9 sigma each), absent at other dates. An independent red team refitted TESS and DECam separately: a TESS-only orbit predicts all DECam heads with one common offset of about 11 arcsec (the TESS photocentre sits on the tail side).

## Results
A barycentric two-body fit to 24 TESS and 4 DECam head positions gives q 17.89 au, e 1.0001 +- 0.0010, i 55.10 deg, node 170.84, argument of perihelion 333.2, perihelion 2021-09-30 (chi2 49.5 for 56 residuals). DECam alone gives a distance of 17.5 au. Afrho is about 1000-1600 cm.

## Discussion
The red team rates it about 85% likely a real comet. Caveats: only three single-exposure detections, all diffuse, so the astrometry is of a coma centre; the link rests partly on stacked TESS positions and a fitted offset; it faded by about 1.2 mag from 2019 to late 2023 even though perihelion was in 2021; there is no DECam detection after January 2021. The decisive test is a deep image near RA 179.70, Dec +5.85 (2026-12-21, 1 sigma about 7 by 2 arcsec). Viewer dots are the observed positions placed at 18 au.

## Corrections
