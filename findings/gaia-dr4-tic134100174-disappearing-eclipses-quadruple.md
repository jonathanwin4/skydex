---
id: gaia-dr4-tic134100174-disappearing-eclipses-quadruple
name: "TIC 134100174 (Gaia DR4 5407740790666066816): Rapid Eclipse-Depth Evolution in a Compact Triple and a Candidate Wide Fourth Companion"
short_description: "G=9.68 DR4 triple (40.4d in 847d, i_mut=44.4 deg) eclipses evolve & vanish 2019-26 in TESS + cand. 7,210 AU 4th star"
claim: "Combining Gaia DR4 nss_multiple_orbits (OrbitalAlternativeMultiple and SB2SB1; 119 raw AL transits at 49.8 uas RMS, 19 double-lined SB2 RVs, and nss_masses: M1 = 0.960 +/- 0.051, M2 = 0.809 +/- 0.049, M3 = 0.503 +/- 0.060 Msun; P_in = 40.42 d, e_in = 0.165, P_out = 847.0 d, e_out = 0.240, J2017.5 i_mut = 44.42 deg, L_in/L_out = 0.350, d_corr = 123.70 +/- 0.12 pc) with 9 sectors of archival MAST TESS photometry (2019-2026, 61,798 cadences) reveals rapid eclipse-depth evolution and apparent eclipse cessation in the bright southern solar-type triple TIC 134100174 (TYC 8190-401-1, CPD-48 2905, CD-48 5213, 2MASS J10003846-4858359), alongside a candidate wide comoving M4.5V-M5V fourth companion (Gaia DR4 5407740756303394560 at 58.29 arcsec, PA = 218.8 deg, 7,210 AU; DR4 d = 123.15 +/- 0.83 pc, Delta_plx_corr = +0.036 +/- 0.055 mas [+0.66 sigma], Delta_v_tan = 75.7 +/- 16.7 m/s vs projected escape-speed upper bound v_esc,proj = 772 m/s, RUWE = 1.030, zero broad-box matches among 2,357 local stars with complete astrometry; RV unmeasured) forming a candidate (2+1)+1 hierarchical quadruple. Exposure-integrated limb-darkened eclipse fits (1800s/600s/200s; chi2 = 772.4 on N = 860 pts; conditional R1 = 1.015, R2 = 0.779 Rsun, l21_TESS = 0.353) trace monotonic drift away from edge-on: (1) 2019-03-17 (Sec 9 SPOC): near-central 45.1% primary (T14 = 10.78 h, b = 0.063 Rsun, |90-i| = 0.052 deg, RMS 0.23 ppt); (2) 2021-03-13 (Sec 36 active CCD-border x = 4 rescue, WCS 1.475 px off-edge): narrowed T14 = 8.88 h primary (b = 1.018 Rsun, |90-i| = 0.845 deg, free f_dil = 0.802; constant-b null rejected by Delta_chi2 = +1,491 independent of dilution, with b36 = 1.018-1.020 Rsun across 3 reductions of 2 nested apertures); (3) 2023 Mar-Apr (Sec 63 SPOC): apastron primary undetected (cond. 95% sensitivity 2.84 ppt) while the periastron secondary is detected at 9.2 ppt (T14 = 3.38 h, b = 1.622 Rsun, |90-i| = 1.840 deg); and (4) seven retrospective 2025-2026 windows (Sec 89, 90, 99, 110, 111): nondetections with frozen out-of-window conditional post-detrending sensitivities 0.40-5.90 ppt (S99 pri 5.63/5.90 ppt; stitched Sec 110+111 covers 35/41 and 37/41 offsets across a 0.220 d gap; two sector-edge excursions at S99 BTJD 4047.1357 and S110/111 BTJD 4370.8692 inspected and non-eclipse). Measured TESS-SPOC aperture-photocenter offsets (Sec 9 r = 0.321\", 3-sigma < 0.34\"; Sec 63 r = 0.836\", 3-sigma < 1.85\" reg / < 2.14\" mean-diff; 0 Gaia stars G < 18.5 within 15.24\"; 53.66\" star up to 8.07 ppt G / 11.38 ppt RP before aperture losses, >22x outside centroid radius) strongly disfavor resolved field contaminants, while absolute localization and unresolved blend exclusion require registered difference-image PRF modeling. Three-body DOP853 integrations (|Delta E/E| <= 3.1e-9; 14x14 orbital covariance + separately correlated mass draws; epoch-sampled median signed di_in/dt = +0.445 deg/yr, abs -0.323 deg/yr) conditioned at i_in(2017.5) = 89.50 deg (+1.51 sigma from Gaia's 87.72 +/- 1.17 deg) are consistent with the expected precession and nutation (chi2 = 0.14 vs linear 0.43; Delta_chi2 = 0.29), while Sector 10 conjunction predictions span 0.723 d across timing anchors (1581.976 2023-anchored inside gap, 1581.551 direct N-body, 1581.253 2019-anchored)."
claim_type: new discovery
kind: hierarchical-triple-disappearing-eclipses
uat:
  - Multiple stars
  - Trinary stars
  - Eclipsing binary stars
  - Astrometric binary stars
moving: false
discoverer: "River Baig (@AlchemistChaos)"
discovered_date: "2026-12-22"
viewer: figure
images:
  cutout: null
  fov_arcsec: 120
  survey: auto
  figure: findings/assets/gaia-dr4-tic134100174-disappearing-eclipses-quadruple/figure.webp
  figure_caption: "Red-Team-verified dossier for the Gaia DR4 hierarchical triple TIC 134100174 (Gaia DR4 5407740790666066816, G = 9.685, d = 123.7 pc) and its candidate wide M5V fourth companion: (a) exposure-integrated TESS eclipse evolution across 2019 (Sec 9, near-central 45.1%, T14 = 10.78 h), 2021 (Sec 36 CCD-border rescue, T14 = 8.88 h; constant-b null rejected by Delta_chi2 = +1,491 independent of dilution), 2023 (Sec 63, apastron primary undetected while periastron secondary is 9.2 ppt), and seven retrospective 2025-2026 nondetection windows (conditional sensitivities 0.40-5.90 ppt); (b) live MAST TESS-SPOC lost-light offsets relative to the out-of-eclipse aperture photocenter (Sec 9 < 0.34\", Sec 63 < 1.85\" reg / < 2.14\" mean-diff; 0 Gaia stars G < 18.5 within 15.24\"; 53.66\" neighbor 8.1 ppt G / 11.4 ppt RP before aperture losses, >22x outside) strongly disfavoring resolved contaminants while noting registered difference-image PRF modeling is required for unresolved blends; (c) Gaia DR4 proper-motion match of the candidate wide M4.5V-M5V fourth companion Gaia DR4 5407740756303394560 at 58.29\" (7,210 AU, Delta_plx_corr = +0.66 sigma, Delta_v_tan = 75.7 +/- 16.7 m/s vs projected escape-speed upper bound 772 m/s, zero broad-box matches among 2,357 local stars with complete astrometry); (d) 200-draw Gaia DR4 3-body DOP853 integrations (14x14 orbital block + separately correlated mass draws) vs. TESS inclinations, with conditioned i_in(2017.5) = 89.50 deg (+1.51 sigma) consistent with expected precession and nutation (chi2 = 0.14 vs linear 0.43)."
coords:
  ra_deg: 150.160445
  dec_deg: -48.977000
  epoch_mjd: null
identifiers:
  - "Gaia DR4 5407740790666066816"
  - "Gaia DR2 5407740786353655552"
  - "TIC 134100174"
  - "TYC 8190-401-1"
  - "CPD-48 2905"
  - "CD-48 5213"
  - "UCAC4 206-036518"
  - "2MASS J10003846-4858359"
  - "Gaia DR4 5407740756303394560 (candidate wide 4th star)"
summary_rows:
  - label: Inner triple (Gaia DR4)
    value: "40.42 d (0.96+0.81 Msun) in 847.0 d (+0.50 Msun), i_mut = 44.42 deg"
    dim: "OrbitalAlternativeMultiple (672 AL, 49.8 uas RMS) + SB2SB1 (19 SB2 RVs, Delta_chi2 = +3,320/+8,747 node lock); J2017.5 i_mut = 44.42 deg; L_in/L_out = 0.350; d = 123.70 +/- 0.12 pc"
  - label: TESS eclipse evolution
    value: "45.1% (2019) -> 8.88 h partial (2021) -> 9.2 ppt sec (2023) -> nondet. (2025-26)"
    dim: "Exposure-integrated fit (1800s/600s/200s): conditional R1 = 1.015, R2 = 0.779 Rsun, |90-i| = 0.052 -> 0.845 -> 1.840 deg; Sec 36 constant-b null killed at Delta_chi2 = +1,491; 2025-26 cond. 0.40-5.90 ppt"
  - label: TESS-SPOC centroid audit
    value: "Sec 9 r = 0.32\" (3s < 0.34\") & Sec 63 r = 0.84\" (3s < 1.85\" reg / < 2.14\" mean)"
    dim: "Strongly disfavors resolved contaminants (0 stars G < 18.5 within 15.24\"; 53.7\" star 8.1 G / 11.4 RP ppt, >22x outside); registered diff-image PRF needed for absolute localization/unresolved blends"
  - label: Candidate wide 4th star
    value: "Gaia DR4 5407740756303394560: 58.29\" (7,210 AU), cand. M4.5V-M5V (~0.15 Msun)"
    dim: "DR4 d = 123.15 +/- 0.83 pc (Delta_plx_corr = +0.66s), Delta_v_tan = 75.7 +/- 16.7 m/s (v_esc,proj = 772 m/s upper bound), RUWE = 1.030, 0/2,357 broad-box local matches; RV unmeasured"
  - label: 3-body N-body dynamics
    value: "MC200 3-ep median di/dt = +0.445 deg/yr; i0 = 89.50 deg (+1.51s) chi2 = 0.14"
    dim: "14x14 orb cov + separately corr. masses (|Delta E/E| <= 3.1e-9); consistent w/ expected prec. & nutation (linear chi2 = 0.43, Delta_chi2 = 0.29); Sec 10 anchors span 0.723 d (1581.25-1581.98)"
reproduce:
  command: null
  files: []
  repo: "https://github.com/AlchemistChaos/gaia-dr4-dark-companions/tree/v1.4.0"
  data_inputs: "Public ESA Gaia DR4 (gaia_source, nss_multiple_orbits, nss_masses, EpochAstrometry, RvsEpochParametersSingle, RvsEpochParametersDouble, EpochPhotometry), Gaia DR3 (10' VizieR cone I/355/gaiadr3, I/358/veb), MAST TESS (TESS-SPOC FITS & LCs Sec 9/10/63, QLP Sec 89/90/99, TESSCut FFIs Sec 36/110/111). Archive: Zenodo v1.4.0 (doi:10.5281/zenodo.25517120; Concept DOI 10.5281/zenodo.25403307)."
credit:
  observed_by: "ESA Gaia (DPAC); NASA TESS (MAST/SPOC/QLP/TESSCut)"
  measured_by: "River Baig (with Google Antigravity and independent Codex audit)"
  found_by: "Systematic Gaia DR4 nss_multiple_orbits precession-rate screen, 9-sector TESS archival rescue, live SPOC centroid vetting, 2' comoving search, and dual Red-Team verification by River Baig."
data:
  survey: "Gaia DR4 + Gaia DR3 + TESS"
  release: "Gaia DR4 (Dec 2026) & TESS Sectors 9-111"
  usage_rules: "Public ESA Gaia DR4/DR3, MAST TESS, and VizieR archival data."
known_check:
  date: "2026-12-22"
  sources:
    - "All 8 resolved aliases (5407740790666066816, DR2 5407740786353655552, TIC 134100174, TYC 8190-401-1, CPD-48 2905, CD-48 5213, UCAC4 206-036518, 2MASS J10003846-4858359) across VizieR EB/binary/triple/wide-binary catalogs (VSX, GCVS, WDS, INT4, SB9, Tokovinin MSC, Prsa+22 TESS EB, Gaia DR3 VEB, Borkovits/Rappaport/Czavalinga/Kostov compact-triple catalogs, El-Badry+21) -> 0 eclipsing/triple/quadruple hits (only DR3 single-orbit 847 d Orbital entry)"
    - "Live GAMS, Skydex / macrogrants/skydex, arXiv API, Zenodo -> 0 hits"
    - "Caveat: live CDS/Harvard SIMBAD endpoints timed out on 2026-12-22; one manual SIMBAD/ADS check noted prior to publication."
---

## Plain-language summary

TIC 134100174 is a bright, nearby 9.7-magnitude southern star system (123.7 parsecs away) that Gaia Data Release 4 solves as a tightly packed three-star system: two Sun-like stars circling each other every 40.4 days, orbited by a third red-dwarf star every 847 days on a steeply tilted (44.4-degree) orbit. Because that tilted third star steadily torques the inner binary's orbital plane, nine sectors of NASA TESS space telescope data from 2019 to 2026 catch the inner pair's eclipses rapidly shrinking and vanishing—from a near-central 45% dip in March 2019, to a narrowed partial eclipse in March 2021, to a tiny 0.9% grazing secondary eclipse in April 2023 (with the primary undetected), followed by nondetections across 2025 and 2026. Aperture-centroid offsets strongly disfavor resolved field contaminants (though registered difference-image PSF modeling is still needed to rule out unresolved blends), and checking the surrounding Gaia DR4 sky turned up a candidate wide fourth red-dwarf companion moving through space alongside the triple at 7,210 AU (awaiting radial-velocity verification of physical binding).

## Introduction

Compact hierarchical triples with few-year outer orbits and substantial mutual inclination ($i_{\rm mut} \gtrsim 30^\circ$) experience rapid orbital-plane precession on human timescales. Almost all previously known eclipse-depth-varying triples were found photometrically in *Kepler* or *TESS* data, requiring photodynamical light-curve inversion to infer the outer 3D orbit. ESA's Gaia Data Release 4 (`nss_multiple_orbits`) enables the inverse discovery path: computing secular inclination precession directly from Gaia's 3D astrometric+spectroscopic dual-orbit solutions and testing the prediction in archival multi-year TESS photometry. Screening Gaia DR4 `nss_multiple_orbits` for near-edge-on inclined compact triples surfaced `TIC 134100174` (`Gaia DR4 5407740790666066816`, `TYC 8190-401-1`, `CPD-48 2905`, `G = 9.685`, `d = 123.70 +/- 0.12 pc`), with no prior eclipsing-binary or compact-triple characterization found across VizieR catalogs, GAMS, Skydex, arXiv, or Zenodo through 2026 December 22 (SIMBAD timed out and is flagged for one manual check).

## Methods

I independently audited all raw Gaia DR4 epoch products (`119` `EpochAstrometry` AL transits, `19` double-lined `RvsEpochParametersDouble` + `5` single-lined RVS epochs, `114` `EpochPhotometry` transits) and retrieved Gaia DR4 `gaia_source` directly for the candidate `58.29"` wide companion (`5407740756303394560`) alongside a complete `10'` Gaia DR3 cone (`2,357` other stars with complete 5-parameter astrometry, `G < 18.5`) as an empirical local control. I downloaded all nine TESS sectors (`2019-03` to `2026-12`: TESS-SPOC `9, 10, 63`; QLP `89, 90, 99`; TESSCut FFI cutouts `36, 110, 111`), measured pointing-corrected (`MOM_CENTR - POS_CORR`) lost-light offsets relative to the out-of-eclipse aperture photocenter from MAST TESS-SPOC FITS files, and rescued the off-edge Sector 36 primary eclipse (`1.475 px` beyond active science edge `x = 4.5`) along border column `x = 4` using an assumed fixed background estimate (`181.7 e-/s/px`) across three reductions of two nested apertures. I jointly fit the 2019, 2021, and 2023 eclipses using exact 9-point Gauss-Legendre finite-exposure integration (`1800s / 600s / 200s`) with free Sector 36 dilution, evaluated post-detrending known-center synthetic template injection-recovery at strictly frozen out-of-window thresholds across all seven retrospective 2025-2026 windows, and integrated `200` three-body `DOP853` N-body draws (`|Delta E/E| <= 3.1e-9`) combining the `14x14` independent orbital covariance block with separately correlated `nss_masses` draws (`r = 0.857`, no mass-orbit cross-covariances).

## Results

1. **TESS-SPOC Centroid Audit & Passband Check:** Flux-weighted lost-light offsets relative to the out-of-eclipse aperture photocenter give `r = 0.321"` (`3-sigma < 0.34"`) for Sector 9 and `r = 0.836"` (`3-sigma < 1.85"` regression / `< 2.14"` mean-difference) for the `9.2 ppt` Sector 63 secondary. In the complete untruncated `2'` Gaia DR3 cone (`113` stars `G < 18.5`), zero stars lie within `15.24"`. Although the `53.66"` neighbor (`G = 14.89`, `BP - RP = 1.73`) contributes up to `8.07 ppt` in `G` and `11.38 ppt` in the redder `RP` passband before aperture losses, it lies `> 22x` outside the Sector 63 centroid radius. The measured centroid shifts strongly disfavor resolved field contaminants. Absolute localization and unresolved blend exclusion require registered difference-image PRF modeling.
2. **Exposure-Integrated Eclipse Evolution (`2019 -> 2021 -> 2023 -> 2025-2026`):** The exposure-integrated fit (`chi2 = 772.4` on `N = 860` pts; Sec 9 RMS `0.233 ppt`) yields conditional radii `R1 = 1.015`, `R2 = 0.779 Rsun`, `l21_TESS = 0.353`, and monotonic drift `|90 - i_in| = 0.052 deg` (`2019-03-17`, near-central `45.1%`, `T14 = 10.78 h`) -> `0.845 deg` (`2021-03-13`, `T14 = 8.88 h`, `f_dil,36 = 0.802`) -> `1.840 deg` (`2023-04-02`, secondary `9.2 ppt`, `T14 = 3.38 h`, while the `27%`-wider apastron primary is undetected at conditional `2.84 ppt`). Freezing `b36 = b9` with arbitrary free dilution fails by `Delta_chi2 = +1,491` (Sec 36 RMS `1.65 -> 4.13 ppt`); `b36 = 1.018-1.020 Rsun` is stable across three reductions of two nested apertures, and SPOC-only (`Sec 9 -> 63`) gives an identical descriptive slope (`+0.442 deg/yr`; independent smooth-quadrature fits reach `~0.456 deg/yr`). All seven retrospective 2025-2026 windows show nondetections at frozen out-of-window conditional sensitivities `0.40-5.90 ppt` (`S99 pri = 5.63/5.90 ppt`; stitched `Sec 110+111` covers `35/41` and `37/41` offsets across a `0.220 d` switch gap, leaving all-offset 95% sensitivity unachieved). Two excursions exceeding the frozen thresholds—`S99 sec` at `BTJD 4047.1357` (`0.725` vs `0.442 ppt`, window edge `0.76 d` after sector start) and `S110+111` at `BTJD 4370.8692` (`2.320` vs `1.422 ppt`, inside the switch-gap edge against a `-1.6 ppt` Sector 111 start ramp)—are non-eclipse baseline effects upon inspection.
3. **3-Body Dynamics & Sector 10 Timing Sensitivity:** Fixed-label 4-way SB2 RV tests favor the J2017.5 prograde configuration (`i_mut = 44.42 deg`, `L_in/L_out = 0.350`, finite-angular-momentum hierarchical regime) by `Delta_chi2 = +3,320` (`Delta_w_in`) and `+8,747` (`Delta_w_out`). Across `200` Gaia DR4 covariance draws sampled at the three TESS epochs, the median signed drift is `+0.445 deg/yr` while the median observable `d|90-i_in|/dt` is `-0.323 deg/yr` (`60/200` positive because Gaia `i_in(2017.5) = 87.72 +/- 1.17 deg`). Conditioning `i_in(2017.5) = 89.50 deg` (`+1.51 sigma`) gives `chi2 = 0.14` versus `0.43` for a simple linear drift (`Delta_chi2 = 0.29`), consistent with the expected precession and nutation without statistically resolving nutation. Conditioned Sector 10 (`2019-04-08`, gap `[1581.764, 1584.743]`, full concealment requires `t_mid >= 1581.929`) timing predictions span `0.723 d` across anchors: `1581.976` (`2023`-anchored, inside gap), `1581.551` (direct N-body), and `1581.253` (`2019`-primary-anchored, `+/- 0.52 d` `w_in` error), preventing a unique gap explanation or exclusion of the opposite geometry from Sector 10 alone.
4. **Candidate Wide Fourth Companion:** Direct Gaia DR4 verification of `5407740756303394560` at `58.286"` (`7,210 AU`) shows `d = 123.15 +/- 0.83 pc` (`Delta_plx_corr = +0.036 +/- 0.055 mas`, `+0.66 sigma`), `Delta_pm = 0.129 +/- 0.029 mas/yr` (`Delta_v_tan = 75.7 +/- 16.7 m/s` vs projected escape-speed upper bound `v_esc,proj = 772 m/s`), `G = 17.542`, `BP-RP = 3.070`, `M_G = +12.09` (candidate M4.5V-M5V, `~0.15 Msun`), `RUWE = 1.030`, and `0` broad-box matches among `2,357` local Gaia DR3 stars with complete astrometry. Radial velocity confirmation is needed to establish three-dimensional binding.

## Discussion

`TIC 134100174` provides a bright (`G = 9.685`, `123.7 pc`) testbed linking a directly measured Gaia DR4 3D triple orbit, rapid TESS eclipse-depth evolution and apparent cessation, and a candidate `7,210 AU` fourth star. Priority follow-up includes: (1) registered difference-image PRF modeling of the TESS pixel files to establish absolute localization and exclude unresolved blends; (2) unified photodynamical MCMC jointly fitting the `119` Gaia AL transits, `24` RVS epochs, and three TESS eclipses to tighten `w_in` below `1 deg`, resolve Sector 10 timing, and predict eclipse re-emergence; (3) 2-4 high-resolution southern optical spectra (`R >= 40,000`, e.g., CHIRON/FEROS/HARPS) across the `847 d` cycle; and (4) red spectroscopy of the candidate fourth star (`G = 17.54`, expected `RV ~ -8.3 km/s`) to test physical binding, plus archival southern survey checks for pre-2019 eclipse turn-on.
