---
id: gaia-dr4-tess-compact-object-survey
name: "Gaia DR4 + TESS Compact-Object GPU Survey: 7 Tier-1 Audited Targets, 3 Tier-2 Candidates, and Refutations"
short_description: "82,086 Gaia DR4 + TESS compact stars: Gaia-BHOI-111 refuted, 6 short-period WDs/sdBs, 3 Tier-2, 15 kills"
subtitle: "82,086 WDs/sdBs + 7,754 DR4 NSS/BHOI · 219,588 TESS LCs · 7 Tier-1 audited · 3 Tier-2 caveated · 15 headline kills"
claim: "A combined GPU-accelerated Gaia DR4 + NASA TESS compact-object survey (7,754 Gaia DR4 NSS/BHOI sources plus 12,937 SPOC 2-min/20-sec compact stars across 47,307 light curves at 725.2x CUDA speedup, paired with 69,149 unswept Gaia DR4 + GF21 + Culpan22 WDs/sdBs across 172,281 direct AWS S3 200-sec FFI cutouts covering 880/880 Cycles 5-8 cubes at 52,365 LC/s/GPU) recovers 8/8 TESS-detectable FFI LISA verification binaries down to G=18.5 Gaia14aae (10/10 in SPOC 2-min), 10/10 synthetic 10-60 min injections, and 0/30 time-shuffled negative-control false positives. After multi-stage pixel-level (231 arcsec diff-image centroids, 2-source PSF decomposition, same-CCD controls, multi-year O-C coherence), 1-arcsec ZTF DR22/23, Gaia DR4 vari_*, and 2020-2026 literature auditing, 15 headline candidates and 15/31 Stage-4 distant blends are eliminated, leaving 7 pixel-locked Tier-1 systems (including an unpublished on-pixel 1.75-arcsec refutation of ESA conf=2 BH candidate Gaia-BHOI-111 as a 1.83906 d beta-Lyrae EB, ultra-massive DA WD GALEX J025627.6-151532 at 29.164834 min, ZTF-confirmed 111.04003 min irradiated sdB+dM binary Gaia DR3 2088610400970853760, 110.43875 min below-gap polar/WD+dM GALEX J055704.9-574404, 3-mode g-mode sdBV GALEX J085651.6-332636, plus independent multi-year TESS confirmations of G 49-7 and GALEX J054714.2-392253) and 3 caveated Tier-2 follow-up targets (EC 20048-6034, Feige 65, PM J05492+5747B)."
claim_type: archival survey
status: candidate
kind: compact-object-survey
uat:
  - "White dwarf stars"
  - "B subdwarf stars"
  - "Compact objects"
  - "Close binary stars"
  - "Eclipsing binary stars"
moving: false
discoverer: "Brian Jordan (@bcjordan)"
discovered_date: "2026-12-22"
viewer: figure
images:
  figure: findings/assets/gaia-dr4-tess-compact-object-survey/figure.webp
  figure_caption: "(a) Gaia DR4 compact-locus HRD for the 6 short-period Tier-1 systems and 3 Tier-2 caveated targets. (b) Pixel-level difference-image centroid offsets separating the 7 Tier-1 targets (0.28-3.55 arcsec) from killed off-target blends (55-131 arcsec). (c) Combined SPOC 2-min and 200-sec FFI survey funnel across 82,086 compact stars and 219,588 light curves. (d) Multi-cycle TESS baseline and O-C phase stability across detected periods."
  crosshair: false
  scale_label: "Gaia DR4 + TESS compact-object survey HRD, pixel localization, funnel, and coherence"
  cutout_label: "Survey overview and 4-target FFI Tier-1 forensic verification dashboard"
  cutouts:
    - src: findings/assets/gaia-dr4-tess-compact-object-survey/figure.webp
      label: "Gaia DR4 HRD, pixel localization vs. killed blends, survey funnel, and multi-year coherence"
    - src: findings/assets/gaia-dr4-tess-compact-object-survey/tier1_forensics.webp
      label: "11x11 WCS difference images, TESS/ZTF phase folds, wide spectra, and SEDs for the 4 FFI Tier-1 survivors"
coords: null
identifiers:
  - "Gaia-BHOI-111"
  - "TIC 42610698"
  - "GALEX J025627.6-151532"
  - "TIC 651826834"
  - "Gaia DR3 2088610400970853760"
  - "TIC 1882120639"
  - "GALEX J055704.9-574404"
  - "TIC 734503308"
  - "GALEX J085651.6-332636"
  - "TIC 187018948"
  - "EC 20048-6034"
  - "Feige 65"
  - "PM J05492+5747B"
summary_rows:
  - label: survey scope
    value: "82,086 compact stars · 219,588 TESS LCs"
    dim: "12,937 SPOC 2-min + 69,149 unswept 200s FFI (880/880 S56-S110 cubes) + 7,754 DR4 NSS/BHOI (CUDA RTX 4090/3090)"
  - label: controls & nulls
    value: "8/8 FFI & 10/10 SPOC LISA · 10/10 synth · 0/30 null FP"
    dim: "Down to G=18.5 Gaia14aae; 3 faint/quiescent FFI controls honestly missed; 0/8 false vetoes on Gaia-BH1..26"
  - label: Tier-1 audited
    value: "7 pixel-locked systems (dCent 0.28-3.55\")"
    dim: "Gaia-BHOI-111 refutation + 4 new/characterized WDs/sdBs + 2 independent TESS confirmations (G 49-7, GALEX J0547)"
  - label: Tier-2 caveated
    value: "3 follow-up targets (EC 20048, Feige 65, PM J05492B)"
    dim: "Each requires one targeted ground or second-sector observation before unambiguous assignment"
  - label: adversarial kills
    value: "15 headline claims + 15/31 Stage-4 blends rejected"
    dim: "9 Gaia/SPOC kills (prior lit, G-band triple, 55-74\" blends) + 6 FFI Stage-4 kills (2017-2026 lit, 8f alias)"
reproduce:
  command: "python3 findings/code/gaia-dr4-tess-compact-object-survey/reproduce.py"
  files:
    - path: findings/code/gaia-dr4-tess-compact-object-survey/reproduce.py
      label: "Pure-stdlib verification of survey totals, controls, Tier-1, Tier-2, and kill tables"
    - path: findings/code/gaia-dr4-tess-compact-object-survey/summary.json
      label: "Survey scope, GPU benchmarks, control recovery, and audit counts"
    - path: findings/code/gaia-dr4-tess-compact-object-survey/tier1_discoveries.csv
      label: "All 7 Tier-1 audited systems with ICRS coordinates, IDs, periods, O-C, PSF, ZTF/DR4, and SED metrics"
    - path: findings/code/gaia-dr4-tess-compact-object-survey/tier2_candidates.csv
      label: "All 3 Tier-2 caveated candidates with coordinates, metrics, and required follow-up"
    - path: findings/code/gaia-dr4-tess-compact-object-survey/controls_and_nulls.csv
      label: "Real LISA verification binary control recoveries and faint/quiescent non-detections"
    - path: findings/code/gaia-dr4-tess-compact-object-survey/refuted_and_killed.csv
      label: "Complete ledger of 15 killed headline candidates, 2 downgrades, and Stage-4 blend rejections"
  repo: null
  data_inputs: "ESA Gaia DR4 TAP (bh_two_body_orbit, nss_two_body_orbit, nss_masses, vari_short_timescale, vari_eclipsing_binary, vari_classifier_result), AWS S3 stpubdata TESS SPOC 2-min/20-sec light curves and Astrocut 200-sec FFI cubes (880 cubes, S56-S110), MAST TESScut Cycles 1-4 cutouts, IRSA ZTF DR22/23, Gentile Fusillo+21, Culpan+22, 2MASS, VHS, and CatWISE."
credit:
  observed_by: "ESA Gaia (DR3/DR4); NASA TESS (SPOC and Astrocut FFIs); Zwicky Transient Facility (DR22/23); VISTA VHS; WISE/CatWISE"
  measured_by: "Brian Jordan (@bcjordan), with AI-assisted CUDA periodogram and forensic vetting pipelines"
  found_by: "Brian Jordan (@bcjordan), with independent TESS confirmations of prior Skydex entries for G 49-7 (@joce) and GALEX J054714.2-392253 (@jwestrob)"
data:
  survey: "ESA Gaia DR4; NASA TESS SPOC & 200-sec FFIs; ZTF DR22/23"
  release: "Gaia DR4; TESS Cycles 1-8 (S1-S110, 880 Cycles 5-8 cubes); ZTF DR22/23"
  usage_rules: "Public archival data only; derived summary tables and figures."
known_check:
  date: "2026-12-22"
  sources:
    - "SIMBAD, AAVSO VSX, VizieR (Chen+20, Sahoo+20, El-Badry+21, GF21, Culpan+22, ATLAS, ASAS-SN, eRASS1)"
    - "ESA Gaia DR4 vari_short_timescale, vari_eclipsing_binary, vari_classifier_result, nss_two_body_orbit"
    - "arXiv full-text HTML & OpenAlex (2017-2026 incl. arXiv:1705.05856, 2204.01604, 2309.15905, 2405.00089, 2407.05214, 2608.06453, 2612.09953) and Zenodo API (10.5281/zenodo.24805011)"
    - "Internal macrogrants/skydex archive (2,017 findings and code CSVs checked by Gaia source_id, TIC, and 120-arcsec sky cone)"
  result: "Gaia-BHOI-111 (unrefuted in prior Skydex bundle), GALEX J025627.6-151532, Gaia DR3 2088610400970853760, GALEX J085651.6-332636, and the 3 Tier-2 targets have no prior publication or Skydex finding. GALEX J055704.9-574404 has zero journal literature but carries a Dec 2026 Gaia DR4 vari_short_timescale entry (110.4392 min, CV p=0.869) and appeared in Left out of two-short-period-compact-binary-candidates. G 49-7 and GALEX J054714.2-392253 have prior Dec 2026 Skydex entries (white-dwarf-periodic-candidates-gaia-dr4-ztf-tess and two-short-period-compact-binary-candidates) and are credited here as independent multi-year TESS recoveries."
reported_to: "not yet"
---

## Plain-language summary

Compact stars reveal themselves through rapid orbital modulations, eclipses, or pulsations. Combining ESA Gaia DR4 catalogs with GPU searches of 82,086 compact stars across NASA TESS 2-minute and 200-second full-frame archives, followed by pixel-level and literature audits eliminating 15 headline claims and 15/31 distant blends, yields 7 verified Tier-1 systems (including a pixel-locked refutation of Gaia-BHOI-111) and 3 caveated Tier-2 targets.

## Introduction

TESS 2-minute SPOC lists omit ~90% of faint ($G = 16.5\text{–}18.8$) Gaia white dwarfs and hot subdwarfs, while `21"` pixels let bright off-target stars `55"–131"` away inject false periodicities. We paired a Gaia DR4 dormant-companion and SPOC 2-minute sweep with an all-sky direct-S3 200-second FFI sweep under uniform pixel-level and literature auditing.

## Methods

The Gaia DR4 + SPOC 2-minute sweep unified `7,754` Gaia DR4 NSS/BHOI sources (`443` SPOC/QLP light-curve sets, `27/29` ESA `conf=2` BHOIs vetted, `0/8` false vetoes on `Gaia-BH1..26` with blind recovery of `Gaia-BH4`/`BH17`) and swept `12,937` SPOC 2-min/20-sec compact stars (`47,307` LCs) with a fused Kaiser-Bessel NUFFT, harmonic-sum (`1f+2f`), capped noise, and GPU BLS kernel (`725.2x` speedup, `10,009 LC/s/GPU`, `26.57 s`). The 200-second FFI sweep streamed `172,281` `5x5` 200-sec cutouts (`~365 GB`) across `880/880` Cycles 5-8 (`S56-S110`) AWS S3 Astrocut cubes for `69,149` unswept Gaia DR4 + GF21 + Culpan22 WDs/sdBs (`52,365 LC/s/GPU`, `17.3 s`). Controls recovered `8/8` TESS-detectable FFI LISA verification binaries down to `G = 18.5` `Gaia14aae` (`10/10` SPOC; 3 faint/quiescent FFI controls `TIC 378898110`, `V406 Hya`, `OW J0741-2948` missed), `10/10` synthetic `10-60 min` injections, and `0/30` time-shuffled null FPs (`0/20` SPOC). Every uncataloged survivor underwent `105"` crowding, `11x11` (`231"`) diff-image centroids, 2-source PSF decomposition, same-CCD comparison stars, Cycles 1-8 `O-C` coherence, `1"` ZTF DR22/23 cross-checks, Gaia DR4 `vari_*`, and 2020-2026 arXiv/VizieR/Zenodo/Skydex audits.

## Results

Seven Tier-1 systems pass all spatial, multi-year, and multi-wavelength checks (`tier1_discoveries.csv`):

| Target (`Gaia` / `TIC`) | RA, Dec (deg) | `G`/`M_G`/`BP-RP` | Period (`O-C` / Base) | `dCent` / PSF `frac_tgt` | External & SED Evidence | Class & Status |
|---|---|---|---|---|---|---|
| `Gaia-BHOI-111` (`5876932703214903296`/`42610698`) | 228.5007, -59.2106 | 11.78/-5.58/-0.09 | `1.83906 d` (`S38,39,65`) | `1.75"` / on-pixel (`2.6"` nbr `1.05%`) | `4.72%/3.67%` eclipses (`7.6%` ptp); missed An+26 (`arXiv:2612.09953`) | Refuted ESA `conf=2` BH -> beta-Lyrae EB (new) |
| `GALEX J025627.6-151532` (`5154220209880074752`/`651826834`) | 44.1156, -15.2593 | 16.95/12.33/-0.31 | `29.164834m` (`<=0.011`, `6.02y`) | `0.97"` / isolated (`n60=0`) | `~2.0%` mode; zero IR (`W1>17`); `+1.48` subluminous | `~1.10-1.15 M_sun` DA merger remnant / `58.3m` DWD (new) |
| `G 49-7` (`633911196927706880`/`91898005`) | 142.1684, +18.6863 | 16.55/13.74/+0.42 | `63.053956m` (`<=0.023`, `2.08y`) | `3.16"` / tracks `294 mas/yr` PM | `1.6%` sinusoid; zero IR; `36.5 pc` | Cool magnetic DA rotator (TESS confirm of Skydex 2026-12-18) |
| `Gaia DR3 2088610400970853760` (`1882120639`) | 299.9846, +50.6162 | 17.06/3.98/-0.22 | `111.04003m` (`0.017`, `4.2y`) | `0.56"` / `0.75-0.94` (ctrl `0.75-1.86σ`) | Blind top-ranked ZTF `111.0399m` (`ΔP=0.008s`, `Z=56.3`, `amp_r=0.083>g=0.067`, `3.8σ`); `10.8"`/`15.0"` nbrs flat (`0.2-1.4σ`); CatWISE excess; DR4 `prob_ecl=0.484` | Irradiated `sdB+dM/BD` reflection binary (new) |
| `GALEX J055704.9-574404` (`4765533842915331072`/`734503308`) | 89.2707, -57.7346 | 18.35/10.11/+0.18 | `110.43875m` (`0.0085`, `5.5y`) | `0.28"` / `0.92-0.996` | `0.1"` DR4 `vari_short_timescale` (`110.4392m`, `0.430 mag`, `CV p=0.869`); VHS/CatWISE `g-W1=+2.04` | Below-gap polar/CV or WD+dM (0 papers; DR4 flag noted) |
| `GALEX J054714.2-392253` (`4805297955811200384`/`734923482`) | 86.8097, -39.3815 | 18.26/8.74/-0.17 | `105.35867m` (`0.0008`, `5.0y`) | `2.32"` / `0.90` | `S32,33,87,98` constant; VHS/CatWISE `Y-J=+1.09, W1-W2=+0.30` | ELM DA (`~0.185 M_sun`) + cool comp (S32/33 ext. of Skydex 2026-12-14) |
| `GALEX J085651.6-332636` (`5628421914041073024`/`187018948`) | 134.2152, -33.4438 | 14.88/4.32/-0.13 | `12.61,11.77,15.37 c/d` (`3.78y`) | `3.55"` / `0.72-0.98` | 3 `g`-modes repeat `4/4` sec (`4-9σ`); zero IR excess | 3-mode `g`-mode `sdBV` pulsator (new) |

Three Tier-2 caveated targets (`tier2_candidates.csv`): `EC 20048-6034` (`TIC 466199456`, `76.9997m`, `767 ppm`, `8/8` sec, `7.0 yr`, `4.17"` lock on bright `G=13.33` HiPERCAM standard — needs 2-hr ground imaging to isolate 100% from `16.7"` `TIC 466199454`); `Feige 65` (`TIC 75586114`, `G=11.99`, 4 `g`-modes `Z=47-95` in sole active sector `S76`, `S22`/`S49` dead silicon); and `PM J05492+5747B` (`TIC 702615378`, `74.9544m`, `2/2` sec — unresolved `1.90"` CPM M-dwarf `PM J05492+5747A` supplies `~83%` of TESS flux).

## Discussion

Adversarial auditing killed `9` Gaia/SPOC headline claims (`5` MS+NS systems already published/deposited in Yamaguchi+24 `arXiv:2309.15905`, El-Badry+24 `arXiv:2405.00089`, El-Badry+26 `arXiv:2608.06453`, Kadlec Zenodo `10.5281/zenodo.24805011`; `UCAC4 336-074303` 32-yr extrapolation + `G`-band triple `8.8σ -> 1.4σ`; `Gaia-BHOI-044/065` `55.4"`/`73.9"` blends; `EC 22464-6822` `340.6σ` `68.2"` blend on `TIC 469981025`), `6` FFI Stage-4 survivors (Oliveira da Rosa+24/25 `arXiv:2407.05214` for `2MASS J1039-0325` and `SDSS J1759+2311`; Rappaport+17 / Parsons+17 `arXiv:1705.05856` `WD 1202-024`; Baran+ / DR4 `0.3637 d` HW Vir `8f` harmonic alias on `SDSS J1755+5409`; Krzesinski & Balona 2022 `arXiv:2204.01604` on `UCAC4 716-006410`; Sahoo+20 / Worters+26 on `UCAC4 212-056737`), and `15/31` Stage-4 blends up to `130.8"`. Decisive next step: optical spectroscopy on `GALEX J025627.6-151532` (Zeeman vs. RV) and phase-resolved RVs on `Gaia DR3 2088610400970853760`.
