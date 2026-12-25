---
id: neon-oxygen-auroral-law
name: "One-Constant Law for the [O III] 4363 Temperature Line of Star-Forming Galaxies"
short_description: "One formula predicts the faint line that reveals gas temperature from bright lines, from nearby galaxies to redshift 9"
claim: "PySR finds that the faint temperature-sensitive line [O III] 4363, measured against [Ne III] 3869, follows ln[R3 (a + 1/R2²)]/10 with one constant, a = 0.579 ± 0.011, where R3 and R2 are [O III] 5007 and [O II] 3727 over Hβ. Fitted to 632 nearby SDSS galaxies and frozen, it matches the mean 4363 flux of 654 JWST galaxies at redshift 0.8–9.4 (measured/predicted 1.006 ± 0.018) and of 623 unseen SDSS galaxies (0.999 ± 0.008); 7,932 DESI galaxies lie 6% below it. In all three samples its loss is 44–94% below the published relations (Pilyugin et al. 2006; Pérez-Díaz et al. 2026) and up to 31% below the same relations refitted with four constants. That neon and oxygen lines trace temperature was known; the closed formula, its single constant and the test to redshift 9 without a detection cut are new."
claim_type: new discovery
kind: astrophysical-scaling-law
uat:
  - Emission line galaxies
  - H II regions
  - Metallicity
  - Scaling relations
moving: false
hunt: symbolic-regression-laws
discoverer: "Wentao Li (@VictorLiwentao)"
discovered_date: "2026-12-22"
viewer: figure
equation:
  latex: '\frac{F([\mathrm{O\,III}]\,4363)}{F([\mathrm{Ne\,III}]\,3869)} = \frac{1}{10}\,\ln\!\left[R_3\left(a + \frac{1}{R_2^{2}}\right)\right]'
  params: 'a = 0.579 ± 0.011 · R₃ = [O III] 5007/Hβ, R₂ = [O II] 3727/Hβ, dust-corrected; for R₃ > 3 and 5007/3727 < 16'
  baseline: 'Unseen galaxies: loss 44–56% below Pilyugin et al. (2006), 55–94% below Pérez-Díaz et al. (2026), 0.7–31% below both refitted with 4 constants'
images:
  figure: "findings/assets/neon-oxygen-auroral-law/auroral_law.webp"
  figure_caption: "A: predicted and measured ratio in three surveys never used in the fit. B: the same against redshift. C: PySR error against complexity. D: loss of every rival formula."
  figures:
    - src: "findings/assets/neon-oxygen-auroral-law/residuals.webp"
      caption: "Held-out residuals against [O II], [O III], ionization and nitrogen. The drop at 5007/3727 above 16 and the slope with nitrogen are where the law fails."
summary_rows:
  - label: constant
    value: "a = 0.579 ± 0.011"
    dim: "fitted to 632 SDSS galaxies at redshift 0.03–0.3, then frozen"
  - label: measured / predicted
    value: "SDSS 0.999 ± 0.008 · DESI 0.936 ± 0.003 · JWST 1.006 ± 0.018"
    dim: "623, 7,932 and 654 unseen galaxies, detected in 4363 or not"
  - label: loss against published relations
    value: "Pilyugin+06: 56%, 44%, 55% lower · Pérez-Díaz+26: 67%, 55%, 94% lower"
    dim: "SDSS, DESI, JWST; Pérez-Díaz+26 in whichever of its two published forms does better"
  - label: loss against the same relations refitted (4 constants)
    value: "Pilyugin+06: 10%, 6%, 31% lower · Pérez-Díaz+26: 3.9%, 1.8%, 0.7% lower"
    dim: "95% ranges for Pérez-Díaz+26: 1.9–5.9%, 1.4–2.1%, −1.1 to 2.4% (a tie in JWST)"
  - label: gas temperature
    value: "agrees with the direct method to 1–2%, scatter 6–8%"
    dim: "822 SDSS and DESI galaxies with a strong 4363 line, noise included"
  - label: where it fails
    value: "5007/3727 above 16: measured 21–31% below predicted"
    dim: "Two planned rules failed in DESI: amplitude within 5%, and within 2% of the best flexible model (7% worse)"
reproduce:
  command: "python3 findings/code/neon-oxygen-auroral-law/reproduce.py"
  files:
    - path: findings/code/neon-oxygen-auroral-law/reproduce.py
      label: Fits, held-out scores, bootstrap ranges, shuffles and mocks (under a minute)
    - path: findings/code/neon-oxygen-auroral-law/models.py
      label: The law and every rival formula
    - path: findings/code/neon-oxygen-auroral-law/lines.py
      label: Dust correction, line ratios and loss
    - path: findings/code/neon-oxygen-auroral-law/pysr_search.py
      label: The PySR search
    - path: findings/code/neon-oxygen-auroral-law/pysr_front.csv
      label: Accuracy against complexity for four searches, one with shuffled inputs
    - path: findings/code/neon-oxygen-auroral-law/preregistration.md
      label: Plan and amendment, frozen before the data were opened
    - path: findings/code/neon-oxygen-auroral-law/test_outcomes.csv
      label: Every test and control with its result, failures included
    - path: findings/code/neon-oxygen-auroral-law/results.json
      label: Output of reproduce.py
    - path: findings/code/neon-oxygen-auroral-law/lines_sdss.csv
      label: Line fluxes of the 632 training and 623 unseen SDSS galaxies
    - path: findings/code/neon-oxygen-auroral-law/lines_desi_1.csv
      label: Line fluxes of the DESI galaxies, part 1 of 4
    - path: findings/code/neon-oxygen-auroral-law/lines_desi_2.csv
      label: Part 2
    - path: findings/code/neon-oxygen-auroral-law/lines_desi_3.csv
      label: Part 3
    - path: findings/code/neon-oxygen-auroral-law/lines_desi_4.csv
      label: Part 4
    - path: findings/code/neon-oxygen-auroral-law/lines_jwst.csv
      label: Line fluxes of the JWST galaxies
    - path: findings/code/neon-oxygen-auroral-law/pairs_sdss_desi.csv
      label: 437 galaxies measured by both SDSS and DESI
    - path: findings/code/neon-oxygen-auroral-law/select_galaxies.py
      label: Selection cuts, from the public catalogues to the tables above
    - path: findings/code/neon-oxygen-auroral-law/get_sdss.py
      label: SDSS query
    - path: findings/code/neon-oxygen-auroral-law/get_desi.py
      label: DESI download
    - path: findings/code/neon-oxygen-auroral-law/make_figures.py
      label: Figures
  data_inputs: "SDSS DR8 MPA/JHU galSpecLine (via SkyServer DR18); DESI DR1 FastSpecFit v4.0, main bright programme; DAWN JWST Archive NIRSpec emission-line table v4.4"
credit:
  observed_by: "SDSS; DESI; the JWST/NIRSpec programmes in the DAWN JWST Archive"
  measured_by: "Line fluxes: MPA/JHU, FastSpecFit (DESI) and the DAWN JWST Archive. Fits: Wentao Li, with Claude Opus 5.6 (Anthropic)"
  found_by: "Wentao Li, with Claude Opus 5.6 (Anthropic)"
data:
  survey: "SDSS, DESI, JWST/NIRSpec"
  release: "SDSS DR8 MPA/JHU; DESI DR1 (FastSpecFit v4.0); DJA NIRSpec v4.4"
  usage_rules: "All inputs are public. The attached tables hold line fluxes relative to Hβ for the galaxies used."
known_check:
  date: "2026-12-22"
  sources:
    - "Skydex llms.txt and the 14 earlier entries of this hunt"
    - "arXiv, OpenAlex and web searches: 4363 prediction, [Ne III] and electron temperature, auroral lines, flux-flux relation, symbolic regression with emission lines"
    - "Pilyugin et al. (2006, 2009); Pérez-Díaz et al. (2026, arXiv:2605.25691); Langeroodi & Hjorth (2409.07455); DESIRED (2604.16273); Sanders et al. (2303.08149, 2508.10099); Mazzolari et al. (2404.10811)"
  result: "No published formula for 4363/3869, and no symbolic-regression formula for the temperature line, was found. The closest work is Pérez-Díaz et al. (2026), who derive the temperature from [O III]/[Ne III] and [O III]/[O II] with photoionization models."
reported_to: "not yet"
---

## Plain-language summary

The temperature of glowing gas in a galaxy tells astronomers how many heavy elements it holds, but it is read from an oxygen line so faint that most galaxies do not show it. We found a short formula with a single constant that predicts this line from four bright ones. Fitted to nearby galaxies only, it also gives the right average for galaxies seen by JWST up to 13 billion years back in time.

## Introduction

The ratio of [O III] 4363 to 5007 measures the electron temperature. When 4363 is too faint, astronomers use relations between bright lines. Pilyugin et al. (2006) linked 4363 to the oxygen lines, and Pérez-Díaz et al. (2026) used computer models to show that [Ne III] 3869, together with [O III]/[O II], also tracks temperature. Most such work uses only galaxies where 4363 is detected, which favours hot gas.

## Methods

We searched with PySR for 4363/3869 as a function of $R_2$ = [O II] 3727/Hβ and $R_3$ = [O III] 5007/Hβ. No line appears on both sides. The training set was half of the SDSS plates. We kept every galaxy, whether or not 4363 was detected, and fitted fluxes, not logarithms. The plan, the constants and the rivals were frozen before the other SDSS plates, DESI and JWST were opened. Pérez-Díaz et al. (2026) was found after the SDSS and JWST scores and added before DESI was read, so DESI is its only blind test.

## Results

$$\frac{F(4363)}{F(3869)} = \frac{1}{10}\ln\left[R_3\left(a + \frac{1}{R_2^2}\right)\right], \qquad a = 0.579 \pm 0.011.$$

Freeing the fixed numbers gives 0.098 ± 0.003 for the 1/10 and 1.3 ± 0.6 for the 1 above $R_2^2$. Multiplying by F(3869)/F(5007) gives 4363/5007 and so the temperature.

| Loss per galaxy, unseen sample | Galaxies | This law (1 constant) | Pérez-Díaz+26, refitted (4) | Pilyugin+06, refitted (4) | Pilyugin+06, published | Constant |
|---|---:|---:|---:|---:|---:|---:|
| SDSS | 623 | 0.784 | 0.816 | 0.867 | 1.780 | 1.736 |
| DESI | 7,932 | 0.868 | 0.884 | 0.927 | 1.537 | 1.339 |
| JWST | 654 | 0.719 | 0.724 | 1.045 | 1.595 | 1.223 |

Pérez-Díaz+26 as published scores 2.40, 2.25 and 12.7 at a fixed density of 1,000 cm⁻³, and 2.44, 1.91 and 11.5 with its density rule (10,000 cm⁻³ where [O III]/[O II] is above 16). It is meant for gas below 13,500 K; within that range the law is still at least 62%, 24% and 16% better. Our plan named both forms, but the first version of this page left out the density rule. It was added after submission; the law and every other score are unchanged.

Shuffling the oxygen ratios between galaxies destroys the relation, and mock surveys without a relation never produce it. It holds with no dust correction (amplitudes 0.98, 0.93, 0.99) and with three other lines, 4959, Hγ and 3726, in place of 5007, Hβ and 3727 (1.03, 0.95, 0.96). Keeping only JWST galaxies with 4363 above 3σ would raise the measured average by 13%, which is purely a selection effect.

## Discussion

Oxygen and neon are made together and their doubly ionized forms share the same gas, so 4363/3869 depends mostly on temperature. The law says how that temperature follows from the balance of [O III] and [O II].

It is not the last word. Two of our planned rules failed in DESI. The DESI line is 6% below the prediction, although DESI and SDSS themselves differ by 11% for the 437 galaxies both observed. And a flexible model without a formula does 7% better there, so some information is left, partly in metallicity: the residual falls with [N II]/Hα. The law is also not unique. A simpler PySR formula with [O II] alone, $0.319/(R_2 + 0.38)$, does 1.5% better in DESI but 17% worse in SDSS.

Where 5007/3727 exceeds 16 the measured line is 21–31% below the prediction, and at redshift above 7 it is 14% ± 5% below. JWST data alone do not prove the $R_3$ term (7% of shuffles do as well). Deeper JWST spectra of highly ionized galaxies are the next test.
