---
id: ligo-o4abc-tensor-core-continuous-gw-survey
name: "LIGO O4a+O4b+O4c Tensor-Core Continuous Gravitational-Wave Survey of Scorpius X-1, 55 Young SNRs, and 50 Black Hole Targets"
short_description: "Full LIGO O4a–O4c Tensor-Core CW sweep (1.131T templates, 106 targets): 52/55 SNRs beat spindown, Sco X-1 & BH null"
subtitle: "8,306–8,928 det-hr O4a–O4c (914 d) · 1.131T Tensor-Core evals · 152.6x GPU speedup · 3/3 HW pulsars · 0 discoveries"
claim: "A native CUDA Tensor-Core Fourier-Dual StackSlide engine (FD-TC-StackSlide, verified to max |Delta Z_net| = 0.00124 sigma against FP64 CPU and achieving 152.6x target / 230.7x template-rate GPU speedup; 460.6M tmpl/s on 1 GPU, 652.3M tmpl/s across 4 GPUs) evaluates 1.131 trillion (1.131e12) continuous gravitational-wave templates across 20–600 Hz over 914.0 days of public GWOSC LIGO O4a+O4b+O4c strain (8,305.5 det-hr in 16,611 x 1800 s SFTs; 8,928.2 det-hr in 107,138 x 300 s SFTs) covering Scorpius X-1, 55 young Galactic supernova remnants/CCOs/PWNe, and 50 black-hole boson-cloud, Gaia BH1/2/3, ULX, magnetar, and GWTC remnant targets. Blind controls recover 3/3 loud O4 hardware CW pulsars (Z = 28.77–32.31 with monotonic O4a -> O4b -> O4c growth), 3/3 synthetic Sco X-1 3D binary time-domain injections (Z = 25.98–46.11), and 0 false positives on injected lines and off-target skies, while matched-trial orthogonal null skies (p = 1.0) establish an astrophysical null across all 106 targets and yield calibrated 95% strain upper limits: Sco X-1 (3D binary-demodulated) reaches h_0^95% = 1.302e-25 at 410 Hz for radio-jet inclination i = 44 +/- 6 deg (within 1.67x of magnetospheric R_A = 35 km and 2.28x of NS-surface R_NS = 10 km torque balance at 150 Hz; ~15% conservative due to a 300 s median-PSD pedestal), 52/55 isolated young SNRs beat age-based indirect spindown limits (down to 0.050x on Vela, 0.067x on G347.3-0.5, 0.087x on Vela Jr, 0.102x on Cas A, and 0.440x on the Galactic Center), and the 50-target black-hole/remnant group reaches isolated-source h_0^95% = 1.155–1.386e-25 over mu_b in [4.14e-14, 1.24e-12] eV—strictly valid for the 15 isolated magnetar and GWTC merger-remnant targets (71/106 targets unaffected overall), whereas the 35 binary targets (Gaia BH1–3, 17 X-ray black-hole binaries, and 15 accreting ULXs) were searched with the isolated-source 1800 s kernel without binary orbital demodulation and therefore carry a quantitative orbital-Doppler smearing caveat."
claim_type: archival survey
status: candidate
kind: continuous-gravitational-wave-survey
uat:
  - "Gravitational wave sources"
  - "Neutron stars"
  - "Supernova remnants"
  - "Low-mass x-ray binary stars"
  - "Stellar mass black holes"
  - "LIGO"
moving: false
discoverer: "Brian Jordan (@bcjordan)"
discovered_date: "2026-12-22"
viewer: figure
images:
  figure: findings/assets/ligo-o4abc-tensor-core-continuous-gw-survey/figure.webp
  figure_caption: "Full O4a+O4b+O4c Tensor-Core CW survey: (a) Sco X-1 3D binary h_0^95% vs. torque balance; (b) 52/55 SNRs beating spindown; (c) 3/3 blind O4 HW pulsars; (d) 152.6x–230.7x GPU speedup."
  crosshair: false
  scale_label: "LIGO O4a+O4b+O4c 1.131-trillion-template Tensor-Core directed continuous-wave survey"
  cutout_label: "Sco X-1 torque balance, 55-SNR upper limits, 50-BH boson-cloud & ASD diagnostics, and parity/control/null-sky audit"
  cutouts:
    - src: findings/assets/ligo-o4abc-tensor-core-continuous-gw-survey/scox1_torque_balance.webp
      label: "Sco X-1 3D binary search (4,354 h H1 + 4,574 h L1 = 8,928 det-hr, 300 s SFTs): h_0^95% vs. torque balance and per-2 Hz on/orth Z"
    - src: findings/assets/ligo-o4abc-tensor-core-continuous-gw-survey/snr55_upper_limits.webp
      label: "55 young Galactic SNRs/CCOs/PWNe: flagship h_0^95%(f) curves and top 25 spindown ratios (52/55 beat h_0^sd)"
    - src: findings/assets/ligo-o4abc-tensor-core-continuous-gw-survey/o4abc_106targets_diagnostics.webp
      label: "50 BH boson-cloud limits vs. mu_b, empirical O4a+O4b+O4c ASD, 9-pulsar HW recovery, and 970B-template SNR Z distribution"
    - src: findings/assets/ligo-o4abc-tensor-core-continuous-gw-survey/tensor_core_benchmarks_controls.webp
      label: "FP64 CPU parity (0.00124 sigma), 3/3 synthetic Sco X-1 3D binary recoveries, and matched-trial null-sky audit (p = 1.0)"
coords: null
identifiers:
  - "GWOSC LIGO O4a+O4b+O4c H1+L1 Continuous-Wave Directed Survey (106 Targets)"
  - "Scorpius X-1 (PEGS-IV Binary Ephemeris)"
  - "Cassiopeia A / Vela / Vela Jr / G347.3-0.5 / Galactic Center / Gaia BH1-3"
summary_rows:
  - label: exposure
    value: "8,305.5 / 8,928.2 det-hr"
    dim: "16,611 x 1800 s (3,953 h H1 + 4,353 h L1) & 107,138 x 300 s SFTs over 914.0 d (O4a+O4b+O4c)"
  - label: search volume
    value: "1.131T template evals"
    dim: "106 targets x 20–600 Hz x 3 skies: 531.5M Sco X-1 + 970.2B SNRs + 160.4B BHs (39.8 min wall)"
  - label: engine parity & speed
    value: "152.6x / 230.7x GPU speedup"
    dim: "FP16->FP32 Tensor Cores: max |Delta Z_net| = 0.00124 sigma vs FP64 CPU; 461M/s (1 GPU), 652M/s (4 GPU)"
  - label: blind controls
    value: "3/3 HW + 3/3 synth Sco X-1"
    dim: "HW P6/P5/P10 Z = 32.3/29.7/28.8 (monotonic O4a->O4b->O4c); synth Sco X-1 Z = 26.0–46.1; 0 line FPs"
  - label: Sco X-1 95% UL
    value: "1.302e-25 (jet) / 2.416e-25 (iso)"
    dim: "i = 44 +/- 6 deg @ 410 Hz; 1.67x TB_35km & 2.28x TB_10km @ 150 Hz (~15% conservative pedestal)"
  - label: 55 SNRs & 50 BHs
    value: "52/55 SNRs beat h_0^sd; p = 1.0 null"
    dim: "71/106 unaffected (Sco X-1 + 55 SNRs + 9 magnetars + 6 GWTC); 35 binaries isolated-kernel caveat"
reproduce:
  command: "python3 findings/code/ligo-o4abc-tensor-core-continuous-gw-survey/reproduce.py"
  files:
    - path: findings/code/ligo-o4abc-tensor-core-continuous-gw-survey/reproduce.py
      label: "Pure-stdlib verification of exposures, parity/speedup, HW & binary controls, null-sky audit, and 106-target limits"
    - path: findings/code/ligo-o4abc-tensor-core-continuous-gw-survey/upper_limits_106_catalog.csv
      label: "Complete 106-target calibrated 95% strain, ellipticity, spindown-ratio, boson-mass, and orbit-caveat catalog"
    - path: findings/code/ligo-o4abc-tensor-core-continuous-gw-survey/binary_orbit_doppler_audit.csv
      label: "Quantitative orbital-Doppler smearing audit for all 35 binary / accreting-binary targets searched without orbital demodulation"
    - path: findings/code/ligo-o4abc-tensor-core-continuous-gw-survey/scox1_upper_limits_bands.csv
      label: "All 29 20-Hz Sco X-1 bands (28 unmasked): isotropic & radio-jet h_0^95%, holdout efficiency, and torque-balance ratios"
    - path: findings/code/ligo-o4abc-tensor-core-continuous-gw-survey/hw_pulsars_and_controls.json
      label: "FP64 CPU parity, GPU benchmark table, 3/3 synthetic Sco X-1 binary recoveries, and full O4a+O4b+O4c 9-pulsar HW table"
    - path: findings/code/ligo-o4abc-tensor-core-continuous-gw-survey/survey_summary.json
      label: "Dual-cube metadata, per-epoch line vetoes, 5-stage vetting funnel, matched-trial null-sky audit, and 11 marginal outliers"
  repo: null
  data_inputs: "Public GWOSC LIGO O4a+O4b+O4c H1+L1 4096-s HDF5 strain (5,484 paired coincident files, GPS 1368548378–1447513466, 914.0 d; 97.9% ingested cleanly), LIGO O4a DCC line list (T2400204-v2), public O4 CW hardware injection parameters, and Sco X-1 PEGS-IV binary ephemeris (Killestein et al. 2023)."
credit:
  observed_by: "LIGO Scientific Collaboration, Virgo Collaboration, and KAGRA Collaboration (public GWOSC O4a, O4b, and O4c strain releases)"
  measured_by: "Brian Jordan (@bcjordan)"
  found_by: "Brian Jordan (@bcjordan)"
data:
  survey: "LIGO O4a+O4b+O4c (H1+L1)"
  release: "GWOSC Public O4a, O4b, and O4c 4096-s Strain Data (GPS 1368548378–1447513466)"
  usage_rules: "Public GWOSC open data (CC-BY-4.0); only compact derived upper-limit tables, control statistics, and verification scripts are committed."
known_check:
  date: "2026-12-22"
  sources:
    - "GWOSC public LIGO O4a/O4b/O4c strain catalog & O4 continuous-wave hardware injection list"
    - "LIGO-Virgo-KAGRA published O3/O4a directed SNR, Sco X-1, and boson-cloud CW upper-limit literature (arXiv)"
    - "Killestein et al. (2023, MNRAS 520, 5317) PEGS-IV Scorpius X-1 optical ephemeris"
  result: "No astrophysical continuous gravitational-wave detection claimed; calibrated 95% upper limits across full O4a+O4b+O4c extend prior O4a+O4b directed StackSlide bounds by ~22% in strain across 71 unaffected targets (binary-demodulated Scorpius X-1, 55 isolated young SNRs/CCOs/PWNe/Galactic Center, 9 isolated magnetars, and 6 isolated GWTC merger remnants), while 35 binary/accreting-binary targets in the 50-target black-hole/remnant group carry an explicit isolated-source orbital-Doppler smearing caveat."
reported_to: "not yet"
---

## Plain-language summary
Rapidly spinning neutron stars with tiny crustal deformations and ultralight boson clouds around spinning black holes should radiate persistent continuous gravitational waves. Using a custom Tensor-Core GPU engine (`FD-TC-StackSlide`) running over 150x faster than standard GPU StackSlide, we swept 1.131 trillion templates across 2.5 years of public LIGO O4a+O4b+O4c data toward Scorpius X-1, 55 young supernova remnants, and 50 black hole systems—recovering all loud LIGO test signals while finding no astrophysical emission and beating theoretical spindown ceilings for 52 of 55 remnants.

## Introduction
Directed continuous gravitational-wave (CW) searches target known positions with unknown spin parameters across young central compact objects, the accreting neutron star Scorpius X-1, and stellar-mass black holes, but memory-bound random-gather StackSlide kernels stall near ~2M templates/s per GPU. Covering all 106 targets across the full 914-day public LIGO O4a+O4b+O4c baseline demands both dual-timescale Short Fourier Transforms (SFTs) and a compute-bound stacking reformulation.

## Methods
We reformulated semi-coherent StackSlide as a band-limited Fourier-Dual Lag-Domain Tensor-Core GEMM (`FD-TC-StackSlide`, FP16 inputs / FP32 accumulation, exact Bartlett variance weighting, FP64 DC separation, sky-shared rFFTs, 2x half-bin IFFTs). Against FP64 CPU reference across 172,800 half-bins (5% masked lines), production `fp16_fp32` achieves max |Delta Z_net| = 0.00124σ (rms 0.00026σ; 40x tighter than the 0.05σ gate), delivering 152.6x target GPU speedup and 230.7x template-rate speedup (460.6M tmpl/s on 1 RTX 4090; 652.3M tmpl/s across 4 GPUs).

From 5,484 coincident H1+L1 public GWOSC O4a+O4b+O4c pairs (GPS 1368548378–1447513466, 914.0 d; 78,562 impulse glitches gated), we built two reusable 19.5–600.5 Hz SFT cubes—16,611 × 1800 s SFTs (8,305.5 det-hr) for isolated targets and 107,138 × 300 s SFTs (8,928.2 det-hr) for binary `Sco X-1`—with per-epoch >5σ median-PSD line vetoes, the 490–515 Hz violin notch, and paired ±90° ecliptic orthogonal null skies (`orth1`, `orth2`).

## Results
All blind controls passed: **3/3** loud real O4 hardware CW pulsars (`Pulsar 6` Z = 32.31, `Pulsar 5` Z = 29.66, `Pulsar 10` Z = 28.77, monotonic O4a → O4b → O4c FP64 growth), **3/3** synthetic `Sco X-1` 3D binary injections (Z = 25.98–46.11), and **0** false positives on an injected 118.5 Hz stationary line. Across **1.131 trillion** templates (39.8 min wall time), we obtain an **astrophysical null**: all 1,488 `Sco X-1` clusters failed orthogonal-sky and stationary-line vetoes, while across the 105 isolated targets (376.8B evals/sky), 11 marginal Stage-4 outliers (Z_FP64 = 7.12–8.26) were strictly outnumbered by matched-trial null skies (`ON`: 25/14/5 sky-unique bands at Z ≥ 7.0/7.5/8.0, max 8.94, vs. `ORTH-1`: 26/23/13, max 14.77 and `ORTH-2`: 22/17/13, max 13.83; empirical p = 1.0).

| Target Group | Templates | Exposure (`T_sft`) | Best `h_0^95%` (@ `f`) | Physical Bound / Verdict |
|---|---:|---:|---:|---|
| **`Sco X-1` (PEGS-IV Binary)** | `531.5M` | `8,928.2 h` (`300 s`) | `1.302e-25` jet / `2.416e-25` iso (`410/370 Hz`) | `1.67x` R_A=35 km & `2.28x` R_NS=10 km TB @ `150 Hz` (`0` surv.) |
| **`55` Young SNRs/CCOs/PWNe** | `970.17B` | `8,305.5 h` (`1800 s`) | `1.126–1.384e-25` (`290–430 Hz`) | **`52/55` beat `h_0^sd`** (`Vela` `0.050x`, `G347.3` `0.067x`, `Vela Jr` `0.087x`, `Cas A` `0.102x`, `GC` `0.440x`) |
| **`50` BH Boson-Cloud / Remnants** | `160.36B` | `8,305.5 h` (`1800 s`) | `1.155–1.386e-25` (`250–470 Hz`) | `15` isolated (`9` magnetars + `6` GWTC) valid; `35` binaries isolated-kernel only (see Erratum) |
| **Matched-Trial Null Audit** | `376.8B`/sky | `8,305.5 h` (`1800 s`) | `ON` 5 (≤ 8.94) vs. `ORTH` 13/13 (≤ 14.77) | **Astrophysical null** (`p_emp = 1.0`; `0` discoveries) |

## Discussion
Five caveats apply: (1) 64-bin (0.21 Hz) median PSD blocks on the 107,138-row `300 s` cube introduce a uniform Z ≈ 9.8–10.8 pedestal across all three skies, making our `Sco X-1` `h_0^95%` bounds conservative by ~15% (eliminable via per-row mean subtraction); (2) 231/10,968 (2.1%) raw HDF5 files failed transient archive retries (`97.9%` ingested), and 4/106 targets converged in 27/28 unmasked bands; (3) the 2D SNR spin bank (`fdot` in `[-3.59e-9, 0] Hz/s`, `fddot` in `[0, 7.12e-18] Hz/s^2`) excludes extreme `|fdot| > 1e-8 Hz/s` corners of ultra-young remnants (`G1.9+0.3`, `SN 1987A`); (4) semi-coherent power stacking trades ~2x strain sensitivity relative to coherent CrossCorr/F-statistic searches, making coherent O4+O5 CrossCorr follow-up of `Sco X-1` the decisive next test to cross the R_NS = 10 km torque-balance line; and (5) binary orbital Doppler smearing affects the 35 binary targets in the 50-target black-hole/remnant group, detailed below.

### Erratum (2026-12-23): Binary-Orbit Doppler Smearing Caveat
Only `Scorpius X-1` used 3D binary-orbit demodulation (`300 s` SFTs); all 50 black-hole/remnant targets used the isolated-source `1800 s` kernel (`512` linear `+/-fdot` templates in `[-3.59e-9, +3.60e-9] Hz/s`, `fddot = 0`).

- **Unaffected (`71/106`):** `Sco X-1` (`1`), all `55` isolated SNRs/CCOs/PWNe/Galactic Center, `9` isolated magnetars, and `6` isolated GWTC remnants. All headline `Sco X-1`, SNR spindown, hardware-pulsar, and null-sky results stand unchanged.
- **Isolated-kernel caveat (`35/106`):** `3` Gaia BH binaries (`Gaia BH1–3`), `17` X-ray BH binaries (`13` measured + `4` unmeasured orbits), and `15` accreting ULXs (including `5` pulsating NS ULXs). Orbital motion shifts frequency by $\Delta f_{\rm orb}(f) = f \, K_1 / c = f \, [2\pi a_1 \sin i / (P_{\rm orb}\sqrt{1-e^2})]$ vs. $\Delta f_{\rm SFT} = 1/1800\text{ Hz}$ (full 35-target audit in `binary_orbit_doppler_audit.csv` and `upper_limits_106_catalog.csv`):

| Binary | $P_{\rm orb}$ (d) | $K_1$ (km/s) | Peak-to-Peak Bins (`100`/`f_best`) | `h_0^95%` Degradation |
|---|---:|---:|---:|---|
| `Gaia BH1` | `185.6` | `6.5` | `7.8` / `30.4` (`390 Hz`) | `1.75x–2.77x` (`4.9` orb) |
| `Gaia BH2` | `1276.7` | `3.0` | `3.6` / `13.4` (O4 `3.4`/`12.7`) | `1.07x–1.16x` (nonlin. `1.2–3.6` bins) |
| `Gaia BH3` | `4253.1` | `1.3` | `1.6` / `6.2` (O4 `0.25`/`0.98`) | `<=1.10x` (mild; O4 apastron) |
| `Cyg X-1` / `Cyg X-3` | `5.60`/`0.20` | `144`/`345` | `173–414` / `639–1531` | `4.82x–9.25x` (intra-SFT `7.8–502` bins) |
| `GRS 1915` / `V404` / `A0620` | `33.9`/`6.5`/`0.32` | `6.0`/`12.6`/`26.4` | `7.2–31.7` / `23.7–91.8` | `2.15x–4.09x` (severe) |
| `M33 X-7` / `M51 ULX-7` | `3.45`/`2.00` | `489`/`305` | `588`/`367` (`1704`/`1283`) | `5.81x–8.58x` (intra-SFT `32–42` bins) |

Quoted `h_0^95%` bounds for these 35 binaries hold only under the isolated-source hypothesis and are not valid binary-demodulated upper limits.
