---
id: gaia-dr4-allsky-astrometric-microlensing-acgw-nanograv
name: "All-Sky Gaia DR4 (77.2M Stars / 5.93B Transits) Purely-Astrometric Microlensing Search & 6–200 nHz AC Gravitational-Wave / NANOGrav 15-Yr Cross-Correlation"
short_description: "All-sky Gaia DR4 (77.2M stars) astrometric microlensing search & 6–200 nHz AC GW / NANOGrav 15-yr limits"
subtitle: "70.78M clean stars · 6 blind VariMicrolensing rediscoveries · h_0 < 1.52e-12 · Gaia DR4 × NANOGrav 15-yr null"
claim: "A single-pass all-sky streaming analysis across 12,422/12,435 (99.90%) Gaia DR4 EpochAstrometryGoldenSample files (77,245,049 total stars; 70,784,698 clean stars; 5.93B transits; 0/74,528 production time-shuffled nulls; 0/2,000 eccentric binary confusion nulls) delivers two calibrated results. First, a purely-astrometric microlensing search blindly rediscovers 6 cataloged Gaia DR4 VariMicrolensing events without photometry (led by Gaia DR4 6059400613544951552, Delta chi2 = 818.9), isolates 736 IPD-clean non-NSS-orbit excursions, finds 0 ironclad isolated dark black hole detections over the 5.5-yr DR4 baseline after multi-channel visual auditing, and prioritizes 3 DR5/RV follow-up targets (Gaia DR4 5981274088950305536, 5250939123881441920, 4036111648680247424). Second, frequency-resolved (6–200 nHz) all-sky l=2 vector spherical harmonic spectra across 5.33B quiet transits (3,072/3,072 NSIDE=16 pixels) suppress Gaia scan-law harmonics by 291x–12,375x, set 95% monochromatic GW/ULDM limits down to h_0 < 1.52e-12 (7.9x deeper than the DC quasar quadrupole of Akhmetov et al., arXiv:2612.03621), prove via magnitude- and color-difference nulls (median E2/diff_G = 0.359; achrom_G_ratio = -0.02 to +0.19 on formal ~174 sigma peaks) that DR4 coherent l=2 quadrupoles are instrumental/gating systematics, and yield a clean null in the first direct overlapping 2014–2020 Gaia DR4 x NANOGrav 15-yr (68 pulsars) cross-correlation (rho_E = -0.1966, p = 0.196 SGWB-weighted; rho_E = -0.0129, p = 0.365 broadband)."
claim_type: archival survey
status: candidate
kind: astrometric-microlensing-and-gw-search
uat:
  - "Astrometric microlensing effect"
  - "Gravitational waves"
  - "Space astrometry"
  - "Pulsar timing method"
moving: false
discoverer: "Brian Jordan (@bcjordan)"
discovered_date: "2026-12-22"
viewer: figure
images:
  figure: findings/assets/gaia-dr4-allsky-astrometric-microlensing-acgw-nanograv/fig2_acgw_spectrum_and_limits.webp
  figure_caption: "All-sky Gaia DR4 6–200 nHz AC vector spherical harmonic quadrupole spectrum across 5.33B quiet transits (3,072/3,072 pixels), achromatic magnitude/color difference split-null diagnostics proving instrumental systematics, and 95% monochromatic GW/ULDM strain upper limits down to h_0 < 1.52e-12 vs Akhmetov et al. (2026) and NANOGrav 15-yr."
  crosshair: false
  scale_label: "All-sky Gaia DR4 EpochAstrometryGoldenSample (99.90%, 77.2M stars / 5.93B transits)"
  cutout_label: "AC GW spectrum & limits, Gaia x NANOGrav cross-correlation, blind microlensing & candidate cards, and validation controls"
  cutouts:
    - src: findings/assets/gaia-dr4-allsky-astrometric-microlensing-acgw-nanograv/fig2_acgw_spectrum_and_limits.webp
      label: "All-sky 6–200 nHz E2/B2 spectrum, magnitude/color split-nulls (E2/diff_G = 0.359), and h_0 < 1.52e-12 limits"
    - src: findings/assets/gaia-dr4-allsky-astrometric-microlensing-acgw-nanograv/fig3_gaia_nanograv_xcorr.webp
      label: "Direct 2014–2020 Gaia DR4 x NANOGrav 15-yr (68 pulsars) cross-correlation & 1,000 SO(3) sky-rotation null"
    - src: findings/assets/gaia-dr4-allsky-astrometric-microlensing-acgw-nanograv/fig5_isolated_and_ulens_cards.webp
      label: "Blind VariMicrolensing rediscovery (6059400613544951552), 3 priority DR5/RV targets, and 2 visually demoted artifacts"
    - src: findings/assets/gaia-dr4-allsky-astrometric-microlensing-acgw-nanograv/fig4_astrolens_candidate_cards.webp
      label: "Multi-channel AL residual, scan-angle, and EpochPhotometry diagnostic cards for Rank 1–6 IPD-clean candidates"
    - src: findings/assets/gaia-dr4-allsky-astrometric-microlensing-acgw-nanograv/fig1_validation_and_controls.webp
      label: "CUDA Tensor-Core vs FP64 C++ benchmark (296.5k stars/s), injection recovery (91.8%), null FPs (0%), and AC-VSH controls"
coords: null
identifiers:
  - "Gaia DR4 EpochAstrometryGoldenSample (12,422/12,435 files, 77,245,049 stars)"
  - "Gaia DR4 6059400613544951552 (Lead Blind VariMicrolensing Rediscovery)"
  - "Gaia DR4 5981274088950305536 (Priority Mid-Plane Follow-Up Target)"
  - "Gaia DR4 5250939123881441920 (Priority Isolated Follow-Up Target)"
  - "Gaia DR4 4036111648680247424 (Priority Bulge Follow-Up Target)"
  - "NANOGrav 15-Year Data Set (68 Overlapping Pulsars, MJD 56897–58847)"
summary_rows:
  - label: All-Sky Gaia DR4 Coverage
    value: "77.25M stars / 5.93B transits"
    dim: "12,422/12,435 files (99.90%), 0 err; 70.78M clean stars in 4.62 GPU-min (296.5k stars/s)"
  - label: Calibrated Controls
    value: "91.8% rec / 0.00000% null FP"
    dim: "56/61 SNR>=15 injections (100% GPU trigger); 0/74,528 time-shuffled & 0/2,000 binary nulls"
  - label: Blind Microlensing
    value: "6 VariMicrolensing / 0 dark BH"
    dim: "Lead 6059400613544951552 (dchi2=818.9); 736 IPD-clean pool; 3 priority DR5/RV targets"
  - label: AC GW / ULDM Limit
    value: "h_0 < 1.52e-12 (95% best)"
    dim: "6–200 nHz (m_phi 1.2e-23–4.1e-22 eV); 7.9x deeper than DC 1.2e-11; scan-law notched 291x–12,375x"
  - label: Instrumental Quadrupole Proof
    value: "median E2 / diff_G = 0.359"
    dim: "diff_G & diff_color nulls exceed E2; achrom_G = -0.02..+0.19 on ~174 sigma formal peaks"
  - label: Gaia DR4 x NANOGrav 15-yr
    value: "rho_E = -0.1966 (p = 0.196)"
    dim: "68 overlap pulsars (2014–2020), 1,000 SO(3) rotations; broadband rho_E = -0.0129 (p = 0.365)"
reproduce:
  command: "python3 findings/code/gaia-dr4-allsky-astrometric-microlensing-acgw-nanograv/reproduce.py"
  files:
    - path: findings/code/gaia-dr4-allsky-astrometric-microlensing-acgw-nanograv/reproduce.py
      label: Offline pure-stdlib verification of all benchmarks, controls, catalogs, spectra, and NANOGrav cross-correlation
    - path: findings/code/gaia-dr4-allsky-astrometric-microlensing-acgw-nanograv/astrolens_blind_ulens_rediscoveries.csv
      label: 6 blind all-sky purely-astrometric rediscoveries of Gaia DR4 VariMicrolensing events
    - path: findings/code/gaia-dr4-allsky-astrometric-microlensing-acgw-nanograv/astrolens_clean_novel_candidates.csv
      label: Top 100 IPD-clean non-NSS-orbit astrometric excursion candidates with multi-channel visual audit labels
    - path: findings/code/gaia-dr4-allsky-astrometric-microlensing-acgw-nanograv/acgw_nanograv_spectrum.csv
      label: 389-bin (6–200 nHz) all-sky E2/B2 auto/cross spectra, achromatic split-nulls, and 95% strain upper limits
    - path: findings/code/gaia-dr4-allsky-astrometric-microlensing-acgw-nanograv/verify_bench_results.json
      label: CUDA Tensor-Core vs FP64 C++ numerical accuracy and throughput benchmark results
    - path: findings/code/gaia-dr4-allsky-astrometric-microlensing-acgw-nanograv/phase1_final_gates.json
      label: Pre-production synthetic injection recovery, known-event pilot, null FP, and AC-VSH pilot control gates
    - path: findings/code/gaia-dr4-allsky-astrometric-microlensing-acgw-nanograv/stats_allsky_merged.json
      label: Complete all-sky streaming file, star, transit, trigger, and production null accounting
    - path: findings/code/gaia-dr4-allsky-astrometric-microlensing-acgw-nanograv/acgw_nanograv_summary.json
      label: Ecliptic scan-law notch audit, top AC peaks achromaticity diagnostics, and NANOGrav 15-yr SO(3) cross-correlation
    - path: findings/code/gaia-dr4-allsky-astrometric-microlensing-acgw-nanograv/vetted_summary.json
      label: Complete candidate vetting funnel, TAP cross-match breakdown, and top-12 deep-vetted multi-channel summaries
  data_inputs: "ESA Gaia DR4 EpochAstrometryGoldenSample (12,422/12,435 files), Gaia DR4 TAP (gaia_source, epoch_photometry, nss_two_body_orbit, nss_acceleration_astro, bh_two_body_orbit, vari_microlensing), and NANOGrav 15-yr Data Set (68 overlapping pulsars, MJD 56897–58847)"
credit:
  observed_by: "ESA Gaia Mission (DR4) and the NANOGrav Collaboration (15-Year Data Set)"
  measured_by: "Brian Jordan (@bcjordan)"
  found_by: "Brian Jordan (@bcjordan)"
data:
  survey: "ESA Gaia DR4 & NANOGrav 15-Year PTA"
  release: "Gaia DR4 EpochAstrometryGoldenSample & NANOGrav 15-yr"
  usage_rules: "Public archival Gaia DR4 and NANOGrav 15-yr data; only compact derived tables, summary JSONs, and compressed diagnostic figures are committed."
known_check:
  date: "2026-12-22"
  sources:
    - "ESA Gaia DR4 TAP (gaia_source, nss_two_body_orbit, nss_acceleration_astro, bh_two_body_orbit, vari_microlensing, epoch_photometry)"
    - "Gaia Collaboration VariMicrolensing (arXiv:2612.04044)"
    - "Akhmetov et al. (arXiv:2612.03621)"
    - "NANOGrav 15-Year PTA Data Release"
  result: "100% of 2,521 isolated astrometric survivors matched against Gaia DR4 TAP tables: 6 blind VariMicrolensing rediscoveries, 392 nss_two_body_orbit, 0 bh_two_body_orbit, 1,376 IPD blends, 14 photometric variables, and 736 IPD-clean non-NSS-orbit excursions (0 ironclad dark BHs after visual audit; 3 priority DR5/RV targets); AC GW limits and NANOGrav overlap cross-correlation represent the first all-sky frequency-resolved Gaia DR4 test."
reported_to: "not yet"
---

## Plain-language summary
We streamed `99.90%` of the Gaia DR4 Golden Sample epoch astrometry archive (`77.2M` stars, `5.93B` transits) in a single GPU pass to run two all-sky searches: a blind hunt for dark compact lenses bending starlight, and a frequency-resolved (`6–200 nHz`) search for gravitational waves and ultralight dark matter cross-correlated directly with NANOGrav. Our astrometric lens search blindly rediscovered `6` known microlensing events without photometry—finding zero ironclad isolated dark black holes over `5.5 yr` while flagging `3` priority targets for Gaia DR5—and our gravitational-wave search proved that Gaia DR4's coherent quadrupoles are magnitude- and color-dependent instrument systematics, with a clean null in the direct Gaia DR4 × NANOGrav 15-year cross-correlation.

## Introduction
Gaia DR4 epoch astrometry enables time-localized searches for dark compact remnants via purely-astrometric microlensing alongside frequency-resolved all-sky `l = 2` vector spherical harmonic (VSH) searches for nanohertz gravitational waves (GWs) and ultralight dark matter (ULDM). Because static Gaia DR4 quasar analyses reported `h_c ~ 1.2e-11` quadrupolar power (`Akhmetov et al., arXiv:2612.03621`), a time-resolved, split-calibrated all-sky dissection and direct overlap cross-correlation with NANOGrav (`2014–2020`) are required to test whether Gaia's quadrupoles are astrophysical or instrumental.

## Methods
We streamed `12,422 / 12,435` (`99.90%`) Gaia DR4 `EpochAstrometryGoldenSample` files (`77,245,049` stars; `70,784,698` clean stars with `N_clean >= 25` over `>= 3 yr`; `5.93B` transits; `0` errors) in `4.62` GPU-min using a native CUDA Tensor-Core kernel (`296,516 stars/s`; `227.1×` over 1-core FP64 C++, `23.9×` over 128-core OpenMP C++; Householder QR max err `3.45e-13`; FP64-polished `p99 = 9.64e-13`, `max_rel_err = 4.43e-4`) over `6,144` linearly detrended point-lens templates (`u_0` in `[0.5, 25]`, `Delta` in `[25, 2500] d`). Frozen blind gates (`Delta chi2 >= 50`, visit jackknife `JK >= 28`, `Delta BIC_kep < -12`, `s_lens < 2.0`, `<2.5°` / `|dt0| < 45 d` clank filter) achieved `100.0%` (`102/102`) GPU trigger and `91.8%` (`56/61`) full blind recovery on `SNR_marg >= 15` synthetic lenses, with `0 / 74,528` (`0.00000%`) production time-shuffled nulls and `0 / 2,000` (`0.0000%`) eccentric binary nulls. In parallel, we accumulated `5.33B` quiet transits across `3,072 / 3,072` (`100%`) `NSIDE=16` pixels, `117 / 120` 16.25-day epochs, and `12` magnitude/color/half split maps, applied ecliptic scan-law notch filtering, verified blind recovery of `35 nHz` (`405.9σ`, `36×` color-null cancellation) and `65 nHz` (`84.8σ`) injections, and calibrated the Gaia DR4 × NANOGrav 15-yr (`68` overlap pulsars, `MJD 56897–58847`) cross-correlation via `1,000` `SO(3)` sky rotations.

## Results
In the microlensing search, `2,521` isolated survivors (`100%` TAP-matched) yielded **6 blind `VariMicrolensing` rediscoveries** (`arXiv:2612.04044`) without photometry—led by **`Gaia DR4 6059400613544951552`** (`Delta chi2 = 818.9`, `JK = 664.2`, `Delta BIC_kep = -173.6`, blind `t_0 = 2063.6` vs. `2069.0 d`)—and, after vetoing `392` `nss_two_body_orbit` binaries (`0` `bh_two_body_orbit`), `1,376` IPD blends, and `14` photometric variables, left **`736` IPD-clean non-NSS excursions**. Visual auditing of the top 12 multi-channel cards yields **0 ironclad isolated dark black holes**, highlights **3 priority DR5/RV targets** (`5981274088950305536`, `5250939123881441920`, `4036111648680247424`) with smooth deflections and flat `0.007–0.023 mag` photometry, and demotes `5001737875756534144` (uncataloged `-0.315 mag` SGP flare), `1298900437908669568` (`-0.233 mag` + `1.50"` blend), and `4933460574492655360` (`psi ~ 315°` scan-angle spikes). In the AC VSH search, ecliptic notch filtering suppressed all five scan-law lines by **`291×–12,375×`**, yielding `6–200 nHz` (`m_phi` in `1.2e-23–4.1e-22 eV`) 95% monochromatic strain limits down to **`h_0 < 1.52e-12`** (`7.9×` deeper than DC `1.2e-11`; median `2.28e-11`, sky-RMS median `1.169 µas`, min `0.078 µas`). Magnitude-difference `(G<13 − G>=15)^2` and color-difference `(Blue − Red)^2` nulls exceed common-mode `E_2` (`median E2/diff_G = 0.359`, `E2/diff_color = 0.599`, `E2/B2 = 1.307`), and formal `~174σ` peaks (`10.5`, `164.0 nHz`) fail achromaticity (`achrom_G_ratio = +0.19`, `-0.02`), proving Gaia DR4's coherent `l = 2` quadrupoles are magnitude/color-dependent gating/attitude systematics. The direct Gaia DR4 × NANOGrav 15-yr cross-correlation is consistent with null (`rho_E = -0.1966`, `z = -1.44σ`, `p = 0.196` SGWB-weighted `6–65 nHz`, parity `rho_B = +0.2097`; `rho_E = -0.0129`, `z = -0.91σ`, `p = 0.365` broadband `6–190 nHz`; peak `5.94 nHz` LEE `p = 0.171`).

| Probe / Target | Sample / Band | Headline Measurement | Control / Diagnostic Verdict |
|---|---|---|---|
| Blind `VariMicrolensing` | `6` events (`\|b\| <= 5.8°`) | Lead `6059400613544951552` (`dchi2 = 818.9`, `JK = 664.2`) | Blind to photometry; `0/74,528` time-shuffled null FPs |
| Priority DR5/RV Targets | `5981274088950305536`, `5250939123881441920`, `4036111648680247424` | `dchi2 = 111.9–257.3`, flat `0.007–0.023 mag` phot | `0` ironclad dark BHs over `5.5 yr`; edge-epoch/binary caveats |
| Visually Demoted Artifacts | `5001737875756534144`, `1298900437908669568`, `4933460574492655360` | `-0.315 mag` SGP flare, `-0.233 mag` + `1.50"` blend, `psi~315°` spikes | Caught by `EpochPhotometry` + scan-angle audit |
| AC VSH GW / ULDM Limits | `6–200 nHz` (`5.33B` transits, `3,072` px) | Best `h_0 < 1.52e-12` (median `2.28e-11`); notched `291×–12,375×` | `7.9×` deeper than DC `1.2e-11`; `E2/diff_G = 0.359` proves gating systematics |
| Gaia DR4 × NANOGrav 15-yr | `68` pulsars (`2014–2020`, `1,000` SO(3)) | `rho_E = -0.1966` (`p = 0.196` SGWB), `-0.0129` (`p = 0.365` broad) | Clean null; parity-odd `rho_B = +0.2097` / `+0.0031` |

## Discussion
Thirteen of `12,435` (`0.10%`) Golden Sample files were omitted without affecting `100%` `NSIDE=16` sky coverage, background stars behind `LAWD 37` and `Proxima Cen` (`G = 16.56–19.40`) lie below the `G < 16` sample floor, and long-period eccentric binaries near baseline edges (`2014.9–2015.3`, `2019.6–2019.9`) dominate the 5.5-yr background. Decisive next tests are RV monitoring and Gaia DR5 10.5-yr astrometry of the 3 priority targets, plus per-gate/window-class calibration in DR5 to remove the magnitude-dependent `l = 2` quadrupole floor.
