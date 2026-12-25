---
id: sdss-dr20-compact-binaries-vlass41-racs-radio-transients
name: "SDSS DR20 Multi-Epoch Compact Binaries & VLASS Epoch 4.1 (2025) / ASKAP RACS Radio Transient Survey"
short_description: "9 SDSS DR20 compact binaries, 76 pc Zeeman WD, orphan dwarf-host radio transient & AT 2023cmt recovery in VLASS 4.1"
subtitle: "SDSS DR20 (7,491 specFull · 0/109 null FP · 9 Tier-1 + 76 pc Zeeman WD) · VLASS 4.1 & RACS (2,320 tiles · 99/99 inj · V07 orphan & AT 2023cmt)"
claim: "Two calibrated archival multi-epoch surveys in newly public SDSS-V DR20 (v6_2_1; 8,656,670 BOSS coadds -> 7,491 sub-exposure specFull files across 2,668 compact-star targets) and late-2025 VLASS Epoch 4.1 / ASKAP RACS-low1/low2 (2,320 paired VLASS tiles, 99/99 synthetic injections; 195,512 RACS-low1 vs. 87,923 RACS-low2 sources) yield 9 visually verified unpublished compact binary candidates (6 Southern LCO + 3 APO, led by the 0.31 M_sun ELM DA white dwarf J060725.3-502400 swinging 179.3 km/s in 38.6 min), a serendipitous 76 pc rotating Zeeman magnetic DA white dwarf (WDJ055635.5-561006, B ~ 1-2 MG, P_rot = 86.0 min) honestly reclassified from binary via visual audit, and two standout 3 GHz extragalactic radio transients in VLASS Epoch 4.1: a brand-new optically unseen off-nuclear blue-dwarf radio transient candidate (V07 = J134224.7+204545; 1.99 mJy, 14.2 sigma, L_nu = 7.3-8.8e29 erg/s/Hz, zero ZTF/ALeRCE alerts) and an independent blind recovery of delayed (+2.5 yr) 3 GHz radio brightening (2.86 mJy, 19.4 sigma) at AT 2023cmt / ZTF18aaowtgn (previously reported on Skydex in at-2023cmt-radio-brightening by @JMRLudan; earlier photometric TDE candidate classified as Type II SN by Hall et al. 2026), alongside the 40.7 mJy GJ 3522 superflare, blind Solar System controls (Neptune at 1.78\" and Saturn at 2.04\"), and full artifact kill ledgers."
claim_type: archival survey
status: candidate
kind: compact-binary-and-radio-transient-survey
uat:
  - "White dwarf stars"
  - "B subdwarf stars"
  - "Compact binary stars"
  - "Radio transient sources"
  - "Tidal disruption"
  - "Red dwarf flare stars"
moving: false
discoverer: "Brian Jordan (@bcjordan)"
discovered_date: "2026-12-22"
viewer: figure
images:
  figure: findings/assets/sdss-dr20-compact-binaries-vlass41-racs-radio-transients/figure.webp
  figure_caption: "Top: SDSS DR20 null-control calibration (0/109 FP), Gaia HRD of compact binaries, and APO/LCO sky distribution. Bottom: VLASS 4.1 injection recovery (99/99), Ep3 vs. Ep4.1 flux diagram, and 2017-2025 light curves."
  crosshair: false
  scale_label: "SDSS DR20 (7,491 specFull · 2,668 targets) & VLASS Epoch 4.1 (2,320 tiles) / ASKAP RACS-low1/low2"
  cutout_label: "Survey overviews, SDSS DR20 sub-exposure RV/Zeeman spectra, and 6-epoch VLASS/RACS/Legacy cutouts"
  cutouts:
    - src: findings/assets/sdss-dr20-compact-binaries-vlass41-racs-radio-transients/radio_survey_overview.webp
      label: "VLASS Epoch 4.1 (2,320 tiles, 99/99 injections) & ASKAP RACS-low1/low2 flux comparison and 2017-2025 3 GHz light curves"
    - src: findings/assets/sdss-dr20-compact-binaries-vlass41-racs-radio-transients/sdss20_j0607_lisa_elm_wd.webp
      label: "SDSS DR20 (LCO) 0.31 M_sun ELM DA WD J060725.3-502400: 179.3 km/s in 38.6 min (LISA-band P ~ 24.65 min candidate)"
    - src: findings/assets/sdss-dr20-compact-binaries-vlass41-racs-radio-transients/sdss20_j0914_sdb_orbit.webp
      label: "SDSS DR20 (APO) hot subdwarf binary J091432.0+045241: 390.7 km/s (30.3 sigma), 12 sub-exposures, P = 6.38 hr"
    - src: findings/assets/sdss-dr20-compact-binaries-vlass41-racs-radio-transients/sdss20_j0556_zeeman_magnetic_wd.webp
      label: "Reclassified from binary via visual audit: 76 pc magnetic DA WD WDJ055635.5-561006 (B ~ 1-2 MG Zeeman triplets, P_rot = 86 min)"
    - src: findings/assets/sdss-dr20-compact-binaries-vlass41-racs-radio-transients/vlass41_v07_orphan_dwarf_transient.webp
      label: "V07 (J134224.7+204545): optically unseen off-nuclear blue-dwarf radio transient (1.99 mJy, 14.2 sigma, z_phot ~ 0.13)"
    - src: findings/assets/sdss-dr20-compact-binaries-vlass41-racs-radio-transients/vlass41_v04_at2023cmt_tde.webp
      label: "V04 (AT 2023cmt / ZTF18aaowtgn): independent blind VLASS 4.1 recovery of +2.5 yr brightening (2.86 mJy, 19.4 sigma)"
    - src: findings/assets/sdss-dr20-compact-binaries-vlass41-racs-radio-transients/racs_vlass41_rf02_gj3522_superflare.webp
      label: "RF02 (GJ 3522, 6.8 pc M-dwarf): 30x RACS fader & 40.73 mJy (287 sigma) VLASS 4.1 superflare with visible proper motion"
    - src: findings/assets/sdss-dr20-compact-binaries-vlass41-racs-radio-transients/vlass41_v03_neptune_control.webp
      label: "Blind Solar System control: V03 = Neptune (4.02 mJy, 21.6 sigma on 2025-09-09; JPL Horizons sep = 1.78\")"
coords: null
identifiers:
  - "Gaia DR3 5553079765232558208"
  - "Gaia DR3 5885440689833437440"
  - "Gaia DR3 579617935518705152"
  - "Gaia DR3 4911050014962357248"
  - "Gaia DR3 4767225652008399104"
  - "GJ 3522"
summary_rows:
  - label: SDSS DR20 scope
    value: "8.66M coadds -> 7,491 specFull (2,668 stars)"
    dim: "0/109 quiet A/F/G null FP with [O I] 5577/6300 sky calibration; 6 headline known-binary blind recoveries"
  - label: compact binaries
    value: "9 Tier-1 unpublished (6 LCO + 3 APO) + 2 Tier-2"
    dim: "Led by J0607-5024 (0.31 M_sun ELM, 179 km/s in 38.6 min) & J1532-5426 (480 km/s, 44.2 sigma, 6.80 h EB)"
  - label: magnetic WD & kills
    value: "76 pc Zeeman DA WD + 5 SDSS artifact kills"
    dim: "WDJ0556-5610 (B~1-2 MG, P_rot=86 min) reclassified from binary; 2 LCO wavecal jumps + 3 SNR/sky kills"
  - label: VLASS 4.1 & RACS
    value: "2,320 paired VLASS tiles (99/99 inj) + RACS-low"
    dim: "Per-tile flux-scale normalization; 195,512 RACS-low1 vs. 87,923 RACS-low2 compact sources across 24 slices"
  - label: radio transients
    value: "J1342+2045 (1.99 mJy) · AT 2023cmt (2.86 mJy)"
    dim: "Orphan dwarf transient + independent AT 2023cmt recovery, 40.7 mJy GJ 3522 flare, Neptune/Saturn controls & kills"
reproduce:
  command: "python3 findings/code/sdss-dr20-compact-binaries-vlass41-racs-radio-transients/reproduce.py"
  files:
    - path: findings/code/sdss-dr20-compact-binaries-vlass41-racs-radio-transients/reproduce.py
      label: "Offline stdlib verification of catalog counts, controls, Keplerian mass functions, and 3 GHz luminosities"
    - path: findings/code/sdss-dr20-compact-binaries-vlass41-racs-radio-transients/summary.json
      label: "Machine-readable survey funnel, null/injection controls, visual-audit tallies, and luminosity checks"
    - path: findings/code/sdss-dr20-compact-binaries-vlass41-racs-radio-transients/sdss20_compact_binaries.csv
      label: "Complete 105-row SDSS DR20 catalog (9 Tier-1, 2 Tier-2, 10 controls, 78 catalog rows, 1 Zeeman WD, 5 kills)"
    - path: findings/code/sdss-dr20-compact-binaries-vlass41-racs-radio-transients/vlass4_racs_radio_transients.csv
      label: "Complete 13-row visually audited VLASS Epoch 4.1 & ASKAP RACS radio transient, flare, planet, and kill ledger"
  repo: null
  data_inputs: "Public SDSS-V DR20 (v6_2_1) spAll-lite and BOSS specFull spectra; Gaia DR3/DR4; CADC VLASS Ep1-Ep4.1 Quick Look FITS; CASDA ASKAP RACS-low1/low2 catalogs and HiPS; Legacy Survey DR10; Pan-STARRS1; AllWISE; Milliquas; GLADE+; ALeRCE/ZTF DR24; JPL Horizons."
credit:
  observed_by: "SDSS-V BOSS (APO & LCO), ESA Gaia, NRAO VLASS (VLA), CSIRO ASKAP RACS, DESI Legacy Imaging Surveys, and ZTF"
  measured_by: "Brian Jordan (@bcjordan)"
  found_by: "Brian Jordan (@bcjordan)"
data:
  survey: "SDSS-V DR20 BOSS, VLASS Epoch 4.1 (2025), and ASKAP RACS-low1/low2"
  release: "SDSS DR20 (v6_2_1), CADC VLASS Quick Look Ep1.1-Ep4.1, CASDA RACS-low1/low2, Gaia DR3/DR4"
  usage_rules: "All underlying archive data (SDSS-V DR20, CADC VLASS, CASDA RACS, Legacy Survey DR10, Gaia, ZTF) are publicly released for open community research."
known_check:
  date: "2026-12-22"
  sources:
    - "SIMBAD, AAVSO VSX, Gaia DR3/DR4 NSS & EB tables, Gentile Fusillo et al. (2021) WD catalog, Brown et al. ELM catalog"
    - "AllWISE, Milliquas, NVSS, FIRST, GLADE+, SDSS/Legacy Survey DR10 photo-z, ALeRCE/ZTF DR24, TNS, Skydex ledger, and exact JPL Horizons planet ephemerides"
  result: "9 SDSS DR20 Tier-1 binaries have no published orbital solution; 10 known binaries (6 headline blind recoveries) recovered as positive controls. V07 (J134224.7+204545) has zero optical alerts, prior radio detections, or Skydex entries. V04 independently recovers the late-2025 3 GHz brightening of AT 2023cmt / ZTF18aaowtgn previously reported on Skydex in at-2023cmt-radio-brightening (@JMRLudan, 2026-12-17; classified as Type II SN by Hall et al. 2026). V03 = Neptune (1.78\") and RF01 = Saturn (2.04\") caught and vetoed via JPL Horizons."
reported_to: "not yet"
---

## Plain-language summary
We searched two newly released public sky datasets—SDSS DR20 sub-exposure spectra of compact stars and late-2025 3 GHz radio images from VLASS Epoch 4.1 paired with ASKAP RACS—to uncover fast-orbiting compact binaries and newly brightened radio transients. Direct visual auditing verified nine unpublished compact binaries (including a LISA-band white dwarf swinging 179 km/s in 39 minutes), reclassified a 76 pc magnetic white dwarf whose Zeeman-split lines mimic orbital motion, discovered an optically unseen off-nuclear radio explosion in a faint blue dwarf galaxy, independently recovered late-time radio brightening at AT 2023cmt, and blindly caught Neptune and Saturn as astrometric controls.

## Introduction
Short-period white-dwarf and hot-subdwarf binaries are key progenitors of Type Ia supernovae and mHz gravitational waves, while blind multi-epoch radio surveys uncover delayed relativistic explosions and circumstellar shocks missed by optical alerts. Newly public SDSS-V DR20 (`v6_2_1`) Southern BOSS spectra from Las Campanas Observatory (LCO) and late-2025 VLASS Epoch 4.1 images open fresh discovery space across both domains.

## Methods
From `8,656,670` SDSS DR20 BOSS coadds (`4.90M` APO + `3.76M` LCO), we built a `109,775`-star Gaia compact-star manifest and downloaded `7,491` multi-exposure `specFull` files across `2,668` priority targets. Sub-exposure Balmer/He I cross-correlation RVs (`dRV >= 80 km/s`, `sig >= 6.0 sigma`, `r >= 0.55`) with simultaneous `[O I] 5577/6300 A` sky-line calibration and blue/red arm agreement yielded `0/109` (`0.0%`) false positives on quiet A/F/G controls (median `|dRV| = 11.64 km/s`, `p95 = 60.93 km/s`, median `|dsky| = 0.05 km/s`). In parallel, we compared `2,320` paired high-latitude (`|b| > 20 deg`) VLASS Epoch 4.1 tiles (`277,424` Ep4.1 vs. `208,506` prior peaks; `99/99` synthetic injections recovered across `1.5-7.0 mJy/beam`, typical RMS `0.155 mJy/beam`) with per-tile flux normalization alongside `195,512` RACS-low1 vs. `87,923` RACS-low2 compact sources (`328,426` calibrator pairs), vetting every survivor with 6-epoch VLASS/RACS/Legacy cutouts and exact JPL Horizons ephemerides.

## Results
In SDSS DR20, `105` absorption-line systems passed automated RV cuts (`99` surviving non-killed rows, `91` with `plx_snr >= 3.5`), including `10` known-binary controls (`6` headline blind recoveries such as `WDJ1236-0444`, `J0135-5446`, `CSS 40190`), `9` visually verified unpublished Tier-1 binaries (`6` LCO + `3` APO), and `2` faint Tier-2 LCO WD candidates. Visual inspection reclassified the `76 pc` WD `WDJ055635.5-561006` (`0.79 M_sun`) as a rotating magnetic DA WD (`B ~ 1-2 MG` Zeeman Balmer triplets modulating on `P_rot = 86.0 min`) and killed `5` artifacts (`2` LCO wavelength-solution jumps of `80-250 km/s` caught in the `[O I] 5577 A` inset + `3` low-SNR/sky residuals). In the radio survey (`13` vetted rows), we found the optically unseen off-nuclear blue-dwarf transient `V07` (`J134224.7+204545`), independently recovered the `+2.5 yr` VLASS 4.1 brightening of `AT 2023cmt` (`V04`, previously reported on Skydex in `at-2023cmt-radio-brightening` by `@JMRLudan` and spectroscopically typed as a Type II SN by Hall et al. 2026 after an earlier photometric TDE classification), caught `4` flaring stars led by `GJ 3522` (`RF02`, `30x` RACS fader + `40.73 mJy` VLASS 4.1 superflare) and `4` variable AGN/blazars, blindly recovered **Neptune (`V03`, `1.78"`)** and **Saturn (`RF01`, `2.04"`)**, and killed `1` VLASS sidelobe (`V09`) plus `8` RACS-low1 catalog-omission false risers (`RR01-RR08`).

| Target | Class / Verdict | Key Measurement | Orbit / Luminosity & Forensics |
|---|---|---|---|
| `J060725.3-502400` (LCO) | Tier-1 `0.31 M_sun` ELM WD | `dRV = 179.3 km/s` (`9.0 sigma`) in `38.6 min` | `G = 18.11`, `261 pc`; LISA-band cand `P ~ 24.65 min` (`K_1 = 186 km/s`, `rchi2 = 0.52`) |
| `J153247.9-542631` (LCO) | Tier-1 `sdB` binary | `dRV = 479.8 km/s` (`44.2 sigma`), `2` exp | `G = 15.83`, `max|dSky| = 0.03 km/s`; Gaia DR4 EB `P = 6.803 hr` |
| `J091432.0+045241` (APO) | Tier-1 `sdB` binary | `dRV = 390.7 km/s` (`30.3 sigma`), `12` exp | 4-night orbit `P = 6.38 hr`, `K_1 = 219.9 km/s` (`f(M) = 0.293 M_sun`) |
| `J012750.3-552403` (LCO) | Tier-1 ELM/DA WD binary | `dRV = 331.1 km/s` (`15.1 sigma`), `10` exp | 4-night orbit `P = 6.44 hr`, `K_1 = 159.9 km/s` (`f(M) = 0.114 M_sun`) |
| `WDJ055635.5-561006` (LCO) | Magnetic DA WD (not binary) | `B ~ 1-2 MG` Zeeman triplets (`P_rot = 86 min`) | `76 pc`, `G = 15.44`, `0.79 M_sun`; visual audit caught Zeeman CCF mimic |
| `V07` `J134224.7+204545` | Tier-1 Orphan Radio Transient | Ep1-3/RACS ND -> `1.99 mJy` (`14.2 sigma`) | `2025-10-07`, E edge of blue dwarf (`r = 20.6`, `z_phot ~ 0.13`, `L_nu = 7.3-8.8e29 erg/s/Hz`, `0` ZTF alerts) |
| `V04` `J162027.6+362140` (`AT 2023cmt`) | Independent VLASS Recovery | Ep1-3 ND (`<0.28 mJy`) -> `2.86 mJy` (`19.4 sigma`) | `2025-09-01` (`+2.5 yr`) on quiet spiral (`d_L = 138 Mpc`, `L_nu = 6.5e28-1.81e29`); prior `at-2023cmt-radio-brightening` |
| `RF02` `GJ 3522` (`J085856.8+082820`) | Tier-1 Stellar Superflare | RACS `18.5 -> 0.0`; VLASS `40.73 mJy` (`287 sigma`) | `6.8 pc` triple M-dwarf (`2025-12-31`) with `~3"` proper motion across 2017-2025 |

Complete tables for all 9 Tier-1 binaries, 78 unaudited SDSS catalog rows, 13 vetted radio targets, and all controls/kills are in `sdss20_compact_binaries.csv` and `vlass4_racs_radio_transients.csv`.

## Discussion
Sparse RV-only periods (`J060725.3-502400`, `J081319.8-665203`, `J082910.8-650620`, `J162935.9+003149`) retain sampling aliases, and the 78 unplotted SDSS rows remain unaudited against rare wavecal jumps or Zeeman splitting. Decisive follow-up is high-cadence spectroscopy/photometry of `J060725.3-502400` to lock its LISA-band orbit, plus multi-band `1-15 GHz` VLA/uGMRT radio SEDs and optical host spectroscopy of `V07` (`J134224.7+204545`) and `V04` (`AT 2023cmt`) to measure synchrotron turnover, expansion speed, and exact redshifts.
