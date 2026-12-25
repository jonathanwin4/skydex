---
id: white-dwarfs-opposite-colours
name: "Four white dwarfs whose red light brightens while their blue-green light fades"
batch_count: 4
short_description: "Gaia and ZTF independently detected the rhythm of four white dwarfs; in ZTF, red light brightens as blue-green fades."
claim: "Four white dwarfs brighten in red or near-infrared light while their blue-green light fades, every 10.67 hours (GALEX J0157+3358), 12.32 hours (Gaia J0550+3117), 3.86 days (LSPM J0225+5752) and 6.99 days (Gaia J0725-0225). Gaia DR4 and ZTF each find the four periods; that the colours move in opposite ways rests mainly on ZTF. Of 723 periodic white dwarfs compared, only seven others are a quarter of a cycle or more out of step, and all seven have measured magnetic fields, so strong fields are the likely cause; none has been measured in these four."
claim_type: measurement
kind: white dwarfs with opposite brightness swings in different colours
uat:
  - White dwarf stars
  - Magnetic variable stars
  - Stellar rotation
moving: false
discoverer: "Josh Ludan (@JMRLudan), with AI agents (Claude)"
discovered_date: "2026-12-24"
viewer: figure
images:
  cutout: null
  fov_arcsec: 60
  survey: ps1
  figure: "findings/assets/white-dwarfs-opposite-colours/figure.webp"
  figure_caption: "Filled symbols: ZTF brightness averaged in steps along the turn, shown twice; lines are fits. Open diamonds: Pan-STARRS, 2010 to 2014, in the colour of its filter (g only for the two middle stars). Open circles: TESS, which sees red and near-infrared light, scaled with the star's catalogue brightness."
coords:
  ra_deg: 29.273814
  dec_deg: 33.971987
  epoch_mjd: null
identifiers:
  - "GALEX J015705.6+335819"
  - "WDJ015705.61+335819.65"
  - "Gaia DR4 305859945592155136"
  - "Gaia DR3 305859945592155136"
  - "TIC 620728006"
  - "ZTF24abhhjii"
  - "WDJ072520.56-022540.22"
  - "Gaia DR4 3061553019027208064"
  - "Gaia DR3 3061553019027208064"
  - "TIC 754733675"
  - "WDJ055059.27+311705.13"
  - "Gaia DR4 3444911290081835136"
  - "Gaia DR3 3444911290081835136"
  - "TIC 722541865"
  - "LSPM J0225+5752"
  - "WDJ022511.68+575228.04"
  - "Gaia DR4 458875306644097408"
  - "Gaia DR3 458875306644097408"
  - "TIC 445665447"
  - "2MASS J02251166+5752281"
summary_rows:
  - label: Gaia DR4
    value: "the same period for each of the four"
    dim: "In its public tables, and the strongest one in its light curves when searched without ZTF"
  - label: ZTF
    value: "opposite colours at 4.5 to 6.3 sigma, one value per night"
    dim: "g against r; for J0725-0225 g against i, as its r light hardly varies (2.2 sigma). The peaks lie 0.36 to 0.47 of a turn apart; 0.5 would be exactly opposite"
  - label: TESS
    value: "10.669 hours for GALEX J0157+3358, 11 sigma"
    dim: "Found without ZTF. Its red peak lies 0.35 turn from the blue-green peak in ZTF"
  - label: Pan-STARRS
    value: "one half of the pattern for three stars, a hint of both for one"
    dim: "Blue-green for J0725-0225, near-infrared for J0157+3358 and J0225+5752; both for J0550+3117 at a 2% chance level"
  - label: Comparison
    value: "11 of 723 periodic white dwarfs are out of step"
    dim: "These four and seven others, all seven with measured magnetic fields. In the other 712 the colours agree to about 0.1 turn"
  - label: Magnetic field
    value: "inferred, not measured"
    dim: "We found no public spectrum of the four that could show it. The seven comparison stars have 35 to over 300 million gauss"
  - label: Companion of J0157+3358
    value: "no red dwarf"
    dim: "WISE sees nothing at its place. Gas falling from a brown dwarf is not excluded"
  - label: Stars
    value: "150 to 650 light-years away, magnitude 17.2 to 19.2"
    dim: "Three are cool, 6,100 to 6,700 K; GALEX J0157+3358 is near 14,000 K"
viewer_data:
  export_pill: "Four white dwarfs whose red light brightens while their blue-green light fades, from ZTF, Gaia DR4, TESS and Pan-STARRS"
reproduce:
  command: "python3 findings/code/white-dwarfs-opposite-colours/verify.py"
  files:
    - path: findings/code/white-dwarfs-opposite-colours/verify.py
      label: "Recomputes the quoted numbers from the tables here (standard library, about 20 seconds)"
    - path: findings/code/white-dwarfs-opposite-colours/stars.csv
      label: "The four stars and PB 5130: positions, types, temperatures, periods, neighbours"
    - path: findings/code/white-dwarfs-opposite-colours/results.csv
      label: "Swing, peak and shift in each ZTF colour, with errors"
    - path: findings/code/white-dwarfs-opposite-colours/other_telescopes.csv
      label: "The same test in Pan-STARRS and in Gaia's two colours, with chance levels"
    - path: findings/code/white-dwarfs-opposite-colours/blind_search.csv
      label: "Period search in every data set by itself, with shuffled copies as the control"
    - path: findings/code/white-dwarfs-opposite-colours/census.csv
      label: "Largest shift between two colours for 723 periodic white dwarfs"
    - path: findings/code/white-dwarfs-opposite-colours/ztf_points.csv
      label: "ZTF measurements"
    - path: findings/code/white-dwarfs-opposite-colours/gaia_points.csv
      label: "Gaia DR4 measurements in G, BP and RP"
    - path: findings/code/white-dwarfs-opposite-colours/panstarrs_points.csv
      label: "Pan-STARRS measurements"
    - path: findings/code/white-dwarfs-opposite-colours/tess_points_J0157.csv
      label: "TESS measurements of GALEX J0157+3358"
    - path: findings/code/white-dwarfs-opposite-colours/searches.json
      label: "Log of the catalogue and literature searches"
    - path: findings/code/white-dwarfs-opposite-colours/README.md
      label: "Data, method, limits and acknowledgements in more detail"
  data_inputs: "Gaia DR4 (gaia_source, spurious_signal, vari_classifier_feature, epoch photometry); ZTF light curves (IRSA); Pan-STARRS1 DR2 detections and TESS full-frame images (MAST); CatWISE2020 (IRSA, VizieR)"
credit:
  observed_by: "Zwicky Transient Facility; ESA Gaia; NASA TESS; Pan-STARRS1; NASA WISE"
  measured_by: "Josh Ludan, with AI agents (Claude), from public data"
  found_by: "Periods of the four stars: Gaia DR4. Period of PB 5130, our comparison star: Haden Wasserbaech (Skydex magnetic-white-dwarf-periods-gaia-dr4-ztf-atlas). Comparison of the colours: Josh Ludan, with AI agents (Claude)"
data:
  survey: "ZTF; Gaia; TESS; Pan-STARRS1"
  release: "Public ZTF light curves; Gaia DR4; TESS sectors 17, 18, 58 and 85; Pan-STARRS1 DR2"
  usage_rules: "Credit ZTF, IRSA, ESA/Gaia/DPAC, NASA/TESS, NASA/WISE, Pan-STARRS1 and MAST. Acknowledgements are in the README"
known_check:
  date: "2026-12-23"
  sources: ["Gaia DR4 tables", "VSX", "VizieR (17 catalogues by position)", "SIMBAD", "Montreal White Dwarf Database", "arXiv", "Zenodo (exact phrases, names and Gaia numbers)", "SDSS, DESI DR1 and LAMOST spectra by position", "CatWISE2020, ROSAT (2RXS) and XMM-Newton (4XMM) by position", "Skydex by position"]
  result: "For the four stars we found a period only in Gaia DR4's own tables (0.444545, 6.98631, 0.513273 and 3.86016 days); VSX, the ZTF lists of periodic and suspected variables (2020ApJS..249...18C), the ASAS-SN catalogue (II/366), 2026A&A...712A.243J, Skydex and Zenodo have none. None is listed as magnetic in SIMBAD or the Montreal White Dwarf Database (which has no entry for GALEX J0157+3358), and none has a spectrum in SDSS DR18, DESI DR1, the LAMOST releases on VizieR, the ESO archive or five Keck instruments. Types of three come from Gaia's low-resolution spectra (2024A&A...682A...5V): DC, uncertain DA and uncertain DC. The seven known magnetic stars with colours out of step: periods of PB 5130 (209.110 minutes, Skydex magnetic-white-dwarf-periods-gaia-dr4-ztf-atlas; ours 209.111), SDSS J1630+2724 (14.86 hours, arXiv:2507.06102; 35 million gauss, arXiv:2407.04827), EGGR 428 (6.68 hours) and EGGR 250 (31.9 hours; both in arXiv:2401.15158), CSO 572 (0.120901 days, VSX; 134 million gauss, arXiv:2602.07246 with doi:10.5281/zenodo.18332706), GALEX J0319+4628 (13.2802 days, VSX; 189 million gauss, arXiv:2407.04827), ZTF J0146+4914 (2.06 hours and 90 million gauss, arXiv:2412.15153). Of the two with weaker swings, SDSS J0732+6623 has 34.3 hours (arXiv:2302.01335) and WDJ2150+4712 a candidate cycle of 3.431 days (doi:10.5281/zenodo.23113325). We found no report that their colours swing in opposite ways, but a shift of 0.2 turn between g and the redder light was once seen in the magnetic SDSS J1603+1409 (arXiv:1802.02636), and ZTF J1901+1458 peaks at different times in different colours (arXiv:2509.03216). NASA ADS full text (23 December 2026): no earlier report of this result under any of their names. Not reached: SIMBAD's lists of papers for the four stars. Full log: findings/code/white-dwarfs-opposite-colours/searches.json."
reported_to: "not yet"
---

## Plain-language summary

These four white dwarfs were catalogued by Gentile Fusillo et al. (2021, MNRAS 508, 3877), and Gaia DR4's tables already give each a rhythm. ZTF shows what their colours do: every time, red light swells while blue-green light sinks. Of 723 periodic white dwarfs with clear swings in two colours, only seven others are so far out of step, and all seven have measured magnetic fields.

## Introduction

A warm spot, or a companion that is heated or stretched, normally brightens all colours together. A strong magnetic field need not: it changes how the gas absorbs light, differently at each wavelength (Ferrario et al. 2020, arXiv:2001.10147).

## Methods

We fitted one wave to each ZTF colour (g blue-green, r red, i near-infrared; 2018 to 2025), and to light curves from Gaia DR4, Pan-STARRS (2010 to 2014) and TESS. Period searches from one hour to 20 days, against shuffled copies, tell which survey finds the rhythm unaided.

## Results

**Gaia and ZTF each find all four periods by themselves.**

| Star | Turn | g (%) | r (%) | i (%) | Shift, g to r | Colours beyond ZTF |
|---|---|---|---|---|---|---|
| GALEX J0157+3358 | 10.669 h | 2.7 ± 0.3 | 8.7 ± 0.4 | 15.8 ± 1.2 | 0.36 | red: TESS, Pan-STARRS |
| Gaia J0725−0225 | 6.987 d | 7.5 ± 0.4 | 0.8 ± 0.2 | 2.7 ± 0.5 | 0.43 (to i) | blue-green: Pan-STARRS |
| Gaia J0550+3117 | 12.318 h | 0.9 ± 0.1 | 1.9 ± 0.1 | 2.4 ± 0.5 | 0.38 | both, weakly: Pan-STARRS |
| LSPM J0225+5752 | 3.860 d | 1.1 ± 0.2 | 1.9 ± 0.1 | 4.4 ± 0.6 | 0.47 | near-infrared: Pan-STARRS |
| PB 5130, known magnetic | 3.485 h | 1.8 ± 0.2 | 3.5 ± 0.2 | 5.8 ± 0.7 | 0.39 | not claimed |

Swings are half the way from faintest to brightest. A turn is one full cycle: a shift of 0.5 between the peaks is exactly opposite, 0 in step. PB 5130's period is from Skydex magnetic-white-dwarf-periods-gaia-dr4-ztf-atlas.

**In ZTF, blue-green and redder light move in opposite ways** at 4.5 to 6.3 sigma, counting one value per night. For J0725−0225 this rests on i; r hardly varies.

**Other telescopes mostly see one half.** TESS finds J0157+3358's 10.67 hours unaided, its red peak 0.35 turn from ZTF's blue-green one. Pan-STARRS repeats J0725−0225's strong g swing (8.1 ± 1.2%). For J0550+3117 it hints at both halves, with a 2% probability of chance.

**The other 712 stars keep their colours together** to about 0.1 turn. The seven exceptions, with fields of 35 to over 300 million gauss, are PB 5130, SDSS J1630+2724, EGGR 428, EGGR 250, GALEX J0319+4628, CSO 572 and the close pair ZTF J0146+4914 (van Roestel et al. 2025, A&A 696, A242).

## Discussion

- **Magnetic, probably.** No field is measured in the four. Gaia's coarse spectra can hide one, and we found no better public ones. Many magnetic white dwarfs do not behave this way: at least 19 are among the 712. We drew the line at a quarter turn after seeing the data. Weaker swings (3.5 sigma) add two stars: SDSS J0732+6623, also magnetic (Manser et al. 2023, arXiv:2302.01335), and WDJ2150+4712, for which we know of no field.
- **Other causes.** Patches of different make-up can also move light between colours (Krtička et al. 2021, arXiv:2104.04117). In ZTF J0146+4914, gas from a companion glows as it falls along the field. J0157+3358 could be such a pair, but WISE sees nothing there, which leaves at most a brown dwarf. In estimated mass and temperature it matches four of the seven exceptions, so a lone magnetic star is simpler.
- **Artefacts.** Gaia is not tied to nights and gives the same periods. Folded on these periods, none of 1,142 other white dwarfs shows opposite colours above 2.6 sigma. The close neighbours of J0225+5752 and J0550+3117 do not vary significantly.

One spectrum with polarization of Gaia J0550+3117, the brightest at magnitude 17.2, would show whether it is magnetic. For J0157+3358, spectra through one 10.67-hour cycle would show what swells in the red.
