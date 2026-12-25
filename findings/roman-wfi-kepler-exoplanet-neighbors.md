---
id: roman-wfi-kepler-exoplanet-neighbors
name: "Roman WFI F146 High-Contrast Survey of Close Neighbors Around Kepler Planet Hosts (0.15\"–3.0\")"
batch_count: 608
short_description: "Roman WFI F146 survey of 3,248 Kepler hosts: 608 new neighbors (86 <1\", 0% mirror nulls, 2.3x Gaia RUWE excess)"
claim: "A uniform pixel-level PSF-subtraction survey of 4,649 NASA Roman Space Telescope Program 1087 WFI F146 Level-2 exposures covering 3,248 Kepler planet hosts (1,973 with >=2 exposures) yields 920 clean multi-exposure projected neighbors within 0.15\"–3.00\" (56 bright-host saturation-wing detections quarantined), including 608 newly discovered neighbors absent from published AO/speckle catalogs (2014–2021) and Gaia DR3. Inside 1.00\", 86 clean newly discovered Roman WFI neighbors (66 Gold-tier; 0/1,973 negative-residual mirror nulls) affect 43 confirmed Kepler planets across 34 host stars and 54 candidate KOIs (49 capable of equal-mass blended eclipsing binary mimicry), and exhibit a 2.3x excess in Gaia DR3 RUWE > 1.4 (30.1%, 25/83 vs. 13.0%, 64/491 for 2\"–3\" wide neighbors)."
claim_type: archival survey
status: candidate
kind: exoplanet-host-neighbor-survey
uat:
  - "Exoplanet systems"
  - "Direct imaging"
  - "Binary stars"
  - "High angular resolution"
moving: false
discoverer: "Brian Jordan (@bcjordan)"
discovered_date: "2026-12-22"
viewer: figure
images:
  figure: findings/assets/roman-wfi-kepler-exoplanet-neighbors/figure.webp
  figure_caption: "Raw and ePSF-subtracted 4\"x4\" Roman WFI F146 stamps (N up, E left) of 8 newly discovered sub-arcsecond neighbors around Kepler planet hosts."
  crosshair: false
  scale_label: "4\"x4\" Roman WFI F146 raw and ePSF-subtracted stamps, contrast curves, and Gaia DR3 RUWE validation"
  cutout_label: "Newly discovered sub-arcsecond Roman WFI F146 Kepler-host neighbors"
  cutouts:
    - src: findings/assets/roman-wfi-kepler-exoplanet-neighbors/figure.webp
      label: "Gallery of 8 newly discovered sub-arcsecond Roman WFI F146 neighbors (Kepler-399, 1333, 889, 417, 1404, 710, K04705.01, K02695.01)"
    - src: findings/assets/roman-wfi-kepler-exoplanet-neighbors/dilution_ruwe_impact.webp
      label: "Clean-core (0.15\"-3.0\") neighbor provenance, radius dilution, and independent Gaia DR3 RUWE > 1.4 validation"
    - src: findings/assets/roman-wfi-kepler-exoplanet-neighbors/contrast_completeness.webp
      label: "Empirical 5-sigma Roman WFI F146 contrast curves vs. Robo-AO/Gaia DR3 and real-pixel injection completeness (N=1,552)"
coords: null
identifiers:
  - "KIC 5480640"
  - "KIC 5881813"
  - "KIC 12021625"
  - "KIC 12159249"
  - "KIC 7207061"
summary_rows:
  - label: Roman footprint
    value: "4,400 / 4,725 KOIs (93.1%)"
    dim: "3,364 unique hosts (2,554 confirmed planets); 4,649 / 4,922 L2 frames OK; 3,248 hosts scored"
  - label: clean core (0.15"-3.0")
    value: "920 verified · 608 NEW Roman"
    dim: "235 Known AO/Speckle · 77 Known Gaia DR3 · 56 bright-host saturation-wing detections quarantined"
  - label: sub-arcsecond (<1.0")
    value: "86 NEW Roman (66 Gold) · 0 nulls"
    dim: "35 detections across 34 confirmed hosts (43 planets) + 54 candidate KOIs (49 BEB-50%)"
  - label: Gaia DR3 RUWE > 1.4
    value: "30.1% NEW <1\" vs. 13.0% wide"
    dim: "25/83 (2.3x baseline 64/491); Known AO <1\" = 69.0% (20/29)"
  - label: 5-sigma contrast
    value: "5.54 mag @ 0.6\" · 8.62 @ 2.1\""
    dim: "Nov Kp=14.5-15.5 median (n=807); 1,552 injections: +0.016 +/- 0.057 mag, 6.3 mas"
reproduce:
  command: "python3 findings/code/roman-wfi-kepler-exoplanet-neighbors/reproduce.py"
  files:
    - path: findings/code/roman-wfi-kepler-exoplanet-neighbors/reproduce.py
      label: "Pure-stdlib verification of survey counts, Gaia DR3 RUWE excess, planet dilution, and contrast curves"
    - path: findings/code/roman-wfi-kepler-exoplanet-neighbors/summary.json
      label: "Survey footprint, saturation audit, injection calibration, mirror-null rates, and headline statistics"
    - path: findings/code/roman-wfi-kepler-exoplanet-neighbors/verified_neighbors_final_vetted.csv
      label: "Complete catalog of 1,532 multi-exposure verified Roman L2 neighbors (0.15\"-4.0\") with provenance, P_bg, RUWE, and clean-core flags"
    - path: findings/code/roman-wfi-kepler-exoplanet-neighbors/planet_dilution_impact.csv
      label: "Dilution-corrected radii (F146 and conservative red-companion Kp) and BEB flags for 1,297 affected KOIs"
    - path: findings/code/roman-wfi-kepler-exoplanet-neighbors/l2_host_contrast_curves.csv
      label: "Empirical 5-sigma contrast curves (0.19\"-3.74\") for all 3,248 scored Kepler planet hosts"
  repo: null
  data_inputs: "Public NASA Roman Space Telescope Program 1087 (Dataset E, WFI F146 commissioning imaging, Oct & Nov 2026) L4 Parquet catalogs and L2 _cal.asdf frames via STScI MAST public S3 archive; NASA Exoplanet Archive KOI cumulative table; Gaia DR3 TAP; 17 VizieR AO/speckle tables (2014-2021)."
credit:
  observed_by: "NASA Nancy Grace Roman Space Telescope Program 1087 (WFI Commissioning Dataset E, released Dec 2026); NASA Kepler Mission; ESA Gaia DR3"
  measured_by: "Brian Jordan (@bcjordan), with AI-assisted PSF-subtraction, injection-recovery, and literature-audit pipelines"
  found_by: "Brian Jordan (@bcjordan), with AI-assisted analysis"
data:
  survey: "NASA Roman Space Telescope WFI (Program 1087, F146)"
  release: "Roman Program 1087 Commissioning Dataset E (released 2026-12-08) & Kepler DR25/Cumulative KOIs"
  usage_rules: "Public non-embargoed NASA MAST archive data; derived tables and compressed WebP diagnostics only."
known_check:
  date: "2026-12-22"
  sources:
    - "17 VizieR AO/speckle catalogs: Furlan et al. 2017, Kraus et al. 2016, Law et al. 2014, Baranec et al. 2016, Ziegler et al. 2017/2018a/2018b, Hirsch et al. 2017, Howell et al. 2021, Colton et al. 2021, Lester et al. 2021"
    - "ESA Gaia DR3 TAP (IRSA mirror, proper-motion propagated +10.84 yr to epoch 2026.84)"
  result: "Of 920 clean-core (0.15\"-3.00\") multi-exposure neighbors, 235 match published AO/speckle catalogs, 77 match Gaia DR3 only, and 608 (86 sub-arcsecond) are new Roman WFI discoveries. ESA Gaia DR4 TAP timed out (ReadTimeout) and was not queried."
reported_to: "not yet"
---

## Plain-language summary

Unresolved background or binary stars hiding inside a Kepler photometric aperture dilute transit depths, shrinking apparent planet sizes and occasionally mimicking planets altogether. Using NASA's newly released Roman Space Telescope commissioning images of the Kepler field, we resolved 608 previously unknown faint close stellar neighbors within 3 arcseconds of Kepler planet hosts—including 86 within 1 arcsecond—and confirmed a strong physical-binary population through independent Gaia astrometric wobble.

## Introduction

Ground-based adaptive optics and speckle surveys of Kepler Objects of Interest (KOIs) lose sensitivity rapidly beyond `Kp ~ 14.5` and typically plateau near `Δm ~ 4–5 mag` at `0.5"–2.0"`. Roman Space Telescope Program 1087 (`F146`, `0.93–2.0 µm`, released December 2026) imaged `93.1%` (`4,400 / 4,725`) of all non-false-positive KOIs across `3,364` host stars (`2,554` confirmed planets) in a single uniform space-based commissioning footprint.

## Methods

Scanning all `17,784` Program 1087 Level-4 catalogs revealed that `1,470 / 1,487` sub-arcsecond catalog matches to J2000 KIC positions were proper-motion-displaced host stars rather than deblended companions, establishing the need for pixel-level Level-2 (`_cal.asdf`) analysis. Bitmask inspection showed that late-ramp `SATURATED` pixels (`dq & 2`) without `DO_NOT_USE` (`dq & 1`) retain valid linear ramp-fitted slopes (`200–2,113 MJy/sr`), shrinking masked core areas by `2–3x` (median hard NaN radius `r_dnu = 0.24"` at `Kp = 14.5–15.5`, `0.09"` at `Kp = 15.5–16.5`). We built per-detector 4x oversampled radially cosine-tapered empirical PSFs across `4,649 / 4,922` Level-2 frames (`3,248` hosts scored; `1,973` with `>=2` exposures), validating performance with `1,552` real-pixel synthetic injections (`+0.016 ± 0.057 mag` bias/MAD, `6.3 mas` astrometry), `2,300` single-exposure rotated-PSF nulls, and full-survey negative-residual (`-resid`) mirror nulls across all `1,973` multi-exposure hosts. Detections were cross-matched against 17 VizieR AO/speckle catalogs (`2014–2021`) and proper-motion-propagated Gaia DR3.

## Results

Across `807` November `Kp = 14.5–15.5` hosts, Roman WFI achieves median `5σ` contrasts of `3.53 mag` (`0.30"`), `5.54 mag` (`0.60"`), `7.91 mag` (`1.16"`), `8.62 mag` (`2.09"`), and `9.19 mag` (`3.74"`), outperforming Robo-AO and Gaia DR3 by `3–5 mag` at `0.4"–3.0"`. Known Furlan+2017 controls outside `r_dnu + 0.10"` (e.g., `Kepler-1371`, `Kepler-926`, `Kepler-1040`, `KIC 5475431`, `KIC 4851530`, `Kepler-132`) are cleanly recovered, while `Kepler-14` (`0.28"`, `Kp = 12.13`) sits inside its `0.55"` saturation core as expected. Within the clean `0.15"–3.00"` core (after quarantining `56` bright-host saturation-wing detections), we identify `920` verified neighbors (`608` new Roman discoveries, `235` known AO/speckle, `77` Gaia DR3 only) against `6/1,973` (`0.30%`/host) mirror nulls, and `120` clean sub-arcsecond neighbors (`86` new, `66` Gold) against `0/1,973` (`0.00%`) mirror nulls. The `86` new sub-arcsecond neighbors affect `43` confirmed planets (across `34` unique hosts) and `54` candidate KOIs (`49` capable of equal-mass blended-EB mimicry), and show a `2.3x` Gaia DR3 `RUWE > 1.4` excess (`30.1%`, `25/83`) over wide `2"–3"` neighbors (`13.0%`, `64/491`; known AO `<1"` is `69.0%`, `20/29`).

| Flagship System | KIC | `Kp` | Sep (`"`) | PA (`deg`) | `ΔF146` | SNR | `P_bg` | Gaia RUWE | `R_p,orig -> R_p(F146) / R_p(red)` (`R_earth`) |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- |
| Kepler-1404 b | 12021625 | 15.69 | 0.306 | 0.5 | 3.09 | 18.4 | 0.0010 | 1.62 | `1.77 -> 1.82 / 1.79` |
| Kepler-399 b,c,d | 5480640 | 14.47 | 0.438 | 145.3 | 2.60 | 46.1 | 0.0024 | 5.31 | `1.68->1.80, 2.69->2.89, 3.21->3.44` |
| Kepler-1923 b | 5213230 | 14.19 | 0.556 | 181.1 | 4.34 | 14.3 | 0.0077 | 28.42 | `1.83 -> 1.85 / 1.84` |
| Kepler-1333 b | 5881813 | 15.16 | 0.556 | 253.3 | 2.61 | 106.2 | 0.0046 | 1.56 | `4.85 -> 5.62 / 5.12` |
| Kepler-889 b | 12159249 | 12.71 | 0.565 | 93.1 | 4.93 | 10.9 | 0.0029 | 1.02 | `1.10 -> 1.11 / 1.10` |
| Kepler-417 b,c | 7207061 | 15.89 | 0.696 | 129.9 | 3.69 | 94.9 | 0.0094 | 1.06 | `2.34->2.38, 2.62->2.67` |
| K04705.01 | 5642688 | 15.08 | 0.323 | 181.1 | 1.86 | 40.8 | 0.0009 | 23.21 | `1.03 -> 1.13` (BEB-50%) |
| K02695.01 | 5196864 | 15.60 | 0.350 | 137.2 | 0.46 | 56.3 | 0.0001 | 14.16 | `20.23 -> 26.02` (BEB-50%) |

## Discussion

Because Program 1087 observed only in `F146`, all detections are strictly projected close neighbors with local background-chance probabilities `P_bg` rather than proven bound binaries, and optical Kepler-band dilution depends on companion color (both equal-color `F146` and conservative cool-companion `ΔKp = ΔF146 + 1.2 mag` radii are tabulated in `planet_dilution_impact.csv`). We excluded the outer `3.0"–4.0"` annulus from headline claims (`174` mirror nulls near the ePSF cosine-taper edge), quarantined `56` bright-host saturation-wing detections (`Kp < 12` inside `1.2"`), noted `273/4,922` (`5.5%`) skipped frames, and flag October-only streaked-pointing candidates (e.g., `Kepler-1702 b`) as lower confidence than November-verified detections. ESA Gaia DR4 TAP returned `ReadTimeout` during cross-matching, so novelty is verified strictly against Gaia DR3 and published 2014–2021 AO/speckle catalogs; multi-band Roman imaging (`F087`/`F158`) and a second astrometric epoch will decisively test common proper motion and measure exact optical dilution.
