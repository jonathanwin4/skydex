---
id: ngc-253-luminous-star-dimmed
name: "J004731.83-251742.6, a very luminous, dust-wrapped star in the galaxy NGC 253 that has dimmed more than tenfold in the near infrared since 1998"
short_description: "Hubble and Spitzer independently detected the fading of a brilliant, dust-wrapped star in the galaxy NGC 253."
claim: "Hubble and Spitzer independently detected the fading of J004731.83-251742.6, a very luminous, dust-wrapped star in the galaxy NGC 253: Hubble threefold at 1.64 µm from 1998 to 2011, Spitzer twofold at 4.5 µm from 2006 to 2015. By 2023 JWST saw a point about 17 times fainter (3.1 ± 0.3 mag) at 1.64 µm than in 1998, while warm dust there still shines with roughly a million Suns. Cooling dust could explain the fading; there is no spectrum, and a very slow pulsation or an unnoticed explosion before 1998 is not excluded."
claim_type: measurement
kind: fading luminous star in a nearby galaxy
uat:
  - Massive stars
  - Circumstellar dust
  - Variable stars
  - Evolved stars
moving: false
hunt: episodic-mass-ejections-massive-stars
discoverer: "Josh Ludan (@JMRLudan), with AI agents (Claude)"
discovered_date: "2026-12-24"
viewer: figure
images:
  cutout: null
  fov_arcsec: 30
  survey: auto
  figure: "findings/assets/ngc-253-luminous-star-dimmed/figure.webp"
  figure_caption: "The star (circled), north up, east left. In 1998 Hubble's camera was out of focus, so the star appears as a ring. The pictures of 2011 and 2023 at 1.64 µm have the same sharpness and the same brightness scale; the other two are scaled by themselves. Images: NASA/ESA Hubble and NASA/ESA/CSA JWST, through MAST."
coords:
  ra_deg: 11.882607
  dec_deg: -25.295170
  epoch_mjd: null
identifiers:
  - "J004731.83-251742.6"
summary_rows:
  - label: 1998 to 2011
    value: "1.2 mag fainter at 1.64 µm (threefold)"
    dim: "Hubble alone; the 1998 value is converted from 1.6 and 1.9 µm; 86 field stars scatter by 0.1 mag"
  - label: 2011 to 2023
    value: "1.9 ± 0.2 mag fainter at 1.64 µm (almost sixfold)"
    dim: "Hubble against JWST, nearly identical filters"
  - label: 2011 to 2014
    value: "about 1 mag fainter at 1.28 µm"
    dim: "Hubble alone, same filter; 0.75 to 1.3 mag depending on the method"
  - label: 2006 to 2015
    value: "half the light lost at 4.5 µm, 40% at 3.6 µm"
    dim: "Spitzer alone; neighbours constant within 6 to 9%"
  - label: Infrared glow
    value: "roughly a million Suns from 1.4 to 18 µm"
    dim: "JWST 2023 and 2024, at 3.5 million parsecs; may include surrounding glow"
  - label: Dust
    value: "near 700 K (estimate)"
    dim: "From JWST's images between 3.4 and 11 µm; the near-infrared light of 1998 and 2011 fits hotter dust, near 1,100 and 950 K"
viewer_data:
  export_pill: "A very luminous star in NGC 253 that dimmed about 17-fold in the near infrared between Hubble's images of 1998 and JWST's of 2023"
reproduce:
  command: "python3 findings/code/ngc-253-luminous-star-dimmed/verify.py"
  files:
    - path: findings/code/ngc-253-luminous-star-dimmed/verify.py
      label: "Recomputes the fading, the limits on emission lines, dust and power (standard library, a second)"
    - path: findings/code/ngc-253-luminous-star-dimmed/brightness.csv
      label: "Brightness in every image used, 1998 to 2024"
    - path: findings/code/ngc-253-luminous-star-dimmed/fade_f164n.csv
      label: "Hubble 2011 against JWST 2023 at 1.64 µm, measured in several ways"
    - path: findings/code/ngc-253-luminous-star-dimmed/field_stars_f164n.csv
      label: "The same measurement for 60 field stars"
    - path: findings/code/ngc-253-luminous-star-dimmed/nicmos_1998.csv
      label: "Hubble's frames of 1998"
    - path: findings/code/ngc-253-luminous-star-dimmed/field_stars_1998.csv
      label: "1998 against 2011 for the star and 86 field stars"
    - path: findings/code/ngc-253-luminous-star-dimmed/hydrogen_1998.csv
      label: "On and beside hydrogen's 1.87 µm line, 1998"
    - path: findings/code/ngc-253-luminous-star-dimmed/change_2011_2014.csv
      label: "Change from 2011 to 2014 near 1.3 µm"
    - path: findings/code/ngc-253-luminous-star-dimmed/exposures_2011_2014.csv
      label: "The star in each single exposure of 2011"
    - path: findings/code/ngc-253-luminous-star-dimmed/places_and_widths.csv
      label: "Place and width of the star in the sharpest images"
    - path: findings/code/ngc-253-luminous-star-dimmed/spitzer_3p6um.csv
      label: "Spitzer at 3.6 µm, 2006 to 2016"
    - path: findings/code/ngc-253-luminous-star-dimmed/spitzer_4p5um.csv
      label: "Spitzer at 4.5 µm, 2006 to 2016"
    - path: findings/code/ngc-253-luminous-star-dimmed/searches.json
      label: "Log of the catalogue and literature searches"
    - path: findings/code/ngc-253-luminous-star-dimmed/README.md
      label: "Data, method, limits and acknowledgements in more detail"
  data_inputs: "Hubble programmes 7218, 12206, 13730; JWST programmes 1701 and 5627; Spitzer 3.6 and 4.5 µm images of 2006, 2015 and 2016"
credit:
  observed_by: "NASA/ESA Hubble (programmes 7218, 12206, 13730); NASA/ESA/CSA JWST (programmes 1701, 5627); NASA Spitzer"
  measured_by: "Josh Ludan, with AI agents (Claude), from public data"
  found_by: "Infrared source: Spitzer catalogue J/A+A/587/A121. Fading: Josh Ludan, with AI agents (Claude)"
data:
  survey: "Hubble; JWST; Spitzer"
  release: "Public images in MAST and the Spitzer Heritage Archive, December 2026"
  usage_rules: "Public data. Credit NASA/ESA Hubble, NASA/ESA/CSA JWST, MAST, and NASA/JPL-Caltech Spitzer; full wording in the README"
known_check:
  date: "2026-12-23"
  sources: ["SIMBAD", "VizieR (named tables)", "VSX", "Gaia DR4", "Hubble Source Catalog", "2MASS", "arXiv", "Crossref", "Zenodo", "MAST", "Skydex"]
  result: "We found no earlier report of the fading. J/A+A/709/A218 (Maravelias et al. 2026) lists it as NGC_253-9, by their automatic classifier most likely a B[e] supergiant, but with a score of only 0.32 and from a fifth of the usual data; variability is not mentioned. The Spitzer catalogue J/A+A/587/A121 lists an infrared source 0.30 arcsec away without a date or variability; 2MASS has 00473184-2517424 at 0.35 arcsec, a blend with neighbours; the Hubble Source Catalog has entry 70951268. SIMBAD has nothing within 6 arcsec, Gaia DR4 nothing within 3 arcsec, the Chandra catalogue nothing within 6.9 arcsec, the Variable Star Index nothing within 50 arcsec. The star is not in the table of dusty massive stars J/A+A/686/A77 (Bonanos et al. 2024; nearest entry 35 arcsec away), nor does its position appear in recent papers on NGC 253 from JWST. Tables from journals were searched only where the log names them, not all of VizieR by position. NASA ADS full text (23 December 2026): no earlier report of this result under any of its names. Not reached: radio source lists outside SIMBAD, and the Transient Name Server (not asked). Full log: findings/code/ngc-253-luminous-star-dimmed/searches.json."
reported_to: "not yet"
---

## Plain-language summary

A catalogue from the Spitzer telescope (Williams & Bonanos 2016, J/A+A/587/A121) already lists this bright infrared source in the galaxy NGC 253. Images from Hubble and JWST reveal a single brilliant point that lost all but a seventeenth of its near-infrared light in 25 years. It hasn't vanished: a faint point remains, and warm dust still shines with roughly a million Suns.

## Introduction

The most luminous stars throw off gas and dust, sometimes in bursts, and can hide behind it for decades. J004731.83-251742.6 lies about 1,700 light-years from the starburst at the centre of NGC 253, as seen on the sky. We found no earlier report that it fades.

## Methods

We blurred JWST's image to Hubble's sharpness, subtracted the steady stars and measured what was left. Sixty field stars scatter by 0.17 mag; none faded by more than 0.4 mag. From 1998 to 2011, 86 field stars scatter by 0.1 mag. The filters of 2011 and 2023 are nearly identical; the 1998 value is converted from images at 1.6 and 1.9 µm.

## Results

| Date | Telescope | Brightness at 1.64 µm (AB mag) | Change |
|---|---|---|---|
| 12 August 1998 | Hubble | 17.2 ± 0.15 | |
| 3 September 2011 | Hubble | 18.4 ± 0.1 | 1.2 mag fainter |
| 3 November 2023 | JWST | 20.3 ± 0.15 | 1.9 mag fainter |
| 4 December 2023 | JWST | 20.2 ± 0.15 | steady |

**Two telescopes see the fading on their own.** Hubble: threefold from 1998 to 2011, then about 1 mag more by 2014 at 1.28 µm. Spitzer: 40% less light at 3.6 µm and half at 4.5 µm from 2006 to 2015.

**It isn't a glowing gas cloud.** The narrow filters at 1.64 and 1.28 µm also pass light of glowing iron and hydrogen. But in 2011 both readings fit the smooth spectrum set by two wide filters; lines gave at most about a quarter of the light. In 1998 hydrogen's 1.87 µm line did not stand out either.

**It looks like one star:** a point less than two light-years across, fixed in place within 0.01 arcsec from 2011 to 2023. A cluster of many stars could hardly dim 17-fold, but one star in a tiny cluster could.

**Dust glows there.** In 2023 the light from 3.4 to 11 µm resembled dust near 700 K (estimate).

## Discussion

**Why did it fade?** From 1998 to 2023 it lost 3.1 mag at 1.64 µm but only about 2.5 mag at 1.9 µm. Thickening dust in front of a star would do that, but it should also glow more strongly, and Spitzer saw the glow weaken. Perhaps the near-infrared light itself came from hot dust: its colours fit about 1,100 K in 1998 and 950 K in 2011 (estimates). A star seen through dust would have needed several million Suns or more in 1998. So we probably watched dust cool as its heat source weakened.

**What is it?** A million Suns is more than the most luminous red supergiants of the Magellanic Clouds reach (about 300,000; Davies et al. 2018, MNRAS 478, 3138). A hotter supergiant, a luminous blue variable after an outburst, two merged stars or an unnoticed supernova before 1998 are possible, though catalogues list no X-ray or radio source there. Without a spectrum we favour none.

**Limits.** With so few dates, a very slow pulsation isn't excluded. Neighbours may add light, and near a starburst the power is uncertain by tens of percent.

JWST programme 10046 plans new images. A spectrum would show hydrogen and helium lines if the star is hot, water and carbon monoxide bands if it is cool.
