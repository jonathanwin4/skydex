---
id: spherex-dr1-qr3-comet-volatiles-outbursts
name: "SPHEREx DR1+QR3 (0.75–5.0 µm) Uniform 44-Comet H2O/CO2/CO Atlas and Two-Pass IR Outburst Spectral Evolution"
short_description: "SPHEREx DR1+QR3 0.75-5 um survey: 44-comet H2O/CO2/CO atlas and two-pass IR spectral evolution of 179 variables"
claim: "Using ~28,300 NASA SPHEREx DR1+QR3 Level-2 spectral exposures (0.75–5.0 µm, 2025W17–2026W47), we deliver (A) a uniform 44-comet H2O/CO2/CO volatile atlas validated against interstellar comet 3I/ATLAS (Dec 2025 CO2/H2O = 0.240 ± 0.007 linear-continuum / 0.224 ± 0.008 log-continuum at 24\", matching published 0.23 within 4%) and zero-gas water-ice asteroids 24 Themis (21.4σ 3.1 µm frost) and 65 Cybele (6.1σ), yielding 21/38 aperture-vetted CO2, 17/35 H2O, and 4/32 CO detections versus 0/38 CO2 and 0/32 CO in 5'-offset sky nulls and revealing a ~5–10x CO2/H2O elevation in LPC/DNC comets over hypervolatile-depleted JFCs; and (B) a two-pass DR1-to-QR3 spectral evolution survey of 8 FUor/EXor controls, 179 NEOWISE high-amplitude variables (145 unblended), and 60 non-variable null stars (35 clean nulls: 0.0049 mag median drift, 0/35 strict FPs), capturing -26.1% (-5.8σ) 2.3 µm CO bandhead deepening in V1298 Cep, -0.412 mag (-7.1σ) brightening in V1647 Ori, and 79 continuum / 29 color-slope / 12 molecular-feature changers while transparently separating the 77/179 pulsating AGB/Mira fraction from 3 non-AGB molecular changers."
claim_type: archival survey
status: candidate
kind: infrared-spectroscopic-survey
uat:
  - "Comets"
  - "Infrared spectroscopy"
  - "Interstellar objects"
  - "FU Orionis stars"
moving: false
discoverer: "Brian Jordan (@bcjordan)"
discovered_date: "2026-12-22"
viewer: figure
images:
  figure: findings/assets/spherex-dr1-qr3-comet-volatiles-outbursts/figure.webp
  figure_caption: "Uniform 44-comet CO2/H2O vs. heliocentric distance across dynamical classes (left) and 1,259 real-pixel 2D Haser injection completeness curves (right)."
  crosshair: false
  scale_label: "SPHEREx DR1+QR3 0.75-5.0 um comet volatile atlas, molecular spectra, and two-pass IR outburst evolution"
  cutout_label: "44-comet CO2/H2O snow-line dichotomy and two-pass IR outburst spectra"
  cutouts:
    - src: findings/assets/spherex-dr1-qr3-comet-volatiles-outbursts/figure.webp
      label: "44-comet CO2/H2O vs. heliocentric distance and 1,259 real-pixel Haser coma injection calibration"
    - src: findings/assets/spherex-dr1-qr3-comet-volatiles-outbursts/comet_molecular_spectra.webp
      label: "SPHEREx 2.4-5.0 um molecular spectra of 6 representative 2025-2026 comets (C/2024 J3, C/2025 A6, C/2023 R1, C/2022 N2, 235P, 240P-B)"
    - src: findings/assets/spherex-dr1-qr3-comet-volatiles-outbursts/outburst_two_pass_evolution.webp
      label: "Two-pass DR1 vs. QR3 0.75-5.0 um spectra of V1298 Cep, SPICY 30021, V1647 Ori, high-amplitude SPLICES variables, and non-variable null floor"
coords: null
identifiers:
  - "C/2025 N1"
  - "C/2025 A6"
  - "C/2024 J3"
  - "V1298 Cep"
  - "V1647 Ori"
summary_rows:
  - label: Part A controls
    value: "3I/ATLAS CO2/H2O = 0.240 (lin) / 0.224 (log)"
    dim: "Within 4% of arXiv:2601.06759 (0.23); 24 Themis (21.4σ) & 65 Cybele (6.1σ) 3.1 um ice, 0 gas"
  - label: 44-comet atlas
    value: "21/38 CO2 · 17/35 H2O · 4/32 CO"
    dim: "Aperture-vetted (12\" & 24\") vs. 0/38 CO2 and 0/32 CO in 5'-offset sky nulls; 11 direct CO2/H2O"
  - label: injection floor
    value: "1,259 Haser comae + 3,000 sky nulls"
    dim: "Q80(CO2)=1.9e25-1.0e26, Q80(CO)=2.5e26-3.0e27, Q80(H2O)=1.0e27->1e28 mol/s (1.5-3.8 AU)"
  - label: Part B controls
    value: "V1298 Cep CO 2.3 um -26.1% (-5.8σ)"
    dim: "V1647 Ori -0.412 mag (-7.1σ); SPICY 30021 (-0.013) & FU Ori (-0.010) flat; 0/35 clean nulls"
  - label: 179 IR variables
    value: "79 cont · 29 color · 12 molecular"
    dim: "145 unblended; SPLICES audit separates 77/179 OAGB/CAGB Miras (9/12 feat) from 3 non-AGB (U/N)"
reproduce:
  command: "python3 findings/code/spherex-dr1-qr3-comet-volatiles-outbursts/reproduce.py"
  files:
    - path: findings/code/spherex-dr1-qr3-comet-volatiles-outbursts/reproduce.py
      label: "Pure-stdlib verification of Part A controls, 44-comet volatile atlas, injection thresholds, and Part B outburst evolution"
    - path: findings/code/spherex-dr1-qr3-comet-volatiles-outbursts/summary.json
      label: "Combined Part A and Part B headline counts, null floors, AGB breakdown, and caveats"
    - path: findings/code/spherex-dr1-qr3-comet-volatiles-outbursts/comet_atlas_catalog.csv
      label: "Uniform 44-comet H2O/CO2/CO molecular table across 12\"/24\"/48\" apertures with 5'-offset trajectory nulls and flags"
    - path: findings/code/spherex-dr1-qr3-comet-volatiles-outbursts/outburst_evolution_catalog.csv
      label: "Two-pass DR1-to-QR3 spectral evolution table for 8 FUor/EXor controls, 179 SPLICES variables, and 25 null-star summaries"
    - path: findings/code/spherex-dr1-qr3-comet-volatiles-outbursts/controls_and_injections.json
      label: "Part A control recoveries (3I/ATLAS, 24 Themis, 65 Cybele), 1,259 Haser injections, 3,000 sky nulls, and Part B null/injection calibration"
  repo: null
  data_inputs: "Public NASA SPHEREx DR1 (2025W17-2026W20) and QR3 (2026W20-2026W47) Level-2 spectral images via NASA/IPAC IRSA public S3 archive; JPL SBDB/Horizons ephemerides; IRSA SPLICES NEOWISE variable star catalog."
credit:
  observed_by: "NASA SPHEREx Mission (DR1 & QR3 Level-2 spectral archive via NASA/IPAC IRSA); NEOWISE / IRSA SPLICES"
  measured_by: "Brian Jordan (@bcjordan), with AI-assisted moving-target spectral extraction, Haser injection, and two-pass photometry pipelines"
  found_by: "Brian Jordan (@bcjordan), with AI-assisted analysis"
data:
  survey: "NASA SPHEREx DR1 + QR3 (0.75-5.0 um)"
  release: "SPHEREx DR1 (2025W17-2026W20) and QR3 (2026W20-2026W47) Level-2 Spectral Images"
  usage_rules: "Public non-embargoed NASA/IPAC IRSA archive data; derived catalogs, summary JSON, and compressed WebP plots only."
known_check:
  date: "2026-12-22"
  sources:
    - "JPL Small-Body Database (97 2025-2026 perihelion comets, q < 4 AU) and Horizons ephemerides"
    - "Published SPHEREx 3I/ATLAS benchmarks (arXiv:2512.07318, arXiv:2601.06759), V1298 Cep (arXiv:2612.28744), and water-ice asteroid studies (Campins et al. 2010, Licandro et al. 2011)"
    - "IRSA SPLICES catalog (source classifications separating OAGB/CAGB Miras from U/I/N/YSO variables)"
  result: "Control benchmarks reproduce published 3I/ATLAS CO2/H2O and asteroid 3.1 um ice bands; uniform 44-comet volatile atlas and two-pass DR1-to-QR3 outburst spectral evolution are newly measured archival syntheses."
reported_to: "not yet"
---

## Plain-language summary

NASA's SPHEREx space telescope maps the entire sky across 102 infrared wavelengths every six months, measuring water, carbon dioxide, and carbon monoxide in comets while tracking spectral changes in variable infrared stars. Analyzing ~28,300 public exposures, we deliver a 44-comet volatile atlas showing dynamically young comets have far higher CO2/H2O ratios than evolved Jupiter-family comets, and track one-year spectral evolution across 179 variable stars and 8 eruptive protostars—capturing cooling CO absorption in V1298 Cep.

## Introduction

Telluric absorption blocks ground-based spectroscopy of cometary `2.7 µm` `H2O` and `4.26 µm` `CO2`, while multi-epoch `0.75–5.0 µm` spectroscopy of eruptive young stellar objects (FUors/EXors) has been limited to small pointed samples. SPHEREx DR1 + QR3 (`2025W17–2026W47`) provides uniform all-sky linear-variable-filter (`LVF`) spectroscopy across `0.75–5.0 µm`, enabling both a Solar System volatile census and two-pass spectral-evolution monitoring.

## Methods

In Part A, we masked corrupted Level-2 bits (`0, 1, 2, 6, 11, 15`, keeping informational `SOURCE` bit `21`), extracted empty-sky-subtracted `12"`, `24"`, and `48"` spectra for `44` bright 2025–2026 comets (`7,841` FITS files) alongside `5'`-offset nulls, and calibrated Haser production rates (`v_exp = 0.8 r_h^-0.5 km/s`) using `1,259` real-pixel 2D coma injections and `3,000` random-sky nulls. In Part B, `250 KB/file` byte-range cutout reads across `19,670` DR1+QR3 exposures (`103,381` `9"`/`15"` measurements) tracked `8` FUor/EXor controls, `179` high-amplitude IRSA SPLICES NEOWISE variables, and `60` non-variable null stars (`35` unblended), validated by `200` pass-label shuffles per target and `150` real-star spectral injections.

## Results

In Part A, `3I/ATLAS` (`C/2025 N1`, Dec 2025, `r_h = 2.15 AU`) yields `H2O` (`34.0σ`), `CO2` (`501.4σ`), and `CO` (`36.9σ`) with linear-continuum `CO2/H2O = 0.240 ± 0.007` (`24"`) and `0.235 ± 0.008` (`48"`), versus `0.224 ± 0.008` (`24"`) in log-linear atlas mode—both within `4%` of `arXiv:2601.06759` (`0.23`) and confirming a `~30–40x` post-perihelion `H2O` turn-on since Aug 2025 (`CO2/H2O = 3.1–6.0`). Controls `24 Themis` and `65 Cybele` show zero gas (`<= +0.7σ`) while recovering `3.1 µm` water-ice frost (`21.4σ`, `17.8%`; `6.1σ`, `8.2%`). Requiring `12" >= 2.5σ` and `24" >= 3.0σ` across all `44` comets yields `21/38` `CO2`, `17/35` `H2O`, and `4/32` `CO` detections (`3I/ATLAS`, `C/2024 J3`, `C/2025 A6`, `C/2024 J2`) versus `0/38` `CO2`, `3/36` low-`|b|` `H2O`, and `0/32` `CO` in `5'`-offset nulls. Direct ratios (`11` comets) and limits show CO2-poor JFCs inside `2.4 AU` (`0.007–0.218`, median `0.073`; `220P < 0.018`, `499P < 0.039`) versus CO2-rich LPCs/DNCs (`0.226–0.847`, median `0.352`, active to `4.05 AU`). In Part B, `35` clean nulls establish `0.0049 mag` median drift (`0.0799 mag` 99th percentile; `0/35` strict FPs). Controls capture `+0.205 mag` fading and `-26.1%` (`-5.8σ, p = 0.010`) `2.3 µm` CO deepening in `V1298 Cep` (`Δt = 339 d`), `-0.412 mag` (`-7.1σ`) brightening in `V1647 Ori`, and flat plateaus in `SPICY 30021` (`-0.013`) and `FU Ori` (`-0.010`). Among `145` unblended variables, `79` show continuum changes (`|Δm| >= 0.15, |Z| >= 5`), `29` color-slope changes, and `12` molecular-feature changes (`max|Z_feat| >= 3.5, p <= 0.03`).

| Target | Sample / Class | Baseline / `r_h` | Key Measurement (`0.75–5.0 µm`) | Notes |
| --- | --- | --- | --- | --- |
| 3I/ATLAS (`C/2025 N1`) | Part A / ISO | `2.15 AU` | `CO2/H2O = 0.240` (lin) / `0.224` (log); `CO/CO2 = 1.99` | Matches `0.23` (`arXiv:2601.06759`) |
| C/2025 A6 (Lemmon) | Part A / LPC | `2.12 AU` | `CO2/H2O = 0.847 ± 0.042`; `CO` `21.4σ` | `Δt_HC = 4.0 d`, `b = -6.1 deg` |
| C/2024 J3 (ATLAS) | Part A / DNC | `3.93 AU` | `CO2` `58.8σ`, `CO` `107.2σ`, `CO2/H2O = 0.477` | Active beyond snow line |
| 235P/LINEAR | Part A / JFC | `2.06 AU` | `H2O` `21.6σ`, `CO2` `19.6σ`, `CO2/H2O = 0.007` | Strongly CO2-depleted JFC |
| V1298 Cep | Part B / FUor | `339 d` | `Δm = +0.205`; `CO 2.3 µm` `-26.1%` (`-5.8σ`) | Post-peak disk cooling |
| V1647 Ori | Part B / EXor-FUor | `361 d` | `Δm = -0.412` (`-7.1σ`); `Δcol = +0.341` | Brightening + reddening |
| J184946.18+052053.4 | Part B / SPLICES `U` | `164 d` | `Δm = +0.601` (`+12.0σ`); `CO 4.65 µm` `-38.6%` (`-5.0σ`) | Non-AGB molecular changer |
| J184650.97+021647.6 | Part B / SPLICES `U` | `164 d` | `CO 4.65 µm` `+18.1%` (`+4.5σ`); `H2O 2.7 µm` `+24.6%` | Non-AGB molecular changer |

## Discussion

Linear sideband subtraction (`3I/ATLAS` `0.240`) and log-linear atlas subtraction (`0.224`) differ by `~7%` in `H2O` from `2.7 µm` continuum curvature; sequential LVF scanning introduces `1–33 d` inter-band gaps (`dt_h2o_co2_days` tabulated), and optical depth or `v_exp` shifts absolute `Q` (`CO2/H2O` is `v_exp`-invariant). Galactic-plane crowding (`|b| < 10 deg`) and `6.15"` pixels flag `34/179` variables (including `Gaia 17bpi`) as dual-aperture blends. Crucially, IRSA SPLICES classes show `77/179` NEOWISE variables (`67 OAGB + 10 CAGB`, including both bottom-panel stars in `outburst_two_pass_evolution.webp`, whose legend grouped all 145 unblended variables) are pulsating AGB/Mira stars driving `9/12` molecular changers; the `3` unblended non-AGB (`U`/`N`) molecular candidates (`J184946.18+052053.4`, `J184650.97+021647.6`, `J185013.17-011835.4`) require `R > 1,000` near-IR spectroscopy to distinguish YSOs from obscured evolved stars. Narrow `CO 2.3 µm` (`-15%`) and `Brα 4.05 µm` (`+25%`) injections recover at `0–8%` on faint `W1 ~ 10–13` stars at `R ~ 40–130`.
