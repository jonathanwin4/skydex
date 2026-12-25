# tic-149628034-01: independent vetting of a Planet Hunters TESS candidate

Companion file of the Skydex entry. `verify.py` checks every number in it. [review] = an independent AI review asked to break the candidate with its own code on public data it downloaded itself, and to say what it adds to the public reports (`independent_review.json`); the entry uses its numbers. [draft] = the factory pipeline's first draft, whose star, radius and false-positive numbers the review corrected; they are given only as withdrawn values. [report] = the public reports credited below.

## Prior reports

| When | Who | What |
|---|---|---|
| sectors 1-13 run | SPOC | TCE 149628034-01: 6.767306 ± 0.000183 d, 367 ± 53 ppm, MES 7.4; never promoted to a TOI |
| 2025-12-10 | ExoMiner++ 2.0 (Zenodo) | that TCE classified PC, score 0.575 ± 0.158 |
| 2026-10-07 | eumemic/exoplanets | a raw signal at this period in an automated catalogue, flagged as a possible rotation alias; not in its vetted or candidate tables |
| 2026-10-28 | **Alaa_Sr, Planet Hunters TESS Talk, discussion 4165512** | **first public report as a planet candidate**: P = 6.767344 ± 0.000023 d, 447 (+34/−31) ppm, 1.43 ± 0.12 R⊕, K7 dwarf; seen separately in each observing season; QLP depth lower in sectors 87-98 (190 ppm); later in the thread an FFI centroid offset of 3.2 ± 1.6″ |
| 2026-10-29 | orionlee, same thread | pointed to the SPOC DV centroid offset (RA −6.5 ± 7.2″) as the open question |
| 2026-10-30 | **moosehunter21** (github.com/moosesteve21/PlanetCandidates, checks/TIC149628034) | first independent check: 425 ± 27 ppm; four reductions independent of SPOC and QLP: TARS 405 ± 36, ELEANOR-lite 456 ± 53, TASOC 472 ± 69, TGLC 376 ± 138 ppm; a 2-min centroid test and a per-source depth map, both on the target; asks for high-resolution imaging |
| 2026-11-30 | Claybrook, Zenodo preprint (10.5281/zenodo.24680209; also v2, 2026-12-01) | a blind TESS search of nearby K and M dwarfs: TIC 149628034 (6.77 days) 'had a clear dip' (S/N up to 16.5 for the three stars named together), but 'a neighbouring star 27–31 arcseconds away fitted the pixels better than the target'; dropped. Not in the tables or text of the versions of 2026-12-13 and 2026-12-15 |
| 2026-12-13 | desenyon/PlanetFinder | the SPOC DV values of the TCE, re-ranked |

No TOI, CTOI, imaging, spectra or files on ExoFOP; no exofinder candidate; no Skydex entry or open pull request naming the star (checked 2026-12-21). OpenAlex full-text search (2026-12-22) finds only the Zenodo survey above; ADS was not queried, so 'no refereed paper' is not established. This entry is independent vetting of the reported candidate, on the same public TESS data; it is not a discovery.

## What this adds

1. Gaia DR4 epoch radial velocities [review]: 38 valid epochs over 1,883 d, constant (χ² 34.0 for 37). At the transit ephemeris K = −0.23 ± 0.35 km/s; with K floored at zero, K < 0.58 km/s (95 %) and 1.06 km/s (3σ): a companion on the target below 4.0 and 7.3 M_Jup. No eclipsing star or brown dwarf on the target.
2. Gaia DR4 epoch astrometry [review]: 71 transits; acceleration 0.0055 ± 0.0047 mas/yr²; no orbit (p = 0.48). Companions of 0.09–0.57 M☉ are excluded on circular orbits out to 28 AU (0.35″). A nearly equal pair moves the photocentre too little to be seen this way. RUWE 0.975.
3. Free-position PRF localisation [review]: scene and in-transit decrement fitted in 36 sectors, 107 clean transits: 398 ± 40 ppm on the target (S/N 10.0; no source at all is worse by Δχ² = 100). 99.7 % region within 8.5″. Of 204 Gaia DR4 sources within 85″, 18 could make the dip with an eclipse of 100 % or less; each is worse than the target by Δχ² ≥ 46.5 (the one at 15.9″, which would need a 17 % eclipse). The 7 sources 27–31″ away, where the Zenodo survey placed a better-fitting neighbour, are all worse than the target by Δχ² ≥ 70.0. The nearest source (11.2″) would need 365 %. 3 of the 18 carry a Gaia variability flag; all are excluded.
4. A false-alarm test that does not lean on the 2-min data [review]: a blind search of the 26 full-frame-only sectors (3 to 15 d) finds 6.767265 d at S/N 12.61; 0 of 300 block-scrambled copies reach it (largest 9.33); 0.009 false alarms expected in 20,000 stars. At an ephemeris fitted to the 2-min data alone (6.767424 ± 0.000167 d) the same sectors give S/N 13.58, z = 16.0; 0 of 2,500 null windows (largest 5.17). QLP light curves of those sectors: S/N 10.76. The 2-min data alone are not significant: S/N 7.13, p = 0.08 per star.
5. Host star with spectra [review]: APOGEE DR17 (one visit, S/N 215, 1 component, v sin i 2.4 km/s, RV 27.79 km/s, [Fe/H] −0.08) and GALAH DR3 (RV 27.09 km/s): single-lined. Teff 4130 ± 90 K, the midpoint of the spectroscopic mean (4196 ± 72 K, APOGEE and Gaia DR4 GSP-Spec) and the SED; K7 V. R* = 0.647 ± 0.019 R☉ (Mann et al. 2015, M_Ks 4.80), M* = 0.626 ± 0.019 M☉ (Mann et al. 2019), L = 0.103 ± 0.005 L☉, 79.56 ± 0.20 pc, density 3.26 ± 0.31 g/cc. For one star the numbers agree at 1.3σ; a near-equal pair would be 3.5σ off. GALAH's own 4598 K is not adopted (it needs a radius far below the absolute-magnitude radius).
6. TRICERATOPS 1.1.0 with and without companion limits [review], below.

## Numbers: the review against the withdrawn draft

| Quantity | Review (used in the entry) | Draft (withdrawn) |
|---|---|---|
| Data | SPOC 2-min in sectors 2-13, TESS-SPOC full-frame in 1 and 27-69, QLP in 87-98: 36 sectors, 114 transit windows, 29 of the clean ones in 2-min data; 128 epochs with any data | said 2-min sectors only (wrong) |
| Period (d) | 6.7673460 ± 0.0000105 | agrees |
| Mid-transit (BTJD) | 2385.2036 ± 0.0014 (2236.3220 at the draft's epoch) | agrees |
| Depth at mid-transit (ppm) | 422 ± 23; (Rp/R*)² 356 ± 25 | 447 (one model's minimum, no error) |
| T14 (h) | 2.40 ± 0.08 | agrees |
| S/N against nulls | 13.4 (all); 6.8 (2-min); 11.9 (full-frame only) | 14.4 |
| Impact parameter | 0.42 (+0.08/−0.11) with the stellar density; 0.40, < 0.81 (95 %) without | |
| Planet radius (R⊕) | 1.33 ± 0.06 (95 %: 1.21–1.45); density free 1.34 ± 0.07 | 1.42 |
| Teff (K) | 4130 ± 90 | 4559 (Gaia DR4 GSP-Phot, which put 1.00 mag of extinction on a star at 80 pc) |
| R* (R☉), M* (M☉) | 0.647 ± 0.019, 0.626 ± 0.019 | 0.676, 0.722 (Gaia DR4 FLAME) |
| Orbit | a = 0.0599 AU, a/R* = 20.0; Teq 655 ± 14 K, 28.8 ± 1.4 × Earth's insolation | |
| Crowding (target share of the aperture flux) | 0.96 ± 0.01 (PRF scene fit); effect on the radius below 1 % | 0.993 (2-min header) |
| Odd/even | 29 ± 62 ppm (0.5σ); timing 2.0 ± 6.3 min | |
| Secondary | phase 0.5: −2 ± 24 ppm (3σ < 77); largest of 377 phases 70 ± 24 ppm at 0.575, exceeded in 0.55 of null scans; ellipsoidal < 42 ppm | the draft's '3.2σ' at phase 0.822 is noise (63 ± 27 ppm) |
| Timing | no variation: block O-C 4.9 min rms, p = 0.95 (blocks), 0.21 (sectors), against 250 periodic injections | not reported |
| Box depth, clean transits (ppm) | 2-min PDCSAP 353 ± 47 (29); 2-min SAP 330 ± 48 (29); TESS-SPOC PDCSAP 386 ± 28 (88); TESS-SPOC SAP 378 ± 28 (88); QLP raw 340 ± 33 (101); QLP detrended 347 ± 33 (101); own 3x3-pixel photometry 359 ± 32 (79) | |
| Late sectors | sectors 1-69 against sectors 87-98: 402 ± 38 and 240 ± 63 ppm (own photometry), 382 ± 39 and 230 ± 63 (QLP raw); 0.4–2.2σ lower depending on the reduction; sectors 87-89 alone S/N 2.5 (not recovered) | |
| TRICERATOPS FPP | 0.03–0.05 with no companion limit | 0.073–0.080 (the draft's star; reproduced: 0.076 ± 0.017, sd of 20 runs) |

**Where the dip is.** The best point of the free-position fit is 3.6″ from the star (2″ west, 3″ south); the star is disfavoured at Δχ² = 7.0 (2 dof, p = 0.03), and 6 % of bootstrap resamples lie farther out than the star does. The full-frame pixels alone lean the same way (1″ west, 4″ south; Δχ² = 4.9); so do the SPOC DV centroid, a flux-weighted centroid and the check of 2026-10-30, which share the 2-min pixels. This is the direction orionlee raised in the Talk thread. Gaia DR4 has no source within 11.2″ in its main table; its all-source table has two entries 1.43″ and 2.11″ west of the star, flagged as diffraction-spike artefacts and too faint to host the transit (0.063 % and 0.046 % of the G light). Positions 1.2–2.2″ from the star fit better than the star itself by a likelihood factor 2.7 on average. The field is the outskirts of the LMC (1,118 Gaia DR4 sources within 200″). Background stars bright enough to host (within 5.8 mag, the transit-shape limit): 0.011 expected inside 3″. 12 other 2-min stars on the same CCD show no dip (stack 0.5 ± 10.2 ppm).

**False-positive probability** [review; TRICERATOPS 1.1.0, N = 1e5, 20 runs per case, target localised to 8.5″; mean ± standard error, sd of the runs in brackets]:

| Companion limit given to the package | FPP |
|---|---|
| no companion limit, all cadences | 0.0481 ± 0.0040 (0.0180) |
| no companion limit, short cadences | 0.0315 ± 0.0025 (0.0111) |
| Gaia DR4 residual-image limit (co-moving), all cadences | 0.0200 ± 0.0017 (0.0077) |
| Gaia DR4 residual-image limit (co-moving), short cadences | 0.0133 ± 0.0011 (0.0050) |
| image and astrometric limits, all cadences | 0.0100 ± 0.0011 (0.0049) |
| image and astrometric limits, short cadences | 0.0064 ± 0.0005 (0.0023) |
| a hypothetical clean speckle curve alone (no image exists) | 0.0084 ± 0.0007 (0.0033) |
| that hypothetical curve and the Gaia limits | 0.0042 ± 0.0004 (0.0017) |

With no limit, the whole FPP is a planet on an unresolved bound companion (0.048); all eclipsing-binary scenarios together 0.00003, below 0.0005. The image limit (no co-moving companion brighter than ΔG = 6.9 between 0.3 and 1.2″) and the astrometric limit are the review's own reading of Gaia DR4 products released on 2026-11-30, calibrated on known neighbours of comparison stars: a lead for others to check, not an imaging contrast curve and not a validation. The usual line is 0.015. The speckle rows are hypothetical: no image of this star exists.

**Probabilities** [review's judgement, not a computed posterior]:

| Outcome | Best | Range |
|---|---|---|
| false alarm (noise or systematics) | 0.001 | 0.00001 to 0.01 |
| astrophysical false positive, total | 0.007 | 0.0006 to 0.05 |
| · planet on an unresolved bound companion | 0.005 | 0.0005 to 0.05 |
| · background eclipsing binary or transited star within about 3″ | 0.001 | 0.0001 to 0.005 |
| · eclipsing binary bound to the target | 0.0008 | 0.00001 to 0.004 |
| · eclipsing binary or brown dwarf on the target | 0.0002 | 0 to 0.001 |
| **planet transiting the target** | **0.992** | 0.94 to 0.999 |

Setting aside both of the review's Gaia DR4 limits brings the companion share back to the TRICERATOPS value and the planet probability to about 0.95.

**Next.** The decisive observation is high-resolution imaging [review]: optical speckle on a 4-m-class or larger southern telescope, or near-infrared adaptive optics, with contrast ≥ 5 mag from 1 to 3″, 4 mag at 0.5″ and 2.5 mag at 0.15″ in the I band, resolution 0.07″ or better. It would test the 3.6″ offset, close the window from 1.2 to 3″ that nothing here sees, and look for a near-equal pair inside 0.2″. A clean image with that curve gives FPP 0.008 on its own (computed for a hypothetical curve). No TESS sector through 134 covers the star (the last was sector 98). The ephemeris is good to 6 min through 2027. A mass needs about 1 m/s on a V = 12.6 K7 dwarf.

**Log.** 2026-12-21: factory stages S1-S3 and the independent review (S4). 2026-12-22: this package (S5), the review's corrections applied. Not posted.
