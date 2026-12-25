---
id: decam-tno-t5b210
name: "T5B210, a trans-Neptunian candidate seen by DECam and CFHT/MegaCam"
short_description: "DECam and CFHT/MegaCam independently recorded the same faint object moving beyond Neptune."
claim: "DECam on seven nights in 2013–2016 and CFHT/MegaCam on three nights in 2014–15 independently detected trans-Neptunian candidate T5B210. A joint fit to 27 DECam and 4 CFHT/MegaCam positions gives a barycentric semimajor axis of 46.8976 ± 0.0068 AU (formal 1σ)."
claim_type: new discovery
status: candidate
kind: trans-neptunian-object
uat:
  - Trans-Neptunian objects
  - Kuiper belt
  - Orbit determination
  - Astrometry
moving: true
discoverer: "Josh Ludan (@JMRLudan), with AI agents (Claude, Gemini)"
discovered_date: "2026-12-22"
viewer: solar-orbit
coords:
  ra_deg: 209.7850875
  dec_deg: -10.3986177
  epoch_mjd: 56386.36384465428
identifiers:
  - "T5B210"
images:
  cutouts:
    - src: "findings/assets/decam-tno-t5b210/49509.webp"
      label: "2013-04-04 08:55 UTC · DECam S5 i (9.9σ)"
      crosshair: [0.5, 0.5]
    - src: "findings/assets/decam-tno-t5b210/8568.webp"
      label: "2014-04-23 03:12 UTC · DECam S23 VR (8.4σ)"
      crosshair: [0.5, 0.5]
    - src: "findings/assets/decam-tno-t5b210/9307.webp"
      label: "2014-04-24 03:48 UTC · DECam S23 VR (11.5σ)"
      crosshair: [0.5, 0.5]
    - src: "findings/assets/decam-tno-t5b210/9293.webp"
      label: "2014-04-25 03:49 UTC · DECam S23 VR (11.4σ)"
      crosshair: [0.5, 0.5]
    - src: "findings/assets/decam-tno-t5b210/9151.webp"
      label: "2014-04-26 02:20 UTC · DECam S23 VR (9.6σ)"
      crosshair: [0.5, 0.5]
    - src: "findings/assets/decam-tno-t5b210/1715382p.webp"
      label: "2014-05-22 09:44 UTC · CFHT/MegaCam ext 8 r.MP9601 (7.0σ)"
      crosshair: [0.5, 0.5]
    - src: "findings/assets/decam-tno-t5b210/1716265p.webp"
      label: "2014-05-28 09:03 UTC · CFHT/MegaCam ext 8 r.MP9601 (8.5σ)"
      crosshair: [0.5, 0.5]
    - src: "findings/assets/decam-tno-t5b210/1796055p.webp"
      label: "2015-04-19 10:02 UTC · CFHT/MegaCam ext 18 r.MP9602 (12.9σ)"
      crosshair: [0.5, 0.5]
    - src: "findings/assets/decam-tno-t5b210/1796070p.webp"
      label: "2015-04-19 11:38 UTC · CFHT/MegaCam ext 18 r.MP9602 (13.6σ)"
      crosshair: [0.5, 0.5]
    - src: "findings/assets/decam-tno-t5b210/27468.webp"
      label: "2016-05-01 05:43 UTC · DECam N1 VR (7.3σ)"
      crosshair: [0.5, 0.5]
    - src: "findings/assets/decam-tno-t5b210/27492.webp"
      label: "2016-05-03 06:15 UTC · DECam N1 VR (7.9σ)"
      crosshair: [0.5, 0.5]
  fov_arcsec: 16
  scale_label: '16″ × 16″ DECam and CFHT/MegaCam single exposures (north up, east left)'
summary_rows:
  - label: Observations
    value: "31 positions on 10 nights from two instruments"
    dim: "27 DECam · 4 CFHT/MegaCam · 2013–2016"
  - label: Barycentric orbit
    value: "a = 46.8976 ± 0.0068 AU"
    dim: "q = 40.4583 ± 0.0040 AU"
  - label: Fit
    value: "0.071″ per coordinate · 0.100″ radial RMS"
    dim: "χ² = 14.994 for 56 degrees of freedom"
viewer_data:
  export_pill: "T5B210 · DECam + CFHT/MegaCam"
  el:
    a: 46.897551321857534
    e: 0.13730405722467048
    i: 2.4396145524607262
    node: 72.18592685258622
    peri: 164.27556056841524
    M0: 341.84206040774075
    n: 0.0030709277962088014
    epoch: 2456772.115608116
  obs_jd:
    - 2456386.86384465
    - 2456386.86649000
    - 2456386.87178678
    - 2456770.63350863
    - 2456770.63674628
    - 2456770.63992848
    - 2456770.64311410
    - 2456771.65237656
    - 2456771.65560573
    - 2456771.65884330
    - 2456771.66207562
    - 2456771.66534045
    - 2456772.64952366
    - 2456772.65603798
    - 2456772.65927904
    - 2456772.66250627
    - 2456773.58486464
    - 2456773.58811704
    - 2456773.59133087
    - 2456773.59450912
    - 2456773.59770760
    - 2456799.90562597
    - 2456805.87773492
    - 2457131.91871465
    - 2457131.98487653
    - 2457509.72882037
    - 2457509.73201230
    - 2457509.73844392
    - 2457509.74162966
    - 2457511.76104001
    - 2457511.76420832
reproduce:
  command: "python3 -I -B findings/code/decam-tno-t5b210/verify.py"
  files:
    - path: findings/code/decam-tno-t5b210/verify.py
      label: "Standard-library orbit refit, covariance and astrometry checks"
    - path: findings/code/decam-tno-t5b210/astrometry.csv
      label: "DECam measurements, exposure identifiers, W84 observer vectors and off-night tests"
    - path: findings/code/decam-tno-t5b210/astrometry_568.csv
      label: "CFHT/MegaCam measurements, 568 observer vectors and DECam-only predictions"
    - path: findings/code/decam-tno-t5b210/astrometry.psv
      label: "DECam W84 ADES as submitted to the MPC on 2026-12-21"
    - path: findings/code/decam-tno-t5b210/T5B210_568.psv
      label: "CFHT/MegaCam 568 ADES as submitted to the MPC on 2026-12-21"
    - path: findings/code/decam-tno-t5b210/orbit.json
      label: "Joint and DECam-only barycentric fits, formal covariances and calibration assumptions"
    - path: findings/code/decam-tno-t5b210/searches.json
      label: "Catalogue and archive search log with rejected associations"
  data_inputs: "NOIRLab DECam InstCal exposures and masks, NOIRLab Source Catalog DR2, CADC CFHT/MegaCam r images (14AP05 and 15AP05), Gaia DR3 and Legacy Surveys DR10."
credit:
  observed_by: "CTIO Blanco 4 m / DECam (MPC W84) via NOIRLab Astro Data Archive and CFHT 3.6 m / MegaCam (MPC 568), programs 14AP05 and 15AP05 (Outer Solar System Origins Survey, PI Brett Gladman), CFHT Queue Service Observing Team, via the CADC archive"
  measured_by: "Josh Ludan, with AI agents (Claude, Gemini)"
  found_by: "Josh Ludan (@JMRLudan), with AI agents (Claude, Gemini)"
data:
  survey: "CTIO DECam (NOIRLab Astro Data Archive) and CFHT/MegaCam (CADC)"
  release: "Public DECam InstCal and MegaCam 14AP05 and 15AP05 images, NSC DR2, Gaia DR3 and Legacy Surveys DR10"
  usage_rules: "Public archival observations only."
known_check:
  date: "2026-12-22"
  sources: "Live MPC MPChecker and MPC distant-object orbit list (2026-12-22), MPCORB (including poorly determined orbits) and MPC ITF of 2026-12-16 and 2026-12-19, OSSOS full data release (arXiv:1805.11740), JPL SBDB and Horizons, SkyBoT, OrbitSift, GCT, Skydex positions and element tables including open pull requests (2026-12-22), and CADC SSOIS"
  result: |
    On 2026-12-22, live MPChecker listed no object matching T5B210 in position and motion on any of the ten DECam and CFHT nights. Only two asteroids fell within 60″, 2016 HT48 (17″) and 256818 (41″), both on May 3, 2016 and moving about 12 times faster.
    No compatible orbit appears in the MPC list of 10,376 distant objects of that day, and no reported tracklet surfaced.
    CADC SSOIS located the CFHT coverage. Those frames were taken by the OSSOS survey, whose published tables of 949 detections, including ones it could not track, contain no match. An unpublished detection by that survey cannot be excluded.
    T5B210 is a local label. Both batches were sent to the MPC on 2026-12-21 and were still in its processing queue on 2026-12-22.
    See findings/code/decam-tno-t5b210/searches.json for dates, coverage and comparisons.
reported_to: "IAU Minor Planet Center, 2026-12-21, submissions 2026-12-21T14:17:35.934_0000CRNP (27 W84 positions) and 2026-12-21T17:59:39.825_0000CROx (4 station 568 positions), both still in the processing queue on 2026-12-22"
---
## Plain-language summary

DECam in Chile and CFHT/MegaCam in Hawaiʻi independently recorded a faint object that appears to orbit beyond Neptune. Two MegaCam images taken just over an hour and a half apart show it moving across the sky almost exactly as the DECam observations predicted.

## Introduction

As Earth circles the Sun, a distant object’s apparent motion against the stars changes with the season. By sampling the path of T5B210 between the 2014 and 2016 DECam observations, the CFHT images reduce the formal uncertainty in the semimajor axis from 0.075 to 0.0068 AU.

## Methods

We linked detections in the NOIRLab Source Catalog, checked the individual DECam images and masks, and used the DECam orbit to predict where to look in public MegaCam images from the Canadian Astronomy Data Centre. We measured source centers relative to Gaia DR3 stars and fitted a barycentric two-body orbit accounting for light travel time and each observatory’s position. To test for stationary sources, we measured the brightness at each April 2015 position in the other exposure and found no signal above 3σ; the May 2014 positions have no repeat images.

## Results

CFHT/MegaCam supplied four positions on three nights in 2014–15, including a pair on April 19, 2015, showing 4.967″ of motion in 95.27 minutes against a DECam prediction of 4.939″, a difference well within the 0.16″ measurement error. Together with 27 DECam positions on seven nights, the measurements span 1,124.90 days from April 4, 2013 to May 3, 2016. The joint fit gives a semimajor axis of 46.8976 ± 0.0068 AU, eccentricity of 0.137304 ± 0.000166 and inclination of 2.439615° ± 0.000248°, with a barycentric perihelion distance of 40.4583 ± 0.0040 AU.

## Discussion

The shallow tilt and modest eccentricity are consistent with a Kuiper belt orbit, but the two April 2015 images share three reference stars, so the formal uncertainties may miss a common calibration shift. The May 22, 2014, detection emerged only after we remodeled the background beside a nearby star. Without it, the semimajor axis is 46.901 ± 0.008 AU. We also left out eight CFHT images from 2016–17 because we had no Gaia calibration for them, although seven show a source near the predicted position. At the next opposition, two r-band exposures with Subaru’s Hyper Suprime-Cam several hours apart could test whether a source at the predicted position also matches the predicted speed and direction.
