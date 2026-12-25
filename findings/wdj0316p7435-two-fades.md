---
id: wdj0316p7435-two-fades
name: "WDJ031621.42+743522.24 (Gaia DR3 547832493174399488): a white dwarf candidate that faded twice for weeks"
short_description: "ZTF and ATLAS independently detected a white dwarf candidate losing over 40% of its light for two months in 2018"
claim: "WDJ031621.42+743522.24 (G = 20.0), a white dwarf candidate flagged on two public lists of automated dimming candidates, lost about 41% of its light in ZTF g and r from about 6 August to 6 October 2018; ATLAS independently shows the same fade (0.56 \u00b1 0.08 of normal light on 17 nights) and so does a Gaia DR4 transit (0.49 \u00b1 0.01). ATLAS (0.22 \u00b1 0.10 on 13 nights in January and February 2018) and Gaia also show an earlier fade, the deeper one according to ATLAS; the cause of both is unknown, and there is no spectrum."
claim_type: "confirmation and dating of fades in a star on automated candidate lists"
status: candidate
kind: "fading white dwarf candidate"
uat:
  - White dwarf stars
  - Variable stars
  - Debris disks
moving: false
discoverer: "Josh Ludan (@JMRLudan), with AI agents (Claude)"
discovered_date: "2026-12-24"
viewer: data-plot
images:
  cutout: null
  fov_arcsec: 36
  survey: auto
coords:
  ra_deg: 49.089502
  dec_deg: 74.589534
  epoch_mjd: null
identifiers:
  - "WDJ031621.42+743522.24"
  - "Gaia DR3 547832493174399488"
  - "Gaia DR4 547832493174399488"
  - "ZTF21abxvapi"
summary_rows:
  - label: "Second fade, 2018"
    value: "41% fainter, about 6 Aug to 6 Oct"
    dim: "ZTF g 0.60 \u00b1 0.02 and r 0.57 \u00b1 0.01 of normal light, 46 nights, two detectors. Normal again on 31 October; no data between"
  - label: "ATLAS and Gaia, second fade"
    value: "0.56 \u00b1 0.08 and 0.49 \u00b1 0.01"
    dim: "ATLAS on 17 nights; Gaia in one transit on 29 August 2018"
  - label: "First fade, winter 2017-18"
    value: "down to 0.22 \u00b1 0.10"
    dim: "ATLAS, 13 nights, 8 January to 21 February 2018, window chosen after the look. Gaia 0.66 and 0.70 on 19 December 2017, over by 6 March"
  - label: "Colour"
    value: "same depth in g and r"
    dim: "Ratio of the depths in magnitudes 1.00 \u00b1 0.08"
  - label: "Star"
    value: "G = 20.0, about 1,200 light-years"
    dim: "White dwarf probability 0.90, about 10,700 K if it has a hydrogen atmosphere; no spectrum"
viewer_data:
  plot:
    mode: xy
    x_label: "Year"
    y_label: "Light (1 = normal)"
    series:
      - label: "ZTF g, 10-day means"
        points: [[2018.438, 1.297, 0.12], [2018.511, 0.956, 0.074], [2018.538, 0.917, 0.048], [2018.556, 1.004, 0.107], [2018.592, 0.748, 0.044], [2018.62, 0.641, 0.027], [2018.635, 0.621, 0.045], [2018.675, 0.53, 0.027], [2018.699, 0.573, 0.022], [2018.722, 0.709, 0.048], [2018.756, 0.62, 0.054], [2018.841, 0.927, 0.045], [2018.86, 1.001, 0.035], [2018.957, 1.079, 0.071], [2018.966, 1.14, 0.085], [2019.003, 0.866, 0.061], [2019.023, 1.026, 0.041], [2019.068, 1.102, 0.083], [2019.076, 1.061, 0.078], [2019.106, 0.905, 0.058], [2019.15, 0.944, 0.078], [2019.153, 0.907, 0.104], [2019.203, 1.187, 0.079], [2019.229, 0.977, 0.106], [2019.243, 0.974, 0.106], [2019.271, 0.948, 0.061], [2019.5, 1.048, 0.114], [2019.518, 1.022, 0.064], [2019.548, 1.091, 0.05], [2019.574, 1.004, 0.035], [2019.602, 1.014, 0.055], [2019.63, 0.973, 0.049], [2019.658, 0.954, 0.063], [2019.686, 0.925, 0.04], [2019.719, 1.023, 0.051], [2019.743, 0.969, 0.039], [2019.769, 0.985, 0.042], [2019.793, 1.335, 0.085], [2019.824, 0.985, 0.052], [2019.843, 1.013, 0.033]]
      - label: "ZTF r, 10-day means"
        points: [[2018.538, 1.019, 0.072], [2018.559, 0.872, 0.055], [2018.588, 0.805, 0.044], [2018.621, 0.591, 0.027], [2018.643, 0.531, 0.032], [2018.673, 0.534, 0.025], [2018.698, 0.569, 0.024], [2018.728, 0.659, 0.038], [2018.761, 0.533, 0.062], [2018.841, 0.953, 0.032], [2018.861, 1.054, 0.06], [2018.886, 1.005, 0.053], [2018.918, 1.004, 0.04], [2018.95, 0.898, 0.046], [2018.966, 1.043, 0.07], [2019.007, 1.007, 0.048], [2019.019, 0.897, 0.055], [2019.061, 0.939, 0.058], [2019.106, 0.957, 0.08], [2019.148, 0.971, 0.054], [2019.16, 0.932, 0.079], [2019.202, 1.209, 0.132], [2019.207, 1.175, 0.105], [2019.243, 0.959, 0.073], [2019.273, 1.287, 0.075], [2019.5, 0.95, 0.126], [2019.521, 1.013, 0.064], [2019.548, 1.008, 0.039], [2019.574, 0.941, 0.03], [2019.608, 0.975, 0.053], [2019.629, 1.013, 0.034], [2019.655, 0.921, 0.053], [2019.692, 0.944, 0.054], [2019.712, 0.996, 0.042], [2019.744, 0.909, 0.04], [2019.772, 1.004, 0.045], [2019.795, 0.984, 0.038], [2019.825, 1.126, 0.041], [2019.849, 0.999, 0.028], [2019.864, 0.998, 0.109]]
      - label: "ATLAS, 14-day means"
        points: [[2017.653, 0.999, 0.129], [2017.701, 0.965, 0.201], [2017.746, 0.856, 0.166], [2017.782, 1.064, 0.153], [2017.811, 0.838, 0.141], [2017.862, 1.128, 0.242], [2017.976, 0.491, 0.145], [2018.004, 0.508, 0.211], [2018.036, 0.195, 0.123], [2018.11, 0.05, 0.177], [2018.205, 0.903, 0.237], [2018.619, 0.692, 0.177], [2018.655, 0.636, 0.232], [2018.687, 0.407, 0.128], [2018.734, 0.713, 0.194], [2018.768, 0.904, 0.138], [2018.794, 0.66, 0.172], [2018.849, 0.905, 0.104], [2018.869, 1.017, 0.191], [2019.003, 0.8, 0.144], [2019.03, 0.972, 0.123], [2019.07, 1.042, 0.13], [2019.662, 0.793, 0.241], [2019.682, 0.905, 0.108], [2019.729, 0.983, 0.118], [2019.764, 0.949, 0.103], [2019.808, 1.086, 0.111], [2019.839, 1.05, 0.099]]
      - label: "Gaia DR4 transits"
        points: [[2017.4, 1.013, 0.024], [2017.537, 1.035, 0.031], [2017.617, 0.978, 0.023], [2017.702, 1.019, 0.031], [2017.806, 1.011, 0.025], [2017.847, 1.028, 0.041], [2017.849, 1.03, 0.044], [2017.964, 0.675, 0.031], [2018.175, 0.929, 0.028], [2018.26, 0.996, 0.026], [2018.383, 0.985, 0.038], [2018.441, 0.95, 0.024], [2018.572, 0.898, 0.027], [2018.657, 0.487, 0.025], [2018.841, 0.96, 0.027], [2018.876, 0.978, 0.025], [2018.994, 0.97, 0.025], [2019.032, 0.976, 0.028], [2019.136, 0.995, 0.035], [2019.216, 0.985, 0.044], [2019.292, 0.953, 0.026], [2019.426, 0.984, 0.031], [2019.487, 0.966, 0.028], [2019.539, 0.991, 0.025], [2019.645, 0.963, 0.037], [2019.728, 1.008, 0.022], [2019.804, 0.985, 0.026], [2019.807, 1.0, 0.031]]
reproduce:
  command: "python3 findings/code/wdj0316p7435-two-fades/verify.py"
  files:
    - path: findings/code/wdj0316p7435-two-fades/verify.py
      label: "Recounts the quoted light levels from the tables"
    - path: findings/code/wdj0316p7435-two-fades/nights.csv
      label: "Nightly means of ZTF, ATLAS and Gaia, relative to the normal level"
    - path: findings/code/wdj0316p7435-two-fades/windows.csv
      label: "Light in each time window quoted, with errors"
    - path: findings/code/wdj0316p7435-two-fades/atlas_comparison_stars.csv
      label: "Four stars of similar brightness on the same ATLAS images"
    - path: findings/code/wdj0316p7435-two-fades/searches.json
      label: "Where earlier reports were looked for"
  data_inputs: "ZTF public light curves (IRSA); public ATLAS images through CATCH (University of Maryland), measured by us; Gaia DR4 epoch photometry (ESA)"
credit:
  observed_by: "ZTF; ATLAS; ESA Gaia (DPAC)"
  measured_by: "ZTF and Gaia pipelines; Josh Ludan with AI agents (photometry on ATLAS images)"
  found_by: "Listed as an automated, unvetted candidate by the University of Auckland eResearch run on ZTF light curves and in the table of CraigVG/wd-fading-gaia-dr4 (Gaia DR4). Found separately, dated and confirmed in ZTF and ATLAS by Josh Ludan, with AI agents (Claude)."
data:
  survey: "ZTF; ATLAS; Gaia DR4"
  release: "ZTF public light curves to 2025; ATLAS public images; Gaia DR4 epoch photometry"
  usage_rules: "Public data. Gaia: ESA Gaia mission, processed by the Gaia DPAC"
known_check:
  date: "2026-12-23"
  sources: ["Skydex", "VSX (VizieR copy)", "NASA ADS", "arXiv 2609.08923, 2502.05502, 2012.00035, 2608.19493, 2609.04314", "GitHub lists of dimming white dwarfs", "Gaia DR4", "ALeRCE"]
  result: "The star is one of 970 unvetted ZTF candidates of the University of Auckland eResearch run (github.com/UoA-eResearch/citations, run astronomy-ztf-wd-debris-transit-occurrence) and rank 19 of 148 in a table of Gaia DR4 dimming candidates (github.com/CraigVG/wd-fading-gaia-dr4), which has both Gaia dips but calls the star quiet in ZTF. Gaia DR4 flags it as variable with the automatic class eclipsing (0.91) and gives no period. Neither list gives dates or a second survey. It is not among the white dwarfs with transiting debris of arXiv 2609.08923, 2502.05502 and 2012.00035, nor in VSX or ADS. SIMBAD could not be reached on 2026-12-23. Full log: findings/code/wdj0316p7435-two-fades/searches.json."
reported_to: "not yet"
---

## Plain-language summary

A faint star that is probably a white dwarf lost more than 40% of its light for two months in 2018, after an even deeper fade the winter before. Dust from a broken-up asteroid passing in front of it could do that.

## Introduction

WDJ031621.42+743522.24 already stands on two public lists of automatically flagged candidates, one from ZTF (University of Auckland eResearch, "not vetted") and one from Gaia DR4 (CraigVG/wd-fading-gaia-dr4), which lists it as quiet in ZTF. Gaia DR4 calls it variable, class eclipsing, and gives no period. The closest relatives are the white dwarfs with deep, months-long fades found in ZTF alerts (arXiv 2609.08923); this star is not among them.

## Methods

We used all clean ZTF exposures from 2018 to 2025 (738 in g, 838 in r), the Gaia DR4 transits, and our own measurements of the star on 595 public ATLAS images from July 2017 to February 2020. Four stars of similar brightness on the same ATLAS images served as comparison. The window of the first fade was chosen after the look at the ATLAS data.

## Results

**The second fade is seen by ZTF, ATLAS and Gaia.** Both ZTF bands and two different detectors agree, and before and after it the star is steady.

| Light, 1 = normal | ZTF g | ZTF r | ATLAS | Gaia |
|---|---|---|---|---|
| Until November 2017 | no data | no data | 1.00 ± 0.06 | 1.01 ± 0.01 |
| First fade, 8 Jan to 21 Feb 2018 | no data | no data | 0.22 ± 0.10 | no transit |
| Second fade, 5 Aug to 7 Oct 2018 | 0.60 ± 0.02 | 0.57 ± 0.01 | 0.56 ± 0.08 | 0.49 ± 0.01 |
| 31 Oct to 28 Dec 2018 | 1.00 ± 0.04 | 0.98 ± 0.02 | 0.92 ± 0.09 | 0.97 ± 0.02 |

**The first fade was deeper.** Gaia caught its beginning on 19 December 2017 with 0.66 and 0.70 of the normal light, ATLAS its depth in January and February, and on 6 March 2018 Gaia had the star at 0.91 and 0.95. In the ATLAS windows of the two fades the comparison stars stay between 0.93 and 1.11.


## Discussion

In length and depth the fades match the events of arXiv 2609.08923, which are put down to dust from broken-up asteroids. Two things differ. The stars there redden as they fade, about as much as behind interstellar dust; here the depth is equal in g and r (ratio 1.00 ± 0.08), which points to large grains or something opaque. And the six stars with long events there faded once in 7.6 years, this one twice within eight months and not again in the ZTF data up to October 2025, which have yearly gaps of up to five months. ZTF issued no dimming alert here: the missing light was only of about magnitude 21, and one reference image was taken during the fade.

There is no spectrum, so the white dwarf is likely and not proven, and a cataclysmic variable that switches off is not fully excluded, although the star is otherwise steady. The depth of the first fade rests on ATLAS alone, close to its limit. A source 4 arcseconds away (i = 21.2) is far too faint to cause the fades.

A spectrum with an 8-metre telescope would decide: calcium lines in a white dwarf would point to debris.
