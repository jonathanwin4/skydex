---
id: four-white-dwarfs-moving-companion-lines
name: "Four white dwarfs whose small, baked companions show moving emission lines"
batch_count: 4
short_description: "SDSS and DESI independently detected the hydrogen glow of small companions baked by four white dwarfs."
claim: "SDSS and DESI each detect the hydrogen glow of a heated companion in four white dwarfs; in calcium it swings by 200 to 230 km/s either way, in step with ZTF's brightness rhythm (2.26 to 4.42 hours). In J0835+3155 each survey follows the swing alone; in LB 567 and J1541+1209 SDSS shows it and DESI independently confirms the speed; Ton 57's orbit needs both. The companions weigh 0.02 to 0.27 suns (95 per cent), stars or brown dwarfs. The periods were known; we found no earlier report of these orbits."
claim_type: measurement
kind: white dwarfs with heated close companions
uat:
  - White dwarf stars
  - Close binary stars
  - Spectroscopic binary stars
moving: false
discoverer: "Josh Ludan (@JMRLudan), with AI agents (Claude)"
discovered_date: "2026-12-24"
viewer: figure
images:
  cutout: null
  fov_arcsec: 60
  survey: ps1
  figure: "findings/assets/four-white-dwarfs-moving-companion-lines/figure.webp"
  figure_caption: "Top: extra hydrogen light of J0835+3155 after the white dwarf's own line is taken out, ordered by the lap; ticks mark the speed expected from the orbit. Bottom: speeds from single SDSS (circles) and DESI (diamonds) spectra wherever the line is clearly seen, filled for hydrogen and open for calcium. Sideways bars show the error of the clock. At 0 the heated side faces us."
coords:
  ra_deg: 128.882038
  dec_deg: 31.917576
  epoch_mjd: null
identifiers:
  - "GALEX J083531.7+315503"
  - "WD 0832+320"
  - "SDSS J083531.68+315503.3"
  - "WDJ083531.69+315503.31"
  - "TIC 801471883"
  - "Gaia DR4 709815329316284928"
  - "Gaia DR3 709815329316284928"
  - "LB 567"
  - "PG 1004+008"
  - "CSS_J100645.6+003205"
  - "SDSS J100645.76+003204.5"
  - "WDJ100645.76+003204.48"
  - "2MASS J10064572+0032050"
  - "TIC 344927121"
  - "Gaia DR4 3834895969825628800"
  - "Gaia DR3 3834895969825628800"
  - "SDSS J154119.84+120914.6"
  - "WDJ154119.84+120914.79"
  - "TIC 1100582330"
  - "Gaia DR4 1190316479183748992"
  - "Gaia DR3 1190316479183748992"
  - "Ton 57"
  - "WD 1105+321"
  - "CSO 74"
  - "GALEX J110834.0+315352"
  - "SDSS J110834.01+315352.4"
  - "WDJ110834.03+315352.43"
  - "TIC 900086743"
  - "Gaia DR4 757803896562843392"
  - "Gaia DR3 757803896562843392"
summary_rows:
  - label: J0835+3155
    value: "SDSS and DESI each follow the moving glow"
    dim: "8 SDSS spectra (2003, 2020), 13 from DESI (2021); one lap 4.4240 hours; WD 0832+320"
  - label: LB 567
    value: "SDSS sees both halves of the swing; DESI confirms two speeds"
    dim: "7 SDSS spectra (2011, 2022), 2 from DESI (2021); one lap 2.5342 hours; PG 1004+008"
  - label: J1541+1209
    value: "SDSS follows it for over an hour; DESI confirms one speed"
    dim: "5 SDSS spectra (2011), 1 from DESI (2022); one lap 2.7366 hours"
  - label: Ton 57
    value: "SDSS sees the approach, DESI the turn at full light"
    dim: "4 SDSS spectra (2019), 1 from DESI (2022); one lap 2.2645 hours"
  - label: Companions
    value: "0.02 to 0.27 suns (95 per cent)"
    dim: "0.06 to 0.20 in the three brighter stars; the border between star and brown dwarf is near 0.075"
viewer_data:
  export_pill: "Four heated companions and their moving glow, from SDSS, DESI and ZTF"
reproduce:
  command: "python3 findings/code/four-white-dwarfs-moving-companion-lines/verify.py"
  files:
    - path: findings/code/four-white-dwarfs-moving-companion-lines/verify.py
      label: "Recomputes the quoted numbers from the tables here (standard library, seconds)"
    - path: findings/code/four-white-dwarfs-moving-companion-lines/stars.csv
      label: "The four stars: positions, clocks, swings, white dwarf masses"
    - path: findings/code/four-white-dwarfs-moving-companion-lines/exposures.csv
      label: "Line speeds and strengths for 41 single spectra"
    - path: findings/code/four-white-dwarfs-moving-companion-lines/calcium.csv
      label: "The spectra around the three calcium lines"
    - path: findings/code/four-white-dwarfs-moving-companion-lines/halpha_j0835.csv
      label: "Extra hydrogen light of J0835+3155, spectrum by spectrum"
    - path: findings/code/four-white-dwarfs-moving-companion-lines/planted.csv
      label: "Lines planted at known speeds and what came back"
    - path: findings/code/four-white-dwarfs-moving-companion-lines/controls.csv
      label: "Calcium in J1611+4017 and in four white dwarfs without companions"
    - path: findings/code/four-white-dwarfs-moving-companion-lines/light_curves.csv
      label: "ZTF brightness in twelve steps of the lap"
    - path: findings/code/four-white-dwarfs-moving-companion-lines/searches.json
      label: "Log of the catalogue and literature searches"
    - path: findings/code/four-white-dwarfs-moving-companion-lines/README.md
      label: "Data, method, limits and acknowledgements in more detail"
  data_inputs: "SDSS DR20 and DESI DR1 spectra; ZTF light curves (IRSA); Gaia DR4"
credit:
  observed_by: "Sloan Digital Sky Survey; Dark Energy Spectroscopic Instrument; Zwicky Transient Facility; ESA Gaia"
  measured_by: "Josh Ludan, with AI agents (Claude), from public data"
  found_by: "Periods: Swan et al. 2026 (J0835+3155), Chen et al. 2020 (Ton 57; suspected for LB 567 and J1541+1209), Li & Zhang 2024 (LB 567, J1541+1209). Emission lines, not their motion: Li & Zhang 2024 (LB 567, J1541+1209). J0835+3155 as a candidate pair: Ren et al. 2018. Moving lines and orbits: Josh Ludan, with AI agents (Claude)"
data:
  survey: "SDSS; DESI; ZTF; Gaia"
  release: "SDSS DR20; DESI DR1; public ZTF data releases to October 2025; Gaia DR4"
  usage_rules: "Credit SDSS, DESI (CC BY 4.0), ZTF, IRSA and ESA/Gaia/DPAC. Acknowledgements are in the README"
known_check:
  date: "2026-12-23"
  sources: ["VizieR (by position)", "arXiv 2407.13525 and 2609.04314 (full text and tables)", "Zenodo (exact names and three data sets)", "web search", "Skydex (by position)"]
  result: "All four periods were known (2020ApJS..249...18C, arXiv 2407.13525, arXiv 2609.04314, 10.5281/zenodo.23784474). arXiv 2404.02201 (Steen et al. 2024) already lists LB 567 as a likely binary, with about 2.536 hours from Gaia, ZTF and TESS. arXiv 2407.13525 lists LB 567 and J1541+1209 as close pairs with hydrogen emission; it gives J1541+1209 one emission speed (-183 km/s, from a summed SDSS spectrum) and a companion of about 0.08 suns (from infrared light), and leaves halved periods such as that of LB 567 to be confirmed by velocities. arXiv 2609.04314 lists J0835+3155 as a white dwarf with a red dwarf and a reflection effect, and classes the other three partly as such pairs. 2018MNRAS.477.4641R gives J0835+3155 one hydrogen speed, from the SDSS spectrum of 2003. arXiv 2407.05214 measures 2.736 hours for J1541+1209 with TESS and takes it for the rotation of a likely single white dwarf. We found no earlier report of a moving line or an orbit in any of the four. In Skydex, LB 567, J1541+1209 and Ton 57 are rows in the data of white-dwarf-periodic-candidates-gaia-dr4-ztf-tess. NASA ADS full text (23 December 2026): no earlier report of this result under any of their names. Full log: findings/code/four-white-dwarfs-moving-companion-lines/searches.json."
reported_to: "not yet"
---

## Plain-language summary

Four white dwarfs were known to brighten once every 2.3 to 4.4 hours (Chen et al. 2020, ApJS 249, 18; Li & Zhang 2024, arXiv 2407.13525; Swan et al. 2026, arXiv 2609.04314). Public spectra show why: each has a small companion whose near side, baked by the white dwarf, glows in hydrogen and calcium. That glow races towards us and away again once per lap.

## Introduction

Such pairs are survivors. The white dwarf was once a giant that swallowed its companion, which spiralled inwards and came out in a tight orbit. How light a companion can survive this is an open question, and weighing it takes moving lines. Emission without motion was already noted in LB 567 and J1541+1209 by Li & Zhang, who put the latter's companion at about 0.08 suns from its infrared light. J0835+3155 was listed as a candidate pair with a red dwarf (Ren et al. 2018, MNRAS 477, 4641).

## Methods

ZTF gives each star a clock. We placed 41 single SDSS and DESI spectra on it and measured hydrogen and calcium separately. Lines planted at known speeds come back within about 10 km/s. As a control, a pair with a published orbit, J1611+4017 (Myung 2026, doi 10.5281/zenodo.24720702), gives 210 km/s against 230 ± 7, and four white dwarfs without known companions show no such line.

## Results

**The glow keeps ZTF's time.** It recedes before maximum light, stands still near maximum and approaches afterwards, as a heated near side must (in Ton 57 only the last two were observed). A line at rest or one moving the other way fits far worse. With a random clock for each observing run, calcium fits as well in about 5 of 1,000 tries for Ton 57 and at most 1 of 1,000 for the others. We searched 359 white dwarfs, about 90 with a clear line, so less than one such chance match is expected.

**One lap is one brightness cycle.** LB 567 was first listed with twice the period; that fits the moving lines far worse. That of J1541+1209 had been read as a single star's spin (arXiv 2407.05214).

**It fades on the dark side.** In the three stars with spectra there, hydrogen drops from 4 to 6 Å to a tenth of that or to nothing.

| Star | Spectra, SDSS / DESI | Glow, calcium / hydrogen (km/s) | White dwarf (km/s) | Companion (suns) |
|---|---|---|---|---|
| J0835+3155 | 8 / 13 | 220 / 205 | 55 ± 25 | 0.13 (0.02 to 0.27) |
| LB 567 | 7 / 2 | 220 / 218 | 65 ± 14 | 0.10 (0.06 to 0.16) |
| J1541+1209 | 5 / 1 | 200 / 210 | 55 ± 12 | 0.10 (0.06 to 0.16) |
| Ton 57 | 4 / 1 | 230 / 223 | 85 ± 20 | 0.13 (0.07 to 0.20) |

Speeds are half swings; those of the glow are good to about 20 km/s, as the control pair shows. The masses (with 95 per cent ranges) allow for the near side moving more slowly than the companion's centre.

## Discussion

- **Star or brown dwarf?** Open for all four; the border is near 0.075 suns. Each mass is the white dwarf's mass times the ratio of the two speeds, so the orbit's unknown tilt drops out, but it hangs on the white dwarf's small swing (in J0835+3155 only about twice its error) and on its modelled mass. For J0835+3155 we take 0.58 ± 0.10 suns; published values run from 0.35 to 0.69, but the lowest does not fit its distance from Gaia.
- **Other explanations.** A second white dwarf would not glow in calcium, and an unheated active star would glow on its dark side too.

An infrared spectrum of LB 567, the brightest, taken while the dark side faces us, would show which.
