---
id: v2162-cyg-oxygen-glow
name: "V2162 Cygni (HD 204722), an oxygen glow around a Be star"
short_description: "NSNS and LAMOST independently detected an oxygen glow around V2162 Cygni, a star that looks too cool to light it."
claim: "NSNS pictures show gas glowing in the 5007 Å line of doubly ionised oxygen around the Be star V2162 Cygni, 5.3 ± 0.7 rayleighs bright at 2 to 3 arcmin and centred within 0.7 arcmin of the star; LAMOST spectra independently show the same line there, at 3.6 to 4.4 sigma within 5 arcmin. Ultraviolet and visible brightness point to a star of 25,000 K or cooler, which gives off too few photons above 35 eV to light the gas: at least 40 times too few at one even temperature, still 5 to 8 times too few if it spins near break-up and has hot poles; a hidden hot companion is a candidate explanation."
claim_type: measurement
kind: emission-nebula
uat:
  - Be stars
  - Emission nebulae
  - Photoionization
moving: false
discoverer: "Josh Ludan (@JMRLudan), with AI agents (Claude)"
discovered_date: "2026-12-23"
viewer: data-plot
images:
  cutout: null
  fov_arcsec: 900
  survey: dss2
  figure: "findings/assets/v2162-cyg-oxygen-glow/figure.webp"
  figure_caption: "Left: oxygen line brightness against distance from V2162 Cygni. NSNS as published; LAMOST from its 90-minute plate, put on the same scale with one factor from the hydrogen line; the 30-minute plate shows no clear line and is not plotted. Right: mean LAMOST spectra near the star and farther out, starlight removed."
coords:
  ra_deg: 322.311852
  dec_deg: 44.338127
  epoch_mjd: null
identifiers:
  - "V2162 Cyg"
  - "HD 204722"
  - "HIP 106079"
  - "Gaia DR4 1970997845483167232"
  - "Gaia DR3 1970997845483167232"
  - "BD+43 3941"
  - "MWC 370"
  - "ALS 11869"
  - "LS III +44 45"
  - "SAO 50930"
  - "PPM 61546"
  - "TYC 3194-1796-1"
  - "TIC 240258004"
  - "2MASS J21291483+4420173"
  - "WISEA J212914.84+442017.2"
  - "IRAS 21273+4407"
  - "AKARI-FIS-V1 J2129147+442027"
summary_rows:
  - label: NSNS
    value: "5.3 ± 0.7 rayleighs"
    dim: "Oxygen 5007 Å, 2 to 3 arcmin from the star. Median of 70 similar stars: 0.1"
  - label: LAMOST
    value: "3.6 to 4.4 sigma within 5 arcmin"
    dim: "Same line in spectra of background stars. Best of 20 random positions: 2.5 and 2.1"
  - label: Size
    value: "3.3 arcmin, 0.73 pc"
    dim: "Radius at half brightness, at 759 pc"
  - label: Star
    value: "25,000 K or cooler"
    dim: "Photons above 35 eV: at least 40 times too few, or 5 to 8 times with hot poles near break-up. Gaia DR4 lists 33,281 K instead"
  - label: Cause
    value: "open"
    dim: "Candidates: hidden hot companion, shock, afterglow of a faded lamp, chance alignment, another star"
viewer_data:
  export_pill: "V2162 Cygni: an oxygen glow around a star that looks too cool, from NSNS and LAMOST"
  plot:
    mode: timeseries
    title: "Oxygen line brightness around V2162 Cygni"
    x_label: "Distance from the star (arcmin)"
    y_label: "Brightness at 5007 angstrom (rayleighs)"
    x_min: 0
    x_max: 35
    y_min: -1
    y_max: 10
    legend_pos: top-right
    series:
      - label: "NSNS pictures, as published"
        color: "#257de0"
        style: points
        points: [[1.65, 6.83, 0.83], [2.50, 5.28, 0.67], [3.50, 2.95, 0.51], [4.50, 2.04, 0.24], [5.50, 1.71, 0.14], [6.50, 1.27, 0.17], [7.50, 0.92, 0.16], [8.50, 0.66, 0.12], [9.50, 0.32, 0.10], [11.00, 0.22, 0.06], [13.00, 0.11, 0.05], [15.00, 0.08, 0.06], [17.00, 0.05, 0.06], [20.00, 0.03, 0.06], [24.00, 0.01, 0.07], [28.00, -0.01, 0.08], [32.50, 0.04, 0.09]]
      - label: "LAMOST spectra, 90-minute plate"
        color: "#f47230"
        style: points
        points: [[0.77, 8.24, 1.27], [2.62, 4.15, 0.84], [5.50, 3.22, 0.70], [8.50, 1.93, 0.74], [12.00, 0.96, 0.43], [17.00, 0.18, 0.28], [23.50, -0.01, 0.21], [31.00, -0.10, 0.21]]
reproduce:
  command: "python3 findings/code/v2162-cyg-oxygen-glow/verify.py"
  files:
    - path: findings/code/v2162-cyg-oxygen-glow/verify.py
      label: "Recomputes every quoted number from the tables here (standard library, seconds)"
    - path: findings/code/v2162-cyg-oxygen-glow/nsns_rings.csv
      label: "NSNS brightness in rings and sectors, three lines"
    - path: findings/code/v2162-cyg-oxygen-glow/centre_resamples.csv
      label: "Centre of the glow, 400 resamples"
    - path: findings/code/v2162-cyg-oxygen-glow/b_star_controls.csv
      label: "The same rings around 70 similar B stars"
    - path: findings/code/v2162-cyg-oxygen-glow/lamost_fibres.csv
      label: "Line fluxes of 761 LAMOST spectra"
    - path: findings/code/v2162-cyg-oxygen-glow/lamost_test_positions.csv
      label: "Random positions used as controls"
    - path: findings/code/v2162-cyg-oxygen-glow/lamost_stack.csv
      label: "Mean LAMOST spectra, inside and outside"
    - path: findings/code/v2162-cyg-oxygen-glow/sdssv_fibres.csv
      label: "Oxygen line in 190 SDSS-V spectra"
    - path: findings/code/v2162-cyg-oxygen-glow/star_photometry.csv
      label: "Ultraviolet and UBV brightness of the star"
    - path: findings/code/v2162-cyg-oxygen-glow/star_models.csv
      label: "Model atmospheres in the same bands, and their light above 35 eV"
    - path: findings/code/v2162-cyg-oxygen-glow/sulphur_hydrogen.csv
      label: "Sulphur and hydrogen by region"
    - path: findings/code/v2162-cyg-oxygen-glow/results.json
      label: "Quoted numbers"
    - path: findings/code/v2162-cyg-oxygen-glow/searches.json
      label: "Log of the catalogue and literature searches"
    - path: findings/code/v2162-cyg-oxygen-glow/README.md
      label: "Data, method and limits in more detail"
  data_inputs: "NSNS DR0.2 linear maps (simg.de/nebulae3/dr0_2); LAMOST DR12 v2.0 low-resolution spectra of 2014-10-18, spectrographs 11 and 16; SDSS DR20 BOSS spectra, field 102473; Gaia DR4; VizieR II/59B, II/97, II/168"
credit:
  observed_by: "Northern Sky Narrowband Survey (S. Ziegenbalg); LAMOST; SDSS-V"
  measured_by: "Josh Ludan, with AI agents (Claude), from public data"
  found_by: "Josh Ludan, with AI agents (Claude). Earlier public photographs that show the glow: Jan Scheers, Reggie Jones, Brian Diaz, Jack OnJazz, Rafał Szwejkowski (AstroBin)"
data:
  survey: "NSNS; LAMOST; SDSS-V; Gaia"
  release: "NSNS DR0.2; LAMOST DR12 v2.0; SDSS DR20; Gaia DR4"
  usage_rules: "NSNS pictures are CC BY-NC-SA 4.0 (S. Ziegenbalg) and the AstroBin photographs all rights reserved: linked, not copied. Only our own measurements are included. Credit LAMOST, SDSS and ESA/Gaia/DPAC"
known_check:
  date: "2026-12-23"
  sources: ["SIMBAD", "HASH (VizieR copy)", "nebula and H II region lists", "NSNS author's lists", "NASA ADS", "arXiv", "AstroBin", "web search", "Zenodo", "DataCite", "GitHub", "MAST", "CADC", "ESO", "Keck", "Gemini", "Skydex"]
  result: "No report that recognises the oxygen glow was found. Already public: the star's infrared dust cloud (list of arXiv 2611.36509), the suspicion of a hot companion (2024ApJ...962...70K), and at least five AstroBin photographs that show the glow (qbifkv, bt8hbx, 9res3b, 0765gz, wsnb0p); no caption or comment under them identifies it, though one comment praises a 'lower swirl' there. SIMBAD lists the star as a Be star and no nebula within 10 arcmin. The Dominion Astrophysical Observatory holds 285 spectra of the star from 2014 to 2026; no paper using them for it was found. Not reached: SIMBAD's reference list; the live HASH site; forums beyond web search; GitHub code search; NOIRLab's own archive; the MDW survey and DWB list; the AIP-NP list of machine-found nebulae (2026sf2a.conf..371D); closed Zenodo record 25466880 (117 planetary nebula candidates from SPHEREx); AstroBin images without coordinates. Full log: findings/code/v2162-cyg-oxygen-glow/searches.json."
reported_to: "not yet"
---

## Plain-language summary

Oxygen gas glows around V2162 Cygni, a blue star about 2,500 light-years away. Lighting it takes more energetic ultraviolet than such a star should give off, so something unseen may be helping, perhaps a hot companion.

## Introduction

V2162 Cyg (HD 204722) is a Be star, a fast-spinning B star with a gas disk. Klement et al. (2024, ApJ 962, 70) suspected a hot companion from moving helium lines; one CHARA snapshot showed none. Its infrared dust cloud is already listed (arXiv:2611.36509).

The oxygen glow is visible in at least five public photographs of the nearby Clamshell Nebula since August 2022 (AstroBin [qbifkv](https://app.astrobin.com/i/qbifkv), [bt8hbx](https://app.astrobin.com/i/bt8hbx), [9res3b](https://app.astrobin.com/i/9res3b), [0765gz](https://app.astrobin.com/i/0765gz), [wsnb0p](https://app.astrobin.com/i/wsnb0p)). We found no report that recognises it. NSNS also shows a similar case, a nebula around a Sun-like star in Aquila (arXiv:2612.34184).

## Methods

We measured the 5007 Å oxygen line in [NSNS pictures](https://simg.de/nebulae3/dr0_2/) (Ziegenbalg 2025, RNAAS 9, 227) and, after removing starlight, in 761 LAMOST spectra of other stars nearby. Controls are 70 similar B stars in NSNS and random positions in LAMOST.

## Results

**NSNS shows a glow centred on the star.** It has 5.3 ± 0.7 rayleighs at 2 to 3 arcmin (the scale is good to 30%); the control stars have a median of 0.1.

**LAMOST independently shows the line.** It stands out at 4.4 sigma within 5 arcmin (3.6 with a second way of removing starlight); the best of 20 random positions reaches 2.1 (2.5). In another test, 0.3% of random positions do as well.

One SDSS-V fibre supports this at 5 sigma. It reads 7.0 ± 1.4 rayleighs where NSNS shows 2.2, but its scale for diffuse light is uncertain by a factor of 2 to 3; other star fibres that night suggest roughly 3.

**The star looks too cool.** Its ultraviolet and visible brightness point to 25,000 K or cooler (best fit near 19,000 K). Even at 25,000 K, taken as one even temperature, it emits at least 40 times too few photons above 35 eV.

| Quantity | Value |
|---|---|
| Distance (Gaia DR4) | 759 ± 6 pc |
| Radius at half brightness | 3.3 arcmin, 0.73 pc |
| 5007 Å power within 12 arcmin, without dust correction | 1.0 × 10³³ erg/s, ± 30% |
| LAMOST within 5 arcmin, 90-minute plate | 246 ± 33 units |
| LAMOST within 5 arcmin, 30-minute plate | 54 ± 44 units, 140 to 170 expected |
| Sulphur to hydrogen, [S II]/Hα, in the glow | 0.23 |
| The same at the eastern rim, 13 to 18 arcmin | 0.42 to 0.54 |

## Discussion

A hidden hot companion is only a candidate. A simple, model-dependent estimate asks for about 38,000 K or more. Doubts:

- **Temperature.** Gaia DR4 lists 33,281 K, at which the star could light the oxygen itself. We don't adopt it: it rests on visible light, where heat and dust look alike, the 12-band fit is much worse there (chi-square 91 against 23 at 19,000 K), and the spectral type is B1.5. Still, so fast a spinner has hotter poles, which could narrow the gap to 5 to 8 times near break-up; above about 28,000 K it closes.
- **LAMOST's bright-star plate.** The 30-minute plate shows no clear line and falls about 2 sigma short.
- **Other causes.** The sulphur ratio at the eastern rim reaches the range of shocked gas. The gas could still be glowing after its lamp faded, as in an old planetary nebula. The glow could also be a chance alignment with the surrounding hydrogen nebula, or lit by another star; the blue one 2.4 arcmin away lies off centre and far behind, at 1,979 pc.

A far-ultraviolet Hubble spectrum could settle it: a hot companion adds narrow N V, C IV and He II lines. The Dominion Astrophysical Observatory's 261 public spectra may already reveal an orbit.
