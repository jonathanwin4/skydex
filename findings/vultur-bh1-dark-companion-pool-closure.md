---
id: vultur-bh1-dark-companion-pool-closure
name: "BH1 denominator closure: 6 XP-tightened dark-companion candidates, 75% of catalogue-clean were composite impostors (Project VULTUR)"
batch_count: 6
short_description: "75 geometry-unknown systems closed to 6 dark-companion candidates; 75% of catalogue-clean were composites"
claim: "Denominator closure, not a self-lensing survivor claim. Of 75 Gaia DR4 systems a frozen self-lensing screen could not geometry-test (1,137 pool), 14 became DR4-screenable (6 passed the original b_min<2 gate, 8 geometry-killed b=3.2-19.0) and 61 stayed unscreenable. Identity gating killed apparent survivors 2166006123961498880 and 5850193237592455552 (DR4 vari_eclipsing_binary, depths 0.855/0.480 and 0.664/0.403 mag), flagged 5521130710416152704, and identified 385452806349442816 as SY And. Catalogue gating of the 61 gave 21 known-EB kills and 40 catalogue-clean; a composite-spectrum screen killed 30/40 (75%) as cool-giant plus hot-companion composites, flagged 7, passed 3. Gaia XP pair-fitting then tightened 6 dark-companion candidates in total (single luminous main-sequence companion excluded; split-mass, stripped and third-body channels open, 4035346388558327680 split exception below; 496963214058078720 additionally GALEX-tightened, total NUV-G 7.283 vs luminous floor 6.5), killed 2 FLAG systems as luminous composites, and left 4 inconclusive, so the 40 catalogue-clean close as 30 composite kills + 4 XP-tightened + 2 FLAG kills + 4 inconclusive. One inconclusive, 4063252028038362496, is resolved in kind: constant sub-floor UV second light (GALEX excess 1.161 mag, present 1.061 mag at Cepheid minimum phase, pulsation phase-refuted) with a floor-carrying luminous companion capped out by two ESO UVES spectra (UL95 f_band 0.10-0.12 vs floor-equivalent ~0.24); stripped vs third-body vs chromospheric identity open, not counted tightened. No pulse measured; nominal lens-in-front b_A=2.20 (6054619902637678592) and 1.48 (4079601349264297472) give pulse ~0; uninclined systems have random-i P(b_A<1) 0.9-5.2% where audited, 3352757784589295104 2.6-4.0%. Candidates, never discoveries, masses ~2.5-3.2 Msun not BH-grade. Flip per system: one blue/UV or opposite-quadrature spectrum, or one trustworthy inclination."
claim_type: null-result
kind: dark-companion candidate pool closure
moving: false
hunt: self-lensing-bh-tess
discoverer: "Gilang Adam (@bO-05)"
discovered_date: "2026-12-23"
viewer: figure
images:
  cutout: null
  cutout_label: null
  fov_arcsec: 36
  survey: auto
  blink_surveys: []
  scale_label: null
  figure: "findings/assets/vultur-bh1-dark-companion-pool-closure/bh1_pool_closure_xp.webp"
  figure_caption: "Left: BH1 denominator closure funnel. Right: audit UL95 BP flux fraction vs luminous-companion floor for the 6 XP-tightened systems; 4035346388558327680 UL is physical-T2 0.016 (interpolated 0.109, gate artefact disclosed in text). 496963214058078720 also GALEX-tightened (NUV-G 7.283 vs floor 6.5, text); 4063252028038362496 constant sub-floor UV second light, UVES-capped (text), not in the 6."
coords:
  ra_deg: null
  dec_deg: null
  epoch_mjd: null
identifiers: ["Gaia DR4 6054619902637678592", "Gaia DR4 496963214058078720", "Gaia DR4 4035346388558327680", "Gaia DR4 5692600957516639488", "Gaia DR4 3352757784589295104", "Gaia DR4 4079601349264297472"]
summary_rows:
  - label: pool
    value: "1,137 -> 75 geometry-unknown -> 6 tightened"
  - label: composite impostor rate
    value: "30/40 catalogue-clean (75%)"
  - label: inconclusive
    value: "4 named, not tightened; 4063252028038362496 sub-floor UV second light, UVES-capped"
  - label: pulse
    value: "none measured; nominal b_A pulse ~0"
viewer_data: {}
reproduce:
  command: "python3 findings/code/vultur-bh1-dark-companion-pool-closure/reproduce.py"
  files:
    - path: findings/code/vultur-bh1-dark-companion-pool-closure/reproduce.py
      label: Closure arithmetic and UL/floor margin checks
    - path: findings/code/vultur-bh1-dark-companion-pool-closure/ledger.csv
      label: Per-system measured table
  repo: null
  data_inputs: "Gaia DR4 NSS, vari_eclipsing_binary, astrophysical parameters, XP sampled mean spectra and vari_cepheid ephemeris (ESA Gaia TAP/DataLink); GALEX GR6 MCAT coadds and per-visit epochs; ESO UVES RED580 archival spectra (obs 2723670, 4190198); ASAS-SN/VSX identity cones"
credit:
  observed_by: "ESA Gaia, GALEX, ESO UVES, TESS, ASAS-SN (archival)"
  measured_by: "Gilang Adam (@bO-05), Project VULTUR"
  found_by: "Gilang Adam (@bO-05)"
data:
  survey: "Gaia DR4 (NSS/XP), GALEX GR6, ESO UVES, TESS, ASAS-SN"
  release: "Gaia DR4"
  usage_rules: "Public archival data"
known_check:
  date: "2026-12-23"
  sources: ["Skydex findings incl. follow-ups at main d8ca2307 (3,346 md, 782 follow-ups, 412 parents grepped, zero hits for 12 IDs, no hit-parent follow-ups to read)", "Skydex open+closed PR/issue search (0 for each of 12 IDs, canary 5833927367482437120 total 4 live)", "Gaia DR3+DR4 vari_eb/VCC/bh_two_body_orbit twice with canaries", "VSX/ASAS-SN cones", "arXiv/INSPIRE/web exact-ID", "GALEX GR6 / ESO UVES archival lanes 2026-12-22h/i, 2026-12-23a"]
  result: "No prior Skydex or external claim on the 6 tightened systems or 4063252028038362496 at checked HEAD d8ca2307; no other author has measured these systems in Skydex, including nulls. SIMBAD not-done (all routes failed) and ADS not-done (401, no token) for audited systems: stated gaps, not absence. Repeat validation immediately before any opening."
reported_to: "not yet"
---

## Plain-language summary

A frozen list of 75 binary systems that could not be geometry-tested was closed out system by system. Most supposedly clean systems turned out to be ordinary pairs of a cool giant and a hot star; six remain where a single luminous companion is excluded by Gaia XP spectra, so the companion is dark, stripped, split, or a third body. No pulse was measured and these are candidates, never discoveries.

## Introduction

Catalogue-clean is not dark-companion-clean: 30 of 40 catalogue-clean systems (75%) are cool-giant plus hot-companion composites, separated bimodally (kills teff ratio median 2.22 vs passes 0.999-1.039), controls behaving. The XP/RVS teff-split composite diagnosis follows Jayasinghe's published Skydex precedent (2026-12-11); what is new here is the denominator closure and the impostor rate, not the indicator. Two composite kills were already known (3401898906303342848, 5827618614629683712), credited, not claimed. Pool-cut widening recovered 19 systems whose top two are already known/refuted in Skydex, not claimed.

## Methods

Frozen gates before each measurement lane: identity gating (Gaia vari_eclipsing_binary/VCC/bh tables, VSX/ASAS-SN), composite-spectrum screen (teff/radius splits), then Gaia XP two-component pair-fitting with injections, positive/negative controls, boxed temperature/extinction sensitivities and forced-companion tests. Audit ULs are quoted, not grid ULs (0.014/0.010/0.099/0.003 are grid artefacts and must not be cited). Post-package archival lanes (frozen gates, canary-first) added a GALEX GR6 UV test and archival-spectrum census for the tightened/inconclusive systems, a two-epoch ESO UVES template pair-fit for 4063252028038362496, and a per-visit GALEX epoch phase test against its Gaia DR4 Cepheid ephemeris; thresholds never moved, operational amendments disclosed in the lane reports and below.

## Results

Wording for every system: a single luminous main-sequence companion is excluded; split-mass (3-4 way, WD/NS+MS inner binary), stripped-star and third-body channels remain open, except 4035346388558327680 where every luminous split down to 4-way (f2_BP 0.33) lies far above its physical-T2 UL, so no luminous split hides there (stripped/third-body wording still applies).

| source_id | P d | M2 | geometry (lens-in-front) | audit UL f2_BP | luminous floor | forced dchi2 | verdict |
|---|---|---|---|---|---|---|---|
| 6054619902637678592 | 220.79 | M2(i)=2.74, fork 2.14 | b_A=2.20, pulse ~0, P(b_A<1)~17% | ~0.020 interp / 0.034 rescaled | corner 0.153, ML 0.40 | 52/100 | dark-companion candidate |
| 496963214058078720 | 184.2 | M2min 2.68 | no inclination, random-i P(b_A<1)=5.2% | ~0.011 / 0.023 | 0.220 | 105/146 | dark-companion candidate, strongest, XP+GALEX-tightened |
| 4035346388558327680 | 248.5 | M2min 3.24 | no inclination, random-i 0.9%, R=1.68 Rsun | interp 0.109 (over 0.10 gate, grid artefact disclosed); physical-T2 UL 0.016, rescaled 0.040 | corner 0.826, ML 0.95 | 114/180 | dark companion; self-lensing flip practically dead |
| 5692600957516639488 | 281.5 | M2min 2.55 | no inclination, random-i 3.9% | ~0.009 / 0.028 | 0.114 | 90/132 | dark-companion candidate |
| 3352757784589295104 | 199.281 | M2min 2.661 | no inclination, random-i P(b_A<1) 2.6-4.0% (R 7.17-10.95 Rsun) | UL95 0.019, boxed 0.076 | min 0.099, central 0.483, gspphot-ceiling 0.059 | not audited | dark-companion candidate, thin under harsher ceiling |
| 4079601349264297472 | 264.36 | M2(i)=2.78 | b_A=1.48, pulse ~0, P(b_A<1)~13% | interp 0.009, boxed 0.011 (pre-registered rerun) | min 0.137, central 0.408 | 89/122 (audit, post-hoc context) | dark-companion candidate |

496963214058078720 GALEX tightening: GR6 MCAT source 0.24 arcsec away, NUV 18.314 (second tile 18.397, agree 0.083 mag), combined NUV-G 7.283 vs frozen luminous-companion floor NUV-G <=6.5 and margin line 7.0, so total UV flux sits 0.783 mag below the floor line, independent of the XP UL ~0.011 vs floor 0.220. Nearest Gaia neighbour 13.40 arcsec and 8.2 mag fainter in G; blended-flux logic bounds the target below the floor regardless. Disclosed amendment: frozen wording assumed a non-detection limit, measured total was applied at the same floor and margin; reject the amendment and this reverts to inconclusive-by-wording with the same numbers, XP tightening unaffected. No sub-floor blue excess claimed (0.85 mag blueward of the in-field locus median, inside locus scatter); stripped, split, third-body and static-blend channels below the floor stay open. Archival-spectrum census found zero spectra for 496963214058078720, 4035346388558327680, 5692600957516639488, 3352757784589295104, 5336275421121451392 and 4148431125120882048 in canary-passed archives, and no GALEX coverage for 4035346388558327680 (footprint absence, never UV absence), so those flips need an actual observation.

Killed as luminous composites (FLAG lane): 460498563758448512 (f2_BP 0.304, delta-BIC 122.1) and 5258645089802053888 (f2_BP 0.733, delta-BIC 29.4, floor-sensitive, Cepheid-mean limit; removed from dark pool, not solved).

Inconclusive, not tightened: 5336275421121451392 (UL95 0.104, boxed 0.109, floor min 0.142), 4063252028038362496 (XP UL95 0.190, boxed 0.118, floor min 0.296; resolved in kind, see next paragraph), 5590736084278574464 (data-ceilinged; pool M2min 12.645 is an artefact of assumed M1, independent recompute provisional M2min 11.17 with astrometric tension, not counted), 4148431125120882048 (primary UL95 0.015 but boxed UL95 0.172 above floor min 0.084, INCONCLUSIVE-boxed).

4063252028038362496 constant sub-floor second light: GALEX GR6 source 0.32 arcsec away, NUV 17.212 (second tile 17.289), combined NUV-G 4.394 vs bp_rp-matched locus median 5.555, excess 1.161 mag past the frozen 1.0 mag second-light line (neighbour attribution passes, nearest Gaia neighbour 2.14 arcsec, G 19.507, expected NUV ~23). Two archival ESO UVES RED580 spectra (2021-07-29 obs 2723670, 2025-07-14 obs 4190198) template pair-fit UL95 f_band 0.10-0.12 in both epochs, below the 0.296 floor (floor-equivalent f_band ~0.24; injection at f=0.624 recovered 0.62, negative control f=0.00), so a floor-carrying luminous main-sequence companion is capped out at both epochs. Cepheid blue-phase escape hatch is phase-refuted: per-visit GALEX epochs (4 visits, Jun-Jul 2011) against the Gaia DR4 vari_cepheid ephemeris (P 1.513672465 d, T2CEP/BL_HER) put one visit at minimum light (phase 0.509, DR3 ephemeris 0.539, VSX period 0.585) still showing excess 1.061 mag, total NUV range max-to-min 0.113 mag vs ~1 mag predicted if pulsation supplied the excess. Remaining identity: stripped hot companion vs third body vs chromospheric UV, flip one phase-known blue/UV spectrum or UV light curve. Not counted in the 6 tightened; closure arithmetic unchanged. Template proxies are not the target class exactly (Cepheid vs Procyon F5, chi2/n ~3, f_best ~0.10 may be mismatch, not claimed as detection); chromospheric UV not excluded.

## Discussion

Caveats per system (RUWE / blend / parallax): 6054619902637678592 Orbital orbit inconsistent with SB1 (omega 263 vs 229 deg), M1 fork 1.645 vs 0.889 so M2(i) 2.74 vs 2.14, nss_masses fluxratio 0.282 contradicts XP UL by >20x in interpretation, crowded field (equal-brightness star 36 arcsec), DR4 RUWE blank (DR3 1.086). 496963214058078720 RUWE 4.46, ipd_frac_multi_peak 10 (blend flag; a blue blend adds flux, safe direction for exclusion), parallax unstable DR4 1.121 vs DR3 0.325 mas. 4035346388558327680 RUWE 1.089, weakest orbit sig 20.2, neighbours 6.2 arcsec and equal-brightness 24.7 arcsec; TESS aperture contamination severe. 5692600957516639488 RUWE 11.66, ipd_frac_high_gof 20, parallax 0.196+-0.092 mas (SNR 2.1) so R/M1/M2min inherit instability, 5.5 arcsec neighbour, unresolved ~570 ppm light-curve excess at systematics floor. 3352757784589295104 RUWE 1.170, ipd_frac_multi_peak 0, parallax 0.603+-0.012 mas (second-read Gaia DR4 gaia_source, identical to first read); boxed UL above gspphot-ceiling floor. 4079601349264297472 RUWE 1.536, preliminary RVS inclination orbit disagrees with SB1 (omega 58 deg apart), i error bar unproven; lower true i only raises M2 and the floor.

4063252028038362496 SIMBAD also not-done (all routes 404 in phase lane). SIMBAD not-done on all routes and ADS not-done (401) for audited systems; object type and ADS full-text unchecked. XP limits are blackbody pair-fit, model-dependent, mitigated by controls, injections and forced-companion tests. The decisive flip per system is one blue/UV or opposite-quadrature spectrum, or one trustworthy inclination. Candidates, never discoveries.
