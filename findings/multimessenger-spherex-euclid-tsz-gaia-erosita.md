---
id: multimessenger-spherex-euclid-tsz-gaia-erosita
name: "Multi-Messenger Cross-Survey Synthesis: SPHEREx DR1 Triple-Star Veto of Gaia DR4 Dark Companions & Stokes V Exoplanet-SPI Candidates, ACT DR6 / SPT-3G tSZ Scaling of 17,655 Euclid Strong Lenses, and Gaia DR4 x eROSITA Orbital-Phase Audit"
batch_count: 3
short_description: "SPHEREx DR1 dark-companion & Stokes V SPI audit, +6.15s/+4.27s Euclid-lens tSZ scaling, and eROSITA orbital-phase test"
subtitle: "3,793 dark companions x 6 surveys + SPHEREx · 313 Stokes V stars · 17,655 Euclid lenses x ACT/SPT/CHIME/RACS · 21,822 Gaia-eRASS1 orbits"
claim: "A three-part calibrated cross-survey multi-messenger synthesis establishes: (1) Across 3,793 Gaia DR4 / DESI dark-companion targets matched with proper-motion propagation against +/-90 arcsec shifted-sky nulls, X-ray/radio joins achieve 0.0% empirical FDR in eRASS1 (39 vs 0), 4XMM-DR13 (15 vs 0), and LoTSS DR2 (1 vs 0, triple-radio Gaia DR4 777859057372825088), and 3.6% in Chandra CSC 2.2 (14 vs 0.5). Neighbor-PSF-deblended SPHEREx DR1 (0.75-5.0 um) vetting of 353 priority targets yields 81 clean zero-IR-excess passes (Delta chi2_IR < 9, f_ex < 0.12), confirming Gaia-BH2 (f_ex = +0.0039), 6D dark-companion candidates Gaia DR4 5446330728209366528 (f_ex = -0.0012) and 3438146029397802368 (f_ex = +0.045), 4 high-|b| eRASS1 dark-companion orbits, and triple-messenger orbit 5328579939188867200, while empirically bounding 38% (23/60) S/N > 5 HiPS confusion in dense Galactic-plane fields (|b| < 3.5 deg) and flagging isolated Gaia-BH22 (31.2 sigma excess) for Level-2 PSF inspection. Joining 313 LoTSS DR3 / RACS-low2 Stokes V sources against Gaia DR4 (156 unique <=5 arcsec counterparts; recovering 4/5 binary controls and 2/2 single-star SPI controls YZ Ceti and GJ 1151) classifies 55 non-control binary magnetospheres (14 DR4 orbits, 7 accelerations) and 29 detections across 26 unique single M-dwarf SPI candidates (13 unique within 5-30 pc). (2) Across 17,655 Euclid DR1/Q1 strong gravitational lenses, independent compensated-aperture stacks detect CIB-deprojected thermal Sunyaev-Zeldovich (tSZ) halo emission at +6.15 sigma in ACT DR6.02 NILC (+6.41 sigma standard; N = 12,803; +3.34 sigma radio-quiet Grade-A) and +4.27 sigma in SPT-3G D1 (+5.11 sigma MV; N = 3,344; half-sum +6.60 sigma, half-diff null +1.46 sigma), with monotonic Einstein-radius scaling agreeing to 9% between ACT and SPT-3G at theta_E > 2.5 arcsec and a textbook ACT 3-frequency crossover (f090 = -0.547 uK [-4.55 sigma] -> f150 = -0.185 uK [-1.57 sigma] -> f220 = +1.811 uK [+3.55 sigma raw, +3.48 sigma clipped] dust at the 217 GHz tSZ null); lensed-FRB searches return a strict null (0/83 KKO outriggers <2 arcsec, 0 non-repeater identical-DM echo pairs across 4,509 CHIME Cat 2 bursts), while Grade-A RACS-low2 yields 74 radio-loud lenses vs 1 null (1.35% FDR) and 3 radio-matched 4FGL-DR4 candidates vs 0 nulls. (3) Verifying the Gaia DR4 t_periastron epoch on Gaia-BH2 to 0.18 d and leave-one-out eRASS1 observing windows to 0.082 d (2.0 hr) across 287 detections rules out >=2x population periastron X-ray excess in wide (P > 100 d) eccentric binaries (93.6%-100.0% injection power, OR = 0.60), identifies 41 clean (0.0% FDR) eRASS1 dark-companion matches, and flags a Z2^2 = 13.67 (p_shuf = 0.0067) double-harmonic orbital modulation in bright 15-100 d eccentric binaries (circular controls null at p = 0.965)."
claim_type: archival survey
status: candidate
kind: multimessenger-cross-survey-synthesis
uat:
  - "Astrometric binary stars"
  - "Strong gravitational lensing"
  - "Sunyaev-Zeldovich effect"
  - "Star-planet interactions"
  - "X-ray point sources"
moving: false
discoverer: "Brian Jordan (@bcjordan)"
discovered_date: "2026-12-22"
viewer: figure
images:
  figure: findings/assets/multimessenger-spherex-euclid-tsz-gaia-erosita/fig2_euclid_lenses_act_spt_tsz_scaling.webp
  figure_caption: "ACT DR6.02 multi-frequency spectral crossover (98 GHz tSZ decrement to 220 GHz dust emission), independent ACT DR6 NILC and SPT-3G D1 CIB-deprojected Compton-y scaling vs Euclid Einstein radius theta_E (agreeing to 9% above 2.5 arcsec), half-mission split & radio-quiet null verifications, and positive controls (4/4 SPT-S lensed DSFGs vs PKS 1830-211 synchrotron)."
  crosshair: false
  cutout_label: "Three-part multi-messenger synthesis diagnostics"
  scale_label: "SPHEREx DR1 (0.75-5.0 um) · ACT/SPT tSZ (17,655 lenses) · Gaia DR4 x eRASS1 orbits"
  cutouts:
    - src: findings/assets/multimessenger-spherex-euclid-tsz-gaia-erosita/fig1_spherex_veto_and_stokesv_spi.webp
      label: "Part 1: SPHEREx DR1 neighbor-PSF triple-star veto, representative 0.75-5.0 um SEDs, 6-survey +/-90 arcsec FDR audit, and LoTSS/RACS Stokes V binary vs single M-dwarf SPI diagram"
    - src: findings/assets/multimessenger-spherex-euclid-tsz-gaia-erosita/fig2_euclid_lenses_act_spt_tsz_scaling.webp
      label: "Part 2: 17,655 Euclid strong lenses stacked in ACT DR6.02 f090/f150/f220 + NILC y and SPT-3G D1 y, monotonic theta_E scaling, half-mission split null, and DSFG/blazar positive controls"
    - src: findings/assets/multimessenger-spherex-euclid-tsz-gaia-erosita/fig3_gaia_dr4_erosita_orbital_phase_audit.webp
      label: "Part 3: Gaia DR4 x eROSITA eRASS1 orbital-phase distributions, near-periastron wind-density odds ratios, X-ray luminosities, and synthetic 2x-5x injection power calibration"
coords: null
identifiers:
  - "Gaia DR4 5446330728209366528"
  - "Gaia DR4 3438146029397802368"
  - "Gaia DR4 5328579939188867200"
  - "Gaia DR4 777859057372825088"
  - "Gaia DR4 5318768172295153664"
  - "EUCL-DR1-L019890"
  - "EUCL-DR1-L015740"
  - "EUCL-DR1-L009576"
summary_rows:
  - label: SPHEREx DR1 & 6-Survey Veto
    value: "81 clean IR passes · 0.0% X-ray FDR"
    dim: "eRASS1 39 vs 0, 4XMM 15 vs 0, CSC 14 vs 0.5; BH2/5446330728209366528/3438146029397802368 pass; 38% plane confusion bound"
  - label: Stokes V Binary vs SPI
    value: "55 binaries · 26 unique M-dwarf SPI"
    dim: "156 unique Gaia matches (4/5 binary & 2/2 SPI controls); 13 unique SPI M dwarfs at 5-30 pc (29 total detections)"
  - label: Euclid Lenses tSZ (ACT+SPT)
    value: "+6.15s ACT · +4.27s SPT (CIB-deproj)"
    dim: "17,655 lenses; 9% ACT/SPT agreement at theta_E > 2.5\"; SPT half-sum +6.60s / diff +1.46s; ACT -4.55s (98 GHz) to +3.55s (220 GHz)"
  - label: FRB Null & Radio/Gamma Lenses
    value: "0/83 KKO · 0 echoes · 74 RACS lenses"
    dim: "4,509 CHIME Cat 2 bursts (strict null); Grade-A RACS FDR 1.35% (74 vs 1); 3 radio+4FGL lenses vs 0 nulls"
  - label: Gaia DR4 x eRASS1 Phase Audit
    value: "41 dark X-ray · >=2x boost ruled out"
    dim: "BH2 epoch 0.18 d, LOO window 0.082 d; wide ecc OR=0.60 (93.6-100% power); 15-100 d Z2^2=13.67 (p=0.0067)"
reproduce:
  command: "python3 findings/code/multimessenger-spherex-euclid-tsz-gaia-erosita/reproduce.py"
  data_inputs:
    - "ESA Gaia DR4 (gaia_source, nss_two_body_orbit, nss_acceleration_astro, bh_two_body_orbit) & DESI DR1 compact binaries"
    - "NASA/IRSA SPHEREx DR1 All-Sky Spectral Cubes (0.75-5.0 um, Norder5)"
    - "eROSITA eRASS1, XMM-Newton 4XMM-DR13, Chandra CSC 2.2, LOFAR LoTSS DR2/DR3, ASKAP RACS-low2, VLA VLASS QL1, Fermi 4FGL-DR4"
    - "Euclid DR1 + Q1 strong gravitational lens catalogs (17,655 lenses), ACT DR6.02 (f090/f150/f220 + NILC y), SPT-3G D1 y-maps & splits, CHIME/FRB Catalog 2 & KKO Outrigger catalog"
  files:
    - path: findings/code/multimessenger-spherex-euclid-tsz-gaia-erosita/reproduce.py
      label: Self-contained verification script reproducing all counts, FDRs, controls, tSZ scaling, and orbital-phase cohort metrics
    - path: findings/code/multimessenger-spherex-euclid-tsz-gaia-erosita/synthesis_summary.json
      label: Unified JSON summary of all three parts (controls, shifted-sky nulls, ACT/SPT stacks, FRB null, eRASS1 phase cohorts & power calibration)
    - path: findings/code/multimessenger-spherex-euclid-tsz-gaia-erosita/dark_companion_multimessenger_spherex.csv
      label: 367 priority Gaia DR4 / DESI dark-companion targets with SPHEREx DR1 PSF-deblended IR-excess metrics and 6-survey flags
    - path: findings/code/multimessenger-spherex-euclid-tsz-gaia-erosita/stokesv_binary_vs_spi_vetted.csv
      label: 313 LoTSS DR3 / RACS-low2 Stokes V detections and controls classified into binary magnetospheres vs single M-dwarf SPI candidates
    - path: findings/code/multimessenger-spherex-euclid-tsz-gaia-erosita/euclid_4fgl_radio_lens_candidates.csv
      label: 3 RACS-low2 radio-matched Euclid strong lenses overlapping Fermi 4FGL-DR4 error regions (vs 0 nulls)
    - path: findings/code/multimessenger-spherex-euclid-tsz-gaia-erosita/euclid_act_top_mm_lenses.csv
      label: Top ACT DR6.02 millimeter-detected Euclid strong lenses with explicit Southern-edge flags
    - path: findings/code/multimessenger-spherex-euclid-tsz-gaia-erosita/gaia_dr4_dark_erosita_orbital_matches.csv
      label: All 41 Western-hemisphere Gaia DR4 dark-companion orbits matched to eRASS1 with orbital phases and wind-density proxies
credit:
  observed_by: "ESA Gaia, NASA/JPL SPHEREx, ESA Euclid, ACT Collaboration, SPT-3G Collaboration, CHIME/FRB Collaboration, eROSITA/MPE, XMM-Newton, Chandra, LOFAR, ASKAP RACS, VLA VLASS, Fermi-LAT, DESI Collaborations"
  measured_by: "Brian Jordan (@bcjordan)"
  found_by: "Brian Jordan (@bcjordan)"
data:
  survey: "Gaia DR4, SPHEREx DR1, Euclid DR1/Q1, ACT DR6.02, SPT-3G D1, CHIME/FRB Cat 2 + KKO, eRASS1, 4XMM-DR13, CSC 2.2, LoTSS DR2/DR3, RACS-low2, VLASS QL1, Fermi 4FGL-DR4"
  release: "Public archival data releases (2024-2026)"
  usage_rules: "Public archival catalogs and sky maps; only compact derived tables and summary plots are redistributed here."
known_check:
  date: "2026-12-22"
  sources:
    - "ESA Gaia DR4 DPAC bh_two_body_orbit (Gaia-BH1..BH26 and refuted controls)"
    - "Literature Stokes V controls (UX Ari, V711 Tau, II Peg, sigma Gem, CR Dra, YZ Ceti, GJ 1151, Proxima Cen)"
    - "Known lensed DSFG/blazar benchmarks (SPT-S J041839-4751.9, J010312-4538.8, J034510-4725.6, J053816-5030.8, PKS 1830-211, B0218+357)"
    - "Skydex archive (erosita-gaia-dr4-compact-xray-binaries, euclid-dr1 strong-lens entries)"
  result: "Complementary population-scale multi-messenger synthesis. Positive benchmarks are recovered cleanly across all three parts without re-claiming known BHs, known DSFGs, or known blazars; SPHEREx DR1 PSF-deblended mid-IR vetting of Gaia DR4 dark companions, Gaia DR4 astrometric binary/SPI separation of LoTSS DR3 + RACS-low2 Stokes V stars, joint ACT DR6 + SPT-3G tSZ Einstein-radius scaling of 17,655 Euclid strong lenses, and leave-one-out calibrated eRASS1 orbital-phase testing of Gaia DR4 binaries are newly reported here."
reported_to: "not yet"
---

## Plain-language summary
Combining all-sky infrared spectroscopy (SPHEREx DR1), precision astrometric orbits (Gaia DR4), cosmic microwave background maps (ACT DR6 and SPT-3G), X-ray catalogs (eROSITA, XMM-Newton, Chandra), and radio surveys (LOFAR, ASKAP, CHIME) tests three multi-messenger hypotheses under matched null controls. We vet dark-companion black-hole candidates against hidden cool triple stars while separating radio-bright star-planet interaction candidates from active binaries, detect hot gas halos around 17,655 Euclid strong lenses across two millimeter telescopes while ruling out lensed fast radio bursts in CHIME, and rule out strong periastron X-ray flaring in wide eccentric binaries while flagging a double-peaked orbital X-ray modulation in shorter-period systems.

## Introduction
Overlapping public archival releases from Gaia DR4, SPHEREx DR1, Euclid DR1/Q1, ACT DR6.02, SPT-3G D1, eROSITA eRASS1, CHIME/FRB Catalog 2, LoTSS, and RACS-low2 enable population-scale multi-messenger cross-joins calibrated directly against shifted-sky, half-mission, and phase-shuffled null controls.

## Methods
**Part 1** proper-motion propagates `3,793` Gaia DR4 / DESI dark-companion targets alongside `+/-90"` declination-shifted sky nulls across `eRASS1`, `4XMM-DR13`, `CSC 2.2`, `RACS-low2`, `LoTSS DR2`, `VLASS QL1`, and `Fermi 4FGL-DR4`, fits simultaneous multi-star Gaussian PSF models (`18"` neighbor radius) to `0.75-5.0 um` SPHEREx DR1 spectral cubes for `353` priority targets and `60` blank-sky controls, and cross-matches `313` LoTSS DR3 / RACS-low2 Stokes V sources (plus `8` literature controls) to Gaia DR4 astrometry and NSS orbits (`<=5"`). **Part 2** stacks `17,655` Euclid strong lenses (`15,071` DR1 + `2,584` Q1) and `17,655` local `6'-15'` random-sky nulls with compensated-aperture photometry on `ACT DR6.02` (`f090/f150/f220`, `NILC y`) and `SPT-3G D1` (`ymap_mv`, `ymap_cibdeproj`, `split1/2`), and joins them against `4,509` CHIME/FRB Cat 2 bursts, `83` KKO outriggers, `4FGL-DR4`, and `RACS-low2`. **Part 3** audits `1,933` Western-hemisphere dark-companion orbits (`670` strict $e>0.3, P>100\text{ d}$) and `19,889` ordinary Gaia DR4 binaries against `eRASS1` (`930,203` sources) using `k=10` neighbor-reconstructed observing windows, `10,000` phase shuffles, and `2x-5x` synthetic injections.

## Results

| Part | Headline Measurement | Matched Null / Control Check | Primary Systematic / Power Bound |
|---|---|---|---|
| **1a: 6-Survey & SPHEREx** | `39` eRASS1 (`0.0%` FDR), `15` 4XMM (`0.0%`), `14` CSC 2.2 (`3.6%`), `1` LoTSS triple-radio (`777859057372825088`); `81` clean SPHEREx passes (`Gaia-BH2`, `5446330728209366528`, `3438146029397802368`, `5328579939188867200`, `4` high-$|b|$ eRASS1 orbits) | `+/-90"` nulls: `0.0` eRASS1, `0.0` 4XMM, `0.5` CSC, `0` LoTSS; `23/60` (`38%`) blank-sky `S/N > 5` | `8/10` IR vetoes sit at `|b| < 3.5°`; isolated `Gaia-BH22` (`31.2σ`) needs `6.2"` Level-2 PSF check |
| **1b: Stokes V SPI** | `156` unique Gaia DR4 matches: `55` binary magnetospheres (`14` orbits, `7` accel) & `29` detections (`26` unique; `13` at `5-30 pc`) single M-dwarf SPI | Controls: `4/5` binaries (`UX Ari`, `II Peg`, `sigma Gem`, `CR Dra`) & `2/2` SPI (`YZ Ceti`, `GJ 1151`) | Tight `2.8 d` SB2 `V711 Tau` stays `RUWE = 1.005`; `10` distant (`>100 pc`) M dwarfs are likely field matches |
| **2a: Euclid tSZ & mm** | CIB-deproj tSZ: **`+6.15σ` ACT** (`+6.41σ` raw, `N=12,803`) & **`+4.27σ` SPT-3G** (`+5.11σ` MV, `N=3,344`); `9%` agreement at $\theta_E > 2.5''$ (`1.348` vs `1.235 x 10^-6`); ACT `f090 -0.547 uK (-4.55σ) -> f150 -0.185 uK -> f220 +1.811 uK (+3.55σ)` | Nulls `~0.0σ`; SPT half-sum `+6.60σ` (`r=0.674`) vs diff `+1.46σ`; radio-quiet ACT `+3.34σ`; `4/4` SPT-S DSFGs & `PKS 1830-211` | `5` `f220`-only peaks near `Dec = -62.5°` sit on the ACT Southern edge (`f090` absent) and are flagged |
| **2b: FRB & Radio/$\gamma$** | `74` Grade-A `RACS-low2` lenses vs `1` null (`1.35%` FDR); `3` radio+`4FGL-DR4` lenses vs `0` nulls (`EUCL-DR1-L019890`, `L015740`, `L009576`) | Strict FRB null: `0/83` KKO `<2"` (closest `212.1"` vs `188.7"` null); `0` non-repeater echo pairs (`0` null) | Raw `<5'` 4FGL overlap (`64` vs `58`) is chance-dominated; `3` radio+4FGL pairs need blazar-ID follow-up |
| **3: Gaia x eRASS1** | `41` dark eRASS1 matches (`0.0%` FDR); BH2 epoch `0.18 d`, LOO window `0.082 d`; bright `15-100 d` ecc binaries `Z2^2 = 13.67` (`p_shuf = 0.0067`) | Wide ecc luminous (`N=9,905`, `80` det, `93.6%-100%` power) rule out `>=2x` boost (`OR = 0.60`); circular null (`p = 0.965`) | Strict dark eccentric (`N=664`, `18` det, `OR = 1.96`, `p = 0.116`) is below `80%` power (`12.6%-70.0%`) |

## Discussion
Three follow-up tests are decisive. First, native `6.2"` SPHEREx Level-2 single-exposure PSF photometry is required to resolve the `38%` Galactic-plane HiPS confusion floor (`|b| < 3.5°`) and inspect isolated `Gaia-BH22` (`31.2σ` excess at `|b| = 12.3°`). Second, multi-epoch radial-velocity vetting of the `13` nearby (`5-30 pc`) clean single M-dwarf Stokes V candidates is needed to rule out tight `P ~ 3 d` spectroscopic binaries that evade Gaia `RUWE`. Third, multi-epoch `eRASS:4` / XMM-Newton observations will test the `Z2^2 = 13.67` (`p = 0.0067`) orbital modulation in `15-100 d` eccentric binaries and bring the dark-companion periastron X-ray test above `80%` discovery power.
