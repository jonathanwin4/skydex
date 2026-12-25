---
parent: jupiter-itf-2011-2026
id: as09c2b-cfht-decam
title: 33 archival positions extend as09c2b back to February 2003
kind: follow-up
author: Anton Sibilev (@Recoil77)
date: '2026-12-22'
summary: James Mifflin’s published orbit for case K matches 33 archival positions on 11 additional nights with 0.481″ radial RMS without refitting. The proposed arc spans 22.83 years.
evidence:
- label: Original linkage
  value: James Mifflin · case K · 17 ITF positions on 8 nights
- label: Additional astrometry
  value: 19 CFHT/MegaCam · 14 Blanco/DECam
- label: Fixed K orbit
  value: 0.481″ radial RMS · largest offset 0.879″
- label: Combined fit
  value: 50 positions · 19 nights · 0.304″ radial RMS
- label: Outside the fit
  value: Overlapping 2009 WFI data and tentative DECam detections
images:
  cutout: findings/followups/jupiter-itf-2011-2026/assets/as09c2b-cfht-decam/cfht.webp
  cutout_label: 24 February 2003 · CFHT/MegaCam · r band · gold arcs mark the fixed K prediction
  crosshair: false
  figure: findings/followups/jupiter-itf-2011-2026/assets/as09c2b-cfht-decam/case-k.png
  figure_caption: Measured positions relative to the fixed K prediction. Each point represents one exposure. The dashed circle has a radius of 1″.
reproduce:
  command: python3 findings/followups/jupiter-itf-2011-2026/code/as09c2b-cfht-decam/audit.py
  files:
  - path: findings/followups/jupiter-itf-2011-2026/code/as09c2b-cfht-decam/NOTES.md
    label: Methods, file guide, source credits and commands
  - path: findings/followups/jupiter-itf-2011-2026/code/as09c2b-cfht-decam/audit.py
    label: Offline checks of the recorded tables
  - path: findings/followups/jupiter-itf-2011-2026/code/as09c2b-cfht-decam/project.py
    label: Compute directions from the published state with DE440s
  - path: findings/followups/jupiter-itf-2011-2026/code/as09c2b-cfht-decam/additions.csv
    label: All 33 extra centroids, photometry, flags and residuals
  - path: findings/followups/jupiter-itf-2011-2026/code/as09c2b-cfht-decam/case-k.csv
    label: Projection of the published orbit, signed offsets and controls
  - path: findings/followups/jupiter-itf-2011-2026/code/as09c2b-cfht-decam/frames.csv
    label: Archive cutout URLs, exposure metadata and digests
  - path: findings/followups/jupiter-itf-2011-2026/code/as09c2b-cfht-decam/cfht.py
    label: Render the three February 2003 CFHT frames from CADC cutouts
  - path: findings/followups/jupiter-itf-2011-2026/code/as09c2b-cfht-decam/cfht-plates.csv
    label: Field-star calibration, detector centroids and stable cutout checksums
  - path: findings/followups/jupiter-itf-2011-2026/code/as09c2b-cfht-decam/figure.py
    label: Redraw the residual diagram
  - path: findings/followups/jupiter-itf-2011-2026/code/as09c2b-cfht-decam/selection.csv
    label: Selection of 33 measurements from the 72 examined frames
  - path: findings/followups/jupiter-itf-2011-2026/code/as09c2b-cfht-decam/depth.csv
    label: Depth checks on representative DECam images
  - path: findings/followups/jupiter-itf-2011-2026/code/as09c2b-cfht-decam/subaru-fields.csv
    label: Possible Subaru fields from a sky-coverage proxy
  - path: findings/followups/jupiter-itf-2011-2026/code/as09c2b-cfht-decam/rubin-cut.json
    label: Scope of the limited Rubin check
  - path: findings/followups/jupiter-itf-2011-2026/code/as09c2b-cfht-decam/fits.json
    label: Local input and extended states, covariances and alternative dynamics
  - path: findings/followups/jupiter-itf-2011-2026/code/as09c2b-cfht-decam/comparison-fields.csv
    label: Same-sky checks and displayed comparison frames
  - path: findings/followups/jupiter-itf-2011-2026/code/as09c2b-cfht-decam/excluded-nights.csv
    label: Weak and excluded groups
  - path: findings/followups/jupiter-itf-2011-2026/code/as09c2b-cfht-decam/motion.csv
    label: Motion over each of the eleven added nights
  - path: findings/followups/jupiter-itf-2011-2026/code/as09c2b-cfht-decam/local-residuals.csv
    label: Residuals for the local 17- and 50-position fits
  - path: findings/followups/jupiter-itf-2011-2026/code/as09c2b-cfht-decam/withheld.csv
    label: Position omissions grouped by season, night or station
  - path: findings/followups/jupiter-itf-2011-2026/code/as09c2b-cfht-decam/matched-tests.csv
    label: Matched tests on the original nights and seasons
  - path: findings/followups/jupiter-itf-2011-2026/code/as09c2b-cfht-decam/weak-checks.csv
    label: Sensitivity to removal of individual positions
  - path: findings/followups/jupiter-itf-2011-2026/code/as09c2b-cfht-decam/wfi-frames.csv
    label: ESO WFI frame list and calibration
  - path: findings/followups/jupiter-itf-2011-2026/code/as09c2b-cfht-decam/wfi-controls.csv
    label: Moving, stationary and reversed WFI controls
  - path: findings/followups/jupiter-itf-2011-2026/code/as09c2b-cfht-decam/wfi-subtractions.csv
    label: WFI split and sky-subtraction checks
  - path: findings/followups/jupiter-itf-2011-2026/code/as09c2b-cfht-decam/tentative.csv
    label: Isolated 2021 DECam measurement outside the fit
  - path: findings/followups/jupiter-itf-2011-2026/code/as09c2b-cfht-decam/single-checks.csv
    label: Same-sky controls for the 2021 DECam measurement
  data_inputs: Parent K state and ITF positions, CADC CFHT/MegaCam, NOIRLab Blanco/DECam, ESO 083.A-9203(A), MPC station constants and JPL DE440s. See NOTES.md for the independent propagation command.
---

## A moving source in February 2003

James Mifflin first linked the 17 ITF observations of **as09c2b** (case K). I measured 33 additional positions on 11 nights. The earliest three come from CFHT/MegaCam on **24 February 2003**, more than eight years before the first ITF position in the linkage.

Over 34.9 minutes the source moved **8.07″**. Mifflin’s published orbit predicts **8.15″**. The displacement vectors differ by 0.16″. The source is faint in the third exposure (PSF S/N 2.9). The first two alone show 3.45″ of motion in 15 minutes, against 3.50″ predicted.

## Testing the published orbit

I searched using a separate fit to the same 17 ITF positions. I measured individual centroids near a common moving peak and retained 33 of 72 frames. The comparison with Mifflin’s fixed orbit is retrospective. Measurements from the same night can share errors.

The 19 CFHT and 14 DECam positions give **0.481″ radial RMS** against that orbit. Requiring at least two positions per night with S/N ≥ 3.5 leaves 19 on six nights, including 24 February 2003, with 0.499″ RMS. The DECam measurements average 0.35″ east and 0.41″ north of the prediction.

The images support a **22.83-year arc**. I withheld each original ITF season in turn. In a model that resolves the Galilean moons, adding the archival positions reduced the prediction error for 2022 and increased it for the other three seasons.

I would welcome independent measurements of **691381p, 691385p and 691391p** (CFHT programme 03AH55, CCD 03), especially the third exposure.

[All 33 image comparisons](https://sso.fullnode.pro/n-sats/mlj01/#images) · [Measurements and flags](https://sso.fullnode.pro/n-sats/mlj01/MLJ01-additions.csv) · [Observing teams and sources](https://sso.fullnode.pro/n-sats/#sources)
