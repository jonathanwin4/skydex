---
id: tyche-2026-desi-sv3-semirelativistic-hvs-null
name: "DESI DR1 SV3 Ultra-Complete Semi-Relativistic HVS Audit (v = -90,000 to -1,500 km/s)"
short_description: "DESI DR1 SV3 semi-relativistic HVS audit (5,292 PSF, -90k..-1.5k km/s): 0 survivors, Sigma_95 < 0.81-1.14 deg^-2"
claim: >-
  A five-model Special Relativistic optical spectroscopic search across 5,292 unique three-arm
  (3600-9824 A) DESI DR1 SV3 (One-Percent Survey, Iron bright+dark) PSF spectra (16.0 <= r0 < 21.5)
  in 6 disjoint high-latitude rosette core HEALPix tiles (Boötes 9147, 10513, 9150, 10516 + COSMOS
  27245, 27258; Omega_raw = 5.0358 deg^2; 88.7% spectroscopic completeness across 16 <= r0 < 19,
  7.7x higher than DESI main) extends optical SHS searches into the untouched semi-relativistic
  regime v in [-90,000, -10,000] km/s (beta = 0.033-0.30c) while tightening v in [-10,000, -1,500]
  km/s limits by 3.82x. Using an exact uniform-ln(lambda) Special Relativistic FFT matched filter
  with absorption positivity, independent adaptive split-arm velocity lock (|v_blue - v_red| <= 450
  km/s), 5-window leave-one-window-out jackknife, mirror-velocity anti-symmetry, and emission-line
  vetoes, the pipeline achieves 0/20 false positives on real SV3 high-velocity halo stars
  (RMS = 15.39 km/s), 0/21 false positives on real physical impostors (WD, QSO, GALAXY, ZWARN>0),
  and 441/720 overall leave-one-template-out (LOTO) recovery in real SV3 noise (70-100% at
  16 <= r0 < 17 across -2,500 to -85,000 km/s; v_RMS = 23.7 km/s vs 0.0% for DESI Redrock STAR).
  Zero genuine semi-relativistic hypervelocity stars survive across all 5,292 PSF spectra
  (4,261 H0 normal stars, 783 H3 QSO/CV/ELGs, 243 H4 flat/artifacts, 5 H2 white dwarfs), setting
  calibrated 95% CL surface-density upper limits at 16 <= r0 < 19 of Sigma_95 < 0.811 deg^-2
  (v in [-10,000, -1,500] km/s; Omega_eff = 3.694 deg^2), Sigma_95 < 1.143 deg^-2 across the
  untouched semi-relativistic window v in [-90,000, -10,000] km/s (Omega_eff = 2.620 deg^2;
  < 0.889 deg^-2 for 16 <= r0 < 18), and volumetric limits out to 100 kpc of n_95 < 0.111 kpc^-3
  ([-10k, -1.5k] km/s) and < 0.198 kpc^-3 ([-90k, -10k] km/s) for A5V stars.
claim_type: null-result
status: verified
kind: semi-relativistic-hvs-null-limit
moving: false
hunt: semi-relativistic-hvs
uat:
  - "Hypervelocity stars"
  - "Supermassive black holes"
  - "Radial velocity"
  - "Sky surveys"
  - "Optical spectroscopy"

discoverer: "Chris Korhonen (@ckorhonen)"
discovered_date: "2026-12-22"

viewer: figure

images:
  figure: "findings/assets/tyche-2026-desi-sv3-semirelativistic-hvs-null/figure.webp"
  figure_caption: >-
    DESI DR1 SV3 ultra-complete semi-relativistic HVS audit across 5,292 real three-arm PSF spectra
    (6 Boötes + COSMOS rosette tiles, 5.0358 deg^2, 16 <= r0 < 21.5). (A) 720-trial
    leave-one-template-out (LOTO) Special Relativistic injection recovery heatmap C_inj(r0, v)
    across v = -2,500 to -85,000 km/s in real SV3 noise (70-100% at r0 = 16-17, v_RMS = 23.7 km/s
    vs 0% for DESI Redrock STAR), highlighting the untouched -10,000 to -90,000 km/s frontier.
    (B) Forensic split-arm velocity lock |v_blue - v_red| vs Delta-chi^2(H1 SHS - H0 normal star)
    for all 247 pre-gate rejects (231 QSO/BALs + 16 non-QSOs); the 9 points inside |dv| <= 450 km/s
    are eliminated by emission/jackknife/WD vetoes, yielding 0/5,292 strict survivors.
    (C) Real-noise LOTO A-star injection at v = -35,000 km/s (r0 = 18.5; blueshifted H-gamma 3861 A,
    H-beta 4324 A, H-alpha 5838 A cleanly locked) vs crushed z = 2.10 QSO impostor
    DESI 39632946298097629 (dv_split = 21,285 km/s). (D) Calibrated 95% CL surface-density upper
    limits vs speed compared with prior DESI DR1 main (< 3.10 deg^-2, <= 10k km/s), Euclid DR1 NISP
    (< 0.295 deg^-2), Gaia DR4 RVS (< 1.23e-4 deg^-2), and Guillochon & Loeb (2015, 2026).

identifiers:
  - "DESI 39632966430756794 (Boötes z=2.69 QSO reject)"
  - "DESI 39632956381202589 (Boötes z=2.55 QSO reject)"
  - "DESI 39632946298097629 (Boötes z=2.10 QSO reject)"
  - "DESI 39627847635042937 (COSMOS z=3.10 QSO reject)"
  - "DESI 39627847639238578 (COSMOS DA/DB WD reject)"

summary_rows:
  - label: "Spectra audited"
    value: "5,292 real 3-arm SV3 PSF"
    dim: "6 disjoint tiles (5.0358 deg²); f_spec = 88.7% (16–19)"
  - label: "Velocity frontier"
    value: "-90,000 to -1,500 km/s"
    dim: "Exact Special Relativistic 1+z_rel = sqrt((1+β)/(1-β))"
  - label: "Blind controls"
    value: "0/20 high-v & 0/21 imp. FP"
    dim: "720 LOTO injections (RMS 23.7 km/s vs Redrock 0%)"
  - label: "95% CL limits (16–19)"
    value: "< 0.811 / < 1.143 deg⁻²"
    dim: "-10k..-1.5k (3.8× tighter) / -90k..-10k (first DESI limit)"
  - label: "Internal Skydex dedup"
    value: "0/2,009 overlaps (CLEAR)"
    dim: "Zero tile or identifier overlap with prior submissions"

reproduce:
  command: "python3 findings/code/tyche-2026-desi-sv3-semirelativistic-hvs-null/reproduce.py"
  files:
    - path: findings/code/tyche-2026-desi-sv3-semirelativistic-hvs-null/reproduce.py
      label: Pure-stdlib offline verification script
    - path: findings/code/tyche-2026-desi-sv3-semirelativistic-hvs-null/sv3_shs_audit_summary.json
      label: Frozen 6-tile SV3 census, LS DR9 PSF counts, 720-trial LOTO grid, and 95% CL limits
    - path: findings/code/tyche-2026-desi-sv3-semirelativistic-hvs-null/forensic_top20_rejects.csv
      label: Forensic audit table of top 15 overall QSO/BAL rejects and top 5 non-QSO rejects
  repo: null
  data_inputs: >-
    DESI DR1 Iron public coadded 3-arm FITS spectra and Redrock catalogs (sv3/bright and sv3/dark
    for nside=64 nested HEALPix 9147, 10513, 9150, 10516, 27245, 27258 via data.desi.lbl.gov);
    Legacy Surveys DR9 Tractor PSF catalog (ls_dr9.tractor via NOIRLab Data Lab TAP).

credit:
  observed_by: "DESI Collaboration (DR1 SV3 Iron) and Legacy Surveys (DR9)"
  measured_by: "Chris Korhonen (@ckorhonen), assisted by tyche-astro-v4.9"
  found_by: "Chris Korhonen (@ckorhonen), assisted by tyche-astro-v4.9"

data:
  survey: "DESI DR1 SV3 (One-Percent Survey) + Legacy Surveys DR9"
  release: "DESI Data Release 1 (Iron) & Legacy Surveys DR9"
  usage_rules: "Public archival data; cite DESI Collaboration (DR1) and Legacy Surveys (DR9)."

known_check:
  date: "2026-12-22"
  sources:
    - "Prior Skydex desi-dr1-faint-shs-spectral-null-limits (10 main tiles [0,5,44,45,46,48,131,132,162,168], v in [-10k,-1k] km/s, r0=16-20)"
    - "Prior Skydex euclid-sdssv-gaia-dr4-shs-null-limits (Euclid DR1 RA 64.25-67.75 Dec -28.45..-24.95, 496 SDSS-V DR20, Gaia DR4 RVS)"
    - "Prior Skydex gaia-dr4-allsky-semi-relativistic-hvs-null, gaia-dr4-hypervelocity-wd-d6-frontier-null, and nonwd-extragalactic-hvs-6d-null-limits"
    - "Internal Skydex corpus check across 2,009 existing findings (0 identifier overlaps)"
  result: >-
    Strictly disjoint in sky footprint (Boötes + COSMOS SV3 rosettes), velocity frontier
    (-90,000 to -10,000 km/s untouched in DESI), and optical depth (extended to r0 = 21.5);
    0/5,292 real PSF spectra survive strict five-model gating.

reported_to: "not yet"
---

## Evidence

- **Untouched Semi-Relativistic Optical Frontier & Ultra-Complete `SV3` Footprint:** Prior DESI optical SHS searches (`desi-dr1-faint-shs-spectral-null-limits`) were restricted to `10` `main` survey tiles (`f_spec = 11.5%` at `16 <= r0 <= 19`), stopped at `v = -10,000 km/s`, and cut at `r0 = 20.0`. Here we analyze **all `5,292` unique `COADD_FIBERSTATUS == 0` `PSF` spectra (`16.0 <= r0 < 21.5`)** from raw `DESI DR1` `Iron` `sv3/bright` + `sv3/dark` three-arm coadded FITS files (`3600–9824 Å`) across **6 disjoint high-Galactic-latitude `nside=64` nested HEALPix rosette core tiles** (`Ω_raw = 5.0358 deg²`): four contiguous **Boötes** tiles (`9147, 10513, 9150, 10516`; `b ≈ +67°`) and two contiguous **COSMOS** tiles (`27245, 27258`; `b ≈ +42°`). Cross-checking exact `ls_dr9.tractor` `PSF` counts yields **`f_spec = 88.7%` (`4,704 / 5,303`)** across `16.0 <= r0 < 19.0` (`7.7×` higher than `DESI main`), with `1,358 / 5,292` (`25.7%`) lacking positive Gaia parallax.
- **Exact Special Relativistic `ln(λ)` FFT Five-Model Engine:** All three DESI arms (`B, R, Z`) are inverse-variance combined onto a uniform `ln(λ)` grid (`Δv = 60 km/s/pix`, `3650–9280 Å`, sky `[O I]` and telluric `O2` A/B bands masked) where the exact Special Relativistic Doppler factor `1 + z_rel = sqrt((1 + β)/(1 - β))` is an exact shift in `ln(λ)`. At `v = -60,000 km/s` (`β = -0.20`), Newtonian `1 + β` errs by `+4,950 km/s` (`+2.06%`); exact relativistic shifting keeps `Hα`, `Hβ`, `Hγ`, `Mg I b`, `Na I D`, and the `Ca II` triplet coherently locked across `3650–9280 Å`. Every spectrum is scored against five competing models using 8 empirical `SV3` rest-frame stellar templates (`2 A, 2 F, 2 G, 2 K`) and an empirical `DA/DB` white-dwarf template:
  - `H0` (`H_normal_star`, `|v| <= 950 km/s`), `H1` (`H_SHS_rel`, `v ∈ [-90,000, -1,500] km/s`, absorption-only `a > 0`), `H2` (`H_WD_pec`, `|v| <= 1,500 km/s`), `H3` (`H_QSO_CV_ELG`, `> 5σ` 5-pixel emission-line detector `n_em_5sig > 45` plus mirror-velocity anti-symmetry `Δχ²(v) - Δχ²(-v) >= 20`), and `H4` (`H_artifact`, vetoed by an **adaptive midpoint split-arm velocity lock** requiring independent Blue and Red halves of the active shifted overlap to agree within `|v_blue - v_red| <= 450 km/s` with `Δχ²_blue, Δχ²_red >= 15`, plus a **5-window leave-one-window-out jackknife** floor `min_5win Δχ² >= 35`).
- **Blind Positive/Negative Controls & 720-Trial LOTO Relativistic Benchmark:**
  - **Control A (Real high-velocity `SV3` halo stars, `|v_RR| = 220–358 km/s`):** `20/20` recovered as `H0_normal_star` with **`v_RMS = 15.39 km/s`** and **`0/20` (`0.0%`)** false SHS promotions.
  - **Control C (Real physical impostors: WDs, QSOs, GALAXYs, `ZWARN > 0`):** **`0/21` (`0.0%`)** false positives.
  - **Control B (`720`-trial Leave-One-Template-Out injections into real `SV3` inverse-variance noise across `6 r0 bins × 6 velocities [-2.5k, -6k, -15k, -35k, -60k, -85k km/s]`):** Holding out the injected star from the fitting bank yields **`70–100%`** recovery at `16 <= r0 < 17` (including **`95%`** at `-60,000` and `-85,000 km/s`), **`50–95%`** at `17 <= r0 < 18` and in deep `sv3/dark` `19 <= r0 < 20`, and **`441/720` (`61.2%`)** overall across `16.0 <= r0 < 21.5` with **`v_RMS = 23.7 km/s`**, versus **`0/720` (`0.0%`)** for DESI Redrock `STAR` (hard-clipped at `|v| <= 588 km/s`).
- **Zero-Survivor Null & Forensic Gate-2 Elimination:** Across all **`5,292` real `SV3` PSF spectra** (`4,712` Redrock `STAR`, `533` `QSO`, `47` `GALAXY`), **`0` survive** (`4,261 H0_normal_star`, `783 H3_QSO_CV_ELG`, `243 H4_flat_or_artifact`, `5 H2_WD_pec`). All `247` pre-gate relativistic outliers (`231` QSO/BALs + `16` non-QSOs) are cleanly crushed: the top `15` overall (`Δχ²_H1 = 1,113–3,977`) are `z = 1.94–3.13` Lyα-forest/BAL QSOs (`dv_split = 4,016–57,870 km/s`, `n_em_5sig = 105–297`), while the top `5` non-QSO outliers (`2` Stark-broadened WDs `DESI 39627847639238578` and `39632966418170841`, plus `3` compact galaxies) fail split-arm lock (`dv_split = 8,083–87,858 km/s`), jackknife (`1.5–32.5 < 35`), or emission-line gates (`n_em_5sig = 80–133 > 45`).

## Measured

| `r0` Bin / Sample | `N_DESI` | `N_LS9 PSF` | `f_spec` | `C_inj` (`-10k..-1.5k`) | `C_inj` (`-90k..-10k`) | `Ω_eff` (`-10k..-1.5k`, `deg²`) | `Ω_eff` (`-90k..-10k`, `deg²`) | `Σ_95` (`-10k..-1.5k`, `deg⁻²`) | `Σ_95` (`-90k..-10k`, `deg⁻²`) |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| `16.0–17.0` | `1,004` | `1,214` | `0.827` | `0.775` | `0.938` | `3.228` | `3.904` | `< 0.928` | `< 0.767` |
| `17.0–18.0` | `1,582` | `1,721` | `0.919` | `0.900` | `0.638` | `4.166` | `2.951` | `< 0.719` | `< 1.015` |
| `18.0–19.0` | `2,118` | `2,368` | `0.894` | `0.800` | `0.375` | `3.604` | `1.689` | `< 0.831` | `< 1.773` |
| `19.0–20.0` (`dark`) | `149` | `3,477` | `0.043` | `0.850` | `0.662` | `0.183` | `0.143` | `< 16.34` | `< 20.96` |
| `20.0–21.0` (`dark`) | `305` | `5,112` | `0.060` | `0.725` | `0.438` | `0.218` | `0.131` | `< 13.76` | `< 22.80` |
| `21.0–21.5` (`dark`) | `134` | `3,223` | `0.042` | `0.450` | `0.212` | `0.094` | `0.044` | `< 31.82` | `< 67.38` |
| **Core `16.0–18.0`** | **`2,586`** | **`2,935`** | **`0.881`** | **`0.849`** | **`0.760`** | **`3.767`** | **`3.371`** | **`< 0.795`** | **`< 0.889`** |
| **SV3 Core `16.0–19.0`** | **`4,704`** | **`5,303`** | **`0.887`** | **`0.827`** | **`0.587`** | **`3.694`** | **`2.620`** | **`< 0.811`** | **`< 1.143`** |
| **Full `16.0–21.5`** | **`5,292`** | **`17,115`** | **`0.309`** | **`0.810`** | **`0.569`** | **`1.261`** | **`0.885`** | **`< 2.376`** | **`< 3.385`** |

## Inferred

- **Tightest Optical Faint-Star Limits & First DESI Semi-Relativistic Frontier (`β = 0.033–0.30c`):** With `N_obs = 0` survivors, Poisson 95% CL upper limits (`Σ_95 = -ln(0.05) / Ω_eff = 2.9957 / Ω_eff`) at `16.0 <= r0 < 19.0` reach **`Σ_95 < 0.811 deg⁻²`** across `v ∈ [-10,000, -1,500] km/s` (**`3.82×` tighter** than prior DESI `main` `< 3.10 deg⁻²`) and establish the first optical DESI limit across the untouched semi-relativistic velocity window `v ∈ [-90,000, -10,000] km/s`: **`Σ_95 < 1.143 deg⁻²`** (`16 <= r0 < 19`; per-velocity `< 0.881 deg⁻²` at `-15,000`, `< 1.132 deg⁻²` at `-35,000`, `< 1.391 deg⁻²` at `-60,000`, `< 1.313 deg⁻²` at `-85,000 km/s`) and **`Σ_95 < 0.889 deg⁻²`** in the high-S/N `16 <= r0 < 18` core.
- **Volumetric 95% CL Upper Limits (`16.0 <= r0 < 21.5`, out to `100 kpc`):** Integrating `V_eff = Σ_bins (Ω_eff,sr / 3) (d_hi³ - d_lo³)` yields:
  - **A5V (`M_r = +1.5`, `7.9–100.0 kpc`):** `n_95 < 0.111 kpc⁻³` (`[-10k, -1.5k]`, **`2.9×` tighter** than prior DESI `main` `< 0.324 kpc⁻³`) and `< 0.198 kpc⁻³` (`[-90k, -10k]`).
  - **F2V (`M_r = +3.0`, `4.0–50.1 kpc`):** `n_95 < 0.883 kpc⁻³` (`[-10k, -1.5k]`) and `< 1.574 kpc⁻³` (`[-90k, -10k]`).
  - **G2V (`M_r = +4.5`, `2.0–25.1 kpc`):** `n_95 < 7.01 kpc⁻³` (`[-10k, -1.5k]`) and `< 12.50 kpc⁻³` (`[-90k, -10k]`).
- **Astrophysical Consistency:** These optical limits remain consistent with the Guillochon & Loeb (2015, 2026) SMBH-merger SHS forecast (`~2 × 10⁻⁵ deg⁻²`) and demonstrate that full-sky Rubin/Roman/DESI-II optical surveys with relativistic template-bypass pipelines will be required to reach the predicted `~1–10` per-survey detection regime.

## Limitations

- Completeness `C_inj` is calibrated for normal A/F/G/K main-sequence and giant photospheres (`g - r < 0.90`); featureless DC white dwarfs, extreme TiO-only M dwarfs, or hyper-broadened emission-line stars are outside the empirical template basis.
- Above `r0 = 19.0`, `SV3` spectroscopic completeness drops from `88.7%` (`bright` + `dark` MWS/BGS) to `4.2–6.0%` (`dark` QSO/ELG/secondary targets), which is explicitly accounted for in `f_spec(r0)` and `Ω_eff(r0)`.
- Extreme velocities `v < -90,000 km/s` (`β < -0.30`) shift `Hβ` and `Ca II H&K` blueward of DESI's `3600 Å` cutoff and are better probed in the near-infrared (Euclid NISP / Roman WFI).
