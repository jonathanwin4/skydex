---
id: hot-jupiter-16yr-transit-timing-gaia-dr4-romer-toi905
name: "15.8-Year Space-Based Hot Jupiter Transit-Timing Survey: Unexplained TOI-905 b Timing Trend, Gaia DR4 Acceleration Comparison, and SB1 Planet Self-Detections"
short_description: "41,373 transits of 429 hot Jupiters: unexplained TOI-905 b trend, Gaia DR4 Rømer check, SB1 pitfall & Q*' bounds"
subtitle: "429 timed hot Jupiters (Kepler + K2 + TESS Cycles 1–8) · unexplained TOI-905 b trend · Gaia DR4 Rømer comparison · 0 new spirals"
claim: "A uniform 15.8-year space-based transit-timing census measuring 41,373 individual BJD_TDB transits across 429 confirmed short-period hot Jupiters (365 core P < 4 d, R_p > 0.7 R_J) in Kepler, K2, and TESS Cycles 1–8 (Sectors 1–111), paired with Gaia DR4 non-single-star astrometry (528/558 matched, 18 nss_acceleration_astro, 9 nss_two_body_orbit), passes blind WASP-12 b recovery (-31.60 +/- 0.74 ms/yr, -43.0 sigma, dBIC = +2,101.7 over 15.80 yr), 0/8 matched stable-control false positives, 0/40 real-noise constant-period injection false positives (while -30 ms/yr decay injections on WASP-12 b and WASP-4 b were missed at -1.34 sigma and -2.08 sigma), and <1 s Kepler-TESS clock closure. TOI-905 b shows an unexplained O-C curvature across 5 TESS observing seasons (10 sectors, N = 58, full-arc -7.75 sigma, dropping to -3.55 sigma on individual transits or -2.58 sigma from -5.41 sigma on 10 sector bins without Sectors 65-66; 5-season F-test p = 0.0503; companion claim TOI-905 c withdrawn). The survey compares the order of magnitude of Gaia DR4 nss_acceleration_astro sky-plane Rømer scales against 15-year radial timing on HAT-P-7 b (27.6 vs +24.52 +/- 0.62 ms/yr) and KELT-20 b (40.7 vs +56.03 +/- 13.34 ms/yr) plus RUWE = 3.321 on Kepler-723 b (+48.57 +/- 7.19 ms/yr); documents that Gaia DR4 nss_two_body_orbit (SB1) self-detects ultra-massive transiting planets (WASP-18 b, KELT-1 b, HIP 65 A b), requiring a P_DR4 > max(20 d, 8 P_pl) veto filter; and finds zero new rapid tidal spirals beyond WASP-12 b while tightening stellar tidal Q*' bounds (WASP-18 b > 6.95e6, KOI-13 b > 1.66e6)."
claim_type: archival survey
status: candidate
kind: archival-survey
uat:
  - Hot Jupiters
  - Transit timing variation method
  - Exoplanet dynamics
  - Tidal interaction
  - Space astrometry
moving: false
discoverer: "Brian Jordan (@bcjordan)"
discovered_date: "2026-12-22"
viewer: figure
images:
  figure: findings/assets/hot-jupiter-16yr-transit-timing-gaia-dr4-romer-toi905/flagship_oc_gallery.webp
  figure_caption: "15.8-year Kepler+K2+TESS hot Jupiter O-C timing gallery: (A) WASP-12 b positive control (-31.60 +/- 0.74 ms/yr, -43.0 sigma); (B) HAT-P-7 b 15.34-yr Kepler+TESS acceleration (+24.52 +/- 0.62 ms/yr) compared with Gaia DR4 nss_acceleration_astro (27.6 ms/yr); (C) unexplained TOI-905 b TESS Cycles 1–8 trend (companion claim withdrawn; see erratum); (D) matched stable controls and <1 s Kepler-TESS clock closure."
  crosshair: false
  cutout_label: "Flagship O-C timing gallery & Gaia DR4 Rømer / Q*' census"
  scale_label: "429 timed hot Jupiters · 41,373 transits · Kepler + K2 + TESS Cycles 1–8 + Gaia DR4"
  cutouts:
    - src: findings/assets/hot-jupiter-16yr-transit-timing-gaia-dr4-romer-toi905/flagship_oc_gallery.webp
      label: "Flagship O-C timing gallery: WASP-12 b control, HAT-P-7 b Gaia DR4 comparison, unexplained TOI-905 b trend (see erratum), and stable controls"
    - src: findings/assets/hot-jupiter-16yr-transit-timing-gaia-dr4-romer-toi905/gaia_dr4_romer_and_qstar.webp
      label: "Order-of-magnitude Gaia DR4 nss_acceleration_astro Rømer comparison (|dP/dt|_obs vs |dP/dt|_perp) and population Q*' 95% lower limits vs host T_eff"
coords: null
identifiers:
  - "TOI-905 b"
  - "TIC 261867566"
  - "Kepler-723 b"
  - "KIC 8544996"
summary_rows:
  - label: Survey scope
    value: "429 HJs · 41,373 transits · 15.8 yr"
    dim: "Kepler + K2 + TESS Cycles 1–8 (S1–111); 365 core (P < 4 d, R_p > 0.7 R_J); 528/558 Gaia DR4"
  - label: TOI-905 b (retracted)
    value: "Unexplained trend (no companion)"
    dim: "Full -7.75σ -> -3.55σ (58 transits) / -5.41σ -> -2.58σ (10 bins) w/o S65-66; 5-season F-test p=0.0503"
  - label: Gaia DR4 Rømer
    value: "Order-of-magnitude check (2 hosts)"
    dim: "Sky-plane pred 27.6 & 40.7 vs radial obs +24.5 & +56.0 ms/yr; Kepler-723 b (+6.8σ) RUWE=3.321"
  - label: SB1 pitfall
    value: "3 planet self-detections in DR4 SB1"
    dim: "WASP-18 b (0.9415 d), KELT-1 b (1.2175 d), HIP 65 A b (0.9810 d); filter P_DR4 > max(20 d, 8 P_pl)"
  - label: Tidal spirals
    value: "0 new spirals · WASP-18 b Q*' > 6.95e6"
    dim: "WASP-12 b control -31.60 ± 0.74 ms/yr (-43.0σ); 0/8 stable & 0/40 injection FPs; 99 core Q*' > 10^3"
credit:
  observed_by: "NASA Kepler, K2, and TESS Missions (MAST public archive); ESA Gaia Mission (Data Release 4); NASA Exoplanet Archive"
  catalogs: "NASA Exoplanet Archive pscomppars; Yee et al. (2020) WASP-12 b pre-TESS timings; ESA Gaia DR4 gaia_source, nss_acceleration_astro, and nss_two_body_orbit"
  analyzed_by: "Brian Jordan (@bcjordan)"
data:
  survey: "Kepler + K2 + TESS Cycles 1–8 (Sectors 1–111) + ESA Gaia DR4"
  release: "Public MAST space photometry (s3://stpubdata/, 2009–2026) and ESA Gaia DR4 (2026-12-02)"
  usage_rules: "All inputs are public non-embargoed archival data products; only compact derived timing tables and figures are included."
known_check:
  date: "2026-12-22"
  sources:
    - "NASA Exoplanet Archive (pscomppars)"
    - "arXiv and web literature search (2019–2026) for TOI-905 b, HAT-P-7 b, KELT-20 b, Kepler-723 b, WASP-12 b, WASP-18 b, KELT-1 b, HIP 65 A b"
    - "Skydex internal catalog (findings/*.md and open/closed PRs)"
    - "Davis et al. (2020, arXiv:1912.10186); Yee et al. (2020); Vissapragada et al. (2022); Yang, Su, & Winn (2025, arXiv:2505.07927); Yang, Lu, Yahalomi, & Winn (2026, arXiv:2606.02705)"
  result: "Zero prior TTV, orbital-decay, or companion publications in arXiv or Skydex for TOI-905 b (only discovery paper Davis+2020; companion claim TOI-905 c withdrawn in 2026-12-23 erratum) or Kepler-723 b. Outer companions to HAT-P-7 b (Yang+2025) and KELT-20 b (Yang+2026; DR4 acceleration audited in Skydex gaia-dr4-hot-jupiter-outer-giant-companions) were reported pre-DR4 and are credited explicitly; this work provides an order-of-magnitude comparison between Gaia DR4 nss_acceleration_astro sky-plane scales and radial timing. KELT-1 b DR4 SB1 phase was previously used as a calibration control in Skydex majipoor-dr4-sb1-three-brown-dwarf-tois; WASP-121 b null agrees with Skydex wasp-121b-tres-1b-period-change-clock-errors."
reported_to: "not yet"
reproduce:
  command: "python3 findings/code/hot-jupiter-16yr-transit-timing-gaia-dr4-romer-toi905/reproduce.py"
  files:
    - path: findings/code/hot-jupiter-16yr-transit-timing-gaia-dr4-romer-toi905/reproduce.py
      label: Pure-stdlib verification script auditing 429-planet counts, WASP-12 b control, TOI-905 b season-drop & erratum checks, Gaia DR4 comparison, and SB1 filter
    - path: findings/code/hot-jupiter-16yr-transit-timing-gaia-dr4-romer-toi905/hot_jupiter_timing_catalog.csv
      label: Complete 429-planet space-based hot Jupiter timing catalog with dP/dt, dBIC, LOSO, Q*' lower limits, and Gaia DR4 veto classifications
    - path: findings/code/hot-jupiter-16yr-transit-timing-gaia-dr4-romer-toi905/gaia_dr4_nss_romer_and_sb1.json
      label: Exact parallax-resolved Gaia DR4 nss_acceleration_astro Rømer predictions (14 timed hosts) and nss_two_body_orbit SB1/outer-orbit records
    - path: findings/code/hot-jupiter-16yr-transit-timing-gaia-dr4-romer-toi905/survey_summary_and_epochs.json
      label: Survey telemetry, 8 matched controls, 40 real-noise null injections, WASP-12 b 15.8-yr timings, and flagship epoch/individual transit mid-times (including all 58 TOI-905 b transits)
  repo: null
  data_inputs: "Public MAST Kepler/K2/TESS Cycles 1–8 PDCSAP light curves (s3://stpubdata/), NASA Exoplanet Archive pscomppars, Yee et al. (2020) WASP-12 b pre-TESS transits, and ESA Gaia DR4 gaia_source, nss_acceleration_astro, and nss_two_body_orbit."
---

> [!IMPORTANT]
> **Erratum (2026-12-23):** The **`TOI-905 c` companion detection is retracted** (`status` downgraded from `verified` to `candidate`). Five methodological issues require correction:
> 1. **Single-season leverage & 5-season significance:** All 58 transits of `TOI-905 b` fall in 5 observing seasons, and Sectors `65–66` are the sole positive O−C season (`+70.95 ± 11.18 s`). Dropping `S65–66` cuts the quadratic trend in half on an apples-to-apples basis: **`-7.75σ → -3.55σ`** (`jit = 0`, `-151.7 ± 42.7 ms/yr`; `-3.49σ` at fixed `jit = 8.51 s`) on the 58 individual transits, and **`-5.41σ → -2.58σ`** on the 10 pre-inflated sector bins (`epoch_bins` WLS). Treating the 5 seasons as independent blocks gives an F-test **`p = 0.0503`** (`t = 4.288`, `df = 2`), which is not significant after searching `429` planets.
> 2. **Permutation floor (`p = 0.005`):** `p_perm = 0.005` is the hard `1/201` floor of 200 individual-transit shuffles (not preserving season-to-season offsets), hit by **`14/429`** planets in the survey.
> 3. **Undisclosed failed decay injections:** In `survey_summary_and_epochs.json["real_noise_injections"]`, both `-30 ms/yr` injected decays failed recovery—`WASP-12 b` (`rec_snr = -1.34σ`, `ΔBIC = -3.00`, `CONSTANT_PERIOD`) and `WASP-4 b` (`rec_snr = -2.08σ`, `ΔBIC = -0.63`, `CONSTANT_PERIOD`)—limiting claims of uniform `-30 ms/yr` decay completeness over 4–8 yr TESS baselines.
> 4. **RUWE orbit-consistency correction:** A low `RUWE` does not generally exclude companions (our companion audit `gaia-dr4-exoplanet-host-companions-ruwe-audit` finds `RUWE > 1.4` misses `89.8%` of `<1"` binaries). Conversely, for the specific `66 s / 7 yr` LTTE model (`~0.8 mas` stellar reflex orbit at `159 pc`), `RUWE = 0.989` argues *against* a massive substellar LTTE companion rather than supporting `TOI-905 c`.
> 5. **Orthogonal Rømer components:** `nss_acceleration_astro` measures sky-plane transverse $a_\perp$, whereas transit timing measures radial line-of-sight $a_\parallel$; agreement on `HAT-P-7 b` and `KELT-20 b` (`loso_min_abs_snr = 0.67`) is an order-of-magnitude consistency check, not a 1:1 match.
>
> **Unaffected results:** The `WASP-12 b` 15.8-yr recovery (`-31.60 ± 0.74 ms/yr`), the Gaia DR4 `SB1` ultra-massive planet self-detection filter (`WASP-18 b`, `KELT-1 b`, `HIP 65 A b`), and the population $Q_*'$ lower limits remain intact.

## Plain-language summary

Short-period gas giants ("hot Jupiters") are expected to spiral into their stars through tidal dissipation, yet genuine tidal decay is rare and easily mimicked by unseen outer companions accelerating the host star (the light-travel-time Rømer effect). Combining 41,373 space-based transits across 429 hot Jupiters from Kepler, K2, and TESS Cycles 1–8 (up to 15.8 years) with Gaia DR4 astrometry, we find zero new rapid tidal spirals beyond WASP-12 b, report an unexplained timing trend in TOI-905 b (with the earlier companion claim withdrawn; see erratum above), perform an order-of-magnitude comparison between Gaia DR4 sky-plane accelerations and radial timing trends, and document an SB1 planet self-detection pitfall in Gaia DR4 binary tables.

## Introduction

Only WASP-12 b exhibits unambiguous long-term tidal decay (Yee et al. 2020), while claims on other hot Jupiters often stem from stellar Rømer acceleration, companion transit-timing variations (TTVs), or ground-based clock errors. Bridging Kepler (2009–2013) and K2 (2014–2018) through TESS Cycles 1–8 (Sectors 1–111, 2018–2026) on a uniform `BJD_TDB` scale eliminates ground-clock systematics, while Gaia DR4 (2026 December 2) enables all-sky astrometric Rømer vetting via `nss_acceleration_astro` and `nss_two_body_orbit`.

## Methods

From the NASA Exoplanet Archive (`pscomppars` plus `Kepler-1658 b`), we selected 558 confirmed hot Jupiters (`P < 4.5 d`, `R_p > 0.6 R_J`; 464 core `P < 4 d`, `R_p > 0.7 R_J`), cross-matching 548 TICs, 48 KICs, 29 EPICs, and 528/558 Gaia DR4 sources (18 `nss_acceleration_astro`, 9 `nss_two_body_orbit`, 10 `RUWE > 1.4`). Every Kepler, K2, and TESS PDCSAP FITS header was verified for `TIMESYS = 'TDB'` and `BJDREFI`. Detrended Mandel–Agol limb-darkened template fits measured 41,373 individual transit mid-times across 429 multi-epoch planets (365 core: 367 TESS-only, 26 Kepler+TESS, 18 K2+TESS, 17 Kepler-only, 1 K2-only; median span 4.73 yr, maximum space span 15.38 yr).

Each system was fit with linear, quadratic (`dP/dt`), and sinusoidal-TTV models incorporating maximum-likelihood excess timing jitter (`σ_jit`), leave-one-sector-out (`LOSO`) jackknife checks, and 200-trial epoch permutations. Because Gaia DR4 commonly nullifies `gaia_source.parallax` for 7- and 9-parameter `JerkColour` solutions, we queried `gaiadr4.nss_acceleration_astro.parallax` directly to compute exact transverse accelerations $a_\perp$ and predicted Rømer scales $|\dot{P}|_\perp = P\,a_\perp/c$ for all 14 timed accelerating hosts.

## Results

**Calibration & Controls.** Joining Yee et al. (2020) pre-TESS transits (`N = 139`, 2008–2019) with our blind TESS `S20–S72` measurements (`N = 120`) recovers **WASP-12 b** at `dP/dt = −31.60 ± 0.74 ms/yr` (`−43.0σ`, `ΔBIC = +2,101.7`, `χ²_ν = 1.14`, 15.80 yr). Eight matched stable controls (`HD 209458 b`, `HD 189733 b`, `WASP-18 b`, `WASP-4 b`, `WASP-19 b`, `WASP-43 b`, `WASP-121 b`, `KELT-9 b`) give `0/8` false triggers (`ΔBIC_quad ≤ −1.02`), 40 real-noise constant-period injections (20 WASP-12 b + 20 WASP-4 b) give `0/40` false triggers (`ΔBIC_quad > 10`)—though note that `-30 ms/yr` injected decays on `WASP-12 b` (3.95 yr TESS, `rec_snr = -1.34σ`, `ΔBIC = -3.00`) and `WASP-4 b` (7.95 yr TESS, `rec_snr = -2.08σ`, `ΔBIC = -0.63`) both returned `CONSTANT_PERIOD`—and 15.3-year Kepler–TESS benchmarks (`KOI-13 b`, `Kepler-17 b`, `TrES-2 b`) verify `< 1 s` inter-mission clock closure.

**Unexplained Timing Trend (Companion Retracted): TOI-905 b.** Across 6.89 yr and 10 TESS sectors in 5 observing seasons (`S12–S102`, 2019–2026; six 20 s sectors; `N = 58` transits, `0` clipped), **TOI-905 b** (`TIC 261867566`, `P = 3.73956 d`, `0.667 M_J`, `1.171 R_J`, Davis et al. 2020) shows a `~177 s` peak-to-valley O−C arch (`−100.5 s` in S12, `+76.7 s` in S66, `−40.2 s` in S101). Full-arc quadratic and sinusoidal fits give `dP/dt = −221.98 ± 28.64 ms/yr` (`−7.75σ`, `ΔBIC_quad = +37.0`, `ΔBIC_sin = +33.3`, `A ≈ 66 s`, `LOSO_min = 5.49σ`, `p_perm = 0.005` hitting the `1/201` shuffle floor shared by `14/429` planets). However, dropping the single positive season (`S65–66`) cuts significance in half (`-7.75σ → -3.55σ` on 58 transits; `-5.41σ → -2.58σ` on 10 sector bins), a 5-season block F-test yields `p = 0.0503`, and `RUWE = 0.989` disfavors a `~0.8 mas` 7-yr LTTE orbit at `159 pc`. The signal is too fast for tides ($Q_*' = 20$) and remains unexplained; **no companion is claimed**.

| Planet | Missions (`N`) | Span | `dP/dt` (ms/yr) | `SNR` | `ΔBIC_q/s` | Gaia DR4 / Rømer | $Q_*'$ (95%) | Verdict |
|---|---|---:|---:|---:|---:|---|---:|---|
| **HAT-P-7 b** | Kep+TESS (708) | 15.34 yr | `+24.52 ± 0.62` | `+39.5σ` | `+1065/+1057` | `JerkColour` (`27.6`) | `1.03e6` | DR4 Rømer comparison (Yang+2025) |
| **Kepler-723 b** | Kep+TESS (361) | 15.31 yr | `+48.57 ± 7.19` | `+6.8σ` | `+37.2/+28.3` | `RUWE = 3.321` | — | Binary / Rømer (DR4 RUWE) |
| **TOI-905 b** | TESS S12–102 (58) | 6.89 yr | `−221.98 ± 28.64` | `−7.75σ` | `+37.0/+33.3` | `RUWE = 0.989` | `15.9` | Unexplained trend (no companion; `-3.55σ` w/o S65-66) |
| **KELT-20 b** | TESS (49) | 5.06 yr | `+56.03 ± 13.34` | `+4.20σ` | `+12.6/+10.5` | `JerkColour` (`40.7`) | `4.18e3` | DR4 Rømer comparison (Yang+2026; `LOSO=0.67σ`) |
| **WASP-18 b** | TESS (232) | 7.95 yr | `−1.00 ± 0.94` | `−1.07σ` | `−4.3/−11.3` | `SB1` (`0.9415 d`) | `6.95e6` | Constant; SB1 self-det |
| **KOI-13 b** | Kep+TESS (894) | 15.34 yr | `−0.67 ± 0.81` | `−0.83σ` | `−6.1/−0.8` | `RUWE = 1.22` | `1.66e6` | Constant period |
| **WASP-19 b** | TESS (207) | 6.92 yr | `−0.96 ± 2.62` | `−0.37σ` | `−5.2/−11.1` | `RUWE = 0.970` | `4.56e5` | Constant period |
| **WASP-43 b** | TESS (138) | 6.99 yr | `−0.52 ± 1.55` | `−0.33σ` | `−4.8/−11.6` | `RUWE = 1.037` | `4.06e5` | Constant period |
| **WASP-4 b** | TESS (124) | 7.95 yr | `+0.92 ± 4.28` | `+0.22σ` | `−4.8/−8.6` | `RUWE = 0.991` | `4.39e4` | Constant (8-yr null) |

**Gaia DR4 Rømer Comparison & SB1 Pitfall.** Parallax-resolved `nss_acceleration_astro` sky-plane Rømer scales (`a_perp`) are consistent in order of magnitude with observed radial timing trends (`a_parallel`) on **HAT-P-7 b** (`27.6` vs `+24.52 ± 0.62 ms/yr`; outer star inferred pre-DR4 by Yang, Su, & Winn 2025) and **KELT-20 b** (`40.7` vs `+56.03 ± 13.34 ms/yr`, `loso_min_abs_snr = 0.67`; outer brown dwarf in Yang, Lu, Yahalomi, & Winn 2026 and Skydex `gaia-dr4-hot-jupiter-outer-giant-companions`), with **WASP-46 b** (`20.4` vs `+18.5 ± 9.6 ms/yr`) and **WASP-34 b** (`54.4` vs `+45.0 ± 32.0 ms/yr`) also consistent, while **Kepler-723 b** (`+48.57 ± 7.19 ms/yr`, `LOSO_min = 4.45σ`) is flagged by `RUWE = 3.321`. Crucially, `gaiadr4.nss_two_body_orbit` (`SB1`) **self-detects** three ultra-massive transiting planets/brown dwarfs at their exact orbital periods—**WASP-18 b** (`0.94148 d`, `K_1 = 1.81 km/s`, `sig = 9.84`), **KELT-1 b** (`1.21753 d`, `4.88 km/s`, `sig = 8.58`, phase-calibrated in `majipoor-dr4-sb1-three-brown-dwarf-tois`), and **HIP 65 A b** (`0.98096 d`, `0.85 km/s`, `sig = 6.95`)—whereas genuine outer orbits lie at `P_DR4 > 1,000 d` (`WASP-81 b`, `BD-14 3065 b`). Automated companion vetoes must therefore enforce `P_DR4 > max(20 d, 8 P_pl)`.

## Discussion

Zero new rapid tidal spirals appear across 429 hot Jupiters (`< 1%`, subject to the TESS-only sensitivity floor shown by the missed `-30 ms/yr` injections), while 99 core systems now enforce $Q_*' > 10^3$ (led by `WASP-18 b > 6.95e6`, `KOI-13 b > 1.66e6`, `WASP-19 b > 4.56e5`, `WASP-43 b > 4.06e5`, `Kepler-17 b > 3.03e5`, and `WASP-121 b > 2.21e5`, consistent with `wasp-121b-tres-1b-period-change-clock-errors`; `Kepler-1658 b` gives `−187 ± 94 ms/yr`, consistent with Vissapragada et al. 2022). Independent pixel-level re-reduction of TESS Sectors `65–66`, precision radial velocities, and future TESS seasons are required to test whether `TOI-905 b`'s timing curvature is astrophysical or instrumental.
