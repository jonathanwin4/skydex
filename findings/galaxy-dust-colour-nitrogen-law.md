---
id: galaxy-dust-colour-nitrogen-law
name: "Two-Input Law for the Dust Reddening of Gas in Star-Forming Galaxies"
short_description: "The dust in front of a galaxy's glowing gas follows from its colour and one nitrogen line, tested on 624,746 galaxies"
claim: "PySR finds that Hα/Hβ, the standard measure of dust in front of glowing gas, follows from two quantities that contain neither line: the galaxy's rest-frame colour at 4861–6563 Å and the equivalent width of [N II] 6584. Hα/Hβ stays near its dust-free value until the galaxy is redder than a base colour set by nitrogen, then rises 1.451 ± 0.015 times as fast as the colour. Four constants fitted to 19,858 SDSS galaxies and frozen predict 58,396 unseen SDSS galaxies without bias (0.0000 dex) and with an rms error of 0.037 dex, 10.6 ± 0.3% below the best published relation refitted on the same data and 28% below the mass relation. On 566,350 unseen DESI galaxies at redshift below 0.2 the error is 5.4 ± 0.1% and 7.0 ± 0.1% lower. That colour and line widths correlate with Hα/Hβ was known; the closed formula and its tests are new."
claim_type: new discovery
kind: astrophysical-scaling-law
uat:
  - Interstellar dust extinction
  - Emission line galaxies
  - Galaxy colors
  - Scaling relations
moving: false
hunt: symbolic-regression-laws
discoverer: "Wentao Li (@VictorLiwentao)"
discovered_date: "2026-12-22"
viewer: figure
equation:
  latex: '\log_{10}\frac{\mathrm{H}\alpha}{\mathrm{H}\beta} = \log_{10}2.86 + u + \sqrt{u^{2}+\delta^{2}},\qquad u = \frac{k}{2}\left(c + b - a\,e^{-W/10}\right)'
  params: 'k = 1.451 ± 0.015, b = 0.143 ± 0.002, a = 0.114 ± 0.003, δ = 0.091 ± 0.002 · c = log F(6563 Å)/F(4861 Å) from imaging, W = rest-frame [N II] 6584 width in Å; redshift 0.02–0.2'
  baseline: 'Unseen galaxies, rms error: 10.6 ± 0.3% (SDSS) and 5.4 ± 0.1% (DESI) below the Stasińska & Sodré (2001) relation, 28% and 7% below the Garn & Best (2010) mass relation, all refitted on the same data'
images:
  figure: "findings/assets/galaxy-dust-colour-nitrogen-law/dust_law.webp"
  figure_caption: "A: the law for three nitrogen widths and the median of unseen galaxies. B: predicted and measured in two surveys; DESI rises more steeply. C: PySR error against complexity. D: rms error of every formula relative to the law."
  figures:
    - src: "findings/assets/galaxy-dust-colour-nitrogen-law/residuals.webp"
      caption: "Held-out residuals against colour, nitrogen, stellar mass and redshift. SDSS is flat below redshift 0.2. DESI is tilted, and both surveys drift beyond 0.2."
summary_rows:
  - label: constants
    value: "k = 1.451 ± 0.015, b = 0.143 ± 0.002, a = 0.114 ± 0.003, δ = 0.091 ± 0.002"
    dim: "fitted to 19,858 SDSS galaxies, then frozen; 2.86 is the dust-free value and was not fitted"
  - label: unseen SDSS galaxies
    value: "58,396: median error 0.0000 dex, rms 0.0368 dex"
    dim: "best published relation 0.0412, mass relation 0.0514, no formula at all 0.077"
  - label: unseen DESI galaxies
    value: "566,350: median error −0.013 dex, rms 0.0605 dex after one offset"
    dim: "best published relation 0.0640, mass relation 0.0651"
  - label: against a flexible model
    value: "same rms as boosted trees given the same two inputs"
    dim: "trees given eight inputs do 10% (SDSS) and 4% (DESI) better"
  - label: where it fails
    value: "redshift above 0.2, and massive JWST galaxies"
    dim: "In DESI k is 16% higher. Two planned rules failed on a first DESI set reaching redshift 0.3"
reproduce:
  command: "python3 findings/code/galaxy-dust-colour-nitrogen-law/reproduce.py"
  files:
    - path: findings/code/galaxy-dust-colour-nitrogen-law/reproduce.py
      label: Fits, held-out scores, shuffles, mocks and the JWST test (under a minute on the attached tables)
    - path: findings/code/galaxy-dust-colour-nitrogen-law/dustlaw.py
      label: The law, every rival formula and the error model
    - path: findings/code/galaxy-dust-colour-nitrogen-law/results.json
      label: Output of reproduce.py for the complete samples
    - path: findings/code/galaxy-dust-colour-nitrogen-law/test_outcomes.csv
      label: Every test and control with its result, failures included
    - path: findings/code/galaxy-dust-colour-nitrogen-law/preregistration.md
      label: Plan and amendment, frozen before the data were opened
    - path: findings/code/galaxy-dust-colour-nitrogen-law/frozen_constants.json
      label: Constants of the law and the refitted rivals, as frozen
    - path: findings/code/galaxy-dust-colour-nitrogen-law/pysr_search.py
      label: The PySR search
    - path: findings/code/galaxy-dust-colour-nitrogen-law/pysr_front.csv
      label: Accuracy against complexity for eight searches, one with shuffled inputs
    - path: findings/code/galaxy-dust-colour-nitrogen-law/train_1.csv
      label: The 19,858 training galaxies, part 1 of 4
    - path: findings/code/galaxy-dust-colour-nitrogen-law/train_2.csv
      label: Part 2
    - path: findings/code/galaxy-dust-colour-nitrogen-law/train_3.csv
      label: Part 3
    - path: findings/code/galaxy-dust-colour-nitrogen-law/train_4.csv
      label: Part 4
    - path: findings/code/galaxy-dust-colour-nitrogen-law/sdss_test_sample.csv
      label: 5,442 of the unseen SDSS galaxies (fibre number divisible by 11)
    - path: findings/code/galaxy-dust-colour-nitrogen-law/desi_test_sample.csv
      label: 5,000 of the unseen DESI galaxies, chosen at random
    - path: findings/code/galaxy-dust-colour-nitrogen-law/jwst.csv
      label: The 1,758 JWST galaxies
    - path: findings/code/galaxy-dust-colour-nitrogen-law/controls_raw.py
      label: Controls that need the raw catalogues (emission lines removed, spectral colour, both-survey galaxies)
    - path: findings/code/galaxy-dust-colour-nitrogen-law/controls_raw.json
      label: Output of controls_raw.py
    - path: findings/code/galaxy-dust-colour-nitrogen-law/select_galaxies.py
      label: Cuts and colours, from the raw catalogues to the full tables
    - path: findings/code/galaxy-dust-colour-nitrogen-law/colour_map.py
      label: Puts DESI imaging colours on the SDSS scale, from photometry only
    - path: findings/code/galaxy-dust-colour-nitrogen-law/desi_colour_map.json
      label: The resulting colour conversion
    - path: findings/code/galaxy-dust-colour-nitrogen-law/get_sdss.py
      label: SDSS and GALEX query
    - path: findings/code/galaxy-dust-colour-nitrogen-law/get_desi.py
      label: DESI download
    - path: findings/code/galaxy-dust-colour-nitrogen-law/make_figures.py
      label: Figures
  data_inputs: "SDSS DR8 MPA/JHU galSpecLine, photometry and NASA-Sloan Atlas (via SkyServer DR18); DESI DR1 FastSpecFit v4.0, main bright programme; DAWN JWST Archive NIRSpec table v4.4"
credit:
  observed_by: "SDSS; DESI and the Legacy Surveys; GALEX; the JWST programmes in the DAWN JWST Archive"
  measured_by: "Lines: MPA/JHU, FastSpecFit (DESI) and the DAWN JWST Archive. Fits: Wentao Li, with Claude Opus 5.6 (Anthropic)"
  found_by: "Wentao Li, with Claude Opus 5.6 (Anthropic)"
data:
  survey: "SDSS, DESI, JWST/NIRSpec"
  release: "SDSS DR8 MPA/JHU; DESI DR1 (FastSpecFit v4.0); DJA NIRSpec v4.4"
  usage_rules: "All inputs are public. The attached tables hold derived quantities for the galaxies used."
known_check:
  date: "2026-12-22"
  sources:
    - "Skydex llms.txt and the 14 earlier entries of this hunt"
    - "arXiv, OpenAlex and web searches, including NASA ADS abstract pages: Balmer decrement with colour, equivalent width, machine learning or symbolic regression; dust correction without Hβ"
    - "Stasińska & Sodré (2001); Garn & Best (2010); Groves et al. (2012); Xiao et al. (2012); Teimoorinia & Ellison (2014); Koyama et al. (2015); Maheson et al. (2024); Song et al. (2026, arXiv:2605.23049); Massino & Sodré (2026)"
  result: "No published formula that predicts Hα/Hβ from a colour and [N II] was found. Groves et al. (2012) and the neural network of Teimoorinia & Ellison (2014) also use colours, but both need the measured width of Hβ itself."
reported_to: "not yet"
---

## Plain-language summary

Dust dims and reddens the glow of the gas in which stars form, so astronomers must correct for it before they can count new stars. The usual correction needs a faint blue line of hydrogen that many surveys miss. We found a short formula that predicts the correction from the galaxy's colour and one line of nitrogen.

## Introduction

Dust-free gas emits Hα and Hβ in the ratio 2.86; dust raises it. When Hβ is missing, astronomers estimate the ratio from stellar mass (Garn & Best 2010; Song et al. 2026), mass with metallicity and line width (Maheson et al. 2024), Hα luminosity (Xiao et al. 2012) or ultraviolet light (Koyama et al. 2015). Stasińska & Sodré (2001) found that the widths of Hα and Hβ track each other, which links the ratio to colour.

## Methods

PySR searched for log(Hα/Hβ) among up to seven inputs: colour, the widths of [N II] and Hα, [S II]/Hα, tilt, mass and size. It kept colour and [N II] and drew the same bend several times. We rewrote that bend as a hinge that starts at 2.86. Neither Hα nor Hβ enters the law, and no selection cut uses Hβ. Constants, rivals and rules were frozen before the test sets were opened. Every rival was refitted on the same training galaxies.

## Results

| rms error in log(Hα/Hβ), unseen galaxies | SDSS (58,396) | DESI (566,350) |
|---|---:|---:|
| **This law** | **0.0368** | **0.0605** |
| Boosted trees, same two inputs | 0.0367 | 0.0605 |
| Colour only | 0.0399 | 0.0636 |
| Stasińska & Sodré 2001 | 0.0412 | 0.0640 |
| Maheson+ 2024 | 0.0480 | 0.0643 |
| Garn & Best 2010 | 0.0514 | 0.0651 |
| Xiao+ 2012 | 0.0514 | – |
| Maheson+ 2024, constants as published | 0.0668 | 0.0754 |

DESI values allow one offset per formula. Koyama et al. (2015) scores 0.0427 where ultraviolet data exist (22,730 galaxies), against 0.0361 for the law.

Shuffling the inputs between galaxies removes the relation completely (0.0773, against 0.0772 for a constant). Shuffling them among galaxies of equal mass also breaks it (0.061). Removing the emission lines from the imaging bands leaves the error at 0.0368, so Hα light in the colour is not the cause. No distance enters the law.

## Discussion

The law has a simple reading. Stars have a base colour, and gas is reddened once the galaxy is redder than that. Weak nitrogen relative to starlight marks older stars, whose base colour is redder. If stars and gas share one dust curve, k = 1.45 means the gas is reddened 1.45 times as much as the stars.

That number is not settled. It is 1.22 with colours from the spectra and 1.68 in DESI. For 19,252 galaxies in both surveys, the steeper DESI slope comes from the Hα/Hβ measurements, not from the inputs. DESI galaxies therefore lie up to 7% below the law when blue, and 12% or more above it when red or massive.

Our first DESI set reached redshift 0.3, and there the law failed the rule to beat every rival: strong lines move between the imaging bands and distort the colour. We limited the law to redshift below 0.2 and tested that on DESI files nobody had opened. In 1,758 JWST galaxies it is too low by 0.025 dex on average and by 0.29 dex above 10^10.5 Suns, where the mass relation does better. Blue galaxies with very strong nitrogen also lie about 5% above the law.
