---
id: five-hot-stars-oxygen-glows
name: "Five very hot stars in faint oxygen glows (PG 0046+078 and four more)"
batch_count: 5
short_description: "NSNS and DESI/SDSS independently detected faint oxygen glows at five very hot stars, one of them off centre."
claim: "NSNS pictures show faint glows of doubly ionised oxygen, 14 to 19 arcmin wide, at five very hot stars: PG 0046+078, WDJ0809+1924, PG 1629+081, TON 353 and HS 0615+6535; public DESI and SDSS spectra of other targets in the same patches of sky independently show the 5007 Å line at 6.6 to 11.3 sigma, from both surveys at three stars and from DESI alone at the other two, while none of 41 empty positions exceeds 2.7. Whether each star lights its gas is open: TON 353 sits 4.5 arcmin off centre, and about one chance match like it is expected."
claim_type: measurement
kind: emission-nebula
uat:
  - White dwarf stars
  - Subdwarf stars
  - Emission nebulae
  - Photoionization
moving: false
discoverer: "Josh Ludan (@JMRLudan), with AI agents (Claude)"
discovered_date: "2026-12-23"
viewer: figure
images:
  cutout: null
  fov_arcsec: 1200
  survey: dss2
  figure: "findings/assets/five-hot-stars-oxygen-glows/figure.webp"
  figure_caption: "Blue: mean spectrum near each star minus the sky 22 to 60 arcmin away, divided by its noise. Grey: the same for 41 empty positions. Dotted: the oxygen lines at 4959 and 5007 Å. The sigma values come from the line fits. TON 353 sits 4.5 arcmin from the centre of its glow."
coords:
  ra_deg: 12.157895
  dec_deg: 8.045706
  epoch_mjd: null
identifiers:
  - "PG 0046+078"
  - "WDJ004837.88+080244.86"
  - "WD 0046+077"
  - "Gaia DR4 2557632997336214016"
  - "Gaia DR3 2557632997336214016"
  - "TIC 293394054"
  - "SDSS J004837.89+080244.7"
  - "2MASS J00483789+0802447"
  - "WISEA J004837.88+080244.8"
  - "HASH 22310"
  - "WDJ080921.89+192400.14"
  - "GALEX J080921.8+192401"
  - "Gaia DR4 669487686647270784"
  - "Gaia DR3 669487686647270784"
  - "TIC 801012036"
  - "SDSS J080921.89+192400.0"
  - "PG 1629+081"
  - "GALEX J163201.4+075940"
  - "Gaia DR4 4440145853560129408"
  - "Gaia DR3 4440145853560129408"
  - "TIC 291137875"
  - "TYC 960-1373-1"
  - "SDSS J163201.36+075940.0"
  - "2MASS J16320128+0759387"
  - "WISEA J163201.28+075938.8"
  - "TON 353"
  - "PG 0846+249"
  - "WD 0846+249"
  - "WDJ084905.88+244507.93"
  - "Gaia DR4 690742208485115520"
  - "Gaia DR3 690742208485115520"
  - "TIC 801287422"
  - "SDSS J084905.88+244507.8"
  - "WISEA J084905.88+244509.4"
  - "HASH 22364"
  - "HS 0615+6535"
  - "WD 0615+655"
  - "WDJ062030.12+653421.19"
  - "Gaia DR4 1104547326608944384"
  - "Gaia DR3 1104547326608944384"
  - "TIC 705058480"
  - "SDSS J062030.10+653421.3"
  - "WISEA J062030.08+653422.5"
  - "HASH 18038"
  - "HASH 22349"
summary_rows:
  - label: NSNS
    value: "five glows, 14 to 19 arcmin wide"
    dim: "Oxygen 5007 Å, 0.25 to 0.55 rayleighs within 6 arcmin of the star, good to a factor of 2"
  - label: DESI and SDSS
    value: "6.6 to 11.3 sigma"
    dim: "Same line in spectra near each star. Best of 41 empty positions: 2.7"
  - label: Seen by both
    value: "three of five"
    dim: "PG 0046+078, WDJ0809+1924, TON 353. DESI only: PG 1629+081, HS 0615+6535"
  - label: Off centre
    value: "TON 353"
    dim: "4.5 arcmin. About one chance match like it is expected"
  - label: Origin
    value: "open"
    dim: "Old planetary nebula, ordinary gas lit by the star, or gas that only lies in the same direction"
viewer_data:
  export_pill: "Five very hot stars in faint oxygen glows, from NSNS, DESI and SDSS"
reproduce:
  command: "python3 findings/code/five-hot-stars-oxygen-glows/verify.py"
  files:
    - path: findings/code/five-hot-stars-oxygen-glows/verify.py
      label: "Recomputes the quoted numbers from the tables here (standard library, seconds)"
    - path: findings/code/five-hot-stars-oxygen-glows/stars.csv
      label: "The five stars and PG 0834+501 (not counted): positions, types, published temperatures, distances"
    - path: findings/code/five-hot-stars-oxygen-glows/picture.csv
      label: "Brightness, centre and width of each glow, measured in NSNS"
    - path: findings/code/five-hot-stars-oxygen-glows/picture_rings.csv
      label: "Oxygen and hydrogen brightness in rings around each star"
    - path: findings/code/five-hot-stars-oxygen-glows/spectra_glows.csv
      label: "Oxygen line in each spectrum near the same stars and two known nebulae"
    - path: findings/code/five-hot-stars-oxygen-glows/spectra_no_line.csv
      label: "The same at three glows whose spectra show no line"
    - path: findings/code/five-hot-stars-oxygen-glows/no_line.csv
      label: "What the pictures predict at those three"
    - path: findings/code/five-hot-stars-oxygen-glows/spectra_empty_1.csv
      label: "The same at 8 empty positions chosen without looking at the picture"
    - path: findings/code/five-hot-stars-oxygen-glows/spectra_empty_2.csv
      label: "The same at 33 empty positions that show no glow in the picture"
    - path: findings/code/five-hot-stars-oxygen-glows/control_wavelengths.csv
      label: "The same measurement at wavelengths without a line, which sets the errors"
    - path: findings/code/five-hot-stars-oxygen-glows/lamost.csv
      label: "What LAMOST spectra show at four of the stars and four other glows (not used)"
    - path: findings/code/five-hot-stars-oxygen-glows/lines_by_instrument.csv
      label: "Oxygen, hydrogen and nitrogen lines by position and instrument"
    - path: findings/code/five-hot-stars-oxygen-glows/mean_spectra.csv
      label: "Mean spectra shown in the figure"
    - path: findings/code/five-hot-stars-oxygen-glows/gas_speed.csv
      label: "Speed of the gas by instrument"
    - path: findings/code/five-hot-stars-oxygen-glows/regions.csv
      label: "Positions and radii used"
    - path: findings/code/five-hot-stars-oxygen-glows/search_scores.csv
      label: "Brightness scores of the searched stars and random spots"
    - path: findings/code/five-hot-stars-oxygen-glows/random_fields.csv
      label: "How much of 54 random fields is as bright as each glow"
    - path: findings/code/five-hot-stars-oxygen-glows/results.json
      label: "Quoted numbers"
    - path: findings/code/five-hot-stars-oxygen-glows/searches.json
      label: "Log of the catalogue and literature searches"
    - path: findings/code/five-hot-stars-oxygen-glows/README.md
      label: "Data, method, limits and acknowledgements in more detail"
  data_inputs: "NSNS DR0.2 linear maps (simg.de/nebulae3/dr0_2); DESI DR1 spectra; SDSS DR17 and DR20 spectra (SDSS, BOSS, SDSS-V); Gaia DR4"
credit:
  observed_by: "Northern Sky Narrowband Survey (S. Ziegenbalg); DESI; SDSS"
  measured_by: "Josh Ludan, with AI agents (Claude), from public data"
  found_by: "Josh Ludan, with AI agents (Claude). Three of the stars were already listed as 'new candidate' in the HASH planetary nebula database (22310, 22349, 22364). Nick Fritz's public photograph of June 2026 shows the hydrogen filament at HS 0615+6535 (AstroBin u0u6b0)"
data:
  survey: "NSNS; DESI; SDSS; Gaia"
  release: "NSNS DR0.2; DESI DR1; SDSS DR17 and DR20; Gaia DR4"
  usage_rules: "NSNS pictures are CC BY-NC-SA 4.0 (S. Ziegenbalg): linked, not copied. Only our own measurements are included. DESI DR1 is CC BY 4.0. The DESI, SDSS and LAMOST acknowledgements are in the README. Credit ESA/Gaia/DPAC"
known_check:
  date: "2026-12-23"
  sources: ["SIMBAD", "HASH (VizieR copy)", "planetarynebulae.net", "NSNS author's lists", "15 nebula catalogues", "NASA ADS", "arXiv", "AstroBin", "web search", "Zenodo", "DataCite", "GitHub", "MAST", "CADC", "ESO", "Skydex"]
  result: "We found no earlier report of oxygen light at any of the five stars. HASH lists PG 0046+078 (22310), HS 0615+6535 (22349, also 18038 as a white dwarf) and TON 353 (22364) as 'new candidate'; the rows cite Table 2.4 of a 2008 thesis, a list of stars searched for hydrogen light, which says 'no' for PG 0046+078 and does not print the other two. PG 0834+501, not counted here, has such a row too (22361). Hydrogen-light searches in the 1990s saw no nebula at PG 0046+078 and HS 0615+6535. The hydrogen filament at HS 0615+6535 is visible in AstroBin u0u6b0. Other groups search the same survey for nebulae: the OPR list (numbered to at least 135, five numbers found in public), the JAM list (arXiv:2604.20280) and the AIP-NP project (2026sf2a.conf..371D); their unpublished candidates may include some of these. Not reached: the live HASH site; those unpublished lists; the position withheld in AstroBin forum topic 222061 (a shell 20 to 30 arcmin wide with a very blue star near its centre); the files of closed Zenodo record 25466880 (117 planetary nebula candidates, 116 of them already catalogued); the DWB list; SNRcat; most of the 3,524 recent papers on supernova remnants; GitHub code search. Full log: findings/code/five-hot-stars-oxygen-glows/searches.json."
reported_to: "not yet"
---

## Plain-language summary

Five very hot stars sit in faint clouds of glowing oxygen, one well off centre. Some may be the last trace of gas a dying star threw off; others may be ordinary gas between the stars, lit up in passing or just lying in the same direction.

## Introduction

Four are white dwarfs, one a hot subdwarf. Such stars can sit in old planetary nebulae (candidates in arXiv:2604.20280) or light up ordinary gas they pass (arXiv:2607.12850).

The planetary nebula database HASH lists three as "new candidate". Searches in hydrogen light saw no nebula at PG 0046+078 and HS 0615+6535 (Werner et al. 1997, A&A 327, 721).

## Methods

We measured the 5007 Å oxygen light around 1,163 hot stars and 31 close pairs in [NSNS pictures](https://simg.de/nebulae3/dr0_2/) (Ziegenbalg 2025, RNAAS 9, 227). Near 20 stars in glows we averaged public DESI and SDSS spectra of other targets (within 7 to 9 arcmin for these five) and subtracted those 22 to 60 arcmin away.

Nine show the line: these five, PG 0834+501 and three already listed by others. Eight have too few or too noisy spectra. Three (WDJ0228+1520, WDJ1705+2120, WDJ1739+3708) show none, though the pictures predict it. LAMOST spectra near four of the five show no clear line, but nearly all are of stars and of two known nebulae they show only the brighter, at 3.3 sigma, so we don't use them.

We did the same at 41 empty positions. Only eight were chosen without looking at the picture; the others show no glow there, a weaker test.

## Results

**NSNS shows five glows,** 14 to 19 arcmin (1 to 5 parsecs) wide.

**The spectra independently show the same line** at 6.6 to 11.3 sigma. Empty positions reach at most 2.7, the blind ones 1.0. The fainter 4959 Å line is clear only in PG 0046+078 and in all five together (5.9 sigma, 0.96 ± 0.16 of the expected strength).

| Star | RA, Dec (°) | Temperature (K) | Mean glow within 6′ (rayleighs, good to a factor of 2) | Star to glow centre | 5007 Å line | Seen by | Link to the star |
|---|---|---|---|---|---|---|---|
| PG 0046+078 | 12.1579, +8.0457 | 73,000 | 0.38 | 1.8′ | 11.3σ | DESI 10.5σ, SDSS 5.5σ | strong |
| WDJ0809+1924 | 122.3412, +19.4000 | 84,000 to 86,000 | 0.30 | 1.0′ | 6.6σ | DESI 5.4σ, SDSS 4.2σ | good |
| PG 1629+081 | 248.0057, +7.9945 | 38,100 to 39,300 | 0.55 | 0.8′ | 7.7σ | DESI alone | fair: centred, but the coolest star |
| HS 0615+6535 | 95.1255, +65.5724 | 77,800 or 83,000 | 0.25 | 0.4′ | 7.3σ | DESI alone | fair: centred, but the faintest glow |
| TON 353 | 132.2745, +24.7522 | 70,200 or 85,200 | 0.36 | **4.5′** | 7.7σ | SDSS 7.2σ, DESI 3 to 4σ | open: **off centre**, about one chance match like it expected |

## Discussion

- **Chance.** In a pilot, 25 of 118 hot stars sat in a clear glow (many known nebulae), against 0 of 118 random spots. The wider search gave 62 of 1,045, against 13 and 20 of 1,045 in two sets of random spots, so accidents happen.
- **TON 353 is off centre.** Among 1,163 stars we expect about one accidental match like it, and at most 0.3 like any other.
- **Not counted.** At PG 0834+501, 3.7 arcmin off centre, the spectra show the same line, but nothing ties the gas to that star (a close binary moving at −13 ± 5 km/s on average, about −25 after correction for gravity, Brown et al. 2011, ApJ 730, 67, against −43 ± 10 for the gas).
- **Old planetary nebula or ordinary gas?** We can't tell for four. For PG 1629+081 ordinary gas is likelier: hot subdwarfs usually skip the planetary nebula stage (compare PHL 932, PASA 27, 203). By a rough estimate each star gives off enough light to make its glow, PG 1629+081 only if its atmosphere holds as little helium as published.
- **Known filaments** lie near WDJ0809+1924 and PG 1629+081 (arXiv:2608.26666, arXiv:2607.19529), but these glows are compact and fade on all sides.

High-resolution 5007 Å spectra would help most: an expanding old nebula splits the line by tens of km/s, ordinary gas does not.
