---
id: erosita-dr1-tess-xrb-cv-periodic-survey
name: "eROSITA eRASS1 x TESS 200-s FFI Periodic Compact-Binary Survey: 14 Clean Unpublished Candidates and 4 New Periods"
short_description: "427k eRASS1 x TESS 200-s FFI survey: 20/22 controls, 14 clean unpublished accretors, 4 new periods on known binaries"
subtitle: "427,241 eRASS1 sources · 1,737 TESS 200-s FFIs · 20/22 controls · 34 audited · 14 unpublished clean · 4 new periods"
claim: "A systematic eROSITA eRASS1 DR1 x NASA TESS 200-second full-frame-image periodic search across 427,241 X-ray point sources (1,800 Gaia DR3 compact-locus targets, 1,737 searched with TESS 200-s FFIs) blindly recovers 20/22 testable compact-binary controls (90.9% recovery, 20/20 surviving pixel vetting) and yields 315 pixel-vetted T2 periodic survivors (50 pixel-clean multi-sector uncataloged). Adversarial auditing of 34 priority targets across 37 VizieR catalogs and 47 eROSITA/compact-binary arXiv LaTeX sources (2024-2026) removes 14/25 false novelties in the top-25 subset (including 7 hot-subdwarf/low-FX contaminants and 3 W UMa suspects), isolating 14 pixel-clean zero-hit unpublished compact-binary candidates (plus 1 blended white dwarf and 1 ATLAS-confirmed unclassified 61.66-min X-ray variable) and 4 newly measured TESS periodicities in already-known compact binaries, led by a coherent 7.51-min (450.6 s) pulsation in INTEGRAL/Swift-BAT LMXB IGR J14298-6715 and a 41.69-min orbital period for SDSS-V AM CVn Gaia DR3 5044321750645546112."
claim_type: archival survey
status: candidate
kind: compact-object-survey
uat:
  - "X-ray binary stars"
  - "Cataclysmic variable stars"
  - "AM Canum Venaticorum stars"
  - "Compact binary stars"
moving: false
discoverer: "Brian Jordan (@bcjordan)"
discovered_date: "2026-12-22"
viewer: figure
images:
  figure: findings/assets/erosita-dr1-tess-xrb-cv-periodic-survey/figure.webp
  figure_caption: "(a) Blind TESS 200-s recovery of 20/22 testable benchmark controls. (b) Selection and forensic vetting funnel from 427,241 eRASS1 sources to 14 clean unpublished candidates. (c) Period vs. log10(F_X/F_opt) highlighting IGR J14298-6715, Gaia DR3 5044321750645546112, J0831-2203, and the 14 zero-hit accretors. (d) 34-target audit breakdown."
  crosshair: false
  scale_label: "eROSITA eRASS1 x TESS 200-s FFI compact-binary survey summary"
  cutout_label: "Control recovery, vetting funnel, P vs. F_X/F_opt plane, and 34-target novelty audit"
  cutouts:
    - src: findings/assets/erosita-dr1-tess-xrb-cv-periodic-survey/figure.webp
      label: "Control recovery, funnel, P vs. log10(F_X/F_opt), and 34-target audit"
coords: null
identifiers:
  - "1eRASS J165204.4-600002"
  - "Gaia DR3 5914754842375062400"
  - "1eRASS J134416.1-752945"
  - "1eRASS J094700.8-730214"
  - "1eRASS J072410.4-281008"
  - "1eRASS J061955.0-423613"
  - "1eRASS J083152.4-220309"
  - "IGR J14298-6715"
  - "Gaia DR3 5044321750645546112"
summary_rows:
  - label: survey scope
    value: "427,241 eRASS1 -> 1,737 TESS 200-s FFI targets"
    dim: "1,800 Gaia DR3 compact-locus matches (1,454 Tier A, 346 Tier B); 988 periodic triggers; 315 T2 pixel-vetted"
  - label: controls & recall
    value: "20/22 controls (90.9%) · 20/20 vetted (100%)"
    dim: "Held-out CV recall: 81.9% Schwope+24 (271/331), 94.0% Schwope+26 (140/149); blind recovery of PSR J1306-40"
  - label: unpublished yield
    value: "14 clean zero-hit accretors + 1 ATLAS unclassified"
    dim: "Plus 1 blended hot WD; led by 1eRASS J165204.4-600002 (79.22 m, log F_X/F_opt = -0.15) and J134416.1-752945 (59.89 m)"
  - label: new periods (known)
    value: "4 known compact binaries with unlisted TESS periods"
    dim: "IGR J14298-6715 (7.51 m / 450.6 s), SDSS-V AM CVn Gaia DR3 5044321750645546112 (41.69 m), Gaia22aia, SSS 120514"
  - label: audit & caveats
    value: "56% top-25 false novelty removed; SIMBAD/DR4 outage"
    dim: "37 VizieR catalogs + 47 arXiv LaTeX papers checked; live SIMBAD/Gaia DR4 TAP & Fang+26 MRT (4 Dec>-30 deg) pending"
reproduce:
  command: "python3 findings/code/erosita-dr1-tess-xrb-cv-periodic-survey/reproduce.py"
  files:
    - path: findings/code/erosita-dr1-tess-xrb-cv-periodic-survey/reproduce.py
      label: "Pure-stdlib verification of survey funnel, control recovery, 34-target audit, and caveats"
    - path: findings/code/erosita-dr1-tess-xrb-cv-periodic-survey/summary.json
      label: "Complete funnel counts, control gate, held-out recall, and forensic audit summary"
    - path: findings/code/erosita-dr1-tess-xrb-cv-periodic-survey/controls_recovery.csv
      label: "All 28 benchmark compact-binary controls (22 testable, 20 recovered and vetted)"
    - path: findings/code/erosita-dr1-tess-xrb-cv-periodic-survey/audited_34_candidates.csv
      label: "All 34 adversarially audited candidates with coordinates, Gaia IDs, periods, F_X/F_opt, and forensic buckets"
  repo: null
  data_inputs: "SRG/eROSITA eRASS1 DR1 main catalog (VizieR J/A+A/682/A34/erass1-m), ESA Gaia DR3, NASA TESS 200-second full-frame image cutouts, 37 VizieR catalogs (VSX, Ritter & Kolb, Canbay+23, Inight+23, Culpan+22, GF21, ASAS-SN, ATLAS, OGLE, 4XMM, 2SXPS, CSC2, 2RXS, Swift-BAT, INTEGRAL, Fermi 4FGL, Avakyan+23), and 47 eROSITA/compact-binary arXiv LaTeX sources (2024-2026)."
credit:
  observed_by: "SRG/eROSITA Consortium (eRASS1 DR1); NASA TESS; ESA Gaia (DR3); ATLAS; ROSAT; Swift; INTEGRAL; Chandra"
  measured_by: "Brian Jordan (@bcjordan), with automated TESS periodogram, pixel-centroid, and literature-vetting pipelines"
  found_by: "Brian Jordan (@bcjordan)"
data:
  survey: "SRG/eROSITA eRASS1 DR1; NASA TESS 200-s FFIs; ESA Gaia DR3"
  release: "eRASS1 DR1 (Merloni et al. 2024); TESS 200-s FFIs; Gaia DR3"
  usage_rules: "Public archival data only; derived summary tables and figures."
known_check:
  date: "2026-12-22"
  sources:
    - "37 VizieR CfA catalogs (B/vsx/vsx v2026-10-18, Ritter & Kolb CV/LMXB, Canbay+23, Inight+23, Downes, Schwope+24/26, Freund+24, ASAS-SN, ATLAS, CRTS, OGLE, TESS EB, Gaia DR3 vari/veb/NSS, Culpan+22 sdB, GF21 WD, 4XMM-DR13, 2SXPS, CSC2, 2RXS, Swift-BAT, INTEGRAL, Fermi 4FGL, ATNF PSR, Avakyan+23, Fortin+23, Neumann+23)"
    - "47 eROSITA/compact-binary arXiv LaTeX tarballs (2024-2026, including Schwope+24/26, Fang+26 arXiv:2606.01085 printed Table 1, Rodriguez+24/25, Brink+26, Hernandez-Diaz+26 arXiv:2607.27855, Munoz-Giraldo+24/25/26, Wang+25, Avakyan+25)"
  result: "14 pixel-clean (+1 blended WD) targets have zero variable, CV, or XRB hits across all 37 VizieR catalogs and 47 arXiv papers; 1 target (1eRASS J083152.4-220309) matches ATLAS unclassified variable ATO J127.9689-22.0522 at exact P=61.66 min; 4 known compact binaries carry unlisted TESS periods. Caveats: SIMBAD and ESA Gaia DR4 TAP experienced an outage during auditing, and Fang+26 full machine-readable tables are not yet posted (affecting 4 targets north of Dec=-30 deg)."
reported_to: "not yet"
---

## Plain-language summary

Compact binary stars containing accreting white dwarfs, neutron stars, or black holes emit X-rays and flicker periodically in optical light on orbital or spin timescales of minutes to hours. By cross-matching 427,241 eROSITA X-ray sources with Gaia and NASA TESS 200-second full-frame light curves and auditing 34 priority survivors against 37 archival catalogs and 47 recent papers, we identify 14 clean unpublished compact-binary candidates alongside newly measured TESS periodicities for four previously known accreting binaries.

## Introduction

The first eROSITA all-sky survey (eRASS1 DR1) provides deep western Galactic hemisphere X-ray coverage overlapping multi-sector NASA TESS 200-second full-frame imaging. Combining X-ray-to-optical flux ratios with high-cadence optical periodograms and pixel-level localization cleanly separates genuine short-period accreting compact binaries from coronal stars, background AGN, and blended eclipsing binaries.

## Methods

From 427,241 eRASS1 point sources, we rejected faint optical counterparts (`163,301`), coronal stars (`131,767`), AGN/non-Galactic sources (`120,125`), and outside-error-circle/chance associations, selecting `1,800` unique Gaia DR3 compact-locus targets (`1,454` Tier A, `346` Tier B; held-out recall `81.9%` on Schwope+24 and `94.0%` on Schwope+26 CVs). We searched `1,737` targets with TESS 200-s FFIs (`988` periodic triggers), applying multi-sector frequency coherence, difference-image centroid offsets, 2-source PSF decomposition, and control-star checks. On `28` benchmark controls (`22` testable), the pipeline blindly recovered `20/22` (`90.9%`, with `20/20` surviving vetting). Filtering `315` pixel-vetted `T2` survivors to `50` pixel-clean multi-sector uncataloged candidates, we adversarially audited `34` priority targets (top 25 clean plus all 7 AM CVn/IP and all 8 ellipsoidal XRB candidates) across `37` VizieR catalogs (including 63-arcsec foreground-EB alias checks) and `47` arXiv LaTeX tarballs (2024-2026).

## Results

The 34-target audit eliminated `14/25` (`56%`) false novelties in the top-25 subset—comprising `7` Culpan+22 hot-subdwarf/bright low-`F_X/F_opt` suspects (`log F_X/F_opt = -2.15` to `-2.86`), `3` G/K main-sequence W UMa suspects, and `4` already-published/blended systems (`ASASSN-18cv`, `PSR J1306-40`, `6dFGS g0752425-545120`, `Gaia19cjw`)—leaving `14` pixel-clean zero-hit unpublished compact-binary candidates (plus `1` blended hot WD), `1` ATLAS-confirmed unclassified `61.66`-min X-ray variable (`1eRASS J083152.4-220309`), and `4` known binaries with unlisted TESS periods (`audited_34_candidates.csv`). Lead targets:

| 1eRASS Name | Gaia DR3 ID | `G` / `log F_X/F_opt` | Hard | `P` (min) | `log10 FAP` | `nS` / `f_tgt` / `off` | Forensic Status |
|---|---|---:|:---:|---:|---:|---|---|
| `1eRASS J165204.4-600002` | `5914754842375062400` | 19.41 / -0.15 | Y | 79.22 | -1610.7 | 4 / 1.00 / 0.95" | Lead unpublished polar/ellip XRB (`0.54"` X-ray match) |
| `1eRASS J134416.1-752945` | `5790682372568445568` | 19.41 / -0.28 | Y | 59.89 | -132.9 | 4 / 0.75 / 4.04" | Unpublished persistent hard X-ray (`2RXS` + eRASS1) |
| `1eRASS J094700.8-730214` | `5218089534670766208` | 19.67 / -0.55 | N | 85.49 | -191.0 | 4 / 0.85 / 2.68" | Unpublished below-gap polar (`M_G=+10.26`, `p_any=0.86`) |
| `1eRASS J072410.4-281008` | `5612639043094694528` | 19.60 / -0.63 | N | 11.26 | -53.3 | 4 / 0.85 / 1.30" | Unpublished IP spin / AM CVn (`coh=0.92`, `Dec>-30 deg`) |
| `1eRASS J061955.0-423613` | `5568642355890359168` | 18.95 / -0.67 | N | 53.07 | -6.6 | 2 / 0.87 / 4.61" | 194 pc WD (`Pwd=0.995`) + `2RXS` (marginal FAP) |
| `1eRASS J083152.4-220309` | `5702823632505809536` | 16.94 / -0.95 | N | 61.66 | -5266.9 | 4 / 0.93 / 0.54" | ATLAS `NSINE` `0.042818 d` + `2RXS`; unclassified IP/polar |
| `1eRASS J142959.9-671445` | `5849096474744390016` | 16.70 / -0.66 | Y | 7.51 | -141.8 | 4 / 0.79 / 1.93" | Known `IGR J14298-6715` LMXB; unlisted `450.6 s` pulsation |
| `1eRASS J025713.7-403856` | `5044321750645546112` | 18.70 / -1.24 | N | 41.69 | -19.3 | 4 / 0.96 / 3.22" | Known Hernandez-Diaz+26 AM CVn; unlisted `41.69 m` period |

## Discussion

Two explicit verification caveats remain: (1) SIMBAD and ESA Gaia DR4 TAP experienced HTTP 404/503 outages during the audit window, so live SIMBAD and Gaia DR4 `vari_*` checks are required once services recover; and (2) while all 43 printed Table 1 sources in Fang+26 (`arXiv:2606.01085`) were verified (0 hits), the full ApJ machine-readable tables are not yet posted on VizieR, affecting only the four unpublished/ATLAS targets north of ZTF's `Dec = -30 deg` limit (`1eRASS J083152.4-220309`, `J071132.1-193333`, `J072410.4-281008`, `J070857.9+110408`). Decisive next steps are low-resolution classification spectroscopy on the lead unpublished accretors and phase-resolved timing of `IGR J14298-6715` (`450.6 s`) and `Gaia DR3 5044321750645546112` (`41.69 m`).
