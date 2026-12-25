---
id: plato-lops2-gaia-dr4-companion-audit
name: "Pre-Launch Gaia DR4 Binary and Contamination Audit of 16,650 Bright FGK Stars in the PLATO LOPS2 Field"
batch_count: 2311
short_description: "Gaia DR4 8-table audit of 16,650 LOPS2 FGK stars: 5,974 NSS/RVS, 2,311 DR4-new <4\" pairs, 284 (1.71%) >=5% R_p bias"
claim: "Cross-matching 16,650 of 16,655 (99.97%; 16,649 unique Gaia DR4 IDs) magnitude-selected FGK stars with V <= 11.0 in the PLATO LOPS2 field (Boettner 2024, Zenodo 10.5281/zenodo.11428968, including 704 bright V <= 8.5 stars; no 50 ppm/hr PLATO noise cut applied, so this is a magnitude-selected LOPS2 FGK sample rather than the official PLATO P1/P2 target list) across eight ESA Gaia DR4 tables—after dropping GaiaSourceEnvironment target self-matches, spatially deduplicating GaiaSource x GaiaSourceEnvironment companions within 0.25 arcsec, and removing DR3-already-known companions—reveals 5,974 stars (35.88%; 280 with V <= 8.5) with an NSS orbit/acceleration/resolved-pair, RVS orbit, or >=2 double-lined RVS epochs, plus 2,311 stars (13.88%; 178 bright; 2,013 strict) with a DR4-new <4\" neighbor lacking an accepted DR3 match (union 7,338 stars = 44.07%; 1,056 of the 2,311 have Delta G > 8 and remain unverified, while 835 have Delta G <= 5). Among the 5,974 NSS/RVS binaries, RUWE > 1.4 flags only 795 (13.3%), whereas 1,383 have finite RUWE <= 1.4 and 3,796 have RUWE = NULL (94.4% of all 4,020 NULL RUWEs in the sample). Exclusively from spatially deduplicated DR4-new <4\" companions, 284 stars (1.71%; 18 bright; 173 strict; 262 using environment photometry; 801 for any <4\" neighbor) suffer >=5% planet-radius inflation (143 >=10%), and 268 (1.61%; 17 bright) suffer >=10% transit SNR loss under 1/D scaling (121 = 0.73% under photon-limited 1/sqrt(D)); 272/284 lie within 1.5\" and 0 shifted +30\" controls reach 5%. While NSS/RVS rates (35.9%, p = 0.62) and >=5% bias rates (1.71%, p = 0.40) do not vary with PLATO camera tier, DR4-new <4\" rates are non-uniform across 6/12/18/24 cameras (15.9%/12.8%/13.3%/11.1%, p = 8.5e-10)."
claim_type: archival survey
status: candidate
kind: exoplanet-target-catalog-audit
uat:
  - "Exoplanet systems"
  - "Binary stars"
  - "Space astrometry"
  - "Transit photometry"
  - "Spectroscopic binary stars"
moving: false
discoverer: "Brian Jordan (@bcjordan)"
discovered_date: "2026-12-22"
viewer: figure
images:
  figure: findings/assets/plato-lops2-gaia-dr4-companion-audit/plato_lops2_dr4_contamination_summary.webp
  figure_caption: "(a) RUWE state (NULL, <=1.4, >1.4) of the 5,974 NSS/RVS binaries and DR4-new neighbors split by Delta G <= 5 (835) vs. > 5 (1,476) across 16,650 LOPS2 FGK stars. (b) Separation vs. contrast of the brightest DR4-new neighbor, highlighting the 284 (1.71%) stars with >=5% radius inflation."
  crosshair: false
  cutout_label: "PLATO LOPS2 magnitude-selected FGK x Gaia DR4 spatially deduplicated companion audit"
  cutouts:
    - src: findings/assets/plato-lops2-gaia-dr4-companion-audit/plato_lops2_dr4_contamination_summary.webp
      label: "RUWE state by DR4 evidence (5,974 NSS/RVS; 835 Delta G <= 5; 1,476 Delta G > 5) and separation-contrast distribution of the 284 >=5% diluted stars"
    - src: findings/assets/plato-lops2-gaia-dr4-companion-audit/plato_lops2_dilution_hz_impact.webp
      label: "Spatially deduplicated radius-bias CCDF, camera-tier rates (NSS uniform p=0.62 vs DR4-new non-uniform p=8.5e-10), and all 284 >=5% diluted stars"
coords: null
identifiers:
  - "Gaia DR4 5479021820243653376"
  - "Gaia DR4 4722780982535868032"
  - "Gaia DR4 5286634051619528576"
  - "Gaia DR4 4869051595656758400"
summary_rows:
  - label: LOPS2 FGK sample
    value: "16,650 / 16,655 stars (V <= 11)"
    dim: "Magnitude-selected FGK stars (704 V <= 8.5; 16,649 unique DR4 IDs; no PLATO 50 ppm/hr noise cut)"
  - label: NSS / RVS binaries
    value: "5,974 stars (35.88% | 280 bright)"
    dim: "3,476 two-body, 1,372 accel, 1,414 resolved pair, 1,555 RVS orbit, 542 >=2 double-lined epochs"
  - label: RUWE > 1.4 blindspot
    value: "5,179 / 5,974 NSS/RVS missed"
    dim: "3,796 RUWE = NULL (94.4% of 4,020 NULLs) + 1,383 finite <=1.4; only 795 (13.3%) have RUWE > 1.4"
  - label: DR4-new <4\" neighbors
    value: "2,311 stars (13.88% | 178 bright)"
    dim: "Spatially deduplicated (0.25\"): 835 Delta G <= 5, 1,056 Delta G > 8 (unverified); +30\" E/N null 1.0%/1.1%"
  - label: DR4-new transit dilution
    value: "284 >=5% R_p (1.71%) | 143 >=10%"
    dim: "268 (1.61%) >=10% SNR loss (1/D), 121 (0.73%) photon (1/sqrt(D)); 173 strict; 272/284 <=1.5\", 0 shifted nulls"
reproduce:
  command: "python3 findings/code/plato-lops2-gaia-dr4-companion-audit/reproduce.py"
  files:
    - path: findings/code/plato-lops2-gaia-dr4-companion-audit/reproduce.py
      label: "Pure-stdlib verification of all spatially deduplicated counts, RUWE states, dilution thresholds (1/D & 1/sqrt(D)), shifted controls, and camera-tier chi-square tests"
    - path: findings/code/plato-lops2-gaia-dr4-companion-audit/summary.json
      label: "Complete spatially deduplicated 8-table audit counts, shifted +30\" East/North controls, and camera-tier statistics"
    - path: findings/code/plato-lops2-gaia-dr4-companion-audit/plato_lops2_p1_dr4_new_lt4.csv
      label: "All 2,311 spatially deduplicated LOPS2 FGK (V <= 11) stars with DR4-new <4\" neighbors absent from Gaia DR3"
    - path: findings/code/plato-lops2-gaia-dr4-companion-audit/plato_lops2_p2_dr4_flagged.csv
      label: "All 376 flagged bright LOPS2 FGK (V <= 8.5) stars with NSS/RVS multiplicity or DR4-new <4\" companions"
  repo: null
  data_inputs: "Magnitude-selected FGK stars (V <= 11.0, N = 16,655) in the PLATO LOPS2 field from Boettner (2024, Zenodo 10.5281/zenodo.11428968, LOPS2_targets.csv, derived from the all-sky PIC of Montalto et al. 2021); public ESA Gaia DR4 CDN Parquet archive (https://cdn.gea.esac.esa.int/Gaia/gdr4: GaiaSource, Source_environment/GaiaSourceEnvironment, Non-single_stars/NssTwoBodyOrbit, Non-single_stars/NssAccelerationAstro, Non-single_stars/NssResolvedPair, Spectroscopy/RvsEpochParametersDouble, Spectroscopy/RvsTwoBodyOrbit, Cross_match/Dr3Neighbourhood)."
credit:
  observed_by: "ESA Gaia Mission (Data Release 4); PLATO LOPS2 field compilation (Montalto et al. 2021; Nascimbeni et al. 2025; Boettner 2024)"
  measured_by: "Brian Jordan (@bcjordan), with AI-assisted catalog querying, spatial deduplication, dilution modeling, and verification"
  found_by: "Brian Jordan (@bcjordan), with AI-assisted analysis"
data:
  survey: "ESA Gaia Data Release 4 x PLATO LOPS2 Magnitude-Selected FGK Field Stars"
  release: "Gaia DR4 (2026-12) and Boettner (2024) LOPS2 FGK table (Zenodo 11428968)"
  usage_rules: "Public non-embargoed ESA Gaia DR4 and Zenodo data; derived tables and compressed WebP figures only."
known_check:
  date: "2026-12-22"
  sources:
    - "Daniel (2026, Zenodo 10.5281/zenodo.25228568): checked DR4 NSS multiplicity on a 204,567-star LOPS2 sky proxy (7.4% -> 15.0%)"
    - "All existing Skydex findings (0 prior PLATO LOPS2 Gaia DR4 audits; explicitly cites gaia-dr4-exoplanet-host-companions-ruwe-audit)"
    - "ESA Gaia DR4 Cross_match/Dr3Neighbourhood and 0.3\" DR3 positional exclusion check"
    - "Washington Double Star Catalog (VizieR B/wds/wds), AAVSO VSX, OpenAlex, and arXiv checks on top bright WDS pairs"
  result: "Zero prior Skydex entries audit bright FGK stars in the PLATO LOPS2 field across all eight Gaia DR4 tables. Extending Daniel (2026), we examine the bright end star by star with spatially deduplicated <4\" neighbor dilution, RUWE NULL vs. finite decomposition, and shifted East/North controls. Four of the brightest DR4-new pairs are known visual binaries in WDS (WDS 03327-6034, 04232-3620, 06425-6145, 06542-6228) with separations within 0.07\" of DR4."
reported_to: "not yet"
---

## Plain-language summary

ESA's PLATO mission will monitor bright Sun-like stars in its first southern field (`LOPS2`) using `15"` pixels that blend unrecognized close companions into transit light curves. Cross-matching `16,650` magnitude-selected FGK stars (`V <= 11.0`, including `704` with `V <= 8.5`) in the LOPS2 field across eight ESA Gaia DR4 tables—after spatially deduplicating `GaiaSource` and `GaiaSourceEnvironment` neighbors within `0.25"`—shows `5,974` (`35.9%`) have an NSS/RVS binary solution (of which `RUWE > 1.4` catches only `13.3%`, with `3,796` having `RUWE = NULL`), `2,311` (`13.9%`) have a DR4-new `<4"` neighbor lacking an accepted DR3 match, and **`284` stars (`1.71%`; `173` strict)** suffer `>=5%` planet-radius inflation from DR4-new companions alone.

## Sample & Spatial Deduplication Correction

Our sample comprises the `16,655` FGK stars with `V <= 11.0` (`705` with `V <= 8.5`) in the LOPS2 table of Boettner (2024, Zenodo `10.5281/zenodo.11428968`), derived from the all-sky PLATO input catalog (Montalto et al. 2021); `16,650` match Gaia DR4 (`16,649` unique DR4 `source_id`s). **Important sample caveat:** no `50 ppm/hr` noise criterion was applied, so this is a **magnitude-selected LOPS2 FGK sample** that overlaps—but does not reproduce—the official PLATO P1/P2 target catalogs (Montalto et al. 2026; Nascimbeni et al. 2026).

**Pipeline deduplication correction:** We combine `0.03"–4.0"` neighbors from `GaiaSource` and `GaiaSourceEnvironment`. Because `GaiaSourceEnvironment` assigns its own identifiers (including an entry for the target star itself) that do not match `GaiaSource` `source_id`s, we drop each target's self-entry and **merge companions spatially within `0.25"`** before summing flux dilution, flagging a neighbor as DR4-new only if DR4 gives it no accepted DR3 match (with a stricter cut also excluding any DR3 source within `0.3"`). An earlier revision of this audit merged `GaiaSource` and `GaiaSourceEnvironment` strictly by integer `source_id` (and contained `13` duplicate target `dr4_source_id` rows among `2,587` rows), which counted `615` rows (`600` unique rematched sources) at `>=5%` radius bias and produced an unphysical `+87.1%` binary bias on `Gaia DR4 5479021820243653376`. Of those `600` distinct sources, **`280` remain** after spatial deduplication (`206` had no genuinely DR4-new neighbor because the companion was already in DR3, and most of the rest had a single physical companion counted twice across the two tables). All numbers, CSVs, and figures below use the corrected spatially deduplicated dataset.

## Results

Across the `16,650` matched LOPS2 FGK stars (`704` bright `V <= 8.5`), **`5,974` (`35.88%`; `280` bright)** carry an orbital or spectroscopic binary indicator (`3,476` `NssTwoBodyOrbit`, `1,372` `NssAccelerationAstro`, `1,414` `NssResolvedPair`, `1,555` `RvsTwoBodyOrbit`, and `542` with `>=2` `RvsEpochParametersDouble` double-lined epochs), and **`7,338` (`44.07%`; `376` bright)** carry either an NSS/RVS indicator or a DR4-new `<4"` neighbor (`6,380` = `38.32%` restricting new neighbors to `ΔG <= 5`):

|Gaia DR4 Indicator (Spatially Deduplicated)|All `V <= 11.0` (`N = 16,650`)|Bright `V <= 8.5` (`N = 704`)|Notes / Controls|
|---|---:|---:|---|
|**NSS orbit, accel., pair, RVS orbit, or SB2 `>=2`**|**`5,974` (`35.88%`)**|**`280` (`39.77%`)**|Uniform across `6/12/18/24` cameras (`p = 0.62`)|
|`RUWE > 1.4` (all sample / NSS+RVS)|`1,922` (`11.54%`) / `795`|`80` (`11.36%`)|Catches only `13.3%` of `5,974` NSS/RVS binaries|
|`RUWE = NULL` (all sample / NSS+RVS)|`4,020` (`24.14%`) / **`3,796`**|`175` (`24.86%`)|`94.4%` of NULL RUWEs coincide with NSS/RVS; `1,383` have finite `<=1.4`|
|Resolved `<4"` neighbor (any DR4)|`4,074` (`24.47%`)|`213` (`30.26%`)|`+30"` E/N shifted controls: `12.9%` / `12.7%`|
|**DR4-new `<4"` neighbor (no DR3 match)**|**`2,311` (`13.88%`)**|**`178` (`25.28%`)**|`2,013` (`12.09%`) strict; `+30"` E/N controls: `1.0%` / `1.1%`|
|DR4-new `<4"` with `ΔG <= 5` / `ΔG > 8`|`835` (`5.02%`) / `1,056` (`6.34%`)|`39` / `84`|`ΔG > 8` cluster at `2"–3"` and remain unverified|
|**DR4-new `R_p` inflation `>=5%` ($\sqrt{D} \ge 1.05$)**|**`284` (`1.71%`)**|**`18` (`2.56%`)**|`173` (`1.04%`) strict; `262` env-phot; `801` (`4.81%`) any `<4"`; **`0` shifted nulls**|
|DR4-new `R_p` inflation `>=10%` ($\sqrt{D} \ge 1.10$)|`143` (`0.86%`)|`12` (`1.70%`)|Max clean (`ΔG >= 0`) radius factor `1.635`|
|**DR4-new `>=10%` SNR loss (`1/D`, $D \ge 1/0.9$)**|**`268` (`1.61%`)**|**`17` (`2.41%`)**|Photon-noise-limited (`1/√D`, $D \ge 1/0.81$): **`121` (`0.73%`; `11` bright)**|

**RUWE blindspot.** Among the `5,974` NSS/RVS binaries, `RUWE > 1.4` catches only `795` (`13.3%`): `1,383` have finite `RUWE <= 1.4`, and **`3,796` have `RUWE = NULL`** (`94.4%` of all `4,020` `RUWE = NULL` stars in the sample). Target-vetting pipelines must treat `RUWE = NULL` as an explicit trigger to inspect the NSS tables, never as zero.

**Dilution & shifted controls.** Shifting all `16,650` positions by `+30"` East and `+30"` North yields any `<4"` neighbor for `2,148` (`12.9%`) and `2,117` (`12.7%`) positions, a DR4-new `<4"` neighbor for `169` (`1.0%`) and `185` (`1.1%`), and **`0`** positions reaching `>=5%` radius bias. However, sky-shifted controls cannot measure diffraction-spike artifacts tied to bright stars; the `1,056` DR4-new neighbors with `ΔG > 8` cluster at `2"–3"` and should be treated as unverified, whereas the `835` with `ΔG <= 5` (and especially the `284` with `>=5%` radius bias) represent the actionable vetting set. Of the `284` stars with `>=5%` DR4-new radius bias (`284` unique DR4 IDs), `272` (`95.8%`) have their brightest new neighbor within `1.5"`, `279` have `ΔG >= 0`, and proper motions agree for `202`, disagree for `48`, and are missing for `34` (loose kinematic check, not proof of physical binding).

**Camera-tier non-uniformity.** While NSS/RVS binary fractions (`35.9%`, $\chi^2(3) = 1.77, p = 0.62$) and `>=5%` DR4-new radius-bias fractions (`1.71%`, $\chi^2(3) = 2.95, p = 0.40$) do not vary significantly across PLATO camera tiers (`6/12/18/24` cameras), the raw **DR4-new `<4"` neighbor rate is statistically non-uniform** (`1,085/6,817 = 15.9%` at `6` cam, `786/6,133 = 12.8%` at `12` cam, `183/1,379 = 13.3%` at `18` cam, and `257/2,321 = 11.1%` at `24` cam; $\chi^2(3) = 45.18, p = 8.5 \times 10^{-10}$), reflecting Galactic-latitude density gradients across the LOPS2 footprint.

Four of the brightest DR4-new diluted pairs are independently confirmed in the Washington Double Star Catalog (Mason et al. 2001) within `0.07"` of DR4 (showing "new in Gaia DR4" does not mean newly discovered, while confirming prior binaries entered the DR3-based LOPS2 table unscreened):

|`Gaia DR4` Source ID|Cam|`V`|`RUWE`|DR4-New Sep (`"`)|`ΔG`|Deduplicated `R_p` Bias|SB2 / WDS Confirmation|
|---|---:|---:|---:|---:|---:|---:|---|
|`4869051595656758400`|6|8.19|6.09|0.157|+0.020|**+41.1%** (`2` new)|`CPM`; WDS `04232-3620`|
|`5479021820243653376`|12|7.38|2.97|0.543|+0.275|**+33.3%** (`1` new)|`28`-ep SB2; WDS `06425-6145`|
|`4722780982535868032`|6|7.96|1.54|0.736|+0.322|**+32.0%** (`1` new)|`44`-ep SB2, `CPM`; WDS `03327-6034`|
|`5286634051619528576`|12|8.34|17.76|0.138|+0.631|**+24.9%** (`1` new)|WDS `06542-6228`|

## Discussion

Dilution estimates use Gaia `G`-band flux ratios rather than the PLATO bandpass, assume full aperture inclusion, and neglect any existing deblending in the official PLATO pipeline. Pre-launch vetting of LOPS2 targets should prioritize high-resolution imaging of the `284` stars with `>=5%` DR4-new radius bias and treat `RUWE = NULL` as an explicit flag to consult the Gaia DR4 NSS and `GaiaSourceEnvironment` tables.
