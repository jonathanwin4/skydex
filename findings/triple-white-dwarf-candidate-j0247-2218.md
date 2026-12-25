---
id: triple-white-dwarf-candidate-j0247-2218
name: "WDJ024706.38-221803.11"
short_description: "Two white dwarfs side by side, and the brighter one probably hides a third dead star"
claim: "Candidate hierarchical triple with at least two white dwarfs, 116 pc away. The known white dwarf WDJ024706.38-221803.11 fits a mass of only 0.2 Msun, which single stars do not leave behind, so it should have an unseen close partner. We find that a cold white dwarf candidate (about 4,000 to 4,450 K, r = 20.9) travels with it, 3.74 arcsec or 435 au away. If the unseen partner is also a white dwarf, this is a triple white dwarf; three were known in 2025. The inner partner is inferred, not detected."
claim_type: new discovery
status: candidate
kind: triple-white-dwarf-candidate
uat:
  - White dwarf stars
  - Trinary stars
  - Wide binary stars
  - Proper motions
moving: false
discoverer: "Wentao Li (@VictorLiwentao)"
discovered_date: "2026-12-24"

viewer: data-plot

coords:
  ra_deg: 41.776158
  dec_deg: -22.302209
  epoch_mjd: 57429.31

identifiers:
  - "WDJ024706.38-221803.11"
  - "Gaia DR3 5125812879572496896"
  - "Gaia DR4 5125812883867378688"
  - "NSC DR2 135483_1970"

images:
  cutouts:
    - src: "findings/assets/triple-white-dwarf-candidate-j0247-2218/colour.webp"
      label: "Legacy Surveys DR10, g, r, i"
    - src: "findings/assets/triple-white-dwarf-candidate-j0247-2218/early.webp"
      label: "2014-12-24, DECam r"
    - src: "findings/assets/triple-white-dwarf-candidate-j0247-2218/late.webp"
      label: "2017-11-24, DECam r"
  fov_arcsec: 20
  survey: legacy
  blink_surveys: []
  scale_label: '3.74" to the brighter star (435 au)'
  figure: "findings/assets/triple-white-dwarf-candidate-j0247-2218/figure.webp"
  figure_caption: "Left: both stars against white dwarfs within 90 pc. Right: light of the bright star against two models"

summary_rows:
  - label: separation
    value: "3.74 arcsec, 435 au projected"
    dim: "at 116.2 ± 0.8 pc (Gaia DR4 parallax 8.60 ± 0.06 mas)"
  - label: bright star
    value: "0.20 Msun, 7,000 K (hydrogen model)"
    dim: "chi-square 1.0 for 7 bands from 0.48 to 2.1 microns; 0.6 Msun would be 3.2 times fainter"
  - label: published values
    value: "type DA, 7,066 K, log g 7.07, 0.213 Msun"
    dim: "from Gaia low-resolution spectra, Vincent et al. 2024"
  - label: faint companion
    value: "4,425 K, 0.66 Msun (hydrogen) or 3,975 K, 0.39 Msun (helium)"
    dim: "g, r, i, z from DECam and J from VHS; helium fits a little better"
  - label: companion motion
    value: "+63.4 ± 1.2, -121.9 ± 0.9 mas/yr, parallax 11.3 ± 3.0 mas"
    dim: "Gaia DR4; bright star +62.1, -122.1"
  - label: hidden partner
    value: "not detected; no infrared excess"
    dim: "Ks light within 5 per cent of one white dwarf, so not an ordinary star"

viewer_data:
  export_pill: "Light of the bright star against white dwarf models at its measured distance"
  plot:
    mode: scatter
    x_label: "Wavelength (micrometres)"
    y_label: "Brightness (millijansky)"
    legend_pos: top-right
    series:
      - label: "Model, 0.2 Msun at 7,000 K (line, not data)"
        style: line
        color: "#dc2626"
        points:
          - [0.4810, 0.3115]
          - [0.6170, 0.3609]
          - [0.7520, 0.3690]
          - [0.8660, 0.3580]
          - [0.9620, 0.3434]
          - [1.2540, 0.2929]
          - [2.1490, 0.1503]
      - label: "Model, ordinary 0.6 Msun at 7,000 K (line, not data)"
        style: line
        color: "#64748b"
        points:
          - [0.4810, 0.0945]
          - [0.6170, 0.1098]
          - [0.7520, 0.1127]
          - [0.8660, 0.1092]
          - [0.9620, 0.1047]
          - [1.2540, 0.0888]
          - [2.1490, 0.0453]
      - label: "WDJ024706.38-221803.11 (Pan-STARRS, VHS)"
        style: points
        color: "#1d4ed8"
        points:
          - [0.4810, 0.2971, 0.0030]
          - [0.6170, 0.3514, 0.0035]
          - [0.7520, 0.3641, 0.0036]
          - [0.8660, 0.3537, 0.0035]
          - [0.9620, 0.3423, 0.0041]
          - [1.2540, 0.2946, 0.0029]
          - [2.1490, 0.1488, 0.0063]

reproduce:
  files:
    - path: findings/code/triple-white-dwarf-candidate-j0247-2218/photometry.csv
      label: "Magnitudes of both stars with their sources"
    - path: findings/code/triple-white-dwarf-candidate-j0247-2218/fit_low_mass.py
      label: "Single and double white dwarf fits to those magnitudes"
  repo: null
  data_inputs: "Astro Data Lab nsc_dr2.object; gaiadr4.gaia_source; VizieR II/349 (Pan-STARRS), II/367 (VHS), J/A+A/682/A5, J/MNRAS/508/3877; model tables from www.astro.umontreal.ca/~bergeron/CoolingModels"

credit:
  observed_by: "The teams that took the public Dark Energy Camera (DECam) images at the CTIO Blanco 4 m telescope, through the NOIRLab Source Catalog DR2, the DESI Legacy Imaging Surveys DR10 and the NOIRLab Astro Data Archive; ESA Gaia (DPAC); Pan-STARRS1; the VISTA Hemisphere Survey"
  measured_by: "NOIRLab Source Catalog DR2 (Nidever et al. 2021); Gaia DR4; Pan-STARRS1; VHS DR5 (McMahon et al.); white dwarf type and mass from Vincent et al. 2024 (A&A 682, A5) and Gentile Fusillo et al. 2021 (MNRAS 508, 3877); Montreal cooling models; image positions and model fits by Wentao Li, with Claude Opus 5.6 (Anthropic)"
  found_by: "Wentao Li (@VictorLiwentao), with Claude Opus 5.6 (Anthropic) running the search"

data:
  survey: "NOIRLab Source Catalog (DECam), Legacy Surveys, Gaia, Pan-STARRS1, VHS"
  release: "NSC DR2; Legacy Surveys DR10; Gaia DR4; PS1 DR1; VHS DR5"
  usage_rules: "All public data. This research uses services or data provided by the Astro Data Lab, part of the Community Science and Data Center (CSDC) Program of NSF NOIRLab, operated by AURA under a cooperative agreement with the National Science Foundation. This project used data obtained with the Dark Energy Camera (DECam), constructed by the Dark Energy Survey (DES) collaboration. This work has made use of data from the European Space Agency (ESA) mission Gaia (https://www.cosmos.esa.int/gaia), processed by the Gaia Data Processing and Analysis Consortium (DPAC, https://www.cosmos.esa.int/web/gaia/dpac/consortium)."

known_check:
  date: "2026-12-24"
  sources:
    - "Gaia DR4 list of multiple stars: the pair is not in it"
    - "VizieR (Harvard mirror), all tables at both positions: no pair or multiple star list has either star. The bright star is in two white dwarf lists, as a single star"
    - "Lists of extremely low-mass white dwarfs: Pelisoli and Vos 2019, Kosakowski et al. 2023: not in them"
    - "SIMBAD by Gaia DR3 number (South African mirror): a white dwarf with 3 references and no linked companion"
    - "OpenAlex full-text search for four forms of its name: no match"
    - "Skydex: no entry for either star"
    - "Not checked: SIMBAD by position, which did not answer, the ADS full-text search, and the 87 photometric triple white dwarf candidates of Shariat et al. 2023, whose names we did not find in the paper"
  result: "Neither the companion nor the triple is listed in these sources. Not found means not found in these sources on this date."

reported_to: "not yet"
---

## Plain-language summary
Two burnt-out stars, called white dwarfs, travel together 380 light years away. The brighter one weighs so little that something must have stripped it, so a third dead star probably circles it out of sight.

## Introduction
The Universe is too young for a single star to have left a white dwarf of 0.2 solar masses. Such light ones form when a close partner removes the outer layers. Only three triple white dwarfs were known in 2025 (WD 1704+481, J1953-1019 and J1257+5428; A&A, doi 10.1051/0004-6361/202453100), and they show how triples can bring white dwarfs to merge.

## Methods
We found the faint companion in a search of the NOIRLab Source Catalog DR2 for faint stars that share the motion of 83,745 fast-moving Gaia stars. We measured it again in two DECam images taken 2.9 years apart. We then fitted Montreal cooling models to the light of both stars at the Gaia DR4 distance, with one white dwarf and with two.

## Results
Gaia DR4 lists a motion for the companion that we did not use to find it, and it agrees with the bright star within 1.3 mas/yr. In the images the companion moved 0.39 arcsec, as predicted (chi-square 0.2, against 488 for standing still). The bright star fits a single hydrogen white dwarf of 0.20 Msun at 7,000 K. That is the lightest model in the grid, and it agrees with the published 0.213 Msun. Fits with two white dwarfs work as well, but only if one of them is 0.4 Msun or lighter; a pair of ordinary ones fails (chi-square 27 or more).

## Discussion
The hidden partner is an inference from the low mass. The light at 2.1 microns leaves no room for a hydrogen-burning star, so it would be a faint white dwarf, a neutron star or a brown dwarf. Gaia sees no wobble (RUWE 0.99), and 101 ZTF measurements show no clear period, so nothing yet fixes the orbit. The companion has no spectrum. The deciding test is easy for a 17.5 magnitude star: a few spectra in one night should show its velocity change.
