---
id: vvv-roman-faded-giants-galactic-centre
name: "18 stars near the Milky Way's centre that faded between VISTA and Roman (VIRAC2 13538264002560 and 17 more)"
batch_count: 18
short_description: "VISTA and Roman show that 18 stars near the Milky Way's centre, nearly steady for years, are now 4 to 40 times fainter."
claim: "VISTA (2010 to 2019) and Roman (October 2026) show that 18 stars within 1.1 degrees of the Galactic Centre, nearly steady for years at Ks 12.0 to 14.5, are now 1.4 to 4.0 mag fainter at 2.1 µm; JWST independently shows two of them faint. For 16 the fading grows towards shorter wavelengths, as dust in front of the star predicts; they are probably giants (12 were listed as variables of small amplitude), but there are no spectra, and the start of the fading is unknown."
claim_type: measurement
kind: stars dimmed near the Galactic Centre
uat:
  - Galactic center
  - Circumstellar dust
  - Red giant stars
  - Long period variable stars
moving: false
discoverer: "Josh Ludan (@JMRLudan), with AI agents (Claude)"
discovered_date: "2026-12-23"
viewer: figure
images:
  cutout: null
  fov_arcsec: 30
  survey: auto
  figure: "findings/assets/vvv-roman-faded-giants-galactic-centre/figure.webp"
  figure_caption: "Four of the 18 stars (circled), north up, east left. In each picture white is the star's own brightness before it faded, so in the Roman pictures a grey spot means a fainter star; the neighbours stay the same. VISTA (2010 to 2015) is shown at 1.6 µm, where these red stars are fainter; the VLT pictures date from 2015 to 2018. Images: ESO/VVV Survey (VISTA), ESO/GALACTICNUCLEUS (VLT), both through CDS; NASA/STScI/MAST (Roman)."
coords:
  ra_deg: 266.48495
  dec_deg: -28.992632
  epoch_mjd: null
identifiers:
  - "VIRAC2 13538264002560"
  - "VIRAC2 13579216018129"
  - "VIVACE 348424"
  - "VIRAC2 13542359018265"
  - "VIVACE 428941"
  - "2MASS J17454277-2904073"
  - "VIRAC2 13562838001258"
  - "VIVACE 396997"
  - "VIRAC2 13562838024157"
  - "VIRAC2 13493210005469"
  - "VIVACE 444561"
  - "2MASS J17465455-2832156"
  - "VIRAC2 13616080025838"
  - "VIRAC2 13505493012659"
  - "VIVACE 404869"
  - "VIRAC2 13575124015605"
  - "VIVACE 352056"
  - "SPICY 61095"
  - "VIRAC2 13562838013986"
  - "VIVACE 397009"
  - "VIRAC2 13448160009839"
  - "VIRAC2 13444058009930"
  - "VIVACE 456525"
  - "VIRAC2 13476831006330"
  - "VIRAC2 13550549024135"
  - "VIRAC2 13452255008487"
  - "VIVACE 463647"
  - "2MASS J17483683-2806203"
  - "VIRAC2 13489111008543"
  - "VIVACE 408882"
  - "VIRAC2 13501402008404"
  - "VIVACE 443818"
  - "VIRAC2 13587408000034"
  - "VIVACE 347952"
summary_rows:
  - label: VISTA
    value: "Ks 12.0 to 14.5, nearly steady"
    dim: "2010 to 2019. The middle 90% of each star's measurements lie within 0.35 mag"
  - label: Roman, 2.1 µm
    value: "1.4 to 4.0 mag fainter"
    dim: "8 October 2026. A second date 11 days later for 17 of them"
  - label: Roman, 1.8 µm
    value: "1.8 to 4.5 mag fainter"
    dim: "7 October 2026, the confirming filter"
  - label: JWST, 2.1 µm
    value: "two stars 2.1 and at least 3.2 mag fainter"
    dim: "13 and 18 September 2026. Both are clearly seen at 4.8 µm"
  - label: Dust
    value: "fits 16 of 18"
    dim: "From the fading at 1.6, 1.8 and 2.1 µm"
viewer_data:
  export_pill: "18 stars near the Milky Way's centre, 4 to 40 times fainter in Roman images than in VISTA's"
reproduce:
  command: "python3 findings/code/vvv-roman-faded-giants-galactic-centre/verify.py"
  files:
    - path: findings/code/vvv-roman-faded-giants-galactic-centre/verify.py
      label: "Recomputes fades, counts, ratios and controls (standard library, seconds)"
    - path: findings/code/vvv-roman-faded-giants-galactic-centre/stars.csv
      label: "The 18 stars, the one with its own entry and the three left out: positions, earlier brightness, catalogue numbers"
    - path: findings/code/vvv-roman-faded-giants-galactic-centre/fades.csv
      label: "Fades in three Roman filters and up to two dates each"
    - path: findings/code/vvv-roman-faded-giants-galactic-centre/fluxes.csv
      label: "Fluxes of the stars and of the steady neighbours they are compared with"
    - path: findings/code/vvv-roman-faded-giants-galactic-centre/positions.csv
      label: "Distance from the place expected from the motion of the star"
    - path: findings/code/vvv-roman-faded-giants-galactic-centre/vista_yearly.csv
      label: "VISTA yearly medians, 2010 to 2019"
    - path: findings/code/vvv-roman-faded-giants-galactic-centre/hubble_jwst.csv
      label: "Hubble and JWST measurements of two of the stars"
    - path: findings/code/vvv-roman-faded-giants-galactic-centre/search_counts.json
      label: "How many stars passed each step of the search"
    - path: findings/code/vvv-roman-faded-giants-galactic-centre/planted.csv
      label: "Planted fades and planted stars at empty places"
    - path: findings/code/vvv-roman-faded-giants-galactic-centre/brighter_stars.csv
      label: "The reversed search: 44 stars that looked brighter, and why none is"
    - path: findings/code/vvv-roman-faded-giants-galactic-centre/searches.json
      label: "Log of the catalogue and literature searches"
    - path: findings/code/vvv-roman-faded-giants-galactic-centre/README.md
      label: "Data, method, limits and acknowledgements in more detail"
  data_inputs: "VIRAC2 sources and light curves (ESO archive); Roman programme 1054, level 3 images and catalogues in F213, F184 and F158 of October 2026 (MAST); UKIDSS DR6 (II/316); GALACTICNUCLEUS (J/A+A/631/A20); JWST programme 10678; Hubble programmes 12182, 12663, 13049"
credit:
  observed_by: "ESO VISTA (VVV and VVVX surveys); NASA Nancy Grace Roman Space Telescope; UKIRT (UKIDSS); ESO VLT (GALACTICNUCLEUS); NASA/ESA/CSA JWST; NASA/ESA Hubble"
  measured_by: "Josh Ludan, with AI agents (Claude), from public data"
  found_by: "Stars: VVV survey, VIRAC2; 12 listed as variables in VIVACE. Fading: Josh Ludan, with AI agents (Claude)"
data:
  survey: "VVV and VVVX; Roman; UKIDSS; GALACTICNUCLEUS; JWST; Hubble"
  release: "VIRAC2; Roman programme 1054, JWST and Hubble public data in MAST, December 2026"
  usage_rules: "Public data. Credit NASA Roman (commissioning programme CAR-910 Early GBTDS observations, PID 1054) and MAST, ESO, NASA/ESA/CSA JWST, NASA/ESA Hubble and UKIDSS; full wording in the README"
known_check:
  date: "2026-12-23"
  sources: ["SIMBAD", "VSX", "VizieR", "NASA ADS", "arXiv", "Zenodo", "Skydex"]
  result: "We found no earlier report that any of these stars has faded. 12 of the 18 are listed as long-period variables in VIVACE, from VISTA data before the fading, and one as a possible young star (SPICY 61095). None is among the 222 most variable VVV sources of arXiv:2401.14471, which include 21 dipping giants (nearest: 64 arcsec away), nor in the lists of Miras, OGLE variables and Galactic Centre variables that we could open. A catalogue of the same Roman images exists (arXiv:2612.19240) and others may find the same stars. Not reached: the main CDS sites (copies used), a search of all VizieR lists at once, four of the tables, and lists that are not in VizieR. A JWST team reports 37 strongly variable stars near the Galactic Centre without naming them (arXiv:2611.24110); some of these stars could be among them. Full log: findings/code/vvv-roman-faded-giants-galactic-centre/searches.json."
reported_to: "not yet"
---

## Plain-language summary

Eighteen stars near the centre of the Milky Way shone almost steadily for years and are now 4 to 40 times fainter in near-infrared light. Most have also turned redder, as if a dust cloud had moved in front of them.

## Introduction

Some giant stars near the Galactic Centre fade by several magnitudes behind dust: VISTA data gave 21 "dipping giants", 18 of them there (Lucas et al. 2024, MNRAS 528, 1789).

## Methods

We compared 1,024,660 steady stars of the VISTA catalogue VIRAC2 (Ks 12 to 14.5, the middle 90% of measurements within 0.35 mag) with Roman images. Neighbours set the scale. A star counts as confirmed if it is at least 1.3 mag fainter at 1.8 µm, at 2.1 µm within both 0.4 and 0.8 arcsec (VISTA's view of one star), and at 2.1 µm than in its faintest VISTA year. These limits are our choice.

Of planted fades, the search found 87%. Turned round, it gave 44 stars that looked brighter: 41 because of spoiled pixels, which the faded stars lack, and three could not be measured. Burnt-out centres do not explain the fades: steady stars of Ks 12.4 to 13.5 in the same images come out at most 0.4 mag too faint (223 of 225).

## Results

**28 stars faded at 2.1 µm, and 19 are confirmed.** Neighbours supply much of the light of three, and six are less than 1.3 mag below their faintest VISTA year. One of the 19 has its own entry (vvv-galactic-centre-star-faded-roman).

**They are the same stars.** Each lies within 0.06 arcsec of the place its own motion predicts. UKIRT (2006 to 2007) or the sharper VLT (2015 to 2018) saw every one near its old brightness; for nine the VLT agrees within 0.2 mag, so VISTA had not merged stars.

**JWST independently shows two of them faint** at 2.1 µm in September 2026; both are clearly seen at 4.8 µm, so they still shine. **Three changed by 0.4 mag or more within 11 to 13 days,** each in two filters.

| Star (VIRAC2) | RA, Dec (°) | Ks before | 2.1 µm, 8 → 19 Oct | 1.8 µm, 7 → 20 Oct | 1.6 µm, 12 Oct | Seen before by | Remark |
|---|---|---|---|---|---|---|---|
| 13538264002560 | 266.48495, −28.99263 | 13.95 | ≥4.0 → ≥3.9 | ≥4.5 → ≥4.5 | ≥3.8 | UKIRT, VLT, Hubble | two faint stars at its place, the one seen at 4.8 µm is ours; JWST agrees |
| 13579216018129 | 265.79290, −29.44910 | 14.28 | 3.4 → 3.5 | ≥4.4 → ≥4.4 | ≥4.6 | UKIRT | too faint to measure at 1.6 µm |
| 13542359018265 | 266.42825, −29.06860 | 12.52 | 2.3 → 2.3 | 3.2 → 3.2 | 3.5 | UKIRT, VLT |  |
| 13562838001258 | 266.27356, −29.27571 | 12.75 | 2.3 → 2.4 | 2.6 → 2.7 | 2.9 | UKIRT, VLT | not dust-like |
| 13562838024157 | 266.32172, −29.28949 | 14.36 | 2.3 → 2.5 | 3.3 → ≥3.4 | ≥3.3 | UKIRT, VLT | too faint to measure at 1.6 µm |
| 13493210005469 | 266.72730, −28.53772 | 12.00 | 2.2 → 2.2 | 3.0 → 3.0 | 3.6 | UKIRT, VLT | JWST agrees |
| 13616080025838 | 265.81647, −29.85418 | 13.43 | 2.1 → 2.1 | 2.8 → 2.8 | 3.5 | UKIRT |  |
| 13505493012659 | 266.21280, −28.70681 | 13.93 | 2.0 → ≥3.4 | 2.7 → ≥4.1 | ≥3.4 | UKIRT | 1.4 mag more in 11 days |
| 13575124015605 | 266.17460, −29.37304 | 12.98 | 1.8 → 1.7 | 2.5 → 2.4 | ≥3.0 | UKIRT, VLT | second star 0.15″ away; SPICY 61095 |
| 13562838013986 | 266.28656, −29.27928 | 12.93 | 1.8 → 1.9 | 2.7 → 2.7 | 3.6 | UKIRT, VLT |  |
| 13448160009839 | 267.16736, −28.08111 | 13.92 | 1.8 → 2.0 | 2.3 → 2.6 | 2.9 | UKIRT | 0.2 to 0.3 mag more in 11 days; already 0.3 mag fainter in 2018 |
| 13444058009930 | 266.74344, −28.03521 | 13.18 | 1.8 → 1.8 | 2.5 → 2.5 | 3.0 | UKIRT |  |
| 13476831006330 | 267.15445, −28.34478 | 14.47 | 1.8 | 2.4 | 3.0 | UKIRT |  |
| 13550549024135 | 266.25995, −29.17416 | 12.86 | 1.7 → 1.8 | ≥2.2 → ≥2.2 | ≥2.4 | UKIRT, VLT |  |
| 13452255008487 | 267.15338, −28.10568 | 12.84 | 1.6 → 1.2 | 2.2 → 1.6 | 2.4 | UKIRT | regained 0.4 to 0.6 mag |
| 13489111008543 | 266.37656, −28.48058 | 12.97 | 1.6 → 1.5 | 2.4 → 2.2 | 3.0 | UKIRT |  |
| 13501402008404 | 266.70480, −28.60603 | 12.20 | 1.5 → 1.6 | 1.8 → 1.9 | 2.2 | UKIRT, VLT |  |
| 13587408000034 | 265.75990, −29.52202 | 13.23 | 1.4 → 2.1 | 1.9 → 2.6 | 3.1 | UKIRT | 0.7 mag more in 11 days |

Magnitudes fainter than VISTA, good to 0.1 to 0.2 (up to 0.3 at 1.6 µm). ≥: other stars add light, or the star is too faint to measure.

## Discussion

**Dust fits most.** The dust law measured towards the Galactic Centre (arXiv:2007.04401) predicts fades 1.35 times larger at 1.8 µm and 1.8 times larger at 1.6 µm than at 2.1 µm. That fits 16 stars; equal fades at all wavelengths are excluded for each (at least 2.6 sigma). In the other two another star may shine through; JWST shows one beside 13538264002560.

**What they are.** Their brightness and colour suit giants at the Galactic Centre's distance. Without spectra, young stars remain possible, above all SPICY 61095. VIVACE (Molnar et al. 2022, MNRAS 509, 2566) lists 12 as long-period variables, with waves of at most 0.35 mag.

**Limits.** We measured no images between VISTA's last (2019) and September 2026, so the start of the fading is unknown; three stars were already 0.2 to 0.3 mag fainter in VISTA's last months. Missing or spoiled Roman pixels hid many candidates, so the list gives no rate. Calibration of these commissioning images can be non-standard.

Spectra from 2.0 to 2.4 µm would settle the type: carbon monoxide bands mean a giant.
