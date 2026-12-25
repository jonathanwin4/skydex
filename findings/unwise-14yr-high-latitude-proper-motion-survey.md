---
id: unwise-14yr-high-latitude-proper-motion-survey
name: "14-Year unWISE High-Ecliptic-Latitude Shift-and-Stack Proper-Motion Survey (808 Deep Tiles)"
short_description: "14-yr unWISE shift-and-stack search (808 deep tiles): 7/7 Y-dwarf controls, 14 blind movers, Two-Quasar Bridge FPs"
claim: "A 14-year (2010-2024, 22-25 epochs per tile) W2 shift-and-stack proper-motion survey (0.5 <= mu <= 12.0 arcsec/yr, 2,812 velocity vectors per pixel) across 808 unique unWISE tiles (~1,818 deg^2 unique deep high-ecliptic-latitude sky, |b| >= 20 deg, 55 deg <= |beta| <= 78 deg; median single-epoch 5-sigma depth W2 = 16.489 mag) blindly recovers 7/7 required pilot Y-dwarf controls (Delta mu = 0.016-0.136 arcsec/yr after exact self-subtraction Gram-matrix debiasing) with 0/45 shuffled-date nulls, recovers 14 unique known astrophysical movers down to W2 = 17.65 (10.1-10.8 sigma) across 800 production tiles, sets a calibrated 95% CL upper limit of <3.0 undetected cold Y-dwarfs or extreme high-PM movers in 1,800 deg^2 (<69 all-sky for W2 <= 17.5, 2.0 <= mu <= 12.0 arcsec/yr), and identifies three real-time-coherent false-positive populations that defeat shuffled-date nulls—including Two-Quasar Bridges (10.4 sigma, PSF correlation >0.95, W1-W2 > +1.3, 50/50 split-half SNR)."
claim_type: archival survey
kind: infrared-proper-motion-survey-null
uat:
  - "Y dwarfs"
  - "Brown dwarfs"
  - "Proper motions"
  - "Sky surveys"
moving: false
discoverer: "Brian Jordan (@bcjordan)"
discovered_date: "2026-12-22"
viewer: figure
images:
  figure: findings/assets/unwise-14yr-high-latitude-proper-motion-survey/survey_summary_and_calibration.webp
  figure_caption: "Top left: Pilot Y-dwarf Gram-matrix self-subtraction debiasing (v1 vs v2 residuals across 7/7 blind controls). Top right: 800-tile deep high-ecliptic-latitude footprint (~1,800 deg^2 unique) and 14 unique blind mover recoveries. Bottom left: Real-date vs shuffled-date null vetting funnel across 800 tiles. Bottom right: Blind recoveries (W2 vs mu), 8 shuffled-date nulls (max 8.05 sigma), and 95% CL upper-limit region."
  crosshair: false
  scale_label: "808 unique unWISE tiles (~1,818 deg^2 unique sky, 2010-2024 W2 shift-and-stack)"
  cutout_label: "Survey summary, faint cold recovery control, and Two-Quasar Bridge false-positive stamp"
  cutouts:
    - src: findings/assets/unwise-14yr-high-latitude-proper-motion-survey/survey_summary_and_calibration.webp
      label: "Pilot Gram-matrix debiasing, 800-tile footprint, real-vs-null funnel, and 95% CL upper limit"
    - src: findings/assets/unwise-14yr-high-latitude-proper-motion-survey/faint_cold_control_cwise2338.webp
      label: "Blind recovery of faint cold brown dwarf CWISE J233817.04-732930.3 (W2=17.54, W1-W2=+2.42, 10.8 sigma)"
    - src: findings/assets/unwise-14yr-high-latitude-proper-motion-survey/two_quasar_bridge_impostor.webp
      label: "Rejected Two-Quasar Bridge impostor in tile 0585p802 (10.4 sigma, PSF corr=0.95, U-shaped epoch light curve)"
coords: null
identifiers: []
summary_rows:
  - label: survey coverage
    value: "808 unique tiles (~1,818 deg²)"
    dim: "800 deep production tiles (|b|>=20°, 55°<=|beta|<=78°, med 5σ W2=16.489) + 9-tile pilot (1 overlap)"
  - label: pilot controls
    value: "7/7 Y-dwarfs · 0/45 nulls"
    dim: "Gram-matrix debiasing cuts slow-mover Δμ up to 13x (0.016-0.136\"/yr); 0 non-control FPs"
  - label: blind recoveries
    value: "17 detections · 14 unique movers"
    dim: "6 cold brown dwarfs down to W2=17.65 (10.1-10.8σ) + 8 warm fast movers up to 8.80\"/yr"
  - label: null & vetting
    value: "8/800 nulls (max 8.05σ) · 0 new"
    dim: "3/3 faint cold Stage 3 controls pass; 151 unmatched explained by halos, rotating spikes & Two-Quasar Bridges"
  - label: 95% CL bound
    value: "<3.0 in 1,800 deg² (<69 all-sky)"
    dim: "Poisson 95% CL upper limit for undetected movers at W2 <= 17.5, 2.0 <= mu <= 12.0\"/yr"
reproduce:
  command: "python3 findings/code/unwise-14yr-high-latitude-proper-motion-survey/reproduce.py"
  files:
    - path: findings/code/unwise-14yr-high-latitude-proper-motion-survey/reproduce.py
      label: Offline verification script checking all tile counts, pilot controls, funnels, recoveries, vetting taxonomy, and upper limits
    - path: findings/code/unwise-14yr-high-latitude-proper-motion-survey/survey_summary.json
      label: Complete machine-readable summary of pilot validation, 800-tile real/null funnels, completeness grid, and Two-Quasar Bridge endpoints
    - path: findings/code/unwise-14yr-high-latitude-proper-motion-survey/tiles_808.csv
      label: Full 808-tile catalog (RA, Dec, epochs, single-epoch 5-sigma W2 depth, real candidate count, and null pass count)
    - path: findings/code/unwise-14yr-high-latitude-proper-motion-survey/known_movers_17.csv
      label: All 17 blind detections of 14 unique known astrophysical movers (positions, proper motions, W2, W1-W2, catalog IDs)
    - path: findings/code/unwise-14yr-high-latitude-proper-motion-survey/vetting_summary_154.csv
      label: Stage 3 2D cutout and catalog vetting table for 3 faint cold positive controls and all 151 unique unmatched candidates
  repo: null
  data_inputs: "Public unWISE time-resolved neo11 single-epoch W2 and W1 coadd tiles (2010-2024, 22-25 epochs/tile) via NERSC, cross-matched against CatWISE2020, Gaia DR3, and Kirkpatrick et al. (2021, 2024) cold brown dwarf catalogs."
credit:
  observed_by: "NASA WISE / NEOWISE mission & unWISE coadd team (Meisner et al. neo11 public archive)"
  measured_by: "Brian Jordan (@bcjordan)"
  found_by: "Brian Jordan (@bcjordan)"
data:
  survey: "unWISE 14-year (2010-2024) W2 time-resolved shift-and-stack proper-motion survey"
  release: "unWISE neo11 time-resolved epoch coadds (W2/W1); CatWISE2020; Gaia DR3; Kirkpatrick+21/+24"
  usage_rules: "All unWISE neo11 coadds, CatWISE2020, and Gaia DR3 products are public non-embargoed astronomical archives."
known_check:
  date: "2026-12-22"
  sources:
    - "CatWISE2020 (Marocco et al. 2021)"
    - "Gaia DR3 via VizieR TAP"
    - "Kirkpatrick et al. (2021, 2024) 20 pc brown dwarf census"
    - "CDS SIMBAD (unavailable: HTTP 404 on 2026-12-22; all non-cataloged detections labeled INCOMPLETE and vetted via 2D cutouts and multi-epoch endpoints)"
  result: "7/7 required pilot Y-dwarf controls and 14 unique known astrophysical movers blindly recovered down to W2=17.65; all 151 unmatched detections refuted via 2D shift-and-stack cutouts and multi-epoch CatWISE2020/Gaia endpoint checks (0 genuine new movers)."
reported_to: "not yet"
---

## Plain-language summary
Cold Y-type brown dwarfs and nearby extreme high-proper-motion objects glow mostly at 4.6 microns (WISE W2) and can move fast enough across 14 years of WISE/NEOWISE imagery to smear out in ordinary static coadds. By shifting and stacking 14 years of public unWISE images across 808 deep high-ecliptic-latitude tiles (~1,818 deg²), we blindly recovered 7/7 benchmark Y-dwarfs and 14 known moving stars and brown dwarfs down to W2 = 17.65, placed a tight upper limit on undiscovered fast movers, and uncovered a subtle class of false positives—including "Two-Quasar Bridges"—that fool standard time-shuffled null tests.

## Introduction
Single-epoch WISE/NEOWISE sensitivity limits catalog-based searches for very cold substellar objects (`W2 > 17`) and extreme proper-motion (`mu > 2"/yr`) sources that traverse multiple PSF widths across the 2010–2024 baseline. Shift-and-stack matched filtering across all 22–25 time-resolved unWISE `neo11` epochs recovers faint linear trajectories directly in pixel space, while high-ecliptic-latitude fields (`55° <= |beta| <= 78°`) gain ~0.5 mag in per-epoch depth from higher WISE scan coverage.

## Methods
We searched 808 unique unWISE tiles (`~1,818 deg²` unique sky): a 9-tile Y-dwarf validation pilot and an 800-tile deep production sweep (`|b| >= 20°`, `55° <= |beta| <= 78°`, `~1,800 deg²` unique; overlapping tile `2106p560`; median single-epoch 5σ depth `W2 = 16.489 mag`, IQR `16.388–16.573 mag`). Each tile was median-template subtracted and scanned on GPU across 2,812 velocity vectors (`0.5 <= mu <= 12.0"/yr`), paired with shuffled-date null searches (5 nulls/tile in pilot, 1 null/tile in production). Because static-template self-subtraction biases slow-mover velocities outward by `+0.22–0.37"/yr` (`v1` pilot: `5/7` matched within `0.25"/yr`, `3/45` nulls), we introduced exact pairwise PSF-overlap Gram-matrix debiasing (`G_tu = exp(-|Δr_tu|^2 / 4σ_psf^2)`) during trajectory refinement alongside minimum clean-epoch fraction (`>= 0.25`) and split-half/scan-direction/trimmed-SNR consistency gates. All unmatched detections—conservatively labeled `INCOMPLETE` because CDS SIMBAD returned HTTP 404 throughout 2026-12-22—plus three known faint cold brown dwarf positive controls underwent Stage 3 2D shift-and-stack W2/W1 cutout inspection, leave-4-out epoch testing, and multi-epoch CatWISE2020/Gaia DR3 endpoint queries.

## Results
On the debiased `v2` pilot, `7/7` required Y-dwarf controls were blindly recovered within `Δμ = 0.016–0.136"/yr` (cutting slow-mover residuals up to 13×, e.g. `WISE 1541−2250` from `0.269` to `0.021"/yr` and `WISE 1828+2650` from `0.217` to `0.036"/yr`) with `0/45` shuffled-date nulls and `0` non-control false positives. Across all 800 production tiles (`203,456` coarse real peaks vs `50,757` shuffled peaks), `178` real-date detections and `8` shuffled-date nulls (`1.00%`/tile, max null SNR `8.05σ`, `0/800` above `8.1σ`) passed the full search funnel. The `178` real detections comprised `17` blind recoveries of `14` unique known astrophysical movers—including `6` cold brown dwarfs down to `W2 = 17.65` (`WISE 1405+5534`, `WISE 1809+3838`, `CWISE J233817.04−732930.3`, `CatWISE J115917.15+671702.3`, `WISEA J125721.01+715349.3`, `CatWISE J150122.70+554926.9`) and `8` warm fast movers up to `Kapteyn's Star` (`8.80"/yr`)—plus `7` Kapteyn's Star halo echoes and `151` unique unmatched candidates. While `3/3` faint cold Stage 3 controls passed cleanly (`ann_snr = 12.3–40.3`, `96–100%` positive epochs), **zero (`0`) genuine new movers** survived Stage 3 vetting, setting a 95% CL Poisson upper limit of `< 3.0` undetected movers in `1,800 deg²` (`< 69` all-sky for `W2 <= 17.5`, `2.0 <= mu <= 12.0"/yr`).

| Survey Stage / Population | Real-Date Count | Shuffled-Date Null | Key Metric / Disposition |
|---|---:|---:|---|
| 9-tile Y-dwarf pilot (`v2`) | `7/7` controls (`0` extra) | `0 / 45` (`0.00%`) | `Δμ = 0.016–0.136"/yr` after Gram-matrix debiasing |
| 800-tile production pass (`SNR >= 7.5`) | `178` detections | `8 / 800` (`1.00%`) | Max null `8.05σ` (`0/800` above `8.1σ`); `22.3×` real excess |
| Blind known real movers | `17` (`14` unique) | — | `6` cold brown dwarfs to `W2 = 17.65` (`10.1–10.8σ`) |
| Stage 3 unmatched vetting (`151` unique) | `59` 2D-vet fail · `52` halos/spikes · `40` AGN/bridges | — | `3/3` faint cold controls pass; **`0` new movers** (`<69` all-sky) |

## Discussion
The 22.3× excess of real-date detections over shuffled-date nulls is explained entirely by three real-time-coherent non-mover populations that synthetic noise simulations and date shuffling miss: (1) moving saturation halos of naked-eye high-PM stars (`Kapteyn's Star`, `82 Eridani`, `Gliese 86`), (2) NEOWISE orbit-precession rotating diffraction spikes sweeping monotonically across `2014–2024`, and (3) multi-year red mid-IR variable AGN—most strikingly **"Two-Quasar Bridges"** (e.g., tile `0585p802`: `10.4σ`, `μ = 3.91"/yr`, `PSF_CORR = 0.95`, `W1−W2 = +1.72`, `50/50` split-half SNR) where a linear track connects one static quasar flaring in `2010–2016` (`J035245.15+795906.4`) to a second static quasar flaring in `2021–2024` (`J035234.36+795913.5`) across empty `2017–2020` sky. Slow movers near the static-subtraction floor (`mu <= 0.6"/yr`, such as stress control `WISE 0350−5658`) and faint `W2 > 17.5` objects remain incomplete. Requiring positive flux across three disjoint temporal windows (`2010–2015`, `2016–2019`, `2020–2024`) plus static-pixel excess-variance masking provides the decisive automated filter for scaling shift-and-stack searches cleanly over the full `|b| >= 20°` sky.
