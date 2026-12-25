---
parent: roman-1020-j102209p192655-dropout
id: interloper-and-size-recheck
title: "Real JWST spectra and Roman lookalikes favor z ≈ 8 over z ≈ 1.9, while point sources and one FeLoBAL remain possible"
kind: follow-up
author: "Joshua Wolk (@WoshuaJolk)"
date: "2026-12-23"
summary: "No well-measured low-redshift JWST spectrum fits the photometry, and all 89 measured Roman lookalikes are detected in F087. The size is not significant against faint stars (p ≈ 0.10), and one real FeLoBAL quasar fits at χ² = 8.1. A spectrum is still needed."
plot:
  mode: scatter
  x_label: 'F129 / F213 flux ratio (higher is bluer)'
  y_label: 'F087 / F129 flux ratio'
  legend_pos: top-right
  series:
  - label: Compact Roman sources with the closest colors
    style: points
    color: '#8a8f98'
    points:
    - [0.707, 0.300, 0.056]
    - [0.687, 0.187, 0.013]
    - [0.658, 0.164, 0.022]
    - [0.584, 0.138, 0.037]
    - [0.582, 0.221, 0.050]
    - [0.573, 0.147, 0.022]
    - [0.561, 0.147, 0.012]
    - [0.553, 0.170, 0.023]
    - [0.552, 0.157, 0.019]
    - [0.532, 0.116, 0.052]
    - [0.531, 0.141, 0.025]
    - [0.523, 0.135, 0.016]
    - [0.520, 0.089, 0.036]
    - [0.520, 0.139, 0.047]
    - [0.519, 0.176, 0.036]
    - [0.518, 0.155, 0.022]
    - [0.517, 0.153, 0.018]
    - [0.515, 0.136, 0.018]
    - [0.515, 0.114, 0.018]
    - [0.513, 0.143, 0.018]
    - [0.510, 0.103, 0.036]
    - [0.498, 0.146, 0.019]
    - [0.497, 0.260, 0.021]
    - [0.497, 0.140, 0.025]
    - [0.488, 0.099, 0.027]
    - [0.485, 0.149, 0.036]
    - [0.484, 0.095, 0.027]
    - [0.483, 0.137, 0.028]
    - [0.479, 0.142, 0.013]
    - [0.478, 0.165, 0.017]
    - [0.478, 0.175, 0.016]
    - [0.478, 0.203, 0.026]
    - [0.476, 0.185, 0.036]
    - [0.475, 0.217, 0.020]
    - [0.472, 0.136, 0.019]
    - [0.470, 0.164, 0.026]
    - [0.469, 0.170, 0.026]
    - [0.469, 0.153, 0.017]
    - [0.468, 0.203, 0.033]
    - [0.468, 0.148, 0.024]
    - [0.468, 0.113, 0.020]
    - [0.467, 0.113, 0.018]
    - [0.467, 0.164, 0.022]
    - [0.466, 0.186, 0.012]
    - [0.466, 0.106, 0.029]
    - [0.461, 0.150, 0.032]
    - [0.461, 0.087, 0.036]
    - [0.460, 0.130, 0.018]
    - [0.458, 0.130, 0.061]
    - [0.454, 0.137, 0.021]
    - [0.453, 0.193, 0.028]
    - [0.453, 0.156, 0.015]
    - [0.444, 0.100, 0.012]
    - [0.439, 0.129, 0.019]
    - [0.439, 0.102, 0.009]
    - [0.437, 0.160, 0.016]
    - [0.436, 0.184, 0.040]
    - [0.434, 0.113, 0.031]
    - [0.432, 0.143, 0.021]
    - [0.431, 0.217, 0.018]
    - [0.431, 0.093, 0.010]
    - [0.429, 0.110, 0.029]
    - [0.428, 0.087, 0.030]
    - [0.428, 0.083, 0.021]
    - [0.427, 0.154, 0.035]
    - [0.426, 0.136, 0.026]
    - [0.426, 0.210, 0.025]
    - [0.425, 0.111, 0.013]
    - [0.424, 0.107, 0.012]
    - [0.423, 0.136, 0.017]
    - [0.422, 0.127, 0.034]
    - [0.421, 0.142, 0.014]
    - [0.421, 0.129, 0.022]
    - [0.420, 0.171, 0.029]
    - [0.419, 0.128, 0.029]
    - [0.418, 0.110, 0.048]
    - [0.418, 0.111, 0.013]
    - [0.416, 0.097, 0.012]
    - [0.415, 0.169, 0.023]
    - [0.412, 0.108, 0.029]
    - [0.411, 0.162, 0.023]
    - [0.408, 0.105, 0.026]
    - [0.406, 0.143, 0.019]
    - [0.406, 0.128, 0.046]
    - [0.406, 0.120, 0.018]
    - [0.405, 0.138, 0.029]
    - [0.403, 0.173, 0.020]
    - [0.403, 0.092, 0.019]
    - [0.403, 0.100, 0.030]
  - label: J102209.95+192655.1
    style: points
    color: '#d1242f'
    points:
    - [0.937, -0.015, 0.017]
  - label: Quasar template at z = 8.45 (parent entry)
    style: points
    color: '#257de0'
    points:
    - [0.769, 0.0]
  - label: FeLoBAL J1503+1042 moved to z ≈ 3
    style: points
    color: '#f47230'
    points:
    - [0.648, 0.023]
evidence:
  - label: JWST spectra
    value: "18,814 public NIRSpec prism spectra moved to z = 1 to 6 with free dust: best χ² = 5.5 (a noisy spectrum), next 8.4. The Cliff gives 35. The z ≈ 8.3 models give about 1 (7 Roman bands, 10% error floor)."
  - label: Roman lookalikes
    value: "89 compact Program 1020 sources measured directly in F087: all detected above 2σ, F087/F129 = 0.083 to 0.30. This source: −0.015 ± 0.017."
  - label: Size
    value: "2 of 30 faint stars selected by seven-band color look at least as extended (p ≈ 0.10). Among all 132 point-like sources, 29 do."
  - label: FeLoBAL
    value: "SDSS J150348.11+104251.4 fits at z ≈ 2.9 to 3.2 with added dust and χ² = 8.1 (14.4 with a 5% floor)."
reproduce:
  command: "python3 findings/followups/roman-1020-j102209p192655-dropout/code/interloper-and-size-recheck/jwst_templates.py CACHE_DIR"
  data_inputs: "DAWN JWST Archive v4.5 NIRSpec prism table, MAST Roman Program 1020 L2, L3 and L4 products, SDSS DR16Q and DR17 spectra, UKIDSS and 2MASS photometry, CFHT MegaPipe stacks"
  files:
    - path: findings/followups/roman-1020-j102209p192655-dropout/code/interloper-and-size-recheck/jwst_templates.py
      label: "JWST spectra through the Roman filters"
    - path: findings/followups/roman-1020-j102209p192655-dropout/code/interloper-and-size-recheck/jwst_templates.csv
      label: "Best-fitting JWST spectra, including three with wrong catalog redshifts"
    - path: findings/followups/roman-1020-j102209p192655-dropout/code/interloper-and-size-recheck/roman_lookalikes.py
      label: "Program 1020 lookalike selection and F087 photometry"
    - path: findings/followups/roman-1020-j102209p192655-dropout/code/interloper-and-size-recheck/roman_lookalikes.csv
      label: "Lookalike colors and F087 fluxes"
    - path: findings/followups/roman-1020-j102209p192655-dropout/code/interloper-and-size-recheck/size_controls.py
      label: "F158 size fits for the source and faint control sources"
    - path: findings/followups/roman-1020-j102209p192655-dropout/code/interloper-and-size-recheck/size_controls.csv
      label: "Size-fit results for every control source"
    - path: findings/followups/roman-1020-j102209p192655-dropout/code/interloper-and-size-recheck/felobal_refit.py
      label: "FeLoBAL fits with free dust and measured near-infrared photometry"
    - path: findings/followups/roman-1020-j102209p192655-dropout/code/interloper-and-size-recheck/felobal_refit.csv
      label: "FeLoBAL fit results"
    - path: findings/followups/roman-1020-j102209p192655-dropout/code/interloper-and-size-recheck/archive_limits.csv
      label: "New CFHT, unWISE and UKIRT limits at the position"
---

## Summary
The photometry still favors a Lyα break at z ≈ 8.0 to 8.4. An extreme Balmer break at z ≈ 1.9 is now unlikely. This follow-up also corrects two earlier conclusions: the source has not been shown to be resolved, and a FeLoBAL quasar at z ≈ 3 is not excluded.

## Tests of the z ≈ 1.9 explanation
- **JWST spectra.** I moved 18,814 public NIRSpec prism spectra to z = 1 to 6, allowed SMC-like dust to vary, and passed them through the Roman filters. The best match has χ² = 5.5 and comes from a noisy spectrum. The next has χ² = 8.4. The Cliff, a Little Red Dot with a very strong Balmer break, gives χ² = 35 because its continuum is too red. As a check, 491 of 992 spectra already known to lie at z > 6.5 fit with χ² < 8.
- **Sources in the same Roman data.** I selected the compact Program 1020 sources with the closest colors that have no F087 catalog entry, then measured F087 on the images. All 89 with usable data are detected above 2σ, with F087/F129 of at least 0.083. This source has −0.015 ± 0.017 and a bluer continuum than any of them.

Three spectra that seemed to fit at low redshift were removed after inspection because their catalog redshifts are wrong. One is JADES-GS-z14-0 at z = 14.18.

## Corrections to the earlier follow-ups
- **Size.** Follow-up 2 compared the source with ten brighter stars. The new fits use both F158 exposures and faint sources. Two of 30 color-selected stars look at least as extended (p ≈ 0.10). Point sources, including a quasar without a visible host, are therefore still allowed, and r_e ≈ 0.05″ should not be quoted as a measured size.
- **FeLoBAL quasars.** Follow-up 1 fixed the dust at one value for each template. With dust free, SDSS J150348.11+104251.4 fits at z ≈ 2.9 to 3.2 with χ² = 8.1. The range reflects uncertainty in that quasar's own redshift (1.35 to 1.50). About half of its χ² excess over the z ≈ 8 model comes from the single F087 measurement. The next-best quasar without a blended star has χ² = 19.0.
- **Brightness.** The two public versions of the F158 image come from the same exposures and differ by about 0.3 mag because they were made with different pipeline versions (1.0.2 and 1.2.0). At z ≈ 8.3 the source has M_UV between about −23.7 and −24.1.

## What remains uncertain
My judgment is about 80% for z ≈ 8, 8% for a FeLoBAL, 5% for z ≈ 1.9 and 7% for something else. These are not calculated probabilities. The photometry does not show whether a z ≈ 8 source would be a galaxy or a quasar, or that it is more distant than the z = 8.13 quasar J1504+6252.

For z ≈ 8.2 to 8.4, Lyα falls at 1.12 to 1.14 µm, inside a strong atmospheric water band. A short ground-based spectrum may therefore be ambiguous. A JWST/NIRSpec prism spectrum would be the clearest test, and deeper F087 imaging would separate the FeLoBAL model from a true dropout.

The analysis was carried out with Claude, Codex and Gemini.
