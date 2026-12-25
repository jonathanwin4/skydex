<!-- The three documents below are copied unchanged, in the order they were frozen on 2026-12-22 (UTC). -->
# Pre-registered plan: is the Hertzsprung progression one complex pole?

Frozen: 2026-12-22T08:01:12Z (UTC). At this time only the training half (T, odd-numbered
OGLE-IV LMC fundamental-mode Cepheids, I band, 1,106 stars after cuts) has been
fitted or plotted. No file of H2-H7 has been downloaded. H1 sits in the same
archive as T and has been dropped at read time.

## The candidate law (found by PySR on T with complex constants)

  z2 = R21 exp(i phi21)
     = c0 + k/(x - x0) + A1 (a + b x),     x = log10(P/day)

A1 = first-harmonic I-band amplitude in mag. c0, k, x0, a, b complex (10 real
constants), values in frozen_constants.json (entry L10).
x0 = 0.936 - 0.179i: a resonance centred at 8.6 d with half-width 0.18 dex.

Reading: the second overtone (period P2) is driven at twice the fundamental
frequency. A damped driven oscillator gives 1/(damping - i s (x - x_r)), i.e. a
pole at x_r - i Gamma with Gamma > 0 in the phase convention used here. The
theory (Simon & Schmidt 1976; Buchler & Kovacs 1986; Kovacs & Buchler 1989) is
old and is not claimed as new. What would be new is a closed formula that holds
through the 10-day jump in survey data, and the tests below.

What I already saw on T and must not claim as a prediction:
 - the pole form fits T as well as an 8th-degree polynomial with 22 constants;
 - the third and fourth harmonics, fitted the same way, put their poles at 10.5
   and 13 d, not 8.6 d. This is a warning that the fitted pole need not be the
   exact physical resonance.

## Rivals (refitted to T with the same loss, weights and A1 terms)
 - Tanvir+05 form: one 5th-degree polynomial in log P (16 constants).
 - Yoachim+09 form: separate polynomials below and above 10 d, degree 2 (16) and
   degree 3 (20 constants).
 - one polynomial with the same number of constants as the law (10).
 - Gaussian process in (log P, A1): flexible reference, not a rival formula.

## Cuts and metric (identical everywhere)
sigma(z2) < 0.03, >= 60 epochs (>= 40 in V), A1 > 0.03 mag, largest phase gap
< 0.12, 0.05 < log P < 1.5.
E = sqrt(mean over 0.1-dex period bins with >= 5 stars of the bin mean of
|z2 - prediction|^2), each |residual| clipped at 0.25. Paired star bootstrap
(1,000) within the sample for confidence intervals on E_law - E_rival.

## Tests and decision rules
P1 Prediction. Constants frozen on T, no refit. H1 (LMC even), H2 (SMC), H3
   (Milky Way). "Beats" = E_law < E_rival with the 95% interval below zero.
   "Matches" = E_law within 5% of E_rival. Expected from T: beats the
   10-constant and Tanvir forms, only matches the Yoachim form.
P2 One-number transfer. Shift log P by one constant per galaxy (law and rivals
   alike), estimated on half the galaxy's stars and scored on the other half.
   Expected sign: longer resonance period in the SMC, shorter in the Milky Way.
P3 Same pole at another wavelength (H4: V band, same stars; H6: Gaia G). Refit
   all constants per band. PASS if the paired difference is |d Re x0| < 0.03 and
   |d Im x0| < 0.05. In the same fits, the period where |z2| is smallest (the
   usual "centre" of the progression) should move more than the pole does.
P4 Same pole in the gas motion (H5: radial velocities, Milky Way), compared with
   the Milky Way light-curve pole. PASS if the 95% interval of d Re x0 contains
   0 and is narrower than +-0.08; "undecided" if wider; FAIL otherwise.
P5 First-overtone Cepheids (H7, LMC and SMC I band), whose light curves jump at
   3.2 d although their radial velocities put the resonance at 4.2-4.6 d
   (Kienzle+99, Feuchtinger+00). Same formula, own constants. PASS if
   0.57 < Re x0 < 0.71 (3.7-5.1 d) and Im x0 < 0. FAIL if Re x0 is nearer
   log10(3.2) = 0.505.
P6 Sign. Im x0 < 0 in every sample. One significant positive value kills the
   oscillator reading.

## Controls
C1 Period shuffled among training stars, PySR rerun and direct refit.
C2 PySR rerun with exp, square, cos, tanh also on offer: does the pole form
   still win on the complexity-accuracy curve?
C3 Mocks without a resonance (smooth two-piece polynomial truth plus the real
   scatter): how often does the law beat the rivals there, and what pole does it
   return?
C4 Shared A1 (R21 = A2/A1 and A1 is an input): predict A2 exp(i ...) directly in
   mag, and refit with period only.
C5 Selection: refit after amplitude, brightness and epoch-count cuts. OGLE uses
   light-curve shape to separate modes, so also refit with P > 6.5 d only, where
   no first-overtone Cepheids exist.

Outcomes are reported whether they pass or fail. Anything added later is labelled
as added later.


# Amendment 1: a six-constant law for radial velocities, tested on Gaia DR4

Frozen: 2026-12-22T08:07:59Z (UTC). Written after P1-P6 were scored on H1-H5 and H7, and before
any Gaia Cepheid row was downloaded (only the column list of
gaiadr4.vari_cepheid was read).

Results so far that led here: P1 as expected; P3 passed in the LMC, narrowly
failed in the SMC (0.034 against a limit of 0.03); P4 passed (light and velocity
poles agree to 0.004 +- 0.007 dex in period, though the velocity resonance is
half as wide); P5 FAILED (first-overtone light curves put the pole at 3.3 d, not
3.7-5.1 d); P6 passed.

The ground-based velocities (Hocde+24, 154 fundamental-mode Cepheids with
sigma(z2) < 0.05) now become a training set. In them the second harmonic goes
round an almost complete circle, and a shorter form is enough:

  z2 = k/(x - x0) + a A1        x = log10(P/day), A1 in 100 km/s

six real constants, frozen in frozen_constants_rv.json (RV6): x0 = 0.949 - 0.073i
(8.9 d), k = 0.038 (real within errors), a = -1.57 + 0.31i.
Ten-fold cross-validated error 0.085, against 0.100 for the best rival (14-18
constants).

## New held-out sample
H8: Gaia DR4 RVS velocity curves (gaiadr4.vari_cepheid: r21_rv, phi21_rv, first
harmonic amplitude), DCEP fundamental mode, 0.4 < x < 1.5, sigma(z2) < 0.07,
>= 15 clean velocity epochs. Stars in Hocde+24 (matched within 2 arcsec) are
removed from scoring. They are used for one thing only: to settle whether Gaia
phases follow a sine or a cosine series and the sign of velocity (a choice
between four discrete options).

## Rules
G1 Constants frozen. RV6 must have E below each rival (5th-degree polynomial,
   two-piece quadratic, two-piece cubic, all with an A1 term and refitted to the
   same 154 stars) with the 95% interval below zero.
G2 Refit RV6 on H8 alone. PASS if |d Re x0| < 0.03 and |d Im x0| < 0.03.
G3 LMC and SMC stars separately if there are at least 20 of them.
H6 (Gaia G light curves) is scored under P3 with >= 40 epochs, all other cuts
   unchanged, against the I-band pole of the same galaxy.
Known risk: Gaia velocities come from the calcium triplet, formed higher in the
atmosphere than the metallic lines used from the ground.


# Amendment 2: metallic-line velocities from VELOCE

Frozen: 2026-12-22T08:09:42Z (UTC). Written after G1 and G2 FAILED on Gaia DR4 velocities and
before any row of the VELOCE Fourier table was downloaded (only its column list
was read).

What happened on Gaia DR4 (82 unseen stars): RV6 did not beat the rivals
(E = 0.152 against 0.107-0.132), and the refitted resonance is twice as wide
(0.175 against 0.073 dex) at a compatible period (0.928 +- 0.031). Stars observed
both ways show why: between about 6.3 and 13 d Gaia's calcium-triplet curves have
roughly half the second harmonic of the metallic-line curves of the same star
(R Mus 0.28 against 0.55, TW Mon 0.26 against 0.51), while at shorter periods the
two agree. G1 and G2 stay recorded as failures.

RV6 was built from metallic-line velocities, so the like-for-like test is another
metallic-line survey. This test was added after seeing the Gaia failure and will
be reported as such.

H9: VELOCE I (Anderson+24, J/A+A/686/A177, tables a1 and a2), fundamental mode,
0.4 < x < 1.5, stars NOT in any Hocde+24 table (position match 5 arcsec or same
name). Fourier phases converted with the overlap stars, as before. No error is
given for R21 in the column list, so require >= 15 velocities and >= 3 Fourier
terms. Constants of RV6 and all rivals unchanged.

G4 PASS if E(RV6) < E of each of the three published-type rivals (5th-degree
   polynomial, two-piece quadratic, two-piece cubic) with the 95% interval below
   zero. If fewer than 30 unseen stars survive the cuts the result is called
   "underpowered", whichever way it points.
G5 Refit on H9 alone: PASS if |d Re x0| < 0.03 and |d Im x0| < 0.03.
