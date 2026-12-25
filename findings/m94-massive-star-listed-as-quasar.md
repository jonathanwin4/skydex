---
id: m94-massive-star-listed-as-quasar
name: "J125045.84+410408.3, a massive star in the galaxy M94 (B[e] supergiant or luminous blue variable candidate) that surveys had listed as a quasar"
short_description: "Gaia and ZTF independently detected brightness swings of a massive star in M94 that surveys mistook for a quasar."
claim: "Gaia (0.51 mag fainter from 2015 to 2019) and ZTF (the end of that fading, then 0.35 mag brighter by 2022) independently detected the swings of J125045.84+410408.3, a massive star in the galaxy M94: a B[e] supergiant or luminous blue variable candidate. Its DESI spectrum shows hydrogen, helium, iron and calcium at about +320 km/s, close to the galaxy's speed. Gaia had listed it as a quasar at redshift 4.37 (DR3) and 1.35 (DR4), DESI as a galaxy at 0.31; a colour catalogue of 2026 had guessed B[e] supergiant."
claim_type: measurement
kind: B[e] supergiant or luminous blue variable candidate
uat:
  - Luminous blue variable stars
  - B(e) stars
  - Emission line stars
  - Variable stars
moving: false
discoverer: "Josh Ludan (@JMRLudan), with AI agents (Claude)"
discovered_date: "2026-12-23"
viewer: figure
images:
  cutout: null
  fov_arcsec: 60
  survey: auto
  figure: "findings/assets/m94-massive-star-listed-as-quasar/figure.webp"
  figure_caption: "Top: the DESI spectrum of 13 May 2022 with the strong line at 657 nm and how it was read. Middle: the same line up close (logarithmic scale); the dip may mark a slow wind, the small peak at 659.2 nm is nitrogen, probably of gas in M94. Bottom: Gaia measurements and ZTF medians of three months; grey, a neighbour 46 arcsec away, shifted to fit. Data: DESI DR1, Gaia DR4, ZTF through IRSA."
coords:
  ra_deg: 192.691002
  dec_deg: 41.068977
  epoch_mjd: null
identifiers:
  - "J125045.84+410408.3"
  - "Gaia DR4 1527951898500731776"
  - "Gaia DR3 1527951898500731776"
  - "USNO-A2.0 1275-08148804"
  - "USNO-B1.0 1310-0232409"
  - "ZTFJ125045.84+410408.4"
  - "TIC 950220672"
  - "CatWISE J125045.83+410408.4"
  - "SSTSL2 J125045.81+410408.3"
  - "NGC_4736-120"
  - "DESI 39633095476908100"
summary_rows:
  - label: Fading
    value: "0.51 mag, from G 18.72 (August 2015) to 19.24 (2019)"
    dim: "Gaia alone, 131 measurements; six neighbours stay within 0.02 mag"
  - label: Recovery
    value: "0.35 mag, from g 19.44 (2019) to 19.09 (2022); 19.23 in 2024"
    dim: "ZTF alone; the same neighbours stay within 0.05 mag"
  - label: H alpha
    value: "equivalent width 15 nm, peak 25 times the starlight, broad wings"
    dim: "DESI, 13 May 2022"
  - label: Speed
    value: "about +320 km/s (nine lines, 310 to 342)"
    dim: "M94: +308 km/s"
  - label: Listed redshifts
    value: "4.366 (Gaia DR3, quasar), 1.348 (Gaia DR4, quasar), 0.3123 (DESI, galaxy)"
    dim: "All wrong: H alpha read as another line"
  - label: Brightness in M94
    value: "absolute magnitude -9.6, about 500,000 Suns or more (estimate)"
    dim: "At 4.6 million parsecs, foreground dust corrected"
viewer_data:
  export_pill: "Massive star in M94, B[e] supergiant or luminous blue variable candidate: 0.5 mag fading and recovery, H alpha 15 nm wide in equivalent width, once listed as a quasar"
reproduce:
  command: "python3 findings/code/m94-massive-star-listed-as-quasar/verify.py"
  files:
    - path: findings/code/m94-massive-star-listed-as-quasar/verify.py
      label: "Recomputes every quoted number from the tables (standard library, a few seconds)"
    - path: findings/code/m94-massive-star-listed-as-quasar/gaia_g.csv
      label: "Gaia DR4 light curves of the star and six neighbours, 2014 to 2019"
    - path: findings/code/m94-massive-star-listed-as-quasar/ztf_star.csv
      label: "ZTF measurements of the star in g, r and i, 2018 to 2025"
    - path: findings/code/m94-massive-star-listed-as-quasar/ztf_neighbours.csv
      label: "ZTF yearly medians of the same six neighbours"
    - path: findings/code/m94-massive-star-listed-as-quasar/desi_spectrum_2022.csv
      label: "DESI DR1 spectrum, 13 May 2022"
    - path: findings/code/m94-massive-star-listed-as-quasar/infrared.csv
      label: "Visible and infrared fluxes from public catalogues"
    - path: findings/code/m94-massive-star-listed-as-quasar/quasar_lists.csv
      label: "What quasar and galaxy lists say about the star"
    - path: findings/code/m94-massive-star-listed-as-quasar/known_luminous_blue_variables.csv
      label: "Gaia DR3 redshifts of 13 known luminous blue variables"
    - path: findings/code/m94-massive-star-listed-as-quasar/hubble_2005.csv
      label: "Width of the star in Hubble's images of 2005"
    - path: findings/code/m94-massive-star-listed-as-quasar/published_candidates.csv
      label: "Positions of the three published candidates in M94"
    - path: findings/code/m94-massive-star-listed-as-quasar/searches.json
      label: "Log of the catalogue and literature searches"
    - path: findings/code/m94-massive-star-listed-as-quasar/README.md
      label: "Data, method, limits and acknowledgements in more detail"
  data_inputs: "Gaia DR4 epoch photometry; ZTF public light curves (IRSA); DESI DR1 spectrum and redshift tables; Hubble programme 10402; Spitzer catalogues SSTSL2 and J/ApJS/228/5; VizieR"
credit:
  observed_by: "ESA Gaia; Zwicky Transient Facility; Dark Energy Spectroscopic Instrument (DESI); NASA/ESA Hubble (programme 10402); NASA Spitzer"
  measured_by: "Josh Ludan, with AI agents (Claude), from public data"
  found_by: "Quasar candidate: Atlee & Gould 2007 (ApJ 664, 53). B[e] supergiant predicted from colours: Maravelias et al. 2026 (A&A 709, A218). Variable: Chen et al. 2020 (ApJS 249, 18, suspected), Gaia DR4. Spectrum: DESI DR1. Reading of the spectrum and swings: Josh Ludan, with AI agents (Claude)"
data:
  survey: "Gaia; ZTF; DESI; Hubble; Spitzer"
  release: "Gaia DR4 (December 2026), ZTF light curves at IRSA, DESI DR1, public Hubble images in MAST, Spitzer catalogues"
  usage_rules: "Public data. Credit ESA/Gaia/DPAC, ZTF/IRSA, DESI, NASA/ESA Hubble, NASA/JPL-Caltech Spitzer, VizieR; full wording in the README"
known_check:
  date: "2026-12-23"
  sources: ["arXiv", "VizieR (Harvard copy)", "Gaia DR3 and DR4", "VSX (VizieR copy)", "ZTF catalogue of periodic variables", "MAST", "Zenodo", "Crossref", "Skydex"]
  result: "One catalogue has the star as a massive star of M94: Maravelias et al. 2026 (A&A 709, A218, source NGC_4736-120) predict a B[e] supergiant from its colours by machine learning, without a spectrum or changes of brightness. We found no earlier report of its spectrum as that of a star, nor of its swings. Also known: quasar candidate in Atlee & Gould 2007 (ApJ 664, 53), the QUAC atlas, Gaia DR3 and DR4 (which also counts it among the sources of its reference frame), Quaia and CatNorth; variable in Gaia DR4 (class active galaxy, with the light curve used here); suspected variable in ZTF (Chen et al. 2020, ApJS 249, 18, with unrelated periods of 916 and 50 days); in Pan-STARRS a low-score RR Lyrae candidate (J/AJ/153/204). SIMBAD's name resolver calls it a blue object, USNO-A2.0 1275-08148804. The three candidates of Solovyeva et al. 2019 (arXiv:1901.05277) are other stars, at least 170 arcsec away; a fourth star with H alpha light in arXiv:2011.03324 lies in Hubble ACS images that do not contain ours. Not in VSX, 4XMM-DR13 or the Chandra catalogue CSC 2.1 (VizieR copies), nor in Skydex. NASA ADS full text (23 December 2026): no earlier report of this result under any of its names. Not reached: SIMBAD's pages with references, NED; the Transient Name Server was not asked. Full log: findings/code/m94-massive-star-listed-as-quasar/searches.json."
reported_to: "not yet"
---

## Plain-language summary

Lists of distant quasars have carried this point of light since 2007, but it is a star in M94, a galaxy 15 million light years away. It is probably one of two rare kinds of massive star: a B[e] supergiant, wrapped in a dusty disc, or a luminous blue variable, an unstable star whose light and colour swing over years.

## Introduction

Atlee & Gould (2007, ApJ 664, 53) listed the star as a quasar candidate; later lists kept it, with redshifts from 1.3 to 4.4. Maravelias et al. (2026, A&A 709, A218) sorted a million sources in nearby galaxies by colour with machine learning and predicted a B[e] supergiant here, without a spectrum. ZTF lists a suspected variable (Chen et al. 2020, ApJS 249, 18), Gaia DR4 a variable active galaxy. We found no earlier report of the swing or of the spectrum as a star's.

## Methods

We compared the light curves of Gaia DR4 and ZTF with six steady neighbours and measured the lines in DESI's public spectrum of 13 May 2022. Infrared brightness comes from Spitzer catalogues.

## Results

| The line at 657 nm, read as | would make it | Read this way by |
|---|---|---|
| Lyman alpha (121.6 nm) | a quasar, redshift 4.41 | Gaia DR3, most likely (gives 4.366) |
| ionised magnesium (279.9 nm) | a quasar, redshift 1.348 | Gaia DR4 (gives 1.348) |
| ionised oxygen (500.7 nm) | a galaxy, redshift 0.3122 | DESI's pipeline (gives 0.3123) |
| **Hα (656.3 nm)** | **a star in M94** | this entry |

**Two surveys each see the swing.** Gaia watched the star fade from magnitude 18.72 (August 2015) to 19.24 (2019). ZTF saw the end of the fading, then a rise in green light from 19.44 (2019) to 19.09 (2022). The neighbours stay within 0.02 mag in Gaia and 0.05 in ZTF.

**One line misled two surveys.** Hα peaks at 25 times the starlight. The other lines settle the case: hydrogen, helium, ionised iron and calcium all sit near +320 km/s, and M94 recedes at 308. The mistake is common: of 13 known luminous blue variables we looked up, nine carry a false quasar redshift in Gaia DR3.

**It is luminous:** absolute magnitude -9.6 at its brightest, about 500,000 Suns or more (estimate).

## Discussion

**Why a star.** If one star makes the swing, it alone gives at least 37% of the light, some 200,000 Suns. In Hubble's image of 2005 it is as sharp as a foreground star; other stars may hide within 2.6 parsecs. It is no glowing gas cloud: Hα is far too broad, and doubly ionised oxygen is absent. A sky survey plate of 1950 already shows it, so it is no nova or supernova.

**Which type?** For a B[e] supergiant speak the warm dust seen by Spitzer and glowing calcium at 730 nm: no confirmed luminous blue variable in Humphreys et al. (2017, ApJ 836, 64) shows either. Against it, neutral oxygen at 630 nm, usual for that type, is at most weak, and forbidden iron is not seen. The swing suits a luminous blue variable. Broad Hα wings and a narrow dip, perhaps a slow wind (about 150 km/s), occur in both types.

**Limits.** The star was redder when faint. A classical luminous blue variable does the opposite (Weis & Bomans 2020, Galaxies 8, 20); a thinning veil of dust would look like this. There is only one spectrum; temperature and mass are unknown.

A near-infrared spectrum would help decide: carbon monoxide at 2.3 µm would point to the disc of a B[e] supergiant. Visible spectra in the bright and the faint state would show whether the star itself changes, as a luminous blue variable must.
