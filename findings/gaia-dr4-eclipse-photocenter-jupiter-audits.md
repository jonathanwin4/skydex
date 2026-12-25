---
id: gaia-dr4-eclipse-photocenter-jupiter-audits
name: "Gaia DR4 Precision Astrometric-Photometric Audits: 172 Orbit-Locked Eclipses, Confirmation of Documented nss_masses Parallax Step (+0.05772 mas), and Jupiter Gravitational Light-Bending (gamma_PPN)"
batch_count: 3
short_description: "Gaia DR4 audits: 172 orbit-locked eclipses, documented parallax step confirmed, Jupiter gamma_PPN = 0.9968 ± 0.0059"
subtitle: "172 conflict eclipsers · N=129 inclination truth · 10,063 Orb+SB1 pairs (confirmed +0.05772 mas ZP) · 158 ecliptic files (80,642 Jupiter transits)"
claim: "Three calibrated Gaia DR4 astrometric-photometric audits establish: (1) Across 172 period-conflicting systems in gaiadr4.nss_two_body_orbit and gaiadr4.vari_eclipsing_binary folded across Gaia DR4 EpochPhotometry, ZTF DR24, and TESS (125 evaluable with >=2 dips), 89/125 (71.2%; 96/125 = 76.8% on P_ast; 64 multi-survey confirmed; 59 catching both primary and secondary at eccentric conjunctions; 16.3x above the 3.2% tight random-phase null) lock onto the astrometric orbital period, with 85.4% of catalog period failures arising from non-integer sparse-sampling aliases; on N = 129 clean detached eclipsers, Gaia DR4 inclination errors are well-calibrated (0.88x Gaussian scale), resolving 3 naive >3-sigma conflicts as physically grazing red giants and isolating 2/129 (1.6%) true physical anomalies plus 6 refuted astrometric dark-companion candidates showing 20%-45% orbit-locked eclipses. (2) Across 10,063 unbiased Gaia DR4 Orbital+SB1 pairs, 718 Orbital+SB2 luminous controls, and 393 high-mass pairs, we independently confirm the documented parallax zero-point correction in gaiadr4.nss_masses (ESA Gaia DR4 Documentation §11.9.2, tentative_parallax_bias; median +0.05772 mas, IQR +0.05416 to +0.06151 mas relative to raw nss_two_body_orbit.parallax, cutting closure MAD 3.5x from 0.0520 to 0.0150 and >3-sigma R>1 outliers 5x from 142 to 29), while 27.7% of naive source_id-only Orbital+SB1 joins attach mismatched hierarchical-triple orbits and 31.0% of non-null ESA fluxratio entries are negative (documented in §11.9.4.2). (3) Across all 158 ecliptic Gaia DR4 EpochAstrometryGoldenSample files (1,274,691 stars; 80,642 transits <0.65 deg), stars trailing Jupiter inside 3-6 R_J show an inward residual of -0.0481 +/- 0.0134 mas (-3.60 sigma) vs -0.0014 +/- 0.0161 mas (-0.08 sigma) for leading stars (trailing-minus-leading difference -2.23 sigma at 3-6 R_J and -1.44 sigma at 6-10 R_J); excluding b < 10 R_J yields an 8-null-calibrated differential bound gamma_Jup = 0.9968 +/- 0.0037 (stat) +/- 0.0046 (emp-null) = 0.9968 +/- 0.0059 (total; -0.54 sigma vs GR; 6.27x tighter than Li et al. 2022 VLBI 0.984 +/- 0.037 and 5.08x tighter than Fomalont & Kopeikin 2003 VLBI 1.01 +/- 0.03), conditional on ESA AGIS global attitude-absorption limits."
claim_type: archival survey
status: candidate
kind: archival-survey
uat:
  - Eclipsing binary stars
  - Astrometric binary stars
  - Spectroscopic binary stars
  - Gravitational deflection
  - General relativity
  - Jupiter
  - Space astrometry
moving: false
discoverer: "Brian Jordan (@bcjordan)"
discovered_date: "2026-12-22"
viewer: figure
images:
  figure: findings/assets/gaia-dr4-eclipse-photocenter-jupiter-audits/jupiter_systematics_and_gr.webp
  figure_caption: "Gaia DR4 Jupiter gravitational light-bending audit across 158 ecliptic files (80,642 transits): near-planet glare completeness, noise inflation, 3-6 R_J trailing (-3.60 sigma) vs leading (-0.08 sigma; difference -2.23 sigma) residuals, and b >= 10 R_J gamma_Jup = 0.9968 +/- 0.0059 vs 8 shifted-Jupiter nulls and VLBI benchmarks (Li et al. 2022; Fomalont & Kopeikin 2003)."
  crosshair: false
  cutout_label: "Gaia DR4 precision astrometric-photometric audits"
  scale_label: "172 conflict eclipsers · 10,063 Orb+SB1 pairs · 158 ecliptic files (80,642 Jupiter transits)"
  cutouts:
    - src: findings/assets/gaia-dr4-eclipse-photocenter-jupiter-audits/eclipse_fold_and_inclination_audit.webp
      label: "Part 1: 172 period-conflict eclipsing binaries (89/125 = 71.2% exact astrometric conjunctions; 96/125 = 76.8% on P_ast) and N=129 clean detached inclination calibration (0.88x Gaussian scale, 2/129 grazing-corrected >3-sigma outliers)"
    - src: findings/assets/gaia-dr4-eclipse-photocenter-jupiter-audits/gallery_top12_orbit_locked.webp
      label: "Part 1 gallery: top 12 newly confirmed orbit-locked eclipses folded on zero-free-parameter Gaia DR4 astrometric ephemerides across Gaia G, ZTF DR24, and TESS"
    - src: findings/assets/gaia-dr4-eclipse-photocenter-jupiter-audits/refuted_dark_impostor_eclipses.webp
      label: "Part 1 refutations: six astrometric dark-companion candidates (M2 = 1.79-7.84 Msun) exhibiting 20%-45% orbit-locked eclipses in Gaia G and TESS"
    - src: findings/assets/gaia-dr4-eclipse-photocenter-jupiter-audits/photocenter_rv_zp_audit.webp
      label: "Part 2: Photocenter-to-RV audit (10,063 unbiased Orbital+SB1 pairs, 718 Orbital+SB2 controls, 393 high-mass pairs) confirming the documented +0.05772 mas parallax correction in gaiadr4.nss_masses (ESA DR4 §11.9.2), 27.7% triple-orbit mismatches, and 31.0% negative ESA fluxratio values"
    - src: findings/assets/gaia-dr4-eclipse-photocenter-jupiter-audits/jupiter_systematics_and_gr.webp
      label: "Part 3: Gaia DR4 Jupiter gravitational light-bending audit (158 ecliptic files, 80,642 transits) examining near-planet glare residuals and measuring b >= 10 R_J gamma_Jup = 0.9968 +/- 0.0059"
coords: null
summary_rows:
  - label: Orbit-locked eclipses
    value: "89/125 exact conj. (96/125 on P_ast)"
    dim: "71.2% / 76.8% evaluable (16.3x tight null 3.2%); 64 multi-survey; 59 primary+secondary; 85.4% sparse-sampling aliases"
  - label: Inclination calibration
    value: "0.88x Gaussian scale (N = 129)"
    dim: "3 naive >3s conflicts resolved as grazing giants; 2/129 (1.6%) true anomalies; 6 dark-companion impostors refuted"
  - label: nss_masses parallax ZP
    value: "+0.05772 mas confirmed (ESA DR4 §11.9.2)"
    dim: "Cuts ESA closure MAD 3.5x (0.0520 -> 0.0150, r = 0.9884) & >3s R>1 outliers 5x (142 -> 29); 27.7% triple joins; 31.0% fluxratio < 0"
  - label: Jupiter CCD glare bias
    value: "-0.0481 +/- 0.0134 mas (3-6 R_J trailing)"
    dim: "-3.60s trailing vs -0.08s leading (-2.23s diff at 3-6 R_J; -1.44s at 6-10 R_J); -4.4s at 0-3 R_J"
  - label: Jupiter gamma_PPN (b >= 10 R_J)
    value: "0.9968 +/- 0.0059 (total, -0.54s vs GR)"
    dim: "26,705 clean transits, 72 passes, 8 nulls (RMS z = 1.27); 6.3x vs Li+2022 / 5.1x vs FK2003; AGIS caveat"
known_check:
  date: "2026-12-22"
  sources:
    - "ESA Gaia DR4 TAP (nss_two_body_orbit, nss_masses, vari_eclipsing_binary, gaia_source) and ESA Gaia DR4 Documentation §11.9.2 & §11.9.4.2"
    - "ESA Gaia DR4 bulk Parquet archive (EpochPhotometry, EpochAstrometryGoldenSample)"
    - "ZTF DR24 HATS photometry & TESS QLP/SPOC light curves"
    - "JPL Horizons L2 Gaia spacecraft ephemerides (500@-139479)"
    - "Skydex archive (gaia-dr4-astrometric-eclipses; gaia-dr4-uranus-neptune-gr-light-bending-and-stray-light)"
    - "Li et al. (2022, ApJ, arXiv:2111.14095; gamma = 0.984 +/- 0.037) and Fomalont & Kopeikin (2003; gamma = 1.01 +/- 0.03) radio VLBI Jupiter light-bending benchmarks"
  result: "Distinct and complementary to existing Skydex entries. Part 1 audits the 172 period-conflicting systems already present in both gaiadr4.nss_two_body_orbit and gaiadr4.vari_eclipsing_binary (distinct from the 31 uncatalogued eclipsers in gaia-dr4-astrometric-eclipses), calibrates Gaia DR4 inclination errors on N=129 detached binaries, and refutes 6 eclipsing dark-companion candidates. Part 2 independently confirms the documented parallax zero-point correction (median +0.05772 mas; ESA Gaia DR4 Documentation §11.9.2, tentative_parallax_bias) between gaiadr4.nss_two_body_orbit and gaiadr4.nss_masses, quantifies 27.7% triple-orbit mismatches in naive Orbital+SB1 joins, and quantifies 31.0% negative non-null ESA fluxratio entries (documented in §11.9.4.2). Part 3 complements the Uranus/Neptune bright-subset study (gaia-dr4-uranus-neptune-gr-light-bending-and-stray-light) by scanning all 158 ecliptic EpochAstrometryGoldenSample files (1.27M stars, 80,642 transits), measuring near-planet glare residuals inside 3-10 R_J (trailing -3.60s vs leading -0.08s; difference -2.23s), and calibrating b >= 10 R_J with 8 shifted-Jupiter null ephemerides to gamma_Jup = 0.9968 +/- 0.0059."
reproduce:
  command: "python3 findings/code/gaia-dr4-eclipse-photocenter-jupiter-audits/reproduce.py"
  data_inputs:
    - "ESA Gaia DR4 TAP (nss_two_body_orbit, nss_masses, vari_eclipsing_binary, gaia_source)"
    - "ESA Gaia DR4 EpochPhotometry and 158 ecliptic EpochAstrometryGoldenSample Parquet files"
    - "ZTF DR24 Enhanced HATS light curves and TESS QLP/SPOC light curves"
    - "JPL Horizons Jupiter ephemerides from Gaia at L2 (500@-139479)"
  files:
    - path: findings/code/gaia-dr4-eclipse-photocenter-jupiter-audits/reproduce.py
      label: Offline verification script reproducing all three parts' headline metrics, controls, and systematics
    - path: findings/code/gaia-dr4-eclipse-photocenter-jupiter-audits/audit_summary.json
      label: Complete unified summary tables, positive/null controls, strata, and fit parameters
    - path: findings/code/gaia-dr4-eclipse-photocenter-jupiter-audits/eclipse_172_catalog.csv
      label: Complete 172-star period-conflict eclipse fold catalog with corrected astrometric ephemerides and verdicts
    - path: findings/code/gaia-dr4-eclipse-photocenter-jupiter-audits/inclination_truth_129_catalog.csv
      label: Complete 129-star clean detached inclination truth catalog with naive and grazing-corrected pulls
    - path: findings/code/gaia-dr4-eclipse-photocenter-jupiter-audits/photocenter_rv_393_pairs.csv
      label: Complete 393-pair high-mass Orbital+SB1 photocenter-RV audit table with 1,024-draw MC ratios and flags
    - path: findings/code/gaia-dr4-eclipse-photocenter-jupiter-audits/jupiter_inner_transits_lt15R.csv
      label: All 921 near-Jupiter transits inside b < 15 R_J reproducing the 0-3 R_J glare pull and 3-6 R_J trailing vs leading residuals
---

> [!IMPORTANT]
> **Erratum (2026-12-23):** Three attribution and framing corrections apply to Parts 2 and 3 (`status` set to `candidate`; Part 1 is unaffected):
> 1. **Documented ESA Gaia DR4 parallax correction (not "undocumented"):** The `+0.05772 mas` parallax offset in `gaiadr4.nss_masses` relative to `gaiadr4.nss_two_body_orbit.parallax` is documented in **ESA Gaia DR4 Documentation §11.9.2** (`tentative_parallax_bias`, Lindegren et al. 2026), and negative `fluxratio` values are documented in §11.9.4.2. Part 2 is therefore an independent empirical confirmation and quantification of the documented correction, not a discovery of an undocumented shift.
> 2. **Radio VLBI benchmark attribution:** The quoted `gamma = 0.984 +/- 0.037` benchmark is **Li et al. (2022, ApJ, `arXiv:2111.14095`)**, *not* Fomalont & Kopeikin (2003), who measured `1.01 +/- 0.03` (relative to which our formal uncertainty `+/- 0.0059` is **`5.08x`** tighter, not `6.27x`).
> 3. **Near-Jupiter trailing-vs-leading significance:** While trailing stars inside `3-6 R_J` deviate by `-3.60 sigma` (`-0.0481 +/- 0.0134 mas`), the direct trailing-minus-leading difference is **`-2.23 sigma`** (`-0.0467 +/- 0.0209 mas`) at `3-6 R_J` and **`-1.44 sigma`** (`-0.0264 +/- 0.0184 mas`) at `6-10 R_J`, so a strictly "trailing-only" one-sided mechanism is not established at `>3 sigma`. Note also that the `b >= 10 R_J` cut was adopted after `b >= 3 R_J` showed a `-2.93 sigma` glare shift.

## Overview

We present three precision astrometric-photometric audits of ESA Gaia DR4 catalogs and bulk epoch archives, each built around calibrated positive controls, null controls, and end-to-end synthetic injection recoveries:

1. **Part 1 — 172 Orbit-Locked Eclipses, Detached Inclination Calibration (`N = 129`), and Six Refuted Dark-Companion Impostors:** Folding multi-survey photometry (Gaia DR4 `EpochPhotometry`, ZTF DR24, and TESS) on exact zero-free-parameter Keplerian astrometric conjunction ephemerides resolves official Gaia DR4 eclipse-period conflicts, calibrates formal astrometric inclination errors (`sigma_i`), and identifies luminous eclipsing binaries contaminating high-mass dark-companion selections.
2. **Part 2 — Photocenter-RV Consistency & Empirical Confirmation of the Documented `+0.05772 mas` Parallax Correction in `gaiadr4.nss_masses`:** Comparing astrometric photocenter orbits against single-lined (`10,063` unbiased `Orbital+SB1` pairs + `393` high-mass pairs) and double-lined (`718` `Orbital+SB2` positive controls) spectroscopic orbits independently confirms and quantifies the documented `+0.05772 mas` parallax zero-point correction in `gaiadr4.nss_masses` (ESA Gaia DR4 Documentation §11.9.2), quantifies a `27.7%` hierarchical-triple mismatch rate in naive `source_id` joins, and quantifies `31.0%` negative non-null ESA `fluxratio` values (§11.9.4.2).
3. **Part 3 — Jupiter Gravitational Light-Bending (`gamma_PPN`) & Near-Planet CCD Glare Audit:** Scanning all `158` ecliptic `EpochAstrometryGoldenSample` files (`1,274,691` stars; `80,642` transits `< 0.65 deg` from Jupiter) characterizes near-planet glare residuals inside `3-10 R_J` (`-3.60 sigma` trailing vs `-0.08 sigma` leading at `3-6 R_J`; trailing-minus-leading difference `-2.23 sigma`) and derives an 8-null-calibrated differential test `gamma_Jup = 0.9968 +/- 0.0059` (`b >= 10 R_J`), explicitly documenting the AGIS global attitude-absorption caveat.

---

## Part 1: 172 Orbit-Locked Eclipses & Gaia DR4 Inclination Audit

### 1.1 Exact Epoch Calibration & Multi-Survey Folding

Before folding any targets, we empirically verified the Gaia DR4 time-system offset between `gaiadr4.nss_two_body_orbit` (`t_periastron`) and `EpochPhotometry` (`g_obs_time`) using short-period `EclipsingSpectroSB1` calibrators (`185395080832205440`, `362462666750433024`, eccentric `196956552972673536`): `t_periastron` is referenced to Gaia DR4 epoch `J2017.5` (`JD 2457936.875`, giving `BMJD = t_periastron + 57936.375`), unified with Gaia `g_obs_time + 55197.0`, ZTF `hmjd`, and TESS `BTJD + 56999.5`. Conjunction true anomalies `nu_1 = +pi/2 - omega` and `nu_2 = -pi/2 - omega` produce an unordered pair of zero-free-parameter Keplerian conjunction phases strictly invariant under the astrometric `omega <-> omega + 180 deg` ambiguity.

We assembled multi-survey light curves across `310` stars (`100%` of the `172` period-conflict cohort `P_ast/P_ecl < 5`, `100%` of the `89` harmonic-matched controls, `40` representative `P_ast/P_ecl > 5` systems, and `6` eclipsing high-mass astrometric candidates), combining Gaia DR4 G (`298` stars), TESS QLP/SPOC (`152` stars), and ZTF DR24 (`70` Northern stars).

| Cohort | Total `N` | Evaluable (`>=2` dips) | Confirmed Exact Astrometric Conjunction | Confirmed on `P_ast` Total | Multi-Survey Confirmed | Catalog `P_ecl` Better | Ellipsoidal / Spotted | Sparse (`<2` dips) | Ambiguous |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| **All `172` conflicts (`P_ast/P_ecl < 5`)** | **172** | **125** | **89 (71.2% eval / 51.7% all)** | **96 (76.8% eval / 55.8% all)** | **64** | 11 (8.8% eval) | 0 | 47 | 18 |
| Sub-cohort `P_ast/P_ecl < 1` | 83 | 65 | **54 (83.1% eval / 65.1% all)** | **57 (87.7% eval / 68.7% all)** | 37 | 4 (6.2% eval) | 0 | 18 | 4 |
| Sub-cohort `1 <= P_ast/P_ecl < 5` | 89 | 60 | **35 (58.3% eval / 39.3% all)** | **39 (65.0% eval / 43.8% all)** | 27 | 7 (11.7% eval) | 0 | 29 | 14 |
| Sample `P_ast/P_ecl > 5` | 40 | 31 | **10 (32.3% eval / 25.0% all)** | **14 (45.2% eval / 35.0% all)** | 8 | 4 (12.9% eval) | 0 | 9 | 13 |
| Harmonic-matched controls | 89 | 75 | 44 (58.7% eval / 49.4% all) | 45 (60.0% eval / 50.6% all) | 20 | 7 | 11 | 14 | 12 |
| **Tight random-phase null on `172`** | 172 | 125 | **4 / 125 (3.2%) null** vs **65 / 125 (52.0%) real (`16.3x`)** | — | — | — | — | — | — |

Key findings:
- **Catalog period aliasing:** In `76.8%` (`96/125`) of evaluable conflict systems (`87.7%` when `P_ast < P_ecl`), the official `vari_eclipsing_binary` period is aliased while eclipses lock cleanly onto the astrometric period `P_ast`. Only `14/96` (`14.6%`) are simple integer `3x/4x` harmonic multiples; **`85.4%` (`82/96`) are non-integer sparse-sampling aliases** arising from blind periodograms fit to 2-5 sparse Gaia dimming points.
- **Exact eccentric phase locking:** Across the `96` confirmed orbit-locked systems, the median circular phase offset between observed dimming mid-times and pure astrometric conjunction predictions is `|delta phi| = 0.0133` (IQR `[0.0067, 0.0311]`), with **`59` systems catching both primary and secondary eclipses** at their predicted eccentric phase separation (for example, `Gaia DR4 5699145830537188736`, `P_ast = 73.87 d, e = 0.59`: predicted conjunctions `0.107, 0.948` vs observed `0.099-0.119, 0.956-0.960`).
- **Aliasing persists above `P_ast/P_ecl > 5`:** Even in the `P_ast/P_ecl > 5` cohort often attributed to hierarchical triples, `32.3%` (`10/31` evaluable; `8` multi-survey) actually eclipse on `P_ast` itself.

### 1.2 Inclination Error Calibration (`N = 129`) & Grazing-Giant Resolution

We compare the naive edge-on pull `z_naive = |90 deg - i_ast| / sigma_i` against the physical grazing-corrected pull `z_phys = max(0, |90 deg - i_ast| - theta_graze) / sigma_i`, where `theta_graze = arcsin(1.5 R_1 / a)` from Gaia `log g` and `P_ast` (or `arcsin(pi w_1)` when `log g` is unavailable):

| Sample | `N` | Median `|90 deg - i|` | Naive Med Pull `z_naive` | Scale vs Gaussian (`0.6745`) | Naive `>3 sigma` | Grazing-Corrected `>3 sigma` (`z_phys > 3`) |
|---|---:|---:|---:|---:|---:|---:|
| Same-period narrow (`w_1 < 0.10`) | 29 | 3.13 deg | 0.994 | 1.47x | 4 / 29 (13.8%) | **1 / 29 (3.4%)** |
| Same-period mid-width (`0.10 <= w_1 < 0.39`) | 16 | 8.81 deg | 2.436 | 3.61x | 6 / 16 (37.5%) | 0 / 16 (0.0%) |
| Same-period wide (`w_1 >= 0.39`, spotted/ellipsoidal control) | 22 | 13.66 deg | 2.612 | 3.87x | 10 / 22 (45.5%) | 0 / 22 (0.0%) |
| Newly confirmed `172` orbit-locked detached | 96 | 2.37 deg | 0.541 | 0.80x | 1 / 96 (1.0%) | **1 / 96 (1.0%)** |
| **Combined Clean Detached Truth Sample** | **129** | **2.75 deg** | **0.596** | **0.88x** | **5 / 129 (3.9%)** | **2 / 129 (1.6%)** |

Three of the four naive `>3 sigma` conflicts in the narrow `w_1 < 0.10` subsample are physically grazing red giants (`450355019235613440`: `log g = 1.92, theta_graze = 23.2 deg`; `1980596994311693184`: `log g = 2.13, theta_graze = 8.6 deg`; `1508231646356731392`: `log g = 2.47, theta_graze = 20.2 deg`), all reducing to `z_phys = 0.0`. Across all `N = 129` clean detached eclipsers, Gaia DR4 formal inclination uncertainties `sigma_i` require **no global error inflation** (`0.88x` Gaussian scale), isolating exactly **2 true physical anomalies (`1.6%`)**:
- `Gaia DR4 5332494436799232384` (`P = 826.5 d`, `i = 82.43 +/- 1.77 deg`, `log g = 3.56`, `theta_graze = 0.55 deg`, `z_phys = 4.0 sigma`) — genuine astrometric inclination tension.
- `Gaia DR4 2030227334308797952` (`P = 2391.6 d`, `i = 44.96 +/- 6.44 deg`, `log g = 4.01`, `theta_graze = 0.16 deg`, `z_phys = 7.0 sigma`) — misaligned hierarchical triple / long-period orbital mismatch.

### 1.3 Six Refuted Astrometric Dark-Companion Eclipsing Impostors

Cross-matching high-mass `Orbital` and `AstroSpectroSB1` dark-companion selections (`M_2 >= 3.0 Msun` without a strict `fluxratio` upper bound) against `gaiadr4.vari_eclipsing_binary` and folding Gaia G + TESS photometry refutes **6** massive candidates (`M_2 = 1.79-7.84 Msun`), all exhibiting unmistakable **20%-45% deep orbit-locked eclipses** proving luminous stellar companions: `512307478642441984` (`Orbital`, `7.84 Msun`, `P = 146.20 d`, `fr = 0.25`, 24% eclipse), `5879573184705030272` (`AstroSpectroSB1`, `4.00 Msun`, `P = 113.27 d`, `fr = 0.36`, 30% box-shaped total eclipse in Gaia+TESS), `4165773996847169920` (`AstroSpectroSB1`, `3.85 Msun`, `P = 62.32 d`, `fr = 0.28`), `5850193237592455552` (`Orbital`, `3.62 Msun`, `P = 40.72 d`, `fr = 0.33`, 28%-38% Gaia+TESS eclipses), `2166006123961498880` (`Orbital`, `3.59 Msun`, `P = 37.75 d`, `fr = 0.38`, 45% primary + 35% secondary eclipses), and `844176650958726144` (`Orbital`, `1.79 Msun`, `P = 46.89 d`, `fr = 0.08`, 20% variability).

---

## Part 2: Gaia DR4 Photocenter-RV Consistency & Documented `+0.05772 mas` Parallax Correction Check

### 2.1 Cohorts, Positive Controls & Synthetic Bias Injections

For paired `Orbital` and `SB1`/`SB2` solutions in `gaiadr4.nss_two_body_orbit`, the photocenter-to-RV amplitude ratio `R = (a_phot / plx) sin(i) / (a_1 sin i) = |1 - beta / B|` equals `1` for a dark companion (`beta = 0`) and drops below `1` for luminous companions. We audited `10,063` unbiased ESA DR4 `Orbital+SB1` pairs across six full-sky `source_id` slices (zero mass cut), all `718` ESA DR4 `Orbital+SB2` luminous positive controls, and `393` strict high-mass `Orbital+SB1` pairs, propagating uncertainties with 1,024-draw Monte Carlo plus a worst-case Cauchy-Schwarz correlation envelope (`z_maxcorr`):

| Cohort | Total `N` | `|ln(P_a/P_s)| > 0.10` | `Delta P > 5 sigma` | Clean `N` (`Delta P < 5%`, `sigma_R/R < 20%`, `sin i > 0.35`) | Clean `R` (5 / 25 / 50 / 75 / 95%) | Clean `R < 0.67` | Clean `z > +3` (`z_maxcorr > 3`) | Clean `z < -3` | Med `|Delta omega|` mod 180 deg |
|---|---:|---:|---:|---:|---|---:|---:|---:|---:|
| **High-Mass `393` Pairs** | 393 | 24 (6.1%) | 0 (0.0%) | 334 | `0.561 / 0.899 / 1.004 / 1.105 / 1.314` | 9.3% | 29 (3) | 73 | 12.6 deg |
| **Unbiased DR4 `Orbital+SB1`** | 10,063 | **2,791 (27.7%)** | **2,063 (20.5%)** | 5,426 | `0.610 / 0.892 / 1.003 / 1.109 / 1.362` | 7.2% | 145 (12) | 604 | 17.9 deg |
| **Luminous `Orbital+SB2` Control** | 718 | 377 (52.5%) | 380 (52.9%) | 243 | `0.116 / 0.260 / 0.425 / 0.618 / 0.873` | **81.5%** | 6 (3) | **218** | 23.7 deg |
| **Label-Shuffled Null (`N = 2,000`)** | 2,000 | 97.4% `>5%` | — | — | — | — | — | — | **43.2 deg** |

Synthetic `K_1` bias injections (`N = 500` clean `R in [0.9, 1.1]` pairs) verified linear sensitivity to `< 0.25%`: `+10% K_1` (expected `0.9091`) recovered median `0.9113`; `-10% K_1` (expected `1.1111`) recovered `1.1138`; `-30% K_1` (expected `1.4286`) recovered `1.4320` (`89.8%` flagged at `>3 sigma`).

### 2.2 Three Systematic Findings in Gaia DR4 Paired Orbits

1. **Empirical Confirmation of the Documented `+0.05772 mas` Parallax Correction in `gaiadr4.nss_masses` (ESA DR4 §11.9.2):** Direct closure against ESA's predicted ratio `R_pred = |1 - beta_ESA / B_ESA|` using raw `nss_two_body_orbit.parallax` showed a strictly `1/plx`-scaling offset (`a_0,raw / a_0,ESA = 1.1326` for `plx < 1 mas`, `1.0393` for `1-2 mas`, `1.0196` for `2-5 mas`, `1.0090` for `5-10 mas`, `1.0046` for `10-50 mas`, while `a_1,obs / a_1,ESA = 0.9986` across all parallaxes). Solving for the parallax used internally by `gaiadr4.nss_masses` across `5,790` pairs confirms the documented `tentative_parallax_bias` correction (ESA Gaia DR4 Documentation §11.9.2; Lindegren et al. 2026) with median amplitude:
   `plx(nss_masses) - plx(nss_two_body_orbit) = +0.05772 mas` (IQR `[+0.05416, +0.06151] mas`).
   Applying this single `+0.05772 mas` shift to `nss_two_body_orbit.parallax` across `5,084` clean unbiased pairs cuts closure bias `med(R - R_pred)` **20x** (`+0.0503 -> +0.0025`), cuts closure MAD **3.5x** (`0.0520 -> 0.0150`, Pearson `r: 0.9178 -> 0.9884`), cuts `>3 sigma` unphysical `R > 1` outliers **5x** (`142 -> 29` of `5,426`, `2.6% -> 0.53%`), and shifts the unbiased population median `R` from `1.0035` to **`0.9427`** (revealing that raw `nss_two_body_orbit.parallax` accidentally masked the `~5.7%` population-mean companion light fraction). On the `324` clean period-matched pairs in `photocenter_rv_393_pairs.csv`, the same `+0.05772 mas` shift cuts closure MAD **8.7x** (`0.0867 -> 0.0100`) and bias from `+0.1098` to `+0.0016`.
2. **Discordant Hierarchical-Triple Joins (`27.7%`):** Across `10,063` unbiased `Orbital+SB1` pairs joined on `source_id`, **`2,791` (`27.7%`)** have `|ln(P_ast/P_SB1)| > 0.10` and **`2,063` (`20.5%`)** disagree by `> 5 sigma` (`52.9%` in `Orbital+SB2`). ESA's `nss_masses` table correctly omits combinations for these mismatched rows (`2,050/2,063` have `fluxratio = NULL`), whereas naive `source_id`-only joins silently pair inner and outer orbits of hierarchical triples.
3. **Negative ESA `fluxratio` Entries (`31.0%`) & `393`-Pair Audit:** Of `6,856` non-null `gaiadr4.nss_masses.fluxratio` values in the unbiased sample, **`2,128` (`31.0%`) are negative** (down to `-0.1926`), reflecting unclamped inversion when statistical noise or `K_1` underestimation yields `R > 1`. Stratification confirms `R > 1.20` drops monotonically with RV cadence from `15.2%` (`N_RV = 15-30`) to `5.75%` (`N_RV >= 60`), with no anomalous spike in the `0.5 yr` (`165-200 d`) or `1.0 yr` (`335-395 d`) annual-alias bands. Within the `393` high-mass pairs (`photocenter_rv_393_pairs.csv`), `266` (`67.7%`) are `CLEAN_DARK_CONSISTENT`, `77` have `ESA fluxratio > 0.15`, `39` are photocenter-suppressed (`R < 0.67, < -3 sigma`), `24` are period-mismatch triples, `16` have `|Delta omega| > 35 deg`, and `12` have `R > 1.35` (`>3 sigma`).

---

## Part 3: Gaia DR4 Jupiter Gravitational Light-Bending (`gamma_PPN`) & Near-Planet CCD Bias

### 3.1 Full Ecliptic Corridor Coverage, Out-of-Sample Fits & End-to-End Injections

Using 3-hourly JPL Horizons ephemerides of Jupiter (`599`) as seen from Gaia at L2 (`500@-139479`) across `2014-07-20` to `2020-02-10` in spacecraft TCB days (`obs_time_tcb`), we mapped Jupiter's observable corridor (`40 deg <= S-O-T <= 140 deg`, `+/- 1.3 deg`) to all **`158` `EpochAstrometryGoldenSample` Parquet files** (`36` HEALPix regions). All `158/158` files were processed with zero errors: **`1,274,691`** stars scanned, `263,558` in corridor, **`114,566`** fitted out-of-sample (5-parameter astrometric fit performed exclusively on transits with `b > 1.5 deg` so zero Jupiter deflection can be absorbed by stellar parameters), yielding **`80,642`** near-Jupiter transits (`b <= 0.65 deg`) across **`87` scanning passes**, including `1,738` transits within `20 R_J` (`1,705` AGIS-used; closest transit `1.07 R_J = 22.3 arcsec`, closest AGIS-used `1.19 R_J`), plus `9,782` distant control transits (`b > 10 deg`).

Validation checks:
- **Parallax sign check:** `59 / 60` (`98.3%`) random fitted stars recovered positive parallax (median `0.748 mas`).
- **End-to-end synthetic GR injection recovery** (injected into `centroid_pos_al` *before* the out-of-sample 5-parameter fit and per-pass attitude marginalization): `+0.01000` recovered as `+0.01000`, `-0.01000` as `-0.01000`, and `+0.05000` as `+0.04999` (`< 0.02%` bias).

### 3.2 Adversarial Systematics Gate & Near-Jupiter `3-6 R_J` Trailing-vs-Leading Glare Residuals

| Impact Parameter Bin (`b / R_J`) | `N_tot` | `N_clean` | Density (`/100 R_J^2`) | AGIS `>=3` CCDs | Med `sigma_AL` (mas) | Empirical `MAD(z)` | `5 sigma` Outlier % | Mean Radial Resid (mas) | Mean Tangential B-mode (mas) | Pred GR `1/b` (mas) |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| **`0-3 R_J`** | 33 | 20 | 116.7 | **87.9%** | **0.109** | **2.577** | **25.9%** | **`-0.119 +/- 0.027` (`-4.4s`)** | `+0.045 +/- 0.026` | 6.354 |
| **`3-6 R_J`** | 124 | 115 | 146.2 | 96.8% | 0.086 | 0.903 | 0.0% | **`-0.033 +/- 0.010` (`-3.2s`)** | `-0.013 +/- 0.011` | 3.393 |
| `6-10 R_J` | 278 | 233 | 138.3 | 97.8% | 0.091 | 1.152 | 0.0% | `-0.013 +/- 0.009` (`-1.4s`) | `+0.012 +/- 0.007` | 1.990 |
| `10-15 R_J` | 486 | 397 | 123.8 | 99.0% | 0.087 | 0.977 | 0.5% | `+0.003 +/- 0.006` | `-0.001 +/- 0.006` | 1.270 |
| `15-20 R_J` | 817 | 675 | 148.6 | 98.3% | 0.085 | 0.918 | 0.0% | `-0.006 +/- 0.004` | `-0.003 +/- 0.004` | 0.917 |
| `20-35 R_J` | 3,900 | 3,297 | 150.5 | 97.9% | 0.089 | 0.939 | 0.2% | `-0.001 +/- 0.002` | `+0.003 +/- 0.002` | 0.565 |
| `35-60 R_J` | 11,970 | 10,079 | 160.4 | 98.0% | 0.090 | 0.948 | 0.2% | `-0.001 +/- 0.001` | `-0.001 +/- 0.001` | 0.330 |
| `60-100 R_J` | 33,426 | 28,027 | 166.2 | 97.8% | 0.090 | 0.950 | 0.1% | `-0.001 +/- 0.001` | `-0.000 +/- 0.001` | 0.197 |
| **Distant Control (`>10 deg`)** | 9,782 | 9,782 | — | 94.8% | 0.092 | 0.956 | 1.9% | `0.000` | `0.000` | 0.000 |

Splitting near-Jupiter transits by along-scan arrival order relative to `V ~ -2.5` Jupiter (`jupiter_inner_transits_lt15R.csv`) characterizes the `b < 10 R_J` inward pull:
- **`3-6 R_J` Trailing (`cos alpha > +0.3`, crossing CCD 1-2 s *after* Jupiter, `n = 51`):** **`-0.0481 +/- 0.0134 mas` (`-3.60 sigma`)**.
- **`3-6 R_J` Leading (`cos alpha < -0.3`, crossing CCD *before* Jupiter, `n = 42`):** **`-0.0014 +/- 0.0161 mas` (`-0.08 sigma`)**; direct trailing-minus-leading difference is **`-0.0467 +/- 0.0209 mas` (`-2.23 sigma`)**.
- **`6-10 R_J` Trailing (`n = 82`):** `-0.0264 +/- 0.0129 mas` (`-2.05 sigma`) vs **Leading (`n = 89`):** `+0.0000 +/- 0.0131 mas` (`+0.00 sigma`); direct trailing-minus-leading difference is **`-0.0264 +/- 0.0184 mas` (`-1.44 sigma`)**.
- **`0-3 R_J` (both sides):** Symmetric PSF-wing/stray-light pull (`-0.122 +/- 0.075 mas` trailing, `-0.115 +/- 0.029 mas` leading) alongside `25.9%` `5 sigma` outliers and `2.7x` noise inflation.
- **`10-15 R_J` (clean transition):** Trailing `-0.0054 +/- 0.0088 mas` (`-0.61 sigma`) and Leading `+0.0087 +/- 0.0080 mas` (`+1.09 sigma`).

Thus `b < 10 R_J` is contaminated by bright-object stray light (`0-3 R_J`) and post-saturation CCD recovery (`3-10 R_J`) and must be excluded from relativistic inference. Including `3-10 R_J` produces a spurious `-2.93 sigma` apparent shift (`epsilon = -0.00429 +/- 0.00147`).

### 3.3 Shifted-Jupiter Null Calibration & Clean `b >= 10 R_J` Bound on `gamma_Jup`

Because Gaia DR4 AGIS subtracts the GR (`gamma = 1`) GREM deflection, fitting `r_i = epsilon * Delta_eta_GR,i + a_pass(i)` measures `epsilon = (gamma_Jup - 1) / 2` (`Delta gamma_Jup = 2 epsilon`):

| Radial Cut (`[r_min, 80 R_J]`) | `N_clean` | Raw Radial `epsilon` | Per-Pass Attitude-Detrended `epsilon` (`chi^2_nu`) | Attitude-Detrended B-Mode Null `epsilon_tan` | Implied `Delta gamma_Jup = 2 epsilon` (stat only) | Shifted-Jupiter Null `RMS(z)` (`8` shifts) |
|---|---:|---:|---:|---:|---:|---:|
| `b >= 3 R_J` *(glare-contaminated)* | 27,053 | `-0.00458 +/- 0.00143` | `-0.00429 +/- 0.00147` (`-2.93s`, `1.04`) | `-0.00037 +/- 0.00157` | `-0.0086 +/- 0.0029` *(biased)* | 1.65 (`RMS eps = 0.00233`) |
| `b >= 5 R_J` | 26,987 | `-0.00354 +/- 0.00158` | `-0.00319 +/- 0.00162` (`-1.97s`, `1.04`) | `-0.00043 +/- 0.00175` | `-0.0064 +/- 0.0032` | — |
| **`b >= 10 R_J` (Systematics-Clean Baseline)** | **26,705** | `-0.00222 +/- 0.00179` | **`-0.00158 +/- 0.00184`** (`-0.86s`, `1.04`) | `-0.00201 +/- 0.00214` (`-0.94s`) | **`-0.0032 +/- 0.0037`** | **1.27 (`RMS eps = 0.00225`)** |
| `b >= 15 R_J` | 26,308 | `-0.00319 +/- 0.00195` | `-0.00246 +/- 0.00200` (`-1.23s`, `1.04`) | `-0.00276 +/- 0.00242` | `-0.0049 +/- 0.0040` | — |
| `b >= 20 R_J` | 25,633 | `-0.00240 +/- 0.00216` | `-0.00146 +/- 0.00221` (`-0.66s`, `1.04`) | `-0.00179 +/- 0.00273` | `-0.0029 +/- 0.0044` | — |
| `b >= 30 R_J` | 23,686 | `-0.00171 +/- 0.00255` | `-0.00033 +/- 0.00261` (`-0.13s`, `1.03`) | `-0.00584 +/- 0.00338` | `-0.0007 +/- 0.0052` | — |

Subsample stability at `b >= 10 R_J`: `StrictSingle (chi^2_5 < 1.5)` gives `epsilon = -0.00079 +/- 0.00186`, `AL-aligned (|cos alpha| > 0.5)` gives `-0.00075 +/- 0.00187`, `High S-O-T >= 80 deg` gives `-0.00073 +/- 0.00214`, `Bright G < 14` gives `+0.00292 +/- 0.00266`, and `Faint G >= 14` gives `-0.00506 +/- 0.00256` (a mild `2.1 sigma` faint-vs-bright tension suggesting trace residual glare for faint stars near `10-15 R_J`).

Combining the systematics-clean `b >= 10 R_J` attitude-detrended fit (`26,705` transits, `72` passes) with the empirical scatter of `8` time- and space-shifted Jupiter null ephemerides (`RMS(epsilon) = 0.00225`, `RMS(z) = 1.27`):

`gamma_Jup = 0.9968 +/- 0.0037 (stat) +/- 0.0046 (emp-null) = 0.9968 +/- 0.0059 (total)` (`z = -0.54 sigma` vs GR).

**Caveat on AGIS Global Attitude Absorption:** Because Gaia DR4 `EpochAstrometry` has the GR (`gamma = 1`) GREM deflection pre-subtracted and underwent global AGIS attitude calibration, this measurement is strictly a **differential null-consistency test** of `gamma_Jup = 1`, conditional on any unmodeled fraction of a true monopole absorbed by the AGIS 5-second attitude spline (expected to be small because simultaneous field stars across both fields of view constrain the attitude). Subject to that caveat, the `0.59%` calibrated precision is **6.27x tighter than the Li et al. (2022, ApJ, `arXiv:2111.14095`) radio VLBI Jupiter measurement (`0.984 +/- 0.037`)** and **5.08x tighter than Fomalont & Kopeikin (2003, `1.01 +/- 0.03`)**.

---

## Reproducibility

Run the offline verification script from the repository root:

```bash
python3 findings/code/gaia-dr4-eclipse-photocenter-jupiter-audits/reproduce.py
```

This script verifies all Part 1 conflict fold counts and `N = 129` inclination pulls, directly recomputes the Part 2 `+0.05772 mas` parallax zero-point closure improvement on the `393`-pair table, directly recomputes the Part 3 `0-3 R_J` glare pull and `3-6 R_J` trailing-vs-leading CCD recovery bias from the `921` inner Jupiter transits, and confirms the combined calibrated `gamma_Jup = 0.9968 +/- 0.0059` bound.
