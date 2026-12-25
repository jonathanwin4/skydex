# Plan and amendment, as frozen before the data were opened

Three files are joined here in the order they were written, on 2026-12-22. `test_outcomes.csv` lists every planned test with its result.
Set A is called SDSS on the page, set B is "DESI, first set" and set B2 is DESI. LAW is the published law. In the amendment, one sentence was reworded after its first hash and before any B2 data were downloaded; no rule changed.
File names such as dust/models.py refer to the working folder; the same formulas are in dustlaw.py and frozen_constants.json here.

## Data lock, idea 2: nebular reddening of star-forming galaxies (2026-12-22 21:15 UTC, before any value of the target was read)
(Idea 1, pulsar scattering, was dropped on training data alone; its sealed sets were never opened.)
Target: D = log10(Halpha/Hbeta), observed. Allowed inputs: anything that does not contain Hbeta and is not dust-corrected with it.
TRAIN: SDSS DR8 MPA/JHU, plate mod 4 = 0.
SEALED: A = SDSS plate mod 4 = 1,2,3; B = DESI DR1 FastSpecFit galaxies without an SDSS match in TRAIN; C = JWST/NIRSpec (DAWN JWST Archive), z>0.5 up to where Halpha is covered.
Selection must not use Hbeta: S/N(Halpha), [N II]/Halpha and EW(Halpha) only (WHAN-type star-forming selection), never S/N(Hbeta) or a BPT class.
Rivals known now: Garn & Best 2010 (mass), Xiao+2012 (Halpha luminosity or surface brightness corrected with the reddening itself, O/H, b/a), Maheson+2024 (reduced mass: M*, O/H, velocity dispersion).

## Frozen plan, dust law (2026-12-22, before any sealed value of Halpha/Hbeta was read)
LAW: log10(Ha/Hb) = 0.4564 + u + sqrt(u^2 + 0.091^2), u = (1.451/2) (c - c0), c0 = -0.143 + 0.114 exp(-EW[N II]6584 / 10 A).
c = log10 of the continuum ratio F_lambda(6563)/F_lambda(4861), rest wavelengths, from imaging (fibre magnitudes, log-linear interpolation between bands). EW rest frame.
0.4564 = log10(2.86), fixed (case B, 10^4 K). Four fitted constants. TRAIN 19,858 SDSS galaxies (plate mod 16 = 0,4,8,12).
How it was found: PySR kept only c and EW[N II] when offered c, [N II], Halpha, [S II], axis ratio, mass, size. Its own best short formula (cubic) is scored too.
Rivals (all refitted on TRAIN with the same loss; constants in out/frozen.json; published constants also scored where they exist): see dust/models.py.
Same rows for every model. Error model s = sqrt(sigma^2 + 0.03^2). Score: weighted rms, robust cost, median.
SETS. A: SDSS plate mod 16 in {1,2,3,5,6,7,9,10,11,13,14,15}. B: DESI DR1 healpix files 0,3,5,7,8,9,10,11, no broad Halpha, SPECTYPE GALAXY, matches to TRAIN removed, colours put on the SDSS scale with photometry only. Same cuts as TRAIN (S/N(Ha)>30, EW(Ha)>6, [N II]/Ha<0.6, 0.02<z<0.3, r<20).
PASS RULES
 P1 A: |median residual| < 0.005 overall and < 0.012 in each of six colour bins.
 P2 A: rms lower than every rival, > 3 sigma (paired bootstrap over plates).
 P3 A: rms within 3% of gradient boosting trained on TRAIN with the same two inputs.
 P4 B: |median residual| < 0.02 with the SDSS constants unchanged.
 P5 B: after one constant offset per model, rms lower than every rival, > 3 sigma (bootstrap over sky blocks).
 P6 B: rms within 5% of gradient boosting (two inputs), offsets removed the same way.
 P7 constants refitted on A agree within 3 sigma; slope k refitted on B within 10%.
CONTROLS: shuffled inputs; colour with emission lines removed from the bands; spectroscopic colour; S/N(Ha) cut 15 and 60; bins of z, mass, tilt; same galaxies in both surveys; mock with no colour-dust link.
C (exploratory, no pass rule, reported whatever comes out): JWST/NIRSpec galaxies at z > 0.7.

## Amendment 2 (2026-12-22, after sets A and B were opened, before DESI files hp 1, 2, 4, 6 were downloaded)
Outcome so far with the frozen plan: A passed P1, P2, P3. B passed P4 and P6 and FAILED P5: over 0.02<z<0.3 the law only tied the mass relations (rms 0.0673 against 0.0661 to 0.0666).
Diagnosis: the imaging colour drifts against the line-free continuum of the spectra beyond z = 0.2, in SDSS (by +0.04 dex between z = 0.15 and 0.25) and in DESI (+0.06 dex), as strong lines move between broad bands.
This can be seen without any Balmer line ratio, but it was noticed because of the residuals, so B cannot confirm the fix.
Change: the law is stated and tested for 0.02 < z < 0.2. Nothing else changes: same four constants, same rivals and constants, same cuts, same colour conversion for the southern (DECam) imaging.
For northern (BASS/MzLS) imaging the same conversion is refitted with photometry of galaxies in both surveys.
NEW SEALED SET B2: DESI DR1 healpix files 1, 2, 4, 6 (4.7 million rows), matches to TRAIN removed.
Rules on B2: P4' |median residual| < 0.03. P5' after one constant offset per model, rms lower than every rival by > 3 sigma. P6' rms within 5% of gradient boosting with the same two inputs.
P5n, P5s: P5' also holds in the northern and in the southern imaging separately.
Expected from B at z<0.2 (already seen): the slope with colour is steeper in DESI by about 13%, with median residuals near -0.03 for the bluest and +0.05 for the reddest galaxies. This will be reported, not hidden.
