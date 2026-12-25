---
id: tess-8yr-compact-binary-etv-pdot-survey
name: "Eight-Year TESS Compact-Binary Eclipse-Timing (ETV / Pdot) Survey Across Sectors 1–110"
short_description: "8-yr TESS eclipse-timing sweep of 728 compact binaries sets Pdot limits to 1.2e-12 s/s with 0 unvetoed GW/LTTE finds"
claim: "An 8-year NASA TESS eclipse-timing survey across Sectors 1–110 (all 1,760/1,760 FFI cubes verified to <2 s barycentric accuracy after (BTC_PIX1, BTC_PIX2) correction) observed 728 compact eclipsing binaries (4,035 star-sectors) and modelled O−C ephemerides for 215 multi-epoch systems (with 0/996 false candidates in a synthetic linear-binary null battery; 95% upper limit 0.30% per target). Zero unvetoed gravitational-wave inspiral or circumbinary light-travel-time candidates survived automatic vetting; six statistical triggers split cleanly into three genuine sharp-eclipse, Applegate-vetoed ETV systems—led by the sdB+dM binary ATO J306.2869+42.7907 (TIC 193800883) at 16.7 sigma (Pdot = −1.371 ± 0.082 × 10^-9 s/s, dBIC = 32.6), EP Dra (11.1 sigma), and ASASSN-V J090756.65+715859.5 (10.8 sigma)—and three spot- or cycle-slip-killed artefacts, while tight linear null limits reach 3-sigma |Pdot| < 1.20 × 10^-12 s/s (AA Dor), 5.85 × 10^-12 (Gaia14aae), 9.52 × 10^-12 (HD 265435), and 1.16 × 10^-11 s/s (ZTF J2130+4420)."
claim_type: archival survey
kind: archival-survey
uat:
  - Compact binary stars
  - Eclipsing binary stars
  - Eclipsing binary minima timing method
  - Cataclysmic variable stars
moving: false
discoverer: "Brian Jordan (@bcjordan)"
discovered_date: "2026-12-22"
viewer: figure
images:
  figure: findings/assets/tess-8yr-compact-binary-etv-pdot-survey/etv_pdot_survey_summary.webp
  figure_caption: "8-yr TESS compact-binary Pdot sensitivity (215 modelled), ATO J306+42 & EP Dra ETVs, and AA Dor linear control"
  crosshair: false
  cutout_label: "8-yr TESS compact-binary timing reach, flagship ETV curves, and AA Dor null control"
  scale_label: "728 compact EBs · 215 modelled · 1,760/1,760 S1–S110 cubes"
  cutouts:
    - src: findings/assets/tess-8yr-compact-binary-etv-pdot-survey/etv_pdot_survey_summary.webp
      label: "Survey Pdot reach (215 modelled), ATO J306.2869+42.7907 (16.7σ), EP Dra (11.1σ), and AA Dor control"
    - src: findings/assets/tess-8yr-compact-binary-etv-pdot-survey/ato_j306_2869_etv.webp
      label: "ATO J306.2869+42.7907 (TIC 193800883): 16.7σ O−C curvature, smeared eclipse template, and 1.6\" S75 WCS centroid"
    - src: findings/assets/tess-8yr-compact-binary-etv-pdot-survey/ep_dra_etv.webp
      label: "EP Dra (TIC 258799357): 40-sector 11.1σ O−C curvature, phase profile, and 2.1\" S56 WCS centroid"
    - src: findings/assets/tess-8yr-compact-binary-etv-pdot-survey/asassn_v_j090756_etv.webp
      label: "ASASSN-V J090756.65+715859.5 (TIC 356659664): 10.8σ positive-Pdot O−C curve, phase profile, and WCS centroid"
    - src: findings/assets/tess-8yr-compact-binary-etv-pdot-survey/aa_dor_null_control.webp
      label: "AA Dor (TIC 425064757): 41-sector linear control (0.35 s median precision, 3σ |Pdot| < 1.20×10^-12 s/s)"
coords: null
identifiers: []
summary_rows:
  - label: Survey sample
    value: "728 observed · 564 timed · 215 modelled"
    dim: "4,035 star-sectors across TESS S1–S110 (3,055 timed; 209 NULL_LINEAR, 6 VETOED)"
  - label: Clock & null controls
    value: "1,760/1,760 cubes <2 s · 0/996 false nulls"
    dim: "BTC_PIX1/BTC_PIX2 barycentric verified; FFI−SPOC within 2σ; 95% FP UL 0.30%/star"
  - label: Unvetoed GW/LTTE
    value: "0 surviving candidates"
    dim: "All 6 statistical triggers vetoed (3 Applegate-viable ETVs + 3 spot/cycle-slip kills)"
  - label: Sharp-eclipse ETVs
    value: "ATO J306.2869+42.7907 (16.7σ), EP Dra (11.1σ), ASASSN-V J090756 (10.8σ)"
    dim: "1.72–2.99 arcsec WCS lock; vetoed as APPLEGATE_NOT_EXCLUDED (thin-shell dE/E = 0.14–0.28)"
  - label: Benchmark 3σ |Pdot|
    value: "AA Dor < 1.20×10^-12 · Gaia14aae < 5.85×10^-12 s/s"
    dim: "HD 265435 < 9.52×10^-12 · ZTF J2130+4420 < 1.16×10^-11 s/s"
reproduce:
  command: "python3 findings/code/tess-8yr-compact-binary-etv-pdot-survey/reproduce.py"
  files:
    - path: findings/code/tess-8yr-compact-binary-etv-pdot-survey/reproduce.py
      label: Zero-dependency offline verifier for all survey totals, timing checks, null bounds, ETV triggers, and Pdot limits
    - path: findings/code/tess-8yr-compact-binary-etv-pdot-survey/survey_results.csv
      label: Complete 728-target observed compact-binary timing and O−C results table
    - path: findings/code/tess-8yr-compact-binary-etv-pdot-survey/vetoed_triggers_and_benchmarks.json
      label: Full O−C epochs, M1/M2 fits, Applegate energetics, and pixel locks for the 6 vetoed triggers and 4 benchmark nulls
    - path: findings/code/tess-8yr-compact-binary-etv-pdot-survey/null_battery.csv
      label: All 1,000 synthetic linear-binary null trials (996 modelled, 0/996 surviving candidates)
    - path: findings/code/tess-8yr-compact-binary-etv-pdot-survey/timing_verification.json
      label: S1–S110 barycentric cube audit (1,760/1,760 <2 s), FFI−SPOC cross-cadence offsets, and catalog assembly provenance
  data_inputs: "Public NASA TESS S1–S110 FFI Astrocut cubes and SPOC 20s/120s light curves (MAST AWS S3), Ritter & Kolb B/cb, AAVSO VSX, Schaffenroth et al. (2019, J/A+A/630/A80), Kosakowski et al. (2023, J/ApJ/950/141), Inight et al. (2023, J/MNRAS/524/4867), and ESA Gaia DR4 vari_eclipsing_binary."
credit:
  observed_by: "NASA TESS Mission (Sectors 1–110 FFIs and SPOC 20s/120s light curves via MAST AWS Public Archive); ESA Gaia DR4"
  measured_by: "Brian Jordan (@bcjordan)"
  found_by: "Brian Jordan (@bcjordan)"
data:
  survey: "TESS"
  release: "TESS Sectors 1–110 FFI Astrocut cubes (1,760 cubes: 1800s, 600s, 200s) and SPOC 20s/120s light curves"
  usage_rules: "All inputs are public, non-embargoed archive products (NASA MAST TESS, CDS VizieR, AAVSO VSX, ESA Gaia DR4)."
known_check:
  date: "2026-12-22"
  sources:
    - "Ritter & Kolb Cataclysmic Binaries catalog (B/cb)"
    - "AAVSO VSX"
    - "Schaffenroth et al. (2019, A&A 630, A80; J/A+A/630/A80)"
    - "Kosakowski et al. (2023, ApJ 950, 141; J/ApJ/950/141)"
    - "Inight et al. (2023, MNRAS 524, 4867; J/MNRAS/524/4867)"
    - "ESA Gaia DR4 vari_eclipsing_binary"
    - "Skydex existing findings catalog"
  result: "All 728 targets are cataloged compact eclipsing binaries or controls compiled from the six public catalogs above; ATO J306.2869+42.7907 (J/A+A/630/A80), EP Dra (B/cb), and ASASSN-V J090756.65+715859.5 (VSX) are known compact binaries whose 8-year TESS eclipse-timing variations are reported here with full Applegate energetics and veto provenance. Zero unvetoed GW/LTTE discoveries are claimed."
reported_to: "not yet"
---

## Plain-language summary

Using eight years of NASA TESS observations across Sectors 1–110, we timed the eclipses of 728 compact binary stars to search for orbital decay from gravitational waves and timing wobbles caused by unseen circumbinary companions. No unvetoed gravitational-wave or companion signal survived our automated vetting, placing strict orbital-period-change limits down to 1.2 × 10^-12 s/s while cleanly separating three real magnetic-activity-compatible timing curves from three spot and cycle-slip artefacts.

## Introduction

Short-period eclipsing binaries containing white dwarfs or hot subdwarfs act as precise astrophysical clocks capable of measuring relativistic orbital decay and detecting distant circumbinary bodies via the light-travel-time effect (LTTE). Across eight years of TESS coverage (Sectors 1–110), combining 20s/120s SPOC light curves with 1800s/600s/200s full-frame-image (FFI) cutouts enables uniform multi-year eclipse-timing variation (ETV) monitoring across the known compact-binary population, provided spacecraft barycentric timing and astrophysical confounders (starspots, cycle slips, and Applegate quadrupole variations) are strictly controlled.

## Methods

We assembled 743 TIC-matched compact eclipsing binaries and benchmark controls from Ritter & Kolb (`B/cb`), AAVSO VSX, Schaffenroth et al. (2019, `J/A+A/630/A80`), Kosakowski et al. (2023, `J/ApJ/950/141`), Inight et al. (2023, `J/MNRAS/524/4867`), and Gaia DR4 `vari_eclipsing_binary`, of which 728 were observed by TESS across 4,035 star-sectors. All 1,760/1,760 S1–S110 FFI cubes passed a <2 s barycentric verification after evaluating FFI `BARYCORR` at the CCD reference pixel `(BTC_PIX1, BTC_PIX2)` and shifting timestamps to each target's sky coordinates; same-eclipse FFI−SPOC residuals agreed with zero within 2 sigma across all three FFI cadences (FFI1800: N=45, median +0.34 s; FFI600: N=222, −0.55 s; FFI200: N=509, +0.26 s). Eclipse times were measured using an exposure-smeared harmonic template with free low-order spot marginalization and conservative block-bootstrap/jackknife errors, then fitted with linear, quadratic (`Pdot`), and LTTE models subject to an automated veto battery (cycle-count margin, smooth-light-curve spot degeneracy, 11×11 WCS pixel-centroid lock, leave-one-visit-out stability, common-mode sector offsets, and Völschow et al. 2016 Applegate energetics). In a 1,000-trial synthetic linear-binary null battery with red noise, spots, and cadence shifts, 0/996 modelled nulls survived vetting (95% upper limit 0.30% per target, or <=0.6 expected false candidates in our modelled sample; 2 raw triggers were caught by `CYCLE_COUNT_AMBIGUOUS`).

## Results

Of 728 observed systems, 564 yielded reliable eclipse timings (3,055 star-sectors) and 215 had sufficient multi-year epoch bins for O−C model comparison (349 `INSUFFICIENT_EPOCHS`, 164 `NO_TIMING`). Zero unvetoed GW/LTTE candidates survived (`209 NULL_LINEAR`, `6 VETOED`). The six statistical triggers partitioned cleanly into three genuine sharp-eclipse ETV systems with 1.72–2.99 arcsec WCS target lock that are energetically viable under thin-shell Applegate magnetic cycles (`APPLEGATE_NOT_EXCLUDED`), and three properly killed smooth-light-curve/cycle-slip triggers (`ES Dra`, `ZTF J185700.59+510413.7`, `Gaia DR4 3330261119550238464`):

| Target (TIC) | Class | P (d) | Sectors / Bins | Measured Pdot (s/s) | Significance / dBIC | Outcome / 3σ Limit |
|---|---|---:|---:|---:|---:|---|
| ATO J306.2869+42.7907 (`193800883`) | sdB+dM | 0.2925065 | 8 / 6 | (−1.371 ± 0.082) × 10^-9 | 16.7σ / 32.6 | Vetoed: Applegate (`dE/E = 0.14`) |
| EP Dra (`258799357`) | CV | 0.0726563 | 40 / 20 | (−8.81 ± 0.80) × 10^-11 | 11.1σ / 48.0 | Vetoed: Applegate (`dE/E = 0.16`) |
| ASASSN-V J090756.65+715859.5 (`356659664`) | CV | 0.1523320 | 7 / 7 | (+4.30 ± 0.40) × 10^-10 | 10.8σ / 26.3 | Vetoed: Applegate (`dE/E = 0.28`) |
| AA Dor (`425064757`) | sdB+dM | 0.2615397 | 41 / 23 | (+4.53 ± 4.01) × 10^-13 | 1.1σ | Null linear (`3σ < 1.20 × 10^-12`) |
| Gaia14aae (`1201247611`) | AM CVn | 0.0345196 | 35 / 19 | (−1.28 ± 1.95) × 10^-12 | 0.7σ | Null linear (`3σ < 5.85 × 10^-12`) |
| HD 265435 (`68495594`) | sdB+WD | 0.0688185 | 6 / 5 | (+2.48 ± 3.17) × 10^-12 | 0.8σ | Null linear (`3σ < 9.52 × 10^-12`) |
| ZTF J2130+4420 (`240326669`) | sdB+WD | 0.0273195 | 5 / 4 | (−7.77 ± 3.87) × 10^-12 | 2.0σ | Null linear (`3σ < 1.16 × 10^-11`) |

## Discussion

Over an 8-year TESS baseline, most stars have 3–7 distinct visits, leaving a pure quadratic period derivative degenerate with a long-period (>15 yr) LTTE arc, while faint ultracompact double white dwarfs (e.g., ZTF J1539+5027 at T = 20.6, SDSS J0651+2844 at T = 19.4) remain below TESS timing reach. Four of the six Gaia DR4 TAP query slices aborted on server limits during catalog assembly, leaving additional faint Gaia DR4 eclipsing systems outside this first pass. Archival pre-TESS eclipse timings (ZTF, ATLAS, CRTS) and targeted ground-based high-cadence photometry over the next 3–5 years are the decisive test to determine whether ATO J306.2869+42.7907, EP Dra, and ASASSN-V J090756.65+715859.5 reverse sign (quasi-periodic Applegate/Lanza magnetic modulation) or trace coherent Keplerian LTTE orbits.
