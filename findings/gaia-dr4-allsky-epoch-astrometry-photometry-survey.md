---
id: gaia-dr4-allsky-epoch-astrometry-photometry-survey
name: "Gaia DR4 All-Sky Epoch Astrometry (77.3M Stars) & Epoch Photometry (2.75B Stars) Survey: Six Unpublished Dark-Companion Orbits and Three Uncataloged Eclipsing White Dwarfs"
batch_count: 9
short_description: "All-sky Gaia DR4 epoch survey: 6 unpublished dark-companion orbits and 3 uncataloged eclipsing white dwarfs"
subtitle: "2.75B epoch-photometry stars · 77.3M G<16 astrometric stars · 13/13 blind BH controls (P>170 d) · 0/98 joint nulls"
claim: "A complete all-sky exploitation of the Gaia DR4 bulk epoch archive—spanning 2,751,275,248 epoch-photometry sources across 33,470/33,470 files (including 1,197,281 compact stars) cross-confirmed with ZTF DR24 photometry and 77,326,234 G < 16 epoch-astrometry sources across 12,435/12,435 files—recovers 13/15 confirmed G < 16 Gaia DR4 black holes with P >= 90 d (13/13 = 100% for P > 170 d; 12/12 outside the 170-205 d scan-alias band), blindly rediscovers unmodeled OpenOrbit BH 32 (Ceratosaurus) to 0.03% in period, recovers 5 known ultra-short-period eclipsing white dwarfs missed by Gaia DR4 ECL with 0/98 joint time-shuffled false positives, identifies 6 visually verified unpublished dark-companion orbits led by metal-poor primary Gaia DR4 4574055683941436288 (DESI DR1 [Fe/H] = -1.70, RV = -131.4 ± 0.7 km/s; M2 = 4.52 Msun for M1 = 0.75 Msun, or 4.52-4.78 Msun for M1 = 0.75-0.95 Msun; Cetin-2026 floor >= 2.26 Msun over ~55% phase coverage), and identifies 3 uncataloged ultra-narrow eclipsing white dwarfs (1563542510072616576, 463721468557060096, 3677432671933683200) plus narrow-eclipse confirmation on Gaia DR4 4409006786607484672 at the 2.047 hr (0.08530146 d) period previously cataloged by Jocelyn Legault (@joce, PR 2340)."
claim_type: archival survey
status: verified
kind: archival-survey
uat:
  - Astrometric binary stars
  - Stellar mass black holes
  - White dwarf stars
  - Eclipsing binary stars
  - Compact binary stars
moving: false
discoverer: "Brian Jordan (@bcjordan)"
discovered_date: "2026-12-22"
viewer: figure
images:
  figure: findings/assets/gaia-dr4-allsky-epoch-astrometry-photometry-survey/survey_overview_hrd_controls.webp
  figure_caption: "Blind recovery of confirmed G < 16 Gaia DR4 black holes (13/15; 13/13 for P > 170 d plus OpenOrbit BH 32) and Gaia DR4 color-magnitude diagram of both survey arms"
  crosshair: false
  cutout_label: "Gaia DR4 all-sky epoch astrometry and epoch photometry survey overview"
  scale_label: "2.75B epoch-photometry stars · 77.3M G < 16 epoch-astrometry stars"
  cutouts:
    - src: findings/assets/gaia-dr4-allsky-epoch-astrometry-photometry-survey/survey_overview_hrd_controls.webp
      label: "Blind G < 16 Gaia DR4 black hole recovery (13/15; 13/13 for P > 170 d) and all-sky Gaia DR4 CMD"
    - src: findings/assets/gaia-dr4-allsky-epoch-astrometry-photometry-survey/dark_companion_4574055683941436288.webp
      label: "Gaia DR4 4574055683941436288: DESI DR1 metal-poor primary ([Fe/H] = -1.70, RV = -131.4 km/s) with M2 = 4.52 Msun (floor >= 2.26 Msun, ~55% phase)"
    - src: findings/assets/gaia-dr4-allsky-epoch-astrometry-photometry-survey/dark_companion_3438146029397802368.webp
      label: "Gaia DR4 3438146029397802368: closed circular K-giant orbit (P = 939.6 d, 2.2 orbits, e = 0.04)"
    - src: findings/assets/gaia-dr4-allsky-epoch-astrometry-photometry-survey/dark_companion_5910684308584493056.webp
      label: "Gaia DR4 5910684308584493056: closed elliptical subgiant orbit (P = 1,455.3 d, 1.4 orbits, e = 0.42)"
    - src: findings/assets/gaia-dr4-allsky-epoch-astrometry-photometry-survey/dark_companion_5446330728209366528.webp
      label: "Gaia DR4 5446330728209366528: bright (G = 12.55) F-subgiant partial orbit (P = 4,469 d, e = 0.28)"
    - src: findings/assets/gaia-dr4-allsky-epoch-astrometry-photometry-survey/dark_companion_1988736232207535360.webp
      label: "Gaia DR4 1988736232207535360: bright (G = 9.14) supergiant closed orbit (luminous-companion caveat)"
    - src: findings/assets/gaia-dr4-allsky-epoch-astrometry-photometry-survey/dark_companion_5865315748741603712.webp
      label: "Gaia DR4 5865315748741603712: F-supergiant wide orbit (P = 4,267 d, e = 0.50; luminous-companion caveat)"
    - src: findings/assets/gaia-dr4-allsky-epoch-astrometry-photometry-survey/blind_recovery_openorbit_bh32.webp
      label: "Blind rediscovery of unmodeled OpenOrbit BH 32 (Ceratosaurus, Gaia DR4 1960994248163670912) to 0.03% in period"
    - src: findings/assets/gaia-dr4-allsky-epoch-astrometry-photometry-survey/eclipsing_wd_4409006786607484672.webp
      label: "Gaia DR4 4409006786607484672 (WDJ161752.97+015840.92): corrected 2.047 hr fold (prior period: J. Legault, PR 2340), single ~5 min eclipse + chromatic reflection (WD+BD/dM)"
    - src: findings/assets/gaia-dr4-allsky-epoch-astrometry-photometry-survey/eclipsing_wd_1563542510072616576.webp
      label: "Gaia DR4 1563542510072616576: isolated WD+dM with 16.0 min 93% ZTF g flat-bottomed total eclipse (P = 11.91 hr)"
    - src: findings/assets/gaia-dr4-allsky-epoch-astrometry-photometry-survey/eclipsing_wd_463721468557060096.webp
      label: "Gaia DR4 463721468557060096: post-common-envelope WD+dM with 8.8 min 85% total eclipse and reflection hump (P = 2.48 hr)"
    - src: findings/assets/gaia-dr4-allsky-epoch-astrometry-photometry-survey/eclipsing_wd_3677432671933683200.webp
      label: "Gaia DR4 3677432671933683200: isolated eclipsing WD flagged NON_VARIABLE by Gaia DR4 (P = 4.90 hr, 9.6 min eclipse)"
    - src: findings/assets/gaia-dr4-allsky-epoch-astrometry-photometry-survey/eclipsing_field_period_corrections.webp
      label: "Period-corrected field eclipsing binaries Gaia DR4 2031188307506843008 (2.2236 d) and LZ Lyr (1.6112 d)"
coords: null
summary_rows:
  - label: Archive scope
    value: "2.75B photometry · 77.3M astrometry"
    dim: "33,470/33,470 EpochPhotometry + 12,435/12,435 EpochAstrometryGoldenSample + 2,813/2,813 GaiaSource files (0 errors)"
  - label: Astrometry controls
    value: "13/15 G<16 BHs (13/13 for P > 170 d)"
    dim: "12/12 outside 170-205 d scan-alias band + blind rediscovery of unmodeled OpenOrbit BH 32 (0.03% period error)"
  - label: Photometry controls
    value: "5 known eclipsing WDs · 0/98 nulls"
    dim: "All 5 missed by Gaia DR4 ECL (recovered to 0.6-4 ppm); 0/98 joint Gaia+ZTF shuffled-time false positives"
  - label: Unpublished orbits
    value: "6 dark-companion orbits (4 primary)"
    dim: "Led by DESI DR1 metal-poor star Gaia DR4 4574055683941436288 ([Fe/H] = -1.70, M2 = 4.52 Msun for M1 = 0.75 Msun, floor >= 2.26 Msun)"
  - label: Eclipsing WDs
    value: "3 uncataloged WDs + 1 prior-P eclipse + 2 fixes"
    dim: "3 uncataloged (1563542510072616576, 463721468557060096, 3677432671933683200); 4409006786607484672 period (2.047 hr) credited to J. Legault (PR 2340)"
known_check:
  date: "2026-12-22"
  sources:
    - "ESA Gaia DR4 (bh_two_body_orbit, nss_two_body_orbit, nss_two_body_orbit_supp, nss_acceleration_astro, vari_eclipsing_binary)"
    - "OpenOrbit / blackholeatlas.org (Dec 2026 catalog)"
    - "AAVSO VSX"
    - "SIMBAD / 2MASS / AllWISE / DESI DR1 MWS"
    - "Skydex repository archive (PR 2340)"
  result: "All 6 dark-companion orbits have zero matches in Gaia DR4 orbital tables, Gaia DR4 vari_eclipsing_binary, OpenOrbit, and blackholeatlas.org; Gaia DR4 4574055683941436288 has a public DESI DR1 MWS spectrum (TARGETID 2305843043292433439, 2022-06-14) establishing it as a metal-poor primary ([Fe/H] = -1.70, RV = -131.4 ± 0.7 km/s). Three eclipsing white dwarfs (1563542510072616576, 463721468557060096, 3677432671933683200) are absent from Gaia DR4 ECL, AAVSO VSX, and prior Skydex entries (1563542510072616576 was previously only a DESI spectroscopic WD+MS candidate with no known eclipse or period). Gaia DR4 4409006786607484672 (WDJ161752.97+015840.92) was previously cataloged at its true 2.047 hr (0.08530153 d) period with heated-companion variability by Jocelyn Legault (@joce, PR 2340, 2026-12-19) and is not claimed as uncataloged."
reproduce:
  command: "python3 findings/code/gaia-dr4-allsky-epoch-astrometry-photometry-survey/reproduce.py"
  data_inputs:
    - "ESA Gaia DR4 bulk Parquet archive (GaiaSource, EpochPhotometry, EpochAstrometryGoldenSample)"
    - "ZTF DR24 Enhanced HATS light-curve archive (g/r/i photometry)"
    - "ESA Gaia DR4 TAP, DESI DR1 MWS (NOIRLab Data Lab), 2MASS, AllWISE, SIMBAD, and AAVSO VSX"
  files:
    - findings/code/gaia-dr4-allsky-epoch-astrometry-photometry-survey/reproduce.py
    - findings/code/gaia-dr4-allsky-epoch-astrometry-photometry-survey/survey_summary.json
    - findings/code/gaia-dr4-allsky-epoch-astrometry-photometry-survey/verified_dark_companions.csv
    - findings/code/gaia-dr4-allsky-epoch-astrometry-photometry-survey/verified_eclipsing_binaries.csv
    - findings/code/gaia-dr4-allsky-epoch-astrometry-photometry-survey/blind_bh_controls.csv
---

## Survey Scope & Calibration

We swept the complete **Gaia DR4** bulk epoch Parquet archive with zero file errors across two discovery arms:

- **Epoch Astrometry (`77,326,234` `G < 16` stars; `12,435/12,435` files; `70,858,395` clean):** Nine-parameter Keplerian orbit fitting to along-scan transit residuals gated by a static `2ψ + 3ψ` scan-angle harmonic veto (`1,194,869` static blends rejected), leave-one/leave-two-transit-out jackknifes (`JK1 >= 69`, `JK2 >= 50`), eccentricity-marginalized Çetin (2026) mass-floor profiling (`e <= 0.85`), DESI DR1 / 2MASS / AllWISE checks, and visual inspection.
- **Epoch Photometry + ZTF DR24 (`2,751,275,248` stars; `33,470/33,470` files; `1,197,281` compact stars from `2,813/2,813` `GaiaSource` files):** Full-sky narrow-dip screening of white dwarfs, hot subdwarfs, and blind-field stars, confirmed against ZTF DR24 `g/r/i` light curves (`3,095` non-`ECL` priority targets, `1,976` ZTF-matched across `1,320` pixels) using a distinct-night (`|Δt| >= 0.6 d`) joint phase-folding sieve.

**Blind Controls & Nulls:** In our `P >= 90 d` astrometric search window, we blindly recovered **`13/15` (`86.7%`)** confirmed `G < 16` Gaia DR4 black holes—**`13/13` (`100%`)** for `P > 170 d` (`12/12` outside the `[170, 205] d` scan-alias band, missing only short-period edge systems `Gaia-BH11` at `164.1 d` and `Gaia-BH22` at `104.2 d`)—and blindly rediscovered unmodeled **`OpenOrbit BH 32` ("Ceratosaurus", `1960994248163670912`)** to `0.03%` in period (`684.7` vs `684.5 d`) and `0.006` in eccentricity. Shuffled-residual trials (`0/200` pilot FPs; `53/123,681` pre-jackknife outliers) verified the `JK1/JK2` filter. In photometry, **`0/98` (`0.0%`)** joint Gaia+ZTF shuffled-time nulls passed (`max SNR = 25.1`), while **5 known eclipsing WDs** missed by Gaia DR4 `ECL` (`CSS06653`, `MGAB-V3778`, `MGAB-V1134`, `PMID-V6`, `MGAB-V3783`) were blindly recovered to `0.6–4 ppm`.

## Unpublished Astrometric Dark-Companion Orbits

From `3,361` TAP-enriched survivors (`1,766` unmodeled, `117` acceleration-only), vetting yielded **6 unpublished dark-companion orbits** (explicitly demoting **4** high-SNR acceleration-only candidates whose `e = 0.85` fits were driven by single edge transits):

| Gaia DR4 `source_id` | Host (`G` / `M_G,0`) | NSS | `P_opt` (d) / `e` | `a_0` / `π` (mas) | `M_1` / `M_2` / Floor (`M_☉`) | `Δχ²` / `JK2` / `s_orb` | RV (`km/s`) & Notes |
|---|---|---|---:|---:|---|---:|---|
| **`4574055683941436288`** | Metal-poor G (`15.76`/`5.33`) | Accel | `3489.8`/`0.35` | `5.94`/`0.883` | `0.75` / `4.52` (`4.52–4.78`) / `>=2.26` | `10130`/`8882`/`1.00` | DESI DR1 `-131.4±0.7` (`[Fe/H]=-1.70`, `[α/Fe]=+0.37`); no Gaia RV; `~55%` phase |
| **`3438146029397802368`** | K-giant (`14.61`/`-0.61`) | None | `939.6`/`0.04` | `0.43`/`0.153` | `1.20` / `6.30` / `2.89–4.02` | `704`/`602`/`1.00` | `+27.3±5.0` (`N=17`); `2.2` orbits |
| **`5910684308584493056`** | Subgiant (`15.53`/`1.70`) | None | `1455.3`/`0.42` | `0.62`/`0.186` | `1.12` / `4.32` / `2.40` | `917`/`778`/`1.00` | `+0.6±6.3` (`N=27`); `1.4` orbits |
| **`5446330728209366528`** | F-subgiant (`12.55`/`1.97`) | Accel | `4469.1`/`0.28` | `7.42`/`0.846` | `1.58` / `5.31–6.85` / `1.62–2.05` | `5558`/`4290`/`1.00` | `-0.8±1.6` (`N=50`); `(G-K)_0=0.90` |
| `1988736232207535360` | Y-SG (`9.14`/`-5.44`) | None | `2043.1`/`0.31` | `0.60`/`0.140` | `2.50` / `5.44` / `4.07` | `1963`/`1492`/`1.00` | `-70.8±2.9` (luminous-companion caveat) |
| `5865315748741603712` | F-SG (`13.29`/`-4.98`) | None | `4266.7`/`0.50` | `1.30`/`0.130` | `2.50` / `10.89` / `6.13` | `3636`/`3276`/`1.00` | `-58.5±3.3` (luminous-companion caveat) |
| *`1960994248163670912`* | *OpenOrbit BH 32 (ctrl)* | *None* | *`684.7`/`0.61`* | *`1.47`/`0.430`* | *`0.93` / `13.11` / `9.63`* | *`3002`/`3061`/`1.06`* | *Blind rediscovery (`0.03%` P err)* |

**DESI DR1 Spectroscopy & Caveats for `Gaia DR4 4574055683941436288`:** Public **DESI DR1 Milky Way Survey** spectroscopy (`TARGETID 2305843043292433439`, observed `2022-06-14`, `MJD = 59744.29`, `snr_med = 43.9`, `rvs_warn = 0`) reveals that **`Gaia DR4 4574055683941436288`** (`2MASS 17194583+2642480`, `b = +31.0°`, `1.13 kpc`, `N = 110` transits, `0` neighbors `<4"`, `(G-K)_0 = 1.46`, `W1-W2 = -0.08`) is **not** a solar-type G-dwarf, but an old, metal-poor, `α`-enhanced star: `RV = -131.4 ± 0.7 km/s`, `[Fe/H] = -1.70 ± 0.03`, `[α/Fe] = +0.37 ± 0.02`, `T_eff = 5,768 ± 20 K`, `log g = 4.41 ± 0.06`. Lowering the primary mass estimate from `0.95` to `0.75 M_☉` yields a fitted-orbit companion mass of **`M_2 = 4.52 M_☉`** (`4.52–4.78 M_☉` across `M_1 = 0.75–0.95 M_☉`, from `a_1 = 6.72 AU` and `f_M = 3.33 M_☉`) and lowers the conservative Çetin (2026) companion mass floor (`f_M,cons = 1.28 M_☉` at `P = 2,750 d`) from `2.45` to **`>= 2.26 M_☉`**—still well above single-star or white-dwarf expectations and consistent with the over-representation of metal-poor primaries among wide compact-object binary candidates (analogous to Gaia BH3 and wide neutron-star candidates). Because Gaia DR4 spans `1,911.4 d` (`~55%` of the fitted `3,489.8 d` period), the orbital period and companion mass remain open-orbit estimates. The fitted orbit predicts an RV semi-amplitude `K_1 ~ 22.4 sin(i) km/s` (peak-to-peak `~44.7 sin(i) km/s`), so a single new spectroscopic epoch compared against the `2022-06-14` DESI DR1 velocity provides a direct, decisive test. Radial-velocity monitoring is likewise required for the giant, subgiant, and supergiant systems, where hierarchical inner binaries or luminous companions remain viable until excluded spectroscopically. None of the 6 unpublished dark-companion systems appear in `gaiadr4.vari_eclipsing_binary`.

## Eclipsing White Dwarfs & Period Corrections

Joint Gaia DR4 + ZTF DR24 confirmation identified **3 uncataloged eclipsing white dwarfs** absent from Gaia DR4 `ECL`, AAVSO VSX, and prior Skydex entries, **1 prior-period eclipsing white dwarf** (`4409006786607484672`, whose `2.047 hr` period and heated-companion variability were previously cataloged by Jocelyn Legault, `@joce`, PR 2340), **2 period-corrected field eclipsers**, **5 known WD recoveries**, and **3 visually demoted aperiodic/alias dippers**:

| Gaia DR4 `source_id` | Class (`G` / `M_G` / `BP-RP`) | Gaia Var | `P` (d) / (hr) | Width | SNR | Depth (`G`/ZTF) | Status & Key Features |
|---|---|---|---:|---:|---:|---|---|
| **`1563542510072616576`** | Isolated WD+dM (`18.22`/`10.69`/`+0.94`) | `VAR/None` | `0.496440` (`11.91h`) | `16.0m` | `96.6` | `66%`/`59%`(`93% g`) | Uncataloged eclipser; flat-bottomed total eclipse; prior DESI WD+MS |
| **`463721468557060096`** | Post-CE WD+dM (`18.97`/`11.00`/`+0.77`) | `VAR/None` | `0.103508` (`2.48h`) | `8.8m` | `44.0` | `55%`/`80%`(`85%`pk) | Uncataloged eclipser; flat-bottomed total eclipse + reflection hump |
| **`3677432671933683200`** | Isolated WD (`18.98`/`11.01`/`+0.74`) | `NON_VAR` | `0.204265` (`4.90h`) | `9.6m` | `21.6` | `49%`/`44%`(`85%`pk) | Uncataloged eclipser; flagged `NON_VARIABLE` by Gaia; 0 nbrs `<4"` |
| `4409006786607484672` | Hot Blue WD+BD/dM (`18.96`/`9.16`/`-0.26`) | `VAR/None` | `0.08530146` (`2.05h`) | `~5.0m` | `21.7` | `81%`(`91%`pk)/`46%` | **Prior period: J. Legault (`@joce`, PR 2340)**; single narrow eclipse + chromatic reflection |
| `2031188307506843008` | Field EB (`15.47`/`3.25`/`+0.97`) | `VAR/None` | `2.223598` (`53.37h`) | `123m` | `172.5` | `81%`/`83%` | Corrects `1.00289 d` VSX neighbor alias |
| `2091036546397711616` | Field EB `LZ Lyr` (`12.89`/`2.30`/`+0.59`) | `VAR/S` | `1.611195` (`38.67h`) | `145m` | `129.6` | `58%`/`43%` | Corrects Gaia `VARIABLE/S` and VSX `2 d` |

**Note on `Gaia DR4 4409006786607484672` (`WDJ161752.97+015840.92`):** Multi-band refolding of ZTF DR24 (`zg`, `zr`, `zi`) and Gaia DR4 (`G`, `BP`, `RP`) photometry establishes the true orbital period as **`P = 0.08530146 d = 122.8341 min (2.047 hr)`**, with zero residual harmonic power at the previously published `4.09 hr` double-period alias (`Gaia G`: `cos = 0.001 ± 0.002`, `sin = 0.001 ± 0.002`; `ZTF zg`: `cos = -0.000 ± 0.004`; `ZTF zr`: `cos = 0.006 ± 0.005`; `ZTF zi`: `cos = 0.016 ± 0.013`). At `2.047 hr`, `13` of `15` faint (`<0.7 F_med`) measurements fall within `±3 min` of a single eclipse (`FWHM ~ 4.5–5.5 min`), accompanied by a strongly color-dependent sinusoidal brightening peaking opposite eclipse (`cos1 = -0.030 ± 0.005` in `zg`, `-0.085 ± 0.005` in `zr`, `-0.114 ± 0.014` in `zi`, `-0.065 ± 0.002` in `Gaia G`). For assumed component masses `(0.45, 0.05)` to `(0.60, 0.08) M_☉` (`a = 0.647–0.717 R_☉`), the eclipse duration implies a companion radius **`R_2 >= 0.074–0.101 R_☉`** (`~0.08–0.10 R_☉` for `FWHM = 5.0 min`), consistent with an **irradiated brown dwarf or very low-mass M-dwarf** rather than a double white dwarf (spectroscopy is needed for definitive classification). Full priority for the `2.047 hr` orbital period and heated-companion variability belongs to **Jocelyn Legault (`@joce`)**, who cataloged `WDJ161752.97+015840.92` at `P = 0.08530153 d` in `findings/followups/white-dwarf-periodic-candidates-gaia-dr4-ztf-tess/fainter-batch-g18-19.md` (PR 2340, `2026-12-19`); our entry only confirms the narrow eclipse at that period.

Full tables and automated checks are packaged in `findings/code/gaia-dr4-allsky-epoch-astrometry-photometry-survey/`.

## Corrections
- 2026-12-22: Erratum to PR 2976 following independent multi-band and spectroscopic verification:
  1. **`Gaia DR4 4409006786607484672` (`WDJ161752.97+015840.92`) — factor-of-2 period alias corrected, double-WD claim withdrawn, and prior cataloging credited:** The initial PR 2976 entry folded this star at twice its true period (`4.09 hr`), mistaking a single eclipse and chromatic reflection wave for a `91%` primary + `52%` secondary double-white-dwarf eclipse (unphysical `143%` combined depth) + `10%` ellipsoidal modulation. Multi-band refolding (`ZTF zg/zr/zi` + `Gaia G/BP/RP`) proves `P = 0.08530146 d = 122.8341 min (2.047 hr)` with zero `4.09 hr` residual power (`Gaia G cos = 0.001 ± 0.002`), strong red-rising reflection opposite eclipse (`zg: -0.030±0.005`, `zr: -0.085±0.005`, `zi: -0.114±0.014`), and `R_2 >= 0.08–0.10 R_☉`, indicating an irradiated brown dwarf or very low-mass M-dwarf companion rather than a double white dwarf. We remove all "uncataloged" and "double white dwarf" claims for this star, update the uncataloged eclipsing-WD count from `4` to `3` (`batch_count` from `10` to `9`), replace `eclipsing_dwd_4409006786607484672.webp` with the `2.047 hr` multi-band fold `eclipsing_wd_4409006786607484672.webp`, and credit **Jocelyn Legault (`@joce`)** for prior cataloging of the `2.047 hr` period (`0.08530153 d`, heated-companion candidate) in `macrogrants/skydex` PR 2340 (`2026-12-19`).
  2. **`Gaia DR4 4574055683941436288` (`2MASS 17194583+2642480`) — DESI DR1 metal-poor primary spectrum and orbital mass consistency:** Updated from "solar-type G-dwarf" with "noRV" to a metal-poor primary based on its public DESI DR1 MWS spectrum (`TARGETID 2305843043292433439`, `2022-06-14`: `RV = -131.4 ± 0.7 km/s`, `[Fe/H] = -1.70 ± 0.03`, `[α/Fe] = +0.37 ± 0.02`, `T_eff = 5,768 ± 20 K`, `log g = 4.41 ± 0.06`). Updated the primary mass reference to `M_1 = 0.75 M_☉`, lowered the conservative Çetin (2026) companion mass floor from `>= 2.45` to `>= 2.26 M_☉`, corrected the fitted-orbit companion mass from the inconsistent `4.04 M_☉` to **`4.52 M_☉`** (`4.52–4.78 M_☉` for `M_1 = 0.75–0.95 M_☉`), noted the `~55%` orbital phase coverage (`1,911.4 / 3,489.8 d`) and predicted `~44.7 sin(i) km/s` peak-to-peak RV swing, and updated `dark_companion_4574055683941436288.webp` and `survey_overview_hrd_controls.webp`.
