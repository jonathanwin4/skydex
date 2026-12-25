---
id: spherex-dr1-lotss-dr3-racs-cosmic-dipole-verdict
name: "Multi-Probe Cosmic Dipole Verdict: SPHEREx DR1 94-Channel Spectroscopic Compton–Getting, Gaia DR4 QSOs, LoTSS DR3 (13.67M), and ASKAP RACS-low2 (5.32M)"
short_description: "No >5σ cosmic dipole breakdown survives SPHEREx DR1 94-band spectroscopy, LoTSS DR3 (13.7M), RACS-low2 & Gaia DR4"
subtitle: "12,288 SPHEREx tiles · 567k–740k Gaia DR4 QSOs · 13.67M LoTSS DR3 + 5.32M RACS-low2 · 0.73σ–0.87σ jackknife vs CMB"
claim: "Across four independent all-sky datasets—the full SPHEREx DR1 102-channel spectral cube (12,288/12,288 tiles), Gaia DR4 quasars and matched halo stars (5.45M QSOs, 396k halo stars), LOFAR LoTSS DR3 (13.67M sources) + DR2 (4.40M), and ASKAP RACS-low2 (5.32M sources)—no >5σ kinematic breakdown of the Cosmological Principle (FLRW) survives rigorous systematics control. After masking a newly identified 25x SPHEREx He I 1.083 um atmospheric airglow spike (6 channels that otherwise bias unmasked fits to a spurious 8.1σ exclusion), footprint-immune 94-channel Gaia DR4 QSO x SPHEREx SED-ratio Compton–Getting regression yields beta = (-0.99 +/- 2.72) x beta_CMB (-0.73σ vs CMB; 1.71σ below 3.67x) and QSO-minus-Star differentials (-2.10 +/- 3.61) to (-5.37 +/- 3.08) x beta_CMB (1.60–2.94σ below 3.67x), while the diffuse cube gives an honest foreground-limited physical-EBL bound of (-12.5 +/- 9.1) x beta_CMB (95% UL < +5.7x). In radio counts, exact 5-deg declination-ring marginalization removes LoTSS DR3's inverted-U declination density bias (+12.6% peak-to-trough, which corrupts raw 3D fits at 7.4σ–33σ) while preserving 99.3% of the CMB dipole, aligning North and South to RA = 168.3 deg (DeltaRA = 0.3 deg from CMB) with joint amplitude fading from 3.03 +/- 0.76 x beta_CMB (15/15 mJy) to 1.75 +/- 1.01 x beta_CMB (0.75σ 1D / 0.84σ 2D at 50/30 mJy) and dropping to 1.37σ (1D) / 0.87σ (2D) even at 15/15 mJy under 12-RA spatial jackknife covariance (1.96x error inflation)."
claim_type: archival survey
status: candidate
kind: cosmological-isotropy-test
uat:
  - "Cosmological principle"
  - "Cosmic anisotropy"
  - "Quasars"
  - "Extragalactic radio sources"
moving: false
discoverer: "Brian Jordan (@bcjordan)"
discovered_date: "2026-12-22"
viewer: figure
images:
  figure: findings/assets/spherex-dr1-lotss-dr3-racs-cosmic-dipole-verdict/fig4_master_verdict_multiprobe.webp
  figure_caption: "Master multi-probe cosmic dipole synthesis across 15 airglow-free probes and controls (left) and collapse of >5σ tension down to 0.73σ–2.27σ (0.87σ 12-RA jackknife) under declination-ring and airglow systematics control (right)."
  crosshair: false
  scale_label: "All-sky multi-probe FLRW isotropy test (SPHEREx DR1 + Gaia DR4 + LoTSS DR3 + RACS-low2)"
  cutout_label: "Master verdict synthesis, SPHEREx 94-channel Compton–Getting, radio declination/flux dissection, and all-sky Mollweide maps"
  cutouts:
    - src: findings/assets/spherex-dr1-lotss-dr3-racs-cosmic-dipole-verdict/fig4_master_verdict_multiprobe.webp
      label: "Master 15-probe synthesis forest plot & collapse of >5σ tension under systematics control (0.73σ–0.87σ jackknife)"
    - src: findings/assets/spherex-dr1-lotss-dr3-racs-cosmic-dipole-verdict/fig1_compton_getting_94_spectrum.webp
      label: "SPHEREx DR1 clean 94-ch QSO SEDs (He I 1.083 µm masked), regression (-0.99±2.72 β_CMB), 0.9999 injection linearity & diffuse floor"
    - src: findings/assets/spherex-dr1-lotss-dr3-racs-cosmic-dipole-verdict/fig2_radio_declination_and_flux_dissection.webp
      label: "LoTSS DR3 inverted-U vs flat RACS declination profiles, 5° dec-ring collapse, joint velocity vs flux cut & 12-RA jackknife"
    - src: findings/assets/spherex-dr1-lotss-dr3-racs-cosmic-dipole-verdict/fig3_allsky_mollweide_maps.webp
      label: "All-sky Galactic Mollweide coverage: SPHEREx DR1 3.1 µm (12,288 tiles), LoTSS DR3 (13.67M), and ASKAP RACS-low2 (5.32M)"
coords: null
identifiers:
  - "SPHEREx DR1 All-Sky 102-Channel Spectral Cube (12,288 Norder5 Tiles)"
  - "Gaia DR4 Quasars (GaiaCrf4 + QsoCandidates + 396k Matched Halo Stars)"
  - "LOFAR LoTSS DR3 (13.67M Sources) & LoTSS DR2 (4.40M Sources)"
  - "ASKAP RACS-low2 (5.32M Sources)"
summary_rows:
  - label: SPHEREx Clean-94 QSOs
    value: "-0.99 ± 2.72 × β_CMB"
    dim: "N=567,494 (|b|>40°, |β_ecl|>20°), -0.73σ vs CMB, 1.71σ below 3.67×; He I 1.083 µm masked (6 ch)"
  - label: QSO − Halo Star Diff.
    value: "-2.10 ± 3.61 to -5.37 ± 3.08 × β_CMB"
    dim: "N=739,955 QSOs vs 106,339 stars (|b|>30°); 1.60–2.94σ below 3.67×; zero super-CMB boost"
  - label: SPHEREx Diffuse EBL
    value: "-12.5 ± 9.1 × β_CMB (95% UL < +5.7×)"
    dim: "175,504 NSIDE=128 pixels; foreground-limited by 4–16% KEL98 zodi residual (obsMono: +0.23 ± 0.97×)"
  - label: Joint Radio (5° Dec-Ring)
    value: "3.03 ± 0.76× → 1.75 ± 1.01× β_CMB"
    dim: "RA=168.3° (ΔRA=0.3° from CMB); 15/15 mJy (2.27σ 2D) → 20/15 (1.49σ) → 50/30 mJy (0.84σ)"
  - label: Radio 12-RA Jackknife
    value: "3.03 ± 1.48 × β_CMB (0.87σ 2D)"
    dim: "1.96× covariance inflation from 10–30° mosaic/LSS variance; drops 15/15 mJy to 1.37σ 1D / 0.87σ 2D"
  - label: Calibration & Controls
    value: "0.9999 linearity · GC to 2.0°"
    dim: "Recovers Earth v_⊕=29.8 km/s & CMB 1.0×; seasonal-zodi trap nulled (χ²_r=1.01); 396k halo stars → (359.5°, -2.0°)"
reproduce:
  command: "python3 findings/code/spherex-dr1-lotss-dr3-racs-cosmic-dipole-verdict/reproduce.py"
  files:
    - path: findings/code/spherex-dr1-lotss-dr3-racs-cosmic-dipole-verdict/reproduce.py
      label: "Pure-stdlib verification of all SPHEREx, radio, Gaia controls, clean-94 fits, dec-ring MLE, and 12-RA jackknife results"
    - path: findings/code/spherex-dr1-lotss-dr3-racs-cosmic-dipole-verdict/multiprobe_summary.csv
      label: "Unified flat table of all 29 primary multi-probe measurements, controls, flux cuts, and jackknife uncertainties"
    - path: findings/code/spherex-dr1-lotss-dr3-racs-cosmic-dipole-verdict/controls_and_injections.json
      label: "Frozen pre-unblinding plan, 100-ch synthetic positive/trap controls, 500x MC nulls, 0.9999 real QSO injections, and DR2 NB mocks"
    - path: findings/code/spherex-dr1-lotss-dr3-racs-cosmic-dipole-verdict/spherex_clean94_results.json
      label: "Clean 94-channel QSO, Halo Star, QSO-Star, and diffuse EBL fits plus unmasked 100-channel He I 1.083 µm airglow trap comparison"
    - path: findings/code/spherex-dr1-lotss-dr3-racs-cosmic-dipole-verdict/radio_decring_and_gaia_forensics.json
      label: "LoTSS DR3/DR2 and RACS-low2 declination density profiles, raw 3D vs 5-deg dec-ring NB MLE, 12-RA jackknife, and Gaia DR4 controls"
  repo: null
  data_inputs: "Public SPHEREx DR1 All-Sky Spectral Cube (12,288 Norder5 tiles, zodi_scaling_v2, Level-2 opposite-season exposures), ESA Gaia DR4 (GaiaCrf4, QsoCandidates, GaiaSource, TotalGalacticExtinctionMapOpt), LOFAR LoTSS DR3 (v1.0, 13.67M) & DR2 (v110, 4.40M), and ASKAP RACS-low2 (AS110 v02, 5.32M)."
credit:
  observed_by: "NASA SPHEREx Mission, ESA Gaia Collaboration, LOFAR Surveys Collaboration (LoTSS DR2/DR3), and CSIRO ASKAP RACS Team"
  measured_by: "Brian Jordan (@bcjordan)"
  found_by: "Brian Jordan (@bcjordan)"
data:
  survey: "SPHEREx DR1 + Gaia DR4 + LOFAR LoTSS DR3/DR2 + ASKAP RACS-low2"
  release: "Public 2026 All-Sky Releases (SPHEREx DR1, Gaia DR4, LoTSS DR3 v1.0, RACS-low2 v02)"
  usage_rules: "All four surveys are public open-science archives; only compact derived tables, summary CSVs, verification code, and compressed WebP diagnostic plots are committed."
known_check:
  date: "2026-12-22"
  sources:
    - "Böhme et al. (2025, Phys. Rev. Lett. 135, 201001) multi-survey radio dipole literature (LoTSS DR2 + RACS + NVSS)"
    - "Secrest et al. (2021, 2022) CatWISE2020 quasar dipole literature and Ellis & Baldwin (1984) kinematic benchmark"
    - "NASA/IPAC IRSA SPHEREx DR1 documentation (zodi_scaling_v2 & He I 1.083 µm airglow characteristics)"
    - "LOFAR LoTSS DR3 v1.0, ASKAP RACS-low2 v02, and ESA Gaia DR4 public release documentation"
  result: "First joint test combining all-sky 94-channel SPHEREx DR1 spectroscopic Compton–Getting (3.10M Gaia DR4 QSO & halo star spectra + 175.5k diffuse pixels) with 5-deg declination-ring marginalized LoTSS DR3 (13.67M) + RACS-low2 (5.32M); establishes that no >5σ FLRW violation survives declination, airglow, and spatial-covariance systematics."
reported_to: "not yet"
---

## Plain-language summary
Recent radio-galaxy and mid-infrared quasar surveys reported a cosmic dipole roughly three times larger than expected from our motion relative to the Cosmic Microwave Background (CMB). Combining four all-sky datasets—NASA's SPHEREx DR1 102-band spectral cube, 5.45M Gaia DR4 quasars, 13.67M Northern radio sources from LOFAR LoTSS DR3, and 5.32M Southern sources from ASKAP RACS-low2—we uncover major hidden systematics (Earth-atmosphere helium airglow in SPHEREx and an inverted-U declination density wave in LoTSS DR3) and find that no `>5σ` breakdown of the Cosmological Principle survives control.

## Introduction
Reported `>5σ` matter-dipole excesses (`~3.7× β_CMB` in LoTSS DR2 + RACS + NVSS) challenge the kinematic Ellis–Baldwin expectation (`β_CMB = 1.2336 × 10⁻³`, `RA = 167.94°, DEC = -6.94°`), but number counts remain vulnerable to declination drifts, mosaic variance, and footprint priors. SPHEREx DR1 enables a footprint-immune spectroscopic Compton–Getting test on quasar SED ratios, while LoTSS DR3 (`3×` DR2) paired with RACS-low2 enables non-parametric declination-ring control across both hemispheres.

## Methods
Prospective cuts and estimators were frozen before unblinding and verified via synthetic 100-channel controls (recovering Earth's `29.8 km/s` orbital velocity and CMB `1.0×` while nulling achromatic and seasonal-zodi traps at `χ²_r = 0.999` across `500×` MC nulls), real-data `738k`-QSO chromatic injections (`0.9999` linearity at `1.0×`, `2.0×`, `3.67×`), LoTSS DR2 Negative Binomial (NB) mocks, and `396k` matched Gaia DR4 halo stars (recovering the Galactic Center to `2.0°` at `l = 359.5°, b = -2.0°`).

We processed all `12,288/12,288` SPHEREx DR1 `Norder5` tiles (`0` errors) into `175,504` source-masked `NSIDE=128` diffuse pixels and `3,098,548` aperture-minus-annulus QSO and halo-star spectra with 24-wedge ecliptic-longitude jackknife covariance and Gaia DR4 extinction correction. For LoTSS DR3 (`13.67M`), DR2 (`4.40M`), and RACS-low2 (`5.32M`), we marginalize a free intercept per `5°` declination ring in NB maximum likelihood (removing arbitrary $f(\delta)$ biases while retaining `99.3%` of the CMB dipole) and estimate correlated variance via a 12-RA spatial jackknife.

## Results
Visual audit revealed a `25×` **`He I 1.083 µm` atmospheric airglow spike** (`1.025–1.139 µm`, `6` channels, `0.76 MJy/sr`) that creates spurious `|Δ_CG| ≈ 15` leverage points (a fake `8.1σ` exclusion if unmasked). Masking these six channels yields clean 94-channel QSO SED-ratio constraints of **`(-0.99 ± 2.72) × β_CMB`** (`-0.73σ` vs. CMB; `1.71σ` below `3.67×`), QSO−Star differentials of `(-2.10 ± 3.61)` to `(-5.37 ± 3.08) × β_CMB` (`1.60–2.94σ` below `3.67×`), and an honest foreground-limited diffuse physical-EBL bound of `(-12.5 ± 9.1) × β_CMB` (`95%` UL `< +5.7×`, limited by `4–16%` `KEL98` zodi residuals).

LoTSS DR3 exhibits an inverted-U declination density bias (`+12.6%` peak-to-trough; `-6.4%` at `+5°`, `-8.5%` at `+75°`) corrupting raw 3D fits at `7.4σ–33σ`, while morphological cuts (`S_Code == 'S'`, `flag == 0`) inject `22–28σ` polar dipoles; RACS-low2 is flat to `±1.8%`. Exact `5°` declination-ring marginalization aligns North and South onto **`RA = 168.3°` (`ΔRA = 0.3°` from CMB)**—including new `DR3 \ DR2` sky (`ΔRA = 7.2°`)—while joint amplitude fades from `3.03 ± 0.76×` (`15/15 mJy`) to `2.54 ± 0.78×` (`20/15`) and **`1.75 ± 1.01×`** (`0.75σ` 1D / `0.84σ` 2D at `50/30 mJy`). The 12-RA jackknife reveals `1.96×` error inflation from `10–30°` mosaic/LSS variance, reducing `15/15 mJy` tension to **`1.37σ` (1D) / `0.87σ` (2D)**. Raw `GaiaCrf4` and `DSC ≥ 0.95` optical QSO counts point `104°–143°` from the CMB due to Northern footprints and scan-law crowding.

| Probe (`|b|≥30°` unless noted) | $N$ | $\hat{\beta}_{\rm CMB} / \beta_{\rm CMB}$ | Direction / $\Delta\text{RA}$ | Tension vs. CMB |
|---|---:|---:|---|---:|
| **SPHEREx Clean-94 QSOs (`|b|>40°`, 3D)** | `567,494` | **`-0.99 ± 2.72`** | Chromatic (CMB axis) | `-0.73σ` (`1.71σ` < `3.67×`) |
| **SPHEREx Clean-94 QSO−Star (`|b|>30°`)** | `739,955` | `-2.10 ± 3.61` to `-5.37 ± 3.08` | Chromatic (CMB axis) | `-0.86σ` to `-2.07σ` |
| **SPHEREx Clean-94 Diffuse (physEBL)** | `175,504` | `-12.48 ± 9.08` | `5°` ecliptic rings | `95%` UL `< +5.7×` |
| **LoTSS DR3 Raw 3D (`≥15 mJy`) [BIASED]** | `333,585` | Corrupted (`D=0.076`) | Dec-axis flip | `7.38σ` (artifact) |
| **Joint DR3+RACS `5°` Dec-Ring (`15/15`)** | `565,011` | `3.03 ± 0.76` | `RA = 168.3°` (`ΔRA=0.3°`) | `2.68σ` 1D / `2.27σ` 2D |
| **Joint DR3+RACS `5°` Dec-Ring (`20/15`)** | `511,936` | `2.54 ± 0.78` | `RA = 166.6°` (`ΔRA=1.4°`) | `1.96σ` 1D / `1.49σ` 2D |
| **Joint DR3+RACS `5°` Dec-Ring (`50/30`)** | `258,463` | **`1.75 ± 1.01`** | `RA = 200.6°` (`ΔRA=32.7°`) | **`0.75σ` 1D / `0.84σ` 2D** |
| **Joint DR3+RACS (`15/15`, 12-RA JK)** | `565,011` | **`3.03 ± 1.48`** | `RA = 168.3°` (`ΔRA=0.3°`) | **`1.37σ` 1D / `0.87σ` 2D** |

## Discussion
Both the 6-channel `He I 1.083 µm` airglow mask and `5°` declination-ring marginalization were motivated by diagnostic inspection and are separated from raw pre-audit runs in the bundled tables. SPHEREx DR1 continuum sensitivity is limited by the smooth near-IR QSO slope (`|Δ_CG| ≤ 1.2`) and `4–16%` Level-2 `KEL98` zodi residuals, while radio precision is limited by `10–30°` mosaic/LSS covariance (`1.96×` above NB Fisher). Decisive next tests are SPHEREx DR2/DR3 with `zodi_scaling_v2` applied at Level 2 plus sharp redshifted `Hα`/`Paα` emission-line QSO breaks (`|Δ_CG| ~ 5–10`), and forward primary-beam/mosaic simulations of LoTSS DR3.
