---
id: ligo-o4ab-directed-continuous-gw-survey
name: "LIGO O4a+O4b Directed Continuous Gravitational-Wave Survey of Cas A, Vela Jr, G347.3-0.5, and the Galactic Center"
short_description: "LIGO O4a+O4b directed CW sweep (27.7B templates, 4 targets): 0 detections, 7.6x-11.3x below young-SNR spindown limits"
subtitle: "3,868.5 det-hr O4a+O4b (546.2 d) · 27.70B StackSlide evals · 3/3 loud HW pulsars recovered · 0 survivors"
claim: "An independent GPU semi-coherent StackSlide continuous gravitational-wave search across 7,737 1800-s SFTs (1,791.0 hr H1 + 2,077.5 hr L1 = 3,868.5 detector-hours over 546.2 days of public GWOSC LIGO O4a+O4b strain) evaluates 27.70 billion templates across 20-600 Hz and 2,211 (fdot, fddot) spin pairs toward Cassiopeia A, Vela Jr, G347.3-0.5, and the Galactic Center with paired 90-degree orthogonal ecliptic sky controls. The pipeline blindly recovers 3/3 loud O4 hardware CW pulsars above its sensitivity curve (Pulsar 5 Z = 18.98, Pulsar 10 Z = 16.87, Pulsar 6 Z = 15.81) with zero orthogonal sky-control passes across all nine tested hardware pulsars, eliminates all 226 raw coincident H1+L1 clusters through a four-stage follow-up funnel (0 astrophysical survivors), and sets calibrated empirical 95% strain and ellipticity upper limits beating indirect age-based spindown bounds by 7.6x to 11.3x on all three young supernova remnants (best h_0^95% = 1.48e-25 at 390 Hz on Vela Jr, 1.50e-25 on Cas A, 1.59e-25 on G347.3-0.5; best epsilon^95% = 3.57e-7 on Vela Jr at 590 Hz), while explicitly excluding non-converged 20-60 Hz and 20/25 Galactic Center bands."
claim_type: archival survey
status: candidate
kind: continuous-gravitational-wave-survey
uat:
  - "Gravitational wave sources"
  - "Neutron stars"
  - "Supernova remnants"
  - "Galactic center"
moving: false
discoverer: "Brian Jordan (@bcjordan)"
discovered_date: "2026-12-22"
viewer: figure
images:
  figure: findings/assets/ligo-o4ab-directed-continuous-gw-survey/figure.webp
  figure_caption: "LIGO O4a+O4b empirical 95% strain h_0^95%(f) and ellipticity epsilon^95%(f) upper limits on converged bands (eff >= 90%) vs spindown bounds."
  crosshair: false
  scale_label: "LIGO O4a+O4b directed continuous-wave 95% CL strain and ellipticity limits"
coords: null
identifiers:
  - "GWOSC LIGO O4a+O4b H1+L1 Continuous-Wave Directed Survey"
summary_rows:
  - label: exposure
    value: "7,737 SFTs (3,868.5 det-hr)"
    dim: "1,791.0 hr H1 + 2,077.5 hr L1 across 546.2 d (GPS 1368550028-1415740044)"
  - label: search volume
    value: "27.70B template evaluations"
    dim: "4 targets x 20-600 Hz x 2,211 (fdot, fddot) pairs x 3 skies (on, orth1, orth2)"
  - label: HW injections
    value: "3 / 3 loud pulsars recovered"
    dim: "Pulsar 5 (Z=18.98), Pulsar 10 (16.87), Pulsar 6 (15.81); 0 orth passes (9 tested)"
  - label: outlier triage
    value: "226 raw -> 6 -> 0 survivors"
    dim: "Orthogonal sky, multi-target, O4a/O4b split-half, and local PSD vetoes"
  - label: best 95% UL
    value: "h_95 = 1.48e-25 (0.088x-0.131x h_sd)"
    dim: "Vela Jr eps_95 = 3.57e-7 @ 590 Hz; non-conv. 20-60 Hz & 20/25 GC excluded"
reproduce:
  command: "python3 findings/code/ligo-o4ab-directed-continuous-gw-survey/reproduce.py"
  files:
    - path: findings/code/ligo-o4ab-directed-continuous-gw-survey/reproduce.py
      label: "Pure-stdlib verification of O4a+O4b exposure, HW recoveries, triage funnel, and converged upper limits"
    - path: findings/code/ligo-o4ab-directed-continuous-gw-survey/summary.json
      label: "Dataset metadata, line-veto statistics, spin bank bounds, and non-convergence disclosure"
    - path: findings/code/ligo-o4ab-directed-continuous-gw-survey/hw_injections_o4ab.csv
      label: "Blind O4a+O4b and O4a-only recovery table for all 9 LIGO O4 hardware CW pulsars"
    - path: findings/code/ligo-o4ab-directed-continuous-gw-survey/target_triage_summary.csv
      label: "4-target search volume, 4-stage outlier veto funnel, and best converged h_95 / eps_95 bounds"
    - path: findings/code/ligo-o4ab-directed-continuous-gw-survey/upper_limits_bands.csv
      label: "Complete 116-row (4 targets x 29 bands) empirical upper-limit ledger with convergence flags"
  repo: null
  data_inputs: "Public GWOSC LIGO O4a+O4b H1+L1 4096-s HDF5 strain (2,520 paired coincident files, GPS 1368550028-1415740044), LIGO O4a DCC line list (T2400204-v2), and public O4 continuous-wave hardware injection parameters."
credit:
  observed_by: "LIGO Scientific Collaboration, Virgo Collaboration, and KAGRA Collaboration (GWOSC O4a+O4b Open Data)"
  measured_by: "Brian Jordan (@bcjordan)"
data:
  release: "GWOSC LIGO O4a+O4b Public Strain Data Release (H1 and L1)"
  usage_rules: "Public GWOSC CC-BY-4.0 open gravitational-wave strain data; derived upper limits and diagnostics freely shareable."
known_check:
  date: "2026-12-22"
  sources:
    - "GWOSC O4 Hardware Continuous-Wave Injection Parameters (Pulsars 0, 2, 3, 5, 6, 8, 10, 11, 12)"
    - "LIGO DCC T2400204-v2 O4a Instrumental Line List"
    - "Prior LVK directed young-SNR spindown benchmarks (Cas A, Vela Jr, G347.3-0.5, Galactic Center)"
  result: "Zero astrophysical CW signals detected; all 226 raw H1+L1 clusters matched mains sidebands, seismic shoulders, O4b H1 violin skirts, or Pulsar 5 Doppler leakage."
reported_to: "not yet"
---

## Plain-language summary

Rapidly spinning, slightly asymmetric neutron stars hidden inside young supernova remnants should emit faint, continuous gravitational waves. Searching 3,868.5 detector-hours of public LIGO O4a and O4b data across 27.70 billion frequency-and-spindown templates toward Cassiopeia A, Vela Jr, G347.3-0.5, and the Galactic Center, we recover all three loud LIGO hardware test signals cleanly, find zero astrophysical candidates, and push strain limits 7.6 to 11.3 times below the indirect energy-conservation spindown limit on all three supernova remnants.

## Introduction

Young central compact objects in supernova remnants—Cassiopeia A (`3.4 kpc, 340 yr`), Vela Jr (`0.75 kpc, 5.1 kyr` conservative), and G347.3-0.5 (`1.0 kpc, 1.6 kyr`)—and unseen young neutron stars near the Galactic Center (`8.2 kpc`) are prime targets for directed continuous gravitational-wave (CW) searches. Combining public GWOSC LIGO Hanford (`H1`) and Livingston (`L1`) strain across the full 546.2-day O4a+O4b baseline (`GPS 1368550028` to `1415740044`) strengthens Doppler sky discrimination and narrow-line rejection relative to single-epoch runs.

## Methods

From `2,520` coincident 4096-s `H1+L1` HDF5 pairs, we gated `39,671` time-domain impulse glitches (`> 30 sigma` MAD), rejected `2,170` DQ-failed and `173` non-stationary segments, and built `7,737` Tukey-windowed `1800-s` SFTs (`3,582` H1 + `4,155` L1; `3,324` O4a + `4,413` O4b) spanning `19.5–600.5 Hz`. Static masks (O4a DCC `T2400204-v2`, `60j +/- 0.06 Hz` mains, `490–515 Hz` violin band) were augmented with a per-detector, per-epoch (`O4a`, `O4b`, combined) empirical `> 5 sigma` median-PSD and `hot20` line veto, flagging `2,729` O4b H1 and `1,981` O4b L1 narrow lines while keeping `94.95%` (H1) and `95.17%` (L1) live bandwidth. A custom CUDA StackSlide engine (verified against CPU parity to `< 10^-5` peak difference) swept `20–600 Hz` over `2,211` `(fdot, fddot)` pairs (`fdot in [-4.68e-9, 0] Hz/s`, `fddot in [0, 1.97e-17] Hz/s^2`) at each target plus two `90`-degree orthogonal ecliptic sky controls (`orth1`, `orth2`), totaling `27.70B` template evaluations.

## Results

In blind end-to-end validation on real O4a+O4b strain, the pipeline recovered **3/3 loud O4 hardware CW pulsars** above its empirical sensitivity curve—`Pulsar 5` (`52.8083 Hz`, `Z = 18.98`), `Pulsar 10` (`26.3197 Hz`, `Z = 16.87`), and `Pulsar 6` (`144.4097 Hz`, `Z = 15.81`)—all within `|delta-f| <= 0.45` bin and consistent across `H1`, `L1`, `O4a`, and `O4b`, with **`0` orthogonal sky-control passes across all nine tested hardware pulsars** (and `5/5` synthetic O4a time-domain injections recovered). Across the four astrophysical pointings, all `226` raw coincident `H1+L1` clusters (`Z >= 7`) were eliminated by the four-stage veto funnel (`226 -> 6` beating `orth1/2` `-> 0` unique-sky `-> 0` split-half & local-PSD clean); every cluster traced to `60 +/- 0.5 Hz` mains sidebands, `20–30 Hz` seismic shoulders, `478–536 Hz` O4b H1 violin skirts, or `Pulsar 5` sky-projection leakage (`Vela Jr`, `52.8206 Hz`).

![Full O4a+O4b blind hardware CW injection recovery versus orthogonal sky controls](findings/assets/ligo-o4ab-directed-continuous-gw-survey/hw_injections.webp)

Calibrated empirical 95% population upper limits (`600` holdout trials per 20-Hz band on real masked SFTs, isotropic `cos iota` and `psi`, Tukey and grid-mismatch losses) yield:

| Target | `d` / Age | Spindown `h_0^{sd}` | Raw -> Final Clusters | Best `h_0^{95%}` (@ `f`) | `h_0^{95%} / h_0^{sd}` | Best `epsilon^{95%}` (@ `f`) | Converged `60–600 Hz` |
| :--- | :--- | ---: | ---: | ---: | ---: | ---: | ---: |
| **Cas A** (`G111.7-2.1`) | `3.4 kpc / 340 yr` | `1.14e-24` | `78 -> 0` | **`1.50e-25`** (390 Hz) | **`0.131x`** | **`1.61e-6`** (590 Hz) | `25 / 25` |
| **Vela Jr** (`G266.2-1.2`) | `0.75 kpc / 5.1 kyr` | `1.34e-24` | `72 -> 0` | **`1.48e-25`** (390 Hz) | **`0.111x`** | **`3.57e-7`** (590 Hz) | `24 / 25` |
| **G347.3-0.5** (`RX J1713`) | `1.0 kpc / 1.6 kyr` | `1.79e-24` | `41 -> 0` | **`1.59e-25`** (370 Hz) | **`0.088x`** | **`5.04e-7`** (590 Hz) | `21 / 25` |
| **Galactic Center** (`Sgr A*`) | `8.2 kpc / 1.0 kyr` | `2.77e-25` | `35 -> 0` | **`2.10e-25`** (130 Hz) | **`0.759x`** | **`6.01e-6`** (530 Hz) | `5 / 25` |

## Discussion

Three limitations are reported transparently: (1) **Non-converged calibration bands (`20–60 Hz` on all targets and `20/25` unmasked `60–600 Hz` Galactic Center bands, plus 1 Vela Jr and 4 G347.3 bands):** our `|residual| <= 5.0` H1/L1 consistency cut models circularly polarized antenna ratios and clips normalized SFT power at `P <= 64`, causing linear-polarization (`|cos iota| ~ 0`) and saturated injections—especially at `Dec = -29 deg` (`GC`) and noisy `20–60 Hz` lines—to self-veto below `90%` efficiency and drive monotonic bisection to its ceiling; all non-converged bands are flagged `converged=False` in `upper_limits_bands.csv` and omitted from quoted bounds. (2) Our `2,211`-point spin bank covers `fdot >= -4.68e-9 Hz/s`, spanning the CCO anti-magnetar regime (`B ~ 10^10–10^11 G`) but not extreme `n = 5` brakers at `f > 200 Hz`. (3) Incoherent `1800-s` power StackSlide is `~2–3x` less sensitive than multi-day coherent `2F`-statistic searches; replacing the circular residual with a polarization-marginalized `F`-statistic and non-monotonic grid estimator will recover full `20–60 Hz` and Galactic Center coverage in future O4c runs.
