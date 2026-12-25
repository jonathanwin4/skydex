---
id: roman-kepler-pixel-transit-host-reassignment
name: "Roman F146 × Kepler Pixel-Level Transit Host Reassignment Across 108 KOIs"
batch_count: 108
short_description: "Kepler Q1-Q17 pixel centroiding of 108 KOIs with Roman F146 neighbors: 5 secure host reassignments, 2 planet candidates"
claim: "Pixel-level Q1-Q17 Kepler Target Pixel File difference-image centroiding across 108 confirmed and candidate KOIs (90 hosts; 27 with Model S/N > 30) paired with verified Roman Space Telescope Program 1087 F146 stellar neighbors yields 5 secure companion transit-host reassignments (K04705.01, K01546.01, K01884.02, K02695.01, K02141.01; 3 on newly discovered Roman companions, all corroborated across 3-4 independent Kepler seasonal rolls and DR25), 2 companion-host candidates among confirmed planets (Kepler-926 b and Kepler-889 b), 5 unmodeled field offsets (including Kepler-1040 b), 37 primary-star clearances (20/27 high-S/N KOIs), and 59 unresolved systems. Calibration on 35 isolated on-target controls (median offset 0.077\"), 35 certified off-target eclipsing binaries (34/35 = 97.1% detected >3 sigma; DR25 WCS parity r > 0.98 excluding two blended outliers), and 624 pre-detrend pixel-level injections establishes 92.3% overall recovery and 154/156 (98.7%) recovery with 0/156 (0.00%, 95% UL 1.9%) false companion assignments in the validated SNR >= 50, separation >= 0.55\" regime."
claim_type: archival survey
status: candidate
kind: exoplanet-transit-host-reassignment
uat:
  - "Exoplanet systems"
  - "Transit photometry"
  - "Binary stars"
  - "High angular resolution"
moving: false
discoverer: "Brian Jordan (@bcjordan)"
discovered_date: "2026-12-22"
viewer: figure
images:
  figure: findings/assets/roman-kepler-pixel-transit-host-reassignment/figure.webp
  figure_caption: "Roman F146 6\" cutouts, Kepler Q1-Q17 OOT/diff stamps, and 4-roll centroids for 5 secure host reassignments, Kepler-926 b, and Kepler-1040 b."
  crosshair: false
  scale_label: "6\"x6\" Roman F146 stamps (N up, E left), Kepler 4\"/px TPFs, and 4-roll sky centroid diagrams"
  cutout_label: "Visually verified Roman F146 × Kepler pixel-level transit host reassignments"
  cutouts:
    - src: findings/assets/roman-kepler-pixel-transit-host-reassignment/figure.webp
      label: "5 COMPANION_SECURE reassignments (K04705.01, K01546.01, K01884.02, K02695.01, K02141.01) plus Kepler-926 b and Kepler-1040 b"
    - src: findings/assets/roman-kepler-pixel-transit-host-reassignment/calibration_controls.webp
      label: "Kepler Q1-Q17 calibration: 35 on-target vs 35 off-target EB controls, DR25 WCS sign check, and 624 pre-detrend pixel injections"
coords: null
identifiers:
  - "KIC 5642688"
  - "KIC 5475431"
  - "KIC 4851530"
  - "KIC 5196864"
  - "KIC 3764879"
  - "KIC 5526717"
  - "KIC 12159249"
  - "KIC 10779233"
summary_rows:
  - label: sample
    value: "108 KOIs (90 Kepler hosts)"
    dim: "46 CONFIRMED + 62 CANDIDATE (27 with Model S/N > 30)"
  - label: companion secure
    value: "5 host reassignments (3 NEW Roman)"
    dim: "K04705.01, K01546.01, K01884.02, K02695.01, K02141.01 (3-4 rolls, DR25-verified)"
  - label: confirmed planets
    value: "2 companion candidates · 1 field offset"
    dim: "Kepler-926 b & Kepler-889 b (COMPANION_CANDIDATE); Kepler-1040 b (UNMODELED_FIELD_OFFSET)"
  - label: primary / unresolved
    value: "37 primary · 5 field offset · 59 unresolved"
    dim: "20 PRIMARY_SECURE + 17 PRIMARY_LIKELY (20/27 high-S/N cleared on primary)"
  - label: controls & injections
    value: "97.1% EB det · 98.7% rec / 0.00% FP"
    dim: "34/35 EBs >3 sigma; 0.077\" on-target median; 154/156 rec & 0/156 FP (SNR>=50, sep>=0.55\")"
reproduce:
  command: "python3 findings/code/roman-kepler-pixel-transit-host-reassignment/reproduce.py"
  files:
    - path: findings/code/roman-kepler-pixel-transit-host-reassignment/reproduce.py
      label: "Pure-stdlib verification of all 108-KOI verdicts, 70 real controls, DR25 WCS parity, and 624 injection cells"
    - path: findings/code/roman-kepler-pixel-transit-host-reassignment/host_reassignment_108_kois.csv
      label: "Complete 108-KOI pixel-level host-reassignment table with 4-roll offsets, Roman neighbor matches, odds, and revised radii"
    - path: findings/code/roman-kepler-pixel-transit-host-reassignment/controls_and_injections.json
      label: "Per-target measurements for 35 on-target + 35 off-target EB controls and 12-cell (n=624) injection recovery grid"
  repo: null
  data_inputs: "Public NASA Kepler Q1-Q17 Long-Cadence Target Pixel Files (_lpd-targ.fits.gz) and NASA Roman Space Telescope Program 1087 F146 Level-2 exposures via STScI MAST public S3 archive; NASA Exoplanet Archive DR25/Cumulative KOI tables; ESA Gaia DR3 proper motions."
credit:
  observed_by: "NASA Kepler Mission (Q1-Q17 Long-Cadence TPFs); NASA Nancy Grace Roman Space Telescope Program 1087 (WFI F146 Commissioning Dataset E); ESA Gaia DR3"
  measured_by: "Brian Jordan (@bcjordan), with AI-assisted pixel-level PRF centroiding, injection-recovery, and cutout verification"
  found_by: "Brian Jordan (@bcjordan), with AI-assisted analysis"
data:
  survey: "NASA Kepler Q1-Q17 TPFs × NASA Roman Space Telescope WFI (Program 1087, F146)"
  release: "Kepler DR25 / Q1-Q17 Public TPFs & Roman Program 1087 Commissioning Dataset E (released 2026-12-08)"
  usage_rules: "Public non-embargoed NASA MAST archive data; derived tables and compressed WebP diagnostic figures only."
known_check:
  date: "2026-12-22"
  sources:
    - "NASA Exoplanet Archive KOI Cumulative & DR25 tables (koi_disposition, koi_dicco_mra/mdec, koi_fpflag_co)"
    - "Published Kepler AO/speckle neighbor compilations (Furlan et al. 2017; Kraus et al. 2016; Ziegler et al. 2017/2018; Howell et al. 2021) and Gaia DR3"
  result: "Of the 5 COMPANION_SECURE host reassignments, 3 (K04705.01, K02695.01, K02141.01) map to newly discovered Roman F146 companions absent from prior AO/speckle catalogs and Gaia DR3; K01546.01 and K01884.02 map to previously imaged AO companions. All 5 remain listed as CANDIDATE in the cumulative KOI table and are independently corroborated by Kepler DR25 centroid offsets."
reported_to: "not yet"
---

## Plain-language summary

When two stars share a Kepler pixel, a transit or eclipse on the fainter star can masquerade as a small planet on the brighter target. Combining NASA Roman Space Telescope `F146` images with archival Kepler pixel movies across 108 candidates, we pinpoint five signals originating on neighboring stars—revising Earth-sized candidate `K04705.01` to a Neptune/eclipsing-binary host—while clearing 37 onto the primary and leaving 59 unresolved.

## Introduction

Roman Program 1087 (`F146`) resolves faint sub-arcsecond neighbors around Kepler Objects of Interest (KOIs) missed by ground-based imaging (`roman-wfi-kepler-exoplanet-neighbors`). Identifying *which* star hosts each transit requires measuring sub-pixel in-transit versus out-of-transit centroid shifts directly in Q1–Q17 Kepler Target Pixel Files (TPFs) across independent spacecraft roll angles.

## Methods

Across `108` non-false-positive KOIs (`46` confirmed, `62` candidates; `27` with `SNR > 30`) on `90` hosts with verified sub-arcsecond Roman neighbors (plus wider verified Roman stars on those hosts), we processed all Q1–Q17 Kepler Long-Cadence TPFs using per-transit linear detrending (`4σ` MAD rejection), quarter-specific elliptical Gaussian PRF fits (`r <= 2.45 px`), and TAN+SIP WCS sky projection. Roman (`2026.85`) neighbor positions were propagated back to Kepler (`2011.5`) via Gaia DR3 proper motions under both bound and unbound kinematics, including Gaussian-weighted photocenter pull. `COMPANION_SECURE` requires posterior odds `> 100` under both equal and astrophysical priors (`σ_reg = 0.08"`), `χ²_comp <= 12.0`, feasible companion eclipse depth (`<= 1.0`), agreement in `>= max(2, N_rolls - 1)` seasonal rolls, and Roman cutout verification (with DR25 offsets strictly as an independent check).

## Results

Calibration on `35` isolated on-target controls (`0.077"` median offset; `7/35 > 3σ`), `35` certified off-target eclipsing binaries (`34/35 = 97.1% > 3σ`; DR25 parity `r_E = 0.984`, `r_N = 0.995` excluding two blended outliers), and `624` pre-detrend pixel injections establishes `288/312 (92.3%)` overall recovery (`6/312 = 1.92%` primary FP) and `154/156 (98.7%)` recovery with `0/156 (0.00%`, 95% UL `1.9%`) false assignments in the validated `SNR >= 50, sep >= 0.55"` cell. Across `108` KOIs, we identify `5` `COMPANION_SECURE` reassignments (`3` on new Roman stars), `2` `COMPANION_CANDIDATE` confirmed planets, `5` `UNMODELED_FIELD_OFFSET` systems, `20` `PRIMARY_SECURE` and `17` `PRIMARY_LIKELY` clearances (`20/27` high-SNR on primary), and `59` `UNRESOLVED` cases (zero secure primary/companion splits across `13` multi-KOI hosts).

| KOI (Name) | Verdict | Measured `(ΔE, ΔN)"` | DR25 `(mra, mdec)"` | Roman Neighbor | `Δχ²` (`χ²_c`) | Rolls | `R_p` (`R_⊕`) |
| --- | --- | ---: | ---: | --- | ---: | ---: | ---: |
| `K04705.01` | `COMPANION_SECURE` | `(+2.35,+0.52)` | `(+2.09,+0.24)` | `2.53"`, `Δ4.80` (`NEW`) | `+105.9` (`2.34`) | `4/4` | `1.03→6.04` |
| `K01546.01` | `COMPANION_SECURE` | `(+0.42,+0.02)` | `(+0.43,+0.06)` | `0.60"`, `Δ0.92` (`AO`) | `+26.9` (`0.16`) | `4/4` | `11.92→19.19` |
| `K01884.02` | `COMPANION_SECURE` | `(-0.76,+1.76)` | `(-0.79,+1.18)` | `2.56"`, `Δ4.03` (`AO`) | `+25.3` (`6.67`) | `3/3` | `1.73→7.67` |
| `K02695.01` | `COMPANION_SECURE` | `(+0.34,-0.33)` | `(+0.32,-0.19)` | `0.35"`, `Δ0.46` (`NEW`) | `+23.4` (`4.86`) | `4/4` | `20.23→29.98` |
| `K02141.01` | `COMPANION_SECURE` | `(+0.73,+0.70)` | `(+0.69,+0.93)` | `0.96"`, `Δ5.46` (`NEW`) | `+14.0` (`0.75`) | `4/4` | `18.33→136.8` |
| `K01677.01` (`Kepler-926 b`) | `COMPANION_CANDIDATE` | `(-0.03,-0.61)` | `(+0.01,-0.69)` | `0.60"`, `Δ2.69` (`AO`) | `+9.5` (`1.21`) | `4/4` | `2.92→7.99` |
| `K01536.01` (`Kepler-889 b`) | `COMPANION_CANDIDATE` | `(+1.11,-0.31)` | `(+0.28,+0.06)` | `0.56"`, `Δ4.93` (`NEW`) | `+8.0` (`1.59`) | `4/4` | `1.10→6.78` |
| `K01989.01` (`Kepler-1040 b`) | `UNMODELED_FIELD_OFFSET` | `(-1.20,+0.82)` | `(-1.01,+0.81)` | `0.79"` NE ruled out | `-18.6` (`42.0`) | `0/4` | Hold (NW) |

## Discussion

Over half the sample (`59/108`) remains unresolved due to `4"/px` Kepler centroid noise at low transit S/N and `< 0.5"` separations. Companion radii assume main-sequence `Kp - F146` contrast scaling (`ΔKp = 1.35 ΔF146`) because Program 1087 observed only in `F146`, and `Kepler-889 b` stays a candidate given its smaller DR25 shift. Multi-band Roman imaging (`F087`/`F158`) and resolved transit photometry on `Kepler-926 b`, `Kepler-889 b`, `Kepler-1040 b`, and `K04705.01` will definitively settle their companion colors and transit hosts.
