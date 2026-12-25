---
id: gaia-dr4-allsky-variability-induced-movers-cepheids
name: "All-Sky Gaia DR4 (77.3M Stars) Flux-Correlated Wobble (VIM) Survey: 21,387 Gold Unresolved Binaries and 50 Non-Cataloged Cepheid VIMs"
batch_count: 21387
short_description: "All-sky Gaia DR4 (77.3M stars) VIM survey: 21,387 Gold unresolved binaries and 50 non-cataloged Cepheid VIMs"
subtitle: "1,788/1,788 Gaia DR4 regions · 5.67× nss_vim_fl · 2.77e-6 null FP · 50 Cepheid VIMs (38 Flanagan 2026 confirmations + 12 new)"
claim: "A complete all-sky per-transit joint astrometry-photometry variability-induced mover (VIM) sweep across 1,788/1,788 Gaia DR4 regions (77,326,234 stars; 12,435 EpochAstrometryGoldenSample + 33,470 EpochPhotometry files, 0 errors; 36,056,231 variable stars) blindly recovers 84.0% of gaiadr4.nss_vim_fl (87.6% of fixed-PA VIMF solutions, r_ra = 0.9977, r_dec = 0.9989, MAD = 0.068/0.062 mas) with a scan-angle-stratified shuffled-flux null false-positive rate of 4 / 1,445,497 (2.77e-6) and discovers 21,387 non-nss_vim_fl Gold unresolved VIM binary candidates surviving scan-aligned chromatic, BP-RP/colour_factor_al, static 2psi/3psi scan-angle harmonic, and leave-2-extreme-transits-out vetoes (5.67x gaiadr4.nss_vim_fl's 3,775 solutions; 21,349 newly identified after crediting 38 Cepheid VIMs previously reported by Flanagan 2026). Cross-matching 19,339 Gaia DR4 Cepheids yields 50 non-nss_vim_fl Gold Cepheid VIM binaries (2.56x Gaia DR4's 32 published Cepheid VIMs; 42/50 isolated < 1.5 arcsec), comprising 38 independent confirmations of Flanagan (2026, doi:10.5281/zenodo.25108164; r = 0.99965, MAD = 0.017 mas) and 12 strictly new Cepheid VIMs (4 with zero Gaia DR4 neighbors < 3.0 arcsec), while a direct Gaia DR4 GaiaSource neighbor audit of the top 267 Gold VIMs confirms 95.1% (254/267) have zero Gaia neighbor within 1.5 arcsec and 75.7% (202/267) within 3.0 arcsec (median RUWE = 3.40, median ipd_frac_multi_peak = 0.0%)."
claim_type: archival survey
status: candidate
kind: archival-survey
uat:
  - "Astrometric binary stars"
  - "Cepheid variable stars"
  - "Eclipsing binary stars"
  - "Space astrometry"
moving: false
discoverer: "Brian Jordan (@bcjordan)"
discovered_date: "2026-12-22"
viewer: figure
images:
  figure: findings/assets/gaia-dr4-allsky-variability-induced-movers-cepheids/fig2_allsky_vim_populations.webp
  figure_caption: "All-sky Gaia DR4 Gold VIM atlas (21,387 vs. 3,775 published nss_vim_fl), CMD, sensitivity plane, and 5-gate veto funnel."
  crosshair: false
  scale_label: "All-sky Gaia DR4 (1,788/1,788 regions · 77.33M stars)"
  cutout_label: "All-sky VIM atlas, blind control & null calibration, and per-transit wobble proof gallery"
  cutouts:
    - src: findings/assets/gaia-dr4-allsky-variability-induced-movers-cepheids/fig2_allsky_vim_populations.webp
      label: "All-sky Gold VIM atlas (N=21,387), CMD, sensitivity plane, and 5.67x veto funnel vs. nss_vim_fl"
    - src: findings/assets/gaia-dr4-allsky-variability-induced-movers-cepheids/fig1_vim_control_calibration.webp
      label: "Blind VIMF control calibration (r=0.9977/0.9989), |D|>=3|c_AL| gate, 2psi/3psi & BP-RP vetoes, 2.77e-6 null FP"
    - src: findings/assets/gaia-dr4-allsky-variability-induced-movers-cepheids/fig3_top_vim_wobble_gallery.webp
      label: "Per-transit sky-fixed wobble proof vs. flat chromatic controls for 6 visually verified unresolved Gold VIMs"
coords: null
identifiers:
  - "Gaia DR4 EpochAstrometryGoldenSample & EpochPhotometry (77,326,234 stars)"
  - "Gaia DR4 6154395772451023744 (COMPACT-VIM-1)"
  - "Gaia DR4 5604114598166459008 (COMPACT-VIM-2)"
  - "Gaia DR4 5321662155626976128 (TOP-VIM-1)"
  - "Gaia DR4 3290245050987519360 (TOP-VIM-2)"
  - "Gaia DR4 4654662427575999360 (CEP-VIM-1; confirms Flanagan 2026)"
  - "Gaia DR4 4650950304534592640 (CEP-VIM-2; confirms Flanagan 2026)"
summary_rows:
  - label: All-Sky Gaia DR4 Scope
    value: "77.33M stars · 1,788/1,788 regions"
    dim: "12,435 astro + 33,470 phot files (0 err); 76.42M transit-matched; 36.06M variable"
  - label: Blind Controls & Null
    value: "87.6% VIMF · 2.77e-6 null FP"
    dim: "84.0% overall (3,170/3,775); r=0.9977/0.9989, MAD=0.068/0.062 mas; 4/1,445,497 shuffled nulls"
  - label: Gold VIM Discovery Yield
    value: "21,387 Gold VIMs (5.67× nss_vim_fl)"
    dim: "784,365 raw -> 21,387 Gold (21,349 newly identified after 38 Flanagan 2026 Cepheids)"
  - label: Cepheid VIM Binaries
    value: "50 non-nss_vim_fl (38 confirm + 12 new)"
    dim: "2.56× Gaia DR4's 32 published; 42/50 <1.5\"; med |D|=2.159 mas vs |c_AL|=0.137 mas"
  - label: Unresolved Neighbor Audit
    value: "95.1% <1.5\" · 75.7% <3.0\" (N=267)"
    dim: "GaiaSource: 254/267 <1.5\", 202/267 <3.0\" (med RUWE=3.40, IPD_MP=0.0%); 36/154 PS1 completed"
reproduce:
  command: "python3 findings/code/gaia-dr4-allsky-variability-induced-movers-cepheids/reproduce.py"
  files:
    - path: findings/code/gaia-dr4-allsky-variability-induced-movers-cepheids/reproduce.py
      label: Pure-stdlib offline verification of survey funnel, controls, null rate, neighbor audit, Flanagan 2026 overlap, and Gold gates
    - path: findings/code/gaia-dr4-allsky-variability-induced-movers-cepheids/survey_summary.json
      label: Complete all-sky streaming counts, blind control calibration, shuffled-flux null rate, veto funnel, and neighbor audit metrics
    - path: findings/code/gaia-dr4-allsky-variability-induced-movers-cepheids/crown_jewels_6.csv
      label: Six visually verified unresolved Gold VIM binaries (0 Gaia DR4 neighbors < 3.0 arcsec) with Flanagan 2026 attribution
    - path: findings/code/gaia-dr4-allsky-variability-induced-movers-cepheids/gold_cepheid_vims_50.csv
      label: All 50 non-nss_vim_fl Gold Cepheid VIM binaries with Gaia DR4 neighbor counts and Flanagan 2026 cross-match flags
    - path: findings/code/gaia-dr4-allsky-variability-induced-movers-cepheids/top_vetted_gold_vims_267.csv
      label: Top 267 neighbor-vetted Gold VIM binaries (Gaia DR4 GaiaSource, VariClassifierResult, partial MAST PS1 DR2, Flanagan 2026 flags)
  data_inputs: "ESA Gaia DR4 bulk Parquet archive (EpochAstrometryGoldenSample: 12,435 files; EpochPhotometry: 33,470 files; GaiaSource; VariClassifierResult; vari_cepheid; nss_vim_fl), MAST Pan-STARRS DR2, and Flanagan (2026, doi:10.5281/zenodo.25108164)."
credit:
  observed_by: "ESA Gaia Mission (Data Release 4) and Pan-STARRS1/DR2 (MAST)"
  measured_by: "Brian Jordan (@bcjordan)"
  found_by: "Brian Jordan (@bcjordan)"
data:
  survey: "ESA Gaia DR4 & Pan-STARRS DR2"
  release: "Gaia DR4 EpochAstrometryGoldenSample, EpochPhotometry, GaiaSource, VariClassifierResult, nss_vim_fl"
  usage_rules: "Public archival Gaia DR4 and Pan-STARRS DR2 data; only compact derived tables, summary JSON, and compressed diagnostic figures are committed."
known_check:
  date: "2026-12-22"
  sources:
    - "ESA Gaia DR4 gaiadr4.nss_vim_fl (3,775 published VIM solutions)"
    - "Flanagan (2026, doi:10.5281/zenodo.25108164 / 10.5281/zenodo.25108165; 85 Gaia DR4 Cepheid VIMs, 64 non-nss_vim_fl)"
    - "Zenodo, OpenAlex, arXiv, AAVSO VSX, and Skydex repository archive (13,094 files; 0 matches across all 267 top vetted Gold VIMs)"
  result: "0/21,387 Gold VIMs appear in gaiadr4.nss_vim_fl and 0/267 top vetted targets appear in prior Skydex entries. Cross-matching against Flanagan (2026, doi:10.5281/zenodo.25108164) shows that 38/50 non-nss_vim_fl Gold Cepheid VIMs (including CEP-VIM-1 and CEP-VIM-2) independently confirm Flanagan's catalog (r = 0.99965, MAD = 0.017 mas), while 12/50 Cepheid VIMs (4 isolated < 3.0 arcsec) and all 4 non-Cepheid visually verified showcase targets (COMPACT-VIM-1, COMPACT-VIM-2, TOP-VIM-1, TOP-VIM-2) have zero prior VIM/binary publications in OpenAlex, arXiv, Zenodo, or Skydex (only standard VSX photometric variable classifications). SIMBAD cone searches returned HTTP 404 during automated checks and are recorded as unverified."
reported_to: "not yet"
---

## Plain-language summary
When an unresolved binary star contains one variable star and one steady companion, the pair's blended center of light slides back and forth on the sky every time the variable brightens or fades—an effect called variability-induced motion (VIM). By streaming exact per-transit astrometry and photometry for all `77.3 million` stars in Gaia DR4's Golden Sample and filtering out chromatic and static-blend artifacts, we identify `21,387` non-cataloged Gold VIM binary candidates (`5.67×` larger than Gaia DR4's official `3,775`-star VIM table), including `50` non-cataloged Cepheid VIM binaries (`38` independently confirming Flanagan 2026 and `12` newly discovered).

## Introduction
Unresolved companions to eclipsing binaries, compact stars, and classical Cepheids bias photometric parallaxes and cosmic distance-ladder calibrations while remaining hidden to standard five-parameter astrometry. Gaia DR4's published `gaiadr4.nss_vim_fl` table contains `3,775` VIM solutions (`2,841` fixed-orientation `VIMF`, `934` linear-drift `VIML`), and Flanagan (2026, `doi:10.5281/zenodo.25108164`) recently extended VIM searches to `7,564` `G < 16` Cepheids (`85` detections, `64` outside `nss_vim_fl`). Because Gaia's along-scan (AL) projection flips sign for opposite scan angles (`ψ` vs. `ψ + π`) whereas single-star chromaticity stays scan-aligned, joint modeling of the complete Gaia DR4 epoch astrometry and photometry archives enables a calibrated all-sky VIM census across every stellar population.

## Methods
We streamed `100.0%` of all `1,788/1,788` Gaia DR4 sky regions (`12,435/12,435` `EpochAstrometryGoldenSample` files matched per transit by exact integer `transit_id` to `33,470/33,470` `EpochPhotometry` files; `0` file errors), processing `77,326,234` stars (`76,415,831` matched; `36,056,231` variable with inverse-flux scatter `u_rms >= 0.4%`, where `u_i = F_med / F_i - 1`). For each variable star we fit a joint 8-parameter linear model combining five astrometric parameters, a sky-fixed VIM vector `D = (D_ra*, D_dec)` projected as `D_ra* sin(psi_i) u_i + D_dec cos(psi_i) u_i`, and a scan-aligned nuisance shift `c_AL u_i`, scored by the variance-scaled likelihood ratio `S_vim = (chi2_6cal - chi2_8joint) / s_8^2`. Candidates not in `gaiadr4.nss_vim_fl` must pass five frozen gates: **G1** sky-fixed dominance (`S_vim >= 60`, `psi_spread >= 0.20`, `|D| >= 3|c_AL|`), **G2** explicit per-transit `BP-RP` and `colour_factor_al` chromatic control (`S_vim|col >= 40`), **G3** static double-star `cos/sin 2psi, 3psi` scan-angle harmonic control (`S_vim|scan >= 40`), **G4** leave-2-extreme-transits-out robustness (`S_vim|LOO2 >= 35`), and **G5** unresolved image quality (`frac_mp < 0.08`, `frac_bl < 0.08`, `frac_gate_chg < 0.10`, `f_amp_rob >= 0.05`, `D_snr >= 7.0`, `|D| <= 150 mas`). Blind calibration used all `3,775` `gaiadr4.nss_vim_fl` solutions, empirical false positives were measured with `1,445,497` scan-angle-stratified shuffled-flux null trials, and the top `267` Gold VIMs were audited against full-depth Gaia DR4 `GaiaSource`, `VariClassifierResult`, and MAST Pan-STARRS DR2 (`Dec > -30°`).

## Results
All `3,775/3,775` (`100.0%`) published `gaiadr4.nss_vim_fl` controls were seen and blindly recovered at **`84.0%`** overall (`3,170/3,775` at `S_vim >= 25`; `77.8%` at `>= 35`; `71.0%` at `>= 45`) and **`87.6%`** for fixed-PA `VIMF` (`2,489/2,841`), with **`r_ra = 0.9977`**, **`r_dec = 0.9989`**, and **`MAD = (0.068, 0.062) mas`**. Across `1,445,497` scan-angle-stratified shuffled-flux null trials, only **`4`** survived all Gold gates (**`2.77 × 10^-6`**, `0.000277%`). Applying the identical funnel to non-cataloged stars yields **`21,387` Gold VIM binaries** (**`5.67×`** `nss_vim_fl`; **`21,349`** newly identified after excluding the `38` Flanagan 2026 Cepheids): `784,365` raw (`S_vim >= 45`) -> `477,158` (G1) -> `450,468` (G2) -> `141,636` (G3, rejecting `68.6%` static blends) -> `129,316` (G4) -> `21,387` (G5).

Cross-matching `19,339` Gaia DR4 Cepheids identifies **`50` non-`nss_vim_fl` Gold Cepheid VIM binaries** (`2.56×` Gaia DR4's `32` published Cepheid VIMs; median `|D| = 2.159 mas`, `|c_AL| = 0.137 mas`, `|D|/|c_AL| = 14.56`; `42/50` isolated `< 1.5"`, `24/50` `< 3.0"`). Of these, **`38/50`** independently confirm Flanagan (2026) with `r = 0.99965` and `MAD = 0.017 mas` (`median |Δ|D|| = 0.012 mas`), while **`12/50`** are strictly new (`8/12` `< 1.5"`, `4/12` `< 3.0"`, led by `Gaia DR4 5616332130862313600`, `4657176838909482752`, `4090332445313740416`, and `5529658591315475584`). In the `N = 267` direct `GaiaSource` neighbor audit (`267/267` self-matched), **`254/267` (`95.1%`)** have zero Gaia DR4 neighbor within `1.5"` and **`202/267` (`75.7%`)** within `3.0"` (median `RUWE = 3.40`, median `ipd_frac_multi_peak = 0.0%`; `159 ECL`, `24 CEP`, `13 Unclassified_Var`, `5 YSO`, `1 LPV`), confirming genuinely unresolved hierarchical triples and pulsating binaries. Six visually verified unresolved showcase targets (`0` Gaia neighbors `< 3.0"`, per-transit sky-fixed `r = +0.984` to `+0.999`, `|D|/|c_AL| = 40.4×–1,036×`) are summarized below:

| Tag | Gaia DR4 `source_id` | Class | `G` | `BP-RP` | `\|D\|` (mas) | `c_AL` (mas) | `\|D\|/\|c_AL\|` | `S_vim` | `RUWE` | Prior Status |
|---|---|---|---:|---:|---:|---:|---:|---:|---:|---|
| `COMPACT-VIM-1` | `6154395772451023744` | `Unclassified_Var` | 15.86 | 0.10 | 37.37 | +0.18 | 202.2× | 26,347 | 16.15 | New |
| `TOP-VIM-1` | `5321662155626976128` | `Unclassified_Var` | 14.54 | 2.81 | 17.98 | −0.02 | 1,036× | 17,642 | 33.74 | New |
| `TOP-VIM-2` | `3290245050987519360` | `ECL` (`p=0.999`) | 15.65 | 0.70 | 15.42 | +0.02 | 730.7× | 7,847 | 4.74 | New (`0` Gaia+PS1 `<3"`) |
| `COMPACT-VIM-2` | `5604114598166459008` | `ECL` (`p=0.995`) | 14.50 | 0.47 | 15.46 | +0.28 | 55.3× | 6,353 | 4.39 | New |
| `CEP-VIM-1` | `4654662427575999360` | `DCEP` (`9.49 d`) | 13.70 | 0.53 | 3.48 | +0.09 | 40.6× | 1,665 | 2.08 | Confirms Flanagan 2026 (`3.47 mas`) |
| `CEP-VIM-2` | `4650950304534592640` | `DCEP` (`4.47 d`) | 15.28 | 0.16 | 3.96 | −0.10 | 40.4× | 1,658 | 2.08 | Confirms Flanagan 2026 (`3.96 mas`) |

## Discussion
Three caveats bound interpretation. First, VIM measures the product `|D| = (F_2 / F_ref) rho` rather than separation `rho` and flux ratio independently, and chance alignments below Gaia's `~0.6"–1.0"` resolution remain possible in crowded Galactic-plane or Magellanic fields (notably `8/50` Cepheids have a Gaia neighbor within `1.5"` and `26/50` within `3.0"`, and one strictly new candidate, `5616332130862313600`, is cross-listed in VSX as `OGLE-GD-RRLYR-00329`). Second, in the deeper MAST Pan-STARRS DR2 audit (`0.45"–3.0"`, `Dec > -30°`), MAST rate-limiting truncated queries after `36/154` targets (`20/36 = 55.6%` zero PS1 neighbor, `18/36 = 50.0%` zero Gaia+PS1 neighbor; `TOP-VIM-2` was individually verified isolated), leaving faint `G > 21` blends untested for the remaining `118` northern targets and southern fields. Third, compact bundled tables in `findings/code/` retain the `267` neighbor-vetted Gold VIMs, `50` Cepheid VIMs, and `6` visually verified showcase targets rather than the full `21,387`-row catalog. High-contrast adaptive optics or speckle imaging along the measured VIM position angle (`PA_D`) and Gaia DR5 `10.5`-yr epoch astrometry will directly resolve these companions and separate physical binaries from sub-arcsecond background blends.
