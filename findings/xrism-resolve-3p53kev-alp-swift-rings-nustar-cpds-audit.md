---
id: xrism-resolve-3p53kev-alp-swift-rings-nustar-cpds-audit
name: "Multi-Mission X-Ray Archive Survey: XRISM/Resolve 3.5311 keV & ALP Bounds, Swift-XRT Dust-Echo Rings, and NuSTAR CPDS Slow-Pulsar Audit"
short_description: "34.9 Ms XRISM 3.5311 keV & ALP nulls, 180-sightline Swift-XRT dust-ring bound, and 805-ObsID NuSTAR CPDS audit"
claim: "A calibrated archival survey across three X-ray observatories—34.86 Ms of public XRISM/Resolve spectra (343 ObsIDs), 180 multi-visit Swift-XRT sightlines, and 1,000 NuSTAR FPMA+FPMB cross-power spectra (805 ObsIDs)—yields calibrated nulls and forensic systematic bounds: (1) XRISM/Resolve (<1.3 eV calibration accuracy on 55Fe and 1.293 Ms Perseus) shows no 3.5311 keV dark-matter line in any reference frame (16.00 Ms serendipitous halo +0.02σ detector / +0.07σ MW GSR; 11.06 Ms ultra-clean +0.09σ, sin²(2θ) < 7.46×10^-7; 8.60 Ms cluster+MW two-peak Z_joint = -0.10σ; targeted known-line check recovers K XVIII Heα w at +3.68σ vs. 4.75σ 95th-percentile 500-trial blind null; 90–100% injection recovery) and sets 5 eV axion-like particle ripple bounds down to g_aγγ < 2×10^-12 GeV^-1 on Perseus (m_a = 8–15×10^-12 eV, 100% ripple injection recovery across 8 clusters); (2) Swift-XRT yields 1/12 strict-gate positive-control passes (V404 Cyg at 26.47σ; GRB 221009A at 29.28σ fails shift1=33.63σ and GRB 061019 at 6.88σ fails heldout_Z=2.45σ and shift1/2=8.68/8.39σ), 0/30 high-|b| false positives, 42.9% (108/252) unconditional injection recovery, and 0/138 new low-|b| rings (95% CL f_ring < 5.06%); and (3) NuSTAR CPDS recovers 12/19 slow-pulsar controls and 31 known pulsars/magnetars/IPs (0.136% shuffled-time FP) with 0 novel pulsars, forensically refuting a 7.4σ 441.69 s off-axis candidate in Circinus across 7 epochs (2013–2025) as NuSTAR's decaying 13th orbital harmonic (P_orb(t)/13: 448.0 to 441.6 s, -5.6 s/yr)."
claim_type: archival survey
status: candidate
kind: x-ray-archival-survey-null
uat:
  - "Dark matter"
  - "Galaxy clusters"
  - "Gamma-ray bursts"
  - "Pulsars"
moving: false
discoverer: "Brian Jordan (@bcjordan)"
discovered_date: "2026-12-22"
viewer: figure
images:
  figure: findings/assets/xrism-resolve-3p53kev-alp-swift-rings-nustar-cpds-audit/fig1_xrism_controls_and_3531_3frame.webp
  figure_caption: "XRISM/Resolve positive controls (55Fe Mn Kα and Perseus Fe XXV), 3-frame 3.46–3.60 keV spectra, signed Poisson significance Z(E), and synthetic 3.5311 keV injection recovery."
  crosshair: false
  scale_label: "34.86 Ms XRISM/Resolve (343 ObsIDs), 180 Swift-XRT sightlines, 805 NuSTAR ObsIDs"
  cutout_label: "XRISM 3.5311 keV & ALP bounds, Swift-XRT dust-ring tomography, NuSTAR CPDS audit"
  cutouts:
    - src: findings/assets/xrism-resolve-3p53kev-alp-swift-rings-nustar-cpds-audit/fig1_xrism_controls_and_3531_3frame.webp
      label: "XRISM/Resolve (343 ObsIDs, 34.86 Ms): 55Fe/Perseus controls, 3-frame 3.5311 keV null, and injection recovery"
    - src: findings/assets/xrism-resolve-3p53kev-alp-swift-rings-nustar-cpds-audit/fig2_xrism_alp_ripples.webp
      label: "XRISM/Resolve 5 eV ALP ripple search across 8 galaxy clusters (Perseus 1/E PSD & 95% CL g_aγγ limits)"
    - src: findings/assets/xrism-resolve-3p53kev-alp-swift-rings-nustar-cpds-audit/fig3_swift_dust_rings.webp
      label: "Swift-XRT (180 sightlines): GRB 221009A & V404 Cyg tomography, Z(D) spectra, and population gate (0/138)"
    - src: findings/assets/xrism-resolve-3p53kev-alp-swift-rings-nustar-cpds-audit/fig4_nustar_cpds_pulsars.webp
      label: "NuSTAR CPDS (805 ObsIDs, 1,000 sources): pulse profiles, shuffled-null distribution, and 7-epoch k=13 orbit decay"
coords: null
identifiers: []
summary_rows:
  - label: XRISM 3.5311 keV
    value: "343 ObsIDs · 34.86 Ms · 3-frame null"
    dim: "16.00 Ms halo +0.02σ det / +0.07σ GSR; 11.06 Ms sin²(2θ) < 7.46×10^-7; two-peak -0.10σ"
  - label: XRISM 5 eV ALPs
    value: "8 clusters · g_aγγ < 2×10^-12 GeV^-1"
    dim: "Perseus m_a = 8–15×10^-12 eV (95% CL); 100% ripple injection recovery; k>=30 p = 0.13"
  - label: Swift-XRT rings
    value: "180 sightlines · 0/138 new · f < 5.06%"
    dim: "1/12 strict pos-control pass (V404 Cyg; see erratum on GRB 221009A & 061019); 0/30 null FP; 42.9% inj"
  - label: NuSTAR CPDS
    value: "805 ObsIDs · 1,000 spectra · 0 novel"
    dim: "12/19 controls + 31 known pulsars (0.136% shuffled FP); 52 orbital-band vetoes"
  - label: forensic audit
    value: "Circinus 441.69 s (7.4σ) = P_orb(t)/13"
    dim: "7-epoch drift 448.0 -> 441.6 s (2013–2025, -5.6 s/yr) alongside k=12 (485 -> 478 s)"
reproduce:
  command: "python3 findings/code/xrism-resolve-3p53kev-alp-swift-rings-nustar-cpds-audit/reproduce.py"
  files:
    - path: findings/code/xrism-resolve-3p53kev-alp-swift-rings-nustar-cpds-audit/reproduce.py
      label: Pure-stdlib verification script auditing all three catalogs, controls, limits, and 7-epoch orbit-decay fit
    - path: findings/code/xrism-resolve-3p53kev-alp-swift-rings-nustar-cpds-audit/survey_summary.json
      label: Complete calibrated metrics for XRISM 3.5311 keV & ALP bounds, Swift-XRT controls/injections, and NuSTAR audit
    - path: findings/code/xrism-resolve-3p53kev-alp-swift-rings-nustar-cpds-audit/xrism_obs_summary.csv
      label: Public 498-ObsID XRISM/Resolve inventory (343 valid science pointings, 34.86 Ms, GSR velocities, D-factors)
    - path: findings/code/xrism-resolve-3p53kev-alp-swift-rings-nustar-cpds-audit/swift_dust_rings_catalog.csv
      label: 182-target Swift-XRT expanding dust-ring catalog (180 valid; controls, high-|b| nulls, low-|b| GRBs)
    - path: findings/code/xrism-resolve-3p53kev-alp-swift-rings-nustar-cpds-audit/nustar_cpds_catalog.csv
      label: 1,000-source (805-ObsID) NuSTAR FPMA+FPMB CPDS catalog with shuffled-time null statistics
  repo: null
  data_inputs: "Public NASA HEASARC archives: XRISM Resolve event lists (s3://nasa-heasarc/xrism/) and xrismmastr; Swift-XRT PC event lists and exposure maps (s3://nasa-heasarc/swift/); NuSTAR FPMA/FPMB SCIENCE event lists (s3://nasa-heasarc/nustar/)."
credit:
  observed_by: "JAXA/NASA XRISM Mission (Resolve); NASA Neil Gehrels Swift Observatory (XRT); NASA NuSTAR Mission (FPMA/FPMB) via HEASARC"
  measured_by: "Brian Jordan (@bcjordan)"
  found_by: "Brian Jordan (@bcjordan)"
data:
  survey: "Public HEASARC XRISM/Resolve, Swift-XRT, and NuSTAR archival datasets"
  release: "Public non-embargoed HEASARC archives queried 2026-12-22"
  usage_rules: "All XRISM, Swift-XRT, and NuSTAR event products are public HEASARC archive releases; only compact derived tables and figures are included."
known_check:
  date: "2026-12-22"
  sources:
    - "arXiv:2610.01877 (3.5311 keV XRISM halo feature) and arXiv:2503.04726 (two-peak MW+cluster Doppler-split test)"
    - "Published Swift-XRT dust-echo rings (GRB 221009A, V404 Cyg 2015, GRB 061019, GRB 160623A)"
    - "HEASARC xrismmastr, SIMBAD, ATNF/X-ray pulsar catalogs, and 7-epoch NuSTAR archive (2013–2025) for Circinus_r1"
  result: "Positive controls verified across all three observatories; zero confirmed 3.5311 keV dark-matter line, zero ALP spectral oscillations, zero new Swift-XRT dust rings, and zero novel NuSTAR slow pulsars after refuting the 441.69 s Circinus candidate as the decaying k=13 orbital harmonic."
reported_to: "not yet"
---

> [!IMPORTANT]
> **Erratum (2026-12-23):** Two control and look-elsewhere omissions in the prose are corrected against the committed `survey_summary.json` and `swift_dust_rings_catalog.csv` (`status: candidate` added; the core 3.5311 keV null, ALP limits, and NuSTAR `P_orb(t)/13` decay proof remain intact):
> 1. **Swift-XRT positive-control pass rate (`1/12` strict pass):** `survey_summary.json` records `n_pos_pass = 1` of `12` positive controls (`V404 Cyg`, target `31403`, only). While `GRB 221009A` (`best_Z = 29.28σ`) and `GRB 061019` (`best_Z = 6.88σ`) show strong raw radial-tomography peaks, both fail the frozen strict gates: `GRB 221009A` fails the shifted-time null margin (`shift1_best_Z = 33.63σ > 29.28σ`), and `GRB 061019` fails both `heldout_Z = 2.45σ < 2.5σ` and the shifted-time nulls (`shift1 = 8.68σ`, `shift2 = 8.39σ > 6.88σ`).
> 2. **XRISM `K XVIII` look-elsewhere context:** In `survey_summary.json["xrism_resolve"]["null_controls"]`, the 500-trial shuffled-window null reaches `>= 4σ` in `16.8%` of trials with a **95th-percentile maximum `Z = 4.748σ`** (`99th pct = 5.306σ`). Accordingly, `K XVIII Heα w` (`+3.68σ` at `3514.0 eV`) is reframed as a **targeted check at a known atomic line energy** (`3.515 keV`), not a blind scan detection.

## Plain-language summary

Public X-ray archives from XRISM, Swift, and NuSTAR enable calibrated searches for decaying dark matter, axion-like particles, Galactic dust-scattering light echoes, and slow X-ray pulsars. Across 34.86 Ms of XRISM/Resolve spectra, 180 Swift-XRT sightlines, and 1,000 NuSTAR cross-power spectra, pipelines find no 3.5311 keV dark-matter line, no axion spectral ripples, no new expanding dust rings (with `1/12` positive controls passing all strict Swift gates; see erratum), and no uncataloged slow pulsars—while exposing a 7.4σ 441.69 s NuSTAR candidate in Circinus as twelve years of satellite orbital decay.

## Introduction

Uniform, injection-calibrated archival X-ray audits directly address three high-energy astrophysics questions: testing the reported 3.5311 keV halo feature (`arXiv:2610.01877`) and searching for 5 eV axion-like particle (ALP) oscillations with XRISM/Resolve; bounding the occurrence of expanding Galactic dust-echo rings behind low-latitude Swift-XRT gamma-ray bursts (GRBs); and conducting a deadtime-free NuSTAR FPMA×FPMB cross-power density spectrum (CPDS) slow-pulsar census (`5–10,000 s`).

## Methods

All public HEASARC event lists were processed under frozen selection gates with positive controls, empirical nulls, and synthetic injections. **XRISM/Resolve:** `343/498` valid science ObsIDs (`34.857 Ms`, `ITYPE == 0` `Hp` grade, `PIXEL != 12`, excluding `px5000` `55Fe` filter-wheel frames from science stacks while retaining calibration frames) were transformed photon-by-photon before `0.5 eV` binning into Detector, Milky Way Galactic Standard of Rest (GSR; barycentric + Solar motion), and Cluster rest frames. Poisson Cash-statistic profile likelihoods tested narrow (`5.0 eV`) and DM-broadened (`7.5 eV`) lines plus a MW+Cluster Doppler-split two-peak model (`arXiv:2503.04726`), while line-masked `5 eV` continua (`2.2–9.6 keV`) across 8 cluster cores were probed via `1/E` Fourier spectra and 3-state turbulent-$B$ ALP transfer-matrix matched filters. **Swift-XRT:** `180/182` multi-visit PC sightlines (`0.5–4.0 keV`, `GRADE <= 12`, field-source masking, exposure-map weighting, Poisson EM PSF-wing background) were tested for expanding rings $\theta^2(t) = (71427.02/D_{\rm kpc})\,\Delta t_{\rm days}$ passing `Z >= 5.5σ`, expanding-over-static `ΔC >= 12`, azimuthal uniformity (`nonmax >= 0.45`), anti-ring/shifted margins (`> 1.5σ`), and withheld-visit confirmation (`Z_heldout >= 2.5σ`). **NuSTAR:** `1,000` clean `3–30 keV` simultaneous FPMA+FPMB CPDS (`737` primary, `263` off-axis serendipitous across `805` ObsIDs; `dt = 1.0 s`, within-GTI mean subtraction) were gated at `X_Lap >= 9.0`, `FAP < 10^-4`, `|Δφ| <= 0.12`, split-half `Z1 >= 12`, and background veto against 19 known pulsars and 737 time-shuffled nulls.

## Results

**XRISM/Resolve.** Calibration fits to `988,312` `55Fe` counts (`Mn Kα1/Kα2/Kβ`, `|ΔE| <= 0.39 eV`) and `1.293 Ms` Perseus rest-frame spectra (`S XVI`, `Ar XVII`, `Ca XIX`, `Fe XXV z/w`, `Fe XXVI`, `|ΔE| < 1.3 eV`; `Fe XXV w` `-0.05 eV`) pass `< 1.3 eV` accuracy. No `3.5311 keV` excess appears in any frame, while synthetic injections into the real `16.00 Ms` GSR stack recover `98%/100%` (`5.0 eV`) and `90%/100%` (`7.5 eV`) at `5σ/8σ` (`-0.1 eV` bias) and `0` real features reach `|Z| >= 3σ` across `3.45–3.60 keV` (`max +1.84σ`, `min -2.31σ`):

| XRISM/Resolve Subsample & Frame | ObsIDs | Exp (Ms) | $Z_{3531}$ Narrow / DM (σ) | Excess Counts | 95% CL $\sin^2(2\theta)$ |
|---|---:|---:|---:|---:|---:|
| Serendipitous Halo Det / MW GSR (`rate < 0.05`) | 110 | 16.004 | +0.15,+0.02 / +0.21,+0.07 | `+1.6` / `+5.9 ± 81.7` | `1.04e-6` / `1.07e-6` |
| Ultra-Clean Halo MW GSR (`rate < 0.015`) | 77 | 11.055 | -0.02 / +0.09 | `+3.6 ± 39.4` | `7.46e-7` |
| High-$D$ Inner (`ψ<75°`) / Low-$D$ Outer (`ψ>95°`) | 68 / 22 | 9.08 / 3.39 | +0.73 / -0.07 (DM) | `+52.3` / `-2.6` | `1.46e-6` / `5.99e-6` |
| Cluster Rest / Two-Peak MW+Cluster | 67 | 8.601 | -0.65 (cl) / -0.10 (joint) | $Z_{\rm MW}=+0.55$, $Z_{\rm cl}=-0.69$ | — |

At the known plasma-line energy of `K XVIII Heα w` (`3.515 keV`), the two-peak scan shows a targeted excess of `+3.68σ` (`3514.0 eV`); note that in `500` shuffled-window null trials, `16.8%` reach `>= 4σ` with a 95th-percentile blind-scan maximum of `4.75σ` (`99th pct = 5.31σ`), so `K XVIII` is a targeted known-line check rather than a blind scan detection. Across 8 galaxy clusters, `1/E` FFT recovers `100%` of injected `2/5/10%` Perseus ripples while real fine-ripple power (`k >= 30`) peaks at `8.17` (`p_global = 0.13`); turbulent-$B$ matched filters (`ΔC = 0.23–5.05`) bound `g_aγγ < 2×10^-12 GeV^-1` (95% CL) on Perseus for `m_a in [8, 15]×10^-12 eV`.

**Swift-XRT.** Under the frozen strict gates, **`1/12`** positive controls passes all cuts: `V404 Cyg` (`26.47σ`, `D_eff = 4.034 kpc` vs `4.03 kpc` predicted, `Z_heldout = +13.52σ`, `10.9"`). Two additional published rings produce strong raw tomography peaks but fail strict gates: `GRB 221009A` (`29.28σ`, `Z_heldout = +8.81σ`, `11.3"`, fails shifted null `shift1_best_Z = 33.63σ > 29.28σ`) and `GRB 061019` (`6.88σ`, `1.057 kpc` vs `0.94 kpc`, fails `Z_heldout = +2.45σ < 2.5σ` and shifted nulls `shift1/2 = 8.68/8.39σ`). High-`|b|` nulls give `0/30` FPs; `252` 100-photon injections recover `108/252` (`42.9%`) unconditionally; and `0/138` low-`|b|` GRBs pass, bounding detectable ring incidence to `f_ring < 5.06%` (95% CL).

**NuSTAR CPDS.** Controls recover `12/19` slow pulsars (`10` fundamental/2nd + `2` exact 5th harmonics: `1A 0535+262`, `GX 301-2`) at `1/737` (`0.136%`) shuffled-time FP. Of `84` strict-gate science survivors, `52` lie in the `P >= 4,800 s` orbital/red-noise band, `31` at `P < 4,800 s` are known pulsars/magnetars/IPs (including serendipitous `SXP 82.4`, `SXP 59.0`, `SMC X-3`, two-epoch `2SXPS J075542.5-293353`, and `AE Aqr`), and the sole unidentified `7.4σ` candidate (`31160001002 r1`, `Circinus_r1`, `441.69 s`) drifts smoothly across 7 epochs (`2013–2025`):

| NuSTAR ObsID | Epoch | `k=13` Peak (`Z1_ab`) | `k=12` Peak (`Z1_ab`) | `13 × P_13` (s) | `12 × P_12` (s) |
|---|---|---:|---:|---:|---:|
| `60002039002` / `30002038004` / `30002038006` | 2013-01/02 | 448.01 / 447.79 / 447.19 s | 484.44 / 484.78 / 485.70 s | 5,824 / 5,821 / 5,814 | 5,813 / 5,817 / 5,828 |
| `90201034002` / `80601502001` | 2016-08 / 2020-11 | 445.86 (84.2) / 445.86 (65.1) s | 483.93 (75.1) / 482.91 (223.9) s | 5,796.2 / 5,796.2 | 5,807.2 / 5,794.9 |
| `60901013002` / `31160001002` | 2024-02 / 2025-07 | 442.96 (27.8) / 441.61 (107.9) s | 481.67 (29.4) / 478.24 (101.6) s | 5,758.5 / 5,741.0 | 5,780.0 / 5,738.9 |

Both peaks track NuSTAR's `-5.6 s/yr` atmospheric orbital decay (`5,821 -> 5,741 s`, alongside `k = 15`), proving `Circinus_r1` is `P_orb(t)/13` and leaving `0` novel pulsars.

## Discussion

Caveats: XRISM/Resolve's closed gate valve attenuates `< 2 keV` and `sin²(2θ)` bounds assume `A_eff = 170 cm²` (`155/498` public ObsIDs lacked open science Resolve events); Swift-XRT completeness (`42.9%`) is cadence-limited (`2/182` targets failed minimum post-flare visits); and NuSTAR CPDS loses sensitivity above `P ~ 4,800 s` (`49` ObsIDs exceeded size limits, `18` lacked bright sources). Because post-2023 orbital decay shifts NuSTAR's `k >= 13` harmonics past static `k <= 12` masks into the `440 s` pulsar band, future NuSTAR archival timing searches should enforce epoch-dependent `P_orb(t)/k` harmonic masks (`k <= 16`).
