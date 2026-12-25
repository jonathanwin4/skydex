---
id: ztf-dr24-galactic-plane-344m-bh-microlensing-binaries
name: "ZTF DR24 Galactic-Plane 343.67-Million-Star Survey (2.42B Star-Years): Long-Timescale Dark-BH Microlensing, Ultrashort Compact Binaries, and Vanishing-Star Bounds"
batch_count: 9
short_description: "343.67M-star ZTF DR24 plane sweep finds 5 new long-tE microlenses, 4 ultrashort systems, and a 2.42B star-yr bound"
subtitle: "343,665,867 clean stars (2.422B star-years) · 3,600/3,600 Galactic-plane partitions · 0/54,000 null FP · 9 newly characterized objects + 4 blind rediscoveries"
claim: "A calibrated multi-channel search of 343,665,867 clean multi-band stars (2.4216 billion star-years; 1,683,060 blue stars with g - r < 0.35) across 100% (3,600/3,600) of dense northern Galactic-plane (|b| <= 7.27 deg) ZTF DR24 HATS partitions—verified at 0.0000% shuffled null false-positive rate (0/54,000 trials), 0% high-proper-motion leak-through (0/30), 89.0% BH-microlensing / 98.44% compact-binary / 53.0% vanishing-star synthetic recovery, and 9/12 blind real controls—reports 9 newly classified archival discoveries: 5 unpublished long-timescale (t_E = 105.8-185.1 d) isolated dark-lens microlensing candidates (including G = 15.75 outer-Disk ZTF21acnfrae for Gaia DR5 astrometric lensing and May 2025 event ZTF24abydjdi / AT2024aifw), 2 coherent ultrashort compact binary / hot subdwarf candidates (7.86 and 7.95 min), and 2 drifting ultrashort pulsators (8.54 min BLAP correcting Gaia DR4's 23.73 min alias, plus 10.66 min sdBV), alongside independent blind recoveries of OGLE-2023-DG-0001 and three prior Skydex targets (ZTF J0136+6047, WDJ202252.04+374419.77, Gaia DR4 3112602038233556736) and a 95% CL upper limit of <2.3e-9 star^-1 yr^-1 on additional permanent disappearances."
claim_type: archival survey
status: verified
kind: archival-survey
uat:
  - Gravitational microlensing
  - Stellar mass black holes
  - Compact binary stars
  - Time domain astronomy
moving: false
discoverer: "Brian Jordan (@bcjordan)"
discovered_date: "2026-12-22"
viewer: figure
images:
  figure: findings/assets/ztf-dr24-galactic-plane-344m-bh-microlensing-binaries/fig1_microlensing_bh_gallery.webp
  figure_caption: "Six visually verified long-timescale (t_E = 105.8-185.1 d) Galactic-plane ZTF DR24 microlensing events (5 newly classified dark-lens candidates plus blind validation OGLE-2023-DG-0001), all with pristine pre-event Gaia DR4 astrometry (RUWE <= 1.10)."
  crosshair: false
  cutout_label: "Galactic-plane ZTF DR24 long-timescale microlensing, ultrashort compact binaries, and 2.42B star-year calibration"
  scale_label: "343,665,867 clean stars · 2.422B star-years · |b| <= 7.27 deg"
  cutouts:
    - src: findings/assets/ztf-dr24-galactic-plane-344m-bh-microlensing-binaries/fig1_microlensing_bh_gallery.webp
      label: "Six visually verified long-timescale (t_E = 106-185 d) Galactic-plane microlensing light curves and PSPL/parallax models"
    - src: findings/assets/ztf-dr24-galactic-plane-344m-bh-microlensing-binaries/fig2_ultrashort_compact_binaries.webp
      label: "Ultrashort (7.86-50.50 min) compact binaries and pulsators: 2-cycle g+r phase folds and 2018-2022 vs 2022-2026 stability"
    - src: findings/assets/ztf-dr24-galactic-plane-344m-bh-microlensing-binaries/fig3_vanishing_star_and_calibration.webp
      label: "ZTF J0136+6047 permanent fade, zero-FP calibration gates, 3,600-partition Galactic footprint, and Gaia DR4/DR5 lensing coverage"
coords: null
summary_rows:
  - label: Survey scale
    value: "343,665,867 stars · 2.422B star-years"
    dim: "3,600/3,600 Galactic-plane ZTF DR24 HATS partitions (|b| <= 7.27 deg); 1,683,060 blue stars (g - r < 0.35)"
  - label: Calibration gates
    value: "0/54,000 null FP · 0/30 high-PM leak"
    dim: "89.0% BH lens, 98.44% DWD, 53.0% vanish synthetic recovery; 9/12 blind real controls"
  - label: Long-tE microlensing
    value: "5 new (106-185 d) + OGLE-2023-DG-0001"
    dim: "Active AT2024aifw (178.8 d), G=15.75 ZTF21acnfrae (185.1 d), A_max=6.3x ZTF21aapwdxb; DR4 RUWE <= 1.10"
  - label: Ultrashort binaries
    value: "2 new coherent + 2 drifting pulsators"
    dim: "7.95m CV/compact & 7.86m sdB; 8.54m BLAP fixes DR4 23.7m alias; +2 prior Skydex rediscoveries"
  - label: Vanishing-star bound
    value: "< 2.3e-9 star^-1 yr^-1 (95% CL, N=0 new)"
    dim: "1.283B eff. star-yr; blind rediscovery of ZTF J0136+6047 (+3.02 mag, PM=1.81 mas/yr); 11 artifacts rejected"
credit:
  observed_by: "Zwicky Transient Facility (ZTF DR24 Enhanced HATS Public Archive via IRSA/IPAC); ESA Gaia DR4; Pan-STARRS1; OGLE-IV"
  catalogs: "ESA Gaia DR4 TAP; Culpan et al. (2022) / Geier et al. (2022) hot subdwarfs; Gentile Fusillo et al. (2021) WDs; Chen et al. (2020) ZTF variables"
  analyzed_by: "Brian Jordan (@bcjordan)"
data:
  survey: "ZTF DR24 Enhanced HATS Parquet Collection"
  release: "s3://ipac-irsa-ztf/ztf/enhanced/dr24/lc/hats/ (2018-2026 g/r/i photometry; 3,600 Galactic-plane partitions)"
  usage_rules: "All inputs are public non-embargoed archive products (IRSA ZTF DR24 HATS, ESA Gaia DR4, Pan-STARRS1, OGLE-IV EWS, VizieR, ALeRCE)."
known_check:
  date: "2026-12-22"
  sources:
    - "ESA Gaia DR4 TAP (gaia_source, vari_classifier_result, vari_short_timescale, nss_two_body_orbit, nss_acceleration_astro)"
    - "Gaia Photometric Science Alerts (27,075 alerts) and Gaia DR3 vari_microlensing"
    - "OGLE-IV Early Warning System (2022-2025, 4,622 events)"
    - "ALeRCE ZTF alert stream and TNS public object reports"
    - "AAVSO VSX, VizieR (Chen+2020, Burdge+2020, Medford+2023, Rodriguez+2022, Culpan/Geier+2022, Gentile Fusillo+2021, Ritter-Kolb), and arXiv"
    - "Full Skydex repository audit (identifier and coordinate cross-match across all existing findings)"
  result: "Zero prior Skydex or microlensing/period publications for all 9 newly claimed targets (AT2024aifw is an unclassified TNS report; 4318928785464684928 corrects Gaia DR4 vari_short_timescale's 23.73-min alias). Explicitly credits blind external validation OGLE-2023-DG-0001, prior Skydex rediscoveries ZTF J0136+6047 & WDJ202252.04+374419.77 (ztf-dr24-hats-30m-compact-stars-survey) and Gaia DR4 3112602038233556736 (gaia-dr4-3112602038233556736, @nnnvs), and excludes ZTFJ224830.62+561202.7 as a cadence alias of its known 0.399331 d period (Chen+2020; hot-subdwarf-binary-candidates-gaia-dr4-ztf, @joce)."
reported_to: "not yet"
reproduce:
  command: "python3 findings/code/ztf-dr24-galactic-plane-344m-bh-microlensing-binaries/reproduce.py"
  files:
    - path: findings/code/ztf-dr24-galactic-plane-344m-bh-microlensing-binaries/reproduce.py
      label: Stdlib-only deterministic verifier for sweep scale, calibration gates, coordinates, PSPL models, and Poisson bounds
    - path: findings/code/ztf-dr24-galactic-plane-344m-bh-microlensing-binaries/microlensing_candidates.csv
      label: All 6 visually verified long-timescale (106-185 d) Galactic-plane microlensing events and Gaia DR4 astrometry
    - path: findings/code/ztf-dr24-galactic-plane-344m-bh-microlensing-binaries/ultrashort_binaries_and_pulsators.csv
      label: New ultrashort binaries/pulsators, blind Skydex rediscoveries, and the broadband-rejected 9.58-hr alias
    - path: findings/code/ztf-dr24-galactic-plane-344m-bh-microlensing-binaries/survey_calibration_and_bounds.json
      label: Complete 3,600-partition sweep telemetry, calibration gates, 12 blind controls, artifact audit, and rate bounds
  repo: null
  data_inputs: "Public ZTF DR24 Enhanced HATS archive (3,600 Galactic-plane partitions), ESA Gaia DR4 TAP, Pan-STARRS1 RGB cutouts, OGLE-IV EWS, and ALeRCE."
---

## Plain-language summary

We swept 343.67 million stars across the dense northern Milky Way plane in 8 years of Zwicky Transient Facility (ZTF DR24) light curves—2.42 billion star-years of monitoring—searching simultaneously for long-duration dark-lens microlensing, sub-hour compact binaries, and permanently vanishing stars. After zero-false-positive null calibration, broadband alias vetting, and visual inspection of every finalist, we report five newly classified long-timescale (`106–185 d`) microlensing candidates, four newly characterized ultrashort (`7.86–10.66 min`) compact binaries and pulsators, four blind recoveries of prior targets, and a tight empirical bound on permanently fading stars.

## Introduction

Isolated stellar-mass black holes produce long-timescale (`t_E ≳ 100 d`) microlensing events with measurable annual parallax and sub-milliarcsecond astrometric deflections, while LISA-band compact binaries (`P < 60 min`) and failed-supernova-like permanent disappearances require hundreds of millions of stars paired with strict proper-motion and alias controls. Expanding our 30.24M-star ZTF DR24 search (`ztf-dr24-hats-30m-compact-stars-survey`) by `11.4×`, we surveyed all `3,600` dense northern Galactic-plane (`|b| ≤ 7.27°`) ZTF DR24 HATS partitions.

## Methods

We streamed `3,713.7 GB` across `3,600/3,600` Galactic-plane partitions (`0` errors; `1,630,193,595` raw rows → `343,665,867` clean multi-band stars, `2.4216 billion` star-years) through three concurrent GPU channels: (1) symmetric achromatic Paczyński microlensing (`t_E = 40–300 d`) with flatness and flare-asymmetry cuts; (2) permanent step-fade detection gated by a two-stage Gaia proper-motion veto (`PM < 30 mas/yr`); and (3) coherent plus 4-chunk semi-coherent periodograms (`13–480 c/d`) on `1,683,060` blue stars (`g - r < 0.35`), verified by FP64 `P` vs `2P` odd/even BIC, multi-band reflection, half-baseline (`2018–2022` vs `2022–2026`) coherence (`H12`), and broadband `0.05–260 c/d` alias checks.

All five calibration gates passed on `40` dense partitions (`4,009,605` stars): `0.0000%` time-shuffled null FP (`0/54,000` trials: `0/25,000` microlensing, `0/25,000` vanishing, `0/4,000` ultrashort), `0.0%` (`0/30`) high-PM leak (`PM = 35–1,491 mas/yr`), synthetic recovery of `89.0%` (`178/200`, median `|Δt_E|/t_E = 0.14`) for BH microlensing (`80–200 d`), `98.44%` (`63/64`; `85.71%` exact `P`) for DWDs (`3.5–55 min`), and `53.0%` (`53/100`) for `≥ 2 mag` fades, plus `9/12` blind real controls (`ZTF19aainwvb`, `ZTF19aabbuqn`, `ZTF J0136+6047`, high-PM veto `ZTF J1348+2334`, `ZTF J1539+5027`, `ZTF J1901+5309`, `ZTF J2130+4420`, `ZTF J2055+4651`, `ZTF J2008+4449`; faint `ZTF18ablrdcc`, `ZTF J2243+5242`, and symmetry-cut `ZTF J1901+2236` missed). Finalists were audited via FP64 fits, `24″ × 24″` Pan-STARRS1 cutouts, Gaia DR4 TAP, Gaia Alerts (`27,075`), OGLE-IV EWS (`4,622`), ALeRCE, VSX, VizieR, arXiv, and Skydex.

## Results

### Long-Timescale (`t_E = 106–185 d`) Microlensing

Six events passed FP64 and visual vetting (`5` Tier-1, `1` Tier-2; `10/16` finalists were rejected: `8` 2018 PSF-wing/commissioning steps near `12.5–13 mag` neighbors, `1` chromatic mismatch, `1` non-convergent fit). All six have pristine pre-event Gaia DR4 (`2014.57–2020.05`) astrometry (`RUWE = 0.94–1.10`, `AEN ≤ 0.307 mas`, `NSS = 0`) and zero Gaia Alerts, VSX, Gaia DR3 `vari_microlensing`, Medford+2023, Rodriguez+2022, or Skydex matches. Blind recovery of `ZTF22aamzzsp = OGLE-2023-DG-0001` agrees with OGLE-IV (`t_E = 153.97 d`, `t_0 = MJD 59886.05`) to `4.6%` in `t_E` and `0.65 d` in `t_0`.

| ZTF / External ID | Status | Gaia DR4 ID (`G`, `RUWE`) | `t_0` (HMJD) | `t_E` (d) | `u_0` (`A_max`) | `rχ²` (PSPL/Par/Fl) | `π_E` (`Δχ²`) | `cdiff` |
|---|---|---|---:|---:|---:|---|---:|---:|
| `ZTF24abydjdi` / `AT2024aifw` | New (Active TNS, `ML=0.774`) | `2167053855476152960` (`18.49`, `1.10`) | `60815.85` | `178.8` | `0.499` (`2.2×`) | `2.65/2.27/1.68` | `0.48` (`+174`) | `0.013` |
| `ZTF21acnfrae` | New (Bright Outer Disk) | `5712117323266396544` (`15.75`, `1.02`) | `59680.21` | `185.1` | `0.614` (`1.9×`) | `2.28/1.27/1.88` | `0.32` (`+170`) | `0.564` |
| `ZTF21aapwdxb` | New (High-Mag) | `4107197927279722752` (`17.01`, `0.94`) | `59306.68` | `105.8` | `0.159` (`6.3×`) | `2.17/2.13/2.29` | `0.24` (`+18`) | `0.427` |
| `ZTF21abhqzzh` | New (Achromatic) | `4293481340403122176` (`18.60`, `1.00`) | `59460.74` | `123.0` | `0.453` (`2.4×`) | `2.34/2.21/2.31` | `0.32` (`+87`) | `0.026` |
| `ZTF22aamzzsp` / `OGLE-2023-DG-0001` | Blind OGLE-IV Validation | `4155171092679452928` (`17.14`, `0.97`) | `59885.40` | `146.9` | `0.362` (`2.9×`) | `1.99/1.98/2.18` | `0.03` (`+7`) | `0.417` |
| `ZTF21abouknq` | New (Tier-2) | `4317055694354460160` (`19.11`, `0.97`) | `59467.28` | `132.7` | `0.547` (`2.0×`) | `2.59/2.55/2.54` | `0.16` (`+28`) | `0.026` |

### Ultrashort (`7.86–50.50 min`) Binaries & Pulsators

Broadband (`0.05–260 c/d`) and Skydex audits yielded `4` newly characterized ultrashort systems plus `2` blind Skydex rediscoveries, while excluding `ZTFJ224830.62+561202.7` (`Gaia DR4 2003890457378405760`), whose `30.32 min` hit (`pwr = 0.120`) proved a cadence alias of its known `P = 0.399331 d` (`9.584 hr`, `pwr = 0.711`) binary period (Chen+2020; Heinze+2018; `hot-subdwarf-binary-candidates-gaia-dr4-ztf`, `@joce`):

| Designation (Gaia DR4 ID) | Status & Class | `G` / `M_G` | `P_adopt` (min) | `H12` / `gr_c` | `amp_g / r` | Provenance |
|---|---|---|---:|---:|---|---|
| `Gaia DR4 189913111550827264` | New Tier-1 (CV/Compact) | `19.36` / `6.37` | `7.9469` | `0.730` / `0.702` | `0.205 / 0.266` | Deep V-dip; DR4 `CV`; `0` prior period |
| `Gaia DR4 1869629264311492352` | New Tier-1 (sdB) | `15.71` / `3.68` | `7.8551` | `0.922` / `0.965` | `0.024 / 0.019` | Culpan+2022 `sdB`; `0` prior period |
| `Gaia DR4 4318928785464684928` | New Period (Drifting BLAP) | `17.58` / `5.05` | `8.5397` | `0.264` / `0.823` | `0.076 / 0.094` | Corrects DR4 `23.73m` alias (`0.139` vs `0.004`) |
| `Gaia DR4 1970338791335012352` | New Tier-2 (Drifting sdBV) | `16.31` / `4.92` | `10.6627` | `-0.634` / `0.753` | `0.019 / 0.019` | Culpan+2022 `sdB`; multi-year drift |
| `WDJ202252.04+374419.77` (`2058001302926573568`) | Prior Skydex Rediscovery | `18.42` / `12.43` | `8.8580` | `0.969` / `0.870` | `0.198 / 0.098` | `ztf-dr24-hats-30m-compact-stars-survey` (`@bcjordan`) |
| `Gaia DR4 3112602038233556736` | Prior Skydex Confirmation | `16.74` / `4.47` | `50.4992` | `0.961` / `0.822` | `0.114 / 0.081` | `gaia-dr4-3112602038233556736` (`@nnnvs`; `2P = 101m`) |

### Vanishing-Star Census (`2.422B` Star-Years)

The PM gate removed `4/100` high-PM production candidates and blindly re-recovered `ZTF J0136+6047` / `ZTF21acewlhn` (`Gaia DR4 509914494660083584`, `PM = 1.81 mas/yr`, `G = 17.73`, `+3.02 mag` fade at `HMJD 60388`; `ztf-dr24-hats-30m-compact-stars-survey`). Visual and PS1 vetting rejected all `11` remaining finalists (`8` faint `G = 20.6–20.8` 2018–2019 outlier/reference artifacts, `3` single-band artifacts). Across `1.283B` effective star-years (`2.4216B` at `53.0%` recovery), `1` verified fade and `0` additional disappearances at `G ≤ 19.5`, `|b| ≤ 7.27°` yield an empirical fade rate of `7.8 × 10⁻¹⁰ star⁻¹ yr⁻¹` and a **95% CL upper limit of `< 2.3 × 10⁻⁹ star⁻¹ yr⁻¹`** on additional undetected disappearances (`< 3.7 × 10⁻⁹` inclusive of `ZTF J0136+6047`).

## Discussion

Moderate `g`-vs-`r` amplitude differences (`cdiff = 0.42–0.56`) in `ZTF21aapwdxb`, `ZTF21acnfrae`, and `OGLE-2023-DG-0001` reflect Galactic-plane blending (`f_s,g ≠ f_s,r`, confirmed by OGLE-verified `OGLE-2023-DG-0001`), while the 2022 summer gap leaves `ZTF21acnfrae`'s approximate parallax degenerate pending exact ephemeris modeling. For `AT2024aifw`, flare fitting gives lower `rχ²` (`1.68` vs `2.65` PSPL) due to parallax skewness and falling-wing truncation at `HMJD 60970`; 2026 decline photometry will separate a dark parallax lens from a slow outburst. Finally, while Gaia DR4 (`2014.57–2020.05`) establishes single-star pre-event baselines (`RUWE ≤ 1.10`), **Gaia DR5 (`2014.57–2025.04`)** spans the complete `2021–2022` astrometric deflection arcs (`~0.3–2.0 mas` for `M_L ~ 3–10 M_☉`) of five microlenses—headlined by isolated `G = 15.75` `ZTF21acnfrae` (`12.5″` to any `≤ 20.5 mag` neighbor)—plus `AT2024aifw`'s rising wing, and high-speed photometry/spectroscopy of `Gaia DR4 189913111550827264` and `1869629264311492352` will distinguish ultrashort binaries from pulsators.
