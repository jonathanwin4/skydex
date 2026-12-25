---
id: gaia-dr4-epoch-astrometry-rv-wide-binary-mond-verdict
name: "Gaia DR4 66-Month Epoch-Astrometry and Epoch-RV Wide-Binary Gravity Verdict (Newton vs. MOND)"
short_description: "Gaia DR4 66-month epoch data remove 42% hidden triples in wide binaries, disfavoring MOND; Newton <150 pc"
subtitle: "49,394 all-sky pairs · 10,737 DR4 66-mo clean (7,909 triples removed) · g_N < a_0: γ_g = 1.1024 ± 0.0228 (−2.46σ vs AQUAL)"
claim: "Using 100% of ESA Gaia DR4 GaiaSource Parquet files (2,813 files; 1,425,432 stars at G < 16, d < 250 pc) joined directly to 66-month EpochAstrometryGoldenSample (55,561 stars fitted with 5p/7p/9p/scan-angle models) and RvsEpochParametersSingle (98,427 stars), pre-registered blinded cuts remove 7,909 of 18,646 (42.4%) DR3-like RUWE-surviving hidden triples and drop the deep-MOND (g_N < a_0 = 1.2e-10 m/s^2, N = 1,273) gravity boost by Delta gamma_g = -0.0490 from 1.1514 +/- 0.0191 to 1.1024 +/- 0.0228 (-2.46 sigma below AQUAL MOND 1.1585, +4.49 sigma above Newton). Exploratory post-unblinding diagnostics show that excluding the flat 6.52% unbound/flyby tail (v_tilde < 1.2, N = 1,190) lowers gamma_g to 1.0611 +/- 0.0183 (-5.32 sigma below AQUAL MOND), while splitting by distance collapses the Local Bubble (d < 150 pc) to pure Newtonian gravity (1.0201 +/- 0.0574 full; 0.9917 +/- 0.0441 bound core, -0.19 sigma vs Newton, -3.78 sigma below AQUAL MOND) versus elevated outer-shell pairs (150-250 pc: 1.1109 +/- 0.0247), diagnosing unresolved 15-60 AU hierarchical triples and flybys rather than modified gravity."
claim_type: archival survey
status: candidate
kind: wide-binary-gravity-test
uat:
  - "Wide binary stars"
  - "Modified Newtonian dynamics"
  - "General relativity"
  - "Astrometry"
moving: false
discoverer: "Brian Jordan (@bcjordan)"
discovered_date: "2026-12-22"
viewer: figure
images:
  figure: findings/assets/gaia-dr4-epoch-astrometry-rv-wide-binary-mond-verdict/fig1_gravity_verdict.webp
  figure_caption: "Gaia DR4 66-month epoch-astrometry + epoch-RV wide-binary gravity boost gamma_g vs projected separation s (left) and Newtonian acceleration g_N/a_0 (right) for 10,737 triple-cleaned pairs vs 18,646 DR3-like pairs, Newtonian gravity, and AQUAL MOND (e_N = 1.8)."
  crosshair: false
  scale_label: "All-sky Gaia DR4 wide binaries (d < 250 pc, s = 200-30,000 AU)"
  cutout_label: "Separation & acceleration gravity verdict, velocity distributions & triple-rejection gate, and distance/tail forensics"
  cutouts:
    - src: findings/assets/gaia-dr4-epoch-astrometry-rv-wide-binary-mond-verdict/fig1_gravity_verdict.webp
      label: "Primary frozen verdict: gamma_g(s) and gamma_g(g_N/a_0) for DR4 66-mo clean (N=10,737) vs DR3-like RUWE-only (N=18,646)"
    - src: findings/assets/gaia-dr4-epoch-astrometry-rv-wide-binary-mond-verdict/fig2_vtilde_distributions_and_triple_gate.webp
      label: "Normalized sky-velocity distributions showing the 6.52% high-v_tilde tail (left) and 100.0% synthetic triple rejection gate (right)"
    - src: findings/assets/gaia-dr4-epoch-astrometry-rv-wide-binary-mond-verdict/fig3_robustness_and_distance_forensics.webp
      label: "Systematics grid & exploratory post-unblinding bound-core (v_tilde < 1.2) and Local-Bubble (d < 150 pc) distance forensics"
coords: null
identifiers:
  - "ESA Gaia DR4 All-Sky GaiaSource Parquet Archive (2,813 Files)"
  - "ESA Gaia DR4 EpochAstrometryGoldenSample (55,561 Wide-Binary Component Stars)"
  - "ESA Gaia DR4 RvsEpochParametersSingle (98,427 Wide-Binary Component Stars)"
summary_rows:
  - label: Blinded Gates (200-1k AU)
    value: "100.0% triple rej. · γ_g = 1.0089 ± 0.0145"
    dim: "2,000 injected mimics on real DR4 transits; N = 3,191 Newtonian control"
  - label: Hidden Triples Removed
    value: "7,909 / 18,646 (42.4%)"
    dim: "66-mo 5p/7p/9p epoch astrometry + epoch RV + NSS/SB2/EB vetoes"
  - label: Deep MOND (Frozen Primary)
    value: "γ_g = 1.1024 ± 0.0228"
    dim: "g_N < a_0 (N = 1,273): Δγ_g = −0.0490 vs DR3-like; −2.46σ AQUAL, +4.49σ Newton"
  - label: Bound Core (Post-Unblinding)
    value: "γ_g = 1.0611 ± 0.0183"
    dim: "ṽ < 1.2 (N = 1,190, excluding 6.52% flat tail); −5.32σ below AQUAL MOND"
  - label: Local Bubble <150 pc (Explor.)
    value: "1.0201 ± 0.0574 (Core: 0.9917 ± 0.0441)"
    dim: "N = 350 / 331 (−0.19σ vs Newton, −3.78σ AQUAL) vs 150-250 pc: 1.1109 ± 0.0247"
reproduce:
  command: "python3 findings/code/gaia-dr4-epoch-astrometry-rv-wide-binary-mond-verdict/reproduce.py"
  files:
    - path: findings/code/gaia-dr4-epoch-astrometry-rv-wide-binary-mond-verdict/reproduce.py
      label: Lock verification, summary consistency, AQUAL MOND curve, 3D Newtonian MC & Figure 3 builder
    - path: findings/code/gaia-dr4-epoch-astrometry-rv-wide-binary-mond-verdict/frozen_cuts.json
      label: Exact pre-registered selection cuts frozen before unblinding s > 1,000 AU
    - path: findings/code/gaia-dr4-epoch-astrometry-rv-wide-binary-mond-verdict/blinded_gates_report.json
      label: Blinded Gate 1 (2,000 synthetic triples), Gate 2 (200-1,000 AU control) & catalog provenance
    - path: findings/code/gaia-dr4-epoch-astrometry-rv-wide-binary-mond-verdict/unblinded_mond_verdict.json
      label: Unblinded separation/acceleration bins, robustness grid & post-unblinding diagnostics
    - path: findings/code/gaia-dr4-epoch-astrometry-rv-wide-binary-mond-verdict/separation_bins_dr4.csv
      label: DR4 66-month clean separation bins (200-30,000 AU)
    - path: findings/code/gaia-dr4-epoch-astrometry-rv-wide-binary-mond-verdict/acceleration_bins_dr4.csv
      label: DR4 66-month clean Newtonian internal acceleration bins (g_N / a_0)
  repo: null
  data_inputs: "Public ESA Gaia DR4 bulk Parquet CDN (2,813 GaiaSource files, 11,830 EpochAstrometryGoldenSample files, RvsEpochParametersSingle, RvsEpochParametersDouble) and ESA Gaia DR4 TAP (nss_two_body_orbit, nss_acceleration_astro, vari_eclipsing_binary)."
credit:
  observed_by: "ESA Gaia Mission / Gaia Data Processing and Analysis Consortium (DPAC)"
  measured_by: "Brian Jordan (@bcjordan)"
  found_by: "Brian Jordan (@bcjordan)"
data:
  survey: "ESA Gaia"
  release: "Gaia Data Release 4 (DR4, 66-month epoch astrometry and epoch RVS)"
  usage_rules: "Public ESA Gaia Archive data (CC BY-SA 3.0 IGO); only compact derived tables and compressed diagnostic figures are committed."
known_check:
  date: "2026-12-22"
  sources:
    - "Chae (2023, 2024) & Hernandez (2023) Gaia DR3 wide-binary MOND claims"
    - "Banik et al. (2024) & Pittordis & Sutherland (2023) Gaia DR3 Newtonian wide-binary tests"
    - "Skydex catalog-level Gaia DR4 wide-binary entries (gaia-mond-wide-binaries; gaia-dr4-12table-wide-binary-mond-test)"
  result: "Distinct and complementary: whereas prior DR3 studies lacked 66-month epoch time series and parallel DR4 catalog studies filtered via published NSS summary tables, this study performs direct 66-month epoch-level 5p/7p/9p/scan-angle astrometric and epoch-RV time-series modeling across 100% of all-sky GaiaSource files under cryptographically locked blinded kill-gates, and isolates the residual outer-shell excess to unresolved 15-60 AU hierarchical triples and flybys via distance and velocity-tail forensics."
reported_to: "not yet"
---

## Plain-language summary
Pairs of widely separated stars test whether gravity departs from Newton and Einstein at ultra-low accelerations, or whether apparent speed boosts are caused by unseen third stars orbiting inside the pair. Using the full 66-month individual-transit astrometry and radial-velocity time series from Gaia DR4, we remove 42.4% of pairs as hidden triples, disfavor full AQUAL MOND, and find that nearby wide binaries within 150 parsecs follow pure Newtonian gravity once high-speed flyby tails are accounted for.

## Introduction
Wide stellar binaries at separations $s \gtrsim 5{,}000\text{ AU}$ probe internal accelerations below the MOND scale $a_0 = 1.2 \times 10^{-10}\text{ m s}^{-2}$, where AQUAL MOND with the Galactic External Field Effect ($e_N = 1.8$) predicts a $\sim 16\text{--}18\%$ boost in sky-projected velocity. Gaia DR3 analyses reached conflicting conclusions because `RUWE`-only filtering cannot directly detect many unresolved inner hierarchical triples whose orbital wobble mimics a gravitational boost.

## Methods
We streamed all `2,813` all-sky ESA Gaia DR4 `GaiaSource` Parquet files (`1,425,432` stars with $G < 16$, $d < 250\text{ pc}$, $\varpi/\sigma_\varpi > 15$) to build `49,394` isolated non-cluster wide binaries ($s = 200\text{--}30{,}000\text{ AU}$; `0.43%` RA-shifted chance-alignment background). Component stars were joined to `98,427` `RvsEpochParametersSingle` RV series, `55,561` `EpochAstrometryGoldenSample` transit series (fitted directly with 5-parameter, 7-parameter acceleration, 9-parameter jerk, and scan-angle models), plus all-sky `RvsEpochParametersDouble`, `nss_two_body_orbit`, `nss_acceleration_astro`, and `vari_eclipsing_binary` vetoes.

All selection cuts and the 3D Newtonian forward model ($p(a) \propto a^{-1.6}$, $\alpha_e = 0.85$, Pecaut & Mamajek / Mann main-sequence masses) were calibrated and cryptographically locked exclusively on the Newtonian control regime ($s = 200\text{--}1{,}000\text{ AU}$) before unblinding $s > 1{,}000\text{ AU}$. Both blinded kill-gates passed: `100.0%` rejection of `2,000` synthetic MOND-mimicking inner hierarchical triples ($\Delta v_{\rm PM} \ge 0.15\text{ km s}^{-1}$) injected onto real DR4 transits (`>= 90%` required; `100.0%` astrometry alone, `50.3%` RV alone), and Newtonian control calibration $\gamma_g = 1.0089 \pm 0.0145$ across $N = 3{,}191$ clean pairs ($|\gamma_g - 1.00| < 0.025$ required; vs. `1.0372` for DR3-like `RUWE`-only).

## Results
Unblinding the full `200–30,000 AU` sample shows that 66-month epoch astrometry and epoch RVs directly remove **`7,909 / 18,646` (`42.4%`)** hidden triples surviving standard DR3-like `RUWE < 1.25` cuts (`10,737` clean pairs retained). In the deep-MOND regime ($g_N < a_0$, median $s = 13.2\text{ kAU}$, $g_N/a_0 = 0.38$), DR3-like `RUWE`-only selection reproduces an apparent MOND signal ($\gamma_g = 1.1514 \pm 0.0191$, $N = 1{,}948$), whereas **DR4 66-month epoch-cleaned pairs drop by $\Delta\gamma_g = -0.0490$ to $\gamma_g = 1.1024 \pm 0.0228$ ($N = 1{,}273$)**—sitting **`-2.46σ` below AQUAL MOND (`1.1585`)** and `+4.49σ` above Newton (`1.000`).

| Regime / Diagnostic Test (`DR4 66-mo Clean` unless noted) | $N$ | $\gamma_g \pm \sigma$ | vs. Newton (`1.000`) | vs. AQUAL (`1.1585`) |
|---|---:|---|---:|---:|
| Blinded Control `200–1,000 AU` (pre-registered) | `3,191` | `1.0089 ± 0.0145` | `+0.61σ` | — |
| Deep MOND `g_N < a_0` — DR3-like `RUWE`-only | `1,948` | `1.1514 ± 0.0191` | `+7.93σ` | `-0.37σ` |
| **Deep MOND `g_N < a_0` — Frozen Primary (`ṽ < 2.5`)** | **`1,273`** | **`1.1024 ± 0.0228`** | **`+4.49σ`** | **`-2.46σ`** |
| *Exploratory:* Bound Core (`ṽ < 1.2`, excl. `6.52%` tail) | `1,190` | **`1.0611 ± 0.0183`** | `+3.34σ` | **`-5.32σ`** |
| *Exploratory:* Local Bubble `d < 150 pc` (Full / Core) | `350` / `331` | **`1.0201 ± 0.0574` / `0.9917 ± 0.0441`** | `+0.35σ` / **`-0.19σ`** | `-2.41σ` / **`-3.78σ`** |
| *Exploratory:* Outer Shell `150–250 pc` (Full / Core) | `923` / `859` | `1.1109 ± 0.0247` / `1.0818 ± 0.0184` | `+4.49σ` / `+4.45σ` | `-1.93σ` / `-4.17σ` |

**Post-unblinding forensics (explicitly exploratory):** Visual inspection of the unblinded $\tilde{v}$ histogram revealed a flat `6.52%` high-velocity tail at $\tilde{v} \in [1.2, 2.5]$ (`15×` above bound Newton `0.44%`, and absent in bound MOND). Excluding this unbound/flyby tail ($\tilde{v} < 1.2$) lowers $\gamma_g(g_N < a_0)$ to **`1.0611 ± 0.0183` (`-5.32σ` below AQUAL MOND)** while keeping the Newtonian control exact (`0.9994 ± 0.0158`). Splitting by distance collapses the Local Bubble ($d < 150\text{ pc}$, where $15\text{--}50\text{ AU}$ inner triples begin to resolve) to pure Newton—**`1.0201 ± 0.0574`** full and **`0.9917 ± 0.0441`** bound core (`-0.19σ` vs. Newton, `-3.78σ` below AQUAL)—while $d = 150\text{--}250\text{ pc}$ stays elevated (`1.1109 ± 0.0247`) uniformly across Galactic latitudes $|b|$.

## Discussion
We keep the pre-registered frozen verdict (`1.1024 ± 0.0228`, `-2.46σ` vs. AQUAL) strictly separate from the post-unblinding bound-core and distance splits; the frozen sample retains a `+4.49σ` residual above pure Newton driven by the $150\text{--}250\text{ pc}$ shell and $\tilde{v} > 1.2$ tail. Because $15\text{--}60\text{ AU}$ ($P \approx 30\text{--}300\text{ yr}$) hierarchical triples induce linear proper-motion biases over `5.5 yr` with negligible astrometric acceleration and remain unresolved past `150 pc`, the distance-dependent drop to Newton directly diagnoses residual wide triples and disrupting pairs rather than modified gravity, consistent with complementary catalog-level DR4 NSS analyses. Decisive confirmation will come from high-angular-resolution speckle/AO imaging (`0.05"–0.4"`) of the `150–250 pc`, $g_N < a_0$ elevated-$\tilde{v}$ pairs and Gaia DR5's 10-year astrometric baseline.
