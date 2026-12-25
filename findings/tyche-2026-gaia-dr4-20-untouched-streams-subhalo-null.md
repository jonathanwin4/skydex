---
id: tyche-2026-gaia-dr4-20-untouched-streams-subhalo-null
name: "Five-Model ESA Gaia DR4 Subhalo-Perturbation Audit of 20 Untouched Ibata+21/24 Cold Halo Streams"
short_description: "5-model Gaia DR4 audit of 20 untouched Ibata+21/24 streams: GD-1/AAU controls recovered, 0/20 hits, 95% CL bounds"
claim: >-
  A five-model competing-hypothesis ESA Gaia DR4 audit of 22 cold Milky Way halo streams
  (986,398 unique stars across 2 blind positive controls — GD-1 and AAU-ATLAS — plus 20 previously
  unaudited Ibata+21/24 streams with 0% overlap against all 65+ streams audited in prior Skydex
  tidal-stream-kinks submissions; 344.2 deg of untouched high-latitude arc, 18/20 untruncated)
  blindly recovers GD-1 (SNR = 73.2, kink Delta-BIC = +36.4, gap Delta-BIC = +9.0/+15.0, northern
  spur Z = +8.8 sigma) and AAU-ATLAS (SNR = 23.4, kink Delta-BIC = +8.2), diagnoses and vetoes
  5/5 raw naive triggers via Gate-2 adversarial vetting (intact progenitors NGC 1851, NGC 7492,
  and Hydrus 1; New-2 endpoint-clamped symmetric flank spike; New-21 curved low-latitude gradient
  and TAP leaf truncation), and finds zero vetted dark-matter subhalo gaps, kinks, or spurs
  (0/20 untouched streams at Delta-BIC > 10). Calibrated 200-trial Monte Carlo synthetic
  injection-recovery across the 5 detected untruncated untouched streams (New-2, Gunnthra,
  Gaia-2, NGC 1851 tails, NGC 7492 tails; 91.5 deg = 9.55 kpc) yields 95% CL upper limits of
  < 0.1772 deg^-1 (< 1.2008 kpc^-1) for 2.5 deg, 85%-depleted gaps, < 0.1406 deg^-1
  (< 0.8968 kpc^-1) for complete 3.5 deg gaps, < 0.0614 deg^-1 (< 1.4512 kpc^-1) for 30-star
  off-track spurs, and < 0.0497 deg^-1 (< 1.1088 kpc^-1) for 50-star off-track spurs, while
  quantifying the Gaia DR4 (G <= 20.5) surface-density power floor across the remaining 13 sparse
  New-*/C-* streams.
claim_type: null-result
status: verified
kind: stellar-stream-perturbation-bounds
moving: false
hunt: tidal-stream-kinks

discoverer: "Chris Korhonen (@ckorhonen)"
discovered_date: "2026-12-22"

viewer: figure

images:
  figure: "findings/assets/tyche-2026-gaia-dr4-20-untouched-streams-subhalo-null/figure.webp"
  figure_caption: >-
    Five-model ESA Gaia DR4 subhalo-perturbation audit of 20 untouched Ibata+21/24 cold halo
    streams and 2 blind positive controls. (A) Blind recovery of GD-1 (SNR = 73.2) core density
    profile, H0 smooth Poisson fit, and Bonaca+19 -40 deg gap and northern spur zones (kink
    Delta-BIC = +36.4). (B) Peak competing-model Delta-BIC vs Gaia DR4 core SNR across all
    untruncated streams, separating positive controls from 0/20 vetted untouched hits. (C) Gate-2
    adversarial veto collapse of all 5 raw triggers (NGC 1851, NGC 7492, Hydrus 1 progenitor
    cores, New-2 flank background spike, and New-21 low-latitude gradient/truncation). (D)
    200-trial MC synthetic injection-recovery effective lengths L_eff and 95% CL upper limits
    (per deg and per kpc) across four subhalo perturbation classes.

identifiers:
  - "New-2"
  - "New-5"
  - "New-6"
  - "New-7"
  - "New-9"
  - "New-11"
  - "New-14"
  - "New-17"
  - "New-20"
  - "New-21"
  - "New-23"
  - "New-26"
  - "C-4"
  - "C-5"
  - "C-8"
  - "Gaia-2"
  - "Gunnthra"
  - "Hydrus"
  - "NGC 1851 stream"
  - "NGC 7492 stream"

uat:
  - "Stellar streams"
  - "Milky Way dark matter halo"
  - "Milky Way stellar halo"
  - "Dark matter"
  - "Tidal tails"

summary_rows:
  - label: Streams audited
    value: "22 streams · 20 untouched (986,398 DR4 stars)"
    dim: "0% overlap with 65+ prior Skydex streams; 344.2° untouched arc (18/20 untruncated)"
  - label: Blind controls
    value: "GD-1 (73.2σ) · AAU-ATLAS (23.4σ)"
    dim: "GD-1 kink ΔBIC=+36.4, gap +9.0/+15.0, spur +8.8σ; AAU-ATLAS kink ΔBIC=+8.2"
  - label: Gate-2 vetoes
    value: "0/20 untouched hits · 5/5 raw triggers vetoed"
    dim: "NGC 1851, NGC 7492 & Hydrus 1 progenitor cores; New-2 flank spike; New-21 b-grad/trunc"
  - label: 95% CL rate bounds
    value: "< 0.141 deg⁻¹ (gap) · < 0.050 deg⁻¹ (spur)"
    dim: "200-trial MC across 5 detected streams: L_eff=21.3° (3.5° gap) & 60.3° (50-star spur)"

reproduce:
  command: "python3 findings/code/tyche-2026-gaia-dr4-20-untouched-streams-subhalo-null/reproduce.py"
  files:
    - path: "findings/code/tyche-2026-gaia-dr4-20-untouched-streams-subhalo-null/reproduce.py"
      label: "Pure-stdlib offline verifier checking 0% Skydex overlap, positive controls, 5/5 Gate-2 vetoes, Poisson log-likelihood, and exact 95% CL bounds."
    - path: "findings/code/tyche-2026-gaia-dr4-20-untouched-streams-subhalo-null/results.json"
      label: "Frozen machine-readable 22-stream audit ledger, GD-1/AAU-ATLAS/detected stream profiles, Gate-2 veto ledger, and 200-trial MC completeness."
    - path: "findings/code/tyche-2026-gaia-dr4-20-untouched-streams-subhalo-null/streams_audit.csv"
      label: "Complete 22-stream Gaia DR4 summary table with competing-model Delta-BIC values and per-stream MC injection recovery fractions."
---

## Summary

Prior Skydex `tidal-stream-kinks` audits examined 65+ Milky Way streams, leaving 20 high-latitude (`|b| >= 15°`) Ibata et al. (2021, 2024) / Mateu (2023) `galstreams` cold streams unaudited (`New-2`, `New-5`, `New-6`, `New-7`, `New-9`, `New-11`, `New-14`, `New-17`, `New-20`, `New-21`, `New-23`, `New-26`, `C-4`, `C-5`, `C-8`, `Gaia-2`, `Gunnthra`, `Hydrus`, `NGC 1851`, `NGC 7492`).

We query **986,398 unique ESA Gaia DR4 stars** (`G <= 20.5`, `RUWE < 1.4`) across these 20 untouched streams (`344.2°` arc; `18/20` untruncated) plus 2 blind positive controls (`GD-1`, `AAU-ATLAS`) using spatial-index-forced `CIRCLE` tiles (`r <= 3.8°`). Every stream is evaluated with a 5-model competing-hypothesis framework (`H1_gap`, `H1_kink`, `H1_spur` vs `H0_linear`, `H0_quad`, `H2_flank_bg`, `H2_field`), requiring true competing `Delta-BIC > +10`, endpoint unclamping, and progenitor masking (`r <= 0.65°`). Both positive controls are blindly recovered (`GD-1`: `73.2σ`, kink `+36.4`, gap `+9.0/+15.0`, spur `+8.8σ`; `AAU-ATLAS`: `23.4σ`, kink `+8.2`), all **5/5 raw triggers are vetoed**, and **0/20 untouched streams** yield vetted subhalo perturbations.

## Key Audit & Gate-2 Veto Summary

| Stream | Role | Arc ($^\circ$/kpc) | Core (SNR) | Best $\Delta$BIC | Outcome / Gate-2 Veto |
|---|---|---|---:|---:|---|
| **`GD-1`** | Control | 60.4 / 8.75 | 938 (**73.2**) | **+36.4** (kink) | **Recovered** (Bonaca+19 kink/gap/spur) |
| **`AAU-ATLAS`** | Control | 40.8 / 16.30 | 396 (**23.4**) | **+8.2** (kink) | **Recovered** (Li+21/Tavangar+26 kink) |
| `NGC 1851` | Untouched | 8.8 / 1.85 | 251 (4.0) | +4.6 (spur) | **Vetoed raw +2847.8**: GC core (`r≤0.65°`) + halo |
| `NGC 7492` | Untouched | 8.1 / 3.45 | 130 (3.0) | +6.3 (gap) | **Vetoed raw +149.3**: GC core (`r≤0.65°`), `H2` |
| `New-2` | Untouched | 40.0 / 1.40 | 52 (2.8) | −2.3 (kink) | **Vetoed raw +38.8**: endpoint flank spike (`H2_flank_bg`) |
| `Gunnthra` / `Gaia-2` | Untouched | 34.6 / 2.85 | 467 (2.4–2.7) | +0.2 (spur) | **Null** (flat profiles & flanks) |
| `Hydrus` | Untouched | 6.0 / 1.57 | 248 (−3.4) | +8.8 (gap) | **Vetoed raw +10.2**: `Hydrus 1` UFD (`r≤0.65°`) |
| `New-21` / `New-26` | Untouched | 19.6 / 2.60 | 2,289 (−1.6–3.4) | +225.3 (excl.) | **Excluded**: low-`|b|` gradient + TAP 50k truncation |
| 12 Sparse Streams | Untouched | 196.3 / 11.10 | 0–40 (≤2.0) | ≤ +0.8 | **Below Gaia DR4 `G≤20.5` floor** (see `streams_audit.csv`) |

## Calibrated 95% CL Upper Limits & Limitations

200-trial MC synthetic injections across the **5 detected untruncated untouched streams** (`New-2`, `Gunnthra`, `Gaia-2`, `NGC 1851` tails, `NGC 7492` tails; `91.5° = 9.55 kpc`) at `ΔBIC > +10` yield:

| Perturbation Class | `L_eff` | 95% CL Upper Limit (`deg⁻¹`) | 95% CL Upper Limit (`kpc⁻¹`) |
|---|---:|---:|---:|
| Gap (`2.5°` FWHM, `85%`-depleted) | `16.91°` (`2.49 kpc`) | **`< 0.1772`** | **`< 1.2008`** |
| Gap (`3.5°` FWHM, `100%`-depleted) | `21.31°` (`3.34 kpc`) | **`< 0.1406`** | **`< 0.8968`** |
| Off-track spur (`30` / `50` stars, `4°`) | `48.78°` / `60.26°` | **`< 0.0614` / `< 0.0497`** | **`< 1.4512` / `< 1.1088`** |

**Limitations**: (1) 13/18 untruncated untouched streams fall below `SNR = 2.0` at Gaia DR4's `G <= 20.5` cutoff (faint MSTO or nearby red-dwarf groups like `New-5`/`New-20`), requiring Rubin LSST / Euclid / DECam depth for gap sensitivity; (2) `r <= 0.65°` progenitor masking around `NGC 1851`, `NGC 7492`, and `Hydrus 1` leaves inner tidal radii unprobed; (3) `New-21` and `New-26` are excluded due to 50,000-row TAP leaf truncation.
