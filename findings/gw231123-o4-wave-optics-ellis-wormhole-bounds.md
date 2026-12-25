---
id: gw231123-o4-wave-optics-ellis-wormhole-bounds
name: "Three-Waveform Precession Resolution of GW231123 Wave-Optics Lensing & Nominal 0.5–3.5 AU Ellis Wormhole Bounds from 15 O4a/b/c BBHs"
short_description: "Spin precession erases GW231123 wave-optics lensing; 15 O4 BBHs set 0.5–3.5 AU Ellis wormhole bounds"
subtitle: "GW231123_135430 EW ln B: +24.61 (XAS) → +2.83 (XPHM, unconverged) → −0.17 (Pv2) · 0/15 O4 BBHs · n_WH(0.51–3.5 AU) < 3.32e9–6.19e8 Mpc⁻³"
claim: "A pre-registered, exact complex-contour float64 wave-optics gravitational-lensing audit (verified to 2.24e-14 against analytic 1F1) of GW231123_135430 and the 14 companion loudest dual-detector (H1+L1) LIGO O4a/O4b/O4c binary black hole mergers (including GW250114_082203 at SNR 78.63) resolves the apparent GW231123 wave-optics lensing / Ellis-wormhole modulation (cf. arXiv:2512.16347) as spin-precession waveform mimicry: across official LVK waveform families down to 10 Hz, Ellis-wormhole log Bayes factors collapse from +24.61 (aligned IMRPhenomXAS, SNR 18.32) to -0.17 under precessing IMRPhenomPv2 (SNR 21.50 vs. 21.8 catalog; Point-Mass -0.01, Negative-Mass -0.82), while IMRPhenomXPHM reaches +2.83 (Point-Mass +3.13) at a lower SNR of 19.98, indicating incomplete XPHM optimization relative to Pv2. Across all 15 mergers, 0/15 pass the empirical 30-trial precessing real-O4-noise null threshold ln B >= 11.48 (note: 1/30 precessing nulls and 1/60 pooled nulls exceed 11.48 at +12.564, so false-alarm calibration is empirical at ~3.3% / 1.7% rather than <1% FAR). Integrating our 225-trial real-noise Ellis injection grid sets nominal 90% CL comoving density bounds for a >= 0.5 AU (n_WH < 3.32e9 Mpc^-3 at 0.51 AU tightening to 6.19e8 Mpc^-3 at 3.50 AU, plus a loud-events-only value of 2.73e10 Mpc^-3 at 0.24 AU; no bound is claimed below 0.24 AU, where only 1/45 w_100 = 0.3 trials is recovered)."
claim_type: null-result
status: candidate
kind: gravitational-wave-lensing-audit
uat:
  - "Gravitational wave astronomy"
  - "Gravitational lensing"
  - "Wormholes"
  - "Black hole physics"
  - "General relativity"
  - "LIGO"
moving: false
discoverer: "Brian Jordan (@bcjordan)"
discovered_date: "2026-12-22"
viewer: figure
images:
  figure: findings/assets/gw231123-o4-wave-optics-ellis-wormhole-bounds/figure.webp
  figure_caption: "GW231123_135430 wave-optics audit: (a) exact complex-contour diffraction amplification |F(w, y=0.5)| for Ellis wormhole (1/r²), Point-Mass BH (1/r, 2.24×10⁻¹⁴ error vs. analytic ₁F₁), and Negative-Mass (−1/r) lenses; (b) whitened H1+L1 spectrum showing aligned XAS×EW mimicking spin precession across 25–65 Hz; (c) joint Δln L(w_100, y) surface under IMRPhenomXPHM (optimization-limited at SNR 19.98); (d) 3-waveform precession check showing complete collapse under IMRPhenomPv2 (+24.61 → −0.17 at SNR 21.50)."
  crosshair: false
  scale_label: "LIGO O4a/O4b/O4c H1+L1 wave-optics gravitational lensing audit (15 loudest BBHs)"
  cutout_label: "15-event O4a/b/c BBH census, real-noise injection calibration, and 0.5–3.5 AU (0.24 AU loud-only) Ellis wormhole bounds"
  cutouts:
    - src: findings/assets/gw231123-o4-wave-optics-ellis-wormhole-bounds/o4_mesoscopic_wormhole_bounds.webp
      label: "(a) 15 loudest H1+L1 O4a/b/c BBHs (0/15 pass empirical threshold ln B >= 11.48); (b) real-noise Ellis-WH injection efficiency heatmap (225 trials); (c) nominal 90% CL density bounds (quoted from a >= 0.5 AU generally and 0.24 AU loud-only); (d) 60-trial real-O4-noise unlensed-GR null distribution (1/30 precessing exceeds 11.48 at +12.564)"
identifiers:
  - "GW231123_135430"
summary_rows:
  - label: GW231123 3-waveform verdict
    value: "ln B_EW: +24.61 (XAS) → −0.17 (Pv2)"
    dim: "Pv2 SNR 21.50 erases lensing completely; XPHM (+2.83) unconverged at SNR 19.98"
  - label: diffraction accuracy
    value: "2.24 × 10⁻¹⁴ max rel. err"
    dim: "Complex-contour float64 vs. analytic ₁F₁ (240w × 48y)"
  - label: O4a/b/c BBH census
    value: "0 / 15 pass ln B >= 11.48"
    dim: "Empirical 30-trial precessing null gate (1/30 precessing / 1/60 pooled exceeds at +12.564); GW250114 SNR 78.63"
  - label: injection calibration
    value: "285 real-O4-noise trials"
    dim: "60 unlensed GR nulls + 225 Ellis-WH injections (3 seeds/cell; 0% at w=1, SNR 22)"
  - label: Ellis WH bound (0.5–3.5 AU)
    value: "n_WH < 3.32×10⁹ to 6.19×10⁸ Mpc⁻³"
    dim: "90% CL nominal across 0.51–3.50 AU (2.73×10¹⁰ at 0.24 AU loud-only; no bound below 0.24 AU)"
reproduce:
  command: "python3 findings/code/gw231123-o4-wave-optics-ellis-wormhole-bounds/reproduce.py"
  files:
    - path: findings/code/gw231123-o4-wave-optics-ellis-wormhole-bounds/reproduce.py
      label: Zero-network verification of diffraction accuracy, 3-waveform GW231123 collapse, empirical null threshold, and 0.5–3.5 AU (0.24 AU loud-only) comoving bounds
    - path: findings/code/gw231123-o4-wave-optics-ellis-wormhole-bounds/table_o4_bbh_waveoptics_results.csv
      label: Full 15-event O4a/b/c H1+L1 wave-optics Bayes factor table across XAS, XPHM, and Pv2
    - path: findings/code/gw231123-o4-wave-optics-ellis-wormhole-bounds/table_ellis_wormhole_density_bounds.csv
      label: Full 25-point nominal 90% CL comoving number density grid (quoted generally for a >= 0.5 AU; 0.24 AU loud-only; sub-0.24 AU excluded from headline bounds)
    - path: findings/code/gw231123-o4-wave-optics-ellis-wormhole-bounds/waveoptics_verification.json
      label: Complex-contour diffraction accuracy checks vs. exact analytic 1F1 and Ellis geometric-optics limit
    - path: findings/code/gw231123-o4-wave-optics-ellis-wormhole-bounds/o4_waveoptics_summary.json
      label: Complete per-event likelihood scans, 60 real-noise null trials, 75-cell injection efficiency cube, and cosmology bounds
  data_inputs: "GWOSC public 4096 Hz H1+L1 strain for GWTC-4.1 (O4a), GWTC-5.0 (O4b), and GWTC-6.0 (O4c); LALSimulation 8.0.2 (IMRPhenomXAS, IMRPhenomXPHM, IMRPhenomPv2)"
credit:
  observed_by: "LIGO-Virgo-KAGRA Collaboration (GWOSC public O4a/O4b/O4c strain releases)"
  measured_by: "Brian Jordan (@bcjordan)"
  found_by: "Brian Jordan (@bcjordan)"
data:
  survey: "LIGO O4a, O4b, and O4c (GWOSC 4096 Hz H1+L1 strain)"
  release: "GWTC-4.1 / GWTC-5.0 / GWTC-6.0 public strain"
  usage_rules: "CC0 / Public Domain (GWOSC open data)"
known_check:
  date: "2026-12-22"
  sources:
    - "GWOSC GWTC-4.1 / GWTC-5.0 / GWTC-6.0"
    - "arXiv:2512.16347 (GW231123 lensing / microlensing discussion)"
    - "OpenAlex / arXiv literature check on GW231123"
    - "Local Skydex catalog cross-check (prior ligo-o4-waveoptics-lensing-smmf-subsolar-survey covered Point-Mass BH microlensing + sub-solar SMMF; 0 prior Ellis 1/r² wormhole wave-optics bounds or 3-waveform Pv2 audits)"
  result: "Extends prior Point-Mass O4 microlensing checks (ligo-o4-waveoptics-lensing-smmf-subsolar-survey) to exact complex-contour Ellis 1/r² traversable wormhole and Negative-Mass (−1/r) wave-optics diffraction, adds an independent precessing waveform check (IMRPhenomPv2 -> EW ln B = −0.17 at SNR 21.50) on GW231123_135430, and sets nominal 0.5–3.5 AU (0.24 AU loud-only) Ellis wormhole comoving density bounds."
reported_to: "not yet"
---

## Plain-language summary

Using exact complex-contour wave-optics lensing integrals across official LIGO waveform models, we show that apparent Ellis-wormhole and point-mass diffraction ripples in the massive merger `GW231123_135430` vanish completely under precessing `IMRPhenomPv2` (`SNR = 21.50`, $\ln\mathcal{B}_{\rm EW} = -0.17$). Extending this search across the 15 loudest LIGO O4a/b/c mergers yields zero detections above our empirical null threshold ($\ln\mathcal{B} \ge 11.48$) and sets nominal observational upper limits on the cosmic abundance of `0.5–3.5 AU` traversable Ellis wormhole throats (with a loud-events-only value at `0.24 AU`).

## Introduction

When a gravitational wave passes a compact lens whose time delay matches the wave period, wave-optics diffraction imprints frequency-dependent interference ripples onto the chirp. Recent work on the heavy O4a merger `GW231123_135430` ($m_1 \approx 137\,M_\odot$, $m_2 \approx 101\,M_\odot$, $z \approx 0.40$, catalog $\rho = 21.8$; cf. `arXiv:2512.16347`) motivated testing whether its spectral modulation reflects wave-optics lensing by a black hole or traversable wormhole rather than strong spin precession.

## Methods

We evaluate the 1D Hankel diffraction integral $F(w, y)$ in exact `float64` on a `240 w × 48 y` grid ($w \in [0.02, 120]$, $y \in [0.15, 2.50]$) by deforming both $x \to \infty$ and the $x \to 0$ Ellis singularity onto steepest-descent contours for three potentials: Ellis `1/r²` wormholes (`EW`, $\psi = -1/x$), Point-Mass black holes (`PM`, $\psi = +\ln x$), and Negative-Mass repulsive lenses (`NM`, $\psi = -\ln x$). The integrator matches analytic ${}_1F_1$ Point-Mass evaluations to `2.24 × 10⁻¹⁴` max relative error and the Ellis high-$w$ geometric-optics limit to `4.76 × 10⁻⁴` at $(w=40, y=1.5)$.

We analyze public GWOSC `4096 Hz` H1+L1 strain ($f_{\rm low} = 10\,\text{Hz}$) for the 15 verified dual-detector loudest O4a/b/c BBHs using `lalsimulation 8.0.2` (`IMRPhenomXAS`, `IMRPhenomXPHM`, `IMRPhenomPv2`). Empirical detection thresholds and injection efficiencies were measured with `285` exact `float64` real-O4-noise trials (`60` unlensed GR nulls: `30` aligned + `30` precessing, plus `225` Ellis-wormhole injections across $w_{100} \in [0.3, 30]$, $y \in [0.3, 2.0]$, $\rho \in \{22, 35, 60\}$, `3` seeds/cell). Scripts and tables are in `findings/code/gw231123-o4-wave-optics-ellis-wormhole-bounds/`.

## Results

On `GW231123_135430`, aligned-spin `IMRPhenomXAS` ($\rho = 18.32$) cannot fit the `28–38 Hz` trough and `50–65 Hz` peak, yielding spurious wave-optics peaks (`EW ln B = +24.61`, `PM = +24.07`, `NM = +14.65`). Turning on precession under `IMRPhenomPv2` recovers nearly the full catalog SNR (**$\rho = 21.50$** vs. `21.8` catalog) and erases the lensing signal completely (**`EW = -0.17`**, **`PM = -0.01`**, **`NM = -0.82`**). Under higher-mode precessing `IMRPhenomXPHM`, the lensing evidence drops by `21.8` log-units (`EW = +2.83`, flipping preference to `PM = +3.13`), but `XPHM` only converged to **$\rho = 19.98$**—a `1.52`-SNR ($\Delta\ln\mathcal{L} \approx -31$) deficit relative to `Pv2`, demonstrating that the `XPHM` optimizer did not locate the global precessing peak and leaving `Pv2` as the converged precessing reference.

| Waveform (`GW231123_135430`) | Physics Modeled | H1+L1 $\rho$ | $\ln\mathcal{B}_{\rm EW}$ | $\ln\mathcal{B}_{\rm PM}$ | $\ln\mathcal{B}_{\rm NM}$ | Verdict |
| :--- | :--- | :---: | :---: | :---: | :---: | :--- |
| `IMRPhenomXAS` | Aligned spins, $(2,2)$ | `18.32` | `+24.61` | `+24.07` | `+14.65` | Precession mimicry |
| `IMRPhenomXPHM` | Precessing + higher modes | `19.98` | `+2.83` | `+3.13` | `+0.99` | Optimization-limited ($\rho < \rho_{\rm Pv2}$); `PM > EW` |
| `IMRPhenomPv2` | Precessing effective spin | **`21.50`** | **`-0.17`** | **`-0.01`** | **`-0.82`** | **100% erased (unlensed GR)** |

![O4a/b/c 15-BBH wave-optics census, real-noise calibration, and Ellis wormhole bounds](findings/assets/gw231123-o4-wave-optics-ellis-wormhole-bounds/o4_mesoscopic_wormhole_bounds.webp)

Across all 15 loud O4a/b/c BBHs—led by `GW250114_082203` ($\rho = 78.63$, `EW = -5.55`, `PM = -6.77`)—**`0/15` exceed the empirical null threshold $\ln\mathcal{B}_{\rm EW} \ge 11.48$** (defined from linear 99th-percentile interpolation of the 30 precessing gated nulls, $q_{99} = +10.98$, plus `+0.5` margin). **Null-calibration caveat:** the single highest precessing real-noise null reaches **`+12.564`**, exceeding `11.48` (`1/30 = 3.3%` precessing exceedance; `1/60 = 1.67%` pooled, Clopper–Pearson 95% upper bound `8.9%`), so 30–60 null trials do not establish a `<1%` false-alarm probability. `GW231028_153006` ($\rho = 21.54$) shows sub-threshold, waveform-stable values (`EW = +2.87`, `PM = +3.03/+3.04`, `PM > EW`).

Real-noise Ellis injections (`3` seeds/cell) recover `46.7%` ($\rho=22$), `53.3%` ($\rho=35$), and `62.2%` ($\rho=60$) for $y \le 1.0$. However, at $w_{100} = 0.3$ (`45` trials across `15` cells), **`14/15` cells have `0%` recovery** and only `1/3` trials at $(\rho=60, w_{100}=0.3, y=0.3)$ is recovered; furthermore, $w_{100} = 1.0$ cells recover `0%` at $\rho = 22$. We therefore **drop the single-trial `0.10 AU` claim**, report our nominal 90% CL comoving bounds generally from **`a >= 0.5 AU`** (`0.51–3.50 AU`), and mark **`0.24 AU`** explicitly as **loud events only** (`GW250114` / high-SNR regime):

| Throat $a$ (AU) | Ref. $R_E$ (pc) | Ref. $w_{100}$ | Nominal 90% CL $n_{\rm WH}$ ($\text{Mpc}^{-3}$) | Regime / Support |
| :---: | :---: | :---: | :---: | :--- |
| `0.243` | `0.0664` | `1.22` | `2.73 × 10¹⁰` | **Loud events only** (`0%` rec at $\rho=22, w_{100}=1$) |
| `0.510` | `0.1088` | `3.28` | **`3.32 × 10⁹`** | General O4a/b/c bound start ($a \ge 0.5$ AU) |
| `0.592` | `0.1201` | `4.00` | **`2.68 × 10⁹`** | General O4a/b/c sample |
| `1.439` | `0.2173` | `13.08` | **`9.93 × 10⁸`** | General O4a/b/c sample |
| `3.500` | `0.3930` | `42.80` | **`6.19 × 10⁸`** | General O4a/b/c sample |

*(The full 25-point grid in `table_ellis_wormhole_density_bounds.csv` retains `a < 0.24 AU` rows for exact numerical reproducibility, but no observational bound is claimed below `0.24 AU`.)*

## Discussion

`GW250207_115645` and `GW230814_230901` were excluded due to single-detector NaNs at merger, leaving `15` dual-detector BBHs. Four caveats apply: (1) bounds target zero-ADM-mass Ellis `1/r²` throats across `0.5–3.5 AU` (`0.24 AU` loud-only), whereas massive wormholes reduce toward Point-Mass `1/r` lensing (companion 90% CL $f_{\rm DM} < 23.8$ at $379\,M_\odot$, complementing the 353-BBH Point-Mass survey `ligo-o4-waveoptics-lensing-smmf-subsolar-survey`); (2) the empirical threshold $\ln\mathcal{B} \ge 11.48$ is exceeded by `1/30` precessing nulls (`+12.564`), and the injection cube uses `3` seeds/cell, making all bounds nominal; (3) we maximize intrinsic GR parameters rather than running full joint precessing-plus-lensing nested sampling; and (4) `IMRPhenomXPHM` did not converge to `IMRPhenomPv2`'s SNR on `GW231123` (`19.98` vs. `21.50`). Joint Bayesian precessing-plus-lensing inference with `NRSur7dq4` and `SEOBNRv5PHM` plus larger real-noise null ensembles (`>= 500` precessing trials) provides the decisive follow-up test.
