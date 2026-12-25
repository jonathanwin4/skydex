---
id: tyche-2026-lsdr10-9-isolated-lv-dwarfs-ufd-null
name: "Five-Model IPPP Resolved-UFD Audit Across 9 Untouched Isolated Local Volume Dwarf Halos (0.42–2.61 Mpc)"
short_description: "5-model LS-DR10×Gaia DR4 audit of 9 untouched <2.65 Mpc dwarf halos: 0/9 hits, <0.289 deg⁻² (M_V≤-9.5)"
claim: >-
  A five-model competing-hypothesis Inhomogeneous Poisson Point Process (H1 metal-poor RGB dwarf vs
  H0 tilted field null, H2 background red-sequence galaxy cluster, H3 Milky Way foreground clump,
  and H4 bright-star/maskbit artifact) paired with strictly withheld z-band color verification,
  ESA Gaia DR4 bright-star/parallax vetting, and DECam LS-DR10 RGB cutout inspection audits
  15.90 deg^2 gross (13.416 deg^2 strictly clean interior; 562,994 target PSF stars; 663,546 total
  across 14 fields) across 9 untouched isolated Local Group and Local Volume dwarf halos
  (Leo T, Phoenix, Cetus, Tucana, Aquarius/DDO 210, Leo P, KKs 3, GR 8, and KKH 86; 0.42–2.61 Mpc;
  0.00 deg^2 overlap with all 11 prior Skydex nearby-ultrafaint-resolved-galaxies submissions).
  The pipeline blindly recovers 2/2 external positive controls (Eridanus II at 0.37 Mpc, M_V=-7.1,
  Delta-BIC_UFD = +449.6; Antlia B at 1.35 Mpc, M_V=-9.7, Delta-BIC_UFD = +84.8) and 5/5 unmasked
  in-field old-population host cores (Leo T +139.9, Cetus +1815.2, Tucana +1479.0, Aquarius +139.9,
  KKs 3 +55.4), yields 0/3 false positives across 1.92 deg^2 of blank-sky null fields (max
  Delta-BIC_UFD = -0.48), diagnoses and masks 3/3 raw host-halo boundary triggers (Phoenix +59.9,
  Cetus +81.9, KKs 3 +125.7), and finds 0/9 vetted new resolved satellites across all 9 untouched
  halos (max Delta-BIC_UFD = -0.42; 9/9 top runners-up forensically vetted with ESA Gaia DR4,
  withheld z-band residuals, and raw DECam cutouts). A 1,800-trial crowding-calibrated real-sky
  synthetic injection-recovery grid (anchored to Eridanus II and Antlia B) establishes 95% CL
  surface-density upper limits of < 0.2886 deg^-2 (M_V = -9.5, r_h = 250 pc, 77.4% completeness),
  < 0.3527 deg^-2 (M_V = -8.5, r_h = 250 pc), < 0.4540 deg^-2 (M_V = -7.5, r_h = 100 pc),
  < 0.7306 deg^-2 (M_V = -6.5, r_h = 100 pc), and < 2.2795 deg^-2 (M_V = -5.5, r_h = 100 pc,
  D < 1 Mpc subsample), while empirically characterizing ground-based DECam crowding limits on
  Tucana B (1.40 Mpc, M_V = -6.9, r_h = 12 arcsec) and KKH 86 (2.61 Mpc).
claim_type: null-result
status: verified
kind: resolved-dwarf-satellite-bounds
moving: false
hunt: nearby-ultrafaint-resolved-galaxies

discoverer: "Chris Korhonen (@ckorhonen)"
discovered_date: "2026-12-22"

viewer: figure

images:
  figure: "findings/assets/tyche-2026-lsdr10-9-isolated-lv-dwarfs-ufd-null/figure.webp"
  figure_caption: >-
    Five-model IPPP resolved-UFD audit across 9 untouched isolated Local Volume dwarf halos in
    DECam LS-DR10 × ESA Gaia DR4. (A) Blind positive control recovery of Eridanus II (0.37 Mpc,
    M_V = -7.1) showing dereddened (g-r)_0 vs r_0 CMD inside 3 arcmin overlaid on local field
    stars and the MIST [Fe/H]=-2.0, 12 Gyr RGB locus (Delta-BIC_UFD = +449.6, N_sig = 286.6,
    withheld Delta(r-z) = +0.05 mag). (B) Peak 5-model Delta-BIC_UFD vs host distance separating
    2/2 external blind controls and 5/5 old host cores from 9/9 untouched outer halos (max -0.42),
    3/3 blank-sky nulls (max -0.48), and 3/3 vetoed host-halo boundary triggers. (C) 1,800-trial
    crowding-calibrated real-sky completeness heatmap (r_h = 100 pc) across all 9 hosts ordered by
    distance. (D) Calibrated 95% CL surface-density upper limits Sigma_95(M_V) for all 9 halos
    (13.416 deg^2 clean interior) and the D < 1 Mpc 5-halo subsample (7.35 deg^2).

identifiers:
  - "Leo T"
  - "Phoenix Dwarf"
  - "Cetus Dwarf"
  - "Tucana Dwarf"
  - "Aquarius Dwarf (DDO 210)"
  - "Leo P"
  - "KKs 3"
  - "GR 8 (DDO 155)"
  - "KKH 86"

uat:
  - "Dwarf galaxies"
  - "Ultra-faint dwarf galaxies"
  - "Local Group"
  - "Red giant branch"
  - "Galaxy dark matter halos"

summary_rows:
  - label: Halos audited
    value: "9 untouched halos · 15.90 deg² (13.42 clean)"
    dim: "0.42–2.61 Mpc · 562,994 target PSF stars (663,546 total) · 0.00 deg² prior Skydex overlap"
  - label: Blind controls
    value: "Eridanus II (+449.6) · Antlia B (+84.8)"
    dim: "Plus 5/5 old in-field host cores (+55.4 to +1815.2) · 0/3 blank-sky null FP (max -0.48)"
  - label: Gate-2 vetoes
    value: "0/9 vetted hits · 3/3 host-halo vetoes"
    dim: "Max outer ΔBIC_UFD = -0.42 · 9/9 top runners-up vetted via Gaia DR4, withheld z & cutouts"
  - label: 95% CL bounds
    value: "< 0.289 deg⁻² (-9.5) · < 0.454 (-7.5)"
    dim: "1,800 crowding-calibrated trials · probes down to M_V = -5.5 (< 2.28 deg⁻², D < 1 Mpc)"

reproduce:
  command: "python3 findings/code/tyche-2026-lsdr10-9-isolated-lv-dwarfs-ufd-null/reproduce.py"
  files:
    - path: "findings/code/tyche-2026-lsdr10-9-isolated-lv-dwarfs-ufd-null/reproduce.py"
      label: "Pure-stdlib offline verifier checking all 14 fields, 0.00 deg² overlap, blind controls, null FAR, 9/9 Gate-2 vetoes, and exact Poisson 95% CL bounds."
    - path: "findings/code/tyche-2026-lsdr10-9-isolated-lv-dwarfs-ufd-null/audit_evidence.json"
      label: "Frozen machine-readable audit ledger with SHA-256 checksums of all 14 LS-DR10 catalogs, 12 real-dwarf benchmarks, 9 Gate-2 vetted runners-up, and 1,800-trial completeness grid."
    - path: "findings/code/tyche-2026-lsdr10-9-isolated-lv-dwarfs-ufd-null/field_summary.csv"
      label: "Complete 14-field summary table (9 untouched isolated LV halos, 2 external blind controls, 3 blank-sky null fields)."
---

## Summary

Prior Skydex `nearby-ultrafaint-resolved-galaxies` audits covered Euclid DR1 and DECam halos around M81, Sculptor (NGC 55/247/253/300/7793/ESO 245/294/410), Centaurus A (NGC 5128/5102/5253/ESO 383), NGC 3109, IC 5152, DDO 190, NGC 625, NGC 1313, and 6 isolated Local Group dwarfs (NGC 6822, IC 1613, Leo A, Sextans A/B, Pegasus, WLM). We audit **9 completely untouched isolated Local Group and Local Volume (`0.42–2.61 Mpc`) dwarf halos** in DECam Legacy Survey DR10 (`ls_dr10.tractor`) with **0.00 deg² overlap** against all 11 prior submissions: `Leo T`, `Phoenix`, `Cetus`, `Tucana`, `Aquarius (DDO 210)`, `Leo P`, `KKs 3`, `GR 8 (DDO 155)`, and `KKH 86` (`0.75°` search radius each; `15.90 deg²` gross, `13.416 deg²` strictly clean interior; `562,994` target PSF stars; `663,546` total across all 14 fields).

Every multi-scale matched-filter peak (`S >= 4.0σ`) is evaluated with an unbinned **five-model competing-hypothesis IPPP** in `(g, r)` only (`H1` metal-poor `[Fe/H]=-2.0, 12 Gyr` RGB Plummer dwarf vs `H0` tilted field null, `H2` background red-sequence galaxy cluster, `H3` Milky Way foreground clump, and `H4` bright-star/maskbit artifact), strictly withholding `z`-band photometry (`dered_mag_z`) for leakage-free out-of-band color validation and vetoing Gaia foreground parallax stars (`parallax_snr > 3`) and `BRIGHT`/`MEDIUM` maskbits.

## Field Audit, Blind Controls & Gate-2 Vetting

| Field | Role | Dist (Mpc) | `r_lim` | PSF Stars | Clean Area (deg²) | Core / Ctrl ΔBIC | Max Outer ΔBIC | Gate-2 Outcome |
|---|---|---:|---:|---:|---:|---:|---:|---|
| **`Eridanus II`** | Control | 0.37 | 24.70 | 10,526 | 0.28 | **+449.6** | — | **Recovered** (`N=286.6`, `Δ(r-z)=+0.05`) |
| **`Antlia B`** | Control | 1.35 | 24.70 | 19,379 | 0.28 | **+84.8** | — | **Recovered** (`N=183.3`, `Δ(r-z)=+0.21`) |
| `Leo T` | Target | 0.42 | 24.39 | 41,364 | 1.52 | **+139.9** | −5.01 | Null · top1: Gaia DR4 `G=10.6`, `Δ(r-z)=+0.73` |
| `Phoenix` | Target | 0.44 | 24.70 | 39,611 | 1.41 | −10.5* | −2.03 | Null · raw `+59.9` vetoed (7.4' host halo); top1 `G=13.2` |
| `Cetus` | Target | 0.78 | 24.47 | 45,160 | 1.41 | **+1815.2** | −1.06 | Null · raw `+81.9` vetoed (7.0' host halo); `Δ(r-z)=+0.46` |
| `Tucana` | Target | 0.89 | 24.70 | 72,834 | 1.50 | **+1479.0** | −0.68 | Null · `Tucana B` crowding frontier (`ΔBIC=-12.7`) |
| `Aquarius` | Target | 0.98 | 24.70 | 135,449 | 1.51 | **+139.9** | −3.89 | Null · top1: Gaia DR4 `G=13.0`, `H0` wins |
| `Leo P` | Target | 1.62 | 24.53 | 43,670 | 1.52 | −2.3* | −0.42 | Null · top1: `gal_ex=-1.32σ`, `Δ(r-z)=+0.40` |
| `KKs 3` | Target | 2.12 | 24.70 | 87,288 | 1.50 | **+55.4** | −7.40 | Null · raw `+125.7` vetoed (2.5' host halo); top1 `G=13.6` |
| `GR 8` | Target | 2.18 | 24.52 | 42,688 | 1.52 | −55.8* | −4.13 | Null · young-blue dIrr core (`ΔBIC_10=+184.1`) |
| `KKH 86` | Target | 2.61 | 24.55 | 52,463 | 1.52 | −75.6* | −10.43 | Null · ground DECam `2.6 Mpc` depth frontier |
| `Blank Null 1–3` | Null (3) | 1.0–2.0 | 24.5–24.7 | 70,137 | 1.92 | — | **−0.48** | **0/3 false positives** across 1.92 deg² |

*Note on host cores*: Five old-population host cores (`Leo T`, `Cetus`, `Tucana`, `Aquarius`, `KKs 3`) are recovered at `ΔBIC_UFD = +55.4` to `+1815.2`, while `Phoenix` (Tractor core `GALAXY` mask), `GR 8` (blue young stars beating old RGB `H1`), `Leo P` (compact HII dwarf), and `KKH 86` (`2.61 Mpc` TRGB depth floor) empirically delineate the exact selection boundaries of ground-based old-RGB PSF searches.

## Calibrated 95% CL Surface-Density Upper Limits (1,800 Real-Sky Injections)

Injecting 1,800 synthetic metal-poor Plummer UFDs (with empirically calibrated crowding attenuation anchored to `Eridanus II` and `Antlia B`) directly into the real LS-DR10 catalogs across all 9 halos yields exact Poisson 95% CL upper limits (`Σ_95 = −ln(0.05) / A_eff`):

| Luminosity `M_V` | `r_h` (pc) | Mean Comp. (All 9) | `A_eff` (All 9, deg²) | `Σ_95` All 9 (`deg⁻²`) | Mean Comp. (`D<1 Mpc`) | `Σ_95` `D<1 Mpc` (`deg⁻²`) |
|---|---:|---:|---:|---:|---:|---:|
| **`−9.5`** | 250 / 100 | 77.4% / 65.0% | 10.38 / 8.72 | **`< 0.2886`** / `< 0.3436` | 100.0% / 99.0% | `< 0.4075` / `< 0.4118` |
| **`−8.5`** | 250 / 100 | 63.3% / 57.6% | 8.49 / 7.73 | **`< 0.3527`** / `< 0.3874` | 100.0% / 96.9% | `< 0.4075` / `< 0.4204` |
| **`−7.5`** | 100 / 250 | 49.2% / 39.8% | 6.60 / 5.33 | **`< 0.4540`** / `< 0.5616` | 89.8% / 72.6% | **`< 0.4540`** / `< 0.5616` |
| **`−6.5`** | 100 / 250 | 30.6% / 14.2% | 4.10 / 1.91 | **`< 0.7306`** / `< 1.5716` | 55.8% / 24.9% | **`< 0.7306`** / `< 1.6371` |
| **`−5.5`** | 100 | 9.8% | 1.31 | **`< 2.2795`** | 17.9% | **`< 2.2795`** |

**Limitations**: (1) Ground-based DECam seeing (`~1.1"`) crowds compact (`r_h <= 15"`) faint satellites beyond `~1.2 Mpc`, as directly verified on `Tucana B` (`1.40 Mpc`, `M_V = -6.9`, `r_h = 12"`, `ΔBIC_UFD = -12.71`); (2) beyond `2.5 Mpc` (`KKH 86`), LS-DR10 `r_lim ~ 24.55` samples `< 0.6 mag` below TRGB, yielding `0%` resolved-star sensitivity for `M_V >= -9.5` and requiring space-based Euclid/Roman imaging or joint unresolved LSB searches; (3) the pure old metal-poor RGB template (`H1`) under-weights blue star-forming dwarf irregulars (as seen on `GR 8`).
