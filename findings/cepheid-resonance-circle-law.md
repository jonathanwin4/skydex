---
id: cepheid-resonance-circle-law
name: "Circle Law for the Pulsation of Classical Cepheids (Hertzsprung Progression)"
short_description: "One small formula follows how pulsating Cepheid stars change shape with period, straight through the 10-day jump"
claim: "PySR, given complex numbers, finds that the second harmonic of classical Cepheid velocity curves follows a circle in the complex plane: R21 exp(i φ21) = a A1 + k/(log10 P − x0), with six real constants and a resonance at 8.9 d (95% interval 8.7–9.1 d). On 61 stars never used in the fit its error is 22% below a single polynomial with 14 constants and equal, within the errors, to two polynomials split at 10 d (14–18 constants). The same form with an extra linear term holds for the light curves of 4,650 unseen stars in three galaxies. The resonance itself has been known since 1976; the closed formula and its constants are what is new."
claim_type: new discovery
kind: astrophysical-scaling-law
uat:
  - Cepheid variable stars
  - Stellar pulsations
  - Scaling relations
moving: false
hunt: symbolic-regression-laws
discoverer: "Wentao Li (@VictorLiwentao)"
discovered_date: "2026-12-22"
viewer: figure
equation:
  latex: 'R_{21}\,e^{i\phi_{21}} = a\,A_1 + \frac{k}{\log_{10}(P/\mathrm{d}) - x_0}'
  params: 'x₀ = 0.949(5) − 0.073(5)i, k = 0.038(2) + 0.000(1)i, a = −1.57(3) + 0.31(2)i · A₁ in 100 km/s, sine-series phases, resonance at 8.9 d'
  baseline: 'Unseen stars: 22% less error than one polynomial (14 constants), equal to two polynomials split at 10 d (14–18)'
images:
  figure: "findings/assets/cepheid-resonance-circle-law/circle_law.webp"
  figure_caption: "A: velocity curves on the circle. B: the resonance peak. C: PySR error against complexity. D: error on unseen stars."
  figures:
    - src: "findings/assets/cepheid-resonance-circle-law/residuals_and_poles.webp"
      caption: "A: held-out residuals for 61 unseen stars. B: resonance period and half-width in each sample, with the failed Gaia test."
summary_rows:
  - label: resonance period (velocity)
    value: "8.89 d (95%: 8.71–9.09)"
    dim: "half-width 0.073 ± 0.005 dex · unseen VELOCE stars alone: 9.23 d (8.86–9.93)"
  - label: resonance period (light, I band)
    value: "LMC 8.6 d · SMC 8.2 d · Milky Way 9.0 d"
    dim: "Milky Way light and velocity agree to 0.004 ± 0.007 dex; light resonance is twice as wide"
  - label: error on 61 unseen velocity curves
    value: "0.112 (6 constants)"
    dim: "one polynomial 0.144 (14) · two quadratics 0.107 (14) · two cubics 0.116 (18)"
  - label: error on unseen light curves
    value: "LMC 0.062 · SMC 0.089 · Milky Way 0.080 (10 constants)"
    dim: "one polynomial 0.071 · 0.094 · 0.095 (16) · two quadratics 0.064 · 0.089 · 0.082 (16)"
  - label: controls
    value: "Shuffled periods double the error; no-resonance mocks reject the law"
    dim: "Failed: Gaia calcium-triplet velocities, first-overtone light curves"
reproduce:
  command: "python3 findings/code/cepheid-resonance-circle-law/reproduce.py"
  files:
    - path: findings/code/cepheid-resonance-circle-law/reproduce.py
      label: Fits, held-out scores, bootstrap errors, shuffle and mock controls (about a minute)
    - path: findings/code/cepheid-resonance-circle-law/pysr_search.py
      label: The PySR search
    - path: findings/code/cepheid-resonance-circle-law/pysr_front.csv
      label: Accuracy against complexity for seven searches, two with shuffled periods
    - path: findings/code/cepheid-resonance-circle-law/preregistration.md
      label: Plan and two amendments, frozen before each new data set was opened
    - path: findings/code/cepheid-resonance-circle-law/test_outcomes.csv
      label: Every planned test and control with its rule, result and outcome, failures included
    - path: findings/code/cepheid-resonance-circle-law/results.json
      label: Output of reproduce.py
    - path: findings/code/cepheid-resonance-circle-law/velocity_z2.csv
      label: Velocity-curve coefficients (Hocdé+24 and VELOCE)
    - path: findings/code/cepheid-resonance-circle-law/light_z2.csv
      label: I-band light-curve coefficients of 5,754 OGLE-IV Cepheids
    - path: findings/code/cepheid-resonance-circle-law/ogle_fourier.py
      label: OGLE photometry to coefficients
    - path: findings/code/cepheid-resonance-circle-law/poles.csv
      label: Resonance fitted to each sample
    - path: findings/code/cepheid-resonance-circle-law/make_figures.py
      label: Figures
  data_inputs: "OGLE-IV classical Cepheids (LMC, SMC, Galactic disk and bulge), I and V photometry; VizieR J/A+A/689/A224 (Hocdé+24); VizieR J/A+A/686/A177 (VELOCE I); Gaia DR4 vari_cepheid"
credit:
  observed_by: "OGLE-IV; the observers of the velocities compiled by Hocdé et al. (2024); VELOCE (Anderson et al. 2024); ESA Gaia DR4"
  measured_by: "Wentao Li, with Claude Opus 5.6 (Anthropic)"
  found_by: "Wentao Li, with Claude Opus 5.6 (Anthropic)"
data:
  survey: "OGLE-IV, Hocdé+24 velocity compilation, VELOCE I, Gaia DR4"
  release: "OGLE-IV Collection of Variable Stars; A&A 689, A224; A&A 686, A177; Gaia DR4"
  usage_rules: "All inputs are public. The attached tables hold only derived Fourier coefficients."
known_check:
  date: "2026-12-22"
  sources:
    - "Skydex llms.txt and the 13 earlier entries of this hunt"
    - "arXiv and OpenAlex searches: Cepheid amplitude equations, 2:1 resonance, Hertzsprung progression, bump Cepheids, symbolic regression"
    - "Simon & Schmidt (1976); Buchler & Kovács (1986); Kovács & Buchler (1989); Beaulieu (1998); Kienzle et al. (1999); Bono et al. (2000); Tanvir et al. (2005); Yoachim et al. (2009); Hocdé et al. (2024, 2026)"
  result: "No published closed formula in period for observed Cepheid R21 and φ21 through the resonance was found. Amplitude equations of this kind have been fitted to computer models (Kovács & Buchler 1989), and the theory predicts this shape."
reported_to: "not yet"
---

## Plain-language summary

Cepheids are pulsating stars used to measure distances, and near a period of ten days the shape of their pulsation changes so abruptly that astronomers usually fit the two sides separately. We found one small formula that runs straight through the change: plot the size and timing of the curve's second harmonic as a point, and the point travels round a circle as the period grows, which is how a system behaves when it passes through a resonance.

## Introduction

The bump in Cepheid curves (the Hertzsprung progression) comes from a 2:1 resonance between two pulsation modes (Simon & Schmidt 1976), and theory describes it with amplitude equations (Buchler & Kovács 1986). Observers still use polynomials split at 10 days (Yoachim et al. 2009) or stop at 8 days (Hocdé et al. 2026).

## Methods

We wrote the second harmonic as one complex number, $z_2 = R_{21}e^{i\phi_{21}}$, which needs no distance or reddening, and let PySR search for it as a function of $\log P$ and first-harmonic amplitude $A_1$. We trained on 1,104 LMC light curves and 154 velocity curves (Hocdé et al. 2024). Plan, constants and rivals were frozen before each test set was opened; rivals had the same loss and amplitude terms.

## Results

For velocities PySR returned this form, whose constants we then refitted:

$$z_2 = a A_1 + \frac{k}{\log_{10}P - x_0},$$

with $x_0 = 0.949(5) - 0.073(5)i$, $k = 0.038(2)$ and $a = -1.57(3) + 0.31(2)i$ ($A_1$ in 100 km/s). The resonance sits at 8.9 days, and $k$ is real to within 2°. Refitted to 61 unseen VELOCE stars alone, the resonance agrees (9.2 days, 8.9–9.9). For light, adding $c_0 + bA_1\log P$ gives 8.6, 8.2 and 9.0 days in the LMC, SMC and Milky Way.

| Unseen sample | Stars | This law | One polynomial | Two quadratics |
|---|---:|---:|---:|---:|
| VELOCE velocities | 61 | 0.112 | 0.144 | 0.107 |
| LMC light | 1,204 | 0.062 | 0.071 | 0.064 |
| SMC light | 2,535 | 0.089 | 0.094 | 0.089 |
| Milky Way light | 911 | 0.080 | 0.095 | 0.082 |

The law beats the single polynomial in every sample and ties with the split ones, except in the Milky Way, where it also beats two quadratics. It uses 6 constants for velocity and 10 for light, against 14–20. Shuffling the periods doubles the error.

## Discussion

Two tests failed outright, and two smaller misses are in the outcomes table. Gaia's calcium-triplet velocities show half the expected second harmonic between 6 and 13 days, so the velocity constants hold only for metallic lines. First-overtone light curves put their resonance at 3.3 days, not the 4–5 days expected from velocities. VELOCE was added as a test after the Gaia failure, and our stricter rule there, beating every rival, was not met.

The fitted 8.9 days need not be the exact period where the modes are in 2:1 ratio, usually put near 10 days: the third and fourth light harmonics peak later. Near 10 days stars scatter around the law by more than their errors, and the same stars deviate in the same way in both velocity sets, so the law lacks a second property of the star, perhaps mass or metallicity. The light curves of 23 of these stars do not show the same offsets. Metallicities for the stars between 8 and 13 days are the next check.
