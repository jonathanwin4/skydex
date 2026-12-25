---
id: j2240-2241-stretched-red-dwarf
name: "2MASS J22400676+2241074, a red dwarf apparently stretched by a close, unseen companion on a 3.54-hour orbit, with a second wave of light that slowly drifts"
short_description: "ZTF and WISE independently detected a red dwarf's 3.54-hour rhythm: a close, unseen companion seems to stretch it."
claim: "ZTF finds two humps of light every 3.5433 hours in the known red dwarf 2MASS J22400676+2241074, the pattern of a star stretched by a close, unseen companion; WISE independently finds the same rhythm at 3.4 µm, with the two humps less clear. In both surveys a second wave, once per lap, runs about half a second per lap fast. Green and infrared light swing in roughly opposite ways, which a magnetic white dwarf turning almost in step could explain, but starspots alone do not. No spectrum exists: the companion's nature is open, and so is whether the star's known infrared excess comes from this pair and not from colliding planets."
claim_type: candidate
kind: close binary candidate with a tidally stretched red dwarf
uat:
  - Close binary stars
  - Ellipsoidal variable stars
  - M dwarf stars
  - White dwarf stars
moving: false
discoverer: "Josh Ludan (@JMRLudan), with AI agents (Claude)"
discovered_date: "2026-12-23"
viewer: data-plot
images:
  cutout: null
  fov_arcsec: 120
  survey: ps1
  figure: "findings/assets/j2240-2241-stretched-red-dwarf/figure.webp"
  figure_caption: "Top: two humps per lap, in step with the orbit; at 3.4 µm one of them is barely visible. The curves are fits with equal humps. Middle: the once-per-lap wave, blue-green and infrared about half a lap apart. Bottom: this wave comes earlier every year. In the upper panels the other wave is removed; bars are 1 standard error. Dashed: a steady slide, fitted to each survey by itself. Seasons with too weak a wave are left out."
coords:
  ra_deg: 340.027618
  dec_deg: 22.685128
  epoch_mjd: null
identifiers:
  - "2MASS J22400676+2241074"
  - "Gaia DR4 1875834152010046720"
  - "Gaia DR3 1875834152010046720"
  - "TIC 242553550"
  - "AllWISE J224006.68+224106.7"
  - "WISE J224006.68+224106.9"
  - "SDSS J224006.70+224107.1"
summary_rows:
  - label: Orbit
    value: "3.5433 hours (0.1476380 d)"
    dim: "Two humps per lap of 4 to 5% either way, at 3.4 µm about three quarters as high as in red light, one of them barely visible"
  - label: Second wave
    value: "0.49 s per lap faster in ZTF, 0.60 s in WISE"
    dim: "One wave per lap; it slides once around the orbit in roughly ten years, not quite steadily. Cause open"
  - label: Red dwarf
    value: "about 0.21 Sun masses, 0.24 Sun radii"
    dim: "From its infrared brightness; G = 18.3, about 800 light-years"
  - label: Room filled
    value: "about 75 to 85% (estimate)"
    dim: "Of the size at which its gas would spill over, for a companion of 0.6 Sun masses"
  - label: Companion
    value: "not seen; perhaps a cool, magnetic white dwarf"
    dim: "No spectrum exists"
viewer_data:
  export_pill: "J2240+2241: a red dwarf's 3.54-hour double hump in red light and at 3.4 µm"
  plot:
    mode: phase
    x_label: "Laps of the pair (one lap = 3.54 hours)"
    y_label: "Brightness change (%, bars: 1 standard error)"
    y_ref: 0
    series:
    - label: "ZTF, red light"
      color: '#d55e00'
      style: points
      points:
      - [0.025, 4.48, 0.83]
      - [0.075, 1.92, 0.55]
      - [0.125, 0.05, 0.67]
      - [0.175, -2.43, 0.69]
      - [0.225, -4.55, 0.71]
      - [0.275, -5.57, 0.50]
      - [0.325, -2.92, 0.75]
      - [0.375, 0.01, 0.86]
      - [0.425, 2.43, 0.64]
      - [0.475, 4.09, 0.65]
      - [0.525, 4.52, 0.70]
      - [0.575, 2.02, 0.82]
      - [0.625, 0.77, 0.91]
      - [0.675, -3.46, 0.52]
      - [0.725, -5.32, 0.73]
      - [0.775, -5.47, 0.47]
      - [0.825, -3.60, 0.70]
      - [0.875, -0.36, 0.71]
      - [0.925, 3.18, 0.50]
      - [0.975, 4.81, 0.62]
    - label: "WISE, 3.4 µm"
      color: '#7a3b9a'
      style: points
      points:
      - [0.050, 6.93, 1.73]
      - [0.150, 0.15, 1.69]
      - [0.250, -2.16, 2.17]
      - [0.350, -2.65, 2.54]
      - [0.450, -0.31, 1.51]
      - [0.550, -0.76, 1.25]
      - [0.650, 0.25, 2.24]
      - [0.750, -4.01, 1.55]
      - [0.850, -1.80, 1.39]
      - [0.950, 0.69, 2.12]
    - label: "Double hump fitted to the red light"
      color: '#999999'
      style: line
      points:
      - [0.000, 4.96]
      - [0.025, 4.71]
      - [0.050, 4.00]
      - [0.075, 2.90]
      - [0.100, 1.51]
      - [0.125, -0.02]
      - [0.150, -1.55]
      - [0.175, -2.93]
      - [0.200, -4.02]
      - [0.225, -4.72]
      - [0.250, -4.96]
      - [0.275, -4.71]
      - [0.300, -4.00]
      - [0.325, -2.90]
      - [0.350, -1.51]
      - [0.375, 0.02]
      - [0.400, 1.55]
      - [0.425, 2.93]
      - [0.450, 4.02]
      - [0.475, 4.72]
      - [0.500, 4.96]
      - [0.525, 4.71]
      - [0.550, 4.00]
      - [0.575, 2.90]
      - [0.600, 1.51]
      - [0.625, -0.02]
      - [0.650, -1.55]
      - [0.675, -2.93]
      - [0.700, -4.02]
      - [0.725, -4.72]
      - [0.750, -4.96]
      - [0.775, -4.71]
      - [0.800, -4.00]
      - [0.825, -2.90]
      - [0.850, -1.51]
      - [0.875, 0.02]
      - [0.900, 1.55]
      - [0.925, 2.93]
      - [0.950, 4.02]
      - [0.975, 4.72]
      - [1.000, 4.96]
reproduce:
  command: "python3 findings/code/j2240-2241-stretched-red-dwarf/verify.py"
  files:
    - path: findings/code/j2240-2241-stretched-red-dwarf/verify.py
      label: "Recomputes the quoted numbers from the tables here (standard library, seconds)"
    - path: findings/code/j2240-2241-stretched-red-dwarf/stretch_model.py
      label: "How much a star of given size is stretched by a companion (needs numpy)"
    - path: findings/code/j2240-2241-stretched-red-dwarf/light_curves.csv
      label: "ZTF and WISE measurements of the star"
    - path: findings/code/j2240-2241-stretched-red-dwarf/season_phase.csv
      label: "Size and timing of the once-per-lap wave, season by season"
    - path: findings/code/j2240-2241-stretched-red-dwarf/wise_comparison_stars.csv
      label: "WISE measurements of nine comparison stars"
    - path: findings/code/j2240-2241-stretched-red-dwarf/ztf_comparison_stars.csv
      label: "The same fit on ten comparison stars in ZTF (results only)"
    - path: findings/code/j2240-2241-stretched-red-dwarf/colours.csv
      label: "Brightness from the ultraviolet to 12 µm"
    - path: findings/code/j2240-2241-stretched-red-dwarf/ordinary_red_dwarfs.csv
      label: "Colours of ordinary red dwarfs of the same type"
    - path: findings/code/j2240-2241-stretched-red-dwarf/searches.json
      label: "Log of the catalogue and literature searches"
    - path: findings/code/j2240-2241-stretched-red-dwarf/README.md
      label: "Data, method, rival readings and limits in more detail"
  data_inputs: "ZTF light curves (SNAD ZTF database); AllWISE and NEOWISE single exposures (IRSA); Gaia DR4; SDSS; 2MASS; GALEX images (MAST); MoVeRS; unWISE"
credit:
  observed_by: "ZTF; NASA WISE and NEOWISE; ESA Gaia; SDSS; 2MASS; NASA GALEX"
  measured_by: "Josh Ludan, with AI agents (Claude), from public data"
  found_by: "Red dwarf with infrared excess: Theissen and West 2017. Half of the 3.54 hours is also listed in Gaia DR4. Orbit reading and second wave: Josh Ludan, with AI agents (Claude)"
data:
  survey: "ZTF; WISE; Gaia; SDSS; 2MASS; GALEX"
  release: "ZTF public data to October 2025 (SNAD database); AllWISE multi-epoch and NEOWISE-R to 2024; Gaia DR4; SDSS DR18; GALEX GR6/7"
  usage_rules: "Public data; credit the surveys, IRSA, MAST, the SNAD team and ESA/Gaia/DPAC"
known_check:
  date: "2026-12-23"
  sources: ["SIMBAD", "VSX (VizieR copy)", "VizieR", "Gaia DR4", "SDSS", "DESI DR1", "NASA ADS", "arXiv", "Zenodo", "Skydex"]
  result: "Known star: a red dwarf with extreme infrared excess in Theissen and West 2017 (AJ 153, 165), the only paper SIMBAD lists for it. ADS full text finds none of its names; the 13 papers citing the 2017 study show none about this star by title. Gaia DR4 lists half the period (its strongest frequency is 13.5466 per day, 1.77 hours) with the label solar-like, and 0.63 days in its rotation table; it does not call the star a binary. Not in VSX, the ZTF catalogue of periodic variables of 2020 (J/ApJS/249/18, tables 2 and 3), the ASAS-SN list II/366 or the ATLAS list of variable stars, and not among the magnetic white dwarf pairs found with ZTF (2025A&A...696A.242V). No spectrum in SDSS DR18 or DR19, DESI DR1 or LAMOST (DR4, DR5, DR7). Exact-phrase searches of Zenodo for seven names of the star return nothing. We found no earlier report of a 3.54-hour period, a stretched star or a companion. Not reached: the live VSX page, a search of all VizieR tables at once, later LAMOST releases, the full texts of the citing papers. Full log: findings/code/j2240-2241-stretched-red-dwarf/searches.json."
reported_to: "not yet"
---

## Plain-language summary

This faint red dwarf is known: Theissen and West (2017, AJ 153, 165) list it for its strong infrared glow, a possible sign of colliding planets. ZTF and WISE show a 3.54-hour rhythm, as if a close, unseen companion pulled the star into an egg, and a second wave slightly out of step.

## Introduction

An egg-shaped star shows its broad side twice per lap: two humps of light. Many red dwarfs circle white dwarfs this closely. In one, SDSS J030308.35+005444.1, an infrared glow first read as dust came from a magnetic white dwarf (Parsons et al. 2013, MNRAS 436, 241). Gaia DR4 already lists half the period.

## Methods

We fitted ZTF (2018-2025) and WISE (2010-2024) data band by band with two humps per lap in step with the orbit, plus one wave free to run fast or slow. None of 19 comparison stars clearly shows either.

## Results

**ZTF and WISE each find the rhythm in a blind search.** At 3.4 µm the double hump lags the red one by 0.032 ± 0.015 laps; one hump is barely visible.

| Percent of the light, either way from the mean | Two humps per lap | One wave per lap |
|---|---|---|
| Blue-green (ZTF g) | 4.2 ± 0.6 | 9.2 ± 0.6 |
| Red (ZTF r) | 5.0 ± 0.2 | 2.6 ± 0.2 |
| Near-infrared (ZTF i) | 4.1 ± 0.2 | 0.8 ± 0.2 |
| 3.4 µm (WISE) | 3.7 ± 0.7 | 5.5 ± 0.7 |
| 4.6 µm (WISE) | 1.3 ± 1.3 | 6.3 ± 1.3 |

**The second wave** gains 0.49 ± 0.03 seconds per lap in ZTF g and r and 0.60 ± 0.02 in WISE, sliding around in roughly ten years. The rates differ: no steady clock. Blue-green and infrared peak a third to half a lap apart. In g it shrank from 14% (2021) to 3% (2024).

**Odd colours.** In the near-ultraviolet (SDSS u) the star is about three times brighter than ordinary red dwarfs, at 4.6 µm 1.4 times, and at 12 µm about eight times, if all its own. The 4.6 µm light rose by 0.27 ± 0.03 mag from 2014-17 to 2019-21, then partly faded; comparison stars changed by at most 0.06.

## Discussion

**A stretched star fits best.** In red light the two humps are equal and steady for seven years; starspots would need equal, opposite patches that never drift. At 3.4 µm, stretching should keep about three quarters of the humps, spots a third; the measured 74 ± 14% fits but does not decide. Twin red dwarfs would show humps below 2%; a touching pair would be eight times brighter. Beside a typical white dwarf, seen roughly edge-on, the star fills 75 to 85% of its room (Roche lobe).

**The companion is probably a white dwarf, not proven.** The faint ultraviolet keeps a typical one below about 8,000 K, too cool to light up the red star. A neutron star is not excluded.

**The second wave's cause is open.** Drifting starspots would suit the uneven pace and size. But one patch would change all colours together, and dark spots strong enough at 3.4 µm would be stronger in red. A magnetic white dwarf turning almost in step, with a hot spot and an infrared glow from its field, could do it: our guess.

**The infrared excess stays unexplained.** Its 4.6 µm light comes from the star's position and partly follows the second wave, which points to the pair. At 12 µm the light sits 2.4 arcseconds off; a faint galaxy lies 7 arcseconds away. We cannot rule out dust.

Spectra would decide: a white dwarf should swing the red star by up to about 280 km/s, and a strong magnetic field would split lines.
