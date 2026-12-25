---
id: ligo-o1-o4c-inspiral-tidal-heating-siqm-eco-bounds
name: "LIGO–Virgo O1–O4c Hierarchical Inspiral Horizon Tidal Heating, Spin-Induced Quadrupole (Boson-Star Exclusion) & ECO Tidal-Resonance Bounds"
short_description: "87 O1–O4c BBHs exclude boson stars at 4.8σ, tighten 4PN tidal heating 31.5%, and audit IMRPhenomXPHM systematics"
subtitle: "87 Clean GWTC-1–6.0 BBHs · SEOBNRv5 vs IMRPhenomXPHM · δκ_s = −2.40 [−6.23, +1.39] (>4.8σ vs Boson Stars) · H_0 = −5.90 [−17.33, +5.29] · |A_res| < 0.65 rad"
claim: "Across 87 converged public LIGO–Virgo O1–O4c binary black hole mergers (GWTC-1 through GWTC-6.0, including GW241011, GW241110, GW250114, and GW250207; 61 spinning science events + 26 zero-spin null controls), full 5D Bayesian inspiral marginalization across two independent NR-calibrated waveform families (SEOBNRv5HM/PHM vs. IMRPhenomXPHM, calibrated on 62 real-noise O4 synthetic injections) finds full consistency with classical Kerr black holes in General Relativity across all three horizon-structure probes. Symmetric spin-induced quadrupole deviations measure delta_kappa_s = -2.40 [-6.23, +1.39] (90% CI; 95% CI [-6.95, +2.12]; 2D population scatter sigma < 3.77 at 90% CL, p_GR,2D = 0.647; 0.02 sigma EOB-vs-XPHM agreement), ruling out generic boson-star populations (delta_kappa_s >= 9-150) at > 4.8 sigma (4.85 sigma under SEOBNRv5, 4.80 sigma under IMRPhenomXPHM; P(delta_kappa_s >= 9) = 6.8e-7). Pure 4PN spin-independent tidal heating measures H_0 = -5.90 [-17.33, +5.29] (90% CI; unfiltered N = 90: -4.75 [-15.61, +5.92]), tightening the published O1-O3 Chia et al. (2025) bound ([-13, +20]) by 31.5%-34.8% (|Delta E_H / Delta E_inf| <= 2.0e-3). Effective 2.5PN+3.5PN+4PN horizon absorption under SEOBNRv5HM/PHM yields H_eff = -4.94 [-13.27, +3.01] (p_GR,2D = 0.570; spinning N = 61: -3.00 [-12.26, +6.12]), whereas phenomenological IMRPhenomXPHM and IMRPhenomXAS exhibit an apparent ~2.5 sigma negative shift (-15.94 and -20.32) that our zero-spin null controls (-23.05) and real-noise Kerr injections (SEOBNRv5 stack +0.92 vs. IMRPhenomXPHM -12.62) decisively identify as waveform-baseline and prior-volume systematics rather than new physics, alongside a LALSuite unit-test audit showing IMRPhenomXAS/XPHM silently ignore dQuadMon1/dQuadMon2. Finally, a 22-node common-mode scan for localized ECO tidal-resonance phase kinks returns a global null (max |z| = 2.75 at x_r = 0.0110, Sidak p_glob = 0.125; refuted in the O4c holdout at z = +0.09), setting calibrated 95% CL bounds down to |A_res| < 0.650 rad at x_r = 0.00445."
claim_type: null-result
status: candidate
kind: gravitational-wave-search-and-audit
uat:
  - "Gravitational wave astronomy"
  - "Kerr black holes"
  - "Black hole physics"
  - "General relativity"
  - "LIGO"
moving: false
discoverer: "Brian Jordan (@bcjordan)"
discovered_date: "2026-12-23"
viewer: figure
images:
  figure: findings/assets/ligo-o1-o4c-inspiral-tidal-heating-siqm-eco-bounds/fig2_tidal_heating_hierarchical_o1_o4c.webp
  figure_caption: "Hierarchical O1–O4c constraints on horizon tidal heating (H_eff and 4PN H_0) across 87 clean BBHs. (a) Dual-approximant and 0.85 f_ISCO cutoff posteriors separating unbiased SEOBNRv5HM/PHM from the phenomenological XPHM/XAS negative shift. (b) Epoch progression (O1–O3 through O4c) and zero-spin null control split. (c) 4PN spin-independent H_0 tightening Chia et al. (2025) O1–O3 bounds by 31.5%. (d) 2D (mu_H, sigma_H) population hyper-posterior consistent with Kerr black holes (p_GR,2D = 0.570)."
  crosshair: false
  scale_label: "O1–O4c hierarchical inspiral tests across 87 clean BBHs (SEOBNRv5HM/PHM vs IMRPhenomXPHM)"
  cutout_label: "Real-noise O4 injection calibration, spin-induced quadrupole boson-star exclusion, and 22-node ECO tidal-resonance null"
  cutouts:
    - src: findings/assets/ligo-o1-o4c-inspiral-tidal-heating-siqm-eco-bounds/fig1_injection_calibration_and_systematics.webp
      label: "62-trial real O4 noise injection calibration (Kerr, cross-approx EOB-to-XPHM, reflective ECO, SIQM -20/0/+20, ECO resonance) and dual-approximant/cutoff shift distributions across 87 clean BBHs"
    - src: findings/assets/ligo-o1-o4c-inspiral-tidal-heating-siqm-eco-bounds/fig3_siqm_delta_kappa_o1_o4c.webp
      label: "Top spinning O1–O4c BBHs (including GW241011) and hierarchical delta_kappa_s bounds excluding generic boson stars (delta_kappa_s >= 9–150) at > 4.8 sigma, plus 2D SEOBNRv5 hyper-posterior (mu = -2.29, sigma < 3.77)"
    - src: findings/assets/ligo-o1-o4c-inspiral-tidal-heating-siqm-eco-bounds/fig4_eco_tidal_resonance_spectrum.webp
      label: "22-node O1–O4c common-mode ECO tidal-resonance phase-kink spectrum (max |z| = 2.75, Sidak p_glob = 0.125; O4c holdout null) and calibrated 95% CL upper bounds down to |A_res| < 0.650 rad"
coords: null
identifiers:
  - "GW241011_233834"
  - "GW241110_124123"
  - "GW240925_005809"
  - "GW250328_054027"
  - "GW190412"
  - "GW190814"
  - "GW151226"
summary_rows:
  - label: O1–O4c clean BBHs
    value: "87 BBHs (61 spinning · 26 controls)"
    dim: "492 GWTC-1–6.0 screened -> 110 manifest -> 90 SNR_insp >= 7.5 -> 87 converged; 62/62 real-O4 injections"
  - label: SIQM δκ_s (SEOBNRv5)
    value: "−2.40 [−6.23, +1.39] (90% CI)"
    dim: "Excludes boson stars (δκ_s >= 9) at 4.85σ (XPHM 4.80σ); 2D σ < 3.77 (90% CL), p_GR,2D = 0.647"
  - label: 4PN tidal heating H_0
    value: "−5.90 [−17.33, +5.29] (90% CI)"
    dim: "31.5% tighter than Chia et al. (2025) O1–O3 [-13, +20] (N = 90 unfiltered: 34.8%); |ΔE_H/ΔE_∞| <= 2.0e-3"
  - label: horizon absorption H_eff
    value: "−4.94 [−13.27, +3.01] (SEOBNRv5)"
    dim: "2D p_GR,2D = 0.570, σ < 12.6; spinning N = 61: −3.00 [−12.26, +6.12]; ln B(1/0) = −0.22"
  - label: waveform systematics audit
    value: "XPHM −15.94 vs EOB −4.94 · dQuadMon1 bug"
    dim: "Zero-spin control (−23.05) & Kerr inj (EOB +0.92 vs XPHM −12.62) isolate XPHM bias; LALSuite XAS/XPHM ignore dQuadMon"
  - label: ECO tidal resonances
    value: "Null (22 nodes, p_glob = 0.125)"
    dim: "max |z| = 2.75 at x_r = 0.0110 (O4c holdout z = +0.09); tightest 95% CL |A_res| < 0.650 rad at x_r = 0.00445"
reproduce:
  command: "python3 findings/code/ligo-o1-o4c-inspiral-tidal-heating-siqm-eco-bounds/reproduce.py"
  files:
    - path: findings/code/ligo-o1-o4c-inspiral-tidal-heating-siqm-eco-bounds/reproduce.py
      label: "Pure-stdlib verification of all 87-BBH hierarchical stacks, 2D hyper-posteriors, boson-star exclusion, ECO resonance scan, and 62-trial injections"
    - path: findings/code/ligo-o1-o4c-inspiral-tidal-heating-siqm-eco-bounds/summary.json
      label: "Master numerical summary, systematics audit, LOO jackknife, flagship events, and LALSuite/SEOBNRv5 unit-test audit"
    - path: findings/code/ligo-o1-o4c-inspiral-tidal-heating-siqm-eco-bounds/o1_o4c_110_events_catalog.csv
      label: "Complete 110-event O1–O4c frozen manifest catalog with SNR/convergence gates and per-event SEOBNRv5 and IMRPhenomXPHM summaries"
    - path: findings/code/ligo-o1-o4c-inspiral-tidal-heating-siqm-eco-bounds/per_event_logp_heff.json
      label: "Per-event marginalized 1D log-posterior grids for horizon tidal heating H_eff (SEOBNRv5HM/PHM and IMRPhenomXPHM)"
    - path: findings/code/ligo-o1-o4c-inspiral-tidal-heating-siqm-eco-bounds/per_event_logp_h0.json
      label: "Per-event marginalized 1D log-posterior grids for 4PN spin-independent tidal heating H_0 (SEOBNRv5HM/PHM and IMRPhenomXPHM)"
    - path: findings/code/ligo-o1-o4c-inspiral-tidal-heating-siqm-eco-bounds/per_event_logp_siqm.json
      label: "Per-event marginalized 1D log-posterior grids for symmetric spin-induced quadrupole delta_kappa_s (SEOBNRv5HM/PHM and IMRPhenomXPHM)"
    - path: findings/code/ligo-o1-o4c-inspiral-tidal-heating-siqm-eco-bounds/per_event_logp_xas.json
      label: "Per-event aligned-spin IMRPhenomXAS sensitivity log-posterior grids (H_eff and delta_kappa_s)"
    - path: findings/code/ligo-o1-o4c-inspiral-tidal-heating-siqm-eco-bounds/per_event_logp_cut85.json
      label: "Per-event 0.85 f_ISCO high-frequency cutoff sensitivity log-posterior grids (H_eff and delta_kappa_s)"
    - path: findings/code/ligo-o1-o4c-inspiral-tidal-heating-siqm-eco-bounds/eco_resonance_per_event.json
      label: "Per-event Schur-marginalized ECO tidal-resonance phase-jump estimates across 24 log-spaced dimensionless nodes"
    - path: findings/code/ligo-o1-o4c-inspiral-tidal-heating-siqm-eco-bounds/o4_real_noise_injections_62.csv
      label: "62-trial real-noise O4b/O4c synthetic injection recovery table (Kerr, cross-approx EOB-to-XPHM, reflective ECO, SIQM, resonance)"
    - path: findings/code/ligo-o1-o4c-inspiral-tidal-heating-siqm-eco-bounds/o4_injections_logp.json
      label: "Per-trial injection log-posterior grids reproducing all hierarchical calibration stacks (including SEOBNRv5 vs IMRPhenomXPHM Kerr offset)"
  repo: null
  data_inputs: "Public GWOSC O1, O2, O3a, O3b, O4a_4KHZ_R1, O4b_4KHZ_R1, and O4c_4KHZ_R1 4 kHz strain HDF5 archives and GWTC-1 through GWTC-6.0 plus O4_Discovery_Papers catalogs (492 unique confident events screened -> 110 verified BBHs)."
credit:
  observed_by: "LIGO Scientific, Virgo, and KAGRA Collaborations (GWOSC O1–O4c public strain archives and GWTC-1 through GWTC-6.0 catalogs)"
  measured_by: "Brian Jordan (@bcjordan), with AI-assisted Bayesian inspiral inference and dual-approximant waveform verification"
  found_by: "Brian Jordan (@bcjordan), with AI-assisted hierarchical population analysis and forensic systematics auditing"
data:
  survey: "Gravitational Wave Open Science Center (GWOSC)"
  release: "LIGO–Virgo–KAGRA O1–O4c 4 kHz open strain and GWTC-1 through GWTC-6.0 catalogs"
  usage_rules: "Public GWOSC CC-BY-4.0 open gravitational-wave strain data; compact derived posterior grids, summary tables, and diagnostic figures only."
known_check:
  date: "2026-12-23"
  sources:
    - "LVK GWTC-4.0 Tests of GR II (arXiv:2603.19020v2, Mar 2026; O1–O4a, 91 events; no horizon tidal heating or ECO resonance scan)"
    - "LVK GWTC-5.0 Tests of GR (arXiv:2607.19293v1, Jul 2026; O1–O4b, 168 events; omitted spin-induced quadrupole and tidal heating)"
    - "LVK GWTC-6.0 Catalog Introduction (arXiv:2612.29073v1, Dec 2026; no GWTC-6.0 Tests-of-GR release published as of 2026-12-23)"
    - "Chia, Zhou & Ivanov (2025, PRD 111, 063002, arXiv:2404.14641; O1–O3 spin-independent 4PN H_0 in [-13, +20]); LVK GW241011/GW241110 (arXiv:2510.26931v1); Andres-Carcasona et al. (2025, arXiv:2512.01918v2)"
    - "Skydex repository deduplication audit across 2,143 existing findings and PRs (distinct from complementary post-merger O1–O4c GW echo/anti-chirp and ergoregion spin-down surveys by Brian Jordan, Dec 2026)"
  result: "First joint O1–O4c (GWTC-1 through GWTC-6.0) hierarchical inspiral measurement of H_eff, 4PN H_0, delta_kappa_s, and 22-node ECO tidal-resonance phase kinks; zero prior overlapping inspiral horizon-absorption, SIQM, or resonance entries exist in skydex."
reported_to: "not yet"
---

## Plain-language summary

Before two black holes collide, their tidal forces dissipate energy into absorbing event horizons and deform their spinning shapes by the exact Kerr quadrupole law, whereas horizonless exotic compact objects (such as boson stars or reflective wormholes) shift the inspiral gravitational-wave phase. Across 87 clean `O1–O4c` LIGO–Virgo binary black hole mergers (`GWTC-1` through `GWTC-6.0`), we find full agreement with classical Kerr black holes, exclude generic boson-star populations at $>4.8\sigma$, tighten 4PN tidal-heating limits by 31.5%, and uncover a waveform-baseline bias in `IMRPhenomXPHM` that mimics a $2.5\sigma$ anomaly unless cross-checked with `SEOBNRv5HM/PHM`.

## Introduction

Inspiral phasing probes compact-object horizons independently of post-merger echoes or ergoregion spin-down tones (complementary `O1–O4c` post-merger surveys were reported by Brian Jordan in Dec 2026). We test three inspiral observables across `GWTC-1` through `GWTC-6.0` (extending beyond `GWTC-4.0` TGR II `arXiv:2603.19020v2` and `GWTC-5.0` TGR `arXiv:2607.19293v1`, neither of which covered horizon tidal heating or `O4c`, while `GWTC-5.0` omitted spin-induced quadrupoles): horizon tidal heating $\mathcal{H}_{\rm eff}$ (Mukherjee et al. 2022) and 4PN $\mathcal{H}_0$ (Chia, Zhou & Ivanov 2025), symmetric spin-induced quadrupole deviations $\delta\kappa_s$ (Krishnendu et al. 2017), and localized ECO tidal-resonance phase kinks $\Delta\Psi_{\rm res}(f)=A_{\rm res}(1-f/f_r)\Theta(f-f_r)$ (Cardoso et al. 2019).

## Methods

From 492 unique GWOSC detections, we pre-froze 110 BBHs (`76` spinning science + `34` zero-spin controls with $|\chi_{\rm eff}|<0.05$; pre-freeze exclusions: `GW231028_153006` below 20 Hz ISCO, `GW230630_070659` DQ flag, `GW191109_010717` glitch) and ran 5D Bayesian relative-binning MCMC marginalization directly on public 4 kHz strain across `SEOBNRv5HM/PHM`, `IMRPhenomXPHM`, `IMRPhenomXAS`, and $0.85\,f_{\rm ISCO}$, plus a 24-node Schur-marginalized resonance scan ($x_r=Gm_{1,\rm det}f_r/c^3\in[0.002,0.02]$). LALSuite (`8.0.2`) unit tests revealed that `IMRPhenomXAS` and `IMRPhenomXPHM` silently ignore `dQuadMon1`/`dQuadMon2` (`0.0 rad` shift), so we applied exact analytical 2PN+3PN SIQM phasing (verified to $4.7\times10^{-11}\;\mathrm{rad}$ against `TaylorF2`) consistently across all models. Sixty-two real-noise synthetic injections in off-source `O4b`/`O4c` H1+L1+V1 strain validate unbiased recovery for reflective ECOs, SIQM ($\delta\kappa_s\in\{-20,0,+20\}$), and resonances while demonstrating that Kerr BH injections ($\mathcal{H}_{\rm eff}=1$) are recovered unbiased by `SEOBNRv5HM/PHM` (`+0.92 [-16.68, +18.89]`) but biased negative under `IMRPhenomXPHM` (`-8.32` same-approx / `-12.62` cross-approx).

## Results

![Real O4 noise injection-recovery calibration and dual-approximant systematics audit](findings/assets/ligo-o1-o4c-inspiral-tidal-heating-siqm-eco-bounds/fig1_injection_calibration_and_systematics.webp)

Ninety of 110 BBHs passed $\rho_{\rm insp}\ge7.5$, and **87** passed objective mass-consistency and acceptance gates (`61` spinning + `26` zero-spin; 3 short-inspiral events flagged: `GW190521_074359`, `GW240513_183302`, `GW240515_005301`), with `0/87` exceeding $1.0\sigma$ EOB-vs-XPHM shift (median `0.212σ` for $\mathcal{H}_{\rm eff}$, `0.066σ` for $\delta\kappa_s$, RMS phase diff `0.047 rad`).

|Configuration|$N$|$\mathcal{H}_{\rm eff}$ [90% CI]|$\mathcal{H}_0$ (4PN) [90% CI]|$\delta\kappa_s$ [90% CI]|
|:---|---:|---:|---:|---:|
|**O1–O4c Clean (`SEOBNRv5HM/PHM`)**|**`87`**|**`−4.94 [−13.27, +3.01]`**|**`−5.90 [−17.33, +5.29]`**|**`−2.40 [−6.23, +1.39]`**|
|O1–O4c Clean (`IMRPhenomXPHM`)|`87`|`−15.94 [−27.39, −5.48]`|`−5.67 [−18.34, +6.77]`|`−2.34 [−6.19, +1.47]`|
|O1–O4c Unfiltered (`SEOBNRv5`)|`90`|`−4.75 [−12.21, +2.47]`|`−4.75 [−15.61, +5.92]`|`−2.63 [−6.39, +1.09]`|
|Spinning Science (`SEOBNRv5`)|`61`|`−3.00 [−12.26, +6.12]`|`−6.48 [−20.41, +7.30]`|`−2.31 [−6.81, +2.16]`|
|Zero-Spin Controls (`XPHM`)|`26`|`−23.05 [−50.72, −1.13]`|`−5.40 [−27.40, +14.96]`|`−2.08 [−9.35, +5.13]`|

![Hierarchical O1–O4c spin-induced quadrupole constraints vs boson stars](findings/assets/ligo-o1-o4c-inspiral-tidal-heating-siqm-eco-bounds/fig3_siqm_delta_kappa_o1_o4c.webp)

Under `SEOBNRv5HM/PHM`, $\delta\kappa_s=-2.40\;[-6.23,+1.39]$ (95% CI $[-6.95,+2.12]$; 2D $\sigma_{\delta\kappa}<3.77$, $p_{\rm GR,2D}=0.647$; `0.02σ` EOB-vs-XPHM agreement) excludes boson stars ($\delta\kappa_s\ge9$) at **$4.85\sigma$** (`XPHM`: $4.80\sigma$; $\ln\mathcal{B}_{\rm Kerr/BS}=+11.32$, $P(\delta\kappa_s\ge9)=6.8\times10^{-7}$). Pure 4PN $\mathcal{H}_0=-5.90\;[-17.33,+5.29]$ tightens Chia et al. (2025) `[-13, +20]` by **31.5%** (`34.8%` for $N=90$), bounding $|\Delta E_H/\Delta E_\infty|\lesssim2.0\times10^{-3}$. Horizon absorption under `SEOBNRv5HM/PHM` gives $\mathcal{H}_{\rm eff}=-4.94\;[-13.27,+3.01]$ ($p_{\rm GR,2D}=0.570$, $\sigma_{\mathcal{H}}<12.6$), whereas `IMRPhenomXPHM` (`-15.94`) and `IMRPhenomXAS` (`-20.32`) show an apparent $2.5\sigma$ negative bias equally present in zero-spin controls (`-23.05`) and Kerr injections. Across 22 active resonance nodes, the ECO spectrum is globally null (`max |z|=2.75` at $x_r=0.0110$, Šidák $p_{\rm glob}=0.125$; `O4c` holdout $+0.18\pm2.04\;\mathrm{rad}$, $z=+0.09$), setting 95% CL bounds down to **$|A_{\rm res}|<0.650\;\mathrm{rad}$** at $x_r=0.00445$ ($N=42$).

![O1–O4c ECO tidal-resonance phase-kink spectrum and 95% CL bounds](findings/assets/ligo-o1-o4c-inspiral-tidal-heating-siqm-eco-bounds/fig4_eco_tidal_resonance_spectrum.webp)

## Discussion

Current `O1–O4c` precision ($\sigma(\mathcal{H}_{\rm eff})\approx5$) rules out boson-star quadrupoles ($>4.8\sigma$) and super-absorbing ECOs ($|\mathcal{H}_{\rm eff}|\gtrsim13$) but cannot yet distinguish Kerr absorption ($\mathcal{H}_{\rm eff}=1$) from a perfectly reflective surface ($\mathcal{H}_{\rm eff}=0$, $\ln\mathcal{B}_{1/0}=-0.22$). Twenty low-SNR ($\rho_{\rm insp}<7.5$) and three non-converged short-inspiral events were excluded by objective gates (`GW240515_005301` otherwise injects a $z=-15.65$ resonance artifact; retaining all 90 shifts `SEOBNRv5` posteriors by $<0.25\sigma$). Resolving $\Delta\mathcal{H}_{\rm eff}=1$ at $>3\sigma$ requires either a loud high-spin low-mass `O5` binary ($\rho_{\rm insp}\gtrsim80,\chi_{\rm eff}\gtrsim0.7$) or Einstein Telescope / Cosmic Explorer, modeled with EOB/NR baselines containing explicit Kerr horizon flux.
