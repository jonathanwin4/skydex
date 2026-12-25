---
id: euclid-q2-bulge-microlensing-dark-lens-psf-census
name: "Euclid Q2 Galactic Bulge Microlensing PSF Census: 752 Historical Events, 1,800-Injection Calibration, and Three Dark Compact-Remnant Candidates"
batch_count: 3
short_description: "Euclid Q2 VIS PSF deconvolution of 752 historical bulge microlenses yields 3 dark compact-remnant (WD/NS/BH) candidates"
subtitle: "752/753 EGBS microlenses · 1,800 real-image PSF injections · 218 field nulls (15.6% floor) · 3 caveated dark WD/NS/BH candidates"
claim: "A uniform, injection-calibrated multi-dither Euclid Q2 VIS empirical-PSF deconvolution census across 752 of 753 priority historical Galactic Bulge microlensing events (from 7,801 HistoricList events across all nine 4.8 deg^2 EGBS fields, paired with 466 blindly fitted OGLE-III/IV PSPL+parallax light curves, 218 isolated field-star nulls establishing a 15.6% crowding/PSF false-resolved floor, and 1,800 real-image companion injections achieving 100.0%/98.6%/90.3% equal-flux completeness at 250/180/120 mas) shows rising raw double-PSF fit rates across population controls (15.6% field nulls -> 32.0% -> 37.3% -> 46.4% -> 50.0% across N=8 planetary lenses, 95% CI 21.5%-78.5%; 3/7 = 42.9% without OGLE-2014-BLG-1760), separates OGLE-2011-BLG-0462's 412 mas neighbor/source pair, fits crowded-field doubles near four published planetary events without identifying any lens or host (fitted separations are 1.5-4.0x the predicted lens-source separations, and 13 of 16 doubles among 45 planetary controls start >= 200 mas from the nominal event coordinate), uncovers systematic 0.4-0.9 arcsec pre-2010 OGLE-III astrometric offsets in HistoricList, and identifies three unsaturated single-PSF parallax dark compact-remnant (WD/NS/BH) candidates (OGLE-2016-BLG-0289, carrying +1.12 mag unresolved blend flux with f_s = 0.437; OGLE-2014-BLG-0030; and OGLE-2017-BLG-0328, carrying a 761.6 mas HistoricList match offset and f_s = 1.295 negative blending). All three light-curve fits have unrescaled chi^2/dof = 2.56-3.02 (inflating raw Delta-chi^2_par by 2.6-3.0x and lowering OGLE-2014-BLG-0030's rescaled pi_E significance from 3.5 sigma to ~2.2 sigma); Euclid flux limits exclude main-sequence lenses down to relative proper motions of 1.80-2.55 mas/yr while remaining degenerate across massive WD/NS/BH masses without direct astrometric theta_E or multi-survey parallax confirmation."
claim_type: archival survey
status: candidate
kind: archival-survey
uat:
  - Gravitational microlensing
  - Microlensing parallax
  - Stellar mass black holes
  - Galactic bulge
moving: false
discoverer: "Brian Jordan (@bcjordan)"
discovered_date: "2026-12-23"
viewer: figure
images:
  cutout: findings/assets/euclid-q2-bulge-microlensing-dark-lens-psf-census/hero_ogle2016blg0289_euclid_vis_vvv.webp
  figure: findings/assets/euclid-q2-bulge-microlensing-dark-lens-psf-census/fig4_mass_distance_dark_limits.webp
  figure_caption: "Mass-parallax plane of 40 Euclid Q2 EGBS parallax microlenses and main-sequence flux exclusion across relative proper motion"
  crosshair: false
  fov_arcsec: 18
  cutout_label: "OGLE-2016-BLG-0289: Euclid Q2 VIS (0.16\" PSF) + VVV NIR dark-sky cutout & full census diagnostics"
  scale_label: "18\"×18\" Euclid Q2 VIS + VVV NIR · 752 microlenses · 9 EGBS fields (4.8 deg^2)"
  cutouts:
    - src: findings/assets/euclid-q2-bulge-microlensing-dark-lens-psf-census/hero_ogle2016blg0289_euclid_vis_vvv.webp
      label: "OGLE-2016-BLG-0289 (18\"×18\", N up, E left): Euclid Q2 VIS (0.16\" PSF) + VVV NIR cutout of single-PSF dark compact-remnant candidate (+1.12 mag unresolved blend)"
    - src: findings/assets/euclid-q2-bulge-microlensing-dark-lens-psf-census/fig4_mass_distance_dark_limits.webp
      label: "Parallax dark-lens discovery plane (N = 40) and main-sequence flux exclusion curves vs. relative proper motion"
    - src: findings/assets/euclid-q2-bulge-microlensing-dark-lens-psf-census/fig3_top_dark_candidates_cutouts_and_lcs.webp
      label: "Blind OGLE light curves and Euclid Q2 VIS cutouts/PSF residuals for the top 8 parallax finalists (3 Tier-1 + downgrades/rejections)"
    - src: findings/assets/euclid-q2-bulge-microlensing-dark-lens-psf-census/fig2_benchmarks_and_crowded_field_doubles.webp
      label: "Gold benchmarks: OGLE-2011-BLG-0462 (412 mas pair), 4 crowded-field double-PSF fits near planetary events (hosts unconfirmed), and single-PSF control OGLE-2011-BLG-0037"
    - src: findings/assets/euclid-q2-bulge-microlensing-dark-lens-psf-census/fig1_injection_controls_and_calibration.webp
      label: "1,800-injection recovery heatmap, ~3 mas astrometric accuracy, VIS-I_OGLE color-extinction fit, and monotonic control progression"
coords: null
summary_rows:
  - label: Census scope
    value: "752 / 753 priority microlenses"
    dim: "9 Euclid Q2 EGBS fields (4.8 deg^2, 72 x 400 s VIS frames); 466 blind OGLE-III/IV fits from 7,801 HistoricList events"
  - label: Injection & null floor
    value: "100% @ 250m · 15.6% null floor"
    dim: "N = 1,800 injections (98.6% @ 180m, 90.3% @ 120m; ~3 mas sep err); 218 field nulls set 15.6% PSF/crowding floor"
  - label: Control progression
    value: "15.6% -> 32.0% -> 37.3% -> 46.4% -> 50.0%"
    dim: "Raw double-PSF fit rate, not host IDs: nulls, long-tE, short-tE, high-sep, planetary (4/8, 95% CI 21.5%-78.5%; 3/7 without OB141760)"
  - label: Planetary-event doubles
    value: "0 confirmed host identifications"
    dim: "16/45 planetary controls fit as doubles; 13/16 start >= 200 mas from the nominal coordinate; 4 illustrated fits exceed predicted separations by 1.5-4.0x"
  - label: Tier-1 finalists
    value: "3 caveated dark WD/NS/BH candidates"
    dim: "OB160289 (+1.12m blend), OB140030 (rescaled pi_E ~2.2 sigma), OB170328 (761.6 mas offset, f_s=1.295); chi^2/dof=2.56-3.02"
  - label: Astrometric audit
    value: "0.4\"-0.9\" pre-2010 OGLE-III offsets"
    dim: "HistoricList pre-2010 med 361 mas (p90 707 mas) vs post-2010 200 mas (p90 412 mas); OB05390 922 mas, OB06109 762 mas"
credit:
  observed_by: "ESA Euclid Consortium (Euclid Q2 Galactic Bulge Survey via NASA/IPAC IRSA); OGLE-III/IV Early Warning System; ESO VVV; ESA Gaia DR3"
  catalogs: "Bozza et al. (2025, arXiv:2511.03307) euclid-egbs HistoricList & planetary lens list; Keck follow-up of OGLE-2014-BLG-1760 (arXiv:2502.12942); OGLE-III/IV EWS; ESO VVV V3; AAVSO VSX"
  analyzed_by: "Brian Jordan (@bcjordan)"
data:
  survey: "Euclid Quick Data Release 2 (Q2) Galactic Bulge Survey (EGBS) + OGLE-III/IV EWS"
  release: "s3://nasa-irsa-euclid-q2/q2/data/ (obsid 067070, 2025 Mar 23-24, VIS-only) + public OGLE-III/IV EWS & ESO VVV TAP"
  usage_rules: "All inputs are public non-embargoed archive products (ESA Euclid Q2 via NASA/IPAC IRSA, OGLE-III/IV EWS, ESO VVV V3, ESA Gaia DR3, AAVSO VSX)."
known_check:
  date: "2026-12-23"
  sources:
    - "Bozza et al. (2025, arXiv:2511.03307) euclid-egbs HistoricList and planetary microlensing tables"
    - "arXiv full-text API and NASA ADS / web literature search for OGLE-2016-BLG-0289, KMT-2016-BLG-0507, OGLE-2014-BLG-0030, OGLE-2017-BLG-0328, MOA-2017-BLG-346"
    - "Wyrzykowski et al. (2016) OGLE-III dark-lens catalog, Sahu et al. (2022), Lam et al. (2022), and Mroz et al. (2022)"
    - "ESO VVV DR3/V3 (Y/J/H/Ks), ESA Gaia DR3, and AAVSO VSX"
    - "Full Skydex repository audit across all 2,143 existing findings"
  result: "Zero prior Skydex listings or published AO/HST/parallax dark-lens papers for OGLE-2016-BLG-0289 (KMT-2016-BLG-0507), OGLE-2014-BLG-0030, or OGLE-2017-BLG-0328 (MOA-2017-BLG-346; flagged in VSX as Gaia DR3 4056616337915409536 type L, likely triggered by the 2017-2018 lensing event itself and explicitly flagged for post-2018 baseline verification). Explicitly credits Bozza et al. (2025), Sahu et al. (2022)/Lam et al. (2022)/Mroz et al. (2022) for benchmark OGLE-2011-BLG-0462, Lam et al. (2022) for control OGLE-2011-BLG-0037, and Wyrzykowski et al. (2016) for saturated known candidate OGLE-2006-BLG-095."
reported_to: "not yet"
reproduce:
  command: "python3 findings/code/euclid-q2-bulge-microlensing-dark-lens-psf-census/reproduce.py"
  files:
    - path: findings/code/euclid-q2-bulge-microlensing-dark-lens-psf-census/reproduce.py
      label: Stdlib-only deterministic verifier for catalog counts, 1,800-injection calibration, controls, unconfirmed planetary-event doubles, offsets, chi^2/dof rescaling, and WD/NS/BH mass degeneracies
    - path: findings/code/euclid-q2-bulge-microlensing-dark-lens-psf-census/euclid_753_microlensing_psf_catalog.csv
      label: Full 753-target multi-dither Euclid VIS photometry, 1-star/2-star PSF deconvolution, and 95% lens-light upper limits
    - path: findings/code/euclid-q2-bulge-microlensing-dark-lens-psf-census/dark_lens_parallax_finalists.csv
      label: All 40 clean parallax long-tE (>= 60 d) events with mass-luminosity limits and dark-lens probabilities
    - path: findings/code/euclid-q2-bulge-microlensing-dark-lens-psf-census/analysis_summary.json
      label: Per-field PSF thresholds, 25-cell 1,800-injection recovery matrix, color-extinction calibration, and population control statistics
    - path: findings/code/euclid-q2-bulge-microlensing-dark-lens-psf-census/forensic_vetted_finalists.json
      label: Multi-band ESO VVV (Y/J/H/Ks), Gaia DR3, light-curve coverage, and slow-pair exclusion audit for top parallax finalists
  repo: null
  data_inputs: "Public Euclid Q2 EGBS calibrated VIS exposures (s3://nasa-irsa-euclid-q2/q2/data/, obsid 067070), Bozza et al. (2025) HistoricList, OGLE-III/IV EWS light curves, ESO VVV TAP, Gaia DR3, and AAVSO VSX."
---

## Plain-language summary

Using the high-resolution Euclid Quick Data Release 2 (Q2) Galactic Bulge Survey, we deconvolved multi-dither space-based images of 752 historical gravitational microlensing events—calibrated against 1,800 synthetic companion injections, 218 isolated field stars (`15.6%` crowding/PSF false-resolved floor), and known planetary and black-hole lenses—to test whether long-duration events hide unseen stellar remnants. After infrared and visual vetting, we report three unsaturated single-PSF dark compact-remnant candidates (`OGLE-2016-BLG-0289`, `OGLE-2014-BLG-0030`, and caveated `OGLE-2017-BLG-0328`) that exclude main-sequence lenses down to low relative proper motions (`1.80–2.55 mas/yr`), while noting explicit photometric/astrometric caveats (`+1.12 mag` unresolved blend on `OB160289`; `χ²/dof = 2.56–3.02` error rescaling reducing `OB140030` `π_E` to `~2.2σ`; `761.6 mas` match offset and `f_s = 1.295` on `OB170328`) and mass degeneracy across white dwarfs, neutron stars, and black holes pending astrometric Einstein-radius measurements.

## Introduction

Late-time space imaging of historical Galactic Bulge microlensing events resolves luminous lenses once relative proper motion (`μ_rel`) separates source and lens, while tight flux limits on long-timescale (`t_E ≥ 60 d`), high-parallax (`π_E`) events isolate dark compact remnants—white dwarfs (WDs), neutron stars (NSs), and black holes (BHs), as established for `OGLE-2011-BLG-0462` (Sahu et al. 2022; Lam et al. 2022; Mróz et al. 2022). Bozza et al. (2025, `arXiv:2511.03307`) compiled `7,801` historical microlensing events (`HistoricList`) inside the public Euclid Q2 Galactic Bulge Survey (`4.8 deg²`, fields `F1–F9`, 2025 March 23–24, `16 × 400 s` VIS exposures per field; VIS-only in Q2). We execute the first uniform, injection-calibrated multi-dither VIS PSF deconvolution census across `752` priority events, paired with blind OGLE-III/IV parallax fits and ESO VVV/Gaia/VSX vetting.

## Methods

Cross-matching `7,801` `HistoricList` events against OGLE-III (`4,057`), OGLE-IV (`22,218`), published planetary lenses, and `20,736` Euclid Q2 VIS quadrants placed `7,800/7,801` on active quadrants (`4,173` OGLE matches; `344` with `t_E ≥ 60 d`). Before inspecting any Euclid frame, we blindly fitted `466/466` OGLE light curves (`346` long-`t_E`, `5` benchmarks, `15` planetary lenses, `100` short-`t_E` `10–30 d` controls) with PSPL and Gould (2004) geocentric annual-parallax models (`u_0 > 0` and `u_0 < 0`), recovering `190` clean long-`t_E` events and `45` with raw `Δχ²_par ≥ 16` (`40` surviving Euclid cuts). Because raw OGLE-IV photometric errors are not rescaled to `χ²/dof = 1`, we report both raw `χ²/dof` (`2.56–3.02` for Tier-1 finalists) and rescaled parallax uncertainties (`err_piE × √(χ²/dof)`).

Across all nine fields, we fitted `72` calibrated `400 s` VIS exposures (`8` dithers spanning all `4` pointings = `3,200 s`/field) using un-resampled multi-dither 1-star vs. 2-star empirical ePSFs (`FWHM = 169.3 mas`) for `752/753` targets (`342` OGLE long-`t_E`, `210/211` MOA/KMT long-`t_E`, `150` short-`t_E`, `45` planets, `5` benchmarks; `1` had zero overlapping dithers), plus `218` isolated field-star nulls (`det_thresh_dchi2 = 119–286`) and `1,800` real-image companion injections (`50–250 mas`, `Δm = 0–4 mag`). Because Q2 EGBS is VIS-only, we calibrated `VIS_AB − I_OGLE = (+0.831) + (+0.113) A_I` (`σ_MAD = 0.233 mag`, `RMS = 0.180 mag`) on isolated single OGLE stars and vetted finalists with ESO VVV (`Y/J/H/Ks`), Gaia DR3, AAVSO VSX, and visual cutout/light-curve inspection.

## Results

### Calibration, Controls, Benchmarks, and Pre-2010 OGLE-III Astrometric Offset Audit

Across `1,800` injections, strict 2-star completeness reaches `100.0% / 100.0% / 90.3%` at `250 mas` (`Δm = 0, 1, 2`), `98.6% / 97.2% / 84.7%` at `180 mas`, `90.3% / 84.7%` at `120 mas`, and `70.8%` at `80 mas` (`Δm = 0`), with `~3 mas` median separation accuracy. Raw double-PSF fit rates (the static `resolved_2star` flag) and median ellipticities rise monotonically above the **`15.6%` (`N = 218`) isolated field-star null false-positive floor** (reflecting bulge crowding and residual PSF mismatch): field nulls (`15.6%`, `e = 0.040`, `N = 218`) → parallax long-`t_E` OGLE (`32.0%`, `e = 0.075`, `N = 122`) → short-`t_E` controls (`37.3%`, `e = 0.094`, `N = 142`) → high-separation short-`t_E` `P_100 ≥ 0.30` (`46.4%`, `e = 0.094`, `N = 69`) → planetary lenses `Δθ ≥ 70 mas` (`50.0%`, `4/8`, Wilson 95% CI `21.5%–78.5%`, `e = 0.164`, small-sample). The last step is fragile: omitting `OGLE-2014-BLG-1760` gives `3/7` (`42.9%`, `e = 0.132`), below the `46.4%` high-separation control rate. These rates count two-component fits, not correct lens–source assignments.

Euclid separates `OGLE-2011-BLG-0462`'s `412 mas` (`0.41″`) neighbor (`VIS = 17.74`) and source (`VIS = 20.75`), recovers Lam et al. (2022) control `OGLE-2011-BLG-0037` as a single PSF (`Δχ² = 57`), and flags `OGLE-2005-BLG-390` (`VIS = 17.14`) as core-saturated.

**Double-PSF fits near published planetary events are not host identifications.** Of `45` planetary controls, `16` are fitted as doubles, and `13/16` of those fits start `≥ 200 mas` from the nominal event coordinate. They represent crowded-field PSF double-fit detections rather than confirmed lens–source pairs. The four illustrated fits all have separations larger than the predicted lens–source separation:

| Event | Fitted / predicted separation (mas) | `Δχ²` | Start offset (mas) | Association |
|---|---:|---:|---:|---|
| `OGLE-2006-BLG-109` (benchmark set) | `329.1` / `81.5` | `962` | `762` | Unconfirmed |
| `OGLE-2013-BLG-0341` | `194.1` / `127.1` | `244` | `500` | Unconfirmed |
| `KMT-2016-BLG-2142` | `272.0` / `74.2` | `1,058` | `100` | Unconfirmed |
| `OGLE-2014-BLG-1760` (`MOA-2014-BLG-547`) | `242.1` / `96.44` (Keck), `132.7` (catalog) | `963` | `500` | Unconfirmed |

Predictions are from the Bozza et al. (2025) list, except the Keck value, which extrapolates the `9.144 ± 0.063 mas/yr` motion of `arXiv:2502.12942` over `10.55 yr`; its difference from the catalog value is unexplained. In the field of `OGLE-2014-BLG-1760`, six VIS dithers favor two components in a crowded blend, but the pair's axis (PA `168.3°`) also differs from the Keck direction (`59.5°`) by `71°` even if the components are swapped, the two-star fit remains poor (`χ²/dof = 10.5`), and a fit to the alternative source peak is not significant (`Δχ² = 20.8` against a `238.3` threshold). The lens and source remain unidentified in these images. The original fit flags are kept unchanged in the catalog. Confirming any association requires per-object source astrometry and flux, with chance neighbors and no counterpart as explicit alternatives. The three dark-lens finalists below are separate from these planetary controls.

Cross-matching against Euclid 2025.2 ICRS uncovers systematic `0.4″–0.9″` offsets in `HistoricList` for pre-2010 OGLE-III/MOA events (`N = 192`: median `361 mas`, 90th pct `707 mas`; `OGLE-2005-BLG-390` `922 mas`, `OGLE-2006-BLG-095` `806 mas`, `OGLE-2006-BLG-109` `762 mas`) versus post-2010 events (`N = 560`: median `200 mas`, 90th pct `412 mas`), requiring joint astrometric+photometric matching (`1.15″` radius).

### Vetted Dark Compact-Remnant (WD / NS / BH) Finalists and Rejections

VVV/Gaia/VSX and visual vetting rejected bright IR blends (`OGLE-2018-BLG-0032`, `Ks = 12.99`, `VIS − H = 5.45`; `OGLE-2015-BLG-0703`, `G = 18.52`, `H = 13.98` neighbor + diffraction spike) and downgraded seasonal-gap, crowded, or saturated events (`OGLE-2016-BLG-0001`, `OGLE-2012-BLG-0020`, and known OGLE-III candidate `OGLE-2006-BLG-095`, Wyrzykowski et al. 2016, saturated at `VIS = 16.82`). Three unsaturated single-PSF parallax candidates pass the photometric/PSF cuts, each carrying explicit caveats noted below:

| Event (Cross-ID) | Verdict | `t_E` (d) | `π_E` raw / rescaled (`χ²/dof`) | `I_s` / `VIS` (`Δm_ex`, `f_s`) | `I_ul,95` / `e` | `μ_min,MS` (`M_min`) | Remnant `μ_rel` Regimes (mas/yr) | `P_dark` (`BH`/`NS`/`WD`) |
|---|---|---:|---:|---:|---:|---:|---|---:|
| `OGLE-2016-BLG-0289` (`KMT-2016-BLG-0507`) | **Tier-1 (1)\*** | `227.6` | `0.132±0.011` / `±0.019` (`2.84`) | `19.53`/`19.42` (`+1.12`, `0.437`) | `18.25`/`0.044` | `1.80` (`1.04 M☉`) | WD `1.80–2.42` · NS `2.42–4.33` · BH `>4.33` | `0.992` (`0.62`/`0.37`/`0.01`) |
| `OGLE-2014-BLG-0030` | **Tier-1 (2)†** | `149.9` | `0.088±0.025` / `±0.039` (`2.56`) | `19.27`/`19.96` (`+0.53`, `0.637`) | `18.88`/`0.037` | `2.55` (`1.46 M☉`) | WD/MS `≤2.55` · NS `2.44–4.37` · BH `>4.37` | `0.937` (`0.61`/`0.33`/`0.00`) |
| `OGLE-2017-BLG-0328` (`MOA-2017-BLG-346`) | **Tier-1 (3)‡** | `234.6` | `0.212±0.023` / `±0.040` (`3.02`) | `17.73`/`19.04` (`-0.27`, `1.295`) | `18.57`/`0.033` | `2.00` (`0.74 M☉`) | WD `2.00–3.77` · NS `3.77–6.73` · BH `>6.73` | `0.983` (`0.24`/`0.64`/`0.11`) |
| `OGLE-2016-BLG-0001` | Tier-2 (Gap) | `127.3` | `0.282±0.022` (`2.31`) | `19.67`/`21.03` (`-0.17`, `1.191`) | `20.64`/`0.102` | `3.40` (`0.52 M☉`) | Rising wing in gap; WD-favored | `0.807` (`0.00`/`0.19`/`0.62`) |
| `OGLE-2012-BLG-0020` | Tier-2 (Crowd) | `342.3` | `0.152±0.030` (`2.31`) | `20.60`/`22.61` (`-1.04`, `0.242`) | `22.42`/`0.284` | `0.55` (`0.42 M☉`) | Peak in gap; crowded 2-star clump | `1.000` (`0.83`/`0.18`/`0.00`) |
| `OGLE-2006-BLG-095` | Tier-2 (Sat) | `359.4` | `0.090±0.010` (`1.36`) | `15.57`/`16.82` (`-0.26`, `1.158`) | `15.96`/`0.131` | `1.35` (`1.81 M☉`) | Known Wyrzykowski+16; VIS saturated | — (sat) |
| `OGLE-2012-BLG-0009` | Marginal/Ctrl | `86.8` | `0.161±0.015` (`2.29`) | `17.53`/`18.64` (`-0.10`, `0.740`) | `18.54`/`0.056` | `4.90` (`0.89 M☉`) | K-dwarf (`0.85 M☉`) or WD allowed | `0.512` (`0.00`/`0.32`/`0.20`) |
| `OGLE-2018-BLG-0032` | Rejected (IR) | `518.9` | `0.111±0.017` (`1.92`) | `21.35`/`18.97` (`+3.56`, `0.036`) | `17.26`/`0.016` | — | Bright VVV IR (`Ks=12.99`), `0.37m` bump | — |
| `OGLE-2015-BLG-0703` | Rejected (Vis) | `147.2` | `0.190±0.060` (`2.23`) | `21.32`/`21.39` (`+0.97`, `0.131`) | `19.86`/`0.264` | — | Bright Gaia/VVV (`H=13.98`) + spike | — |

*\*`OGLE-2016-BLG-0289` is an unresolved single PSF in Euclid VIS (`0.0 mas` match offset) but carries **`+1.12 mag` excess blend flux** (`f_s = 0.4374`), which is conservatively absorbed into `I_ul,95 = 18.25`.*
*†`OGLE-2014-BLG-0030` has `χ²/dof = 2.56` (`Δχ²_par,raw = 339`, rescaled `~132`); inflating `err_piE` by `√2.56 = 1.60` widens `0.088 ± 0.0245` (`3.59σ`) to **`0.088 ± 0.0392` (`~2.24σ`)**, making its parallax detection marginal pending multi-survey data.*
*‡`OGLE-2017-BLG-0328` (`χ²/dof = 3.02`) is strongly caveated by a **`761.6 mas` Euclid–HistoricList astrometric offset** (nearly `2×` the post-2010 90th percentile of `412 mas`), unphysical **`f_s = 1.2953` (`-30%` negative blending)** in the blind OGLE fit, and an AAVSO VSX `L` tag (`Gaia DR3 4056616337915409536`, likely triggered by the 2017–2018 lensing bump); source identification and post-2018 baseline stability must be verified directly on OGLE difference images.*

## Discussion

Without a direct astrometric Einstein-radius measurement (`θ_E`), photometric parallax plus Euclid VIS flux limits constrain `M_L(μ_rel) = μ_rel t_E / (κ π_E)` only along a one-parameter proper-motion locus; **none of the three Tier-1 finalists can be claimed as an unambiguous black hole or neutron star**. Moreover, all three Tier-1 OGLE fits exhibit unrescaled `χ²/dof = 2.56–3.02`, which inflates raw `Δχ²_par` by `2.6–3.0×` and underestimates `err_piE` by `1.60–1.74×` (reducing `OGLE-2014-BLG-0030` to `~2.2σ` in `π_E`); `OGLE-2016-BLG-0289` has `+1.12 mag` of unresolved blend flux (`f_s = 0.4374`); and `OGLE-2017-BLG-0328` requires astrometric re-verification due to its `761.6 mas` catalog match offset and `f_s = 1.295` negative blending. Although main-sequence lenses are excluded above `μ_min,MS = 1.80, 2.55, 2.00 mas/yr` (`M_L ≥ 1.04, 1.46, 0.74 M☉`), a **massive white dwarf** (`≤ 1.4 M☉`, dark in VIS) remains allowed across `μ_rel = 1.80–2.42 mas/yr` for `OGLE-2016-BLG-0289`, `μ_rel ≤ 2.44 mas/yr` for `OGLE-2014-BLG-0030`, and `μ_rel = 2.00–3.77 mas/yr` for `OGLE-2017-BLG-0328`, while an ultra-slow (`μ_rel < 1.8–2.5 mas/yr`) M/K dwarf or unmodeled xallarap/binary-source systematic in single-survey OGLE photometry could mimic annual parallax. The decisive next tests are joint multi-survey (`OGLE + KMTNet + MOA`) rescaled parallax/xallarap modeling, difference-image astrometry for `OGLE-2017-BLG-0328`, and deep NIR AO/JWST or future Roman/Euclid multi-epoch imaging.
