---
id: vlti-gravity-gaia-dr4-calibrator-audit
name: "9.16-Year ESO VLTI/GRAVITY Calibrator Multiplicity Audit with Gaia DR4 (351 Unlisted Sources)"
batch_count: 351
short_description: "351 unlisted Gaia DR4 VLTI/GRAVITY calibrators (377 entries / 361 sources) linked to 2,990 distinct ESO science files"
claim: "Cross-matching the ESO VLTI/GRAVITY ObsCore archive (27,955 public files from 2016 Oct to 2026 Dec: 5,679 calibrator STD files spanning MJD 58029.33-61374.99 = 9.16 yr clustered into 1,905 pointing entries—1,863 matching 1,805 distinct Gaia DR4 sources—paired with 22,276 non-STD science files) against five ESA Gaia DR4 multiplicity tables identifies 377 pointing entries (19.8%), corresponding to 361 distinct Gaia DR4 sources, with an NSS orbit (155 entries / 146 sources confirmed plus 47 entries / 45 sources carrying Gaia alternative, poorly constrained, or scan-angle-affected orbit types), >=5-sigma acceleration (129 entries / 127 sources), or <2.5\" companion candidate (46 entries / 43 sources), after removing HD 117176 (70 Vir, whose 116.83 d DR4 SB1 orbit is its known 7.4 M_Jup exoplanet) and annotating HD 35850 (AF Lep) for possible planetary acceleration. Exactly 367 entries (351 distinct Gaia DR4 sources; 323 observed only in single-field mode, with 28 of 361 observed in dual-field mode including 9 vetted Nowak et al. 2024 dual-field binaries) are unlisted in JMMC BadCal. Summing calibrator-science pairings across the 377 flagged entries yields 3,898 links corresponding to 2,990 distinct science files (2,881 linked to unlisted entries; 953 where every linked calibrator is flagged). Tabulated high-tier flags recover 10/20 (50.0%) DR4-matched BadCal controls vs. 367/1,843 (19.9%) of other matched calibrators (Fisher p = 0.0027), while adding RUWE/IPD recovers 17/20 (85.0%) against a 62.6% base rate (62.4% non-BadCal, binomial p = 0.028 / Fisher p = 0.038). RUWE is NULL for 277/361 sources (288/377 entries) and finite <=1.4 for 51/361 (52/377; 51/84 = 60.7% finite-only miss rate). A separate 43-file JMMC OiDB OIFITS2 closure-phase check classifies 22 asymmetric, 12 marginal (down to 4.28 deg on HR 6819), and 9 clean, while noting that 1 of 4 epochs of the dark-companion comparison system Gaia BH3 was classed asymmetric at |CP|_95 = 171.47 deg."
claim_type: archival survey
status: candidate
kind: interferometric-calibrator-audit
uat:
  - "Long baseline interferometry"
  - "Binary stars"
  - "Space astrometry"
  - "Calibration"
moving: false
discoverer: "Brian Jordan (@bcjordan)"
discovered_date: "2026-12-22"
viewer: figure
images:
  cutout: findings/assets/vlti-gravity-gaia-dr4-calibrator-audit/hero_hd103125_gravity_oifits_obsidian.webp
  cutout_label: "HD 103125 (G = 6.20, 0.295\" Gaia DR4 pair, 232 linked SCI files) · DSS2 starfield & 43-file VLTI/GRAVITY OIFITS2 closure-phase vs. V^2 check"
  scale_label: "351 unlisted Gaia DR4 sources (377 entries / 361 sources) · 2,990 distinct SCI files"
  figure: findings/assets/vlti-gravity-gaia-dr4-calibrator-audit/gravity_calibrator_contamination_audit.webp
  figure_caption: "(a) The 361 distinct flagged Gaia DR4 sources by strongest evidence (orbit, alternative/poorly-constrained/scan-angle orbit, acceleration, resolved) and RUWE state. (b) Flagged fraction of BadCal controls (10/20 high-tier, 17/20 any-tier) vs. other matched calibrators (19.9% / 62.4%)."
  crosshair: false
coords: null
identifiers:
  - "HD 103125"
  - "HD 114461"
  - "HD 101531"
  - "HD 31464"
  - "HD 140483"
  - "HD 141922"
summary_rows:
  - label: ESO GRAVITY census
    value: "1,905 entries · 1,805 Gaia DR4 IDs"
    dim: "27,955 ObsCore files (5,679 STD over 9.16 yr + 22,276 SCI); 1,863 entries match 1,805 unique sources"
  - label: tabulated multiplicity
    value: "377 entries / 361 unique sources"
    dim: "146 orbit + 45 alt/poor/scan-angle orbit + 127 accel + 43 resolved (70 Vir removed; AF Lep noted)"
  - label: unlisted in JMMC BadCal
    value: "367 entries / 351 unique sources"
    dim: "323 unlisted single-field-only sources (28/361 dual-field, 9 Nowak+24); 345/377 entries in JSDC"
  - label: distinct linked SCI files
    value: "2,990 distinct SCI (3,898 links)"
    dim: "2,881 distinct SCI files linked to unlisted entries; 953 where every linked calibrator is flagged"
  - label: BadCal control vs base
    value: "10/20 high-tier · 17/20 any-tier"
    dim: "High-tier 50.0% vs 19.9% other (p=0.0027); any-tier 85.0% vs 62.6% base rate (p=0.028)"
  - label: DR4 RUWE state (361 src)
    value: "277 NULL · 51 <=1.4 · 33 >1.4"
    dim: "328/361 (90.9%) <=1.4 or NULL; finite-only miss rate 51/84 (60.7%; 52/89 = 58.4% by entry)"
reproduce:
  command: "python3 findings/code/vlti-gravity-gaia-dr4-calibrator-audit/reproduce.py"
  files:
    - path: findings/code/vlti-gravity-gaia-dr4-calibrator-audit/reproduce.py
      label: "Pure-stdlib verification of all deduplicated entry/source counts, 70 Vir exclusion, AF Lep annotation, BadCal Fisher/binomial tests, and OIFITS2 checks"
    - path: findings/code/vlti-gravity-gaia-dr4-calibrator-audit/contaminated_calibrators_377.csv
      label: "Complete deduplicated 377-entry (361 unique Gaia DR4 sources) catalog with evidence tier, alternative-orbit tags, dual-field flags, and AF Lep note"
    - path: findings/code/vlti-gravity-gaia-dr4-calibrator-audit/gravity_calibrators_census_1905.csv
      label: "Full 1,905-pointing ESO VLTI/GRAVITY x Gaia DR4 audit ledger"
    - path: findings/code/vlti-gravity-gaia-dr4-calibrator-audit/oifits_screening_43.csv
      label: "Direct OIFITS2 closure-phase and V^2 screening measurements across 43 calibrated JMMC OiDB GRAVITY files"
    - path: findings/code/vlti-gravity-gaia-dr4-calibrator-audit/summary.json
      label: "Deduplicated summary counts, distinct science file totals (2,990 / 2,881 / 953), BadCal control matrix, and OIFITS2 notes"
  repo: null
  data_inputs: "ESO Archive TAP ObsCore (archive.eso.org/tap_obs, instrument_name='GRAVITY', 27,955 public files spanning 2016-2026); ESA Gaia DR4 HEALPix Parquet archive (cdn.gea.esac.esa.int/Gaia/gdr4: GaiaSource, NssTwoBodyOrbit, NssAccelerationAstro, NssMultipleOrbits, GaiaSourceEnvironment); JMMC BadCal (173 official entries); VizieR JSDC v2 (II/346/jsdc_v2), HD-HIP Cross Index (IV/27A/catalog, I/239/hip_main), and WDS (B/wds/wds); 43 calibrated VLTI/GRAVITY OIFITS2 files from 6 JMMC OiDB collections (oidb.jmmc.fr)."
credit:
  observed_by: "ESO Very Large Telescope Interferometer (VLTI/GRAVITY public archive); ESA Gaia Mission (Data Release 4); JMMC OiDB contributors"
  measured_by: "Brian Jordan (@bcjordan), with AI-assisted archive querying, deduplication, and OIFITS2 verification pipelines"
  found_by: "Brian Jordan (@bcjordan), with AI-assisted analysis"
data:
  survey: "ESO VLTI/GRAVITY ObsCore x ESA Gaia Data Release 4 x JMMC BadCal / OiDB"
  release: "ESO TAP ObsCore (2016 Oct - 2026 Dec, queried 2026-12-22), Gaia DR4 (2026-12), JMMC BadCal & OiDB (2026-12-22)"
  usage_rules: "Public non-embargoed ESO ObsCore metadata, ESA Gaia DR4, JMMC BadCal/OiDB, and VizieR catalogs; derived tables and compressed WebP figures only."
known_check:
  date: "2026-12-22"
  sources:
    - "Official JMMC BadCal database (173 bad interferometric calibrators; 21 matched within 15\" in ESO GRAVITY, 20 Gaia DR4-matched)"
    - "Nowak et al. (2024) vetted dual-field binary calibrators (9 present in our 361-source table)"
    - "VizieR JMMC Stellar Diameters Catalog v2 (II/346/jsdc_v2), HD-HIP Cross Index (IV/27A/catalog, I/239/hip_main), and Washington Double Star Catalog (B/wds/wds)"
    - "Local Skydex repository full-text and Gaia DR4 source_id dedup across all existing findings and PRs"
  result: "Zero prior Skydex findings audit ESO VLTI/GRAVITY interferometric calibrators or JMMC BadCal. Ten of 377 flagged entries appear in JMMC BadCal (leaving 367 entries / 351 unique Gaia DR4 sources unlisted; 345/377 entries in JSDC v2) and 24 match WDS entries. HD 117176 (70 Vir) is excluded because its 116.83 d DR4 SB1 orbit is its known exoplanet; HD 35850 (AF Lep) is retained with a planetary-acceleration note."
reported_to: "not yet"
---

## Plain-language summary

Optical interferometers like ESO's VLTI/GRAVITY calibrate milliarcsecond-scale science targets against nearby reference stars assumed to be single points of light. Cross-matching 1,905 calibrator pointing entries (`1,805` distinct Gaia DR4 sources) from `9.16 years` of public VLTI/GRAVITY `STD` observations against ESA's Gaia Data Release 4 flags **377 entries (`361` distinct Gaia DR4 sources; `351` unlisted in JMMC BadCal)** as multiplicity candidates—linked to **`2,990` distinct archival science files** (`953` where every linked calibrator is flagged). The catalog is designed for pre-observation vetting rather than automatic rejection.

## Introduction

Accurate squared visibilities (`V^2`) and closure phases (`|psi_ijk|`) on VLTI/GRAVITY (`lambda/2B ~ 2 mas` across `2–60 mas` baselines) require point-like single-star calibrators; an unresolved stellar companion imprints structured visibility and closure-phase errors onto paired science targets. Prior to Gaia DR4, screening relied primarily on JMMC BadCal (`173` entries), WDS, and Gaia DR3 `RUWE`.

## Methods

We queried ESO `VLTI/GRAVITY` ObsCore metadata (`archive.eso.org/tap_obs`, 2026 December 22): `27,955` public files (`2016 Oct – 2026 Dec`), comprising `5,679` `STD` calibrator files spanning MJD `58029.33–61374.99` (**`9.16 yr`**, `5,037` `STD,SINGLE` + `642` `STD,DUAL`) and `22,276` non-`STD` science files. Clustering `STD` positions within `15"` yields `1,905` pointing entries (a pointing cluster, not necessarily a unique star), of which `1,863` match **`1,805` distinct Gaia DR4 sources** (`42` unmatched, mostly bright `G < 3` or crowded Galactic Center/bulge fields).

An entry is tabulated if its Gaia DR4 source carries an NSS orbit (`NssTwoBodyOrbit` / `NssMultipleOrbits`), a `>=5σ` acceleration (`NssAccelerationAstro`), or a `<2.5"` companion candidate (`GaiaSourceEnvironment`, dropping the `parent+1` target self-row, or `GaiaSource`). We **removed `HD 117176` (`70 Vir`, Gaia DR4 `3740176925743994752`)** because its `116.83 d` DR4 SB1 orbit (`RUWE = 0.989`) is its famous `7.4 M_Jup` exoplanet (`ΔK > 15 mag`, zero interferometric contamination), and **retained `HD 35850` (`AF Lep`) with an explicit note** that its astrometric acceleration (`JerkColour`, `5.2σ`) may be planetary. Science files from the same programme within `±0.5 d` (`±0.08 d` across programmes for `60.*` technical calibrations) were linked and **deduplicated to distinct science files**. Separately, we inspected `43` calibrated public GRAVITY OIFITS2 exposures from JMMC OiDB (`oidb.jmmc.fr`) as an independent closure-phase screening check.

## Results

Across `1,905` pointing entries (`1,805` distinct Gaia DR4 sources), **`377` entries (`19.8%`) corresponding to `361` distinct Gaia DR4 sources** carry tabulated Gaia DR4 multiplicity indicators (`367` entries / **`351` distinct sources** unlisted in JMMC BadCal; `323` unlisted sources observed exclusively in single-field mode, as `28/361` sources were observed in dual-field mode including `9` vetted dual-field binaries from Nowak et al. 2024).

**Orbit quality separation:** Of the `202` orbit entries (`191` unique sources, after removing `70 Vir` from the original `203` orbit entries), **`47` entries (`45` unique sources; `23.2%` of the original `203`)** carry solution types that Gaia itself flags as `OrbitalAlternative` (`25`), `OrbitalPoorlyConstrained` (`19`), or `SB1ScanAngleK1` (`3`)—including **all `7` fitted photocenter orbits with `a_0 >= 2 mas`** (`OrbitalAlternative`). We therefore classify the table strictly as **multiplicity candidates** rather than confirmed binaries:

|Evidence Class (Strongest DR4 Tier)|Entries (`N = 377`)|Distinct Gaia DR4 Sources (`N = 361`)|RUWE NULL (`src`)|RUWE `<= 1.4` (`src`)|RUWE `> 1.4` (`src`)|
|---|---:|---:|---:|---:|---:|
|`orbit` (confirmed NSS / multiple)|155|146|123|11|12|
|`orbit_alternative` (alt / poor / scan-angle)|**47**|**45**|28|13|4|
|`acceleration` (`>=5σ` `NssAccelerationAstro`)|129|127|118|3|6|
|`resolved` (`<2.5"` companion candidate)|46|43|8|24|11|
|**Total Tabulated Candidates**|**377 (`19.8%`)**|**361**|**277**|**51**|**33**|

**Distinct science file impact vs. pairing links.** Summing calibrator–science links across the `377` flagged entries gives **`3,898` calibrator–science links** (vs. `25,431` total pairings across all `1,905` entries), which correspond to **`2,990` distinct ESO science files** (`2,881` linked to unlisted entries) because multiple calibrators share the same science exposure. In **`953` distinct science files**, *every* linked calibrator is flagged—the highest-priority subset for archival closure-phase checks (we did not reprocess ESO raw data, so link counts measure exposure to possible bias rather than confirmed bias).

**JMMC BadCal control vs. base flag rate.** Across the `1,863` Gaia DR4-matched entries (`20` in BadCal, `1,843` not in BadCal):
- **Tabulated high-tier flags:** recover **`10/20` (`50.0%`)** of BadCal entries versus `367/1,843` (`19.9%`) of other matched calibrators (two-sided Fisher `p = 0.0027`).
- **Any-tier flags (adding `RUWE` + `IPD`):** recover **`17/20` (`85.0%`)** of BadCal entries versus a **`62.6%`** overall matched base rate (`1,150/1,843 = 62.4%` non-BadCal; binomial `p = 0.028`, Fisher `p = 0.038`), demonstrating poor specificity for `RUWE/IPD`-only flags (which are therefore excluded from the candidate table). Half of known BadCal stars are missed by tabulated DR4 flags, so absence from the table does not prove a star is single.

**RUWE state.** Among the `361` distinct flagged sources (`377` entries), `277` (`288` entries) have `RUWE = NULL` (coinciding with accepted NSS solutions), `51` (`52` entries) have finite `RUWE <= 1.4`, and `33` (`37` entries) have `RUWE > 1.4`—giving a finite-only `RUWE > 1.4` miss rate of **`51/84` (`60.7%`) by source** (`52/89 = 58.4%` by entry).

Representative highest-impact unlisted single-field calibrators (full `377`-entry catalog in `contaminated_calibrators_377.csv`):

|Star (`HD` / `HIP`)|`G` (mag)|`STD`|Linked `SCI`|Gaia DR4 Multiplicity Evidence|Sample Linked ESO Science Targets|
|---|---:|---:|---:|---|---|
|**HD 103125** (`HIP 57885`)|6.20|13|**232**|Resolved `0.295"` comp, `RUWE=1.01`|`AK Sco; AS 205A; AS 209; FK Ser A/B`|
|**HD 114461** (`HIP 64395`)|6.22|15|**192**|`AstroSpectroSB1` (`P=2,758.7 d`), `RUWE=NULL`|`MWC 297; GU CMa; G308.9176+00.1231A`|
|**HD 101531** (`HIP 56937`)|6.85|18|**172**|`NssAccelerationAstro` (`JerkColour`, `76.3σ`)|`DR Tau; LkHA 215; MWC 297; BD-10 4662`|
|**HD 99015** (`HIP 55497`)|6.42|2|**68**|`OrbitalAlternative` (`P=1.11 d`, `a_0=0.073 mas`)|`DI Cha; HD 87643; HD 144432; HD 259431`|
|**HD 61227** (`HIP 37089`)|6.21|3|**66**|`SB1ScanAngleK1` (`P=52.2 d`), `RUWE=0.98`|`AS 209; HD 37806; HD 139614; HP Cha`|
|**HD 31464** (`HIP 23027`)|8.46|6|**64**|`OrbitalPoorlyConstrained` / multiple (`P=4,990 d`)|`DG Tau; DR Tau; HD 52721; HD 100546`|
|**HD 87436** (`HIP 49233`)|6.15|3|**60**|`Orbital` (`P=1,869.5 d`), `RUWE=NULL`|`MWC 297; GU CMa; HD 45677; HD 141569`|
|**HD 140483** (`HIP 77390`)|6.18|**77**|**45**|`Orbital` (`P=2,139.6 d`, `e=0.81`) + `1.74"` comp, dual-field|`Alpha Cen A`|

**Separate OIFITS2 closure-phase check (`N = 43` files).** Across `43` public calibrated JMMC OiDB VLTI/GRAVITY exposures of known binaries and comparison stars (none of which are in the `377`-entry calibrator table), `22` are `BINARY_OR_ASYM_DETECTED`, `12` `MARGINAL_ASYM` (extending down to `|CP|_95 = 4.28°` on `HR 6819`), and `9` `POINT_SOURCE_CLEAN`. Notably, the point-like comparison target **`Gaia BH3` (`LS II +14 13`**, a dark-companion binary rather than a single star) shows `3/4` clean epochs (`|CP|_95 = 1.15°–1.41°`, `V^2 = 1.009–1.020`) but a **4th epoch at `|CP|_95 = 171.47°` classified `BINARY_OR_ASYM_DETECTED`**, demonstrating that single-epoch noisy OIFITS files can trigger false asymmetry flags and that confirming individual calibrators requires dedicated multi-epoch closure-phase checks.

## Discussion

Not every flagged star is an unusable calibrator: `28/361` sources were observed in dual-field mode (where resolved binaries are often chosen deliberately), `45` of `191` orbital sources carry alternative/poorly-constrained/scan-angle Gaia solution types, and actual interferometric bias depends on K-band flux contrast (`ΔK`), separation relative to GRAVITY's fiber field of view (`~60–250 mas`), and orbital phase. We recommend consulting `contaminated_calibrators_377.csv` before scheduling new observations and auditing archival closure phases in the `953` distinct science files whose linked calibrators are all flagged.
