---
id: outer-solar-system-decam-euclid-survey
name: "Forty Distant Objects in Archival DECam Images, With Limits on Sednoids and Active Asteroids"
batch_count: 40
short_description: "Archive images show 40 faint objects 34–50 AU away. Deeper searches confirm no new sednoid or active asteroid."
subtitle: "6 objects seen on three nights · 34 seen on two · 0 confirmed beyond 70 AU · 0 of 2,857 asteroids newly active"
claim: "Stacking archival DECam images reveals 40 moving objects at estimated distances of 34–50 AU with no catalogue or public match found, six of them seen on three nights and reported to the Minor Planet Center. A separate search for objects at 70–400 AU confirms none and sets a 95% limit of 0.68 per square degree at magnitude 24.0–24.5. A Euclid DR1 search of 2,857 known asteroids finds no new activity."
claim_type: new discovery
status: candidate
kind: outer-solar-system-survey
uat:
  - "Trans-Neptunian objects"
  - "Kuiper belt"
  - "Detached objects"
  - "Asteroids"
moving: true
discoverer: "Brian Jordan (@bcjordan)"
discovered_date: "2026-12-24"
viewer: figure
coords: null
images:
  figure: findings/assets/outer-solar-system-decam-euclid-survey/hero_outer_solar_system_tno.webp
  figure_caption: "Oblique view of the outer Solar System with 40 imaged objects, the distant-search fields and three known sednoid orbits. Right: second-night DECam stacks of the six reported objects, and recovery of injected objects at 70–300 AU in fields D5, D7 and D8."
  crosshair: false
  scale_label: "Dashed rings at 50, 70 and 100 AU. Each stamp is about 6.6 arcsec wide"
  cutouts:
    - src: findings/assets/outer-solar-system-decam-euclid-survey/hero_outer_solar_system_tno.webp
      label: "Positions of 40 imaged objects, with real detections and search sensitivity"
    - src: findings/assets/outer-solar-system-decam-euclid-survey/v9_shiftstack_calibration_and_detections.webp
      label: "Distant search: false-detection control, recovery of injected objects, real example triggers and limits"
    - src: findings/assets/outer-solar-system-decam-euclid-survey/decam_tno_orbits_and_cutouts.webp
      label: "Six objects on two nights each, with the distances and magnitudes of the full sample"
    - src: findings/assets/outer-solar-system-decam-euclid-survey/euclid_active_asteroid_limit.webp
      label: "Euclid asteroid and comet images, injected activity recovered and limits on the active fraction"
identifiers:
  - "E25FL04"
  - "E25FL05"
  - "E25FL35"
  - "E23L01"
  - "E23L02"
  - "E23L04"
summary_rows:
  - label: distant objects
    value: "40 with inspected images"
    dim: "34–50 AU, approximate magnitude 23.9–25.9; 7 more have no image to check and are not counted"
  - label: reported to the MPC
    value: "6 objects, 18 positions"
    dim: "three nights each over 46–55 days; accepted into processing, no designations yet"
  - label: beyond 70 AU
    value: "0 confirmed from 776 candidates"
    dim: "95% limit <0.68 per deg² at magnitude 24.0–24.5, or <0.43 if the one unresolved candidate is false"
  - label: distant-search depth
    value: "half recovered near magnitude 25"
    dim: "41 of 62 injections recovered at magnitude 24.0–25.5; none of 60 fainter ones"
  - label: active asteroids
    value: "0 new among 2,857"
    dim: "<0.11% active at 26 mag arcsec⁻², where 323 of 340 injected comae were recovered"
reproduce:
  command: "python3 findings/code/outer-solar-system-decam-euclid-survey/verify.py"
  files:
    - path: findings/code/outer-solar-system-decam-euclid-survey/verify.py
      label: "Offline check of the counts, recovery rates and limits (standard library)"
    - path: findings/code/outer-solar-system-decam-euclid-survey/submitted_astrometry.csv
      label: "18 positions of the six reported objects"
    - path: findings/code/outer-solar-system-decam-euclid-survey/submitted_objects.csv
      label: "Distance, preliminary inclination and MPC submission ID of the six objects"
    - path: findings/code/outer-solar-system-decam-euclid-survey/tno_objects.csv
      label: "All 47 objects, with the 7 lacking images marked"
    - path: findings/code/outer-solar-system-decam-euclid-survey/excluded_overlaps.csv
      label: "Nine objects removed because others had found them"
    - path: findings/code/outer-solar-system-decam-euclid-survey/tno_survey_fields.csv
      label: "Eight two-night fields and their false-link control"
    - path: findings/code/outer-solar-system-decam-euclid-survey/distant_search_fields.csv
      label: "Eight distant-search fields, false-detection control and zero points"
    - path: findings/code/outer-solar-system-decam-euclid-survey/distant_search_injections.csv
      label: "335 injected objects"
    - path: findings/code/outer-solar-system-decam-euclid-survey/distant_search_candidates.csv
      label: "Verdict on each of the 776 candidates"
    - path: findings/code/outer-solar-system-decam-euclid-survey/distant_search_limits.csv
      label: "95% limits by magnitude"
    - path: findings/code/outer-solar-system-decam-euclid-survey/euclid_activity_limits.csv
      label: "Euclid injection recovery and activity limits"
  repo: null
  data_inputs: "Public NOIRLab Astro Data Archive DECam InstCal images, NSC DR2 photometry, Euclid DR1 VIS calibrated exposures and Minor Planet Center orbits. The verifier uses the attached tables and does not refit images."
credit:
  observed_by: "DECam on the Blanco 4 m (MPC W84), including programs 2025B-213846 (PI S. Pandey), 2023A-423737 (H.-W. Lin and D. Gerdes), 2021A-0062 (H.-W. Lin), 2022A-998307, 2022B-563562, 2016A-0302, 2019A-0337, 2020B-0201 and the Dark Energy Survey; ESA Euclid"
  measured_by: "Brian Jordan (@bcjordan), with AI-assisted analysis"
  found_by: "Brian Jordan (@bcjordan), with AI-assisted analysis"
  earlier_work: "D. Stasiulis (@xndanius) reported eight overlapping objects first; Huang et al. list a likely ninth; the Cao team (@pmcao) searched the same Neptune images"
data:
  survey: "NOIRLab DECam archive and Euclid DR1 VIS"
  release: "DECam InstCal images from 2013–2025; Euclid DR1"
  usage_rules: "Public archival images. Positions are given only for the six objects already reported to the MPC."
known_check:
  date: "2026-12-24"
  sources:
    - "MPC outer-object, distant-object and isolated-detection files of 2026-12-24"
    - "MPC near-duplicate service and JPL small-body identification for the reported objects"
    - "Published DECam object lists on Zenodo and Hugging Face"
    - "SkyDex findings on main"
  result: "Nine of the original 53 two-night objects matched work by others and were removed. No match was found for the six reported objects. Others in the sample lie a few arcminutes from poorly known objects and could still prove to be known."
reported_to: "Minor Planet Center, 2026-12-21 (E25FL04) and 2026-12-24 (the other five). Submission IDs are in submitted_objects.csv. No designations assigned yet."
---

## Plain-language summary

Adding many archival telescope images along the path of a slow-moving object brings out bodies too faint to see in any single frame. This work found 40 such objects in the Kuiper Belt, while two related searches found no new object beyond 70 AU and no new comet-like activity on 2,857 asteroids.

## Introduction

Public archives hold deep images taken for other purposes, and many contain unreported Solar System objects. This entry combines three searches of such images: one for Kuiper Belt objects, one for much more distant bodies like Sedna, and one for asteroids that shed dust.

## Methods

**Kuiper Belt objects.** Images from two nights in each of eight DECam fields were shifted and added over a grid of motions, then linked between nights. A ninth field from 2023 supplied three more objects. The survey recovered 47 known bodies, and none of 56 trials with shifted positions gave a false link in the seven accepted fields. One crowded field was rejected.

**Distant objects.** Eight fields spanning 30–57 days were searched along curved paths for objects at 70–400 AU, across detector boundaries. The same search with reversed parallax measures false detections, and 335 injected objects measure completeness. Magnitudes use stars from NSC DR2.

**Active asteroids.** The trail of each known asteroid was modelled and removed from Euclid exposures, and the remaining light was tested for a coma or tail.

## Results

**Six objects have been seen on three nights and were reported to the MPC.** Two of them, E25FL04 and E23L04, have steeply tilted orbits.

| Object | Magnitude | Distance (AU) | Inclination | Arc (days) |
|---|---:|---:|---:|---:|
| E25FL04 | 24.9 | 45 | 56° | 45.8 |
| E25FL05 | 25.4 | 48 | 3° | 45.8 |
| E25FL35 | 25.6 | 39 | 39° | 45.8 |
| E23L01 | 25.4 | 38 | 13° | 54.8 |
| E23L02 | 24.4 | 36 | 14° | 54.8 |
| E23L04 | 25.0 | 46 | 51° | 54.8 |

Another 34 objects have clean images on two nights but no third night strong enough to report.

**No object beyond 70 AU is confirmed.** Of 776 candidates, 588 appear in only one of the two halves of the data and 181 more failed inspection by eye. One is a ring-shaped reflection. Five in the noisy fields D1–D3 and one in D8 remain unconfirmed.

The limits use only D5, D7 and D8, which cover 7.51 deg² of independent sky.

| Magnitude | Injections recovered | 95% limit, D8 candidate real (per deg²) | 95% limit, D8 candidate false (per deg²) |
|---|---:|---:|---:|
| 24.0–24.5 | 16 of 17 | 0.68 | 0.43 |
| 24.5–25.0 | 15 of 18 | 0.76 | 0.48 |
| 25.0–25.5 | 10 of 27 | 1.76 | 1.11 |

**No new active asteroid was found.** At 95% confidence, fewer than 0.11% of asteroids like these showed a coma of 26 mag arcsec⁻². The limit weakens to 0.16% at 27, and the search has almost no sensitivity at 28.

## Discussion

**The Kuiper Belt objects are candidates.** Three nights fix the distance and roughly the inclination, but not the size or shape of the orbit. The third-night images are not shown here. Magnitudes in this part were not calibrated against a star catalogue and may be too faint by several tenths. Positions of the 41 unreported objects are withheld until they have more nights.

**Other observers were first on part of this sample.** Eight objects had already been reported to the MPC by D. Stasiulis, and one more probably matches a published candidate. All nine are excluded. The teams who took these images may publish deeper analyses of their own.

**The distant-object limits are modest.** They are weaker than those of the earlier [82 deg² survey](https://skydex.org/decam-cfht-sednoid-upper-limit-survey) and should not be added to them, because some fields may overlap. The new element is following objects across detector boundaries over long time spans: in D4, D5, D7 and D8, 40 of 53 such injections brighter than magnitude 25 were recovered. Fields D1–D3 had too many false detections to set a limit, D6 recovered 3 of 42 injections, and D4 repeats the sky of D7.

**The Euclid result has three main caveats.** The DR1 cosmic-ray flag covers moving objects, so applying it as supplied hides the asteroids and even whole comae. Much of the sample had already been examined in the [Euclid Ecliptic Survey paper](https://arxiv.org/abs/2612.13845). Four of five known comets were recovered, but they were also used to develop the method.

A fourth night for each reported object, ideally a year from the others, would settle its orbit. New images of the D8 candidate would settle whether it is real.
