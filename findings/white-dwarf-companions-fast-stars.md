---
id: white-dwarf-companions-fast-stars
name: "33 cool white dwarf companions of fast-moving stars"
batch_count: 33
short_description: "33 faint, billions-of-years-old dead stars found travelling with fast-moving partners"
claim: "Candidate list: 33 white dwarfs, most of them cooler than 5,200 K, that share the proper motion of Gaia stars at 116 to 243 pc, at projected separations of 493 to 8,207 au. Eight have their own Gaia DR4 motions, and all eight agree with the star to within 2 mas/yr. None is in the DR4 pair list. Three partners are white dwarfs themselves. The companions have no spectra; types and ages come from photometry at the distance of the partner."
claim_type: new discovery
status: candidate
kind: white-dwarf-companion-candidates
uat:
  - White dwarf stars
  - Wide binary stars
  - Proper motions
  - Stellar ages
moving: false
discoverer: "Wentao Li (@VictorLiwentao)"
discovered_date: "2026-12-24"

viewer: data-plot

# Lead object of the batch (first row of catalog.csv)
coords:
  ra_deg: 354.634306
  dec_deg: -45.257047
  epoch_mjd: 57520.64

identifiers:
  - "Gaia DR3 6531698238403738752"
  - "Gaia DR3 3612885326428702592"
  - "Gaia DR3 6472807051295061120"
  - "Gaia DR3 632800110362886528"
  - "Gaia DR3 4772321368711131392"
  - "Gaia DR3 4743740117999097856"
  - "Gaia DR3 3619723262256929024"
  - "Gaia DR3 2645141886545364608"
  - "Gaia DR3 5156143599314517120"
  - "Gaia DR3 4717061636581763584"
  - "Gaia DR3 6237114987152512640"
  - "Gaia DR3 6683201491781587200"
  - "Gaia DR3 1794232900121764352"
  - "Gaia DR3 3829420608077180416"
  - "Gaia DR3 6157063458242565376"
  - "Gaia DR3 4714061443013082112"
  - "Gaia DR3 2528764769793973120"
  - "Gaia DR3 6402300906819067520"
  - "Gaia DR3 6501652433907288960"
  - "Gaia DR3 3712989336083090432"
  - "Gaia DR3 2678572713681390208"
  - "Gaia DR3 5039260565479813504"
  - "Gaia DR3 4961611950518880896"
  - "Gaia DR3 1247317502724855808"
  - "Gaia DR3 643014573385153792"
  - "Gaia DR3 2686625773066326272"
  - "Gaia DR3 6014186049680579840"
  - "Gaia DR3 6516585554161997568"
  - "Gaia DR3 4674472672155310848"
  - "Gaia DR3 5485759730576310400"
  - "Gaia DR3 2343399341417062528"
  - "Gaia DR3 6122500726836010752"
  - "Gaia DR3 5038306945301084800"
  - "NSC DR2 168040_2229"
  - "NSC DR2 118314_4103"
  - "NSC DR2 179435_730"
  - "NSC DR2 68556_8114"
  - "NSC DR2 174863_4445"
  - "NSC DR2 178017_1662"
  - "NSC DR2 109609_4858"
  - "NSC DR2 98033_5440"
  - "NSC DR2 121667_1512"
  - "NSC DR2 183016_4644"
  - "NSC DR2 137301_3732"
  - "NSC DR2 157368_14808"
  - "NSC DR2 60112_6897"
  - "NSC DR2 102358_4322"
  - "NSC DR2 156685_12346"
  - "NSC DR2 183027_1783"
  - "NSC DR2 102668_338"
  - "NSC DR2 187197_4542"
  - "NSC DR2 175587_2353"
  - "NSC DR2 92191_2549"
  - "NSC DR2 99546_833"
  - "NSC DR2 137507_4902"
  - "NSC DR2 159529_1663"
  - "NSC DR2 63530_203"
  - "NSC DR2 57810_2422"
  - "NSC DR2 100556_14101"
  - "NSC DR2 153677_38825"
  - "NSC DR2 169441_2271"
  - "NSC DR2 185252_6748"
  - "NSC DR2 182428_3486"
  - "NSC DR2 142605_6213"
  - "NSC DR2 153131_2079"
  - "NSC DR2 138022_2695"

images:
  cutouts:
    - src: "findings/assets/white-dwarf-companions-fast-stars/wall_early.webp"
      label: "First date (orange), DECam"
    - src: "findings/assets/white-dwarf-companions-fast-stars/wall_late.webp"
      label: "2 to 5 years later (blue), DECam"
    - src: "findings/assets/white-dwarf-companions-fast-stars/wall_both.webp"
      label: "Both dates: orange and blue split where a star moved"
  crosshair: false
  fov_arcsec: 81
  survey: legacy
  blink_surveys: []
  scale_label: "each tile is 13 arcsec wide, candidate at its centre"
  figure: "findings/assets/white-dwarf-companions-fast-stars/figure.webp"
  figure_caption: "Left: candidates on white dwarf cooling models. Right: cooling time against speed across the sky"

summary_rows:
  - label: candidates
    value: "33, no spectra of the companions yet"
    dim: "partners at 116 to 243 pc; separations 3.4 to 50 arcsec"
  - label: own Gaia DR4 motion
    value: "8 companions, all 8 match their star"
    dim: "within 2 mas/yr, or about 1 km/s"
  - label: temperature
    value: "3,800 to 6,350 K, median 4,750 K"
    dim: "Montreal hydrogen models at the partner's distance; 3 of the 33 fit poorly"
  - label: cooling time
    value: "2.3 to 9.7 Gyr, median 7.4 Gyr"
    dim: "hydrogen atmospheres; helium gives shorter times for the coolest"
  - label: lead
    value: "J233832.23-451525.4, 2,763 au from the K dwarf Gaia DR3 6531698238403738752"
    dim: "170 pc; 5,550 K, 0.79 Msun; cooling for 6.1 Gyr, and helium models agree"
  - label: chance pairs
    value: "about 0.3 of the 22 closer than 3,000 au, a few of the 11 wider"
    dim: "control ring at 10,000 to 20,000 au; the 7 wider pairs without a Gaia motion are the weak ones"

viewer_data:
  export_pill: "Colour and absolute brightness of the 33 candidates against cooling models"
  plot:
    mode: scatter
    x_label: "g - r (magnitudes)"
    y_label: "Absolute r magnitude (fainter downward)"
    invert_y: true
    legend_pos: bottom-left
    series:
      - label: "Hydrogen cooling model, 0.6 Msun (line, not data)"
        style: line
        color: "#64748b"
        points:
          - [1.189, 15.929]
          - [1.090, 15.736]
          - [0.992, 15.534]
          - [0.885, 15.314]
          - [0.776, 15.075]
          - [0.667, 14.838]
          - [0.562, 14.613]
          - [0.467, 14.401]
          - [0.331, 14.043]
          - [0.235, 13.739]
          - [0.163, 13.472]
          - [0.106, 13.230]
          - [0.058, 13.007]
      - label: "Closer than 3,000 au to the star"
        style: points
        color: "#1d4ed8"
        points:
          - [1.060, 15.341, 0.055]
          - [1.044, 15.374, 0.059]
          - [0.858, 15.069, 0.095]
          - [0.782, 15.332, 0.101]
          - [1.195, 15.601, 0.040]
          - [0.697, 14.814, 0.039]
          - [1.054, 15.244, 0.071]
          - [0.972, 15.482, 0.049]
          - [0.652, 15.206, 0.034]
          - [0.625, 14.954, 0.045]
          - [0.878, 15.330, 0.101]
          - [0.748, 15.841, 0.037]
          - [0.783, 15.395, 0.184]
          - [0.860, 15.198, 0.135]
          - [0.303, 13.989, 0.065]
          - [0.913, 15.279, 0.054]
          - [0.293, 14.163, 0.049]
          - [0.954, 15.266, 0.036]
          - [0.708, 15.299, 0.133]
          - [1.080, 15.674, 0.066]
          - [0.909, 15.326, 0.046]
      - label: "3,000 to 10,000 au"
        style: points
        color: "#b45309"
        points:
          - [0.653, 15.481, 0.046]
          - [1.071, 15.513, 0.033]
          - [0.453, 14.781, 0.035]
          - [0.831, 15.462, 0.034]
          - [0.662, 15.305, 0.033]
          - [0.580, 14.635, 0.049]
          - [0.860, 15.135, 0.032]
          - [0.708, 15.015, 0.034]
          - [0.998, 15.557, 0.074]
          - [0.582, 14.805, 0.059]
          - [0.680, 14.951, 0.036]
      - label: "Lead {a.name.iloc[0]}"
        style: points
        color: "#dc2626"
        points:
          - [0.557, 14.733, 0.032]

reproduce:
  files:
    - path: findings/code/white-dwarf-companions-fast-stars/catalog.csv
      label: "The 33 candidates and their partners: positions, motions, magnitudes, model fits, tier"
    - path: findings/code/white-dwarf-companions-fast-stars/image_tests.csv
      label: "Shift of each candidate between two DECam images, against the shift of its star"
    - path: findings/code/white-dwarf-companions-fast-stars/fit_white_dwarf.py
      label: "Fit of the Montreal cooling models to the magnitudes"
  repo: null
  data_inputs: "Astro Data Lab: nsc_dr2.object around gaia_dr3.gaia_source stars; gaiadr4.gaia_source and gaiadr4.gbms_multiples at the ESA archive; DECam images from the NOIRLab Astro Data Archive; model tables from www.astro.umontreal.ca/~bergeron/CoolingModels"

credit:
  observed_by: "The teams that took the public Dark Energy Camera (DECam) images at the CTIO Blanco 4 m telescope, through the NOIRLab Source Catalog DR2 and the NOIRLab Astro Data Archive; ESA Gaia (DPAC)"
  measured_by: "NOIRLab Source Catalog DR2 (Nidever et al. 2021, AJ 161, 192); Gaia DR3 and DR4; cooling models of the Montreal group (Bédard et al. 2020, ApJ 901, 93, tables of May 2026); positions in the DECam images measured by Wentao Li, with Claude Opus 5.6 (Anthropic)"
  found_by: "Wentao Li (@VictorLiwentao), with Claude Opus 5.6 (Anthropic) running the search"

data:
  survey: "NOIRLab Source Catalog (DECam), Gaia"
  release: "NSC DR2; Gaia DR3 and DR4"
  usage_rules: "All public data. This research uses services or data provided by the Astro Data Lab, part of the Community Science and Data Center (CSDC) Program of NSF NOIRLab, operated by AURA under a cooperative agreement with the National Science Foundation. This project used data obtained with the Dark Energy Camera (DECam), constructed by the Dark Energy Survey (DES) collaboration. This work has made use of data from the European Space Agency (ESA) mission Gaia (https://www.cosmos.esa.int/gaia), processed by the Gaia Data Processing and Analysis Consortium (DPAC, https://www.cosmos.esa.int/web/gaia/dpac/consortium)."

known_check:
  date: "2026-12-24"
  sources:
    - "Gaia DR4 list of multiple stars: none of the 33 pairs; seven of the other matches were in it and were left out"
    - "VizieR (Harvard mirror), all tables at each position: no table of pairs, multiple stars or white dwarf companions lists any of them; the three white dwarf partners are in Gentile Fusillo et al. 2021. The position of the star G 135-4 got no answer"
    - "SIMBAD by Gaia DR3 number (South African mirror): 11 of the 33 partners are there, none with a linked companion"
    - "Skydex: no entry for any of the partners"
    - "Not checked: SIMBAD by position, which did not answer, and the ADS full-text search"
  result: "None of the 33 is listed as a companion of its star in these sources. Not found means not found in these sources on this date."

reported_to: "not yet"
---

## Plain-language summary
We found 33 faint dead stars, called white dwarfs, that travel through space with a partner. White dwarfs only cool with time, so each one works as a clock for its partner, and many of these clocks read seven billion years or more.

## Introduction
The age of an ordinary small star is hard to measure, because it hardly changes for billions of years. A white dwarf companion gives a lower limit through its cooling time. The coolest ones are the most useful for old stars, but they are too faint for most Gaia-based pair lists.

## Methods
We compared motions in the NOIRLab Source Catalog DR2 with 83,745 Gaia stars that move 120 to 196 mas/yr, most of them beyond 100 pc, using rules fixed before the search. We kept point sources within a projected 10,000 au that match the star's motion and have the colour and brightness of a white dwarf at its distance. That gave 37 matches, against 11 in a control ring with three times the area. Seven were already in Gaia's list, and two have their own Skydex entries: an infrared-faint white dwarf (ultracool-white-dwarf-pair-j0538-2152) and a possible triple (triple-white-dwarf-candidate-j0247-2218). Five more come from our earlier search of faster and nearer stars, some with looser cuts and no control count of their own. Then we measured 32 of the 33 again in two DECam images taken 2.0 to 5.0 years apart: all moved with their star, and none stood still (chi-square at least 60 for two axes). The archive did not deliver images of the last one, whose Gaia DR4 motion agrees.

## Results
Eight companions have their own Gaia DR4 motions, which we did not use to find them, and all eight match. Hydrogen models give 3,800 to 6,350 K and cooling times of 2.3 to 9.7 Gyr. Three partners are white dwarfs. The lead sits beside a K dwarf of magnitude 12.4: hydrogen and helium models both give it about 6 Gyr of cooling, so the star is older than that. Twelve pairs move faster than 140 km/s across the sky, up to 213 km/s, which points to the thick disc or halo, although we chose fast stars to begin with.

## Discussion
The 22 pairs closer than 3,000 au are the safest, with about 0.3 chance matches expected among those from this search. We set that split after seeing the results. Of the 11 wider pairs, four have Gaia motions that agree; the other seven are the weak part of the list, and a few of them may be unrelated. Cooling times depend on the atmosphere: for the coolest ones, helium takes 2 to 3 Gyr off. Three candidates fit no model well and may have a neighbour in their light. Spectra would settle the types, and later Gaia data the motions.
