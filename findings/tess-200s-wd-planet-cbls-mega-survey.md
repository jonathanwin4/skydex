---
id: tess-200s-wd-planet-cbls-mega-survey
name: "All-Sky TESS 200s FFI White Dwarf Giant-Planet Limit and Compact Binary Survey"
short_description: "All-sky TESS 200s search of 231,719 white dwarfs limits 1 R_J planets to <0.18% (1-3 d) and finds 6 compact binaries"
subtitle: "265,739 compact stars (231,719 WDs, 35,562.5 WD-yr) · 561,462 TESS 200s LCs · 0 new WD planets · 6 Tier-1 compact binaries"
claim: "An all-sky GPU fine-duty-cycle cBLS, NUFFT, and single-dip search across all 880 NASA TESS Cycles 5-8 (S56-S110) 200-second FFI Astrocut cubes analyzed 265,739 unique compact stars (231,719 Gentile Fusillo et al. 2021 white dwarfs + 34,013 Culpan et al. 2022 hot subdwarfs + 7 embedded blind controls; 561,462 light curves; 35,562.5 WD-years). The pipeline blindly recovered WD 1856+534 b (P = 1.407927 d, 1.17 s error, 12.0-12.2 sigma, 55.6% unblended depth), 13/13 TESS-detectable eclipsing controls (7/7 live), and 29/31 (93.5%) detectable synthetic injections with 0/50 time-shuffled false positives, yielding zero new intact WD 1856+534 b-class giant planets and 95% CL upper limits of <0.056% (0.3-1.0 d), <0.178% new / <0.282% total (1.0-3.0 d), <0.490% (3.0-7.0 d), <1.155% (7.0-14.0 d), and <0.125% new / <0.198% total (0.3-14.0 d), alongside 6 vetted Tier-1 compact binaries (including an independent recovery of TIC 168168120) and 11 caveated Tier-2 targets."
claim_type: archival survey
status: verified
kind: archival-survey
uat:
  - White dwarf stars
  - Extrasolar gaseous giant planets
  - Compact binary stars
  - Transit photometry
moving: false
discoverer: "Brian Jordan (@bcjordan)"
discovered_date: "2026-12-22"
viewer: figure
images:
  figure: findings/assets/tess-200s-wd-planet-cbls-mega-survey/wd_planet_occurrence_and_completeness.webp
  figure_caption: "All-sky TESS 200s FFI white dwarf sample (231,719 WDs), completeness, 95% CL giant-planet limits, and 4-stage vetting funnel"
  crosshair: false
  cutout_label: "All-sky TESS 200s WD sample, completeness, 95% CL giant-planet limits, and vetting funnel"
  scale_label: "231,719 WDs · 35,562.5 WD-yr · S56-S110 200s FFI cubes"
  cutouts:
    - src: findings/assets/tess-200s-wd-planet-cbls-mega-survey/wd_planet_occurrence_and_completeness.webp
      label: "All-sky WD sample (231,719 WDs), completeness map, 95% CL planet limits, and vetting funnel"
    - src: findings/assets/tess-200s-wd-planet-cbls-mega-survey/flagship_discoveries_dashboard.webp
      label: "Six Tier-1 vetted compact-binary discoveries: 11x11 WCS difference images and phase-folded TESS 200s profiles"
    - src: findings/assets/tess-200s-wd-planet-cbls-mega-survey/phase1_cbls_gate_proof.webp
      label: "Validation gate proof: blind WD 1856+534 b recovery, eclipsing controls, injection recovery, and GPU scaling"
coords: null
summary_rows:
  - label: All-sky footprint
    value: "265,739 unique compact stars · 561,462 LCs"
    dim: "231,719 WDs (35,562.5 WD-yr) + 34,013 sdBs + 7 controls · 880/880 S56-S110 cubes"
  - label: Blind controls
    value: "WD 1856+534 b recovered (1.17 s err) · 7/7 live"
    dim: "13/13 TESS-detectable controls · 29/31 (93.5%) injections · 0/50 shuffled FPs"
  - label: 95% UL (1-3 d)
    value: "< 0.178% new · < 0.282% incl. WD 1856+534 b"
    dim: "N_eff = 1,685 transiting WDs probed (1.0 R_J, 56% depth)"
  - label: 95% UL (0.3-14 d)
    value: "< 0.125% new · < 0.198% total (0.3-1.0 d: < 0.056%)"
    dim: "N_eff = 2,396.5 integrated · 0 new intact WD giant planets survived vetting"
  - label: Tier-1 binaries
    value: "6 vetted compact binaries (5 eclipsing + 1 reflection)"
    dim: "0.66-4.57 arcsec WCS lock · 2.1-3.9 yr O-C <= 0.042 cyc · TIC 168168120 indep. recovery"
credit:
  observed_by: "NASA TESS Mission (Cycles 5-8, Sectors 56-110 200s FFIs via MAST AWS Public Archive); ESA Gaia DR3/DR4; ZTF DR22/23; DESI"
  catalogs: "Gentile Fusillo et al. (2021) Gaia EDR3 WD catalog; Culpan et al. (2022) hot subdwarf catalog"
  analyzed_by: "Brian Jordan (@bcjordan)"
data:
  release: "TESS Cycles 5-8 200s FFI Astrocut cubes (S56-S110, 880/880 cubes, s3://stpubdata/tess/public/mast/)"
  cadence: "200 seconds"
  usage_rules: "All inputs are public non-embargoed archive products (NASA MAST TESS, ESA Gaia DR3/DR4, IRSA ZTF, DESI)."
known_check:
  date: "2026-12-22"
  sources:
    - SIMBAD
    - AAVSO VSX (15 arcsec self and 120 arcsec neighbor-period blend screen)
    - Gaia DR3 and Gaia DR4 variability tables
    - ZTF-Chen+2020 and Ritter-Kolb CV catalog
    - NASA Exoplanet Archive
    - OpenAlex and arXiv (2017-2026 literature audit)
    - Skydex existing findings catalog
  result: "0 new WD giant planets (WD 1856+534 b blindly recovered as control). Among 6 Tier-1 compact binaries: TIC 168168120 independently recovers Skydex entry wdj125340-5003-eclipsing-wd-mdwarf-binary (@JMRLudan, 2026-12-18); TIC 415341431 is in Gaia DR4 vari_eclipsing_binary at 2P and screened in hot-subdwarf-binary-candidates-gaia-dr4-ztf (@joce, 2026-12-15), with TESS and ZTF resolving the exact P=0.6259554 d eclipse; TIC 339420479 matches a Gaia DR4 vari_short_timescale frequency while TIC 144370604 and TIC 72177745 show DR4 short-timescale flags at aliased frequencies; TIC 124573902 has zero prior period reports anywhere."
reported_to: "not yet"
reproduce:
  command: "python3 findings/code/tess-200s-wd-planet-cbls-mega-survey/reproduce.py"
  files:
    - path: findings/code/tess-200s-wd-planet-cbls-mega-survey/reproduce.py
      label: Zero-dependency offline verifier for survey totals, controls, Poisson 95% CL limits, and Tier-1/2 forensics
    - path: findings/code/tess-200s-wd-planet-cbls-mega-survey/survey_summary.json
      label: Survey totals, RA-wedge counts, vetting funnel, validation gates, and post-audit demotion record
    - path: findings/code/tess-200s-wd-planet-cbls-mega-survey/occurrence_limits.csv
      label: Calibrated 95% CL white-dwarf giant-planet occurrence-rate limits across five period bins
    - path: findings/code/tess-200s-wd-planet-cbls-mega-survey/tier1_compact_binaries.csv
      label: Six vetted Tier-1 compact-binary discoveries with global ephemerides, WCS centroids, and prior-status audit
    - path: findings/code/tess-200s-wd-planet-cbls-mega-survey/tier2_caveated_candidates.csv
      label: Eleven caveated Tier-2 follow-up targets including single-dip candidate TIC 189585273
  data_inputs: "Public NASA TESS S56-S110 200s Astrocut FFI cubes (MAST AWS S3), Gentile Fusillo et al. (2021), Culpan et al. (2022), ZTF DR22/23, and ESA Gaia DR3/DR4."
---

## Plain-language summary

Using a GPU transit search across four years of 200-second NASA TESS full-frame images, we searched 231,719 white dwarfs and 34,013 hot subdwarfs for brief giant-planet transits like WD 1856+534 b and short-period eclipsing compact binaries. The search blindly recovered WD 1856+534 b and every detectable eclipsing control, found no new intact giant planets—limiting their occurrence rate around white dwarfs to below 0.18% at 1–3 day periods—and identified six vetted compact-binary systems.

## Introduction

Intact giant planets in tight orbits around white dwarfs—represented by WD 1856+534 b (P = 1.408 d, transit duration ~8 min)—probe post-common-envelope survival and high-eccentricity migration, yet their 0.05%–0.5% duty cycles are smeared by standard Fourier searches. TESS Cycles 5–8 (Sectors 56–110) provide all-sky 200-second full-frame imagery capable of resolving 3–15 minute transits across the Gaia white-dwarf and hot-subdwarf population.

## Methods

From an all-sky catalog of 291,195 compact stars (254,648 Gentile Fusillo et al. 2021 white dwarfs with P_WD >= 0.75, G <= 20.2; 36,540 Culpan et al. 2022 hot subdwarfs with G <= 19.0; and 7 embedded controls), we streamed all 880/880 S56–S110 TESS 200s Astrocut cubes and analyzed 265,739 unique stars (231,719 WDs + 34,013 sdBs + 7 controls; 561,462 light curves; 35,562.5 WD-years). Each light curve ran through a dual-channel FP16 rectified-ACF harmonic-comb cBLS GPU engine (100,840 periods across 0.033–14.0 d at dP/P = 6.0e-5; 15,475 LC/s end-to-end, 224x faster than dense GPU BLS), simultaneous 2–24 hr NUFFT, single-dip detection, and uncompressed BJD multi-duration BLS refinement. Validation gates passed cleanly: blind recovery of WD 1856+534 b (P = 1.407927 d, 1.17 s error, 12.0–12.2 sigma across S56/S59/S73, 55.6% unblended depth), 13/13 TESS-detectable eclipsing controls (7/7 live), 29/31 (93.5%) detectable synthetic injections on real TESS noise, and 0/50 time-shuffled false positives.

## Results

A four-stage adversarial funnel reduced 69,026 raw triggers to 28,288 science triggers (40,731 off-pixel 5x5 blends removed), 2,738 high-SNR candidates, 96 uncataloged targets (removing 51 VSX 120 arcsec blends and 93 known variables from the top 240), and 46 finalists audited via 11x11 WCS difference-image centroids, three same-CCD controls, sky checks, ZTF DR22/23, Gaia DR4, and 2017–2026 literature searches. Zero new intact giant planets survived, setting calibrated 95% CL upper limits (1.0 R_J, 56% depth, 0.60 M_sun WD, 0.85x crowding):

| Period Bin | WDs | N_eff | Known | 95% UL (New) | 95% UL (Total) |
|---|---:|---:|---:|---:|---:|
| 0.3–1.0 d | 231,719 | 5,369.0 | 0 | < 0.056% | < 0.056% |
| 1.0–3.0 d | 231,719 | 1,685.0 | 1 | < 0.178% | < 0.282% |
| 3.0–7.0 d | 231,719 | 611.4 | 0 | < 0.490% | < 0.490% |
| 7.0–14.0 d | 231,719 | 259.5 | 0 | < 1.155% | < 1.155% |
| 0.3–14.0 d | 231,719 | 2,396.5 | 1 | < 0.125% | < 0.198% |

Six compact-binary candidates passed every multi-sector forensic test (0.66–4.57 arcsec WCS lock, target fraction 0.87–1.00, controls <= 3.2 sigma, sky <= 1.3 sigma, 2.07–3.85 yr max |O-C| <= 0.042 cyc):

| TIC (Gaia DR3) | Class | G / M_G | Period | Baseline / O-C | WCS / Ctrl | Confirmation & Prior Status |
|---|---|---|---:|---|---|---|
| TIC 415341431 (`5702622559313845632`) | sdB eclipser | 16.22 / +4.26 | 15.0229 hr | 4 sec, 3.85 yr / 0.017 | 3.87" / 3.2σ | ZTF g 1.44 mag (202.7σ); DR4 EB at 2P (resolves exact P) |
| TIC 168168120 (`6078711198800209792`) | WD+dM PCEB | 17.13 / +10.04 | 4.2805 hr | 4 sec, 2.97 yr / 0.042 | 0.66" / 1.7σ | IR excess (G-W1=+2.11); indep. recovery (`wdj125340-5003`) |
| TIC 124573902 (`3777499843652893824`) | WD+dM PCEB | 16.92 / +10.78 | 7.9915 hr | 2 sec, 2.07 yr / 0.017 | 4.57" / 2.2σ | ZTF r 13.9σ + DESI WD+MS; 0 prior period reports |
| TIC 144370604 (`6153172939425919616`) | HW Vir / CV | 16.89 / +5.28 | 3.1340 hr | 2 sec, 2.97 yr / 0.008 | 3.29" / 1.1σ | 36.8% eclipse + DR4 short-ts (aliased); 0 papers |
| TIC 72177745 (`6132026341527645312`) | Ecl. CV / post-CE | 17.12 / +6.16 | 3.7286 hr | 4 sec, 2.97 yr / 0.008 | 1.56" / 1.4σ | DR4 short-ts (1.21 mag, aliased) + FUV/NIR; 0 papers |
| TIC 339420479 (`6124345707347969408`) | sdB+dM refl. | 16.14 / +4.41 | 8.6796 hr | 2 sec, 3.04 yr / 0.008 | 1.05" / 2.1σ | Isolated (n45=0); DR4 short-ts match (8.682 hr); 0 papers |

## Discussion

Twenty-nine finalists were rejected—28 automated kills (18 off-target blends at 8–143 arcsec including ~13.15 d Earthshine troughs, 8 same-CCD artifacts, and 6 already-published systems) plus post-audit demotion of TIC 47354042 (M_G = -0.69 SPB pulsator, 9.96 sigma sky contamination), while TIC 124573902 was promoted via ZTF and DESI confirmation. Eleven targets remain caveated in Tier-2 (attached CSV), notably isolated hot subdwarf TIC 189585273 (G = 13.23), which shows a -61.7% three-cadence Sector 110 dip at BTJD 4360.2713 (plus a -18.1% single-cadence dip 1.366 d earlier) but occurred in a single sector with two of three same-CCD controls showing concurrent 24.7 sigma and 16.0 sigma excursions, requiring momentum-dump and multi-epoch follow-up. Time-series spectroscopy of the southern Tier-1 eclipsers (TIC 124573902, TIC 144370604, TIC 72177745) and high-cadence photometry of crowded Tier-2 white dwarfs (TIC 420581415, TIC 1716834705) are the decisive next tests.
