---
id: gaia-dr4-eb-mass-ratio-calibration
name: "Gaia DR4 Eclipsing-Binary Photometric Mass Ratios: Morphology-Stratified Calibration Across 1.18M Solutions, 103k Unfitted Template Seeds, and Exploratory Deep-Contact Reliability"
short_description: "Calibrates 1.18M Gaia DR4 EB mass ratios vs 168 SB2s: 103k unfitted seeds, 39-44% detached failures, 0/18 deep contact"
claim: "Decomposing all 1,182,252 photometric EclipsingBinary solutions in ESA Gaia DR4 gaiadr4.nss_two_body_orbit by solver architecture and Roche morphology — and calibrating folded mass ratios q_fold = min(q, 1/q) against 100 matched Gaia DR4 EclipsingBinary x SB2 systems (EB100), 68 strictly disjoint proper-motion-propagated SB9 binaries (76 total), and 40 joint EclipsingSpectroSB2 x SB9 binaries — establishes three distinct empirical reliability regimes extending the official DR4 Data Model caveat ('well constrained for EclipsingSpectroSB2 solutions only'). First, 103,099 rows (8.72%: 102,588 detached, 507 semi-detached, 4 contact-like) with mass_ratio_error IS NULL (S1S2* subtypes) store unfitted global-optimizer synthetic light-curve template draws over q in [0.02001, 49.977] (only 43,084 unique values, repeating identically up to 394x at q = 0.045184 per DR4 Documentation Sections 11.7.4.1-11.7.4.2), failing >2x in 20/67 (29.9%) of EB100 and supplying 7/10 of the worst 9.3x-30.1x errors. Second, fitted detached Mass* solutions (mass_ratio_error IS NOT NULL; 286,034 detached rows, 24.2% of archive) still fail >2x in 12/27 (44.4%; all detached EB100: 32/94 = 34.0%) and 7/18 (38.9%, max 24.69x; all detached disjoint SB9: 8/24 = 33.3%), with severe undercoverage of internal Levenberg-Marquardt uncertainties (formal photometric-error multiples median 5.24x and range 1.62-76.07x across the 12 failing detached EB100 rows; all-morphology fitted failing median 14.63x, reaching 814x on semi-detached Gaia DR4 1852995989841683456 and 115,514x on contact-like 5267846696433877504; showcased by the compact 2+2 quadruple BG Ind / HIP 108478 / kappa1 Ind at q_phot = 0.04970 +/- 0.01361 vs Gaia SB2 0.8855 and SB9 Seq 3603 0.8941 from Bakis et al. 2010, a 17.82x ratio error and 61.4x formal photometric-error multiple). Third, using f1, f2 >= 0.99 as a morphological contact-like proxy across 689,041 archive rows (58.3%; 677,308 single-surface MassS[12]T where f_light > f_heavy is a 100.0% common-envelope tautology), an exploratory depth cut at >=0.35 mag separates 0/18 (0.0%, Wilson 95% upper bound 17.6%, max 1.69x) failures from 5/11 (45.5%, Fisher p = 0.0039) at <0.35 mag (single-surface MassS[12]T subset 24/29: 0/17 vs 3/7, p = 0.0173), consistent with expected Terrell & Wilson (2005) total-eclipse degeneracy breaking, while joint EclipsingSpectroSB2 achieves 0/40 (0.0%, max 1.65x; noting ESA Known Issues flagging 24 excluded and 104 component-swapped EclipsingSpectroSB2 rows). Nested out-of-sample logistic models trained on EB100 and tested on disjoint SB9 (N = 68) show log10(q_phot_fold) alone ranks well (ROC AUC = 0.809, average precision = 0.748; 0.831 on non-contact SB9) while overpredicting absolute failure probability (mean predicted 49.4% vs observed 23.5%; Brier 0.244 vs 0.193 constant-prevalence baseline), whereas fill-factor ordering f2 > f1 collapses out-of-sample (AUC = 0.476, Fisher p = 0.77)."
claim_type: archival audit
kind: catalog-calibration-audit
uat:
  - Eclipsing binary stars
  - Spectroscopic binary stars
  - Fundamental parameters of stars
  - Catalogs
moving: false
discoverer: "River Baig (@AlchemistChaos)"
discovered_date: "2026-12-22"
viewer: figure
images:
  cutout: null
  fov_arcsec: 60
  survey: auto
  figure: findings/assets/gaia-dr4-eb-mass-ratio-calibration/figure.webp
  figure_caption: "Morphology-stratified calibration of Gaia DR4 photometric eclipsing-binary mass ratios: (a) photometric vs. spectroscopic q_fold across all 100 EB100, 68 strictly disjoint SB9, and 40 joint EclipsingSpectroSB2 binaries, highlighting BG Ind (kappa1 Ind, 17.8x ratio error, 61.4x formal photometric-error multiple); (b) empirical >2x failure rates with Wilson 95% CIs across solver architectures and Roche morphologies; (c) out-of-sample ROC curves trained on EB100 and tested on disjoint SB9 showing log10(q_phot_fold) ranks well (AUC=0.81, AP=0.75) while fill-factor ordering f2 > f1 collapses (AUC=0.48); (d) primary eclipse depth vs. discrepancy showing the exploratory deep contact-like split (0/18 fail at >=0.35 mag, 95% CI upper bound 17.6%, p=0.0039) contrasted with persistent fitted detached Mass* failures."
coords: null
identifiers:
  - "ESA Gaia DR4 gaiadr4.nss_two_body_orbit (EclipsingBinary & EclipsingSpectroSB2)"
  - "BG Ind / HIP 108478 / kappa1 Ind / Gaia DR4 6410494364389396992"
summary_rows:
  - label: Unfitted S1S2* seeds
    value: "103,099 rows (8.72%: 102,588 det., 507 SD, 4 contact-like)"
    dim: "mass_ratio_error IS NULL; only 43,084 unique q in [0.020, 49.98], repeating up to 394x; 20/67 (29.9%) fail >2x in EB100 (7/10 worst 9x-30x errors)"
  - label: Fitted detached Mass*
    value: "44.4% EB100 (12/27) & 38.9% disjoint SB9 (7/18) fail >2x"
    dim: "All detached: 32/94 & 8/24; formal photometric-error multiples med 5.24x (1.62-76.07x det.; 14.63x all-morph; BG Ind 17.82x, 61.4x sigma_phot)"
  - label: Exploratory contact split
    value: "0/18 (0.0%, CI <=17.6%) at d >= 0.35 vs 5/11 (45.5%) < 0.35"
    dim: "Fisher p = 0.0039 on f1,f2 >= 0.99 SB9 proxy (single-surface ^MassS[12]T 24/29: 0/17 vs 3/7, p = 0.0173); consistent with Terrell & Wilson (2005)"
  - label: Joint EclipsingSpectroSB2
    value: "0/40 (0.0%) >2x failures vs SB9 (max discrepancy 1.65x)"
    dim: "Check ESA Dec 2 Known Issues (24 excluded & 104 component-swapped EclipsingSpectroSB2 rows)"
  - label: Out-of-sample ROC test
    value: "q-only ROC AUC = 0.809 (AP = 0.748) vs f2 > f1 AUC = 0.476"
    dim: "EB100 -> disjoint SB9 (N=68); ranks well but overpredicts probability (49.4% vs 23.5%, Brier 0.244 vs 0.193); q_phot_fold < 0.35 flags 46.4% vs 7.5% (p=3.2e-4)"
reproduce:
  command: "python3 wave9_eb_mass_ratio_reliability/step3_reworked_eb_calibration.py"
  files: []
  repo: "https://github.com/AlchemistChaos/gaia-dr4-dark-companions/tree/v1.4.0"
  data_inputs: "Public ESA Gaia DR4 (gaiadr4.nss_two_body_orbit, nss_multiple_orbits, gaia_source, vari_eclipsing_binary), SB9 Ninth Catalogue of Spectroscopic Binary Orbits (Pourbaix et al. 2004; BG Ind Seq 3603 from Bakis et al. 2010), and official ESA Gaia DR4 Documentation Sections 11.7.4, 11.7.7, and 11.8.4."
credit:
  observed_by: "ESA Gaia (DPAC); SB9 spectroscopic binary contributors"
  measured_by: "River Baig (with Google Antigravity)"
  found_by: "Archive-wide morphology decomposition, dual-benchmark SB2 calibration, and nested out-of-sample validation by River Baig."
data:
  survey: "Gaia DR4 + SB9"
  release: "Gaia DR4 (Dec 2026)"
  usage_rules: "Public ESA Gaia DR4 archive tables and VizieR SB9 catalog."
known_check:
  date: "2026-12-22"
  sources:
    - "ESA Gaia DR4 Data Model & Documentation (Sections 11.7.4, 11.7.7, 11.8.4)"
    - "ESA Gaia DR4 Known Issues page (cosmos.esa.int)"
    - "arXiv, Zenodo, Skydex"
  result: "ESA's Data Model qualitatively notes mass_ratio is well constrained only for EclipsingSpectroSB2, and Dec 2 Known Issues cover EclipsingSpectroSBx exclusions/swaps; no prior quantitative morphology-stratified calibration or out-of-sample reliability benchmark was found as of 2026-12-22."
reported_to: "Prepared for AAS Research Notes (RNAAS) & Zenodo Zenodo v1.4.0 doi:10.5281/zenodo.25517120 (Concept DOI 10.5281/zenodo.25403307; 2026-12-22)"
---

## Plain-language summary
Gaia DR4 publishes photometric mass ratios for 1.18 million eclipsing binaries, and ESA's documentation cautions that only the 429 combined spectroscopic-eclipsing (`EclipsingSpectroSB2`) solutions are well constrained. By benchmarking the photometric catalog against 168 independent double-lined spectroscopic binaries (100 Gaia SB2s and 68 strictly disjoint SB9 binaries), we quantify exactly where photometric mass ratios break down and where they show promise. Roughly 103,099 rows (`mass_ratio_error IS NULL`: 102,588 detached, 507 semi-detached, 4 contact-like) were never fitted at all and retain random synthetic template values repeating up to 394 times; fitted detached `Mass*` solutions still miss the true mass ratio by more than a factor of 2 in 39%--44% of cases while severely understating internal photometric uncertainties; and an exploratory deep-eclipse cut ($\ge 0.35\,$mag) on SB9 contact-like binaries yields 0/18 failures (95% upper bound 17.6%), consistent with classic total-eclipse physics.

## Introduction
In `gaiadr4.nss_two_body_orbit`, every one of the 1,182,252 light-curve-only `EclipsingBinary` entries populates `mass_ratio` ($q = M_2/M_1$). While the official Gaia DR4 Data Model warns that `mass_ratio` is well constrained only for `EclipsingSpectroSB2`, users constructing binary mass-ratio distributions or selecting extreme-$q$ compact-object candidates need quantitative, morphology-aware failure rates and out-of-sample reliability tests.

## Methods
We decompose all 1,182,252 DR4 `EclipsingBinary` rows by solver `subtype` and Roche fill factors (morphological proxy `contact-like`: both $f \ge 0.99$; `semi-detached`: one $f \ge 0.99$; `detached`: both $f < 0.99$; unfitted `S1S2*`: `mass_ratio_error IS NULL`). We construct two strictly non-overlapping SB2 ground-truth benchmarks using folded mass ratios $q_{\rm fold} = \min(q, 1/q)$ and symmetric discrepancy $D = \max(q_{\rm phot,fold}/q_{\rm RV,fold},\,q_{\rm RV,fold}/q_{\rm phot,fold})$: (1) `EB100` ($N=100$ Gaia `EclipsingBinary` matched by `source_id` to separate Gaia DR4 `SB2` solutions in `nss_two_body_orbit` and `nss_multiple_orbits` with $|\Delta P/P|<0.1\%$, $N_{\rm RV,2}\ge15$, and $<5\%$ $K_1/K_2$ uncertainty), and (2) strictly disjoint `SB9` ($N=68$ of $76$ proper-motion-propagated J2017.5-to-J2000 matches within $5''$ and $|\Delta P/P|<0.5\%$, joined to `vari_eclipsing_binary` primary eclipse depths), plus $N=40$ joint `EclipsingSpectroSB2` matches to SB9. We evaluate three nested logistic classifiers trained strictly on `EB100` and tested out-of-sample on disjoint `SB9`, plus 5-fold stratified cross-validation within disjoint `SB9`.

## Results
| Benchmark / Stratum | Archive Count (Share) | $N$ | Fail $>2\times$ | Rate (95% CI) | Fail $>10\times$ | Max $D$ |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: |
| Joint `EclipsingSpectroSB2` (vs SB9) | 429 rows | 40 | 0 | 0.0% [0.0, 8.8] | 0 | 1.65× |
| Contact-like, deep eclipse ($\ge 0.35\,$mag; SB9, exploratory) | 689,041 (58.3%, all CL) | 18 | 0 | 0.0% [0.0, 17.6] | 0 | 1.69× |
| Contact-like, shallow eclipse ($< 0.35\,$mag; SB9) | 689,041 (58.3%, all CL) | 11 | 5 | 45.5% [21.3, 72.0] | 1 | 13.56× |
| Unfitted `S1S2*` random seeds (`EB100`) | 103,099 (8.7%) | 67 | 20 | 29.9% [20.2, 41.7] | 5 | 30.06× |
| Unfitted `S1S2*` random seeds (Disjoint SB9) | 103,099 (8.7%) | 6 | 1 | 16.7% [3.0, 56.4] | 0 | 3.01× |
| Fitted detached `Mass*` (`EB100`; all det.: 32/94) | 286,034 (24.2%) | 27 | 12 | 44.4% [27.6, 62.7] | 2 | 19.58× |
| Fitted detached `Mass*` (Disjoint SB9; all det.: 8/24) | 286,034 (24.2%) | 18 | 7 | 38.9% [20.3, 61.4] | 3 | 24.69× |
| Fitted semi-detached `Mass*` (Disjoint SB9) | 104,082 (8.8%) | 15 | 3 | 20.0% [7.0, 45.2] | 1 | 29.48× |

- **Unfitted template pile-up (`S1S2*`):** Across all 103,099 `mass_ratio_error IS NULL` rows (102,588 detached, 507 semi-detached, 4 contact-like), only 43,084 unique `mass_ratio` values occur (`[0.02001, 49.977]`), with `q = 0.045184` repeating 394 times—directly confirming DR4 Documentation Sections 11.7.4.1--11.7.4.2.
- **Internal formal-error undercoverage & BG Ind showcase:** Measuring discrepancies in multiples of internal photometric formal uncertainty $|q_{\rm RV,fold}-q_{\rm phot,fold}|/\sigma_{q,{\rm phot}}$ (which omits spectroscopic uncertainty and treats non-Gaussian misspecification only as a scale benchmark), the 12 failing fitted detached `Mass*` systems in `EB100` show a median multiple of $5.24\times$ (range $1.62\text{--}76.07\times$, reaching $76.1\times$ on `2152084760564885376` at $1.79\,$mag depth). Across all 15 failing fitted `EB100` rows, the median multiple is $14.63\times$, reaching $814\times$ on semi-detached `1852995989841683456` ($25.7\times$ ratio error) and $115{,}514\times$ on contact-like `5267846696433877504`. In the compact $2+2$ doubly eclipsing quadruple BG Ind (`HIP 108478` / $\kappa^1$ Ind, Gaia DR4 `6410494364389396992`; Borkovits et al. 2021), `MassS1S2T1` reports $q_{\rm phot} = 0.04970 \pm 0.01361$ versus Gaia SB2 $0.8855$ ($17.82\times$ ratio error, $61.4\times\sigma_{q,{\rm phot}}$) and SB9 Seq 3603 $0.8941$ (Bakis et al. 2010, `2010NewA...15....1B`), accompanied by $\mathrm{GOF}=9.73$, $0.250\,$mag eclipse depth, and single-band $G$-only temperature handling where `MassS1S2T1` fits $T_1 = 21{,}634\,$K while holding $T_2 = 19{,}498\,$K fixed (Section 11.7.4.2).
- **Out-of-sample ranking vs. probability calibration (`EB100` $\rightarrow$ Disjoint `SB9`, $N=68$):** $\log_{10} q_{\rm phot,fold}$ alone ranks failures well ($\mathrm{ROC\ AUC}=0.809$ `[0.631, 0.959]`, average precision $0.748$; $0.831$ on non-contact SB9) but overpredicts absolute failure probability (mean predicted $49.4\%$ vs. observed $23.5\%$; Brier score $0.244$ vs. $0.193$ for a constant EB100-prevalence baseline). Adding architecture, inclination, and GOF yields $\mathrm{AUC}=0.809$; adding eclipse depth and $f_{\rm light}>f_{\rm heavy}$ yields $0.825$ (tiny external difference compatible with zero in paired resampling). Raw fill-factor ordering $f_2>f_1$ collapses out-of-sample from training $\mathrm{AUC}=0.805$ to test $\mathrm{AUC}=0.476$ (Fisher $p=0.77$; in-sample training LRT $p=0.21$ beyond $\log_{10} q_{\rm phot,fold}$).

## Discussion
Photometric mass-ratio reliability in Gaia DR4 depends fundamentally on Roche morphology and solver architecture. Single-surface overcontact models (`^MassS[12]T`, 677,308 rows = 57.3% of the catalog) satisfy $f_{\rm light} > f_{\rm heavy}$ by common-envelope geometry (100.0%). In our disjoint SB9 contact-like proxy (`f1, f2 >= 0.99`, $N=29$, of which 24/29 are single-surface `^MassS[12]T`), an exploratory depth split at $0.35\,$mag gives $0/18$ failures at $\ge 0.35\,$mag (95% upper bound $17.6\%$) vs. $5/11$ shallow ($p=0.0039$; single-surface subset $0/17$ vs. $3/7$, $p=0.0173$), consistent with expected total-eclipse degeneracy breaking (Terrell & Wilson 2005) while awaiting larger spectroscopic calibration before establishing a universal safe threshold. Conversely, detached photometric solutions should never be used for individual mass-ratio inference—neither unfitted `S1S2*` template seeds nor fitted `Mass*` rows with severely understated formal uncertainties—and users should adopt `EclipsingSpectroSB2` (checking ESA's 24 excluded and 104 component-swapped Known Issues rows) or spectroscopic follow-up.
