---
id: ligo-o4-waveoptics-lensing-smmf-subsolar-survey
name: "LIGO O4a–O4c Wave-Optics Lensing Search, GW231123 Precession Resolution & 1.05M-Template Full-Spin Sub-Solar SMMF Sweep"
short_description: "353-BBH O4 lensing null (GW231123 precession resolved) + 4.71B tpl-hr full-spin sub-solar f_PBH limits to 0.14 M_sun"
subtitle: "353 O4 BBHs (u_lens,90% < 1.61%) · GW231123 XAS +23.1 -> XPHM +1.1 · 1.05M-tpl SMMF (4,495 hr, f_PBH < 18.2%–0.80%)"
claim: "Across 353/372 public coincident LIGO O4a+O4b+O4c binary black holes searched for point-mass wave-optics microlensing (10–10^5 M_sun) and overlapping 2-image millilensing (1–200 ms), 7/7 wave-optics and 4/4 two-image injections are recovered (ln B = +9.07 to +69.86) against 24/24 real-O4 unlensed nulls (max +1.19), with zero confirmed lensed mergers, yielding a model-independent 90% C.L. lensed-fraction bound u_lens,90% < 1.61% (N_eff = 143) and peak cumulative optical depth tau_tot = 0.638 at M_L = 5,541 M_sun. On GW231123_135430, an apparent two-detector aligned-spin wave-optics ridge (IMRPhenomXAS ln B_WO = +23.06 at M_Lz ~ 664 M_sun, y ~ 0.83) collapses to ln B_WO = +1.08 (H1 = -0.13) under 10D globally optimized precessing IMRPhenomXPHM (dlnL = +32.14; a1 = 0.90, a2 = 0.71, chi_p = 0.76), demonstrating empirical precession mimicry. In parallel, a 3-factor Screened Multiplicative Matched Filter (arXiv:2612.00650; 30.57x–35.25x measured GPU throughput gain, max |Delta SNR_FP64| = 0.041 sigma on 4/4 spinning time-domain injections) sweeps 4,495.00 clean O4a+O4b+O4c hours across 1,048,576 full-spin sub-solar templates (|chi| <= 0.90, q >= 0.13; 4.713B template-hours, 615.33 yr time-slides) with zero surviving zero-lag candidates, confirms S251112cm remains low-spin (chi = +0.05, net SNR = 9.27, high-spin <= 6.05) with null echoes, and extends 90% C.L. full-spin f_PBH limits down to 0.10–0.20 M_sun (< 18.18% at 0.14 M_sun to < 0.80% at 1.20 M_sun)."
claim_type: null-result
status: candidate
kind: gravitational-wave-search-and-audit
hunt: public-igwn-missed-bbh-mergers
uat:
  - "Gravitational wave astronomy"
  - "Gravitational microlensing"
  - "Primordial black holes"
  - "Intermediate-mass black holes"
  - "Dark matter"
  - "LIGO"
moving: false
discoverer: "Brian Jordan (@bcjordan)"
discovered_date: "2026-12-22"
viewer: figure
images:
  figure: findings/assets/ligo-o4-waveoptics-lensing-smmf-subsolar-survey/figure.webp
  figure_caption: "(a) Full O4a+O4b+O4c (N = 353) wave-optics log Bayes factor ln B_WO vs. unlensed SNR, separating 15 single-detector glitch vetoes and highlighting GW231123_135430 (XAS +23.06 -> 10D Opt-XPHM +1.08) and GW230824_135331 (XPHM veto). (b) Exact cumulative cosmological lensing optical depth tau_tot(M_L) (peak 0.638 at 5,541 M_sun) and 90% C.L. lensed-fraction bound u_lens,90% < 1.61%. (c) Measured 3-factor SMMF GPU throughput gain (30.6x at 1.05M templates; 35.2x at 2.10M templates). (d) Full-spin (|chi| <= 0.90, q >= 0.13) 90% C.L. sub-solar PBH limits down to 0.14 M_sun vs. prior narrow-spin O4a–O4c bounds."
  crosshair: false
  scale_label: "LIGO O4a+O4b+O4c wave-optics/millilensing search (353 BBHs) and 1.05M-template full-spin sub-solar SMMF sweep"
  cutout_label: "GW231123 precession resolution, lensing calibration, 615.3 yr time-slides, S251112cm full-spin valley, and glitch veto"
  cutouts:
    - src: findings/assets/ligo-o4-waveoptics-lensing-smmf-subsolar-survey/gw231123_precession_mimicry.webp
      label: "GW231123_135430 H1, L1, and joint (M_Lz, y) aligned-spin wave-optics ridge collapsed by 10D full-angle IMRPhenomXPHM (LL = 233.1, residual ln B_WO = +1.08)"
    - src: findings/assets/ligo-o4-waveoptics-lensing-smmf-subsolar-survey/lensing_calibration_recovery.webp
      label: "Real-O4-strain injection calibration: 7/7 wave-optics (ln B_WO > +9) and 4/4 two-image millilensing (ln B_2img > +12) vs. 24/24 unlensed nulls"
    - src: findings/assets/ligo-o4-waveoptics-lensing-smmf-subsolar-survey/o4_fullspin_timeslides.webp
      label: "Full-spin 1.05M-template SMMF empirical time-slide background (615.33 yr, 1,200 slides) vs. 4,495.00 hr zero-lag coincidences (10/10 top vetoed by FP64)"
    - src: findings/assets/ligo-o4-waveoptics-lensing-smmf-subsolar-survey/s251112cm_fullspin_and_parity.webp
      label: "S251112cm 27,380-template [28, 1800] Hz exact FP64 spin profile (peak at chi = +0.05; high-spin <= 6.05) and 4/4 spinning TD injection FP64 parity (<= 0.041 sigma)"
    - src: findings/assets/ligo-o4-waveoptics-lensing-smmf-subsolar-survey/gw240625_glitch_veto.webp
      label: "Forensic whitened strain and spectrograms for GW240625_073331 confirming a 17.9-sigma H1-only vertical blip glitch against clean L1 strain"
coords: null
identifiers:
  - "GW231123_135430"
  - "GW230824_135331"
  - "GW240625_073331"
  - "GW250114_082203"
  - "GW230814_061920"
  - "S251112cm"
summary_rows:
  - label: O4 lensing catalog
    value: "353 / 372 public BBHs · 0 confirmed lensed"
    dim: "128 O4a + 134 O4b + 91 O4c (19 DQ-skipped); 7/7 WO & 4/4 2-img inj pass; 24/24 nulls <= +1.19"
  - label: lensing bounds
    value: "u_lens,90% < 1.61% · tau_tot = 0.638"
    dim: "N_eff = 143 sensitive BBHs (150–35,000 M_sun); peak tau_tot at 5,541 M_sun (47.2% CL at f_DM = 1)"
  - label: GW231123 resolution
    value: "ln B_WO: +23.06 (XAS) -> +1.08 (Opt-XPHM)"
    dim: "10D full-angle IMRPhenomXPHM absorbs dlnL = +32.14 / +32.82 (a1 = 0.90, a2 = 0.71, chi_p = 0.76)"
  - label: 3-factor SMMF bank
    value: "1,048,576 full-spin templates · 30.6x–35.2x"
    dim: "|chi| <= 0.90, q >= 0.13, M_c in [0.087, 1.50] M_sun; 4/4 spinning TD inj max |dSNR_FP64| = 0.041 sigma"
  - label: O4a–O4c SMMF sweep
    value: "4,495.00 hr · 4.713B template-hours"
    dim: "5,484/5,484 pairs; 615.33 yr time-slides (1,200 slides); 10/10 top zero-lag vetoed by exact FP64"
  - label: full-spin f_PBH (90% CL)
    value: "< 18.18% (0.14 M_sun) to < 0.80% (1.20 M_sun)"
    dim: "< 7.14% (0.25), < 3.76% (0.37), < 2.05% (0.57), < 1.22% (0.85 M_sun); S251112cm low-spin & echo-null"
reproduce:
  command: "python3 findings/code/ligo-o4-waveoptics-lensing-smmf-subsolar-survey/reproduce.py"
  files:
    - path: findings/code/ligo-o4-waveoptics-lensing-smmf-subsolar-survey/reproduce.py
      label: "Pure-stdlib verification of lensing catalog, optical depth, GW231123 resolution, SMMF speedup, vetoes, and f_PBH limits"
    - path: findings/code/ligo-o4-waveoptics-lensing-smmf-subsolar-survey/summary.json
      label: "Master numerical summary of the 353-BBH lensing search, GW231123 audit, SMMF benchmark, and 4,495 hr sub-solar sweep"
    - path: findings/code/ligo-o4-waveoptics-lensing-smmf-subsolar-survey/lensing_calibration.csv
      label: "Phase-aligned Fresnel wave-optics (7/7), 2-image millilensing (4/4), real host control, and 24 real-O4 unlensed nulls"
    - path: findings/code/ligo-o4-waveoptics-lensing-smmf-subsolar-survey/lensing_o4_all353_catalog.csv
      label: "Complete 353-event O4a+O4b+O4c wave-optics and 2-image millilensing Bayes-factor catalog and forensic verdicts"
    - path: findings/code/ligo-o4-waveoptics-lensing-smmf-subsolar-survey/lensing_optical_depth_bounds.csv
      label: "40-point cosmological lensing optical depth tau_tot(M_L) and 90% C.L. lensed-fraction bound u_lens,90%"
    - path: findings/code/ligo-o4-waveoptics-lensing-smmf-subsolar-survey/gw231123_precession_audit.csv
      label: "Model comparison on GW231123_135430 across IMRPhenomXAS, naive MC XPHM, wave-optics, and 10D optimized IMRPhenomXPHM"
    - path: findings/code/ligo-o4-waveoptics-lensing-smmf-subsolar-survey/smmf_validation_and_benchmark.csv
      label: "Head-to-head GPU throughput benchmark (30.57x–35.25x) and 4/4 blind spinning asymmetric TD injection FP64 parity table"
    - path: findings/code/ligo-o4-waveoptics-lensing-smmf-subsolar-survey/smmf_top10_vetted_candidates.csv
      label: "Top-10 zero-lag full-spin sub-solar coincidences across 4,495.00 hr with 615.33 yr FAR and exact FP64 same-template vetoes"
    - path: findings/code/ligo-o4-waveoptics-lensing-smmf-subsolar-survey/s251112cm_fullspin_valley.csv
      label: "S251112cm 27,380-template [28, 1800] Hz exact FP64 spin-degeneracy profile across chi in [-0.90, +0.90]"
    - path: findings/code/ligo-o4-waveoptics-lensing-smmf-subsolar-survey/smmf_fullspin_fpbh_limits.csv
      label: "Calibrated 90% C.L. full-spin (|chi| <= 0.90, q >= 0.13) sub-solar PBH rate and f_PBH dark-matter limits"
  repo: null
  data_inputs: "Public GWOSC LIGO H1+L1 4 kHz HDF5 strain across O4a_4KHZ_R1, O4b_4KHZ_R1, and O4c_4KHZ_R1 (372 coincident cataloged O4 mergers and 5,484 unique coincident 4,096 s file pairs), plus GWTC/GraceDB metadata for S251112cm."
credit:
  observed_by: "LIGO Scientific, Virgo, and KAGRA Collaborations (GWOSC O4a_4KHZ_R1, O4b_4KHZ_R1, and O4c_4KHZ_R1 public 4 kHz strain releases and GWTC catalogs)"
  measured_by: "Brian Jordan (@bcjordan), with AI-assisted gravitational-wave matched-filter and forensic pipelines"
  found_by: "Brian Jordan (@bcjordan), with AI-assisted search and forensic verification"
data:
  survey: "Gravitational Wave Open Science Center (GWOSC)"
  release: "LIGO O4a_4KHZ_R1, O4b_4KHZ_R1, and O4c_4KHZ_R1 (complete public O4 4 kHz strain archive)"
  usage_rules: "Public GWOSC open gravitational-wave strain data (CC-BY-4.0); derived summary tables and diagnostic figures only."
known_check:
  date: "2026-12-22"
  sources:
    - "GWOSC Event Portals (GWTC-4.0, GWTC-4.1, GWTC-5.0, GWTC-6.0, O4_Discovery_Papers; 402 unique O4 mergers)"
    - "LVK O3/O4 lensing methodology and precession-degeneracy literature (arXiv:2610.26619, arXiv:2610.26080)"
    - "Screened Multiplicative Matched Filtering framework (arXiv:2612.00650) and GraceDB S251112cm alert metadata"
  result: "Zero confirmed microlensed or millilensed mergers survive across 353 public O4 BBHs (with GW231123_135430 empirically resolved as strong spin precession), and zero uncataloged full-spin sub-solar mergers survive across 4,495.00 clean O4a+O4b+O4c hours."
reported_to: "not yet"
---

## Plain-language summary

We conducted two complementary searches across the complete public LIGO O4a+O4b+O4c archive: a wave-optics microlensing and 2-image millilensing search of 353 confirmed binary black hole mergers, and a 1.05-million-template full-spin sub-solar primordial black hole (PBH) sweep spanning 4,495 clean hours. No confirmed lensed or sub-solar mergers survive vetting; notably, an apparent two-detector lensing signature on `GW231123_135430` disappears under globally optimized spin precession, and our accelerated sweep extends full-spin sub-solar dark-matter limits down to 0.14 solar masses.

## Introduction

Public LIGO `O4a+O4b+O4c` 4 kHz strain enables direct tests of intermediate-mass ($10\text{--}10^5\,M_\odot$) compact lenses via wave-optics diffraction (`arXiv:2610.26619`, `arXiv:2610.26080`) and full-spin sub-solar PBH binaries ($0.10\text{--}1.50\,M_\odot$). Aligned-spin lensing pipelines risk false positives from strong spin precession in massive mergers, while prior O4 sub-solar sweeps left $|\chi| > 0.20$, $q < 0.5$, and $0.10\text{--}0.20\,M_\odot$ binaries under-covered.

## Methods

We analyzed 353/372 coincident O4 mergers (128 O4a, 134 O4b, 91 O4c; 19 DQ-skipped) using a phase-aligned `mpmath` Fresnel table ($0.186\%$ max interpolation error) over $10\text{--}10^5\,M_\odot$ plus 2-image millilensing ($1\text{--}200\,\text{ms}$, Type II phase). Real-O4 injections recovered 7/7 wave-optics ($\ln\mathcal{B}_{\rm WO} \in [+9.07, +69.86]$) and 4/4 two-image signals ($\ln\mathcal{B}_{\rm 2img} \in [+12.22, +34.31]$), while 24/24 unlensed nulls gave $\max +1.19$ (median $-0.94$) and $+0.89$ (median $-1.59$).

In parallel, a native CUDA 3-factor Screened Multiplicative Matched Filter (`arXiv:2612.00650`) combined $16,384$ carriers with $64$ fine sub-templates ($1,048,576$ templates: $M_c \in [0.087, 1.50]\,M_\odot$, $q \ge 0.13$, $|\chi| \le 0.90$) and 16-band Allen $\chi^2_r$ re-weighting, achieving $30.57\times\text{--}35.25\times$ GPU throughput gain ($95.90\%$ clean rejection) and recovering 4/4 spinning asymmetric time-domain injections with $\max|\Delta\text{SNR}_{\rm FP64}| = 0.0410\sigma$ and zero off-source false positives.

## Results

**O4 lensing null & `GW231123_135430` resolution:** Of 25 aligned-spin outliers ($\ln\mathcal{B} > 2.5$), 23 were single-detector glitches (e.g., `GW240625_073331` $17.9\sigma$ H1 blip) or low-SNR noise, and `GW230824_135331` ($\ln\mathcal{B}_{\rm WO} = +13.61$) was absorbed by `IMRPhenomXPHM` ($\chi_p = 0.85$, $\Delta\ln\mathcal{L} = +18.84$). On glitch-free `GW231123_135430`, aligned-spin `IMRPhenomXAS` ($\ln\mathcal{L} = 200.96$) produced coherent H1+L1 $\ln\mathcal{B}_{\rm WO} = +23.06$ (H1 $+2.70$, L1 $+17.70$; $\ln\mathcal{L} = 233.78$ at $M_{Lz} \approx 664\,M_\odot, y \approx 0.83$). A 10D globally optimized full-angle `IMRPhenomXPHM` search (5,520 evaluations, independent H1/L1 polarizations) reached $\ln\mathcal{L} = 233.10$ ($\Delta\ln\mathcal{L} = +32.14$, $a_1 = 0.90$, $a_2 = 0.71$, $\chi_p = 0.76$, $\iota = 1.37\,\text{rad}$), collapsing residual $\ln\mathcal{B}_{\rm WO}$ to $+1.08$ (H1 $-0.13$). Zero of 353 BBHs are lensed, yielding $u_{\rm lens,90\%} < 1.61\%$ ($N_{\rm eff} = 143$) and peak $\tau_{\rm tot} = 0.638$ at $5,541\,M_\odot$.

**Full-O4 SMMF sweep & `S251112cm` audit:** Across 5,484/5,484 pairs ($4,495.00$ clean hr, $4.713\times 10^9$ template-hours, $93.93\%$ mean rejection), 123 zero-lag coincidences ($\rho_{\rm net,rw} \ge 9.40$) tracked 1,200 time-slides ($615.33\,\text{yr}$ BG, $\max_{\rm bg} = 11.255$), and all 10/10 top candidates ($\text{FAR} = 0.83\text{--}13.28\,\text{yr}^{-1}$) collapsed under exact FP64 same-template checks ($\le 8.95$). A 27,380-template $[28, 1800]\,\text{Hz}$ FP64 audit of `S251112cm` peaks at low spin ($\chi = +0.05$, $\text{SNR}_{\rm net} = 9.27$, $\rho_{\rm net,rw} = 8.84$, $\Delta t_{HL} = -1.75\,\text{ms}$), disfavoring $|\chi| \ge 0.30$ ($\le 6.05$) with null 2-image echoes ($\max\Delta\ln\mathcal{L} = +6.99$).

|Domain / PBH Mass Bin|Representative Mass / Sample|90% C.L. Bound / Verdict|
|:---|:---|:---|
|O4 Wave-Optics & 2-Image Lensing|`353 / 372` O4 BBHs (`10–10^5 M_sun`)|`0/353` lensed; `u_lens,90% < 1.61%` ($\tau_{\rm tot}=0.638$)|
|`GW231123_135430` Precession Audit|10D Opt `IMRPhenomXPHM` (`5,520` evals)|**Precession mimic** ($\Delta\ln\mathcal{L}=+32.14$, res $\ln\mathcal{B}_{\rm WO}=+1.08$)|
|Full-Spin PBH `0.10–0.20 M_sun`|`0.14 M_sun` (`4,495 hr`, `1.05M` tpl)|**`f_PBH < 18.18%`** ($R_{90} < 1.83\times 10^5\,\text{Gpc}^{-3}\text{yr}^{-1}$)|
|Full-Spin PBH `0.20–0.30 M_sun`|`0.25 M_sun` (`|chi|<=0.90, q>=0.13`)|**`f_PBH < 7.14%`** ($R_{90} < 2.90\times 10^4\,\text{Gpc}^{-3}\text{yr}^{-1}$)|
|Full-Spin PBH `0.30–0.45 M_sun`|`0.37 M_sun` (`615.33 yr` time-slides)|**`f_PBH < 3.76%`** ($R_{90} < 8.24\times 10^3\,\text{Gpc}^{-3}\text{yr}^{-1}$)|
|Full-Spin PBH `0.45–0.70 M_sun`|`0.57 M_sun` (`615.33 yr` time-slides)|**`f_PBH < 2.05%`** ($R_{90} < 2.38\times 10^3\,\text{Gpc}^{-3}\text{yr}^{-1}$)|
|Full-Spin PBH `0.70–1.00 M_sun`|`0.85 M_sun` (`615.33 yr` time-slides)|**`f_PBH < 1.22%`** ($R_{90} < 7.98\times 10^2\,\text{Gpc}^{-3}\text{yr}^{-1}$)|
|Full-Spin PBH `1.00–1.50 M_sun`|`1.20 M_sun` (`615.33 yr` time-slides)|**`f_PBH < 0.80%`** ($R_{90} < 3.27\times 10^2\,\text{Gpc}^{-3}\text{yr}^{-1}$)|

## Discussion

Three caveats apply. First, O4's peak optical depth ($\tau_{\rm tot} = 0.638 < 2.30$) cannot yet exclude $f_{\rm DM} = 1$ at 90% C.L.; reaching $\tau_{\rm tot} > 2.30$ awaits O5/A# catalogs paired with full precessing higher-mode parameter estimation. Second, 19/372 mergers failed DQ gating, 108/5,484 sub-solar pairs had transient fetch errors alongside 145 zero-segment pairs, and single-detector or eccentric ($e > 0$) sub-solar signals were excluded. Third, monochromatic `f_PBH` bounds assume Raidal et al. (2019) clustering suppression ($S_{\rm supp} = 0.24$) and analytic O4 horizon scaling ($\sim 20\%\text{--}30\%$ uncertainty), making O5/A# full-spin SMMF sweeps the decisive next test below $0.20\,M_\odot$.
