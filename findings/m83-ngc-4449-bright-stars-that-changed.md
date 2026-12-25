---
id: m83-ngc-4449-bright-stars-that-changed
name: "Four luminous stars in the galaxies M83 and NGC 4449 that changed strongly (J133709.03-295127.2 and three more)"
batch_count: 4
short_description: "Hubble and JWST saw four luminous stars change strongly. One lost most of its infrared light; no warm dust shows why."
claim: "Hubble and JWST images show strong changes in four luminous stars, three in M83 and one in NGC 4449. J133709.03-295127.2 lost almost three quarters of its near-infrared light between 2009 and 2023, with no warm dust seen out to 7.7 µm; J133701.88-295129.5 faded while warm dust glows at its place; J122816.53+440554.6 rises and falls, by a factor of about ten or more at 0.8 µm; J133700.55-295229.5 brightened almost fivefold by 2016 and had faded again by 2023, as Gaia also suggests: perhaps an outburst. A star still shines at each place, there are no spectra, and the causes are open."
claim_type: measurement
kind: strongly variable luminous stars in nearby galaxies
uat:
  - Massive stars
  - Red supergiant stars
  - Luminous blue variable stars
  - Asymptotic giant branch stars
  - Circumstellar dust
moving: false
hunt: episodic-mass-ejections-massive-stars
discoverer: "Josh Ludan (@JMRLudan), with AI agents (Claude)"
discovered_date: "2026-12-24"
viewer: figure
images:
  cutout: null
  fov_arcsec: 30
  survey: auto
  figure: "findings/assets/m83-ngc-4449-bright-stars-that-changed/figure.webp"
  figure_caption: "The four stars (circled), north up, east left. In each row the first two pictures share one brightness scale, set by neighbouring stars, and one sharpness; the third is scaled by itself. Star 1: Hubble's 1.6 µm filter is compared with JWST's 1.5 µm filter. The dark blot at the top of the 1998 picture is most likely a cosmic ray hit. Images: NASA/ESA Hubble and NASA/ESA/CSA JWST, through MAST."
coords:
  ra_deg: 204.287645
  dec_deg: -29.857565
  epoch_mjd: null
identifiers:
  - "J133709.03-295127.2"
  - "J133701.88-295129.5"
  - "J122816.53+440554.6"
  - "J133700.55-295229.5"
  - "Gaia DR4 6175800446347157248"
summary_rows:
  - label: Star 1, M83
    value: "1.5 mag fainter at 1.15 and 1.5 µm, 2009 to 2023"
    dim: "Hubble against JWST. No warm dust seen out to 7.7 µm"
  - label: Star 2, M83
    value: "1.3 mag fainter at 0.8 µm, 2004 to 2016"
    dim: "Hubble alone. Warm dust in JWST's images of 2023"
  - label: Star 3, NGC 4449
    value: "brighter by a factor of about ten or more in 2005 than in 1998"
    dim: "Fell by 1.1 mag from 2019 to 2023, up again by about 1 mag in 2024 (1.5 µm)"
  - label: Star 4, M83
    value: "1.7 mag brighter at 0.8 µm, 2000 to 2016"
    dim: "Hubble alone. Faded again by 2023 (JWST); Gaia: 0.3 ± 0.1 mag fainter from 2016 to 2019"
  - label: Power output
    value: "roughly 30,000 to 40,000 Suns (stars 1 to 3), at least 200,000 (star 4, 2016)"
    dim: "Corrected only for dust in the Milky Way"
viewer_data:
  export_pill: "Four luminous stars in M83 and NGC 4449 that faded, brightened or did both between Hubble's and JWST's images"
reproduce:
  command: "python3 findings/code/m83-ngc-4449-bright-stars-that-changed/verify.py"
  files:
    - path: findings/code/m83-ngc-4449-bright-stars-that-changed/verify.py
      label: "Recomputes changes, scatter, places, power and the dust limit (standard library, a second)"
    - path: findings/code/m83-ngc-4449-bright-stars-that-changed/stars.csv
      label: "The four stars: positions, catalogue numbers, distances"
    - path: findings/code/m83-ngc-4449-bright-stars-that-changed/brightness.csv
      label: "Brightness in every image used, 1998 to 2026"
    - path: findings/code/m83-ngc-4449-bright-stars-that-changed/changes.csv
      label: "Changes between pairs of images, relative to neighbours of similar colour"
    - path: findings/code/m83-ngc-4449-bright-stars-that-changed/neighbours.csv
      label: "The neighbours used for each pair"
    - path: findings/code/m83-ngc-4449-bright-stars-that-changed/star3_1p5um_2023_2024.csv
      label: "Star 3 and 30 neighbours at 1.5 µm, JWST 2024 against 2023"
    - path: findings/code/m83-ngc-4449-bright-stars-that-changed/star4_gaia.csv
      label: "Gaia DR4 light curve of star 4"
    - path: findings/code/m83-ngc-4449-bright-stars-that-changed/colour_indices.csv
      label: "Water bands of star 3 and hydrogen light of star 4, with neighbours"
    - path: findings/code/m83-ngc-4449-bright-stars-that-changed/positions.csv
      label: "Place and width of each star in the sharpest images"
    - path: findings/code/m83-ngc-4449-bright-stars-that-changed/search_counts.json
      label: "Stars compared in each galaxy and the test with stars erased on purpose"
    - path: findings/code/m83-ngc-4449-bright-stars-that-changed/searches.json
      label: "Log of the catalogue and literature searches"
    - path: findings/code/m83-ngc-4449-bright-stars-that-changed/README.md
      label: "Data, method, limits and acknowledgements in more detail"
  data_inputs: "Hubble programmes 6716, 8234, 9299, 9774, 10522, 10579, 10585, 11360, 13364, 14059, 15330, 16316, 17225, 17747; JWST programmes 1783 (FEAST) and 3589; Hubble Source Catalog v3; Gaia DR4 epoch photometry; for comparison doi:10.5281/zenodo.25109287 (CC BY 4.0)"
credit:
  observed_by: "NASA/ESA Hubble; NASA/ESA/CSA JWST (programmes 1783, FEAST, and 3589); ESA Gaia"
  measured_by: "Josh Ludan, with AI agents (Claude), from public data"
  found_by: "Stars: Hubble Source Catalog; star 4 is flagged as variable in Gaia DR4. Changes: Josh Ludan, with AI agents (Claude)"
data:
  survey: "Hubble; JWST; Gaia"
  release: "Public images in MAST, December 2026; Hubble Source Catalog v3; Gaia DR4"
  usage_rules: "Public data. Credit NASA/ESA Hubble, NASA/ESA/CSA JWST, MAST and ESA/Gaia/DPAC; full wording in the README"
known_check:
  date: "2026-12-23"
  sources: ["SIMBAD", "VizieR", "Gaia DR4", "Hubble Source Catalog", "NASA ADS", "arXiv", "Zenodo", "The Astronomer's Telegram", "MAST", "Skydex"]
  result: "We found no earlier report of these changes. Gaia DR4 already flags star 4 as variable and its automatic classifier calls it a probable Cepheid, which fits neither its colours nor its light curve (no period found). SIMBAD has nothing within 2 arcsec of any of the four. They are not in the M83 lists of infrared-bright massive stars (J/A+A/578/A100), dusty massive stars (J/A+A/686/A77), novae (J/ApJ/923/239) or Spitzer variables (J/ApJ/877/110), and star 3 is none of the four stars in NGC 4449 studied by Solovyeva et al. (arXiv:2208.05892; nearest 39 arcsec). The disappearing star in M83 of doi:10.5281/zenodo.25109287 (first noted in ATel 4723) is a different star, 83 arcsec from star 4; exact phrases with both galaxies and our positions gave nothing else in Zenodo. No position in Skydex lies within 4 arcsec of the four. The Hubble Catalog of Variables does not cover either galaxy, and the two published Cepheid searches in M83 (astro-ph/0303101, astro-ph/0304440) end north of our stars. A study of the stars of NGC 4449 in the same JWST images (arXiv:2507.03420) names no single stars and no changes. NASA ADS full text (23 December 2026): no earlier report of this result under any of their names. Not reached: several star lists that are not in VizieR, and the Transient Name Server (not asked). Full log: findings/code/m83-ngc-4449-bright-stars-that-changed/searches.json."
reported_to: "not yet"
---

## Plain-language summary

Hubble and JWST images show four brilliant stars in two other galaxies that changed strongly within years. None has provably vanished: a star still shines at each place. One seems to hide behind its own dust, one rises and falls, one flared up and faded again, one is a puzzle.

## Introduction

All four stars are in the Hubble Source Catalog, and Gaia DR4 lists star 4 as variable; we found no earlier report of these changes. M83 holds a remarkable relative: Coll Rovira (2026, doi:10.5281/zenodo.25109287) traced EQ J133654.7-295302.5, a luminous red star that flared in 2012 and 2013, disappeared and left warm dust: perhaps a collapse without a supernova, perhaps a merger.

## Methods

We compared 4,683 of Hubble's stars in M83 and 3,733 in NGC 4449 with JWST's images at 1.5 µm. Our four stood out as at least 1 mag fainter there than stars of like colour. Blue stars, and those without a usable colour, had to be fainter than even a very hot star could be. Of stars erased on purpose, the first test flagged 97%, the second 69% (M83) and 93% (NGC 4449), so the search is not complete. We then measured each of the four against 10 to 43 neighbours of similar colour, which also bridges slightly different filters.

## Results

**All four** are as narrow as single stars and stay in place within 0.01 arcsec. At 4.8 million parsecs (M83) and 4.0 million (NGC 4449), stars 1 to 3 shone with roughly 30,000 to 40,000 Suns and star 4 in 2016 with at least 200,000. Star 4 must be a supergiant; 1 to 3 could also be very bright giants of lower mass, common in NGC 4449 (arXiv:2507.03420).

| Star | RA, Dec (°) | 0.8 µm (AB mag, ± 0.15) | Change at 1.5 µm (± 0.1 to 0.2 mag) | May be |
|---|---|---|---|---|
| 1, M83 | 204.287645, −29.857565 | 21.4 (2009), 21.6 (2016) | 1.5 mag fainter, 2009 to 2023 | open |
| 2, M83 | 204.257850, −29.858184 | 21.5 (2004), 21.7 (2009), 22.8 (2016) | 1.1 mag fainter, 2009 to 2023 | hidden by dust |
| 3, NGC 4449 | 187.068886, +44.098495 | 23.6 or fainter (1998), 20.9 (2005) | 1.1 mag fainter, 2019 to 2023; 1.0 brighter by 2024 | slow pulsation |
| 4, M83 | 204.252296, −29.874865 | 21.2 (2000), 20.7 (2009), 19.5 (2016) | none, 2009 to 2023 | outburst |

**Star 1** needs both telescopes: by 2016 Hubble saw it only 0.2 mag fainter. JWST sees no warm dust to 7.7 µm.

**Star 2** faded in Hubble's images alone. In 2023 a point of light at its place brightens from 2 to 7.7 µm: warm dust.

**Star 3** varies in each telescope's own images. Deep dips at 1.9 and 3 µm, where water vapour absorbs, mark a very cool star.

**Star 4** brightened in visible light but not at 0.34 µm, so it looked cooler. By 2023, JWST shows, it had faded again by at least 0.6 mag. Gaia independently shows a decline of 0.3 ± 0.1 mag from 2016 to 2019. In the ultraviolet it lost 1.3 mag from 2023 to 2026.

## Discussion

**Causes.** Star 1: dust hotter than about 350 K carrying the lost light should have shown at 5.6 µm; fine dust would dim 1.15 µm more than 1.5 µm; both faded alike. Cold or coarse dust, or slow pulsation, remain possible. EQ J133654.7-295302.5 left glowing dust, like the debated collapse candidate M31-2014-DS1 (arXiv:2601.05317). Star 1 shows no such glow. Star 2 may have shed dust, as Betelgeuse did (arXiv:2201.10551). Star 4 resembles a luminous blue variable: cooler when bright, the opposite of a Cepheid.

**Limits.** Dates are few and spectra are missing. What still shines at star 1's place may be an unseen neighbour or companion. No sharp image before 2023 shows it beyond 1.64 µm.

JWST images from 1 to 20 µm would show whether star 1 keeps fading and hides cold dust.
