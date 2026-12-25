---
id: ligo-o1-o4c-coherent-gw-echoes-and-antichirp-limits
name: "LIGO O1–O4c Coherent Post-Merger GW Echo Stack (231 BBHs) & 4,760-Hour Blind O4 Anti-Chirp Limits"
short_description: "231-BBH O1–O4c echo null (gamma_B < 0.558, >95% CL) + 4,760 hr blind O4 anti-chirp limits to 0.132 Gpc^-3 yr^-1"
subtitle: "228 Clean O1–O4c BBHs (|R_0| < 0.179, gamma_B < 0.558) · 4,760 hr O4a–O4c Anti-Chirps (107.4 yr BG, R_90 < 0.132 Gpc^-3 yr^-1)"
claim: "Across 231 public LIGO–Virgo O1–O4c binary black hole mergers (GWTC-1 through GWTC-6.0, including GW250114_082203; sum SNR_ring^2 = 14,909.5, a 5.37x ringdown-power gain over O1–O3), an exact Kerr Sasaki–Nakamura / Teukolsky post-merger echo search calibrated on real-noise injections (100.0% recovery at |R_0| = 0.40, 0.70) and acausal pre-merger mirror controls (vetoing 3 non-stationary events: GW231110_040320, GW250917_132154, GW241225_082815) finds no statistically significant echoes. The clean mirror-vetoed stack (N = 228) constrains near-horizon constant reflectivity to |R_0| < 0.1791 (90% CL; < 0.2063 at 95% CL) and Oshita–Wang–Afshordi Boltzmann reflectivity to gamma_B < 0.558 (90% CL; < 0.671 at 95% CL; P(gamma_B <= 1.0) = 99.64%), directly excluding the canonical quantum-horizon scale gamma_B = 1.0 at > 95% CL — a bound that persists without GW250114_082203 (N = 227: |R_0| < 0.2263, gamma_B < 0.632) and in the raw unfiltered stack (N = 231: |R_0| < 0.2262, gamma_B < 0.733). In parallel, a blind matched-filter search across 4,760.03 hr (0.54301 yr) of continuous public coincident O4a+O4b+O4c H1+L1 strain using 1,917 templates (1,679 time-reversed IMRPhenomXAS anti-chirps with df/dt < 0 and 238 Dent et al. 2021 wormhole throat-truncated bursts; 100% forward-BBH rejection across 9/9 loud mergers, 90–95% synthetic anti-chirp recovery) detects zero candidates above 200-slide empirical background (107.39 yr; 3,594 observed vs. 3,591.4 expected Family B1 triggers, 39 vs. 54.2 Family B2, 0 Dent doublets), setting 90% CL volumetric rate upper limits down to R_90 < 0.132 Gpc^-3 yr^-1 at 50+50 M_sun (0.357 at 30+30, 0.591 at 20+20, and 0.415 Gpc^-3 yr^-1 for Dent 20+60 M_sun bursts at f_throat = 110 Hz)."
claim_type: null-result
status: candidate
kind: gravitational-wave-search-and-audit
hunt: public-igwn-missed-bbh-mergers
uat:
  - "Gravitational wave astronomy"
  - "Black hole physics"
  - "Kerr black holes"
  - "Quantum gravity"
  - "Wormholes"
  - "LIGO"
moving: false
discoverer: "Brian Jordan (@bcjordan)"
discovered_date: "2026-12-23"
viewer: figure
images:
  figure: findings/assets/ligo-o1-o4c-coherent-gw-echoes-and-antichirp-limits/reflectivity_bounds.webp
  figure_caption: "Hierarchical O1–O4c post-merger gravitational-wave echo log-Bayes factor curves from exact Kerr Sasaki–Nakamura photon-sphere transfer functions. Left: near-horizon constant reflectivity |R_0| for the clean mirror-vetoed O1–O4c stack (N = 228, |R_0|_90 < 0.1791), top-30 loud-ringdown cohort (< 0.155), leave-GW250114-out stack (N = 227, < 0.2263), raw unfiltered stack (N = 231, < 0.2262), held-out O4c GWTC-6.0 (N = 51, < 0.3282), GW250114_082203 alone (< 0.2102), and pre-merger mirror control. Right: Oshita–Wang–Afshordi Boltzmann reflectivity scale gamma_B = T_QH / T_H, directly excluding canonical gamma_B = 1.0 (vertical dashed line) at > 95% CL across both clean N = 228 (gamma_B,90 < 0.558) and leave-GW250114-out N = 227 (gamma_B,90 < 0.632) cohorts."
  crosshair: false
  scale_label: "O1–O4c coherent Kerr-barrier echo stack (231 BBHs) and 4,760 hr O4a–O4c blind anti-chirp search"
  cutout_label: "Echo null controls and injections, 107.4 yr anti-chirp time-slide background, and calibrated volumetric rate upper limits"
  cutouts:
    - src: findings/assets/ligo-o1-o4c-coherent-gw-echoes-and-antichirp-limits/echo_controls_and_injections.webp
      label: "Echo validation: conditional off-source P-P uniformity (clean N = 228), on-source vs. acausal pre-merger mirror scatter separating 3 glitch-contaminated events, and real-noise synthetic echo injection recovery (100% at |R_0| = 0.40, 0.70 with unbiased MAP)"
    - src: findings/assets/ligo-o1-o4c-coherent-gw-echoes-and-antichirp-limits/antichirp_ifar_background.webp
      label: "Blind 4,760.03 hr O4a+O4b+O4c zero-lag cumulative coincident triggers vs. 200 unphysical H1–L1 time slides (107.39 yr background, 2-sigma Poisson band) for Family B1 time-reversed anti-chirps (left) and Family B2 Dent et al. throat bursts (right)"
    - src: findings/assets/ligo-o1-o4c-coherent-gw-echoes-and-antichirp-limits/antichirp_rate_limits.webp
      label: "Calibrated 90% CL volumetric rate upper limits R_90(M1, M2) across 7 time-reversed anti-chirp bins and 3 Dent et al. wormhole throat-burst bins, reaching 0.132 Gpc^-3 yr^-1 at 50+50 M_sun (conservative MC + 15% calibration vs. nominal)"
coords: null
identifiers:
  - "GW250114_082203"
  - "GW250207_115645"
  - "GW231110_040320"
  - "GW250917_132154"
  - "GW241225_082815"
summary_rows:
  - label: O1–O4c echo sample
    value: "231 BBHs · 5.37x O1–O3 ringdown power"
    dim: "GWTC-1 to GWTC-6.0 (sum SNR_ring^2 = 14,909.5); 100% inj recovery at |R_0| = 0.40, 0.70; 3 mirror-vetoed glitches"
  - label: clean echo bounds (N = 228)
    value: "|R_0| < 0.1791 · gamma_B < 0.558 (90% CL)"
    dim: "95% CL < 0.2063 / < 0.671; excludes canonical gamma_B = 1.0 at > 95% CL (P = 99.64%; N = 227 excl. GW250114: gamma_B < 0.632)"
  - label: raw & subset echo bounds
    value: "Raw N = 231: gamma_B < 0.733 · Top-30: < 0.545"
    dim: "Raw |R_0| < 0.2262 (p_hier = 0.179); GW250114 alone |R_0| < 0.2102, gamma_B < 0.983; O4c clean N = 51 |R_0| < 0.3282"
  - label: O4 blind anti-chirp sweep
    value: "4,760.03 hr (0.54301 yr) · 1,917 templates"
    dim: "O4a 2,009.39 + O4b 1,825.80 + O4c 924.83 hr H1+L1; 100% forward-BBH rejection (9/9); 90–95% anti-chirp inj recovery"
  - label: empirical time-slide null
    value: "3,594 vs. 3,591.4 expected (107.39 yr BG)"
    dim: "Family B2: 39 vs. 54.2; 0 Dent doublets; loudest B1 rho_hat = 9.62 (IFAR = 3.46 yr, p_trial = 0.145), spectrogram-vetoed"
  - label: anti-chirp R_90 (90% CL)
    value: "< 0.132 (50+50) to < 11.44 (10+10 M_sun)"
    dim: "Conservative Gpc^-3 yr^-1 (incl. MC + 15% cal): 30+30 < 0.357, 20+20 < 0.591, Dent 20+60 (110 Hz) < 0.415"
reproduce:
  command: "python3 findings/code/ligo-o1-o4c-coherent-gw-echoes-and-antichirp-limits/reproduce.py"
  files:
    - path: findings/code/ligo-o1-o4c-coherent-gw-echoes-and-antichirp-limits/reproduce.py
      label: "Pure-stdlib verification of the 231-BBH hierarchical echo posteriors, mirror vetoes, and calibrated O4 anti-chirp rate limits"
    - path: findings/code/ligo-o1-o4c-coherent-gw-echoes-and-antichirp-limits/summary.json
      label: "Master numerical summary of the O1–O4c echo stack and 4,760 hr O4a+O4b+O4c blind anti-chirp search"
    - path: findings/code/ligo-o1-o4c-coherent-gw-echoes-and-antichirp-limits/echo_o1_o4c_231_events.csv
      label: "Complete 231-event O1–O4c BBH echo catalog with remnant properties, ringdown SNR, on-source and pre-merger mirror log Bayes factors"
    - path: findings/code/ligo-o1-o4c-coherent-gw-echoes-and-antichirp-limits/echo_per_event_logB.json
      label: "Per-event constant-|R_0| and Boltzmann-gamma_B log-Bayes curves for exact hierarchical posterior reproduction"
    - path: findings/code/ligo-o1-o4c-coherent-gw-echoes-and-antichirp-limits/echo_cohort_bounds.csv
      label: "Hierarchical 90% and 95% CL reflectivity bounds across clean, leave-loudest-out, raw, top-30, and per-run cohorts"
    - path: findings/code/ligo-o1-o4c-coherent-gw-echoes-and-antichirp-limits/echo_injection_calibration.csv
      label: "Real-noise synthetic echo injection recovery across 58 loud BBHs x 200 hierarchical trials"
    - path: findings/code/ligo-o1-o4c-coherent-gw-echoes-and-antichirp-limits/antichirp_validation_and_injections.csv
      label: "O4 real-noise anti-chirp and Dent et al. throat-burst injection efficiencies, sensitive volumes, <VT>, and R_90/R_95 rate limits"
    - path: findings/code/ligo-o1-o4c-coherent-gw-echoes-and-antichirp-limits/antichirp_top_candidates.csv
      label: "Top 15 zero-lag Family B1 and Family B2 candidates with 200-slide empirical FAR/IFAR and whitened spectrogram vetting verdicts"
  repo: null
  data_inputs: "Public GWOSC O1, O2, O3a, O3b, O4a_4KHZ_R1, O4b_4KHZ_R1, and O4c_4KHZ_R1 4 kHz strain HDF5 archives and GWTC-1 through GWTC-6.0 event catalogs (244 eligible multi-detector BBHs; 4,220 coincident O4a–O4c CBC_CAT3 H1+L1 file pairs)."
credit:
  observed_by: "LIGO Scientific, Virgo, and KAGRA Collaborations (GWOSC O1–O4c public strain archives and GWTC-1 through GWTC-6.0 catalogs)"
  measured_by: "Brian Jordan (@bcjordan), with AI-assisted gravitational-wave matched-filter and Kerr-barrier analysis pipelines"
  found_by: "Brian Jordan (@bcjordan), with AI-assisted search and forensic verification"
data:
  survey: "Gravitational Wave Open Science Center (GWOSC)"
  release: "LIGO–Virgo–KAGRA O1–O4c 4 kHz strain archives and GWTC-1 through GWTC-6.0 catalogs"
  usage_rules: "Public GWOSC open gravitational-wave strain data (CC-BY-4.0); compact derived summary tables and diagnostic figures only."
known_check:
  date: "2026-12-23"
  sources:
    - "GWOSC Event Portals (GWTC-1, GWTC-2.1, GWTC-3, GWTC-4.0, GWTC-4.1, GWTC-5.0, GWTC-6.0; 495 unique events, 244 eligible multi-detector BBHs)"
    - "Boltzmann quantum-horizon reflectivity (Oshita, Wang & Afshordi 2020, arXiv:1905.00464) and LVK/O3 echo analyses (arXiv:2112.06861, Uchikata et al. 2023, arXiv:2309.01894)"
    - "Traversable-wormhole throat-crossing waveform phenomenology (Dent et al. 2021, arXiv:2007.09135)"
    - "Skydex repository deduplication audit across all existing gravitational-wave findings and pull requests (zero overlapping post-merger echo or anti-chirp studies)"
  result: "No prior O1–O4c coherent echo stack including GWTC-6.0 or blind matched-filter O4 anti-chirp search exists in skydex; both searches return calibrated null results consistent with classical general relativity."
reported_to: "not yet"
---

## Plain-language summary

Classical black holes absorb all infalling gravitational waves, whereas quantum-horizon models predict faint repeating post-merger "echoes," and time-reversed white-hole or traversable-wormhole encounters would produce descending-frequency "anti-chirps" ($df/dt < 0$). Using the full public LIGO–Virgo `O1–O4c` archive (`GWTC-1` through `GWTC-6.0`), we searched 231 binary black hole mergers for post-merger echoes and swept 4,760 continuous hours of `O4a+O4b+O4c` LIGO strain blindly for anti-chirps. Neither signal is detected: we exclude canonical Boltzmann quantum-horizon reflectivity ($\gamma_B = 1.0$) at greater than 95% credibility and set the first O4 matched-filter volumetric rate upper limits on astrophysical anti-chirps, down to $0.132\;\mathrm{Gpc}^{-3}\,\mathrm{yr}^{-1}$ for $50+50\,M_\odot$ systems.

## Introduction

Near-horizon quantum modifications to Kerr black holes can trap perturbations between the photon-sphere potential barrier and a partially reflective surface, generating post-merger echo trains governed by constant reflectivity $|\mathcal{R}_0|$ or the Oshita–Wang–Afshordi Boltzmann reflectivity $|\mathcal{R}(\omega)| = \exp(-|\omega - m\Omega_H| / (2\gamma_B T_{\rm QH}))$ (`arXiv:1905.00464`). Prior `O1–O3` bounds (LVK `arXiv:2112.06861`; Uchikata et al. 2023, `arXiv:2309.01894`) lacked the ringdown signal-to-noise ratio ($\mathrm{SNR}_{\rm ring}$) needed to decisively test canonical $\gamma_B = 1.0$. Meanwhile, time-reversed white-hole mergers and traversable-wormhole throat transits (Dent et al. 2021, `arXiv:2007.09135`) predict descending-frequency anti-chirps ($df/dt < 0$) that standard forward inspiral pipelines actively reject. The public `O4a+O4b+O4c` strain release and `GWTC-6.0` catalog — including the $\mathrm{SNR} \approx 78$ merger `GW250114_082203` — enable both tests at unprecedented sensitivity.

## Methods

**Coherent O1–O4c echo stack:** From 495 unique GWOSC catalog events (`GWTC-1` through `GWTC-6.0`), 244 multi-detector binary black holes (BBHs) were eligible and 231 passed data-quality and coherent ringdown SNR gates (13 skipped; $\sum \mathrm{SNR}_{\rm ring}^2 = 14{,}909.5$, a $5.37\times$ ringdown-power increase over `O1–O3`'s $2{,}777.1$ across 51 events and $8.77\times$ over `GW250114_082203` alone). We solved the exact $s=-2, l=2, m=2$ Kerr Sasaki–Nakamura radial ODE with Starobinsky–Teukolsky flux conversion (verified against Schwarzschild half-power reflection, Kerr $a=0.70$ QNM transition $|\mathcal{R}_{\rm BH}|^2 = 0.492$, and Kerr $a=0.90$ Teukolsky–Press superradiance $|\mathcal{R}_{\rm BH}|^2 = 1.0327$). Continuous strain was high-passed (6th-order 16 Hz zero-phase Butterworth) and whitened over a 16 s buffer before slicing to eliminate edge ringing, gated past the $(220)+(221)$ ringdown ($t_{\rm gate} \approx 12.5\tau_{220}$), coherently projected across `H1–L1–V1`, and calibrated per event with 1,000 local off-source windows plus a symmetric acausal pre-merger mirror window. Real-noise synthetic injections across 58 loud BBHs ($\times 200$ hierarchical realizations) achieved `100.0%` detection recovery ($\ln\mathcal{B} > 3$) at $|\mathcal{R}_0| = 0.40$ (median $\ln\mathcal{B} = +23.29$, unbiased MAP $0.40$, empirical 90% coverage $95.5\%$) and `100.0%` at $|\mathcal{R}_0| = 0.70$ ($\ln\mathcal{B} = +181.20$), plus $71.0\%$ at $\gamma_B = 1.0$ and $100.0\%$ at $\gamma_B = 2.0, 5.0$.

**Blind O4 anti-chirp sweep:** Across 4,220 coincident `H1`$\cap$`L1` `CBC_CAT3` file pairs (`O4a`: $2{,}009.39\;\mathrm{hr}$, `O4b`: $1{,}825.80\;\mathrm{hr}$, `O4c`: $924.83\;\mathrm{hr}$; total $4{,}760.03\;\mathrm{hr} = 0.54301\;\mathrm{yr}$; 13 download/DQ errors), we ran an FFT matched-filter bank of 1,917 templates: 1,679 Family B1 time-reversed `IMRPhenomXAS` anti-chirps ($M_c \in [3.85, 65]\,M_\odot$, $q \in [0.18, 1.0]$, $\chi_{\rm eff} \in [-0.6, +0.65]$) and 238 Family B2 Dent et al. throat-truncated bursts ($f_{\rm throat} \in \{110, 175, 260\}\;\mathrm{Hz}$), plus a paired forward-chirp–gap ($0.05\text{–}8.0\;\mathrm{s}$)–anti-chirp doublet search. Vetoes applied identically to injections, zero-lag, and 200 unphysical time slides ($107.39\;\mathrm{yr}$ exact segment-overlap background) required 16-band Allen $\chi^2_r \le 2.2$, chirp directionality $\rho_{\rm anti}/\rho_{\rm fwd} \ge 1.08$, low-frequency excess ratio $\le 4.0$, $\pm 15\;\mathrm{s}$ GWTC catalog masking, $|\Delta t_{HL}| \le 11\;\mathrm{ms}$, and $|\ln(M_{c,H1}/M_{c,L1})| \le 0.18$. In blind controls, forward mode recovered 8/9 loud O4 BBHs (`GW250114` catalog $78.6 \to 76.75$; `GW241127` fell outside a clean stride), while anti-chirp mode rejected **9/9 (`100.0%`)** with `max_leak_newsnr = 0.0`. Real-noise synthetic anti-chirp injections reached $90.0\%\text{–}95.0\%$ recovery at $\mathrm{SNR}_{\rm net} \ge 8.5$ ($94.3\%\text{–}97.2\%$ at $\ge 10$) in core stellar-mass and Dent throat bins (`10+10`, `20+20`, `5+50`, `Dent_10+30_f110`, `Dent_20+60_f110`).

## Results

**Post-merger echoes:** The acausal pre-merger mirror control flagged 3 glitch-contaminated events with $\ln\mathcal{B}_{\rm mir} \ge 3.5$ (`GW231110_040320`: on-source $+32.21$ vs. mirror $+40.61$; `GW250917_132154`: $+12.98$ vs. $+14.21$; `GW241225_082815`: $+6.77$ vs. $+3.59$). Removing them yields a clean `N = 228` stack ($\sum\mathrm{SNR}_{\rm ring}^2 = 14{,}750.2$) with $|\mathcal{R}_0| < 0.1791$ (90% CL; $< 0.2063$ at 95% CL; $\max\ln\mathcal{B} = 0.000$) and $\gamma_B < 0.558$ (90% CL; $< 0.671$ at 95% CL; $P(\gamma_B \le 1.0) = 99.64\%$), directly excluding canonical $\gamma_B = 1.0$ at $> 95\%$ CL. Excluding `GW250114_082203` (`N = 227`) preserves the exclusion ($\gamma_B < 0.632$, $P(\gamma_B \le 1.0) = 98.86\%$), as does the unfiltered universal-cavity stack (`N = 231`: $|\mathcal{R}_0| < 0.2262$, $\gamma_B < 0.733$, $p_{\rm hier} = 0.179$ / $0.289$).

|Echo Cohort|$N$|$\sum \mathrm{SNR}_{\rm ring}^2$|$|\mathcal{R}_0|_{90}$|$|\mathcal{R}_0|_{95}$|$\gamma_{B,90}$|$\gamma_{B,95}$|$\max\ln\mathcal{B}_{\rm const}$|
|:---|---:|---:|---:|---:|---:|---:|---:|
|**Clean `O1–O4c` (Mirror-Vetoed)**|`228`|`14,750.2`|**`0.1791`**|`0.2063`|**`0.558`**|`0.671`|`0.000`|
|Clean `O1–O4c` excl. `GW250114`|`227`|`13,050.3`|`0.2263`|`0.2527`|**`0.632`**|`0.770`|`0.000`|
|Raw Unfiltered `O1–O4c` (Univ.)|`231`|`14,909.5`|`0.2262`|`0.2400`|`0.733`|`0.773`|`+2.201`|
|Top-30 Loud-Ringdown (Univ.)|`30`|`7,516.8`|`0.1549`|`0.1753`|`0.545`|`0.592`|`+0.027`|
|`GW250114_082203` Alone|`1`|`1,699.9`|`0.2102`|`0.2402`|`0.983`|`1.149`|`0.000`|
|`O4c` Held-Out Clean (`GWTC-6.0`)|`51`|`2,882.7`|`0.3282`|`0.3744`|`1.274`|`1.488`|`+0.026`|
|`O1–O3` Baseline Only (Univ.)|`51`|`2,777.1`|`0.2814`|`0.3201`|`1.165`|`1.293`|`0.000`|

**Blind anti-chirp sweep:** Across $4{,}760.03\;\mathrm{hr}$ ($3.85\times 10^6$ H1 and $4.20\times 10^6$ L1 masked triggers), zero-lag post-veto coincidences matched 200-slide expectations: `3,594` vs. `3,591.4` for Family B1, `39` vs. `54.2` for Family B2, and `0` Dent doublets (background maxima $\hat{\rho}_{\rm net} = 13.942$ and $10.057$). The loudest Family B1 (`GPS 1399656757.764`, $\hat{\rho}_{\rm net} = 9.620$, $\mathrm{IFAR} = 3.464\;\mathrm{yr}$, $p_{\rm trial} = 0.145$) and Family B2 (`GPS 1370173393.727`, $\hat{\rho}_{\rm net} = 8.377$, $\mathrm{IFAR} = 0.274\;\mathrm{yr}$) triggers, along with the next 4 candidates, were inspected in whitened `H1+L1` spectrograms and confirmed as stationary noise or uncorrelated single-detector blips. Euclidean loudest-event volume scaling with conservative $1\sigma$ Monte Carlo plus 15% calibration marginalization yields the O4 rate limits below:

|Mass / Throat Bin|Family|Eff. ($\ge 8.5$)|$R_{\rm sens}$ [Mpc]|$\mathcal{R}_{90}^{\rm nom}$|$\mathcal{R}_{90}^{\rm cons}$ [$\mathrm{Gpc}^{-3}\,\mathrm{yr}^{-1}$]|$\mathcal{R}_{95}^{\rm cons}$|
|:---|:---|---:|---:|---:|---:|---:|
|`5 + 5 M_sun`|`B1_antichirp`|`62.5%`|`478.5`|`19.50`|**`33.56`**|`43.66`|
|`10 + 10 M_sun`|`B1_antichirp`|`95.0%`|`691.1`|`6.47`|**`11.44`**|`14.89`|
|`20 + 20 M_sun`|`B1_antichirp`|`92.5%`|`1,777.9`|`0.380`|**`0.591`**|`0.769`|
|`30 + 30 M_sun`|`B1_antichirp`|`75.0%`|`2,102.0`|`0.230`|**`0.357`**|`0.465`|
|`50 + 50 M_sun`|`B1_antichirp`|`60.0%`|`3,144.3`|`0.069`|**`0.132`**|`0.172`|
|`5 + 50 M_sun`|`B1_antichirp`|`90.0%`|`888.4`|`3.047`|**`4.813`**|`6.261`|
|`10 + 80 M_sun`|`B1_antichirp`|`67.5%`|`1,037.5`|`1.913`|**`3.052`**|`3.970`|
|`Dent 10+30 (110 Hz)`|`B2_dent_throat`|`90.0%`|`952.6`|`1.632`|**`2.473`**|`3.217`|
|`Dent 20+60 (110 Hz)`|`B2_dent_throat`|`92.5%`|`1,765.9`|`0.256`|**`0.415`**|`0.539`|
|`Dent 10+50 (175 Hz)`|`B2_dent_throat`|`85.0%`|`1,014.8`|`1.350`|**`2.168`**|`2.821`|

## Discussion

Three caveats bound these limits. First, echo constraints assume coherent $(2,2)$ Kerr photon-sphere reflection without stochastic inter-echo phase scrambling or strong nonlinear horizon dissipation, which could dilute coherent stacking. Second, the blind anti-chirp search covers aligned-spin `IMRPhenomXAS` time reversals ($M_c \in [3.85, 65]\,M_\odot$) and three Dent throat cutoffs during coincident `H1`$\cap$`L1` full lock; sub-solar, strongly eccentric, or single-detector descending bursts remain unconstrained. Third, at $20\text{–}50\,M_\odot$, anti-chirp rates are constrained to $\lesssim 0.13\text{–}0.59\;\mathrm{Gpc}^{-3}\,\mathrm{yr}^{-1}$ — roughly $40\times\text{–}180\times$ below the observed forward BBH merger rate ($\sim 24\;\mathrm{Gpc}^{-3}\,\mathrm{yr}^{-1}$), leaving `O5` ringdowns to probe $|\mathcal{R}_0| < 0.05$ and $\gamma_B < 0.25$.
