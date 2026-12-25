---
id: gw250114-o4-ergoregion-instability-spindown-search
name: "Directed O4 Archival Search for Ergoregion-Instability Post-Merger Spin-Down Tones in GW250114 and Seven Loudest BBH Remnants"
short_description: "O4 ergoregion spin-down search in GW250114 + 7 BBHs: excludes 300 s ECOs (98.4% CL) & 2.9 ks Planck ECOs (91.0% CL)"
subtitle: "GW250114 + 7 O4 BBHs · 8/8 merger controls · GW250114 E_rad < 3.14%–3.52% M_f c² · CL_s 98.4% (300 s) / 91.0% (2.9 ks)"
claim: "A pre-registered directed archival search of public LIGO O4a/O4b/O4c H1+L1 strain targeting GW250114_082203 (SNR 78.6, M_f,det = 68.1 M_sun, a_f = 0.68, D_L = 405 Mpc) and seven companion loudest/highest-spin O4 binary black hole remnants blindly recovers 8/8 merger positive controls (GW250114 H1-L1 CC = -467.5 sigma, dt_HL = +2.197 ms) and finds zero astrophysical falling-frequency (df/dt < 0) ergoregion-instability spin-down tones across immediate ([+2, +950 s]) and late re-locked ([+5600, +9440 s]) epochs after two independent forensic artifact audits. Real-noise synthetic Kerr spin-down injections establish the first single-remnant 90% CL exclusions below the 3.62% M_f c^2 perfect-reflector floor in GW250114 at tau = 30 s (E_rad < 3.14% M_f c^2, |R| < 0.99966) and tau = 3,000 s (h_0 = 4.84e-24, E_rad < 3.52% M_f c^2, |R| < 0.99973, directly probing Planck-scale compactness eps ~ 10^-40), while conservative 8-event CL_s synthesis excludes universal near-perfect-reflector remnants at 98.38% CL (f_ECO < 0.688) at 300 s, 96.63% CL (f_ECO < 0.800) at 900 s, 92.28% CL at 30 s, and 91.01% CL (f_ECO < 0.985) at 1,800–3,000 s."
claim_type: null-result
status: candidate
kind: gravitational-wave-search-and-audit
uat:
  - "Gravitational wave astronomy"
  - "Kerr black holes"
  - "Black hole physics"
  - "Wormholes"
  - "General relativity"
  - "LIGO"
moving: false
discoverer: "Brian Jordan (@bcjordan)"
discovered_date: "2026-12-22"
viewer: figure
images:
  figure: findings/assets/gw250114-o4-ergoregion-instability-spindown-search/figure.webp
  figure_caption: "(a) Per-event isotropic 90% CL strain upper limits h_0^{90%}(tau) across GW250114 and 7 O4 BBH remnants vs. the GW250114 3.62% M_f c^2 perfect-reflector prediction. (b) Excluded horizonless ECO / wormhole compactness vs. surface absorption (1 - |R|) space showing direct Planck-scale exclusion (eps ~ 10^-40) and 8-event CL_s bounds."
  crosshair: false
  scale_label: "LIGO O4a/O4b/O4c directed post-merger ergoregion-instability search (GW250114 + 7 BBH remnants)"
  cutout_label: "GW250114 merger control & spectrogram, forensic audits, and real-noise injection energy limits"
  cutouts:
    - src: findings/assets/gw250114-o4-ergoregion-instability-spindown-search/fig1_gw250114_merger_spectrogram.webp
      label: "GW250114 blind merger positive control (CC = -467.5 sigma, dt = +2.20 ms), pre-merger O4b ASD with frozen notches, and post-merger H1-L1 cross-power spectrogram"
    - src: findings/assets/gw250114-o4-ergoregion-instability-spindown-search/fig2_gw250114_nulls_forensics.webp
      label: "GW250114 multi-epoch Radon/Viterbi nulls, off-source background distributions, and both forensic vetoes (+3.75% L1 relock ASD drift & 16 s Viterbi noise fluctuation)"
    - src: findings/assets/gw250114-o4-ergoregion-instability-spindown-search/fig3_gw250114_injections_energy_limits.webp
      label: "GW250114 real-noise Kerr spin-down injection recovery curves and isotropic/face-on 90% CL E_rad / M_f c^2 limits crossing the 3.62% perfect-reflector floor at 30 s and 3,000 s"
identifiers:
  - "GW250114_082203"
  - "GW240920_124024"
  - "GW231226_101520"
  - "GW240621_195059"
  - "GW240615_113620"
  - "GW250331_013448"
  - "GW250813_021200"
  - "GW231028_153006"
summary_rows:
  - label: targets searched
    value: "8 O4 BBH remnants"
    dim: "GW250114 (SNR 78.6) + 7 O4a/O4b/O4c companions"
  - label: pre-registered SHA-256
    value: "2cc2b9f9cd1f4a8f…"
    dim: "Full manifest digest verified in reproduce.py"
  - label: positive controls
    value: "8 / 8 (100%)"
    dim: "GW250114 H1-L1 CC = -467.5σ, Δt = +2.197 ms"
  - label: GW250114 90% CL bounds
    value: "3.14% (30 s) · 3.52% (3,000 s)"
    dim: "Below 3.62% M_f c² floor · |R| < 0.99966–0.99973"
  - label: 8-event CL_s exclusion
    value: "98.38% CL (300 s)"
    dim: "96.63% (900 s) · 92.28% (30 s) · 91.01% (1.8–3 ks)"
  - label: population limit
    value: "f_ECO < 0.688 (90% CL)"
    dim: "At τ = 300 s (0.800 at 900 s; 0.985 at 1.8–3 ks)"
reproduce:
  command: "python3 findings/code/gw250114-o4-ergoregion-instability-spindown-search/reproduce.py"
  files:
    - path: findings/code/gw250114-o4-ergoregion-instability-spindown-search/reproduce.py
      label: Pure-stdlib zero-network verification script recomputing Kerr Z_22 physics, bounds, and CL_s exclusions
    - path: findings/code/gw250114-o4-ergoregion-instability-spindown-search/o4_ergoregion_summary_table.csv
      label: Compact 8-event O4 master table (controls, Radon/Viterbi nulls, h_0^{90%}, and E_rad^{90%})
    - path: findings/code/gw250114-o4-ergoregion-instability-spindown-search/o4_ergoregion_all_events_summary.json
      label: Complete 8-event summary, injection efficiency curves, and strict CL_s population bounds
    - path: findings/code/gw250114-o4-ergoregion-instability-spindown-search/gw250114_epochs_and_forensics.json
      label: GW250114 lock coverage, all-epoch statistics, swap controls, and both forensic artifact audits
  repo: null
  data_inputs: "Public GWOSC v2 O4a_4KHZ_R1, O4b_4KHZ_R1, and O4c_4KHZ_R1 LIGO H1+L1 open 4 kHz strain HDF5 files; GWTC-4.0, GWTC-5.0, and GWTC-6.0 remnant parameters (pre-registered manifest SHA-256: 2cc2b9f9cd1f4a8faa80d8e405225f544e9142565952439d58a8c55b5ba69db1)."
credit:
  observed_by: "LIGO Scientific Collaboration, Virgo Collaboration, and KAGRA Collaboration (GWOSC O4a/O4b/O4c Open Data)"
  measured_by: "Brian Jordan (@bcjordan)"
data:
  survey: "LIGO O4a/O4b/O4c (GWOSC 4 kHz R1)"
  release: "GWOSC v2 O4a_4KHZ_R1, O4b_4KHZ_R1, and O4c_4KHZ_R1 Open Strain & GWTC-4.0/5.0/6.0"
  usage_rules: "Public GWOSC CC-BY-4.0 open gravitational-wave strain data; derived upper limits and diagnostics freely shareable."
known_check:
  date: "2026-12-22"
  sources:
    - "Skydex internal catalog and PR archive (0 prior GW250114 post-merger or ergoregion-instability spin-down searches)"
    - "GWOSC v2 event catalogs (GWTC-4.0, GWTC-5.0, GWTC-6.0) and LVK GW250114 discovery/remnant parameters"
    - "Ergoregion-instability theory literature (Friedman 1978; Cardoso et al. 2008; Maggio et al. 2017, 2019; Barausse et al. 2018)"
  result: "First directed archival search for falling-frequency (df/dt < 0) ergoregion-instability post-merger spin-down tones in GW250114 and seven companion O4 BBH remnants; null detection yielding direct single-remnant and 8-event population limits on near-perfect-reflector horizonless compact objects."
reported_to: "not yet"
---

> [!IMPORTANT]
> **Erratum (2026-12-23):** Surgical headline alignment only (all underlying data, physics, tables, and `reproduce.py` checks are unchanged). The original `short_description` stated "excludes Planck reflectors at 98.4% CL"; per the Introduction and `CL_s` table below, Planck-scale reflectors ($\epsilon \sim 10^{-40}$, $\tau_{\rm spin} \approx 2.9\times 10^3\,\mathrm{s}$) are excluded at **`91.01% CL`** (`f_ECO < 0.985`), whereas **`98.38% CL`** (`f_ECO < 0.688`) applies to the $\tau_{\rm spin} = 300\,\mathrm{s}$ macroscopic-reflector bin (best of 5 tested timescales; `100 s` gives `85.88% CL`).

## Plain-language summary

If a spinning binary black hole merger leaves behind a horizonless exotic compact object or traversable wormhole with a nearly reflective surface rather than an event horizon, the ergoregion instability forces the remnant to shed spin via a slowly falling-frequency gravitational-wave tone lasting tens to thousands of seconds. Searching public LIGO O4 strain after GW250114—the loudest binary black hole merger ever observed—and seven companion O4 mergers, we recover all eight mergers blindly, find zero post-merger spin-down tones after resolving two artifacts, and exclude universal near-perfect reflectors at `91.0% CL` for Planck-scale reflectors ($\tau_{\rm spin} \approx 2.9\text{ ks}$) and up to `98.4% CL` for $\tau_{\rm spin} = 300\text{ s}$ macroscopic reflectors (best of five tested timescales).

## Introduction

A spinning horizonless Exotic Compact Object (ECO) or traversable wormhole with surface reflectivity $|\mathcal{R}| \to 1$ at $r_0 = r_+(1+\epsilon)$ harbors an ergoregion without an absorbing horizon and is linearly unstable to superradiant amplification (Friedman 1978; Cardoso et al. 2008; Maggio et al. 2017, 2019; Barausse et al. 2018). Rather than fading within milliseconds like a Kerr ringdown, the instability drives a quasi-monochromatic falling-frequency ($\dot{f}<0$) $\ell=m=2$ tone tracking $f(t)\lesssim 2\Omega_H(M_f,a(t))/(2\pi)$, radiating $\Delta E_{\rm rad}/M_f c^2 = 2.2\%\text{–}9.6\%$ as spin drops from $a_f$ toward $a_{\rm crit}\approx 0.50$. The LVK O4b discovery of `GW250114_082203` (SNR `78.6`, $M_{f,\rm det}=68.1\,M_\odot$, $a_f=0.68\pm0.01$, $D_L=405\,\mathrm{Mpc}$) provides an ideal probe: a Planck-scale reflector ($\epsilon\sim\ell_{\rm Pl}/r_+\sim10^{-40}$) grows on $\tau_{\rm inst}\approx114\,\mathrm{s}$ ($Z_{22,\max}=2.57\times10^{-3}$, $|\mathcal{R}|_{\rm crit}=0.99872$) and radiates `3.62%` of $M_f c^2$ over $\tau_{\rm spin}\approx25\tau_{\rm inst}\approx2.9\times10^3\,\mathrm{s}$ from `186.2 Hz` to `127.1 Hz`.

## Methods

Before downloading any GWOSC `O4a`/`O4b`/`O4c` `4KHZ_R1` strain, we froze all targets, bands, notches, statistics, controls, and injection grids in a pre-registered manifest (`2cc2b9f9cd1f4a8faa80d8e405225f544e9142565952439d58a8c55b5ba69db1`). Our sample targets `GW250114_082203` plus seven loudest, highest-$M_f/D_L$, or highest-spin O4 remnants (including ultra-high-spin `GW231028_153006`, $a_f\approx0.85$). Because both `H1` and `L1` dropped lock `958–968 s` after `GW250114` and re-locked at `t_0+5,567 s` for `>10,800 s`, we searched **both** immediate `[+2, +950 s]` and late re-locked `[+5600, +9440 s]` epochs, while the seven companions provide uninterrupted `[+2, +2030..+3600 s]` coverage.

Search bands span $[0.85 f_{\rm SR}(0.40), 1.12 f_{\rm SR}(a_f)]$ clamped to `[32, 450] Hz` (`[84.2, 208.5] Hz` for `GW250114`), with pre-merger-only notches for mains (`±1.0 Hz`), O4 calibration lines (`±0.5 Hz`), and $>6\times$ local-median PSD lines (`3.3%` masked on `GW250114`). On 50%-overlapping Tukey ($\alpha=0.25$) SFTs matched to chirp coherence ($T_{\rm coh}=4\,\mathrm{s}$ for $\tau\in[30,900]\,\mathrm{s}$; $16\,\mathrm{s}$ for $[1800,3600]\,\mathrm{s}$; plus $64\,\mathrm{s}$), we form the delay-aligned whitened `H1–L1` cross-power spectrogram $C_{HL}=\tilde{X}_H\tilde{X}_L^* e^{+i2\pi f\Delta t_{HL}}$ with $6\sigma$ Huber clipping and local per-SFT median normalization, evaluating coherent linear falling-track Radon ($\dot{f}<0,\Delta f\ge10\,\mathrm{Hz}$) and 8-phase monotonic Viterbi ($\dot{f}\le0$) statistics against pre-merger/in-epoch time-slides (`24–32` trials), band-swap tests, and real-noise isotropic Kerr spin-down injections.

## Results

![GW250114 blind merger recovery, pre-merger O4b sensitivity, and post-merger H1-L1 cross-power spectrogram](findings/assets/gw250114-o4-ergoregion-instability-spindown-search/fig1_gw250114_merger_spectrogram.webp)

**Blind Positive Controls (`8/8`, `100%`):** Every target BBH merger was blindly recovered in whitened `H1+L1` strain at $t=t_0$ ($|\Delta t_{HL}|\le8.30\,\mathrm{ms}$); `GW250114` yielded `H1=22.1σ`, `L1=23.5σ`, **`CC = -467.5σ`**, and **$\Delta t_{HL}=+2.197\,\mathrm{ms}$**.

![GW250114 null distributions and both forensic artifact audits](findings/assets/gw250114-o4-ergoregion-instability-spindown-search/fig2_gw250114_nulls_forensics.webp)

**Null Detection & Forensic Audits:** Zero falling-frequency tones survive across all epochs and controls. Two `GW250114` excursions were audited and vetoed: (1) raw `Z=+3.88/+4.75` excess in late `T_coh=64 s` (`[+5600,+9440 s]`) traced to a **`+3.75%` post-relock `L1` ASD drift** (`H1=0.9946×, L1=1.0375×`), vanishing in-epoch (`Viterbi Z=-0.54, p=0.60`) and under local-PSD normalization (`Radon Z=-1.20, Viterbi Z=-1.39, p=0.96`); (2) an immediate `T_coh=16 s` Viterbi peak (`13.006`, `175.1→134.6 Hz`, `0/300` null, $p_{\rm global}\approx0.15\text{–}0.20$) collapsed along its smooth track (`|Z_coh|=0.57–0.80`), selected orthogonal antenna phase (`4.63 rad ≈ 3π/2` vs. merger `π`, `Z(π)=+0.32`), showed pure noise single-detector power (`H1=1.021, L1=0.973`) and null Radon (`Z=+0.58`), and vanished when 50% SFT overlap was removed.

![GW250114 calibrated real-noise injection recovery and radiated-energy limits](findings/assets/gw250114-o4-ergoregion-instability-spindown-search/fig3_gw250114_injections_energy_limits.webp)

**Single-Remnant & Multi-Event Bounds:** On `GW250114`, isotropic 90% CL limits cross below the `3.62% M_f c^2` perfect-reflector floor at **$\tau=30\,\mathrm{s}$** ($h_0=4.58\times10^{-23}$, **$E_{\rm rad}=3.14\%$**, **`|R|<0.99966`**) and **$\tau=3,000\,\mathrm{s}$** ($h_0=4.84\times10^{-24}$, **$E_{\rm rad}=3.52\%$**, **`|R|<0.99973`**), reaching `87.5%` efficiency at `3.62%` for `300–900 s` (`8.19%` iso / `3.28%` face-on at `900 s`).

|Event|Run|SNR|$M_{f,\rm det}$|$D_L$ (Mpc)|$a_f$|CC ($\Delta t_{HL}$)|4s/16s Radon $Z$|$h_0^{90\%}$ (300s / long)|Best $E_{\rm rad}^{90\%}$ (Pred.)|
|:---|:---|---:|---:|---:|---:|---:|---:|---:|---:|
|`GW250114_082203`|O4b|78.6|68.1|405|0.68|`-467.5σ` (`+2.20ms`)|`+1.34`/`+1.84`|`3.33e-23`/`4.84e-24`(3ks)|**3.14%@30s / 3.52%@3ks** (3.62%)|
|`GW240920_124024`|O4b|37.4|79.4|1090|0.66|`-105.4σ` (`+3.66ms`)|`+2.09`/`-1.57`|`2.07e-23`/`5.63e-24`(1.8ks)|`12.50%`@1.8ks (3.12%)|
|`GW231226_101520`|O4a|34.7|88.1|1180|0.64|`-88.7σ` (`-4.15ms`)|`-1.45`/`-0.14`|`2.11e-23`/`7.07e-24`(3ks)|`19.49%`@900s (2.65%)|
|`GW240621_195059`|O4b|28.2|77.4|1210|0.68|`-58.0σ` (`-6.35ms`)|`+1.31`/`+0.73`|`2.14e-23`/`7.71e-24`(1.8ks)|`32.62%`@1.8ks (3.62%)|
|`GW240615_113620`|O4b|26.4|74.6|1560|0.64|`-52.7σ` (`+2.20ms`)|`-2.13`/`+1.68`|`1.73e-23`/`4.50e-24`(3ks)|`31.26%`@3ks (2.65%)|
|`GW250331_013448`|O4c|24.4|47.6|650|0.70|`-25.5σ` (`-8.30ms`)|`+0.90`/`-0.27`|`2.17e-23`/`8.86e-24`(1.8ks)|`16.62%`@100s (4.16%)|
|`GW250813_021200`|O4c|21.8|68.5|680|0.62|`-32.6σ` (`-6.59ms`)|`-0.31`/`-0.27`|`1.05e-23`/`7.85e-24`(3ks)|`4.02%`@100–300s (2.21%)|
|`GW231028_153006`|O4a|22.4|241.9|4200|0.85|`-34.5σ` (`-5.13ms`)|`-1.00`/`+0.79`|`1.76e-23`/`1.31e-23`(3ks)|`17.40%`@300s (9.55%)|

Combining all eight remnants via conservative `CL_s` net efficiencies ($\epsilon_i^{\rm CL_s}=\max[0,(\epsilon_i-\alpha_i)/(1-\alpha_i)]$, $\alpha_i\ge0.19$) excludes universal near-perfect-reflector remnants ($f_{\rm ECO}=1$):

|$\tau_{\rm spin}$|$N$|$P_{\rm null}^{\rm CL_s}(f_{\rm ECO}=1)$|Strict `CL_s` Exclusion|$f_{\rm ECO}^{90\%}$|
|:---|---:|---:|---:|---:|
|**30 s**|1 (`GW250114`)|0.0772|**92.28% CL**|**< 0.975**|
|100 s|8|0.1412|85.88% CL|< 1.000|
|**300 s**|8|**0.0162**|**98.38% CL**|**< 0.688**|
|**900 s**|8|**0.0337**|**96.63% CL**|**< 0.800**|
|**1,800–3,000 s**|8|**0.0899**|**91.01% CL**|**< 0.985**|

## Discussion

These bounds directly exclude the predicted spin-down regime of Planck-scale reflectors ($\epsilon\sim10^{-40}$, $\tau_{\rm spin}\approx2.9\times10^3\,\mathrm{s}$ in `GW250114`) and macroscopic ultra-compact wormholes ($\epsilon\sim10^{-10}\text{–}10^{-2}$, $\tau_{\rm spin}\sim30\text{–}1,000\,\mathrm{s}$). Three physical caveats bound the claim: (1) consistent with Maggio et al. (2019), `~0.26%–0.30%` surface absorption ($1-|\mathcal{R}|\gtrsim1.3\times10^{-3}$ at $a_f=0.68$) stabilizes the ergoregion, restricting exclusion to near-perfect reflectors rather than moderately dissipative ECOs or Kerr black holes; (2) our sensitivity spans `30–3,000 s`, leaving fine-tuned slower tracks ($\tau_{\rm spin}>4,000\,\mathrm{s}$) for multi-day continuous-wave searches; and (3) non-gravitational dissipation weakens strain bounds by $\sqrt{f_{\rm GW}}$. The `GW250114` `[+958, +5567 s]` lock gap is left out by necessity and bridged by the seven uninterrupted companions. Multi-detector O5 searches of high-spin ($a_f\gtrsim0.85$) nearby mergers extending to $10^5\,\mathrm{s}$ provide the decisive next test.
