---
id: mpc-w84-chime-cat2-des-dovekie-forensic-audit
name: "MPC W84 +12h RA Offset, CHIME/FRB Cat 2 sin 60° Declination Shift, and DES-Dovekie 6-Pipeline Likelihood Audit"
short_description: "418 DECam W84 ITF lines off by +12 h, 6 CHIME Cat 2 bursts scaled by sin 60°, and DES-Dovekie 6-pipeline audit"
subtitle: "8.93M-line MPC ITF · 5,045-row CHIME/FRB Cat 2 · 6 DES-Dovekie likelihoods (1,820 SNe Ia) · GWOSC, Euclid DR1 & Gaia DR4 nulls"
claim: "A byte-level forensic audit of major public astronomical archives and dark-energy supernova likelihood codes identifies two catalog coordinate errors passing four proof gates (one with an explicit caveat) and confirms that no tested public DES-Dovekie pipeline biases dark-energy parameters by >= 0.3σ. (1) In the 8.93M-line MPC Isolated Tracklet File (ITF), 418 DECam (station W84) lines across 35 des### tracklets have right ascension off by exactly -12 h: 0/418 match logged NOIRLab DECam exposures as printed, whereas 418/418 match within 1.05° and 60 s with 418/418 filter agreement after RA + 12 h; all 35 tracklets are already-known trans-Neptunian objects (411/418 lines match published MPC W84 records to median 0.043\", max 0.237\"). (2) In CHIME/FRB Catalog 2 (5,045 rows), six July-August 2018 bursts have declinations shifted by 0.9°-5.2° via a single zenith-angle scaling factor of sin 60° = 0.866 (fitted 0.8652, χ² = 1.15 / 5 dof vs 2,328 unchanged), collapsing repeating burst FRB20180814A from 3.37° off its published baseband declination to 0.06° off; caveats apply because the other five bursts lack external truth beyond Catalog 1, the beam-setting origin is inferred, and a separate 48° repeater-label outlier (FRB20200814G) remains exploratory and unclaimed. (3) Across six executed DES-Dovekie (DES-SN5YR, 1,820 SNe Ia) pipelines, CosmoSIS, Cobaya, ECLAIR, MontePython, and cosmic-distance-duality are all clean (max |ΔQ| <= 2.0e-6), whereas cosmologix omits heliocentric redshift zHEL (max |ΔQ| = 4.29), shifting w0 by at most -0.13σ and best-fit Δχ² by <= 0.84 (below the 0.3σ / Δχ² >= 1 materiality threshold); the official DES release script fails with KeyError('zHD') on the released SNANA table."
claim_type: audit
kind: catalog-and-likelihood-forensic-audit
uat:
  - "Catalogs"
  - "Astrometry"
  - "Radio transient sources"
  - "Dark energy"
moving: false
discoverer: "Brian Jordan (@bcjordan)"
discovered_date: "2026-12-22"
viewer: figure
images:
  figure: findings/assets/mpc-w84-chime-cat2-des-dovekie-forensic-audit/fig1_w84_ra12h_decam_residual.webp
  figure_caption: "418 MPC ITF station W84 lines vs DECam exposure log (+12 h collapses 0->418/418) and 411 MPC published matches (max 0.237\")."
  crosshair: false
  scale_label: "MPC ITF W84 (418 lines) · CHIME/FRB Cat 2 (5,045 rows) · DES-Dovekie (1,820 SNe Ia)"
  cutout_label: "W84 +12 h DECam residual collapse, CHIME sin 60° declination inversion, and DES-Dovekie 6-pipeline scorecard"
  cutouts:
    - src: findings/assets/mpc-w84-chime-cat2-des-dovekie-forensic-audit/fig1_w84_ra12h_decam_residual.webp
      label: "MPC ITF station W84: 418 des### lines off by -12 h (418/418 DECam match after +12 h; 411 MPC published matches <= 0.237\")"
    - src: findings/assets/mpc-w84-chime-cat2-des-dovekie-forensic-audit/fig2_chime_sin60_dec_inversion.webp
      label: "CHIME/FRB Catalog 2: 6 Jul-Aug 2018 bursts scaled by sin 60° = 0.866; FRB20180814A snaps from 3.37° to 0.06° off baseband truth"
    - src: findings/assets/mpc-w84-chime-cat2-des-dovekie-forensic-audit/fig3_des_dovekie_pipeline_scorecard.webp
      label: "DES-Dovekie 6-pipeline |ΔQ| audit scorecard (5 clean <= 2e-6) and cosmologix zHEL omission shifts (|Δθ| <= 0.13σ, Δχ² <= 0.84)"
coords: null
identifiers:
  - "MPC ITF Station W84 (418 des### lines, 35 known TNOs)"
  - "CHIME/FRB Catalog 2 (6 Jul-Aug 2018 bursts)"
  - "DES-Dovekie (DES-SN5YR, 1,820 SNe Ia)"
  - "cosmologix Dovekie likelihood"
summary_rows:
  - label: MPC ITF W84 (+12 h RA)
    value: "418 / 418 lines (35 known TNOs)"
    dim: "0/418 raw -> 418/418 DECam exposure + filter matches; 411/418 published MPC rows <= 0.237\" (median 0.043\")"
  - label: CHIME/FRB Cat 2 (sin 60°)
    value: "6 bursts (0.9°-5.2° Dec shift)"
    dim: "sin(zenith) scale k = 0.8652 (χ² = 1.15/5 dof); FRB20180814A 3.37° -> 0.06° off baseband truth (1/6 external truth)"
  - label: DES-Dovekie 5 Clean Loaders
    value: "max |ΔQ| <= 2.0e-6 (CLEAN)"
    dim: "MontePython 3.2e-12, Cobaya 2.3e-9, ECLAIR 2.3e-9, CosmoSIS 3.0e-8, cosmic-distance-duality 2.0e-6"
  - label: cosmologix zHEL Bug
    value: "max |ΔQ| = 4.29 (sub-threshold)"
    dim: "Omits zHEL: max shift w0 = -0.13σ (SN+BAO+CMB), max Δχ² = 0.84 (SN), below 0.3σ / Δχ² >= 1 materiality gate"
  - label: Auxiliary Catalog Audits
    value: "GWOSC · Euclid DR1 · Gaia DR4"
    dim: "492/772 GWOSC, 26,662/15,072 Euclid ECLIPSE (75 r_E bound anomalies), 33,680 Gaia DR4 orbits; benchmark v2 83.8% (2.3% FP)"
reproduce:
  command: "python3 findings/code/mpc-w84-chime-cat2-des-dovekie-forensic-audit/reproduce.py"
  data_inputs:
    - "Minor Planet Center Isolated Tracklet File (snapshot 2026-12-19, 8,932,813 lines) and NOIRLab Astro Data Archive DECam exposure logs"
    - "CHIME/FRB Catalog 1 and Catalog 2 public CSV releases (5,045 rows, 4,539 bursts) and published FRB20180814A baseband astrometry (arXiv:2212.11941)"
    - "DES-Dovekie (DES-SN5YR, 1,820 SNe Ia) public Hubble diagram, inverse covariance matrix, and six public cosmological likelihood repositories"
    - "GWOSC event tables (GWTC, allevents), Euclid DR1 ECLIPSE lens catalogs, and Gaia DR4 nss_two_body_orbit slices"
  files:
    - path: findings/code/mpc-w84-chime-cat2-des-dovekie-forensic-audit/reproduce.py
      label: Self-contained verification script checking all W84, CHIME, DES-Dovekie, and auxiliary null/benchmark assertions
    - path: findings/code/mpc-w84-chime-cat2-des-dovekie-forensic-audit/w84_des_12h_verification.csv
      label: All 418 MPC ITF station W84 des### lines with DECam exposure matches, filter agreement, angular separations, and time residuals
    - path: findings/code/mpc-w84-chime-cat2-des-dovekie-forensic-audit/w84_published_match.csv
      label: Line-by-line match of all 418 W84 lines against published MPC observations (411 matched to <= 0.237 arcsec)
    - path: findings/code/mpc-w84-chime-cat2-des-dovekie-forensic-audit/chime_beam_scale.csv
      label: Six affected July-August 2018 CHIME/FRB Catalog 2 bursts with Catalog 1 vs Catalog 2 coordinates and sin(zenith) ratios
    - path: findings/code/mpc-w84-chime-cat2-des-dovekie-forensic-audit/audit_summary.json
      label: Unified structured evidence JSON covering W84 frozen test, CHIME scale fit, DES-Dovekie 6-pipeline scorecard, cosmologix shifts, auxiliary nulls, and benchmarks
credit:
  observed_by: "DECam / NOIRLab, Minor Planet Center, CHIME/FRB Collaboration, Dark Energy Survey (DES-SN5YR), GWOSC, ESA Euclid, ESA Gaia"
  measured_by: "Brian Jordan (@bcjordan)"
  found_by: "Brian Jordan (@bcjordan)"
data:
  survey: "MPC ITF (W84 / DECam), CHIME/FRB Catalog 1 & 2, DES-Dovekie (DES-SN5YR), GWOSC, Euclid DR1 ECLIPSE, Gaia DR4"
  release: "Public archival catalogs and open-source cosmological likelihood repositories (audited December 2026)"
  usage_rules: "All inputs are public astronomical catalogs and open-source codebases; only compact derived tables, diagnostic figures, and verification code are redistributed here."
known_check:
  date: "2026-12-22"
  sources:
    - "Minor Planet Center WAMO live status API, published MPC observation records, and IMCCE SkyBoT (35/35 W84 des### tracklets matched to known TNOs)"
    - "NOIRLab Astro Data Archive DECam exposure logs (418/418 matched after RA + 12 h)"
    - "CHIME/FRB Catalog 1 & 2 release notes, ra_dec_notes/exp_notes columns, arXiv:2212.11941 (baseband truth), and arXiv:2606.07087 (daily gain audit)"
    - "Prior MPC ITF geometry audits: station 705 reflection (David Jiménez Alba), stations T08/G96 and station-wide geometry checks (Karan Singh), and station 309 RA overflow"
  result: "All 35 W84 tracklets are redundant shifted copies of already-published known TNOs (zero new objects), still present in live ITF submission 2020-02-03T04:49:18.001_0000DQUF. Neither the W84 +12 h offset nor the CHIME/FRB Catalog 2 sin 60° declination shift appears in checked release notes or literature (MPC Explorer known-issues page could not be fetched). Five of six DES-Dovekie likelihood pipelines agree with the independent reference to <= 2.0e-6; cosmologix omits zHEL with sub-threshold cosmological impact."
reported_to: "not yet"
---

## Plain-language summary
We ran a byte-level forensic audit of major public astronomical archives and six open-source dark-energy supernova likelihood pipelines. We uncovered 418 DECam tracklet lines in the Minor Planet Center's Isolated Tracklet File off by exactly 12 hours in right ascension, six early CHIME/FRB Catalog 2 bursts whose declinations are compressed by a factor of `sin 60°`, and a real but sub-threshold heliocentric-redshift omission in `cosmologix`, while confirming five mainstream DES-Dovekie pipelines are clean to `<= 2e-6`.

## Introduction
Silent catalog ingestion bugs and likelihood-loader mismatches can generate false small-body linkages, mislocalize transients, or skew cosmological inference without raising errors. Building on prior MPC Isolated Tracklet File (ITF) geometry audits (station 309 RA overflow, station 705 reflection by David Jiménez Alba, and stations T08/G96 by Karan Singh), we audited the MPC ITF, CHIME/FRB Catalog 2, GWOSC, Euclid DR1 ECLIPSE, Gaia DR4 orbits, and six public DES-Dovekie (`1,820` SNe Ia) likelihood codes.

## Methods
Archive claims required four proof gates: raw-byte provenance, one quantitative mechanism, negative controls, and independent truth. For station `W84`, the `RA + 12 h` rule (`<= 1.15°`, `<= 60 s` DECam exposure match) and six negative controls (`raw`, `+6/11/13 h`, reflection, `reflect + 12 h`) were frozen before querying NOIRLab logs. For DES-Dovekie, an independent reference likelihood validated to `1.8e-9` (`Ωm = 0.3303 ± 0.0153`, `5/5` planted bugs caught, `0/7` FP) tested public pipelines against a `|ΔQ| = 10^-5` gate and a `0.3σ / Δχ² >= 1` materiality threshold; catalog detectors were calibrated on a `396`-case planted-error benchmark (`v1`: `72.7%` at `0/260` FP; `v2`: `83.8%` at `6/260 = 2.3%` FP).

## Results
Two archive coordinate bugs passed all four gates (one with a caveat), five of six DES-Dovekie pipelines passed clean, and auxiliary GWOSC (`492`/`772` rows), Euclid DR1 ECLIPSE (`26,662`/`15,072` rows; `75` `eclipse_einstein_radius` values outside `1σ` bounds), and Gaia DR4 (`33,680` orbits) audits returned clean nulls.

| Dataset / Pipeline | Scope | Key Measurement | Gate Verdict |
|---|---|---|---|
| **MPC ITF (`W84`)** | `8.93M` lines (`418` `des###`, `35` TNOs) | `0/418` raw -> `418/418` DECam + filter matches after `RA + 12 h` (`<= 1.05°`); `411/418` published MPC matches `<= 0.237"` (med `0.043"`) | **4/4** (all 35 known TNOs) |
| **CHIME/FRB Cat 2** | `5,045` rows (`6` Jul–Aug 2018 bursts) | Dec off `0.9°–5.2°`; `sin(zenith)` scale `0.8652` (`χ² = 1.15/5`, `sin 60°` = `1.28` vs `2,328`); `FRB20180814A` `3.37° -> 0.06°` off baseband truth | **4/4 w/ caveat** (`1/6` external truth) |
| **CHIME Repeater** | `FRB20200814G` (`FRB20190609C`) | `48°` great-circle (`+5.5 pc cm⁻³` DM) from sibling bursts; transit matches own position to `0.01°` | **2/4 exploratory** (unclaimed) |
| **DES-Dovekie (5)** | `CosmoSIS`, `Cobaya`, `ECLAIR`, `MontePython`, `cddr` | `max |ΔQ|` = `3.0e-8`, `2.3e-9`, `2.3e-9`, `3.2e-12`, `2.0e-6` (`10^-5` gate) | **Clean** (all 5 pass) |
| **`cosmologix`** | `1,820` SNe Ia (`Dovekie()`) | Omits `zHEL` (`max |ΔQ| = 4.29`); shifts `w0` by `-0.13σ` (`SN+BAO+CMB`), `Δχ² <= 0.84` (`SN`), `Δχ²(ΛCDM-w0wa): 9.86 -> 10.66` | **Real bug, `< 0.3σ`** |
| **DES release script** | `1,820` SNe Ia | Missing default filenames; raises `KeyError('zHD')` on released SNANA file (`3.0e-8` on plain CSV) | **Loud crash** (no silent bias) |

All `418` `W84` lines have printed RA in `8–12 h` (true `20–24 h`), originate from one 2020-02-03 submission still live in the ITF, and give `0/418` (`+6/11/13 h`, reflection) and `1/418` (`reflect + 12 h`) on negative controls. All six shifted CHIME bursts lie in the 25 July–27 August 2018 early beam-configuration window (`0/455` later shared bursts affected).

## Discussion
First, only `FRB20180814A` among the six CHIME bursts has external baseband truth (`73.664° ± 20"`, arXiv:2212.11941), so the other five rest on Catalog 1 and `previous_name`; this CHIME check was exploratory, the beam-range cause is inferred, RA shifts are unmodeled, and `FRB20200814G` remains unclaimed. Second, the `v2` benchmark reused tuned error families (`67.7%` ITF and `68.3%` Gaia recovery; blind to `1 h` ITF shifts and single-catalog CHIME scaling), and the MPC Explorer known-issues list could not be fetched. Third, all 35 `W84` tracklets are redundant corrupted copies of published TNOs (zero new objects), pointing to three concrete fixes: purging the 418 `W84` ITF lines, verifying CHIME's early-2018 beam grid, and propagating `zHEL` in `cosmologix`.
