---
id: multi-mission-uv-optical-stellar-flare-census
name: "High-Cadence Multi-Mission UV and Optical Stellar Flare Census"
batch_count: 357
short_description: "357 flares on 249 stars, caught second by second in ultraviolet and visible light"
subtitle: "37 GALEX UV flares · 266 TESS 20 s flares · 54 DESI spectral candidates · Swift and Kepler comparison samples"
claim: "A batch of 357 flare events on 249 stars: 37 new GALEX near-ultraviolet flares of at least 10 sigma (10 also seen in the far ultraviolet), 266 TESS 20-second flares on 158 stars, including 29 provisional new flare stars, and 54 DESI DR1 M-dwarf flare candidates. No host is shared between the three samples."
claim_type: archival survey
status: candidate
kind: stellar-flares
uat:
  - Stellar flares
  - Optical flares
  - M dwarf stars
  - Ultraviolet astronomy
moving: false
discoverer: "Brian Jordan (@bcjordan)"
discovered_date: "2026-12-24"
viewer: figure
images:
  figure: findings/assets/multi-mission-uv-optical-stellar-flare-census/hero_stellar_flare_anatomy.webp
  figure_caption: "Left: computed 3D schematic of a reconnection flare, not data. Right: real GALEX and TESS flares from this batch."
  crosshair: false
  cutout_label: "Flare schematic with real GALEX and TESS light curves"
  scale_label: "GALEX NUV 1 s, FUV 5 s · TESS 20 s"
  cutouts:
    - src: findings/assets/multi-mission-uv-optical-stellar-flare-census/hero_stellar_flare_anatomy.webp
      label: "Schematic of a reconnection flare (illustration) beside real GALEX and TESS light curves"
    - src: findings/assets/multi-mission-uv-optical-stellar-flare-census/galex_1s_uv_flares_showcase.webp
      label: "Six GALEX flares seen in both NUV (1 s) and FUV (5 s), with quiet and flare photon maps"
    - src: findings/assets/multi-mission-uv-optical-stellar-flare-census/tess_20s_superflares_showcase.webp
      label: "Six TESS 20 s flares from Sectors 91-109, with pixel maps locating each flare on its star"
    - src: findings/assets/multi-mission-uv-optical-stellar-flare-census/five_mission_flare_atlas.webp
      label: "Energies, rise times, DESI line emission, Swift X-ray response and Kepler peak clipping"
coords: null
summary_rows:
  - label: GALEX
    value: "37 new UV flares on 37 stars"
    dim: "10 also detected in FUV · 29 M dwarfs, 2 K dwarfs, 6 late-M/ultracool-locus candidates"
  - label: TESS
    value: "266 flares on 158 stars at 20 s"
    dim: "263 events in Sectors 73-109 on 155 stars; 51 flares on 29 provisional new flare stars; the two sets overlap"
  - label: DESI DR1
    value: "54 M-dwarf flare candidates"
    dim: "43 Gold with simultaneous H-alpha and H-beta support, 11 Silver"
  - label: Swift UVOT (comparison)
    value: "80 flares on 23 stars, not in the batch count"
    dim: "X-ray counts 1.40 times expectation in the 150 s after the UV or optical peak (47 flares)"
  - label: Kepler (comparison)
    value: "85 of 170 bright peaks clipped, not in the batch count"
    dim: "51/109 on GJ 1243 and 34/61 on GJ 1245AB, removed as cosmic rays"
credit:
  observed_by: "GALEX; TESS; DESI; Neil Gehrels Swift Observatory; Kepler; ESA Gaia"
  catalogs: "Gaia DR4; TESS Input Catalog; AAVSO VSX; published flare catalogues listed under known_check"
  analyzed_by: "Brian Jordan (@bcjordan)"
data:
  survey: "GALEX photon lists, TESS 20 s light and pixel files, DESI single-exposure spectra, Swift UVOT event files, Kepler short cadence"
  release: "gPhoton2 GALEX archive; TESS Sectors 27-109; DESI DR1; Swift archive 2004-2026; Kepler DR25 (Q0-Q17)"
  usage_rules: "Public archive products. Four Swift flares on three stars are given only as totals."
known_check:
  date: "2026-12-24"
  sources:
    - "GALEX: GFCAT, Berger et al. (2024), Brasseur et al. (2019), Rekhi et al. (2023), Welsh et al. (2007), GUVV, GALEX Time Domain Survey, HAZMAT II"
    - "TESS: Zhang et al. (2024) and Lin et al. (2024) through Sector 72, Xing et al. (2024), Howard & MacGregor (2022), Guenther et al. (2020), AAVSO VSX, GCVS"
    - "DESI: AAVSO VSX and the flaring ultracool dwarfs of Tata et al. (2026)"
  result: "No GALEX event matches the listed catalogues within 30 arcsec; two Berger et al. (2024) flares were removed. TESS novelty is provisional: SIMBAD could not be reached and Pietras et al. (2022) was not available as a table. No per-star list was available for Jackman et al. (2023). DESI novelty is not established for individual stars."
reported_to: "not yet"
reproduce:
  command: "python3 findings/code/multi-mission-uv-optical-stellar-flare-census/verify.py"
  files:
    - path: findings/code/multi-mission-uv-optical-stellar-flare-census/verify.py
      label: Recomputes every headline count, the cross-survey overlap test and the white-dwarf limit
    - path: findings/code/multi-mission-uv-optical-stellar-flare-census/catalog.csv
      label: All 357 events with position, time, energy, novelty status and notes
    - path: findings/code/multi-mission-uv-optical-stellar-flare-census/swift_uvot_stellar_flares.csv
      label: The 76 Swift UVOT flares that can be listed individually
    - path: findings/code/multi-mission-uv-optical-stellar-flare-census/kepler_bright_flares.csv
      label: Raw-count test of 170 bright Kepler flares
    - path: findings/code/multi-mission-uv-optical-stellar-flare-census/supporting_results.json
      label: Controls, injections, search sizes and open checks
    - path: findings/code/multi-mission-uv-optical-stellar-flare-census/plate_light_curves.json
      label: Light curves drawn in the GALEX and TESS plates
  repo: null
  data_inputs: "Public GALEX, TESS and Kepler files at MAST, DESI DR1, the Swift archive at HEASARC, and Gaia DR4."
---

## Plain-language summary

Small red stars can brighten sharply within seconds when their magnetic fields snap and reconnect. We searched archives from three observatories for these flares, found 357 events on 249 stars, and used Swift and Kepler data to see what such flares do in X-rays and how instruments can hide them.

## Introduction

Flares shape the ultraviolet light reaching planets around red dwarfs, but slow sampling blurs their fastest phase. Combining 1 s ultraviolet photon data, 20 s optical photometry and single-exposure spectra samples that phase in several bands.

## Methods

GALEX events needed at least 10 sigma, a flare-like shape and a position on the Gaia star. The search recovered 47 of 50 published flares and had no detections in 3,123 null tests, although it was tuned on that same null sample. TESS events needed at least five consecutive 20 s points above 5 sigma, a fast rise with slower decay, and a pixel centroid on the star; 46 of 47 published flares were recovered. DESI candidates show Balmer-line brightening between exposures. Final cuts were tightened after seeing the data, so they are not blind.

## Results

| Sample | Events | Stars | Status |
|---|---:|---:|---|
| GALEX NUV (1 s) | 37 | 37 | New events; 10 also in FUV |
| TESS (20 s) | 266 | 158 | 263 after published coverage; 29 stars provisionally new |
| DESI DR1 | 54 | 54 | Candidates: 43 Gold, 11 Silver |

GALEX flares have a median near-ultraviolet energy of 10^31.7 erg, and none reaches 10^33 erg in that band. In TESS, 112 flares reach 10^34 erg for an assumed 9,000 K blackbody. No certified GALEX flare came from a white dwarf, which limits comparable flares to about 0.55 per star per year (95% confidence). Around 47 Swift flares, X-ray counts reached 1.40 times expectation in the 150 s after the peak. Kepler's cosmic-ray correction clipped 85 of 170 bright peaks on GJ 1243 and GJ 1245AB.

## Discussion

Novelty differs by sample. TESS post-catalogue events start at Sector 73 because Zhang et al. (2024) and Lin et al. (2024) cover data through Sector 72; many occur on known flare stars. The 29 new TESS flare stars still need SIMBAD and Pietras et al. (2022) checks, and only 30 of the 266 TESS flares were inspected individually. The six reddest GALEX hosts are late-M/ultracool-locus candidates without spectral types. We left out two published GALEX flares, eight with incomplete shapes, and TESS events with uncertain hosts. Swift's background test failed its limit (0.190% against 0.10%), so its flares give no rate. Spectra of the reddest hosts and simultaneous ultraviolet and optical monitoring are the decisive next tests.
