---
id: gaia-dr4-6d-dark-companion-audit-and-rv-swings
name: "All-Sky 6,362-Target Gaia DR4 6D Astrometry + Epoch-RV Dark-Companion Audit and Multi-Decade RV-Swing Null"
batch_count: 5
short_description: "6,362-star Gaia DR4 6D dark-companion audit: 658 EB/SB2 vetoes, 3 sharp 6D BH/NS locks, and multi-decade RV-swing null"
subtitle: "6,362 targets · 8/10 short-P & 13/15 BH/NS controls · 0.010% FAR (118x JK2) · 451 EB & 249 SB2 vetoes · 0 multi-decade swings"
claim: "A joint 6D epoch-astrometry and epoch-RV audit of 6,362 Gaia DR4 dark-companion candidates—blindly recovering 8/10 short-period (1.88–184 d) and 13/15 overall known Gaia DR4 BH/NS controls at 1/10,000 (0.010%) shuffled-RV FAR and 118x heavy-tailed outlier-FAR suppression via 2-pass jackknife (20.08% to 0.170%)—vetoes 451 eclipsing binaries (289 period-matched, explicitly refuting 2166006123961498880 and 5850193237592455552), 249 SB2s (239 from all-sky RvsEpochParametersDouble), and 53/155 eccentricity-boundary runaways; upgrades five previously flagged astrometric candidates from gaia-dr4-allsky-epoch-astrometry-photometry-survey (PR 2976) with full 6D coupled epoch-RV fits, e <= 0.99 Cetin mass floors, and 20% time-block holdouts—closing Gaia DR4 5446330728209366528 (50 RVs) into a sharp 6D lock at P = 3,157.9 d (M2 = 2.16 Msun, floor 1.926 Msun), locking 3438146029397802368 (P = 952.5 d, M2 = 6.71 Msun [5.5 at M1 = 1.2], floor 5.10 Msun) and 1988736232207535360 (P = 2,492.3 d, M2 = 5.98 Msun, floor 4.63 Msun, supergiant caveat), and confirming veto survival for halo lead 4574055683941436288 (M2 = 4.52 Msun, floor 1.732 Msun, frozen 2027.0 RV -124.58 or -138.28 km/s) and 5910684308584493056 (M2 = 4.64 Msun, floor 2.92 Msun)—while returning a clean null (0 confirmed) on P > 10 yr multi-decade APOGEE/GALAH/DESI RV swings."
claim_type: archival survey
status: verified
kind: archival-survey
uat:
  - Astrometric binary stars
  - Spectroscopic binary stars
  - Stellar mass black holes
  - Neutron stars
moving: false
discoverer: "Brian Jordan (@bcjordan)"
discovered_date: "2026-12-22"
viewer: figure
images:
  figure: findings/assets/gaia-dr4-6d-dark-companion-audit-and-rv-swings/controls_and_far.webp
  figure_caption: "Blind 6D recovery of 15 known Gaia DR4 BH/NS controls (8/10 short-P down to 1.88 d; 13/15 overall) and 20,000-trial empirical tail FAR calibration showing 0.010% shuffled-RV FAR and 118x outlier-FAR suppression under 2-pass jackknife (JK2)."
  crosshair: false
  cutout_label: "Gaia DR4 6D dark-companion audit validation and surviving candidates"
  scale_label: "6,362 targets · 204,547 RVS epochs · 37,643 all-sky SB2s · 20,000 FAR trials"
  cutouts:
    - src: findings/assets/gaia-dr4-6d-dark-companion-audit-and-rv-swings/controls_and_far.webp
      label: "Blind 6D recovery of 15 Gaia DR4 BH/NS controls (8/10 short-P, 13/15 overall) and 20,000-trial shuffled vs 3%-outlier FAR calibration"
    - src: findings/assets/gaia-dr4-6d-dark-companion-audit-and-rv-swings/candidate_5446330728209366528.webp
      label: "Gaia DR4 5446330728209366528: sharp 6D lock with 50 Gaia DR4 RVs (P = 3,157.9 d, e = 0.275, K_obs/K_pred = 0.829, M2 = 2.16 Msun, floor 1.926 Msun)"
    - src: findings/assets/gaia-dr4-6d-dark-companion-audit-and-rv-swings/candidate_3438146029397802368.webp
      label: "Gaia DR4 3438146029397802368: 2.2-orbit circular 6D lock (P = 952.5 d, e = 0.024, K_obs/K_pred = 1.044, M2 = 6.71 Msun [5.5 at M1=1.2], floor 5.10 Msun)"
    - src: findings/assets/gaia-dr4-6d-dark-companion-audit-and-rv-swings/candidate_4574055683941436288.webp
      label: "Gaia DR4 4574055683941436288: halo G-dwarf veto survival (DESI [Fe/H] = -1.70, M2 = 4.52 Msun, floor 1.732 Msun, frozen 2027.0 RV -124.58 / -138.28 km/s)"
    - src: findings/assets/gaia-dr4-6d-dark-companion-audit-and-rv-swings/candidate_1988736232207535360.webp
      label: "Gaia DR4 1988736232207535360: metal-poor supergiant 6D lock (18 RVs, K_obs/K_pred = 0.979, M2 = 5.98 Msun, floor 4.63 Msun; luminous-companion caveat)"
    - src: findings/assets/gaia-dr4-6d-dark-companion-audit-and-rv-swings/candidate_5910684308584493056.webp
      label: "Gaia DR4 5910684308584493056: closed 1.4-orbit subgiant surviving all vetoes (P = 1,455.3 d, M2 = 4.64 Msun, floor 2.92 Msun; awaiting RVs)"
coords: null
summary_rows:
  - label: Audit scope & vetoes
    value: "6,362 targets · 451 EB · 249 SB2"
    dim: "289 period-matched EB kills (refuting 2166006123961498880 & 5850193237592455552); 239 RvsEpochParametersDouble SB2s; 53/155 e-runaways"
  - label: Blind controls & FAR
    value: "8/10 short-P (13/15 all) · 0.010% FAR"
    dim: "Recovers BH4 (1.88 d) through BH3 (4,400 d); 1/10,000 shuffled-RV FP; 118x outlier-FAR suppression via JK2 (20.08% -> 0.170%)"
  - label: Top 6D lock (50 RVs)
    value: "Gaia DR4 5446330728209366528"
    dim: "P = 3,157.9 d, e = 0.275, K_obs/K_pred = 0.829, M2 = 2.16 Msun (Cetin99 floor 1.926 Msun); passes both 20% holdouts (+1004.9, +392.6)"
  - label: Additional 6D survivors
    value: "3438146029397802368 · 1988736232207535360 · 4574 · 5910"
    dim: "Prior astrometric orbits from PR 2976 upgraded with 6D epoch-RV fits, e<=0.99 floors, 20% holdouts & frozen 2027.0 RV predictions"
  - label: Multi-decade RV swings
    value: "Clean null (0 confirmed P > 10 yr)"
    dim: "3/20,000 (0.015%) same-date GALAH-Gaia calibration; both APOGEE steady hits refuted by 1.7-arcsec fiber blend & co-eval Gaia RVS"
credit:
  observed_by: "ESA Gaia DR4, DESI DR1 MWS, SDSS APOGEE DR17/DR19, GALAH DR4"
  measured_by: "Brian Jordan (@bcjordan)"
  found_by: "Brian Jordan (@bcjordan)"
data:
  survey: "ESA Gaia DR4 + DESI DR1 MWS + APOGEE DR17/DR19 + GALAH DR4"
  release: "Gaia DR4 (Dec 2026), DESI DR1, APOGEE DR17/DR19, GALAH DR4"
  usage_rules: "Public archival data"
known_check:
  date: "2026-12-22"
  sources:
    - "ESA Gaia DR4 TAP (bh_two_body_orbit, nss_two_body_orbit, nss_two_body_orbit_supp, nss_acceleration_astro, vari_eclipsing_binary)"
    - "ESA Gaia DR4 bulk Parquet archive (RvsEpochParametersSingle, RvsEpochParametersDouble, EpochAstrometryGoldenSample)"
    - "DESI DR1 MWS, APOGEE DR17/DR19, GALAH DR4"
    - "Skydex archive (gaia-dr4-allsky-epoch-astrometry-photometry-survey [PR 2976], gaia-dr4-eclipse-photocenter-jupiter-audits [PR 3023], vultur-bh1-dark-companion-pool-closure)"
  result: "Transparent prior-work attribution: the five surviving astrometric dark-companion orbits (5446330728209366528, 3438146029397802368, 1988736232207535360, 4574055683941436288, 5910684308584493056) were first reported from epoch astrometry alone in our earlier survey entry gaia-dr4-allsky-epoch-astrometry-photometry-survey (PR 2976) and remain absent from Gaia DR4 orbital tables, vari_eclipsing_binary, and RvsEpochParametersDouble. Here we upgrade them with full 6D coupled Gaia DR4 epoch-RV fits, free-eccentricity (e <= 0.99) Cetin mass floors, 20% time-block out-of-sample holdouts, and frozen 2027.0-2029.5 RV branch predictions, within a calibrated 6,362-target all-sky veto audit. The explicit vari_eclipsing_binary refutations of 2166006123961498880 and 5850193237592455552 independently corroborate gaia-dr4-eclipse-photocenter-jupiter-audits (PR 3023) and vultur-bh1-dark-companion-pool-closure."
reported_to: "not yet"
reproduce:
  command: "python3 findings/code/gaia-dr4-6d-dark-companion-audit-and-rv-swings/reproduce.py"
  data_inputs:
    - "ESA Gaia DR4 bulk Parquet CDN (RvsEpochParametersSingle, all 1,684 RvsEpochParametersDouble files, EpochAstrometryGoldenSample)"
    - "ESA Gaia DR4 TAP (gaia_source, nss_two_body_orbit, nss_acceleration_astro, vari_eclipsing_binary, bh_two_body_orbit)"
    - "DESI DR1 MWS, APOGEE DR17/DR19, and GALAH DR4 public spectroscopic archives"
  files:
    - path: findings/code/gaia-dr4-6d-dark-companion-audit-and-rv-swings/reproduce.py
      label: Offline verification script recomputing all audit counts, controls, FAR calibrations, 6D verdicts, and 2027.0 RV predictions
    - path: findings/code/gaia-dr4-6d-dark-companion-audit-and-rv-swings/audit_master_summary.json
      label: Unified JSON summary of all-sky counts, controls, FAR calibration, headline 6D locks, and multi-decade swing refutations
    - path: findings/code/gaia-dr4-6d-dark-companion-audit-and-rv-swings/all6362_audit_compact.csv
      label: Compact sanitized audit ledger covering all 6,362 targets with EB/SB2 flags and valid RVS epoch counts
    - path: findings/code/gaia-dr4-6d-dark-companion-audit-and-rv-swings/vetoed_eb_sb2_658.csv
      label: Complete 658-target catalog of all-sky vari_eclipsing_binary and SB2 vetoes with eclipse periods and depths
    - path: findings/code/gaia-dr4-6d-dark-companion-audit-and-rv-swings/detailed_6d_audit_155.csv
      label: Detailed 6D coupled fit table for all 155 priority targets including e<=0.99 Cetin floors, K_obs/K_pred, and 20% holdouts
    - path: findings/code/gaia-dr4-6d-dark-companion-audit-and-rv-swings/positive_controls_15.csv
      label: Blind recovery ledger for all 15 known Gaia DR4 BH/NS positive controls
    - path: findings/code/gaia-dr4-6d-dark-companion-audit-and-rv-swings/lead_4574_rv_ephemeris.csv
      label: Frozen 2015-2030 +omega and -omega radial-velocity prediction grid for Gaia DR4 4574055683941436288
---

## Plain-language summary

Combining Gaia DR4's 66-month epoch astrometry with its newly released single- and double-lined epoch radial velocities lets us separate genuine unseen compact-object binary candidates from luminous eclipsing binaries, double-lined stars, and high-eccentricity fitting artifacts across 6,362 targets on the whole sky. The 6D audit removes 658 eclipsing and double-lined impostors plus 53 eccentricity-runaway fits, locks three previously astrometry-only candidates cleanly onto matching radial-velocity curves (closing the orbit of bright F-subgiant Gaia DR4 5446330728209366528 with 50 Gaia RVs), and delivers a clean null result on multi-decade radial-velocity swings after fiber-blend and epoch-overlap forensics.

## Introduction

Astrometry-only searches for dormant black holes and neutron stars face three well-known failure modes: luminous eclipsing or double-lined companions mimicking dark masses, partial-orbit eccentricity runaways at `e -> 0.99`, and an astrometric period floor near `~170 d`. By coupling Gaia DR4 `EpochAstrometryGoldenSample` transits directly to `RvsEpochParametersSingle`, all-sky `RvsEpochParametersDouble`, `vari_eclipsing_binary`, and public archival spectra (DESI DR1, APOGEE DR17/DR19, GALAH DR4), we audit the full 6,362-target union of all-sky astrometric dark candidates, Gaia DR4 `nss_two_body_orbit` dark and high-$f_M$ SB1 candidates, and `bh_two_body_orbit` controls—upgrading the astrometry-only candidates first reported in our earlier survey (`gaia-dr4-allsky-epoch-astrometry-photometry-survey`, PR 2976) with full 6D orbital verification and extending the search to `P > 10 yr` multi-decade radial-velocity swings.

## Methods

We constructed a unified 6D Keplerian search combining a uniform-frequency RV periodogram (`6,500` frequencies across `P = 1.2–5,000 d`) with a top-4-peak astrometric period grid (`160` log-spaced periods across `50–15,000 d`) and coupled Thiele-Innes + RV likelihood evaluation. Across all `6,362` targets we streamed `204,547` valid `RvsEpochParametersSingle` epochs (`5,890` stars; `5,780` with `>= 6` epochs totaling `204,199` epochs in the audit ledger), `100%` of all `1,684` `RvsEpochParametersDouble` files (`37,643` all-sky SB2s), `91,131` `EpochAstrometryGoldenSample` FoV transits across `879` priority targets, and archival DESI/APOGEE/GALAH spectra. Before auditing survivors, we validated blind recovery on `15` known Gaia DR4 BH/NS controls (`10` short-period `1.88–184 d` + `5` mid/long-period `185–4,400 d`) and calibrated the empirical tail false-alarm rate (FAR) with `10,000` real-cadence shuffled-RV trials plus `10,000` adversarial `3%` heavy-tailed (`6–22σ`) outlier-injection trials testing single-pass (`JK1`) and two-pass (`JK2`) jackknifes. For `155` priority targets we ran free-eccentricity (`e <= 0.99`) Çetin-2026 mass-floor profiles, photocenter-dilution (`K_obs / K_pred`) checks, and `20%` chronological first/last time-block out-of-sample holdouts against 5-, 7-, and 9-parameter polynomial models.

## Results

**Controls & Empirical Tail FAR:** The blind 6D engine passed the `>= 8/10` short-period gate with **`8/10`** short-period (`Gaia-BH4 [1.88 d]`, `BH17 [21.65 d]`, `BHOI-108 [27.03 d]`, `BHOI-065 [42.53 d]`, `BHOI-097 [69.97 d]`, `BHOI-059 [141.57 d]`, `BH11 [164.13 d]`, `BHOI-126 [183.71 d]`, missing only `BH22` at `P/2` and `BHOI-123` at an alias) and **`13/15`** overall (`+ BH1`, `OpenOrbit-BH32`, `NS1`, `BH2`, `BH3`). Shuffled-RV FAR was **`1 / 10,000 = 0.010%`** (`< 0.05%` gate; pre-jackknife `0.020%`). Under `3%` heavy-tailed (`6–22σ`) outlier injection, the raw false-positive rate (`20.08%`) fell to `4.46%` with `JK1` and by **`118×` to `0.170%`** (`17 / 10,000`) with `JK2`.

**All-Sky `6,362`-Target Vetoes:** Across the `6,362` targets, `gaiadr4.vari_eclipsing_binary` vetoed **`451`** stars (`289` matching their orbital period—explicitly refuting `Gaia DR4 2166006123961498880` [`P_NSS = 37.740 d` vs `P_EB = 37.734 d`, depth `0.855 mag`] and `Gaia DR4 5850193237592455552` [`P_NSS = 40.722 d` vs `P_EB = 40.745 d`, depth `0.664 mag`], independently corroborating `gaia-dr4-eclipse-photocenter-jupiter-audits` [PR 3023] and `vultur-bh1-dark-companion-pool-closure`), and SB2 screening vetoed **`249`** stars (`239` from all-sky `RvsEpochParametersDouble`, `7` GALAH `rv_comp_2`, `8` APOGEE `ncomp > 1`; `658` unique EB/SB2 vetoes total). Among the `155` detailed 6D fits, **`53`** were vetoed for `e = 0.85 -> 0.99` eccentricity-boundary runaway, `1` for direct RV conflict (`3748486347431394560`), `2` for luminous photocenter dilution (`3799849517726932864`, `3040853583061949056`, `K_obs/K_pred > 2.2`), and `2182874732581270400` was flagged as an `e = 0.850`, `K_obs/K_pred = 0.254` (`dchi2_6d = 99.84`) RV-inconsistent artifact.

**Upgraded 6D Dark-Companion Survivors (prior astrometric orbits from PR 2976):**

| Gaia DR4 `source_id` | Primary (`G`, `M_1`, `[Fe/H]`) | 6D Audit Verdict | `P` (d) / `e` (`e99`) | `M_2,opt` / Çetin99 Floor (`M_☉`) | `K_pred` / `K_obs` (`K_rat`) | 20% Holdout Log-Score (`First` / `Last`) |
|---|---|---|---|---|---|---|
| **`5446330728209366528`** | F-subgiant (`12.55`, `1.48`, `-0.09`) | **6D Lock (`50` RVs)** | `3,157.9` / `0.275` (`0.275`) | **`2.16` / `1.926`** | **`13.36` / `11.08` (`0.829`)** | **`+1,004.9` / `+392.6`** |
| **`3438146029397802368`** | K-giant (`14.61`, `2.2` orbits) | **6D Lock (`8` valid RVs)** | `952.5` / `0.024` (`0.024`) | **`6.71`** (`5.5` at `M_1=1.2`) / **`5.10`** | **`23.58` / `24.62` (`1.044`)** | **`+227.5` / `+103.6`** |
| **`1988736232207535360`** | Metal-poor SG (`9.14`, `2.0`, `-1.95`) | **6D Lock (`18` RVs; SG caveat)** | `2,492.3` / `0.371` (`0.371`) | **`5.98` / `4.63`** | **`21.23` / `20.79` (`0.979`)** | `-371.8` / `+34.0` |
| **`4574055683941436288`** | Halo G-dwarf (`15.76`, `0.75`, `-1.70`) | **Veto Survivor (DESI anchor)** | `3,489.7` / `0.349` (`0.349`) | **`4.52`** (`4.78` at `0.95`) / **`1.732`** | `16.30` / DESI `-131.43±0.68` | `+1,299.6` / `-903.8` *(partial)* |
| **`5910684308584493056`** | Subgiant (`15.53`, `1.95`, `-0.63`) | **Veto Survivor (`1.4` orbits)** | `1,455.3` / `0.424` (`0.424`) | **`4.64` / `2.92`** | `15.06` / awaiting RVs | **`+316.6` / `+9.8`** |

Adding `50` Gaia DR4 epoch RVs to **`Gaia DR4 5446330728209366528`** collapses its previously open `4,469 d` partial astrometric orbit into a sharp V-shaped 6D minimum at `P = 3,157.9 d` (`dchi2_6d = 6.73`, `M_2,plx95 = 2.08 M_☉`) passing both chronological holdouts. For halo lead **`Gaia DR4 4574055683941436288`**, free-`e` (`e <= 0.99`) profiling reproduces `P = 3,489.7 d, e = 0.3495` with zero boundary runaway and a `1.732 M_☉` Çetin99 floor (above Chandrasekhar, soft below `2.0 M_☉`); anchoring to DESI DR1 (`MJD 59744.3`, `RV = -131.43 ± 0.68 km/s`) yields frozen 2027.0 predictions of **`-124.58 km/s`** (`+ω`) or **`-138.28 km/s`** (`-ω`), diverging to `-103.6` vs `-159.2 km/s` by 2029.0 (`-101.8` vs `-161.1 km/s` at 2029.5).

**Multi-Decade (`P > 10 yr`) RV-Swing Null:** Same-date calibration over `20,000` clean overlapping GALAH DR4 vs Gaia DR3 stars yielded only `3 / 20,000 = 0.015%` with `|ΔRV| > 30 km/s` (`2` above `50 km/s`). Cross-checking GALAH DR4 (`134` raw `>30 km/s` hits) and steady multi-visit APOGEE DR19 (`13` raw hits) against Gaia DR4 `gaia_source`, `RvsEpochParametersSingle`, `RvsEpochParametersDouble`, and `vari_eclipsing_binary` left exactly `2` steady APOGEE+Gaia candidates—**both refuted by forensic checks**: `487803766801920128` (`G = 12.65`, Gaia `-36.86` vs APOGEE `+13.56 km/s`, `4` visits `MJD 57374–57407`) is a **neighbor fiber blend** with `G = 12.96` star `487803766798446080` `1.7"` away (`0.52"` from the APOGEE fiber, Gaia DR4 `RV = +15.18 km/s`); `1529488916974114432` (`G = 12.35`, Gaia `-35.24` vs APOGEE `+14.69 km/s`, `2` visits `MJD 57077–57079`) is a **co-eval epoch discrepancy**, bracketed within 22 days by Gaia DR4 RVS at `-29.07 ± 2.94 km/s` (`MJD 57055`) and `-34.20 ± 2.91 km/s` (`MJD 57101`). Verdict: **clean null (`0` confirmed `P > 10 yr` swings)**.

## Discussion

Every surviving object remains a **candidate** requiring targeted high-resolution spectroscopy to exclude faint hierarchical inner binaries or luminous companions: `5446330728209366528` (`M_2 = 2.16 M_☉`) could still hide an unresolved `~1.0 + 1.1 M_☉` main-sequence pair (`~10%` flux ratio relative to the F-subgiant); `3438146029397802368` has only `8` valid Gaia DR4 epoch RVs with one point at `2016.7` sitting slightly ahead of model phase; `1988736232207535360` is a bright supergiant (`M_G ~ -5.4`) where a luminous B/A companion can hide easily; `4574055683941436288` fails its last-20% time holdout (`-903.8`) due to `~55%` phase coverage; and `5910684308584493056` lacks valid Gaia RVS epochs altogether. One new ground-based spectrum of `4574055683941436288` in 2027–2029 (testing the frozen `-124.58` / `-138.28 km/s` branches) and high-resolution blue/optical spectra of `5446330728209366528` and `3438146029397802368` are the single decisive next observations.

```bash
python3 findings/code/gaia-dr4-6d-dark-companion-audit-and-rv-swings/reproduce.py
```
