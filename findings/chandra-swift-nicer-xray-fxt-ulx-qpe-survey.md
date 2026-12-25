---
id: chandra-swift-nicer-xray-fxt-ulx-qpe-survey
name: "Multi-Instrument Archival X-Ray Transient & QPE Survey (21,300 ObsIDs): 2 Post-2022 Chandra FXTs, 2 Eclipsing Extragalactic ULXs (IC 1954 & NGC 4298), a 33.2σ NICER Night-Only Flare on AT2024kmq, & Calibrated Swift-XRT Null"
batch_count: 5
short_description: "21,300 Chandra/Swift/NICER obs: 2 post-2022 FXTs, 2 eclipsing ULXs, 33.2σ AT2024kmq flare, & Swift-XRT null"
subtitle: "Chandra ACIS (3,423 obs, 59.09 Ms) · Swift-XRT (10,016 obs, 18.41 Ms) · NICER (262 campaigns, 7,861 obs)"
claim: "A calibrated multi-instrument archival time-domain survey across 21,300 public X-ray observations (Chandra ACIS, Swift-XRT PC, and NICER) calibrated to 0% null false positives across all three observatories yields five previously unreported extragalactic transient/eclipsing candidates alongside a calibrated Swift-XRT null and 100% blind recovery of known benchmarks. On Chandra ACIS (3,423 post-2022 ObsIDs, 59.09 Ms; 5/5 known FXTs blindly recovered, 0/100 time-shuffled null FP, 49/50 [98%] FRED injection recovery), forensic event-level and optical auditing of 129 raw triggers (explicitly rejecting 36 Gaia stars, 29 Galactic cluster fields, 51 single-frame/edge streaks, 5 visually identified cosmic-ray afterglows/splashes, 1 LMC field, and faint G > 21 SDSS M5V/M6V dwarf CH-FXT-04) isolates 4 visually verified extragalactic candidates: (1) CH-FXT-01 (ObsID 30892, 2025-04-08, 192.74223, -6.56917), a 1 ks broadband (1.0-6.4 keV) FXT (39 photons across 36 frames, S_var = 12.9 sigma, R = 60.3x, hard-to-soft cooling) with zero Gaia/PS1 star and a Legacy Survey DR9 z_phot = 0.71/0.85 galaxy pair inside its 2-sigma (5.8 arcsec) error circle (marginal ~2.3 sigma counts in adjacent epochs); (2) CH-FXT-03 (ObsID 25452, 2022-12-20, 333.81873, +37.12183), a pure one-off 3 ks textbook FRED FXT (44 photons, t_rise = 835 s, t_decay = 1,166 s, S_var = 8.2 sigma, hard-to-soft cooling, exact zero net = -0.04 cts 5.9 hr later in ObsID 27613), with a dual-hypothesis 4.46 arcsec ultra-red PS1 (i = 21.91, z = 20.73) counterpart (high-z host galaxy vs faint M7/M8 dwarf); (3) CH-FXT-07 (ObsID 31991, IC 1954 spiral arm, 12.8 Mpc, 0.60 arcsec error), a >60x transient/eclipsing ULX/XRB audited across three Nov 2025 epochs (20 ks eclipse + 32x egress); and (4) CH-FXT-09 (ObsID 30167, NGC 4298 spiral arm, 16.5 Mpc, 0.67 arcsec error, 2SXPS J122136.0+143544), an eclipsing ULX/XRB showing an exact 26 ks zero-count eclipse + 136x egress across six 2018-2026 epochs. On NICER (262 extragalactic nuclear campaigns, 7,861 ObsIDs; 0/100 blank-sky null FP, 100% QPE injection recovery), strict orbit-night (SUNSHINE == 0) + multi-bin + even/odd DET_ID vetoes blindly recover 9/9 published NICER QPEs (Ansky, eRO-QPE1/2/5, AT2019qiz, AT2022upj, RX J1301, GSN 069, Swift J0230+28) with 0 FP and reveal a novel 33.2 sigma (10.9x, 1.56 hr) soft-to-medium (0.35-2.5 keV) two-orbit flare on 2025-03-06 in AT2024kmq (ObsID 7716010103; even/odd DET_ID 184/164 & 34/35, flat 0.19 cts/s 5-10 keV background, zero G < 15 stars within 3.5 arcmin). On Swift-XRT PC (10,016 2025-2026 ObsIDs, 18.41 Ms; XRT 080109 recovered at 44.0 sigma, 0/150 null FP, 50/50 injection recovery), forensic vetting rejects all 6/6 Gaia-free triggers as sub-0.6 keV optical-loading/bad-column artifacts, yielding a calibrated null (0 unreported off-axis extragalactic FXTs)."
claim_type: archival survey
status: candidate
kind: xray-transient-and-qpe-survey
uat:
  - "X-ray transient sources"
  - "Ultraluminous x-ray sources"
  - "Tidal disruption"
  - "X-ray surveys"
moving: false
discoverer: "Brian Jordan (@bcjordan)"
discovered_date: "2026-12-22"
viewer: figure
images:
  figure: findings/assets/chandra-swift-nicer-xray-fxt-ulx-qpe-survey/fig5_nicer_at2024kmq_and_qpe_census.webp
  figure_caption: "NICER orbit-night multi-band light curve and housekeeping telemetry of the novel 33.2σ (10.9×, 1.56 hr) 2025-03-06 flare in AT2024kmq (ObsID 7716010103; SUNSHINE=0, ELV=67.9°, flat 5-10 keV background, balanced even/odd DET_ID 184/164 & 34/35), alongside the 262-campaign night-only multi-bin census blindly recovering 9/9 published QPEs with zero false positives and calibrated multi-mission control benchmarks."
  crosshair: false
  cutout_label: "Chandra ACIS FXT & eclipsing ULX forensic plates + NICER AT2024kmq flare & 9/9 QPE census"
  scale_label: "Chandra 40\"×40\" LS-DR10/DSS2 optical & 60\"×60\" X-ray sky · NICER orbit-night light curve & QPE census"
  cutouts:
    - src: findings/assets/chandra-swift-nicer-xray-fxt-ulx-qpe-survey/fig5_nicer_at2024kmq_and_qpe_census.webp
      label: "NICER AT2024kmq novel 33.2σ night-only flare (ObsID 7716010103), 9/9 published QPE census, and calibrated multi-mission controls"
    - src: findings/assets/chandra-swift-nicer-xray-fxt-ulx-qpe-survey/fig1_chandra_ch_fxt_01_obs30892.webp
      label: "CH-FXT-01 (ObsID 30892, 2025-04-08): 1 ks broadband FXT (39 cts, 12.9σ, R=60.3×), hard-to-soft cooling, LS-DR10 z_phot=0.71/0.85 host pair"
    - src: findings/assets/chandra-swift-nicer-xray-fxt-ulx-qpe-survey/fig2_chandra_ch_fxt_03_obs25452.webp
      label: "CH-FXT-03 (ObsID 25452, 2022-12-20): one-off 3 ks FRED FXT (44 cts, 8.2σ, exact zero 5.9 hr later), hard-to-soft cooling, DSS2 cutout"
    - src: findings/assets/chandra-swift-nicer-xray-fxt-ulx-qpe-survey/fig3_chandra_ch_fxt_07_ic1954.webp
      label: "CH-FXT-07 (ObsID 31991, IC 1954 spiral arm, 12.8 Mpc): 0.60\" localization, >60× transient/eclipsing ULX (20 ks eclipse + 32× egress)"
    - src: findings/assets/chandra-swift-nicer-xray-fxt-ulx-qpe-survey/fig4_chandra_ch_fxt_09_ngc4298.webp
      label: "CH-FXT-09 (ObsID 30167, NGC 4298 spiral arm, 16.5 Mpc): 0.67\" localization, 26 ks exact zero-count eclipse + 136× egress (2SXPS J122136.0+143544)"
coords: null
identifiers:
  - "CH-FXT-01 (Chandra ObsID 30892; 192.74223, -6.56917)"
  - "CH-FXT-03 (Chandra ObsID 25452; 333.81873, +37.12183)"
  - "CH-FXT-07 (Chandra ObsID 31991, IC 1954; 52.87771, -51.91312)"
  - "CH-FXT-09 (Chandra ObsID 30167, NGC 4298 / 2SXPS J122136.0+143544)"
  - "AT2024kmq (NICER ObsID 7716010103; 180.64600, +35.40126)"
summary_rows:
  - label: Calibrated Controls
    value: "5/5 Chandra · 9/9 QPEs · 0% FP"
    dim: "Chandra 0/100 null & 98% FRED inj; Swift XRT 080109 (44.0σ), 0/150 null, 100% inj; NICER 0/100 null & 100% QPE inj"
  - label: Post-2022 Chandra FXTs
    value: "CH-FXT-01 (12.9σ) · CH-FXT-03 (8.2σ)"
    dim: "3,423 ObsIDs (59.09 Ms); broadband hard-to-soft cooling; CH-FXT-01 LS-DR9 z=0.71/0.85 pair; CH-FXT-03 exact zero 5.9 hr later"
  - label: Eclipsing Spiral-Arm ULXs
    value: "CH-FXT-07 (IC 1954) · CH-FXT-09 (NGC 4298)"
    dim: "Sub-arcsec (0.60\"/0.67\") localization; 20 ks & 26 ks eclipses + 32×/136× egress; verified across 3 & 6 Chandra epochs"
  - label: NICER AT2024kmq Flare
    value: "33.2σ · 10.9× · 1.56 hr (Night-Only)"
    dim: "ObsID 7716010103 (2025-03-06); SUNSHINE=0, ELV=67.9°, even/odd 184/164 & 34/35, flat 5-10 keV bkg; 9/9 known QPEs recovered"
  - label: Swift-XRT 2025-2026 Audit
    value: "Calibrated Null (0 Unreported FXTs)"
    dim: "10,016 PC ObsIDs (18.41 Ms); all 6/6 Gaia-free triggers rejected visually as sub-0.6 keV optical-loading/bad-column artifacts"
reproduce:
  command: "python3 findings/code/chandra-swift-nicer-xray-fxt-ulx-qpe-survey/reproduce.py"
  data_inputs:
    - "NASA HEASARC public archival FITS event lists and filter files (Chandra ACIS 2023-2026, Swift-XRT PC 2025-2026, NICER 2017-2025)"
    - "Gaia DR3/DR4, DESI Legacy Imaging Surveys DR9/DR10, Pan-STARRS DR2, SDSS DR16, DSS2, AllWISE, NED, CSC 2.1, and 2SXPS"
  files:
    - path: findings/code/chandra-swift-nicer-xray-fxt-ulx-qpe-survey/reproduce.py
      label: Self-contained verification script reproducing all survey totals, calibration benchmarks, Chandra multi-epoch photometry, Swift-XRT null audit, and NICER AT2024kmq / QPE census metrics
    - path: findings/code/chandra-swift-nicer-xray-fxt-ulx-qpe-survey/chandra_fxt_candidates.csv
      label: All 10 Gaia-free Chandra ACIS forensic candidates (4 visually verified extragalactic discoveries + 6 visually rejected CR afterglows/splashes and faint SDSS M-dwarf)
    - path: findings/code/chandra-swift-nicer-xray-fxt-ulx-qpe-survey/swift_fxt_audit.csv
      label: All 6 Gaia-free 2025-2026 Swift-XRT PC triggers with sub-0.5 keV energy fractions and artifact rejection verdicts
    - path: findings/code/chandra-swift-nicer-xray-fxt-ulx-qpe-survey/nicer_qpe_night_vetted.csv
      label: All 18 pure orbit-night multi-bin NICER detections across 262 extragalactic nuclear campaigns (9/9 published QPEs, 8 known variable AGN/TDE/CV, and novel AT2024kmq flare)
    - path: findings/code/chandra-swift-nicer-xray-fxt-ulx-qpe-survey/survey_summary_and_multiepoch.json
      label: Unified JSON containing survey cohort statistics, positive/null/injection benchmarks, multi-epoch Chandra forced photometry, and AT2024kmq orbit-by-orbit housekeeping telemetry
credit:
  observed_by: "NASA Chandra X-ray Observatory, NASA Neil Gehrels Swift Observatory, NASA NICER, ESA Gaia, DESI Legacy Surveys, Pan-STARRS, SDSS, HEASARC"
  measured_by: "Brian Jordan (@bcjordan)"
  found_by: "Brian Jordan (@bcjordan)"
data:
  survey: "Chandra ACIS (2023-2026), Swift-XRT PC (2025-2026), NICER (2017-2025), Gaia DR3/DR4, Legacy Surveys DR9/DR10, Pan-STARRS DR2, SDSS DR16"
  release: "Public NASA HEASARC archival observations (through 2026)"
  usage_rules: "Public archival X-ray event files and optical cutouts; only compact derived tables, verification scripts, and diagnostic plots are redistributed here."
known_check:
  date: "2026-12-22"
  sources:
    - "Chandra Source Catalog (CSC 2.1/2.2), 2SXPS, 4XMM-DR13, eRASS1, and HEASARC TAP"
    - "Gaia DR3/DR4, Legacy Surveys DR9/DR10, Pan-STARRS DR2, SDSS DR16, AllWISE, NED, and SIMBAD"
    - "Published benchmark FXTs (CDF-S XT1/XT2, XRT 110103, XRT 000519, XRT 030511, XRT 080109) and NICER QPEs (Ansky, eRO-QPE1/2/5, AT2019qiz, AT2022upj, RX J1301.9+2747, GSN 069, Swift J0230+28)"
  result: "All 5/5 benchmark Chandra FXTs, XRT 080109 (Swift-XRT), and 9/9 published NICER QPEs are recovered blindly and explicitly credited as literature controls. CH-FXT-01, CH-FXT-03, the 2025 transient/eclipsing transitions of CH-FXT-07 (IC 1954) and CH-FXT-09 (NGC 4298, persistent counterpart 2SXPS J122136.0+143544), and the 2025-03-06 NICER night-only flare on AT2024kmq are newly reported archival transient events; CH-FXT-04 (SDSS M-dwarf) and all 6 Gaia-free Swift-XRT triggers are explicitly documented as rejections."
reported_to: "not yet"
---

## Plain-language summary
We systematically searched 21,300 public X-ray observations from NASA's Chandra, Swift, and NICER space telescopes for brief cosmic explosions and repeating flares around supermassive black holes, calibrating every detector to zero false positives on randomized null data. After visually vetting every trigger to strip out cosmic rays, foreground red-dwarf stars, and optical light leaks, we report two previously unlisted Chandra fast X-ray transients, two dramatic eclipsing ultraluminous X-ray binaries in nearby spiral galaxies (`IC 1954` and `NGC 4298`), a sharp `33.2σ` night-only X-ray flare in the tidal disruption event `AT2024kmq` alongside 100% blind recovery of all nine published NICER quasi-periodic eruptions, and a clean null across 10,016 recent Swift-XRT exposures.

## Introduction
Fast X-ray transients (FXTs; duration `~0.1–10 ks`) and quasi-periodic eruptions (QPEs; hour-scale repeating soft X-ray flares in galactic nuclei) probe extreme accretion, neutron-star mergers, and compact objects orbiting supermassive black holes, yet post-2022 Chandra exposures, 2025–2026 Swift-XRT fields, and stitched multi-year NICER campaigns remain incompletely mined under uniform, artifact-hardened selection criteria.

## Methods
We analyzed `3,423` post-2022 Chandra ACIS (`59.09 Ms`, `|b| >= 15°`, `>= 5 ks`) and `10,016` 2025–2026 Swift-XRT PC (`18.41 Ms`, `|b| >= 15°`, `>= 500 s`) exposures for off-axis bursts while subtracting each candidate's PSF aperture from the field background to avoid self-vetoing bright events, plus `262` stitched extragalactic NICER nuclear campaigns (`7,861` ObsIDs) under strict orbit-night (`SUNSHINE == 0`, `ELV >= 25°`, `COR_SAX >= 1.8`, `OVERONLY <= 0.6`, `UNDERONLY <= 45`), multi-bin (`n_bins >= 2`), and disjoint even/odd `DET_ID` vetoes. Pre-survey frozen gates recovered **5/5** published Chandra FXTs (`CDF-S XT1/XT2`, `XRT 110103/000519/030511`) with **`0/100` null FP** and **`49/50` (`98.0%`)** synthetic FRED recovery; **`XRT 080109`** at `44.0σ` on Swift-XRT with **`0/150` null FP** and **`50/50` (`100%`)** injection recovery; and **9/9** published NICER QPEs (`Ansky`, `eRO-QPE1/2/5`, `AT2019qiz`, `AT2022upj`, `RX J1301`, `GSN 069`, `Swift J0230+28`) with **`0/100` blank-sky/AGN null FP** and **`100/100` (`100%`)** QPE injection recovery.

## Results
On Chandra (`129` raw triggers), removing Galactic clusters (`29`), on-axis stars (`2`), single-frame/edge streaks (`51`), Gaia DR3 stars (`36`), and `1` LMC field left `10` Gaia-free triggers; visual event-level and optical auditing rejected `5` cosmic-ray afterglows/splashes (`CH-FXT-02/05/06/08/10`) and `1` faint `G > 21` SDSS M5V/M6V dwarf (`CH-FXT-04`, `0.70"` match), leaving **4 verified extragalactic candidates**. On Swift-XRT (`32` triggers), all `6/6` Gaia-free triggers (`SW-FXT-01`–`06`) were visually confirmed as sub-`0.6 keV` optical-loading or bad-column artifacts, establishing a **calibrated null (`0` unreported off-axis extragalactic FXTs)**. On NICER, `18` pure night-only multi-bin detections (`0` FP) recovered all `9/9` known QPEs, `8` known variable AGN/TDE/CVs, and a **novel `33.2σ` (`10.9×`, `1.56 hr`) soft-to-medium (`0.35–2.5 keV`) flare in `AT2024kmq` (`ObsID 7716010103`, `2025-03-06`)** decaying smoothly across two night orbits with balanced even/odd `DET_ID` counts (`184/164` and `34/35`), flat `5–10 keV` background (`0.19 cts/s`), and zero `G < 15` stars or `eRASS1` sources within `3.5'`.

| Candidate / Survey | Instrument & ObsID | Coordinates (J2000) / Host | Key Measurement | Multi-Epoch & Forensic Verdict |
|---|---|---|---|---|
| **`CH-FXT-01`** | Chandra `30892` (`2025-04-08`) | `192.74223, -6.56917` | `1 ks`, `39` cts / `36` frames, `S_var = 12.9σ`, `R = 60.3×`, `1.0–6.4 keV` | Hard-to-soft cooling; LS-DR9 `z_phot = 0.71/0.85` pair inside `2σ = 5.8"`; marginal `~2.3σ` (`8.1/8.2` net cts) in adjacent epochs |
| **`CH-FXT-03`** | Chandra `25452` (`2022-12-20`) | `333.81873, +37.12183` | `3 ks` FRED (`t_rise = 835 s`, `t_decay = 1,166 s`), `44` cts, `S_var = 8.2σ` | Hard-to-soft cooling; exact zero (`-0.04` net cts) `5.9 hr` later (`27613`); dual-hypothesis `4.46"` PS1 `i = 21.91, z = 20.73` counterpart |
| **`CH-FXT-07`** | Chandra `31991` (`2025-11-15`) | `52.87771, -51.91312` (`IC 1954`, `12.8 Mpc`) | `0.60"` error; `>60×` swing, `20 ks` eclipse + `32×` egress (`32` cts) | Spiral-arm ULX/XRB audited across 3 Nov 2025 epochs: OFF (`2.0` net cts, `30146`) → BRIGHT (`93.8` cts, `29639`) → eclipse/egress (`31991`) |
| **`CH-FXT-09`** | Chandra `30167` (`2025-06-29`) | `185.40025, +14.59569` (`NGC 4298`, `16.5 Mpc`) | `0.67"` error; `26 ks` exact `0`-ct eclipse + `136×` egress (`14` cts) | Spiral-arm eclipsing ULX/XRB (`2SXPS J122136.0+143544`), persistent across 6 Chandra epochs (`2018–2026`) |
| **`AT2024kmq` Flare** | NICER `7716010103` (`2025-03-06`) | `180.64600, +35.40126` (`z = 0.192` TDE) | `1.56 hr` (`2` orbits), `33.2σ`, `10.9×` (`0.41→4.24→2.23 cts/s` soft) | Pure night (`SUNSHINE = 0`, `ELV = 67.9°`, `KP = 1.7`), even/odd `184/164` & `34/35`, flat `5–10 keV` bkg; single-bin `MJD 60613.95` leak rejected |
| **Swift-XRT Sweep** | `10,016` PC ObsIDs (`18.41 Ms`) | High-`\|b\| >= 15°`, `2025–2026` | `32` triggers → `0` unreported extragalactic FXTs | Calibrated null (`44.0σ` `XRT 080109`, `0/150` null FP, `100%` inj); all `6/6` Gaia-free triggers rejected as sub-`0.6 keV` artifacts |

## Discussion
Three caveats bound interpretation and motivate decisive follow-up. First, `CH-FXT-01`'s marginal `~2.3σ` quiescent counts in adjacent epochs (`ObsID 29664/30893`) and `CH-FXT-03`'s `4.46"` ultra-red Pan-STARRS counterpart (`i = 21.91, z = 20.73`) leave open a faint optically unseen or ultra-cool `M7/M8` Galactic dwarf alternative alongside an extragalactic host (`z_phot = 0.71/0.85` for `CH-FXT-01`; `z ~ 0.8–1.2` for `CH-FXT-03`), resolvable via deep `r/i/z/J/K` imaging and spectroscopy. Second, NICER's non-imaging `~3'` field of view cannot localize `AT2024kmq`'s `2025-03-06` flare to arcsecond precision, so imaging X-ray monitoring (`Chandra`, `XMM-Newton`, or `Swift-XRT`) is required to confirm whether `AT2024kmq` hosts repeating QPE-like nuclear eruptions rather than an uncataloged background flare. Third, periodic X-ray monitoring of `CH-FXT-07` (`IC 1954`) and `CH-FXT-09` (`NGC 4298`) can measure orbital eclipse ephemerides and constrain compact-object masses in both spiral-arm ULXs.
