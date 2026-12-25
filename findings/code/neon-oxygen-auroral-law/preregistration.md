# Plan and amendment, as frozen before the data were opened

Three files are joined here in the order they were written. Times are UTC on 2026-12-22. `test_outcomes.csv` lists every planned test with its result.
Names used below: T = training galaxies, H1 = unseen SDSS plates, H2 = DESI, H3 = JWST. LAW 1 became the published law; LAW 2 is its square-root companion.

## Data lock for the second search (electron temperature of ionised gas)

Written 2026-12-22T19:20:35Z, before any row beyond one example line was looked at.

Question: can the temperature-sensitive ratio [O III] 4363/5007 (the electron temperature T_e of the O++ gas) be
written as a compact formula of bright lines only, valid from local dwarfs to JWST galaxies?

- T  (exploration and training): SDSS DR8 MPA/JHU lines, plates with plate mod 4 = 0 or 1.
- H1 (held out): the same catalogue, plates with plate mod 4 = 2 or 3. Downloaded, not opened.
- H2 (held out): DESI DR1 FastSpecFit v4.0, other telescope and pipeline. Not downloaded.
- H3 (held out): JWST NIRSpec, DJA emission-line table v4.4. Downloaded; only the column names were read.

No cut is ever made on 4363 itself (its flux, error or significance), so faint and negative values stay in and hot
galaxies are not favoured. The formula predicts the flux of 4363; the loss is computed in flux, not in log.

## Frozen plan, neon-oxygen temperature law
Frozen 2026-12-22T19:37:16Z, before any row of H1, H2 or H3 was read (H2 is still downloading; only row counts are printed). Constants: the "constants" block of results.json (fitted on T only).

### Quantity
Y = 10 F([O III]4363)/F([Ne III]3869), dereddened (CCM89, Rv 3.1, Ha/Hb = 2.80). R2 = [O II]3726+3729/Hb, R3 = [O III]5007/Hb.
Nothing on the left appears on the right: 4363 and 3869 against 5007, 3727 and Hb.
Loss: 2(sqrt(1+z^2)-1), z = (Y - model)/sigma, sigma^2 = (1.4 x catalogue error)^2 (4363 and 3869) + (10% of 0.14 R3 + 1.34/R2)^2. Same sigma for every formula. Lower total loss wins.

### Formulas under test (found with PySR on T, 632 galaxies)
- LAW 1: Y = ln[R3 (a + 1/R2^2)], a = 0.5792 +- 0.0109. Best cross-validated score on T.
- LAW 2: Y = a sqrt(R3/R2) = a sqrt(5007/3727), a = 0.8756 +- 0.0099. Simplest. Needs no hydrogen line.
LAW 1 is primary. If LAW 2 scores within 1% of LAW 1 on H1+H2 together and is no worse on H3, LAW 2 is the headline because it is simpler.

### Rivals (all fitted on the same T, constants frozen)
constant; a R3; power law in O32; power laws in (R2,R3), (R2,R3,Ne), (R2,R3,Ne,EW); quadratics in logs with 6, 10, 10 constants; Gaussian process on (R2,R3,Ne);
published flux-flux relation of Pilyugin et al. 2006 (eqs 11 and 14), as published and refitted. Its 4363/Hb is divided by the measured 3869/Hb.

### Test sets
No cut ever uses 4363. Cuts: 5007/Hb between 3 and 12, EW(Hb) > 40 A, R2 < 8, E(B-V) < 0.8, Hb S/N > 15, [O II] S/N > 5, Ha S/N > 10, [Ne III] S/N > 10, not AGN by BPT.
- H1: SDSS DR8 MPA/JHU, plates with plate mod 4 = 2, 3. z > 0.026. Galaxies within 3 arcsec of a T galaxy removed.
- H2: DESI DR1 FastSpecFit v4.0, main survey bright programme, 0.01 < z < 0.49, ZWARN = 0. BPT cut Kauffmann 2003 (only if [N II] S/N > 3). Broad Ha at S/N > 5 removed. Objects within 3 arcsec of T removed. sigma factor 1.4 as in SDSS.
- H3: JWST NIRSpec grating spectra, DAWN JWST Archive table v4.4, z > 0.5, grade 3, all lines in one spectrum. No EW cut. 5007/Hb 3 to 12, R2 < 8, Hb S/N > 8, [O II] S/N > 5, neon cut replaced by 0.075 F(5007) > 5 err(3869), which does not use the neon flux. Dust from Ha/Hb if Ha S/N > 5, else Hg/Hb = 0.468 if S/N > 5, else none. Comments containing broad, AGN, LRD removed. One spectrum per object (highest Hb S/N). Resolution of 4363 from Hg needs a grating, so no PRISM.

### Pass rules
Difference in total loss, rival minus law, resampled 4,000 times (by plate for H1, by 1-degree sky cell for H2, by object for H3).
1. Real: a law beats the constant on each of H1, H2, H3 in > 99.9% of resamples.
2. Better than published: it beats both published relations and both refits on each of H1, H2, H3 in > 97.5% of resamples.
3. Compact: its loss is at most 2% above the best of the flexible models (quadratics, Gaussian process) on H1 and H2.
4. Universal: observed/predicted amplitude A (one free factor) is 0.95 to 1.05 on H1 and H2, and 0.85 to 1.15 on H3.
A law that fails 1 or 2 on H1 or H2 is not submitted. A failure on H3 is reported as a limit of the law.

### Controls
C1 shuffle (R2,R3) between galaxies, and R2 alone within narrow R3 bins, and R3 alone within narrow R2 bins, 2,000 times each, refitting a.
C2 mock with constant Y and real noise in every line, passed through the same cuts: how often does a law beat the constant?
C3 mock with the law true: is the input constant recovered?
C4 no dust correction at all. C5 different lines: 4959 for 5007, Hg for Hb, 3726 alone for the doublet.
C6 neon cut on expected neon instead of measured; EW cut 20/40/80; 5007/Hb cut 2/3/4; redshift halves; error factor 1.0 and 2.0; metallicity halves by [N II]/Ha.
C7 only galaxies with 4363 above 20 sigma (descriptive).
C8 the temperature reached: electron temperature from the law against that from 4363/5007 (descriptive).

## Amendment 1, written 2026-12-22T19:40:38Z, after H1 and H3 were scored and before any H2 (DESI) row was read
A literature search after the first scores found the closest published relation, missed in 01_plan.md: Perez-Diaz et al. 2026 (A&A, doi 10.1051/0004-6361/202660294, arXiv 2605.25691), a photoionization-model formula giving the [O III] temperature from ([O III]4959+5007)/[Ne III]3868 and [O III]/[O II] (their eqs 3 and 4).
It is added as a rival in two forms, turned into a 4363 flux with the same atomic data: as published (n = 1000 cm-3, and their density rule), and with its four constants refitted on T.
Pass rule 2 for H2 now also requires the law to beat both forms in > 97.5% of resamples.
Scores on T, H1 and H3 for this rival were computed after seeing the other scores there; H2 is the only fully blind test of it.
Also fixed now: for H2 the electron-temperature comparison (C8) and a test of what happens when a 4363 S/N > 5 cut is imposed (to show the bias that such a cut makes) are descriptive.
Nothing else changes. Constants of both laws stay as frozen.
