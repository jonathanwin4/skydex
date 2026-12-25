---
id: ngc-7793-luminous-cool-star-dimmed
name: "J235754.10-323606.2, one of the brightest cool stars of the galaxy NGC 7793, now about seven times fainter at 1.5 µm than in 2018"
short_description: "DECam and Webb independently detected the fading of one of the brightest cool stars in the galaxy NGC 7793."
claim: "DECam and Webb independently detected the fading of J235754.10-323606.2, one of the brightest cool stars of the galaxy NGC 7793: DECam by 1.05 ± 0.1 mag at 0.8 µm from 2019 to 2025, Webb by 1.1 ± 0.1 mag near 2 µm from 2023 to 2026. At 1.5 µm Webb saw it 2.2 ± 0.1 mag fainter in November 2026 than Hubble in January 2018, when it was near a peak of its slow variations. It is not gone, and its warm dust glows unchanged. A dust cloud in front is the favoured explanation, although visible light dimmed less than ordinary dust would cause; there is no spectrum, and a very deep minimum of a slow pulsation is not excluded."
claim_type: measurement
kind: fading luminous star in a nearby galaxy
uat:
  - Massive stars
  - Red supergiant stars
  - Variable stars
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
  figure: "findings/assets/ngc-7793-luminous-cool-star-dimmed/figure.webp"
  figure_caption: "The star (circled), north up, east left. The two pictures at 1.5 µm have the same sharpness and the same brightness scale. Below: changes in magnitudes, visible light against 2014 and 2015, infrared light against January 2018. Images: NASA/ESA Hubble and NASA/ESA/CSA JWST, through MAST."
coords:
  ra_deg: 359.475445
  dec_deg: -32.601739
  epoch_mjd: null
identifiers:
  - "J235754.10-323606.2"
  - "Gaia DR4 2313979399554487040"
  - "Gaia DR3 2313979399554487040"
  - "VIKING J235754.10-323606.14"
summary_rows:
  - label: 2018 to 2026
    value: "2.2 ± 0.1 mag fainter at 1.5 µm (about sevenfold)"
    dim: "Hubble against Webb; 192 field stars of like colour scatter by 0.08 mag, none faded by more than 0.5"
  - label: 2023 to 2026
    value: "1.1 ± 0.1 mag fainter near 2 µm"
    dim: "Webb alone, neighbouring filters (1.99 and 1.87 µm); 273 field stars scatter by 0.10 mag"
  - label: 2019 to 2025
    value: "1.05 ± 0.1 mag fainter at 0.8 µm"
    dim: "DECam alone, same filter; the median of 40 field stars stays within 0.06 mag of zero on every date"
  - label: Warm dust
    value: "unchanged at 10 µm within 5%"
    dim: "Webb, July 2023 and November 2026"
  - label: Power near 2018
    value: "roughly 330,000 Suns (estimate)"
    dim: "Summed from 0.43 to 21 µm at 3.6 million parsecs, no dust in front assumed"
viewer_data:
  export_pill: "One of the brightest cool stars of NGC 7793, 2.2 mag fainter at 1.5 µm in Webb's image of 2026 than in Hubble's of 2018"
reproduce:
  command: "python3 findings/code/ngc-7793-luminous-cool-star-dimmed/verify.py"
  files:
    - path: findings/code/ngc-7793-luminous-cool-star-dimmed/verify.py
      label: "Recomputes the fading, temperature, power, dust estimate and motion (standard library, a second)"
    - path: findings/code/ngc-7793-luminous-cool-star-dimmed/brightness.csv
      label: "Brightness at every date and telescope, 2001 to 2026"
    - path: findings/code/ngc-7793-luminous-cool-star-dimmed/field_stars_2018_2026.csv
      label: "The star and 192 field stars, Hubble 2018 and Webb 2026"
    - path: findings/code/ngc-7793-luminous-cool-star-dimmed/hubble_webb_apertures.csv
      label: "The same fading with different apertures and blurs"
    - path: findings/code/ngc-7793-luminous-cool-star-dimmed/field_stars_webb_2023_2026.csv
      label: "The star and 273 field stars, Webb 2023 and 2026"
    - path: findings/code/ngc-7793-luminous-cool-star-dimmed/blanco_i.csv
      label: "Blanco Telescope (DECam, Mosaic II) at 0.8 µm, 2004 to 2025"
    - path: findings/code/ngc-7793-luminous-cool-star-dimmed/blanco_r_z.csv
      label: "DECam in r and z, 2017 and 2022"
    - path: findings/code/ngc-7793-luminous-cool-star-dimmed/gaia_g.csv
      label: "Gaia DR4 light curve, 2014 to 2019"
    - path: findings/code/ngc-7793-luminous-cool-star-dimmed/spitzer_3p6um.csv
      label: "Spitzer at 3.6 µm, neighbours removed, 2004 to 2019"
    - path: findings/code/ngc-7793-luminous-cool-star-dimmed/euclid_2023.csv
      label: "Euclid 2023 against Hubble 2018"
    - path: findings/code/ngc-7793-luminous-cool-star-dimmed/warm_dust_10um.csv
      label: "Webb at 10 µm, 2023 and 2026"
    - path: findings/code/ngc-7793-luminous-cool-star-dimmed/motion.csv
      label: "Motion against field stars, 2014 to 2026"
    - path: findings/code/ngc-7793-luminous-cool-star-dimmed/searches.json
      label: "Log of the catalogue and literature searches"
    - path: findings/code/ngc-7793-luminous-cool-star-dimmed/README.md
      label: "Data, method, limits and acknowledgements in more detail"
  data_inputs: "Hubble programmes 8599, 13364, 15330; JWST programmes 2130 and 10046; Euclid DR1; DECam and Mosaic II images; Spitzer 3.6 µm images; Gaia DR4 epoch photometry; VIKING"
credit:
  observed_by: "NASA/ESA Hubble (programmes 8599, 13364, 15330); NASA/ESA/CSA JWST (programmes 2130, 10046); Blanco Telescope at CTIO (DECam, Mosaic II); ESA Euclid; NASA Spitzer; ESA Gaia; ESO VISTA"
  measured_by: "Josh Ludan, with AI agents (Claude), from public data"
  found_by: "Infrared source: Spitzer catalogue J/ApJS/219/42; variable star: Gaia DR4. Fading: Josh Ludan, with AI agents (Claude)"
data:
  survey: "DECam; JWST; Hubble; Euclid; Spitzer; Gaia"
  release: "Public images in MAST, the NOIRLab Astro Data Archive and IRSA, and Gaia DR4, December 2026"
  usage_rules: "Public data. Credit NASA/ESA Hubble, NASA/ESA/CSA JWST, MAST, CTIO/NOIRLab/NSF/AURA, ESA Euclid, NASA/JPL-Caltech Spitzer, ESA/Gaia/DPAC and ESO; full wording in the README"
known_check:
  date: "2026-12-23"
  sources: ["VizieR (named tables)", "Gaia DR4", "VSX", "Hubble Source Catalog", "arXiv", "Zenodo", "MAST", "ESO archive", "Skydex"]
  result: "We found no earlier report of the fading. J/A+A/709/A218 (Maravelias et al. 2026) lists it as NGC_7793-83, by their automatic classifier most likely a yellow supergiant (score 0.58, from a fifth of the usual data); variability is not mentioned. Gaia DR4 flags the star as variable and publishes its light curve to 2019; its automatic classifier prefers a galaxy nucleus, and Gaia DR3 lists the star among its galaxy candidates; but the colours are those of a surface near 3,200 K. The Spitzer catalogue J/ApJS/219/42 lists an infrared source 0.45 arcsec away, VIKING the star itself. It is not in the table of dusty massive stars J/A+A/686/A77 (Bonanos et al. 2024; nearest entry 37 arcsec away), and the Variable Star Index (VizieR copy) has nothing within 3 arcmin. The four infrared variables that the SPIRITS survey names in this galaxy (arXiv:2202.11040) lie more than 1.5 arcmin away. Journal tables were searched only where the log names them, not all of VizieR by position. NASA ADS full text (23 December 2026): no earlier report of this result under any of its names. Not reached: SIMBAD (no copy answered), Wolf-Rayet lists of this galaxy, and the Transient Name Server (not asked). Full log: findings/code/ngc-7793-luminous-cool-star-dimmed/searches.json."
reported_to: "not yet"
---

## Plain-language summary

A Spitzer catalogue (Khan et al. 2015, ApJS 219, 42) already lists this star in the galaxy NGC 7793, and Gaia DR4 marks it as variable. In 2018 it was the brightest star-like point in Hubble's infrared image of the field; by 2026 Webb saw it about seven times fainter. It isn't gone, and its warm dust still glows as before.

## Introduction

The most luminous cool stars shed gas and dust that can hide them for a while. A similar star in M51 dimmed by more than 2 mag and then came back (Jencson et al. 2022, ApJ 930, 81). J235754.10-323606.2 lies 3.6 million parsecs away. We found no earlier report that it fades.

## Methods

We blurred Webb's image to Hubble's sharpness and compared the star with 192 field stars of like colour. For blurrier images from the ground and from Spitzer, sharp Hubble and Webb images served as maps of the crowd around it.

## Results

| Date | Telescope | Wavelength | Change |
|---|---|---|---|
| January 2018 | Hubble | 1.5 µm | 17.6 mag (AB) |
| December 2023 | Euclid | 1.8 µm | 0.95 ± 0.1 mag fainter |
| November 2026 | Webb | 1.5 µm | 2.2 ± 0.1 mag fainter |
| 2018 to 2026 | Spitzer, Webb | 3.6 µm | 0.8 ± 0.15 mag fainter |
| 2023 to 2026 | Webb | 10 µm | unchanged within 5% |

**Two telescopes see the fading on their own.** The Dark Energy Camera (DECam) on the Blanco Telescope: 1.05 ± 0.1 mag at 0.8 µm from August 2019 to the end of 2025, most of it after October 2022. Webb: 1.1 ± 0.1 mag near 2 µm from 2023 to 2026, in two neighbouring filters.

**The star was variable before.** Gaia saw it sink by half a magnitude from 2015 to late 2016 and climb by 0.8 mag to a peak around early 2018. At 3.6 µm it nearly doubled from 2004 to 2018, stayed bright until October 2019, and is now back at about the level of 2004.

**It belongs to NGC 7793.** It shows no motion against 96 neighbouring stars over 12.8 years (0.2 ± 0.1 mas a year), as expected for a star in that galaxy. Gaia's small motion (3.8 sigma), not confirmed by these images, and parallax (2.1 sigma) probably come from crowding.

**It was a cool star:** the light of 2018 fits about 3,200 K and roughly 330,000 Suns (estimates). The most luminous red supergiants of the Magellanic Clouds reach about 300,000 (Davies et al. 2018, MNRAS 478, 3138).

## Discussion

**Dust in front** is our favoured, unproven explanation. The fading shrinks from 2.2 mag at 1.5 µm to 0.8 at 3.6 µm, as behind thickening dust. But fine dust would have dimmed visible light by more than 3 mag by the end of 2023, and we see 1.1. The grains would have to be large, or the cloud patchy. It must also be small: dust all around the star would have brightened the 10 µm light.

**A loss of power** is not favoured. Dust that shines at 10 µm must lie within light-weeks of the star, yet it hasn't noticed the fading, unless something else in the same spot makes that light.

**A slow pulsation** in a very deep minimum is not excluded, given the star's past. But this decline is deeper and has lasted longer than the swing Gaia saw, and the steady 10 µm light speaks against it.

**Limits.** There is no spectrum. The last visible image is ten months older than Webb's.

A Webb spectrum would show whether a cool star still shines behind dust. New images would show whether it recovers, as the star in M51 did.
