---
id: sn-1987a-light-echo-roman-2026
name: "The light echo of supernova SN 1987A in Hubble and Roman images, 2001 to 2026"
short_description: "Hubble and Roman independently detected the light echo of SN 1987A: its flash of 1987, still arriving by a detour."
claim: "Hubble (2001 and 2021) and Roman (15 December 2026) independently detected the light echo of supernova SN 1987A: light of 1987 that dust about 540 light-years in front of the supernova sends our way. In one direction it was 157, then 247 and is now 266 arcseconds from the supernova; Roman shows it as a bright patch where Hubble saw only faint, steady nebula in 2014 and 2021. The echoes have been known since 1988; we found no earlier report of them in Roman images, and only parts of the rings could be compared."
claim_type: measurement
kind: supernova light echo
uat:
  - Core-collapse supernovae
  - Interstellar dust
  - Large Magellanic Cloud
moving: false
discoverer: "Josh Ludan (@JMRLudan), with AI agents (Claude)"
discovered_date: "2026-12-23"
viewer: figure
images:
  cutout: null
  fov_arcsec: 44
  survey: auto
  figure: "findings/assets/sn-1987a-light-echo-roman-2026/figure.webp"
  figure_caption: "The same patch of sky in the Large Magellanic Cloud on 16 August 2014, 7 January 2021 (Hubble) and 15 December 2026 (Roman), all in red light. North is up, east is left. SN 1987A lies outside the pictures, 4.4 arcminutes to the right of the bright patch. Bottom right: Roman minus Hubble 2014, with the stars removed; the dark star shapes on the left are leftovers of bright stars. Black areas were not imaged. Images: NASA, ESA, STScI, MAST (Hubble); NASA, STScI, MAST (Roman)."
coords:
  ra_deg: 84.0754
  dec_deg: -69.2747
  epoch_mjd: null
identifiers:
  - "SN 1987A"
  - "AT 2019xis"
summary_rows:
  - label: Hubble
    value: "157 arcseconds from SN 1987A in 2001, 247 in 2021"
    dim: "15 February 2001 and 7 January 2021"
  - label: Roman
    value: "266 arcseconds from SN 1987A"
    dim: "15 and 16 December 2026, in nine single exposures and three filters"
  - label: Detour
    value: "about 40 light-years"
    dim: "the direct light reached us in 1987, this light almost 40 years later"
  - label: Dust
    value: "about 540 light-years in front of the supernova"
    dim: "outer ring: about 1,100 to 1,180"
  - label: Speed on the sky
    value: "2.5 times light, an illusion"
    dim: "2021 to 2026; nothing really moves that fast"
viewer_data:
  export_pill: "SN 1987A's light echo, seen by Hubble and Roman"
reproduce:
  command: "python3 findings/code/sn-1987a-light-echo-roman-2026/verify.py"
  files:
    - path: findings/code/sn-1987a-light-echo-roman-2026/verify.py
      label: "Recomputes the quoted numbers from the tables here (standard library, a second)"
    - path: findings/code/sn-1987a-light-echo-roman-2026/radii.csv
      label: "Distance of each arc from the supernova, measured twice"
    - path: findings/code/sn-1987a-light-echo-roman-2026/profiles.csv
      label: "Roman minus Hubble against distance from the supernova"
    - path: findings/code/sn-1987a-light-echo-roman-2026/patch_brightness.csv
      label: "Brightness of the patch in 2014, 2021 and 2026"
    - path: findings/code/sn-1987a-light-echo-roman-2026/knot_2021.csv
      label: "The small knot of 2021 on three dates"
    - path: findings/code/sn-1987a-light-echo-roman-2026/single_exposures.csv
      label: "The patch in nine single Roman exposures"
    - path: findings/code/sn-1987a-light-echo-roman-2026/patch_shape.csv
      label: "Size of the patch"
    - path: findings/code/sn-1987a-light-echo-roman-2026/positions.csv
      label: "Positions of the supernova, the patch and AT 2019xis"
    - path: findings/code/sn-1987a-light-echo-roman-2026/images.csv
      label: "The Roman and Hubble images used"
    - path: findings/code/sn-1987a-light-echo-roman-2026/searches.json
      label: "Log of the archive and literature searches"
    - path: findings/code/sn-1987a-light-echo-roman-2026/README.md
      label: "Data, method, limits and full acknowledgements"
  data_inputs: "Roman WFI F062, F158 and F213 images of programme 1089 (MAST); Hubble WFPC2 and WFC3 images of programmes 8059, 11653, 13401 and 16359 (MAST)"
credit:
  observed_by: "NASA Nancy Grace Roman Space Telescope, commissioning programme 1089; NASA/ESA Hubble Space Telescope, programmes 8059, 11653, 13401 and 16359"
  measured_by: "Josh Ludan, with AI agents (Claude), from public data"
  found_by: "Josh Ludan, with AI agents (Claude), in public Roman images; the echoes themselves have been known since 1988"
data:
  survey: "Roman programme 1089; Hubble"
  release: "Roman images public at MAST since December 2026; Hubble public archive"
  usage_rules: "Public at MAST without login; MAST lists NASA mission data as CC0. This work is based in part on observations made with the NASA Nancy Grace Roman Space Telescope and the NASA/ESA Hubble Space Telescope, obtained from the Mikulski Archive for Space Telescopes at the Space Telescope Science Institute; Roman PID 1089. Full acknowledgements in the README."
known_check:
  date: "2026-12-23"
  sources: ["arXiv", "Crossref", "Zenodo", "Skydex", "MAST", "NOIRLab archive", "web search"]
  result: "Light echoes of SN 1987A have been known since 1988, and both dust sheets are mapped (doi:10.1086/176267, arXiv:1211.3781). The echo AT 2019xis lies on the inner one (arXiv:2107.01026, arXiv:2305.03456); the latter paper also reports the echo about 5 arcseconds farther east in April 2021. A Zenodo record of November 2026 holds spectra of AT 2019xis from 2020 (doi:10.5281/zenodo.24402285). We found no report of the echoes in Roman images, and no position of this echo later than April 2021. NASA's Roman picture of the Large Magellanic Cloud of 7 December 2026 shows another part of that galaxy; at MAST, programme 1089 is the only Roman programme within 14 arcminutes. Webb images of 2022 and 2025 and DECam images up to December 2026 cover parts of the rings and may show echoes too; we did not examine them. NASA ADS full text (23 December 2026): no earlier report of this result under any of its names. Not searched: the Transient Name Server, amateur galleries by position and social media. Full log: findings/code/sn-1987a-light-echo-roman-2026/searches.json."
reported_to: "not yet"
---

## Plain-language summary

In 1987 astronomers saw a star explode in a neighbouring galaxy. Some of its light took a detour over a sheet of dust, about 40 light-years longer than the straight path, and is only now arriving: Roman caught it in December 2026 as a glowing patch where Hubble had seen nothing special before.

## Introduction

SN 1987A has been known to have light echoes since 1988 (Crotts 1988, ApJ 333, L51). They are two growing rings from two sheets of dust between the supernova and us (Xu et al. 1995, ApJ 451, 806; Sinnott et al. 2013, ApJ 767, 45). One bright spot of the inner ring, AT 2019xis, even passed for a new supernova at first (Cikota et al. 2023, ApJL 949, L9).

## Methods

We compared public Roman images of 15 December 2026 (red filter F062) with Hubble images of 2001 to 2021, subtracted one from the other and measured how far each arc lies from the supernova. Two separate measurements agree within 1.2″. Stars line up within 0.05″ between Roman and Hubble's later images; the 2001 image was 0.5″ off, which the second measurement corrects.

## Results

**Hubble and Roman each see the echo, at different places.** The arcs stand out at about 4 to 13σ. The outer ones are faint; we looked for them where the known rings should be by now. The weakest, towards the patch in 2021, is a small knot, about seven times as bright against its surroundings as the same spot in 2014 and 2026.

| Part of the echo | Hubble | Roman, December 2026 | Speed on the sky |
|---|---|---|---|
| Inner ring, towards the patch | 157″ (February 2001) | 266″ | 4.2″ a year on average |
| The same | 247″ (January 2021) | 266″ | 3.2 ± 0.3″ a year |
| Inner ring, farther south | 258″ (January 2021) | 278″ | 3.5″ a year |
| Outer ring, east | 314″ (August 2014) | 383″ | 5.6″ a year |
| Outer ring, west | 297″ (January 2010) | 386″ | 5.3″ a year |

Distances are good to 1 to 1.5″; 1″ is 0.78 light-years.

**The patch** is about 3 × 8″ (2 × 6 light-years) in size, with a faint filament running south. It stands out from its surroundings over three times as strongly as the steady nebula there did in 2014 and 2021. All nine single Roman exposures show it, on two detectors and at three places on them, so it is neither a reflection in the camera nor a star.

**One sheet of dust explains it.** Dust 540 light-years in front of the supernova should glow at 156″ in 2001, 247″ in 2021 and 268″ now. AT 2019xis (243″ in October 2019) fits too.

## Discussion

**Faster than light?** Only in appearance: the echo seems to cross the dust at 2.5 times the speed of light, the outer ring at over four times. No matter moves; light simply reaches ever more distant dust. The echo slowed from 4.5″ a year (2001 to 2021) to 3.2″. Such echoes must slow down; a perfectly flat sheet would give 3.6″ now.

**Limits.** In Roman's image alone the patch could pass for ordinary nebula; its place on the predicted ring and Hubble's older images identify it. We see arcs, not full rings, because Hubble covered only parts. The dust is not perfectly flat: depths range from 530 to 590 light-years in the inner sheet and from 1,100 to 1,180 in the outer. The patch also glows in the infrared (1.6 and 2.1 µm, on 16 December), but without older infrared images we can't tell how much of that is the cloud's own light.

A spectrum would prove the origin: the patch should show the supernova's light as it was in 1987, as AT 2019xis did.
