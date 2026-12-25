# Plan, written 2026-12-24 before any new light curve was fitted
Question: do published claims that a transiting planet's period is changing survive transits the claim did not use, and if not, why did the claim arise?

## Claims tested (ms/yr). Rule: a period derivative at least 3 sigma from zero printed as a candidate or as a significant row in one of the papers below.
Wang W.+2024 (2310.17225, Table 3, 5-sigma column, 26 planets); Hagey+2022 (2209.10752, Table 2); Sodickson & Grunblatt 2025 (2508.18355, Tables 3 and 4);
Yang & Wei/Yeh 2023 (2310.08953: HAT-P-51, HAT-P-53, TrES-5); Yalcinkaya+2024 (2403.17690: XO-2 N); Biswas+2024 (2409.12069: TrES-2); Wu+2026 (2610.19328: HATS-6, HAT-P-18);
Ivshina & Winn 2022 (2202.03401, Sect. 6.2); Salisbury+2021 (WASP-52, as quoted by 2612.37963).
Already known before this plan: WASP-121 b and TrES-1 b (our entry of 2026-12-22), WASP-12 b (real), WASP-4 b (real change in arrival times; cause debated),
TrES-5 b (Doomed Worlds II), WASP-161 b (outlying epoch), XO-3 b (2605.05068). They are carried as knowns, not as new results. WASP-18 b is the constant-period control, WASP-12 b the positive control.

## Measurement
TESS SPOC 2-min PDCSAP, quality 0, all sectors on MAST. One mid-time per sector (shared shape per planet, local linear trend per transit), error = max(white, prayer bead).
Kepler/K2 photometry added for planets observed by them.
Free quadratic fit to space-only times. A 5 s floor is added in quadrature; if reduced chi2 > 1 errors are scaled up by its square root.

## Verdict for each claim c +- sc against our space-only s +- ss
- REFUTED: |s-c| > 3 sqrt(ss^2+sc^2) and |s| < 3 ss
- CONFIRMED: s has the sign of c, |s| > 3 ss, |s-c| < 3 sqrt(...)
- otherwise UNDECIDED.
With about 45 claims at 3 sigma, 0.1 false verdicts are expected from noise.

## Cause (only for refuted claims)
Refit the literature times (Ivshina & Winn 2022 plus the claim paper's own list when printed) with our times. Remove one source at a time and see which source carries the signal.
Compare that source's offset from the space-only ephemeris run back in time, and compare its tabulated values with those printed in the original paper.
A clock cause needs both: (a) offset within 2 sigma of the correction expected for that date, (b) printed values or labels that show the error. If only (a), it is called "consistent with". Everything else is listed as unexplained.
Anything changed after this file goes in DEVIATIONS.txt.
