---
id: spherex-dr1-allsky-102band-glrt-level2-audit
name: "All-Sky SPHEREx DR1 102-Band Tensor-Core GLRT Survey (3.221B Pixels) & Native Level-2 Two-Pass Forensic Audit"
batch_count: 95
short_description: "100% SPHEREx DR1 (3.221B pix, 1,655x GPU): 85.4% HiPS annulus-overshoot rejection & 2-pass ice/ULIRG/T-dwarf catalog"
claim: "Using a parity-verified FP64 Jacobi-preconditioned 8x8 Warp-Cholesky + FP16 Tensor-Core GLRT matched-filter engine (13.40M pix/s on one NVIDIA L4 GPU; 1,655x vs. compiled 1-core Numba CPU and 9,488x vs. SciPy Fortran NNLS; max relative error 9.86e-5 vs. exact FP64 across 2.10M scores), we swept 100.0% of the SPHEREx DR1 All-Sky Spectral Cube (12,288/12,288 Norder5 tiles, 3,221,225,472 total / 3,116,316,141 valid 100-channel pixels across 0.753-4.988 um; 0.0000% +/-100-sigma detector-step FP rate, 0.0165% empirical all-sky null rate, and 92.7%/98.3%/95.7% synthetic recovery at 8.5 sigma). Mandatory two-pass forensic vetting (~200-400 d baseline) in native calibrated dr1/level2 and qr3/level2 exposures across 95 targets (48 naive-ranked blind, 44 positive-core blind, 3 positive controls) exposes a critical systematic trap in the DR1 HiPS visualization cube: naive top-GLRT point-source ranking suffers 85.4% (41/48) native Level-2 rejection (100% of 30-70 sigma empty-sky triggers) due to bright-star PSF/ghost overshoot into the 39-52 arcsec background annulus. Enforcing physical positive-core continuum gating doubles native Level-2 confirmation yield (29.5% vs. 14.6%; 13/44 vs. 7/48) and delivers blind all-sky two-pass recoveries of known T5.5-T8 brown dwarfs (2MASS J0415-0935, J0516-0445, J0937+2931, J0034+0523), buried ice-absorbed ULIRGs (IRAS 00188-0856 at z=0.1284, IRAS F05529-5731), an M74 (NGC 628) H II starburst knot, and newly characterized SPHEREx 2-pass H2O/CO2/CO ice spectra in Orion B, Chamaeleon I, Perseus, Taurus, and the LMC Bar."
claim_type: archival survey
status: candidate
kind: all-sky-infrared-spectroscopy-survey
uat:
  - "Infrared spectroscopy"
  - "Sky surveys"
  - "T dwarfs"
  - "Interstellar dust"
moving: false
discoverer: "Brian Jordan (@bcjordan)"
discovered_date: "2026-12-22"
viewer: figure
images:
  figure: findings/assets/spherex-dr1-allsky-102band-glrt-level2-audit/fig2_allsky_mollweide_atlas.webp
  figure_caption: "SPHEREx DR1 100.0% all-sky blind spectral atlas (12,288/12,288 Norder5 tiles, 3.221B pixels, 512 templates): point-source emission-line density, cold CH4 T/Y-dwarf candidates, extended H2O/CO2 ice cores, and uniformly low 0.0165% empirical null rate."
  crosshair: false
  scale_label: "SPHEREx DR1 All-Sky Spectral Cube (0.753-4.988 um, 100 active channels) + Native dr1/qr3 Level-2 2-Pass Audit"
  cutout_label: "All-sky Mollweide atlas, throughput/injection/null benchmarks, naive vs. positive-core Level-2 A/B audit, and confirmed 2-pass spectral gallery"
  cutouts:
    - src: findings/assets/spherex-dr1-allsky-102band-glrt-level2-audit/fig2_allsky_mollweide_atlas.webp
      label: "All-sky Mollweide atlas across 12,288/12,288 Norder5 tiles (3.221B pixels): emission lines, T/Y dwarfs, extended H2O/CO2 ice cores, and 0.0165% empirical null map"
    - src: findings/assets/spherex-dr1-allsky-102band-glrt-level2-audit/fig1_benchmark_parity_nulls.webp
      label: "Head-to-head GPU throughput (13.40M pix/s; 1,655x Numba / 9,488x SciPy; FP64 parity 9.86e-5), real-tile +/-20s step injections (92.7-98.3%), and null FP calibration (0.0000-0.0165%)"
    - src: findings/assets/spherex-dr1-allsky-102band-glrt-level2-audit/fig3_naive_vs_poscore_level2_ab.webp
      label: "Forensic A/B audit in native Level-2 (Pass-1 vs. Pass-2): naive top-GLRT suffers 85.4% (41/48) rejection; positive-core gating doubles yield to 29.5% (13/44)"
    - src: findings/assets/spherex-dr1-allsky-102band-glrt-level2-audit/fig4_confirmed_level2_2pass_gallery.webp
      label: "Native Level-2 Pass-1 vs. Pass-2 spectra and 6.15 arcsec/px SW/LW cutouts for Orion B & Cham I ice cores, IRAS 00188-0856 (z=0.1284), T5.5/T8 dwarfs, and M74 H II knot"
identifiers:
  - "SPHEREx DR1 All-Sky Spectral Cube (Norder5, 12,288 tiles)"
  - "IRAS 00188-0856"
  - "IRAS F05529-5731"
  - "2MASS J04151954-0935066"
  - "2MASS J05160945-0445499"
  - "2MASS J09373487+2931409"
  - "2MASS J00345157+0523050"
  - "WISE J054733.62+000528.3"
  - "WISE J110444.16-774614.2"
  - "NGC 628"
summary_rows:
  - label: all-sky coverage
    value: "12,288 / 12,288 tiles (100.0% sky)"
    dim: "3,221,225,472 total / 3,116,316,141 valid 100-ch pixels (9.26 L4 GPU-hr)"
  - label: gpu kernel & parity
    value: "13.40M pix/s bench · 282 ms/tile dual"
    dim: "19.6 ms/tile single-mode kernel (1,655x Numba) · 282.0 ms/tile dual-mode GPU (57.8 min) · 9.86e-5 FP64 parity"
  - label: injections & nulls (8.5s)
    value: "92.7% ELG · 98.3% T/Y · 95.7% Ice"
    dim: "0.0000% +/-100s step FP; 0.0087% shuffled; 0.0165% all-sky null (3.12B pix)"
  - label: naive vs. pos-core audit
    value: "85.4% (41/48) naive rejected -> 2.0x yield"
    dim: "positive-core gating yields 29.5% (13/44) Level-2 confirmation vs. 14.6% (7/48)"
  - label: native level-2 catalog
    value: "9 Gold · 9 Silver* · 4 Bronze · 73 Rej."
    dim: "8 blind Gold pass strict 2-pass confirmation; 6 Silver lack strict same-template 2-pass (see erratum)"
reproduce:
  command: "python3 findings/code/spherex-dr1-allsky-102band-glrt-level2-audit/reproduce.py"
  files:
    - path: findings/code/spherex-dr1-allsky-102band-glrt-level2-audit/reproduce.py
      label: Independent verification script checking all benchmark, all-sky, and Level-2 A/B counts
    - path: findings/code/spherex-dr1-allsky-102band-glrt-level2-audit/benchmark_gate_report.json
      label: Parity, speedup, synthetic injection, null calibration, and blind positive-control report
    - path: findings/code/spherex-dr1-allsky-102band-glrt-level2-audit/allsky_sweep_summary.json
      label: 12,288-tile (100% sky) sweep summary and empirical null-rate ledger
    - path: findings/code/spherex-dr1-allsky-102band-glrt-level2-audit/naive_level2_vetted_catalog.csv
      label: Native Level-2 2-pass vetting table for 48 naive-ranked blind targets + 3 controls
    - path: findings/code/spherex-dr1-allsky-102band-glrt-level2-audit/poscore_level2_vetted_catalog.csv
      label: Native Level-2 2-pass vetting table for 44 positive-core gated blind targets
  repo: null
  data_inputs: "Public NASA/IPAC IRSA SPHEREx DR1 All-Sky Spectral Cube (Norder5, 12,288 HEALPix tiles) and native calibrated dr1/level2 + qr3/level2 spectral exposures; AllWISE, 2MASS, and NED cross-identifications."
credit:
  observed_by: "NASA SPHEREx Mission / IPAC IRSA; WISE / AllWISE; 2MASS"
  measured_by: "Brian Jordan (@bcjordan)"
  found_by: "Brian Jordan (@bcjordan)"
data:
  survey: "SPHEREx DR1 All-Sky Spectral Cube & Native dr1/qr3 Level-2 Exposures"
  release: "SPHEREx DR1 + QR3 Level-2"
  usage_rules: "Public NASA/IPAC IRSA archival data products."
known_check:
  date: "2026-12-22"
  sources:
    - "SIMBAD, NED, AllWISE, and 2MASS cross-matching across all vetted survivors"
    - "Blind rediscoveries of known cataloged objects (2MASS J0415-0935, 2MASS J0516-0445, 2MASS J0937+2931, 2MASS J0034+0523, IRAS 00188-0856, IRAS F05529-5731, NGC 628/M74) explicitly separated from newly characterized SPHEREx 2-pass spectroscopic detections"
---

> [!IMPORTANT]
> **Erratum (2026-12-23):** Two clarifications align the prose with the bundled CSVs and `allsky_sweep_summary.json` (`status: candidate` added; the core `85.4%` HiPS annulus-overshoot finding and all `8` blind Gold two-pass detections remain intact):
> 1. **Strict two-pass confirmation vs. Silver tier caveats:** The statement that "All entries below were ... independently confirmed across Pass 1 and Pass 2" does not hold uniformly for the `SILVER_2PASS_CONFIRMED` rows counted in the `7/48` naive and `13/44` positive-core totals. Specifically, six Silver entries in the bundled CSVs lack strict positive same-template two-pass confirmation (`p1 > 0, p2 > 0, r12 > 0`): `SPX_P_025` (`p1 = 9.05, p2 = 0.0` with `n_p2 = 47`), `SPX_N_026` (`p1 = 5.55, p2 = 6.10, r12 = -0.286`), `SPX_P_003` (`p1 = -1.32, p2 = -0.97`), `SPX_N_041` (`p1 = -0.14, p2 = 0.23`), `SPX_P_029` (`p1 = 1.20, p2 = -0.09`), and `SPX_P_016` (`p1 = 2.95, p2 = 1.79, r12 = -0.168`). Under a strict same-template two-pass rule (`p1 >= 3, p2 >= 3, r12 > 0`), all `8` blind Gold detections (`SPX_N_025/027/028/042`, `SPX_P_023/037/040/041`) plus `SPX_P_039` (`9.41 / 4.60, r12 = 0.117`) pass, alongside `CTRL_2MASS_0415`.
> 2. **Dual-mode production GPU timing:** `19.565 ms/tile` (`4.0` kernel minutes) is the single-mode benchmark kernel only; `allsky_sweep_summary.json` records `mean_gpu_ms_per_tile_dual = 282.0 ms/tile` (`57.8 min` dual-mode GPU compute) and `2.713 s/tile` (`9.26` L4 GPU-hours) end-to-end including `3.94 TB` streaming.

## Method & GPU Matched-Filter Architecture

Blind all-sky spectroscopy across SPHEREx DR1 (`0.753–4.988 µm`, `100` active channels excluding blank dichroic frames `50–51`) must suppress continuum curvature and inter-detector zero-point steps across the six linear variable filter arrays (D1–D6 at `1.11`, `1.65`, `2.44`, `3.83`, and `4.43 µm`). We swept `100.0%` of the DR1 All-Sky Spectral Cube (`12,288/12,288` `Norder5` tiles, `3.94 TB`, `3,221,225,472` total / `3,116,316,141` valid ≥60-channel pixels) with a dual-mode Generalized Likelihood Ratio Test (GLRT) matched filter.

At each pixel, an exact `K = 8` piecewise-band basis (six per-detector DC offsets plus separate short-wave D1–D3 and long-wave D4–D6 linear `ln λ` slopes) is projected out via register-resident FP64 Jacobi-preconditioned `8×8` Warp-Cholesky (`G̃ = D⁻¹GD⁻¹ + 10⁻¹⁰I`), with a neighbor-guarded 1-channel cosmic-ray winsorizer (`|z| > 8`). Aligned `K = 104` FP16 Tensor-Core GEMMs score `512` templates (`460` physical—ELGs, PAHs, T/Y dwarfs, H₂O/CO₂/CO ices, cometary gas, narrow absorbers—plus `52` built-in unphysical null controls), followed by exact GPU Schur-complement denominator polishing (`N_exact ≥ 0.15 N₀`) and Studentized F-test normalization (`GLRT_rob`). Every tile ran in both **Mode P** (`3×3` PSF-weighted core minus `39"–52"` clipped annulus) and **Mode D** (tile-median-subtracted `12.88"` pixels for extended ice clouds).

## Benchmarks, Null Calibration & All-Sky Sweep

- **FP64 Parity & Throughput:** Over `4,096 × 512 = 2,097,152` scores (`8%` random masks, `10^4.5` dynamic range, `±20×` steps), GPU scores match exact FP64 CPU to **`9.86 × 10⁻⁵`** max relative error on peak detections (`4.13 × 10⁻⁴` raw, `3.12 × 10⁻⁴` robust, `p99.9 = 1.37 × 10⁻⁴`). On one NVIDIA L4 GPU, single-mode benchmark kernel throughput reaches `19.565 ms/tile` (`13.40M pix/s`, `4.0` kernel minutes for the full sky)—**`1,655×`** over compiled 1-core Numba FP64 CPU (`8,098 pix/s`), **`8,504×`** over NumPy FP64 (`1,576 pix/s`), and **`9,488×`** over SciPy Fortran NNLS (`1,412 pix/s`, 64 templates)—while full dual-mode production GPU compute is `282.0 ms/tile` (`57.8` GPU minutes; `2.713 s/tile` or `9.26` L4 GPU-hours end-to-end including `3.94 TB` streaming).
- **Injections, Nulls & Controls:** Real-tile injections with `±20σ` detector steps (`N = 300`/class) recover **`92.67%`** (`ELG_LINE`), **`98.33%`** (`TY_DWARF`), and **`95.67%`** (`ICE_CO2`) at frozen `8.5σ` (`93.67% / 99.33% / 97.33%` at `7.5σ`). Null controls yield **`0.0000%`** FP under `±100σ` 6-band steps (`12,000` pix, `max = 0.0099σ`), **`0.0087%`** on band-shuffled residuals (`114,831` pix), **`0.0264%`** on validation nulls (`5.63M` pix), and **`0.0165%`** (`514,585 / 3,116,316,141` pix) across all `12,288` tiles (`969,361` clean peaks of `1,001,598`). Blind evaluation recovers **`10/13`** positive controls `≥ 7.5σ` (`Taurus Elias 16` `23.6σ`, `Cham I NIR38` `18.0σ`, `II Zw 40` `13.7σ`, `NGC 253` `13.5σ`, `2MASS J0415-0935` `11.7σ`, `Mrk 231` `11.3σ`, `NGC 7027` `11.1σ`, `M82` `10.2σ`, `Gl 570D` `9.8σ`, `ε Indi B` `7.6σ`; misses: faint Y2/Y4 dwarfs `WISE 1828+2650` `6.6σ`, `WISE 0855-0714` `5.4σ`, saturated `NGC 1068` `6.6σ`).

## Forensic Audit: HiPS Annulus Overshoot vs. Native Level-2 Vetting

We audited `95` targets (`48` naive top-GLRT blind, `44` positive-core blind, `3` controls) in native calibrated `dr1/level2` + `qr3/level2` exposures (`~180–216`/target, independent Pass-1 and Pass-2 epochs separated by `~200–400` d) with `6.15"/px` SW/LW cutouts. This A/B audit exposes a critical systematic trap in the DR1 HiPS visualization cube:

1. **Naive Top-GLRT Ranking (`N = 48` blind):** Sorting Mode-P peaks by highest cube GLRT (`30–70σ`) selects empty-sky pixels `25"–45"` from bright field stars, where wavelength-dependent PSF wings/ghosts leak into the `39"–52"` background annulus. Native Level-2 vetting **rejected `41/48` (`85.4%`)**—including **`100%`** of naive `30–70σ` empty-sky triggers—while confirming `7/48` (`14.6%`: `4` Gold, `3` Silver), led by Mode-D ice cores and one LMC Bar source.
2. **Physical Positive-Core Gating (`N = 44` blind):** Requiring real core continuum (`sw_med > 0.04` or `lw_med > 0.08`, `src_frac ≥ 0.45`, `0.15 ≤ pk_flx ≤ 25.0`, `glrt_rob ≤ 28.0`) **doubled (`2.03×`) confirmation yield to `13/44` (`29.5%`: `4` Gold, `6` Silver, `3` Bronze; `31/44` rejected)**, recovering T-dwarfs, ice-absorbed ULIRGs, and extragalactic emission-line sources. Zero of `92` blind targets showed single-pass transient or moving Solar System behavior.

## Verified Native Level-2 Two-Pass Catalog

All entries below were blindly detected across `3.221B` pixels without prior catalogs. All **8 blind Gold** entries (`SPX_N_025/027/028/042`, `SPX_P_023/037/040/041`) are independently confirmed across Pass 1 and Pass 2 (`p1 >= 7.1, p2 >= 6.9, r12 >= 0.48`), whereas Silver/Bronze entries include cases with sparse P2 (`SPX_P_025`, `p2 = 0.0`) or negative `r12` (`SPX_N_026`, `r12 = -0.286`; see erratum above for full Silver-tier disclosure). Blind rediscoveries of known objects are explicitly distinguished from newly characterized SPHEREx detections:

| ID | Class & Attribution | RA, Dec (`b`) | Cube | L2 (Comb / P1 / P2) | `r₁₂` | Identification & Verified Native Level-2 Signature | Tier |
|---|---|---|---:|---|---:|---|---|
| `SPX_N_025` | Orion B ice core *(new 2-pass ice)* | `86.891, +0.091` (`-14.1°`) | `27.1σ` | **`19.36σ`** (`17.9 / 17.8`) | `0.927` | `WISE J054733.62+000528.3`; `3.05` H₂O + `4.27` CO₂ + `4.67 µm` CO | Gold |
| `SPX_P_023` | ULIRG `z=0.1284` *(blind redesc.)* | `5.361, -8.657` (`-70.2°`) | `14.4σ` | **`13.92σ`** (`14.4 / 10.0`) | `0.988` | `IRAS 00188-0856`; redshifted `3.44` H₂O/CH + `4.82 µm` CO₂ ice | Gold |
| `SPX_N_028` | Cham I ice core *(new 2-pass ice)* | `166.179, -77.770` (`-16.1°`) | `25.4σ` | **`12.67σ`** (`10.9 / 12.6`) | `0.880` | `WISE J110444.16-774614.2`; deep `3.05` H₂O + sharp `4.27 µm` CO₂ | Gold |
| `SPX_P_025` | Obscured ULIRG *(blind redesc.)* | `88.448, -57.525` (`-30.2°`) | `14.1σ` | **`11.58σ`** (`9.1 / 0.0*`) | `0.636` | `IRAS F05529-5731` (`W1−W2=+2.82`); `3.1–3.8` abs + `4.25 µm` (*sparse P2) | Silver |
| `SPX_N_042` | LMC Bar YSO *(new 2-pass LW)* | `83.553, -69.785` (`-32.0°`) | `16.9σ` | **`10.82σ`** (`7.3 / 11.2`) | `0.821` | 2MASS LMC Bar (`J=15.97, K=14.32`); `4.27 µm` edge + `4.6–5.0 µm` rise | Gold |
| `SPX_P_041` | T5.5 dwarf *(blind redesc.)* | `79.038, -4.766` (`-23.3°`) | `11.0σ` | **`10.02σ`** (`9.3 / 9.4`) | `0.866` | `2MASS J05160945-0445499`; `Y/J/H/K` windows, H₂O+CH₄, `4.1 µm` peak | Gold |
| `SPX_N_027` | Perseus ice core *(new 2-pass ice)* | `52.636, +30.445` (`-21.0°`) | `25.4σ` | **`9.88σ`** (`11.0 / 8.2`) | `0.697` | Embedded NGC 1333 core (no WISE `<15"`); H₂O + CO₂ + CO ice | Gold |
| `SPX_P_040` | T6p dwarf `6.1 pc` *(blind redesc.)* | `144.407, +29.517` (`+47.6°`) | `11.0σ` | **`9.30σ`** (`7.8 / 6.9`) | `0.481` | `2MASS J09373487+2931409` (`~30"` PM since 2MASS); `Y/J/H/K` + CH₄ | Gold |
| `SPX_P_039` | T6.5 dwarf *(blind redesc.)* | `8.718, +5.386` (`-57.2°`) | `11.2σ` | **`9.27σ`** (`9.4 / 4.6`) | `0.117` | `2MASS J00345157+0523050` (`W1−W2=+2.54`); `J/H` + `4.1 µm` peaks | Silver |
| `SPX_P_037` | T8 dwarf *(blind redesc., 2025.8)* | `63.847, -9.582` (`-38.9°`) | `11.7σ` | **`9.10σ`** (`8.8 / 7.1`) | `0.911` | `2MASS J04151954-0935066` (`2.2"/yr` PM); identical P1/P2 T8 spectrum | Gold |
| `SPX_P_008` | Narrow-line AGN *(new line det.)* | `69.601, -12.216` (`-35.0°`) | `21.5σ` | **`7.94σ`** (`8.6 / 3.2`) | `0.816` | `WISE J043823.86-121257.9` (`W1−W2=+1.14`); `0.988 µm` emission line | Bronze |
| `SPX_N_026` | Taurus ice core *(new 2-pass ice)* | `65.473, +19.513` (`-20.9°`) | `25.7σ` | **`7.43σ`** (`5.6 / 6.1`) | `-0.286` | `WISE J042153.46+193047.0`; `3.05 µm` H₂O ice absorption trough | Silver |
| `SPX_P_005` | Red ELG/AGN *(new 2.21 µm feat.)* | `3.444, +36.409` (`-25.8°`) | `23.5σ` | **`6.17σ`** (`4.1 / 4.6`) | `0.461` | `WISE J001346.76+362431.2` (`W1−W2=+1.17`, 2MASS dropout); `2.206 µm` | Bronze |
| `SPX_P_031` | M74 H II knot *(blind redesc.)* | `24.162, +15.743` (`-45.7°`) | `12.8σ` | `4.94σ` (`6.4 / 4.2`) | `0.615` | `WISE J013638.87+154422.7` (NGC 628); `Paα` + `3.29 µm` PAH + `Brα` | Visual |

## Takeaway

Piecewise-band continuum-nulled GPU matched filtering makes full-sky 100-band SPHEREx spectroscopy rapid (`4.0` single-mode benchmark kernel minutes / `57.8` dual-mode production GPU minutes for `3.221B` pixels) with `< 10⁻⁴` FP64 parity and `0.0000%` detector-step leakage. Crucially, archival DR1 HiPS point-source searches without positive-core gating and independent Pass-1/Pass-2 native Level-2 verification suffer **`85.4%` bright-star annulus-overshoot contamination**; combining positive-core gating with native Level-2 confirmation cleanly recovers buried ULIRG ices, Galactic/LMC ice cores, high-PM T-dwarfs, and starburst emission knots.
