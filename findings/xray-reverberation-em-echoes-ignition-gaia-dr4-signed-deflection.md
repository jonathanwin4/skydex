---
id: xray-reverberation-em-echoes-ignition-gaia-dr4-signed-deflection
name: "Cross-Mass-Scale X-Ray Reverberation EM-Echo Bounds, 7.46 Ms Surface-Ignition Limits, and 371M-Star Gaia DR4 Signed Astrometric Deflection Field"
short_description: "6-decade X-ray echo R_EM<=0.033, 7.46 Ms ignition R_95<=0.040/d, & 371M-star Gaia DR4 +M/-M lensing bounds"
subtitle: "10 BHs (R_EM <= 0.033) · 7.46 Ms NICER+RXTE (R_95 <= 0.040/d, N=0) · 370.7M Gaia DR4 Stars (f_DM <= 0.209 +M / 0.202 -M)"
claim: "Three pre-registered archival tests of horizonless compact objects and repulsive negative-mass wormholes return calibrated null results across nine orders of magnitude in mass and three independent observables. First, a six-decade (8.5 M_sun to 3.76e7 M_sun) 2D Fourier X-ray reverberation search combining NICER (5 BHXRBs) and XMM-Newton EPIC-pn (5 NLS1 AGN) blindly recovers every canonical soft-lag positive control (MAXI J1820+070 at -36.9 sigma, Swift J1727.8-1613 at -52.1 sigma, 1H 0707-495 at -5.6 sigma, IRAS 13224-3809 at -8.9 sigma, Ark 564 at -5.6 sigma) and photon-level synthetic echoes (7.8–18.4 sigma at R_true = 0.30 in flagship AGN), finding no cross-mass electromagnetic horizon echo (max causal SNR = +2.84 sigma vs. +2.22 sigma acausal null; gate 4.5 sigma) and bounding median near-horizon reflectivity to R_EM <= 0.0330 at 95% CL (0.0229 tightest, 0.0272 XMM stack, 0.0641 NICER stack) across xi = Delta_t/(GM/c^3) in [15, 450]. Second, a 7.46 Ms NICER (1.72 Ms) + RXTE (5.74 Ms) hard-surface thermonuclear ignition sweep across 12 accreting BHXRBs blindly recovers 107 FRED bursts across 5/5 neutron-star LMXB controls (1.58 Ms, 18 resolved NICER cooling bursts, empirical rate 1.0–5.9 day^-1), while 0/5 raw NICER BHXRB spikes pass forensic thermal blackbody auditing (4 ultra-soft disk/optical-loading flares, 1 >7 keV particle spike), setting a transplant-calibrated 95% CL burst-rate bound of R_95 <= 0.040 day^-1 at 3,000 cts/s (87.3% completeness; 25–150x below the NS control rate; conservative pre-veto N=5 bound 0.140 day^-1). Third, a signed 2D astrometric deflection-field matched filter (outward +E for +M IMBHs vs. inward -E for -M repulsive wormholes, gated by exact 90-degree curl B-mode nulls and parallax tomography) across 370.67M raw (170.50M clean) Gaia DR4 AllSourceAstrometry stars over 1,070.7 deg^2 shows exact statistical parity (+E/-E = 0.983, E/B = 1.008 across 17.9M pixels; 4/4 globular cluster controls within |Z_E_lens| < 1.4 sigma; 0.00% B-mode false positives across 240 synthetic injection cells), zero clean surviving candidates (2,885 raw 6-sigma peaks -> 161 post-tomography/B-veto -> 0 after Stage-2 shear/quadrant/cluster vetting), and symmetric 95% CL local dark-matter fraction bounds of f_DM <= 0.562 (+M) vs. <= 0.549 (-M) at |M| = 10^4 M_sun and f_DM <= 0.209 (+M, n_95 <= 20.87 kpc^-3) vs. <= 0.202 (-M, n_95 <= 20.23 kpc^-3) at |M| = 10^5 M_sun (with 0.0% recovery efficiency at |M| = 10^2 M_sun)."
claim_type: null-result
status: candidate
kind: multi-probe-compact-object-survey
uat:
  - "Black hole physics"
  - "X-ray binary stars"
  - "Active galactic nuclei"
  - "X-ray bursters"
  - "Astrometry"
  - "Gravitational lensing"
  - "Intermediate-mass black holes"
  - "Wormholes"
moving: false
discoverer: "Brian Jordan (@bcjordan)"
discovered_date: "2026-12-23"
viewer: figure
images:
  figure: findings/assets/xray-reverberation-em-echoes-ignition-gaia-dr4-signed-deflection/xray_reverberation_controls_and_em_echo.webp
  figure_caption: "Six-decade X-ray reverberation positive controls and cross-mass electromagnetic horizon-echo reflectivity bound R_EM(epsilon). (a) Blind NICER soft-lag recovery in stellar-mass BHXRBs MAXI J1820+070 (-3.13 ms at 7.0 Hz) and Swift J1727.8-1613 (-19.9 ms at 1.9 Hz). (b) Blind XMM-Newton EPIC-pn soft-lag recovery in NLS1 AGN 1H 0707-495 (-21.2 s), IRAS 13224-3809 (-43.1 s), and Ark 564. (c) Coherent 10-BH causal matched-filter significance vs. acausal null across dimensionless delay xi = Delta_t/(GM/c^3) in [15, 450]. (d) 95% CL upper bounds on R_EM(epsilon) for NICER (median 0.064), XMM-Newton (0.027), and the combined 6-decade stack (median 0.033, tightest 0.023), with photon-level synthetic injection calibration inset."
  crosshair: false
  scale_label: "6-decade X-ray reverberation (NICER + XMM-Newton), 7.46 Ms ignition sweep (NICER + RXTE), and 370.7M-star Gaia DR4 lensing"
  cutout_label: "Hard-surface thermonuclear ignition forensic audit, Gaia DR4 signed E/B-mode parity and controls, and symmetric +M/-M local density bounds"
  cutouts:
    - src: findings/assets/xray-reverberation-em-echoes-ignition-gaia-dr4-signed-deflection/rxte_nicer_surface_ignition_bound.webp
      label: "NICER + RXTE hard-surface thermonuclear ignition sweep across 7.46 Ms of 12 BHXRBs: (a) per-target GTI exposure, (b) real NS burst (Aql X-1) vs. vetoed BHXRB soft and particle flares, (c) forensic spectral-energy plane separating 3/3 NS controls from 0/5 BHXRB spikes, and (d) transplant-calibrated 95% CL burst-rate bounds reaching R_95 <= 0.040 day^-1 vs. the 1.0–5.9 day^-1 NS control band."
    - src: findings/assets/xray-reverberation-em-echoes-ignition-gaia-dr4-signed-deflection/gaia_dr4_signed_deflection_eb_modes.webp
      label: "Gaia DR4 signed 2D astrometric deflection field across 370.67M stars (1,070.7 deg^2): (a) radial E-mode vs. 90-degree curl B-mode PDF across 17.9M pixels (+E/-E = 0.983, E/B = 1.008), (b) signed Helmholtz moving-lens E vs. B PDF and candidate vetting funnel (2,885 -> 161 -> 0), (c) symmetric +M vs. -M synthetic injection response with 0.00% B-mode false positives, and (d) 4/4 parallax-gated globular cluster controls within |Z_E_lens| < 1.4 sigma."
    - src: findings/assets/xray-reverberation-em-echoes-ignition-gaia-dr4-signed-deflection/imbh_and_negmass_density_bounds.webp
      label: "Calibrated Gaia DR4 95% CL local number-density n_95(|M|) and dark-matter fraction f_DM,95(|M|) upper bounds for positive-mass IMBHs (+M, solid blue) vs. negative-mass repulsive wormholes (-M, dashed red), symmetric within +/-3% and reaching f_DM <= 0.209 (+M) / <= 0.202 (-M) at |M| = 10^5 M_sun, with field-by-field effective volume decomposition inset."
coords: null
identifiers:
  - "MAXI J1820+070"
  - "Swift J1727.8-1613"
  - "1H 0707-495"
  - "IRAS 13224-3809"
  - "Ark 564"
summary_rows:
  - label: X-ray EM-echo controls
    value: "5/5 blind soft-lag recoveries (−5.6σ to −52.1σ)"
    dim: "MAXI J1820 (−36.9σ), Swift J1727 (−52.1σ), 1H 0707 (−5.6σ), IRAS 13224 (−8.9σ), Ark 564 (−5.6σ); AGN inj 7.8–18.4σ"
  - label: 6-decade R_EM bound
    value: "Median R_EM <= 0.0330 · Tightest 0.0229 (95% CL)"
    dim: "10 BHs (8.5 to 3.76e7 M_sun), xi in [15, 450]; XMM 0.0272, NICER 0.0641; max causal +2.84σ vs. acausal +2.22σ"
  - label: surface-ignition sweep
    value: "7.46 Ms (12 BHXRBs) · 0/5 spikes pass BB audit"
    dim: "5/5 NS controls (1.58 Ms): 107 FRED / 18 NICER cooling bursts (1.0–5.9 day^-1); 3/3 NS vs. 0/5 BHXRB in blackbody box"
  - label: ignition rate bound
    value: "R_95 <= 0.040 day^-1 (25–150x below NS rate)"
    dim: "At 3,000 cts/s (tau=25 s, 87.3% transplant completeness, T_eff = 6.51 Ms); conservative pre-veto N=5 bound 0.140 day^-1"
  - label: Gaia DR4 E/B-mode null
    value: "370.67M stars (1,070.7 deg^2) · 0 clean survivors"
    dim: "17.9M pixels: +E/-E = 0.983, E/B = 1.008; 4/4 GC controls |Z_E_lens| < 1.4σ; 0.00% B-mode FP; 2,885 -> 161 -> 0"
  - label: +M vs. -M density bounds
    value: "f_DM <= 0.209 (+M) vs. <= 0.202 (-M) at 10^5 M_sun"
    dim: "n_95 <= 20.87 vs. 20.23 kpc^-3 (±3% symmetry); 10^4 M_sun: f_DM <= 0.562 vs. 0.549; 0.0% eff at ±10^2 M_sun"
reproduce:
  command: "python3 findings/code/xray-reverberation-em-echoes-ignition-gaia-dr4-signed-deflection/reproduce.py"
  files:
    - path: findings/code/xray-reverberation-em-echoes-ignition-gaia-dr4-signed-deflection/reproduce.py
      label: "Pure-stdlib verification of all positive controls, null statistics, and 95% CL bounds (plus --figures WebP regeneration)"
    - path: findings/code/xray-reverberation-em-echoes-ignition-gaia-dr4-signed-deflection/preregistered_manifest.json
      label: "Frozen pre-registered cuts, lag conventions, FRED templates, E/B-mode kernels, and injection grids"
    - path: findings/code/xray-reverberation-em-echoes-ignition-gaia-dr4-signed-deflection/xray_reverberation_summary.csv
      label: "Per-target NICER BHXRB and XMM-Newton EPIC-pn NLS1 soft-lag recoveries and EM-echo R_EM,95 upper bounds"
    - path: findings/code/xray-reverberation-em-echoes-ignition-gaia-dr4-signed-deflection/surface_ignition_summary.csv
      label: "Per-target NICER + RXTE GTI exposures and FRED/cooling burst counts across 5 NS controls and 12 BHXRBs"
    - path: findings/code/xray-reverberation-em-echoes-ignition-gaia-dr4-signed-deflection/xray_echo_and_ignition_results.json
      label: "Lag-frequency spectra, cross-mass EM-echo stacks, photon-level injection recoveries, and transplant-calibrated burst bounds"
    - path: findings/code/xray-reverberation-em-echoes-ignition-gaia-dr4-signed-deflection/forensic_burst_audit.json
      label: "Photon-level spectral-energy and out-of-band forensic audit of all 5 raw NICER BHXRB spikes and 3 NS Type-I controls"
    - path: findings/code/xray-reverberation-em-echoes-ignition-gaia-dr4-signed-deflection/gaia_signed_deflection_injections.csv
      label: "240-cell synthetic +M vs. -M moving-lens injection recovery efficiencies and B-mode false-positive rates"
    - path: findings/code/xray-reverberation-em-echoes-ignition-gaia-dr4-signed-deflection/gaia_signed_deflection_density_bounds.csv
      label: "Calibrated 95% CL local number-density n_95 and dark-matter fraction f_DM,95 bounds for +M IMBHs and -M wormholes"
    - path: findings/code/xray-reverberation-em-echoes-ignition-gaia-dr4-signed-deflection/gaia_signed_deflection_results.json
      label: "Field summaries, 17.9M-pixel E/B-mode histograms, globular cluster controls, and candidate vetting counts"
    - path: findings/code/xray-reverberation-em-echoes-ignition-gaia-dr4-signed-deflection/gaia_signed_deflection_stage2_audit.json
      label: "Stage-2 unbinned linear-shear, azimuthal-quadrant, and cluster-overdensity vetting results and 47 Tuc control audit"
  repo: null
  data_inputs: "Public NASA HEASARC NICER XTI, XMM-Newton EPIC-pn, and RXTE PCA event and Standard-2 archives (10 reverberation targets, 12 BHXRBs, 5 NS LMXB controls) plus 274 Gaia DR4 AllSourceAstrometry HEALPix Parquet shards across 1,070.7 deg^2."
credit:
  observed_by: "NASA HEASARC (NICER, XMM-Newton, RXTE) and ESA Gaia Mission (Gaia DR4 AllSourceAstrometry)"
  measured_by: "Brian Jordan (@bcjordan), with AI-assisted X-ray timing, burst-forensics, and astrometric lensing pipelines"
  found_by: "Brian Jordan (@bcjordan), with AI-assisted archival analysis and control verification"
data:
  survey: "NICER, XMM-Newton EPIC-pn, RXTE PCA, and ESA Gaia DR4"
  release: "Public HEASARC X-ray event/timing archives and Gaia DR4 AllSourceAstrometry"
  usage_rules: "Public archival NASA HEASARC and ESA Gaia data; compact derived tables, manifests, and diagnostic figures only."
known_check:
  date: "2026-12-23"
  sources:
    - "Canonical X-ray reverberation lag benchmarks: Fabian et al. (2009, Nature 459, 540; 1H 0707-495), Kara et al. (2013, MNRAS 430, 1408; IRAS 13224-3809), Uttley et al. (2014, A&ARv 22, 72), and Kara et al. (2019, Nature 565, 198; MAXI J1820+070)"
    - "BHXRB hard-surface ignition literature: Narayan & Heyl (2002, ApJL 574, L139), Remillard et al. (2006, ApJ 637, 1002), and Broderick et al. (2009, ApJ 701, 1357)"
    - "ESA Gaia DR4 AllSourceAstrometry release and companion Skydex gravitational-wave echo study ligo-o1-o4c-coherent-gw-echoes-and-antichirp-limits"
    - "Skydex repository deduplication audit across all existing X-ray, black-hole, and Gaia DR4 findings (zero overlapping X-ray EM-echo, BHXRB Type-I ignition, or Gaia DR4 signed deflection-field studies)"
  result: "No prior cross-mass X-ray reverberation EM-echo reflectivity bound, transplant-calibrated NICER+RXTE BHXRB thermonuclear ignition audit, or Gaia DR4 signed +M/-M deflection-field census exists in skydex; all three probes return calibrated null results consistent with classical event horizons and zero repulsive negative-mass lenses."
reported_to: "not yet"
---

## Plain-language summary

Horizonless black-hole mimickers predict repeating near-horizon reflections ("echoes") and thermonuclear surface bursts, while negative-mass traversable wormholes deflect starlight inward rather than outward. Using public `NICER`, `XMM-Newton`, `RXTE`, and `Gaia DR4` archives under pre-registered cuts, we recovered every positive control—canonical X-ray reverberation lags and 107 neutron-star Type-I bursts—yet found no electromagnetic echo, black-hole surface burst, or negative-mass lens, setting calibrated 95% CL bounds across nine mass decades.

## Introduction

Classical event horizons absorb infalling radiation and baryons without reflection or surface accumulation. Complementing the Skydex gravitational-wave echo finding `ligo-o1-o4c-coherent-gw-echoes-and-antichirp-limits`, electromagnetic archives probe horizonless physics across three orthogonal channels: (1) X-ray reverberation mapping near the innermost stable circular orbit—established in `1H 0707-495` (Fabian et al. 2009, *Nature*), `IRAS 13224-3809` (Kara et al. 2013), and `MAXI J1820+070` (Kara et al. 2019, *Nature*)—tests near-horizon reflections at dimensionless cavity delays $\xi \equiv \Delta t_{\rm echo}/(GM/c^3) = 4|\ln\epsilon|$; (2) long-baseline X-ray monitoring tests hard-surface Type-I thermonuclear ignition (Narayan & Heyl 2002; Remillard et al. 2006; Broderick et al. 2009); and (3) `Gaia DR4` `AllSourceAstrometry` measures the signed 2D proper-motion deflection field around free-floating `+M` intermediate-mass black holes (outward) versus `-M` repulsive wormholes (inward).

## Methods

All cuts, controls, and injection grids were frozen in `preregistered_manifest.json`.

**Cross-mass X-ray reverberation EM echoes:** Following Uttley et al. (2014), we computed complex cross-spectra $C(f)=\langle H^*(f)S(f)\rangle$ ($\tau(f)<0$ denoting soft reflection lagging the hard continuum) for five `NICER` BHXRBs ($8.5\text{–}21.2\,M_\odot$, `0.4883 ms` bins, `8 s` segments, `0.5–1.0` vs. `2.0–5.0 keV`) and five `XMM-Newton EPIC-pn` NLS1 AGN ($2.0\times 10^6\text{–}3.76\times 10^7\,M_\odot$, `10 s` bins, `10.24 ks` segments, `0.3–1.0` vs. `1.0–4.0 keV`; `20 s / 20.48 ks` for `NGC 4151`). Continuum-subtracted cross-spectra were coherently matched-filtered across 180 logarithmic points $\xi \in [15, 450]$ (past the Planck wall $\xi \approx 360\text{–}415$), paired with acausal $-\Delta t_{\rm echo}$ nulls (`4.5σ` gate) and photon-level synthetic echo injections ($\mathcal{R}_{\rm EM}\in\{0.05,0.15,0.30,0.50\}$).

**Hard-surface thermonuclear ignition:** We swept `7.46 Ms` of cleaned exposure (`1.72 Ms` `NICER` + `5.74 Ms` `RXTE`) across 12 BHXRBs and `1.58 Ms` across five neutron-star (`NS`) LMXB bursters (`4U 1636-536`, `Aql X-1`, `4U 1728-34`, `MXB 1730-335`, `GS 1826-24`) using a 12-template FRED matched filter ($t_{\rm rise}\in\{1,2,4\}\;\mathrm{s}$, $t_{\rm dec}\in\{5,12,25,50\}\;\mathrm{s}$, $\mathrm{SNR}\ge 8$, peak $Z\ge 6$, $t_{\rm dec}/t_{\rm rise}\ge 1.8$) and cooling hardness-ratio gate. Surviving BHXRB spikes were audited in a photon-level blackbody box ($\langle E_{\rm pk}\rangle \in [2.3, 4.5]\;\mathrm{keV}$, $\max(f_{<1},f_{>7})\le 0.12$, $\langle E_{\rm tail}\rangle < \langle E_{\rm pk}\rangle$), with completeness calibrated by transplanting cooling bursts into real BHXRB light curves.

**Gaia DR4 signed deflection field:** Across `274/274` dense `AllSourceAstrometry` shards (`370.67M` raw, `170.50M` clean, `134.23M` background $\varpi<0.50\;\mathrm{mas}$ stars over `1,070.7 deg²`: Bulge, Inner Plane, LMC, SMC, and four globular clusters), we evaluated signed radial divergence ($E_{\rm rad}$) and Helmholtz moving-lens ($E_{\rm move}$) filters against exact $90^\circ$-rotated null modes ($B_{\rm curl}, B_{\rm move}$) and parallax tomography. Peaks with $|Z|\ge 6\sigma$ underwent unbinned linear-shear subtraction, `3.5σ` outlier clipping, four-quadrant coherence ($\ge 3/4$), and cluster-overdensity rejection (`<2.2x`). Efficiency was calibrated across 240 real-position synthetic `+M`/`-M` injection cells ($v_\perp=220\;\mathrm{km\,s}^{-1}$, $|M|\in[10^2,10^5]\,M_\odot$, $d_L\in[0.25,4.0]\;\mathrm{kpc}$).

## Results

**X-ray reverberation EM echoes:** All five canonical soft-lag controls were recovered blindly (`MAXI J1820+070` $-36.9\sigma$, `Swift J1727.8-1613` $-52.1\sigma$, `1H 0707-495` $-5.6\sigma$, `IRAS 13224-3809` $-8.9\sigma$, `Ark 564` $-5.6\sigma$). Synthetic `R_true = 0.30` echoes were recovered at `7.8–18.4σ` in flagship AGN (`1H 0707-495` `15.6σ`, `IRAS 13224-3809` `14.5σ`, `Ark 564` `18.4σ`, `MCG-6-30-15` `7.8σ`). No cross-mass echo exceeded `4.5σ`: the 10-BH stack peaks at `+2.84σ` (`xi = 20.3`) vs. `+2.22σ` acausal null, bounding median 95% CL reflectivity to $\mathcal{R}_{\rm EM} \le 0.0330$ (`0.0229` tightest, `0.0272` XMM, `0.0641` NICER).

**Hard-surface ignition:** All `5/5` NS controls were recovered (`107` FRED bursts, `18` NICER cooling bursts, `1.0–5.9 day^-1`). Across `7.46 Ms` of 12 BHXRBs, `RXTE` (`5.74 Ms`) found `0` cooling bursts and `9/12` BHXRBs yielded `0` raw candidates (all 81 `GRS 1915+105` heartbeat flares failed the cooling gate). Forensic photon auditing rejected `5/5` raw NICER BHXRB spikes (`3/3` NS controls sit inside the blackbody box at $\langle E_{\rm pk}\rangle=3.09\text{–}4.11\;\mathrm{keV}$, $f_{<1,>7}\le 0.06$, vs. `0/5` BHXRB spikes: four `MAXI J1820+070`/`Cyg X-1` ultra-soft flares at $1.60\text{–}1.96\;\mathrm{keV}$, $f_{<1}=0.14\text{–}0.38$, and one `GX 339-4` particle spike with $f_{>7}=0.32$). For $\tau_{\rm dec}=25\;\mathrm{s}$ bursts at `3,000 cts/s` (`87.3%` completeness, $T_{\rm eff}=6.51\;\mathrm{Ms}$), $R_{95}\le 0.040\;\mathrm{day}^{-1}$ (`25–150x` below the NS rate; conservative pre-veto $N=5$ bound `0.140 day^-1`).

**Gaia DR4 signed deflection field:** Across `17.90M` `60"` pixels, radial divergence shows exact sign and curl parity (`+E > 5σ`: `21,875`, `-E < -5σ`: `22,262`, `+E/-E = 0.983`; `|B| > 5σ`: `43,774`, `E/B = 1.008`), all `4/4` globular cluster controls (`47 Tuc`, `Omega Cen`, `M22`, `M4`) have $|Z_{E,\rm lens}| < 1.4\sigma$, and vetting reduced `2,885` raw `6σ` peaks to `161` post-tomography/B-veto and `0` clean survivors (`+M: 0`, `-M: 0`). Injections achieved `0.00%` B-mode false positives across all 240 cells and symmetric recovery (LMC $0.25\;\mathrm{kpc}$: $\pm 205\sigma$ at $\pm 10^5\,M_\odot$, `0.0%` at $\pm 10^2\,M_\odot$):

|Deflector $|M|$ ($M_\odot$)|$+M$ $V_{\rm eff}$ ($\mathrm{kpc}^3$)|$+M$ $n_{95}$ ($\mathrm{kpc}^{-3}$)|$+M$ $f_{\rm DM,95}$|$-M$ $V_{\rm eff}$ ($\mathrm{kpc}^3$)|$-M$ $n_{95}$ ($\mathrm{kpc}^{-3}$)|$-M$ $f_{\rm DM,95}$|
|---:|---:|---:|---:|---:|---:|---:|
|`10^2`|`0.00000`|*unconstrained*|*unconstrained*|`0.00000`|*unconstrained*|*unconstrained*|
|`10^3`|`0.00001`|`2.42e5`|`24.24`|`0.00001`|`2.42e5`|`24.24`|
|`3x10^3`|`0.00056`|`5,362.8`|`1.609`|`0.00061`|`4,928.0`|`1.478`|
|`10^4`|`0.00533`|**`561.7`**|**`0.562`**|`0.00546`|**`548.6`**|**`0.549`**|
|`3x10^4`|`0.02691`|**`111.3`**|**`0.334`**|`0.02957`|**`101.3`**|**`0.304`**|
|`10^5`|**`0.14353`**|**`20.87`**|**`0.209`**|**`0.14810`**|**`20.23`**|**`0.202`**|

## Discussion

Three caveats apply: (1) $\mathcal{R}_{\rm EM}\le 0.033$ bounds coherent near-horizon X-ray reflection scaled to $GM/c^3$, not phase-incoherent coronal reprocessing; (2) short bursts ($\tau_{\rm dec}\lesssim 10\;\mathrm{s}$) have `<4%` cooling completeness in 16-s `RXTE` data, making $R_{95}\le 0.040\;\mathrm{day}^{-1}$ specific to $\tau_{\rm dec}=25\;\mathrm{s}$ profiles; and (3) `Gaia DR4` proper-motion lensing has `0.0%` efficiency at $|M|=10^2\,M_\odot$, with `56%` of the $10^5\,M_\odot$ volume contributed by the sharp LMC (`0.281 mas/yr`, `9.3x` sharper than the Bulge). Together, these calibrated nulls leave classical horizons intact across electromagnetic, thermonuclear, and signed-lensing domains.
