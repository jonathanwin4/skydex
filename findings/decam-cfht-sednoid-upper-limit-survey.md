---
id: decam-cfht-sednoid-upper-limit-survey
name: "Calibrated Multi-Telescope (DECam W84 + CFHT MegaCam 568) 70–300 AU Sednoid Upper-Limit Survey"
short_description: "82.0 deg² DECam W84 + CFHT 568 curved-parallax survey: 0 Sednoids (>70 AU), <0.112–1.45 deg⁻² (DECam), <0.43 (CFHT)"
subtitle: "72.19 deg² DECam W84 (1,615 CCDs) + 9.83 deg² CFHT 568 QC-pass (7.02 deg² ultra-deep) · 0 Sednoids"
claim: "A calibrated multi-telescope GPU curved-parallax shift-and-stack search for 70-300 AU Sednoids across 72.19 deg^2 of clean non-DEEP Blanco/DECam (MPC W84) multi-night archival fields (27 fields, 1,615 CCDs, 1,359 exposures, 794.8 GB) and 9.83 deg^2 of QC-pass Maunakea CFHT MegaCam (MPC 568) fields (10 QC-pass of 12 fields, 464 total CCDs, 7.02 deg^2 ultra-deep injection-verified, 897 exposures, 341.6 GB; 82.02 deg^2 total QC-pass on RTX 4090/3090 GPUs) uses a v8 soft-logarithmic Huber CUDA kernel (39.35x speedup over baseline, eliminating VR < 25.0 saturation flat-tops at 1.3% compute overhead) calibrated with inverted-parallax (sign = -1.0) negative controls (0/1,137 Campaign 2 FPs; 1/1,615 combined DECam clean FPs), unsaturated Pan-STARRS1 DR2 / SkyMapper DR4 AB zero points, and 3D RK4 Keplerian 70-300 AU synthetic injections (CFHT flat m_50% = 25.91-26.02 AB, 0.031-0.050 arcsec median residual). Blindly recovering 10 cataloged MPC/SkyBoT TNO controls down to gri = 26.08 AB (including 2015 RB280 at 60.7 AU and 2015 VK172) while confirming 0 genuine >70 AU Sednoids after visual and ghost-swarm vetting yields injection-weighted 95% Poisson CL Sednoid surface-density upper limits of < 0.112 deg^-2 (VR_eq <= 24.0) to < 1.14-1.45 deg^-2 (VR_eq <= 26.5) on DECam and < 0.43 deg^-2 (r/gri <= 25.9 AB) across 7.02 deg^2 on Maunakea CFHT."
claim_type: null-result
status: candidate
kind: sednoid-upper-limit-null
uat:
  - "Trans-Neptunian objects"
  - "Kuiper belt"
  - "Detached objects"
  - "Surveys"
  - "Astrometry"
moving: false
discoverer: "Brian Jordan (@bcjordan)"
discovered_date: "2026-12-22"
viewer: figure
images:
  figure: findings/assets/decam-cfht-sednoid-upper-limit-survey/figure.webp
  figure_caption: "(a) Injection-weighted 95% Poisson CL 70-300 AU Sednoid surface-density upper limits for DECam W84 Campaigns 1+2 (72.19 deg^2 clean) and Maunakea CFHT MegaCam 568 (7.02 deg^2 ultra-deep). (b) 3D RK4 Keplerian 70-300 AU synthetic recovery efficiency curves for DECam S01 (VR_50% = 26.65) and CFHT (flat m_50% = 25.91-26.02 AB). (c) Bright-end dynamic range gain from v8 soft-logarithmic Huber over v6 hard-Huber and single-CCD completeness drop on 39-60 d baselines. (d) Ten blindly recovered known cataloged MPC/SkyBoT TNO controls."
  crosshair: false
  scale_label: "DECam W84 + CFHT 568 70-300 AU Sednoid upper limits, 3D RK4 completeness, and MPC controls"
coords: null
identifiers:
  - "2015 RB280"
  - "2015 VK172"
  - "2015 VC170"
  - "2015 VU172"
  - "2015 RU277"
  - "2015 VD173"
  - "2015 RY279"
  - "2015 RE278"
  - "2025 MQ398"
  - "2025 NK551"
summary_rows:
  - label: calibrated footprint
    value: "82.02 deg² QC-pass (72.19 DECam + 9.83 CFHT)"
    dim: "1,615 clean DECam W84 CCDs + 464 CFHT 568 CCDs (7.02 deg² ultra-deep)"
  - label: kernel & neg-ctrl
    value: "v8 soft-Huber (39.35x) · 1 / 1,615 DECam FPs"
    dim: "0 / 1,137 Campaign 2 anti-Earth (sign=-1) FPs; 1.3% overhead eliminates VR<25.0 plateau"
  - label: 3D RK4 depth
    value: "DECam VR_50%=26.65 · CFHT m_50%=25.91-26.02 AB"
    dim: "Flat 70-300 AU CFHT curve (0.031-0.050\" median residual); PS1 DR2 / SkyMapper DR4 AB cal"
  - label: MPC TNO controls
    value: "10 known MPC/SkyBoT TNOs recovered"
    dim: "2015 RB280 (60.7 AU, 0.07\"), 2015 VK172 (gri=26.08 AB), 2025 MQ398, 2025 NK551, and 6 KBOs"
  - label: 95% CL Sednoid ULs
    value: "<0.112-1.45 deg⁻² (DECam) · <0.43 deg⁻² (CFHT)"
    dim: "0 confirmed >70 AU Sednoids; unsubmitted 30-60 AU TNO counts held privately pending MPC review"
reproduce:
  command: "python3 findings/code/decam-cfht-sednoid-upper-limit-survey/reproduce.py"
  files:
    - path: findings/code/decam-cfht-sednoid-upper-limit-survey/reproduce.py
      label: "Pure-stdlib verification of survey areas, neg-ctrl rates, 95% Poisson CL limits, and privacy checks"
    - path: findings/code/decam-cfht-sednoid-upper-limit-survey/summary.json
      label: "Combined DECam W84 + CFHT 568 area, kernel, negative-control, and aggregate validation totals"
    - path: findings/code/decam-cfht-sednoid-upper-limit-survey/sednoid_upper_limits.csv
      label: "Injection-weighted 95% CL 70-300 AU Sednoid surface-density upper limits (DECam + CFHT)"
    - path: findings/code/decam-cfht-sednoid-upper-limit-survey/injection_efficiency.csv
      label: "3D RK4 Keplerian 70-300 AU synthetic recovery efficiency and astrometric residual tables"
    - path: findings/code/decam-cfht-sednoid-upper-limit-survey/known_tno_controls.csv
      label: "All 10 blindly recovered cataloged MPC/SkyBoT TNO controls"
    - path: findings/code/decam-cfht-sednoid-upper-limit-survey/survey_campaigns_qc.csv
      label: "Campaign-level area, CCD, exposure, negative-control, and excluded-field QC accounting"
  repo: null
  data_inputs: "Public NOIRLab Astro Data Archive Blanco/DECam InstCal MEFs (ooi/oow/ood, MPC W84; 794.8 GB across 27 clean non-DEEP fields), CADC CAOM2 public CFHT MegaPrime/MegaCam Elixir exposures (MPC 568; 341.6 GB across 12 fields), MAST Pan-STARRS1 DR2, SkyMapper DR4, MPC Distant/MPCORB, IMCCE SkyBoT, and JPL Horizons."
credit:
  observed_by: "CTIO Blanco 4m / DECam (NOIRLab Astro Data Archive, MPC W84); CFHT MegaPrime/MegaCam (CADC, MPC 568); Pan-STARRS1 DR2; SkyMapper DR4"
  measured_by: "Brian Jordan (@bcjordan), with AI-assisted CUDA curved-parallax shift-and-stack and calibration pipelines"
  found_by: "Brian Jordan (@bcjordan), with AI-assisted analysis"
data:
  survey: "NOIRLab DECam (W84) & CADC CFHT MegaCam (568) archival multi-night imaging"
  release: "27 clean non-DEEP DECam fields (1,615 CCDs) + 12 CFHT MegaCam fields (464 CCDs)"
  usage_rules: "Public archival imaging; derived population upper limits, calibration curves, and known MPC controls only (unsubmitted 30-60 AU candidates withheld pending MPC archival verification)."
known_check:
  date: "2026-12-22"
  sources:
    - "MPC Distant (10,352 objects) and MPCORB Outer (27,449 objects)"
    - "Live IMCCE SkyBoT 300-arcsec cone searches from W84 and 568 across all Solar System classes"
    - "Live JPL Horizons giant-planet and irregular natural-satellite ephemerides"
    - "Skydex outer Solar System findings (no prior combined DECam W84 + CFHT 568 82 deg^2 calibrated 70-300 AU Sednoid upper-limit survey)"
  result: "Ten cataloged MPC/SkyBoT TNOs are blindly recovered as positive controls; zero genuine >70 AU Sednoids survive inverted-parallax, ghost-swarm, and visual cutout vetting."
reported_to: "not yet"
---

## Plain-language summary

Sednoids are detached outer Solar System bodies orbiting beyond 70 AU whose slow apparent motion requires multi-night curved-parallax shift-and-stacking to detect in archival telescope images. Sweeping 82.0 deg² of calibrated Blanco/DECam and Maunakea CFHT MegaCam multi-night imaging with a GPU soft-Huber kernel recovers 10 known trans-Neptunian objects down to magnitude 26.08 AB, detects zero genuine >70 AU Sednoids, and places calibrated 95% confidence upper limits of <0.112–1.45 deg⁻² (DECam) and <0.43 deg⁻² (CFHT) across 70–300 AU.

## Introduction

Multi-night shift-and-stack searches for `70–300 AU` Sednoids must track Earth's curved reflex parallax without being swamped by cosmic rays, bright-star halos, or uncalibrated zero points. We combined archival non-DEEP Blanco/DECam (`W84`) fields (Campaigns 1 and 2) with sub-arcsecond Maunakea CFHT MegaCam (`568`) fields to measure completeness-calibrated `70–300 AU` Sednoid surface-density limits and quantify single-CCD baseline constraints for future wide-field searches.

## Methods

Across three multi-night campaigns on RTX 4090/3090 GPUs, we processed `72.19 deg²` of clean DECam `W84` imaging (`27` fields, `1,615` CCDs, `1,359` exposures, `794.8 GB` from NOIRLab) and `9.83 deg²` of QC-pass CFHT MegaCam `568` imaging (`10/12` fields, `464` total CCDs, `7.02 deg²` ultra-deep injection-verified, `897/897` Elixir exposures, `341.6 GB` from CADC). CUDA kernel optimization accelerated the curved-parallax CUDA kernel `39.35x` over naive FP32 (`156.42 s -> 3.975 s`, `6,284.3 G-samples/s/GPU` on RTX 4090). Replacing hard `5.5σ` Winsorization (`v6`) with a hardware-SFU soft-logarithmic Huber transition (`v8`, `1.3%` overhead) eliminated the `VR < 25.0` saturation flat-top ceiling, raising bright `VR = 21.0–25.5` synthetic recovery from `1/8` to `8/8` (`100%`) alongside faint `70–300 AU` recoveries. Every CCD executed an exact anti-Earth (`sign = -1.0`) inverted-parallax negative control (`0/1,137` Campaign 2 FPs; `1/1,615` combined clean DECam FPs = `0.00062 FP/CCD`). Photometric zero points were anchored to unsaturated Pan-STARRS1 DR2 and SkyMapper DR4 stars (`MAD = 0.024–0.116 mag`), and completeness was measured via blind 3D RK4 Keplerian `70–300 AU` synthetic injections.

## Results

Ten cataloged MPC/SkyBoT TNOs were blindly recovered and visually verified on CFHT MegaCam (`known_tno_controls.csv`): `2015 RB280` (`60.7 AU`, `r = 23.77`, SkyBoT `0.07"`), `2015 VK172` (`gri = 26.08`, `37.0 AU`), `2025 MQ398` (`23.46`), `2015 VC170` (`23.85`, `0.80"`), `2025 NK551` (`23.69`), `2015 VU172` (`24.53`, `0.48"`), `2015 RU277` (`23.63`, `0.38"`), `2015 VD173` (`25.01`, `0.45"`), `2015 RY279` (`24.32`, `0.59"`), and `2015 RE278` (`25.25`, `0.44"`), alongside known DECam control diagnostics (`2011 HJ103` single-CCD chip crossing). Aggregate counts of unsubmitted `30–60 AU` moving objects (`24` visually confirmed across DECam Campaigns 1–2 and `171` Tier-A plus `1` Tier-B on CFHT MegaCam) validate Kuiper Belt sensitivity and are held privately pending MPC archival verification.

On DECam `S01`, `36` 3D RK4 injections achieved `100%` (`15/15`) recovery at `VR <= 26.3` and `67%` (`4/6`) at `VR = 26.5–26.6` (`VR_50% = 26.65`). Across `7.02 deg²` of ultra-deep CFHT MegaCam imaging (`N = 294` injections), `m_50%` remained flat from `70` to `300 AU`: `25.91 AB` (`70–100 AU`, `0.031"` median residual), `26.02 AB` (`105–160 AU`, `0.050"`), and `25.92 AB` (`165–300 AU`, `0.040"`). Zero genuine `>70 AU` Sednoids survived visual and ghost-swarm vetting, yielding injection-weighted 95% Poisson CL upper limits (`3.00 / A_eff`; `sednoid_upper_limits.csv`):

| Survey Component | Mag Limit | Short-Base `A_eff` (deg²) | Long-Base `A_eff` (deg²) | Camp. 1 `A_eff` (deg²) | Combined `A_eff` (deg²) | 95% CL Upper Limit (`70–300 AU`) |
|---|---|---:|---:|---:|---:|---:|
| DECam `W84` (Camp. 1+2) | `VR_eq <= 24.0` | 21.38 | 5.36 | 0.00 | 26.74 | **`< 0.112 deg⁻²`** |
| DECam `W84` (Camp. 1+2) | `VR_eq <= 24.5` | 15.43 | 3.19 | 0.00 | 18.63 | **`< 0.161 deg⁻²`** |
| DECam `W84` (Camp. 1+2) | `VR_eq <= 24.8` | 8.70 | 2.18 | 0.00 | 10.88 | **`< 0.276 deg⁻²`** |
| DECam `W84` (Camp. 1+2) | `VR_eq <= 25.0` | 4.63 | 1.53 | 5.29 | 11.45 | **`< 0.262 deg⁻²`** |
| DECam `W84` (Camp. 1+2) | `VR_eq <= 25.5` | 0.51 | 0.36 | 5.00 | 5.87 | **`< 0.511 deg⁻²`** |
| DECam `W84` (Camp. 1+2) | `VR_eq <= 26.0` | 0.04 | 0.05 | 3.62 | 3.72 | **`< 0.807 deg⁻²`** |
| DECam `W84` (Camp. 1+2) | `VR_eq <= 26.5` | 0.00 | 0.01 | 2.06 | 2.07 | **`< 1.45 deg⁻²`** (`< 1.14` geom) |
| CFHT `568` (Ultra-Deep) | `r/gri <= 25.9` | 7.02 | 0.00 | 0.00 | 7.02 | **`< 0.43 deg⁻²`** |

## Discussion

Excluded and null fields are accounted for transparently: DECam `S07` (M83, `28` neg-FPs), `W10` (`0/59` wide-dithered overlap), and `W07`/`W22` (aborted early on a slow shallow host); CFHT sidereal null fields `C03` (`41.0 d`), `C06` (`31.9 d`), and `C09` (`33.2 d`, `0` fwd, `0/0/3` neg-FPs); and failed-QC 2010 600s CFHT fields `C10` (`0/12` injections) and `C12` (`5,982` neg-FPs). All raw `>100 AU` triggers failed vetting (`7` DECam galaxy/spike/bleed artifacts; `187` CFHT visual/tracking artifacts including a visually circular `>100 AU` trigger exposed as part of a `35`-trigger bright-star internal reflection swarm at `v_app ~ (-15, +5) "/day`). Injections quantify a sharp survey-design limit: single-CCD `30–60 d` baselines drop recovery from `93.4%` (`5.2–7.1 d`) to `47.1%` (`0%` on `57–59 d` fields) due to `>2048 px` reflex-parallax chip-edge crossing and `1.25"` coarse-grid stride loss. Future long-baseline Sednoid searches should pair adjacent-CCD focal-plane mosaicking with `<= 0.70"` coarse grids.
