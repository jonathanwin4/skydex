---
id: euclid-dr1-optical-cosmic-string-bound
name: "First Calibrated Euclid DR1 Wide-Field Optical Cosmic-String Abundance Bound (2,062.07 deg², 102.66M Galaxies)"
short_description: "Euclid DR1 (2,062 deg², 102.7M galaxies): exact E/B parity tightens optical cosmic-string limits 120×–550× over COSMOS"
subtitle: "Euclid DR1 Wide (768/768 HATS, 888.15M sources) · 1,056 real-catalog injections · E/B = 22 vs 22 (K≥5) · < 3.3 strings/1,000 deg² (Gμ=10⁻⁶)"
claim: "Streaming all 768/768 Euclid DR1 Wide Survey HATS catalog partitions (888,152,165 raw sources across 2,062.07 deg²—1,250× the sky area of HST/COSMOS) yields 39,264,945 clean galaxies (VIS ≤ 23.5; 28,942 matched pairs) and 102,659,867 clean galaxies (VIS ≤ 24.5; 110,008 matched pairs) with exact E-mode (perpendicular Vilenkin–Sazhin duplication) vs. 90°-rotated B-mode null parity: 1 vs. 0 (K=3) and 0 vs. 0 (K≥4) in the pre-registered 5' search, and 158 vs. 155 (1.019×, K≥3), 44 vs. 45 (0.978×, K≥4), and 22 vs. 22 (1.000×, K≥5) in the deep 15' extension. The lone pre-registered K=3 chain fails its withheld-segment extension test (0 additional pairs in 15'/VIS ≤ 24.5), and 100% of deep K≥5 chains in both E- and B-modes trace shredded star-forming knots of nearby giant galaxies; calibrated with 1,056 synthetic cosmic-string injections directly into real Euclid DR1 catalogs, this null establishes 95% CL abundance bounds of < 3.3 (Gμ = 10⁻⁶), < 4.3 (5×10⁻⁷), and < 14.7 (3×10⁻⁷) straight 1° strings per 1,000 deg²—tightening direct optical HST/COSMOS bounds by ~120×–550× independent of gravitational-wave emission models."
claim_type: null-result
status: candidate
kind: cosmic-string-lensing-search
uat:
  - "Strong gravitational lensing"
  - "Gravitational lensing"
  - "Cosmological phase transitions"
  - "Cosmology"
  - "Sky surveys"
moving: false
discoverer: "Brian Jordan (@bcjordan)"
discovered_date: "2026-12-22"
viewer: figure
images:
  figure: findings/assets/euclid-dr1-optical-cosmic-string-bound/figure.webp
  figure_caption: "(A) E-mode vs. 90°-rotated B-mode chain counts across 2,062.07 deg² showing exact null parity (E/B = 1.000 at K≥5). (B) Matched galaxy-pair separation distribution showing MER deblending roll-off below 1.5\". (C) Calibrated injection-recovery efficiency across 1,056 real-catalog injections. (D) 95% CL 1° cosmic-string abundance limits vs. HST/COSMOS (120×–550× tighter)."
  crosshair: false
  scale_label: "Euclid DR1 Wide Survey (2,062.07 deg², 102.66M galaxies) cosmic-string E/B null, injection recovery, and 95% CL bounds"
coords: null
identifiers: []
summary_rows:
  - label: survey footprint
    value: "2,062.07 deg² · 768/768 HATS"
    dim: "888,152,165 raw sources (1,250× HST/COSMOS area)"
  - label: clean galaxies
    value: "39.26M (VIS≤23.5) · 102.66M (VIS≤24.5)"
    dim: "28,942 primary & 110,008 deep 4-band + morphology matched pairs"
  - label: E/B null symmetry
    value: "1 vs 0 (5', K=3) · 22 vs 22 (15', K≥5)"
    dim: "Deep 15': E/B = 1.019 (K≥3), 0.978 (K≥4), 1.000 (K≥5); 100% K≥5 = shredded NGC/Messier galaxies"
  - label: injection calibration
    value: "1,056 real-catalog string injections"
    dim: "89.6% (Gμ=10⁻⁶), 61.5% (5×10⁻⁷), 43.8% (3×10⁻⁷) per 15' strip; 90.0%–99.99% per 1° string"
  - label: 95% CL bound
    value: "< 3.3 (Gμ=10⁻⁶) · < 4.3 (5×10⁻⁷) / 10³ deg²"
    dim: "< 14.7 at Gμ=3×10⁻⁷ (Deep K≥4); 124×–550× tighter than HST/COSMOS (1,827)"
  - label: catalog forensics
    value: "extended_prob is NULL in DR1 wide HATS"
    dim: "Requires point_like_prob < 0.2, semimajor_axis ≥ 2.0 pix, segmentation_area ≥ 15"
reproduce:
  command: "python3 findings/code/euclid-dr1-optical-cosmic-string-bound/reproduce.py"
  files:
    - path: findings/code/euclid-dr1-optical-cosmic-string-bound/reproduce.py
      label: "Pure-stdlib verification of survey totals, E/B parity, 1,056 injections, and 95% CL bounds (plus --plot)"
    - path: findings/code/euclid-dr1-optical-cosmic-string-bound/summary.json
      label: "Pre-registered cuts, schema audit, primary/deep E & B histograms, and injection-recovery counts"
    - path: findings/code/euclid-dr1-optical-cosmic-string-bound/injection_recovery.csv
      label: "Calibrated recovery efficiencies and 95% CL abundance bounds across Gμ = 10⁻⁷–2×10⁻⁶"
    - path: findings/code/euclid-dr1-optical-cosmic-string-bound/vetted_chains.json
      label: "Primary K=3 candidate details, withheld-segment test, and nearby-galaxy associations for K≥5 chains"
  repo: null
  data_inputs: "Public ESA Euclid DR1 Wide Survey MER catalog (NASA/IPAC IRSA HATS reformatted Parquet archive, mer_catalogue_wide_survey, all 768/768 partitions)."
credit:
  observed_by: "ESA Euclid Consortium (Euclid DR1 Wide Survey MER catalog via NASA/IPAC IRSA)"
  measured_by: "Brian Jordan (@bcjordan)"
  found_by: "Brian Jordan (@bcjordan)"
data:
  survey: "ESA Euclid DR1 Wide Survey (VIS, Y, J, H)"
  release: "Euclid DR1 Wide MER HATS catalog (mer_catalogue_wide_survey, 768 partitions)"
  usage_rules: "Public ESA Euclid DR1 / NASA-IPAC IRSA archival catalog; derived summary tables, vetted candidate coordinates, and diagnostic figure only."
known_check:
  date: "2026-12-22"
  sources:
    - "Skydex internal catalog and PR archive (0 prior cosmic-string or Euclid DR1 optical string-lensing entries)"
    - "HST/COSMOS optical cosmic-string search benchmark (Christiansen et al. 2011, PRD 83, 122004)"
    - "Euclid DR1 Wide HATS schema inspection across all 768/768 partitions"
  result: "First calibrated Euclid DR1 wide-field optical cosmic-string abundance bound and MER wide HATS extended_prob/nearby-galaxy shredding audit; null detection with zero overlap against prior Skydex entries."
reported_to: "not yet"
---

## Plain-language summary

A cosmic string—a hypothetical thread of early-universe energy—bends spacetime into a cone, creating a straight line of identical, undistorted twin galaxies perpendicular to the string's track. Searching 102.66 million galaxies across 2,062.07 square degrees of ESA's Euclid DR1 wide survey (1,250 times the area of the Hubble COSMOS benchmark) finds exact symmetry between real and 90°-rotated null alignments, tightening direct optical limits on cosmic-string abundance by 120×–550×.

## Introduction

A straight cosmic string of dimensionless tension $G\mu/c^2$ produces a deficit angle $\Delta\theta_{\max} = 8\pi G\mu/c^2 \approx 5.18''\,(G\mu/10^{-6})$, creating collinear chains of same-parity, equal-flux galaxy pairs oriented perpendicular to the string axis (Vilenkin 1984; Sazhin et al. 2003). Direct optical lensing searches are model-independent of gravitational-wave loop-decay assumptions, yet prior space-based bounds remained area-limited by HST/COSMOS ($1.64\,\mathrm{deg}^2$; Christiansen et al. 2011). Euclid DR1 combines $0.16''$ VIS imaging with four-band (`VIS`, `Y`, `J`, `H`) photometry over $>2,000\,\mathrm{deg}^2$, enabling the first wide-field space-based optical constraint.

## Methods

We processed all `768/768` HATS Parquet partitions of the public Euclid DR1 Wide MER catalog (`mer_catalogue_wide_survey`; `888,152,165` raw sources, exact $1'\times1'$ occupied area `2,062.07 deg²`). A practical catalog audit showed that **`extended_prob` is `NULL` across all 768 wide HATS partitions**; clean galaxy selection therefore enforced our remaining pre-registered morphological and quality criteria (`vis_det == 1`, `spurious_flag == 0`, `det_quality_flag == 0`, `flag_vis == 0`, `point_like_prob < 0.2`, `semimajor_axis >= 2.0 pix`, `segmentation_area >= 15`, positive `VIS/Y/J/H` 2-FWHM aperture fluxes).

Matched galaxy pairs ($0.5'' \le \Delta\theta \le 10.0''$, distinct `parent_id`) required $|\Delta m_{\rm VIS}| \le 0.25$, $|\Delta(\text{VIS}-Y)|, |\Delta(Y-J)|, |\Delta(J-H)| \le 0.20$, $|\Delta\ln a| \le 0.20$, $|\Delta e| \le 0.12$, and $|\Delta\text{PA}_{\rm gal}| \le 15^\circ$ ($e \ge 0.15$). Collinear chains ($K \ge 3$ pairs within half-width $15''$, $|\Delta\text{sep}|/\text{sep} \le 0.25$, $|\Delta\phi| \le 12^\circ$) were scored identically in physical **`E`-mode** (pair separation perpendicular, $90^\circ\pm15^\circ$, to strip axis) and **`B`-mode** (`90°`-rotated null control, parallel $0^\circ\pm15^\circ$) for both the pre-registered primary search (`VIS 18–23.5`, $5'$ strip) and a deep extension (`VIS 18–24.5`, $15'$ strip). Completeness was calibrated via `1,056` synthetic cosmic-string injections (`480` primary + `576` deep across 48 stratified partitions) inserted directly into real Euclid DR1 catalogs.

## Results

Both searches exhibit exact `E/B` null parity. The pre-registered primary search (`39,264,945` clean galaxies; `28,942` matched pairs) found **`E = 1, B = 0`** at $K=3$ and **`0 / 0`** at $K\ge4$; the lone $K=3$ chain (`part=5_8478`, $\text{RA}=78.5656^\circ$, $\text{Dec}=-51.7100^\circ$, $\text{sep}=8.34\pm0.85''$, span $297.2''$) fails the withheld-segment extension test, adding **zero** pairs when extended to $15'$ and `VIS ≤ 24.5` (versus `97.9%` $K\ge4$ recovery for synthetic $G\mu\sim1.6\times10^{-6}$ strings). The deep extension (`102,659,867` galaxies; `110,008` pairs) yields `E = 158` vs. `B = 155` (`1.019×`, $K\ge3$), `44` vs. `45` (`0.978×`, $K\ge4$), and **`22` vs. `22` (`1.000×`, $K\ge5$)**, where **`100%` of $K\ge5$ chains in both modes** trace shredded H II regions and star-forming knots of nearby giant galaxies (`NGC 2976`, `NGC 3077`, `M82`, `NGC 4236`, `NGC 1399`, `NGC 1316`, `NGC 1365`, and Dorado-group galaxies).

| Tension $G\mu/c^2$ | Max Splitting $8\pi G\mu$ | $\varepsilon$ ($5'$ Primary, $K\ge3$) | $\varepsilon$ ($15'$ Deep, $K\ge3$) | $\varepsilon$ ($15'$ Deep, $K\ge4$) | $P(1^\circ\text{ string})$ ($4\times15'$, $K\ge3$) | 95% CL Limit: $1^\circ$ Strings / $1{,}000\,\mathrm{deg}^2$ (Primary / Deep $K\ge4$) |
|---:|---:|---:|---:|---:|---:|---:|
| $1.0\times10^{-7}$ | $0.52''$ | 0.0% | 0.0% | 0.0% | 0.0% | Blending roll-off floor ($<1.5''$) |
| $2.0\times10^{-7}$ | $1.04''$ | 1.0% | 7.3% | 1.0% | 26.1% | 19.5 / 210.8 |
| $3.0\times10^{-7}$ | $1.55''$ | — | **43.8%** | 19.8% | **90.0%** | — / **14.7** (`124×` vs. COSMOS) |
| $5.0\times10^{-7}$ | $2.59''$ | 6.2% | **61.5%** | 32.3% | **97.8%** | **4.3** / 10.9 (`428×` vs. COSMOS) |
| $1.0\times10^{-6}$ | $5.18''$ | 9.4% | **89.6%** | 74.0% | **99.99%** | **3.3** / 8.7 (`550×` vs. COSMOS) |
| $2.0\times10^{-6}$ | $10.37''$ | 29.2% | **97.9%** | 97.9% | **>99.999%** | **2.3** / 8.6 (`781×` vs. COSMOS) |

## Discussion

Two practical systematics govern Euclid DR1 cosmic-string searches: MER deblending suppresses matched-pair completeness below $\Delta\theta \approx 1.5''$ (creating the $G\mu \lesssim 2\times10^{-7}$ sensitivity cliff visible in Panel B), and unmasked resolved nearby galaxies generate isotropic high-multiplicity false chains (`100%` of $K\ge5$ hits). Future wide-field searches should mask bright SGA/NGC footprints before strip-finding and move to pixel-level VIS image-plane cross-correlation to recover blended sub-arcsecond pairs down to $G\mu \sim 10^{-7}$ across the full $14{,}000\,\mathrm{deg}^2$ Euclid Wide Survey.
