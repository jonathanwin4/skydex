---
id: gaia-dr4-gravlens-euclid-dr1-audit
name: "First 0.16\" Euclid DR1 Space-Imaging Forensic Audit of Gaia DR4 GravLens (50,745 Multi-Component Systems)"
short_description: "Euclid DR1 0.16\" audit of 50,745 Gaia DR4 GravLens systems: <=92.6% / <=85.9% upper limits & 6 tight candidates"
subtitle: "Gaia DR4 GravLens (7.29M components) × Euclid DR1 Wide (2,018 deg²) · ≤92.6% / ≤85.9% non-lens upper limits · 5 DES/Lemon SILVER recoveries · 6 unlisted candidates"
claim: "Cross-matching all 1,764 Gaia DR4 GravLensComponent shards (7,286,992 rows; 52,259 multi-component systems inside the 2,018.17 deg² Euclid DR1 Wide Survey MOC, plus 1,671,210 GravLensOutlier rows in the MOC out of 4,931,095 full-sky) against 0.16\" Euclid DR1 MER imaging (50,745 matched systems) places uncalibrated upper limits on non-lens contamination of <=92.6% overall (47,003/50,745) and <=85.9% at HESIOD >= 0.70 (614/715): these fractions are explicitly upper limits rather than calibrated purities because 0/8 inspected ECLIPSE DR1 known-lens controls (7 unique Grade A/B lenses, including 7/8 with sep = 1.17\"-6.31\" and 6/8 with HESIOD = 0.715-0.840) were classified as GOLD or SILVER by the automated pipeline (5 SINGLE_OR_ARTIFACT, 3 STAR_GALAXY_PROJECTION). A 5\" spatial catalog cross-match overlaps 27 ECLIPSE DR1 lenses, while the automated SILVER class blindly recovers 5 confirmed DES/STRIDES/Lemon lensed quasars missed by ECLIPSE DR1 (6 rows, with WGD J0405-3308 counted twice, plus DES J0350-4611, DES J0509-2350, DES J0544-5922, and DES J0526-3933). Visual vetting rejects 18/20 top automated GOLD cutouts (17 wide star projections + 1 streak artifact) and isolates 6 ECLIPSE- and literature-unlisted tight lensed-quasar candidates—highlighted by DR4Gaia020347.313-492702.74 with a resolved red central Euclid deflector (VIS - H = +2.17)."
claim_type: archival audit & new candidate sample
status: candidate
kind: strong-lens-catalog-audit
uat:
  - "Strong gravitational lensing"
  - "Double quasars"
  - "Quasars"
  - "Sky surveys"
moving: false
discoverer: "Brian Jordan (@bcjordan)"
discovered_date: "2026-12-23"
viewer: figure
images:
  cutout: findings/assets/gaia-dr4-gravlens-euclid-dr1-audit/hero_dr4gaia020347_euclid_dr1_rgb.webp
  cutout_label: "DR4Gaia 020347.31-492702.7 · Euclid DR1 0.16\" RGB (H / J+Y / VIS; 10\"×10\", N up, E left)"
  fov_arcsec: 10
  figure: findings/assets/gaia-dr4-gravlens-euclid-dr1-audit/figure.webp
  figure_caption: "(a) Euclid 0.16\" automated morphological breakdown of 50,745 Gaia DR4 GravLens multi-component systems vs. 715 HESIOD >= 0.70 systems. (b) Uncalibrated non-lens upper limits (<=92.6% overall; <=85.9% at HESIOD >= 0.70, noting 0/8 ECLIPSE control recall). (c) 8\"×8\" Euclid RGB (R=H, G=J, B=VIS) cutouts of ECLIPSE controls, blind DES/Lemon SILVER recoveries, unlisted tight candidates, and confirmed contaminants."
  crosshair: false
  scale_label: "2.0\" scale · Euclid DR1 0.16\" RGB (10\"×10\" FOV)"
coords: null
identifiers:
  - "DR4Gaia020347.313-492702.74"
  - "DR4Gaia013227.141-543846.44"
  - "DR4Gaia175419.593+744549.15"
  - "DR4Gaia234554.211-644055.67"
  - "DR4Gaia055352.332-415221.63"
  - "DR4Gaia010801.641-545624.75"
summary_rows:
  - label: Gaia DR4 GravLens audited
    value: "50,745 multi-component systems"
    dim: "From 7.29M GravLensComponent + 1,671,210 GravLensOutlier rows inside the 2,018.17 deg² Euclid DR1 MOC"
  - label: non-lens upper limit (all)
    value: "<=92.6% non-lens (47,003 / 50,745)"
    dim: "Uncalibrated upper limit (0/8 ECLIPSE controls classed GOLD/SILVER; 7/8 at 1.17\"-6.31\")"
  - label: non-lens upper limit (HESIOD)
    value: "<=85.9% at HESIOD >= 0.70 (614 / 715)"
    dim: "Uncalibrated upper limit (14.1% GOLD+SILVER: 89 SILVER + 12 GOLD; 18/20 top GOLD visually rejected)"
  - label: known-lens overlap & SILVER
    value: "27 ECLIPSE (5\" match) · 5 DES/Lemon"
    dim: "All 6 DES/Lemon rows (5 unique lenses) classed SILVER; 27 ECLIPSE is 5\" catalog overlap (0/8 classifier recall)"
  - label: unlisted tight candidates
    value: "6 visually vetted (1 Gold + 5 tight)"
    dim: "Lead: DR4Gaia020347.313-492702.74 (4.41\", red deflector VIS-H = +2.17)"
  - label: outlier catalog overlap
    value: "37 ECLIPSE historical burst clusters"
    dim: "Across 1,671,210 MOC GravLensOutlier rows (Gaia DR4 2014-2020 photometry baseline)"
reproduce:
  command: "python3 findings/code/gaia-dr4-gravlens-euclid-dr1-audit/reproduce.py"
  files:
    - path: findings/code/gaia-dr4-gravlens-euclid-dr1-audit/reproduce.py
      label: Pure-stdlib verifier of all automated upper limits, 95% Wilson CIs, ECLIPSE control recall, and 48-cutout visual audit counts
    - path: findings/code/gaia-dr4-gravlens-euclid-dr1-audit/summary.json
      label: Complete morphological classification counts, MOC stream totals, and classification thresholds
    - path: findings/code/gaia-dr4-gravlens-euclid-dr1-audit/vetted_48_systems.csv
      label: Machine-readable catalog of all 48 visually vetted Gaia DR4 GravLens systems with Euclid verdicts and prior-art attribution
  repo: null
  data_inputs: "ESA Gaia DR4 Extra-galactic GravLensComponent (1,764 shards), GravLensCombination, and GravLensOutlier Parquet tables (ESA Gaia CDN); ESA Euclid DR1 Wide Survey MER catalog (768 HATS Parquet partitions, 2,018.17 deg² MOC) and 0.10\"/px VIS/Y/J/H FITS mosaics via NASA-IRSA public S3; ECLIPSE DR1 strong-lens catalog (18,024 systems)."
credit:
  observed_by: "ESA Gaia (DPAC; DR4 GravLens) and ESA Euclid Consortium (DR1 Wide Survey)"
  measured_by: "Brian Jordan (@bcjordan)"
  found_by: "Brian Jordan (@bcjordan)"
data:
  survey: "ESA Gaia DR4 GravLens + ESA Euclid DR1 Wide Survey"
  release: "Gaia DR4 (Dec 2026) and Euclid DR1 (Nov 2026)"
  usage_rules: "Public ESA/NASA-IRSA archival releases; derived tables under CC BY 4.0 and verification code under MIT License."
known_check:
  date: "2026-12-23"
  sources:
    - "ECLIPSE DR1 strong-lens catalog (18,024 systems, 5-arcsec match)"
    - "arXiv:2612.05683 (Gaia Collaboration, Galluccio et al. 2026, DR4 GravLens curated tables) & arXiv:2611.39459 (Euclid DR1-Foundation I Table 4)"
    - "VizieR lens & quasar catalogs: Lemon et al. (2019, 2020, 2023), Agnello & Spiniello (2019), Dawes et al. (2023), He et al. (2023), Delchambre et al. (2019), Ducourant et al. (2018), Huang et al. (2020, 2021), Storfer et al. (2024), Gaia FPR curated 381-lens list (J/A+A/680/A35), Gaia FPR raw lens_candidates (I/361/lenscand), Milliquas v8 (VII/294)"
    - "NED 9-arcsec cone searches, OpenAlex full-text & short-name searches, AAVSO VSX, and local Skydex archive (13,342 files)"
  result: "Prior-art screening identified DR4Gaia052611.325-393346.45 as the confirmed lensed quasar DES J0526-3933 (z=2.410; Agnello & Spiniello 2019; Lemon et al. 2023; He et al. 2023; also benchmarked in Skydex entry euclid-dr1-gaia-dr4-u44-a002-twin-quasars), moving it from candidate to blind SILVER recovery (5th confirmed DES/Lemon lens missed by ECLIPSE DR1). The remaining 6 visually vetted tight candidates appear in raw ungraded Gaia FPR/DR4 multi-source tables (I/361/lenscand and GravLensComponent) and NED as uncategorized WISEA infrared/galaxy sources, with zero prior lens or quasar listings in ECLIPSE DR1, arXiv:2611.39459, arXiv:2612.05683 curated tables, Lemon+19/20/23, Dawes+23, He+23, Milliquas v8, OpenAlex, VSX, or Skydex."
reported_to: "not yet"
---

## Plain-language summary
Using Euclid's sharp 0.16-arcsecond space imaging across 2,018 square degrees, we audited 50,745 multi-component systems from Gaia DR4's new `GravLens` catalog. An automated Euclid morphological classifier flags 92.6% overall—and 85.9% at `HESIOD >= 0.70`—as non-lens classes; because 0 of 8 inspected ECLIPSE DR1 known-lens controls were recovered in `GOLD` or `SILVER`, we report `92.6%` and `85.9%` explicitly as **uncalibrated upper limits** on non-lens contamination. Spatial cross-matching overlaps 27 ECLIPSE DR1 lenses (`5"` match), the `SILVER` class recovers 5 confirmed DES/Lemon lensed quasars missed by ECLIPSE, and visual vetting of 48 cutouts isolates 6 previously unlisted tight lensed-quasar candidates.

## Introduction
Gaia DR4's `GravLens` pipeline (Gaia Collaboration, Galluccio et al. 2026, arXiv:2612.05683) catalogues millions of multi-component detections around extragalactic sources, complementing variability-based discrimination (Skydex entry `gaia-dr4-light-curves-lensed-quasars-vs-look-alike-pairs`) and targeted twin-quasar searches (`euclid-dr1-gaia-dr4-u44-a002-twin-quasars`, `euclid-dr1-lens-candidates`). However, Gaia's 1D scan-angle windowing cannot directly image faint red deflectors or separate blended galaxy knots from multiply imaged quasars. Euclid DR1 provides four-band (`VIS`, `Y`, `J`, `H`) 0.16-arcsecond space imaging across `2,018.17 deg²`, enabling a wide-field morphological audit of Gaia DR4 `GravLens`.

## Methods
We streamed all `1,764` Gaia DR4 `GravLensComponent` shards (`7,286,992` rows) plus overlapping `GravLensCombination` (`275,392` rows) and `GravLensOutlier` (`4,931,095` full-sky rows, of which **`1,671,210`** fall inside the Euclid DR1 Wide MOC) into the exact `2,018.17 deg²` MOC, yielding `52,259` multi-component systems (`42,420` doubles, `7,323` triples, `1,439` quads, `1,077` `>= 5`-component) of which `50,745` matched valid (`spurious_flag == 0`) Euclid DR1 MER sources across `768/768` HATS partitions. Because `extended_prob` is `NaN` in the Euclid DR1 Wide HATS table, extended galaxies were identified via `point_like_prob < 0.25` and `semimajor_axis >= 1.8 px`, and red central deflectors required an intervening extended Euclid source with `VIS - H > 0.7` within `max(1.2", 0.75 * sep)` of the midpoint. We cross-matched all systems (`5"` spatial radius) and `83,064` outlier burst clusters against `18,024` ECLIPSE DR1 strong lenses and visually inspected `48` aligned `8.0" x 8.0"` (`0.10"/px`) `VIS/J/H` RGB cutouts spanning top `GOLD`, `SILVER`, ECLIPSE control, and contaminant classes.

## Results
Automated morphological classification places **uncalibrated upper limits** on non-lens contamination of **`<=92.63%`** (`47,003 / 50,745`, 95% Wilson CI `[92.40%, 92.85%]`) overall, and **`<=85.87%`** (`614 / 715`, 95% CI `[83.13%, 88.24%]`) at `HESIOD >= 0.70`, where automated `GOLD + SILVER` accounts for `14.1%` (`89` `SILVER` + `12` `GOLD`). Crucially, **all `8/8` inspected ECLIPSE DR1 known-lens controls (`7` unique Grade A/B lenses) were misclassified by the automated pipeline as non-lenses**—`5` as `SINGLE_OR_ARTIFACT` and `3` as `STAR_GALAXY_PROJECTION` (`0/8` in `GOLD` or `SILVER`)—so `92.6%` and `85.9%` must be interpreted strictly as upper limits reflecting substantial false-negative leakage on galaxy–galaxy and arc lenses. Within the `1,671,210` MOC `GravLensOutlier` rows (spanning Gaia DR4's historical `2014–2020` photometry baseline), `37` outlier burst clusters overlap ECLIPSE lenses.

| Euclid 0.16" Automated Class | All Multi-Comp (`N = 50,745`) | Share (%) | `HESIOD >= 0.70` (`N = 715`) | Share (%) |
| :--- | ---: | ---: | ---: | ---: |
| `SINGLE_OR_ARTIFACT` | 31,255 | 61.6% | 223 | 31.2% |
| `TIGHT_BLENDED_EXTENDED` | 9,423 | 18.6% | 0 | 0.0% |
| `STAR_GALAXY_PROJECTION` | 2,830 | 5.6% | 229 | 32.0% |
| `GALACTIC_BINARY_STAR` | 2,752 | 5.4% | 109 | 15.2% |
| `GALAXY_MERGER_OR_HII` | 743 | 1.5% | 53 | 7.4% |
| **Total Non-Lens Classes (Upper Limit)** | **47,003** | **<=92.6%** | **614** | **<=85.9%** |
| `SILVER_QSO_PAIR_OR_LENS` | 2,540 | 5.0% | 89 | 12.4% |
| `GOLD_LENSED_QSO_CAND` | 1,202 | 2.4% | 12 | 1.7% |

A `5"` spatial catalog cross-match overlaps **`27` ECLIPSE DR1 strong lenses** (catalog overlap, not blind classifier recovery). Visual vetting of `48` cutouts audited `8` ECLIPSE DR1 control entries (`7` unique lenses, `0/8` automated `GOLD`/`SILVER` recall), `8` binary/merger contaminant archetypes, and `20` rejected wide (`4"–9.5"`) field-star projections or streak artifacts—including **`18/20` (`90%`) of top automated `GOLD` cutouts rejected visually** (`17` wide star projections + `1` streak artifact). All **`6` known DES/STRIDES/Lemon rows (`5` unique confirmed lensed quasars missed by ECLIPSE DR1**, with `WGD J0405-3308` counted twice alongside `DES J0350-4611`, `DES J0509-2350`, `DES J0544-5922`, and `DES J0526-3933`, `z = 2.410`; Agnello & Spiniello 2019; Lemon et al. 2023; He et al. 2023) were recovered in **`SILVER_QSO_PAIR_OR_LENS`**, not `GOLD`. Six visually vetted, ECLIPSE- and literature-unlisted tight candidates remain (`vetted_48_systems.csv`):

| Gaia DR4 Designation | RA, Dec (deg) | `N_comp` | Sep (`"`) | `HESIOD` | Euclid 0.16" Visual Morphology |
| :--- | :--- | :---: | ---: | ---: | :--- |
| `DR4Gaia020347.313-492702.74` | `30.94694, -49.45016` | 2 | 4.41 | 0.700 | **Gold:** blue point-source pair straddling resolved red deflector (`VIS-H = +2.17`) |
| `DR4Gaia013227.141-543846.44` | `23.11330, -54.64602` | 3 | 1.40 | 0.822 | Tight compact blue/white pair + faint blended emission |
| `DR4Gaia175419.593+744549.15` | `268.58228, +74.76355` | 2 | 1.46 | 0.792 | Clean northern double point-source pair |
| `DR4Gaia234554.211-644055.67` | `356.47550, -64.68218` | 2 | 1.24 | 0.785 | Compact color-matched point-source pair |
| `DR4Gaia055352.332-415221.63` | `88.46788, -41.87276` | 2 | 1.14 | 0.785 | Ultra-tight resolved point-source pair |
| `DR4Gaia010801.641-545624.75` | `17.00610, -54.94032` | 2 | 3.13 | 0.719 | Blue pair with faint intervening red galaxy (`VIS-H = +1.36`) |

## Discussion
Two major calibration caveats bound these results: (1) our automated Euclid MER classifier misses `8/8` inspected ECLIPSE DR1 known-lens controls (`5` `SINGLE_OR_ARTIFACT`, `3` `STAR_GALAXY_PROJECTION`) **even at well-resolved separations**—`7/8` controls have `sep = 1.17"–6.31"` and `6/8` have `HESIOD = 0.715–0.840`—showing that galaxy–galaxy lenses and arcs frequently fail point-source pair heuristics at all separations (not only `< 0.55"`), making `92.6%` and `85.9%` strictly uncalibrated upper limits on non-lens contamination; and (2) wide (`> 4"`) automated `GOLD` detections suffer severe chance-projection leakage (`18/20` top `GOLD` cutouts visually rejected), whereas true galaxy-scale lensed quasars recovered here landed in `SILVER` (`6/6` DES/Lemon rows) and concentrate strongly at `sep = 1.1"–2.0", HESIOD >= 0.78` unless a bright red central deflector is resolved (`DR4Gaia020347.313-492702.74`). All six unlisted candidates remain spectroscopy-pending; spatially resolved optical/NIR long-slit spectroscopy of both images (and the central galaxy in `DR4Gaia020347.313-492702.74`) plus PSF-subtracted Euclid NISP `H`-band deflector modeling will decisively separate true gravitational lenses from binary quasars or star–quasar projections.
