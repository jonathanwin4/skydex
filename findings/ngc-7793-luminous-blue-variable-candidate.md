---
id: ngc-7793-luminous-blue-variable-candidate
name: "J235748.28-323538.6, a luminous blue variable candidate in the galaxy NGC 7793 that faded twice by about a magnitude or more between 2014 and 2026"
short_description: "Gaia and Hubble independently detected a luminous blue variable candidate fading; DECam and Webb saw it fade again."
claim: "Gaia (1.1 mag in visible light, 2014 to 2018) and Hubble (1.3 mag at 1.5 µm, 2011 to 2018) independently detected the fading of J235748.28-323538.6, a luminous blue variable candidate in the galaxy NGC 7793. It was bright again in late 2023; DECam (0.85 mag by late 2025) and Webb (1.0 to 1.5 mag by late 2026) then each detected a second fading. A MUSE spectrum of May 2016 shows strong hydrogen and ionised iron lines; without a second spectrum it stays a candidate."
claim_type: measurement
kind: luminous blue variable candidate
uat:
  - Luminous blue variable stars
  - Massive stars
  - Emission line stars
  - Variable stars
moving: false
discoverer: "Josh Ludan (@JMRLudan), with AI agents (Claude)"
discovered_date: "2026-12-23"
viewer: figure
images:
  cutout: null
  fov_arcsec: 30
  survey: auto
  figure: "findings/assets/ngc-7793-luminous-blue-variable-candidate/figure.webp"
  figure_caption: "Top: the star (circled) near 1.5 µm (Webb 2023: 2 µm), north up, east left; each pair has one brightness scale. Middle: change against the bright state, visible light (to 0.8 µm) against 2014, infrared light against 2011. Bottom: hydrogen and iron lines in May 2016. Images: NASA/ESA Hubble and NASA/ESA/CSA JWST, through MAST; spectrum: ESO."
coords:
  ra_deg: 359.451186
  dec_deg: -32.594082
  epoch_mjd: null
identifiers:
  - "J235748.28-323538.6"
  - "Gaia DR4 2313979674432419712"
  - "Gaia DR3 2313979674432419712"
  - "VIKING J235748.28-323538.59"
  - "HSC 89778447"
summary_rows:
  - label: Swing in visible light
    value: "1.1 mag fainter from 2014 to 2018"
    dim: "Gaia alone, 87 measurements; 13 neighbours stay within 0.22 mag"
  - label: Swing at 1.5 µm
    value: "1.3 ± 0.1 mag fainter from 2011 to 2018"
    dim: "Hubble alone, against field stars of like colour"
  - label: Back in late 2023
    value: "0.0 ± 0.1 mag from the bright state"
    dim: "Euclid (visible, 1.8 µm) and Webb (2 µm)"
  - label: Second fading
    value: "0.85 ± 0.1 mag at 0.8 µm by the end of 2025; 1.0 to 1.5 mag at 1.5 to 4.4 µm by November 2026"
    dim: "DECam alone (from October 2022); Webb alone (from October 2023, no filter used on both dates)"
  - label: H alpha
    value: "equivalent width 3.6 ± 0.7 nm (bright, 2014-15), about 12 nm (fading, May 2016)"
    dim: "Hubble filter images; MUSE spectrum, uncertain by about 10%"
  - label: Light in the bright state
    value: "at least about 300,000 Suns (estimate)"
    dim: "Summed from 0.27 to 1.5 µm at 3.6 million parsecs, no dust corrected; absolute magnitude -9.0"
viewer_data:
  export_pill: "Luminous blue variable candidate in NGC 7793: two fadings of about a magnitude or more, hydrogen and iron lines in 2016"
reproduce:
  command: "python3 findings/code/ngc-7793-luminous-blue-variable-candidate/verify.py"
  files:
    - path: findings/code/ngc-7793-luminous-blue-variable-candidate/verify.py
      label: "Recomputes every quoted number from the tables (standard library, a second)"
    - path: findings/code/ngc-7793-luminous-blue-variable-candidate/gaia_g.csv
      label: "Gaia DR4 light curves of the star and 13 neighbours, 2014 to 2019"
    - path: findings/code/ngc-7793-luminous-blue-variable-candidate/hubble_webb_stars.csv
      label: "The star and 90 field stars in 25 Hubble and Webb images, 2003 to 2026"
    - path: findings/code/ngc-7793-luminous-blue-variable-candidate/decam.csv
      label: "DECam brightness, 2017 to 2025"
    - path: findings/code/ngc-7793-luminous-blue-variable-candidate/decam_i_neighbours.csv
      label: "Neighbours in the same DECam images"
    - path: findings/code/ngc-7793-luminous-blue-variable-candidate/euclid_2023.csv
      label: "Euclid 2023 against Hubble 2003 to 2018"
    - path: findings/code/ngc-7793-luminous-blue-variable-candidate/muse_spectrum_2016.csv
      label: "Spectrum of the star, 31 May 2016 (MUSE)"
    - path: findings/code/ngc-7793-luminous-blue-variable-candidate/ultraviolet_model.csv
      label: "Ultraviolet light expected from the colours of 2014"
    - path: findings/code/ngc-7793-luminous-blue-variable-candidate/bright_and_faint_state.csv
      label: "Total brightness in each Hubble filter"
    - path: findings/code/ngc-7793-luminous-blue-variable-candidate/mid_infrared.csv
      label: "Webb from 7.7 to 21 µm"
    - path: findings/code/ngc-7793-luminous-blue-variable-candidate/brightness_changes.csv
      label: "All changes of brightness, as drawn in the figure"
    - path: findings/code/ngc-7793-luminous-blue-variable-candidate/legus_catalogue.csv
      label: "The star in the public LEGUS catalogue, 2003 and 2014"
    - path: findings/code/ngc-7793-luminous-blue-variable-candidate/candidate_match.csv
      label: "Match with the photometric candidate of 2020"
    - path: findings/code/ngc-7793-luminous-blue-variable-candidate/searches.json
      label: "Log of the catalogue and literature searches"
    - path: findings/code/ngc-7793-luminous-blue-variable-candidate/README.md
      label: "Data, method, limits and acknowledgements in more detail"
  data_inputs: "Hubble programmes 9042, 9774, 12163, 13364, 13773, 15330, 16316; JWST programmes 2130 and 10046; ESO programme 097.B-0899 (MUSE); DECam images; Euclid DR1; Gaia DR4 epoch photometry"
credit:
  observed_by: "ESA Gaia; NASA/ESA Hubble (programmes 9042, 9774, 12163, 13364, 13773, 15330, 16316); NASA/ESA/CSA JWST (programmes 2130, 10046); ESO Very Large Telescope with MUSE (programme 097.B-0899); Blanco Telescope at CTIO (DECam); ESA Euclid"
  measured_by: "Josh Ludan, with AI agents (Claude), from public data"
  found_by: "Candidate: very probably Wofford et al. 2020 (MNRAS 493, 2410), one of about 100 photometric candidates from Hubble H alpha images. Variable star: Gaia DR4. Swings and spectrum: Josh Ludan, with AI agents (Claude)"
data:
  survey: "Gaia; Hubble; DECam; JWST; Euclid; VLT/MUSE"
  release: "Public images in MAST, the NOIRLab Astro Data Archive and IRSA, a public MUSE cube of the ESO archive, and Gaia DR4, December 2026"
  usage_rules: "Public data. Credit ESA/Gaia/DPAC, NASA/ESA Hubble, NASA/ESA/CSA JWST, MAST, ESO, CTIO/NOIRLab/NSF/AURA and ESA Euclid; full wording in the README"
known_check:
  date: "2026-12-23"
  sources: ["arXiv", "VizieR (named tables)", "Gaia DR4", "VSX (VizieR copy)", "Hubble Source Catalog", "Semantic Scholar", "OpenAlex", "Zenodo", "MAST", "ESO archive", "Skydex"]
  result: "We found no earlier report of the swings or of a spectrum. Wofford et al. 2020 (arXiv:2001.10113) very probably count the star among their photometric candidates without printing its position: it matches the brightest unnamed point in their figures in four quantities (absolute magnitude and two colours within 0.002 mag of the star's entry in the public LEGUS catalogue, the H alpha colour within 0.02); only the authors' table would prove it. Gaia DR4 flags the star as variable and publishes its light curve to 2019; its automatic class there (active galaxy) and in Gaia DR3 (quasar candidate, redshift 4.39) is wrong. Papers citing the 2020 paper, as far as listed by Semantic Scholar and OpenAlex, report neither. Davoust, Sharina & Donzelli 2026 (A&A 709, A249): none of its five emission-line objects has our star's spectrum. No entry in VSX (VizieR copy), in the X-ray catalogues 4XMM-DR13 and CSC 2.1 or in Skydex. Journal tables were searched only where the log names them. NASA ADS full text (23 December 2026): no earlier report of this result under any of its names. Not reached: SIMBAD, NED, part of the arXiv queries; the Transient Name Server was not asked. Full log: findings/code/ngc-7793-luminous-blue-variable-candidate/searches.json."
reported_to: "not yet"
---

## Plain-language summary

Luminous blue variables are rare, massive, restless stars whose light and colour swing over years. A star in the galaxy NGC 7793 that was already a candidate faded to about a third of its light, recovered, and has now faded again; a spectrum shows the glowing hydrogen and iron expected of the type.

## Introduction

Wofford et al. (2020, MNRAS 493, 2410) very probably picked this star: they chose about 100 photometric candidates in this field from Hubble's Hα images, and the brightest one without a printed position has our star's brightness and colours. Their spectra do not cover it. To be confirmed, a candidate must be seen to change in both light and spectrum. We found no earlier report of either for this star, 3.6 million parsecs away.

## Methods

We measured public images from Hubble, Webb, Euclid and the Dark Energy Camera (DECam), always against field stars, read Gaia DR4's light curve, and took the spectrum from a public cube of the MUSE instrument.

## Results

| Date | Telescope | Light | Against the bright state (visible 2014, infrared 2011) |
|---|---|---|---|
| 2018 to 2019 | Gaia | visible | 1.1 mag fainter |
| January 2018 | Hubble | 1.5 µm | 1.3 ± 0.1 mag fainter |
| late 2023 | Euclid, Webb | visible, 1.8 to 2 µm | 0.0 ± 0.1 mag |
| end of 2025 | DECam | 0.8 µm | 1.2 ± 0.15 mag fainter |
| November 2026 | Webb | 1.5 µm | 1.5 ± 0.1 mag fainter |

**Four telescopes each see a fading on their own.** Gaia and Hubble saw the one after 2014. DECam (0.85 ± 0.1 mag since October 2022) and Webb (1.0 to 1.5 mag since October 2023, across neighbouring filters) saw the second. Hubble's images from 2001 to 2015 lie within 0.3 mag of the bright state.

**The spectrum of May 2016**, taken during the first fading, shows strong Hα and eight lines of ionised iron at the galaxy's speed. The equivalent width of Hα was about 12 nm, against 3.6 ± 0.7 nm in Hubble's filter images of 2014 and 2015. The starlight had fallen by about a third, so the line itself was roughly twice as bright. Doubly ionised oxygen, the mark of ordinary glowing gas clouds, is absent.

**It is luminous:** at least about 300,000 Suns in the bright state (estimate, no dust corrected). Hydrogen and iron at the speed of NGC 7793 rule out a quasar or active galaxy, Gaia's automatic classes.

## Discussion

**A luminous blue variable** fits best. Such stars are hot when faint in visible light and cool when bright (Weis & Bomans 2020, Galaxies 8, 20). The ultraviolet fits: in January 2021, between two dates in the faint state, the star was roughly 0.5 to 1 mag brighter at 0.22 µm than its colours of 2014 predict. By April 2022 it had lost about 0.3 mag there, with visible light rising (0.5 mag from August 2021 to October 2022). These are only two ultraviolet dates.

**Dust or a dark companion in front** is unlikely. In January 2018 the star was down by 1.0 mag in visible light and 1.3 at 1.5 µm, where dust would take only about 0.25. A dark body dims all colours alike, which the ultraviolet contradicts.

**Other types.** B[e] supergiants have similar lines, but usually also neutral oxygen at 630 nm and warm dust (Humphreys et al. 2017, ApJ 836, 64); here that line is absent and Webb sees mainly cool dust. A yellow hypergiant is not excluded.

**Limits.** With one spectrum, no change of spectral type has been seen.

Spectra now, in the faint state, and when the star is bright again would decide: a luminous blue variable looks hot in the first, cool in the second.
