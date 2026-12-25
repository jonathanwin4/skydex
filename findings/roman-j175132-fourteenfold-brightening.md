---
id: roman-j175132-fourteenfold-brightening
name: "J175132.11-280420.2, a star that became 14 times brighter in 12 days"
short_description: "Roman saw a star become 14 times brighter in 12 days, alike at two infrared wavelengths: a gravitational lens candidate."
claim: "The Roman Space Telescope saw the star J175132.11-280420.2, toward the Galactic bulge, become about 14 times brighter between 7/8 and 19/20 October 2026: by 2.9 ± 0.1 mag at 2.1 µm and 2.8 ± 0.1 mag at 1.8 µm. A gravitational lens fits this nearly equal change. It remains a candidate: only Roman saw it, on three dates, neither its peak nor its decline was seen, and an outburst is not excluded."
claim_type: measurement
status: candidate
kind: gravitational microlensing candidate
uat:
  - Gravitational microlensing
  - Galactic bulge
  - Transient sources
moving: false
discoverer: "Josh Ludan (@JMRLudan), with AI agents (Claude)"
discovered_date: "2026-12-23"
viewer: data-plot
images:
  cutout: null
  fov_arcsec: 30
  survey: auto
  figure: "findings/assets/roman-j175132-fourteenfold-brightening/figure.webp"
  figure_caption: "Top: the same patch of sky before and after, north up, east left, circle on the star. One grey scale per filter: steady neighbours look alike. Below: brightness in October 2026, on a logarithmic scale. The open diamonds are inferred from other filters; the grey line is one of many lens curves that fit."
coords:
  ra_deg: 267.88377
  dec_deg: -28.07228
  epoch_mjd: null
identifiers:
  - "J175132.11-280420.2"
summary_rows:
  - label: 2.1 µm
    value: "2.9 ± 0.1 mag brighter, about 14 times"
    dim: "19.4 to 16.5 AB, 8 to 19 October 2026"
  - label: 1.8 µm
    value: "2.8 ± 0.1 mag brighter, about 13 times"
    dim: "7 to 20 October 2026"
  - label: Colour
    value: "nearly unchanged, 0.10 ± 0.06 mag redder"
    dim: "ratio of the two changes 0.97 ± 0.02; the two images are two hours apart"
  - label: 12 October 2026
    value: "probably 0.6 mag brighter already"
    dim: "inferred from 1.1, 1.3 and 1.6 µm"
  - label: Not known
    value: "peak, decline, cause"
    dim: "no later Roman image in the public archive"
viewer_data:
  export_pill: "J175132.11-280420.2: 14 times brighter in 12 days"
  plot:
    mode: timeseries
    title: "Brightness in October 2026"
    x_label: "Day of October 2026"
    y_label: "Magnitudes brighter than on 7/8 October"
    x_min: 6
    x_max: 22
    y_min: -0.4
    y_max: 3.4
    legend_pos: top-left
    series:
      - label: "2.1 µm"
        color: "#257de0"
        style: points
        points: [[8.07, 0, 0.08], [19.94, 2.89, 0.1]]
      - label: "1.8 µm"
        color: "#f47230"
        style: points
        points: [[7.97, 0, 0.08], [20.02, 2.8, 0.1]]
      - label: "Inferred from 1.1, 1.3 and 1.6 µm"
        color: "#00a37f"
        style: points
        points: [[12.07, 0.58, 0.3], [12.19, 0.61, 0.2], [12.29, 0.61, 0.15]]
reproduce:
  command: "python3 findings/code/roman-j175132-fourteenfold-brightening/verify.py"
  files:
    - path: findings/code/roman-j175132-fourteenfold-brightening/verify.py
      label: "Recomputes the quoted numbers from the tables here (standard library, seconds)"
    - path: findings/code/roman-j175132-fourteenfold-brightening/brightness.csv
      label: "The star's brightness on each date"
    - path: findings/code/roman-j175132-fourteenfold-brightening/neighbours.csv
      label: "The star and its neighbours in nine Roman images"
    - path: findings/code/roman-j175132-fourteenfold-brightening/change_by_method.csv
      label: "The change measured in nine ways"
    - path: findings/code/roman-j175132-fourteenfold-brightening/test_stars.csv
      label: "88 artificial faint stars and how much of their light came back"
    - path: findings/code/roman-j175132-fourteenfold-brightening/positions.csv
      label: "The star's place in seven images"
    - path: findings/code/roman-j175132-fourteenfold-brightening/exposures.csv
      label: "The 18 single Roman exposures and their detectors"
    - path: findings/code/roman-j175132-fourteenfold-brightening/same_pixels_before.csv
      label: "What the same detector pixels showed in the exposures just before"
    - path: findings/code/roman-j175132-fourteenfold-brightening/shape.csv
      label: "Shape of the star in seven images, against its neighbours"
    - path: findings/code/roman-j175132-fourteenfold-brightening/searches.json
      label: "Log of the catalogue, alert and literature searches"
    - path: findings/code/roman-j175132-fourteenfold-brightening/README.md
      label: "Data, method, limits and acknowledgements in more detail"
  data_inputs: "Roman programme 1054, level 3 images, sky cell 267m27x34y42, filters F062, F106, F129, F158, F184 and F213"
credit:
  observed_by: "NASA Nancy Grace Roman Space Telescope (commissioning programme 1054)"
  measured_by: "Josh Ludan, with AI agents (Claude), from public data"
  found_by: "Josh Ludan, with AI agents (Claude)"
data:
  survey: "Roman"
  release: "Roman public data in MAST, December 2026"
  usage_rules: "Public data. Credit NASA Roman (commissioning programme CAR-910 Early GBTDS observations, PID 1054) and MAST; full wording in the README"
known_check:
  date: "2026-12-23"
  sources: ["Zenodo", "Skydex", "OGLE EWS", "KMTNet", "VSX", "VizieR", "arXiv", "MAST"]
  result: "We found no report of this star or its brightening. It is not among the twelve lens candidates of doi:10.5281/zenodo.25547245 (nearest 41 arcminutes away) or the stars of doi:10.5281/zenodo.25146629 (nearest 42), both from the same Roman images. Nearest 2026 lens events: KMTNet 4.7 arcminutes, OGLE 24. Not in VSX or the VISTA list of variable stars (VIVACE); no XMM-Newton (4XMM-DR13) or Swift (2SXPS) source within 5 arcseconds. Not reached: SIMBAD (two mirrors, no answer), MOA and PRIME alerts; PRIME observes this region in the infrared. The star catalogue made from the Roman commissioning images (arXiv:2612.19240) does not cover this place; its nearest image ends 18 arcminutes away. Chandra lists on the mirror were empty here, also in the control field, so they test nothing. NASA ADS full text (23 December 2026): no earlier report of this result under any of its names. Astronomer's Telegrams and the Transient Name Server were not searched. Full log: findings/code/roman-j175132-fourteenfold-brightening/searches.json."
reported_to: "not yet"
---

## Plain-language summary

In October 2026 a faint star toward the centre of the Milky Way became about 14 times brighter within 12 days, by nearly the same factor at two infrared wavelengths. This fits another object passing almost exactly in front of it, whose gravity acts like a lens. An outburst of the star itself is not excluded.

## Introduction

We found no earlier report of this star. Mutch (2026, doi:10.5281/zenodo.25547245) and Cao et al. (2026, doi:10.5281/zenodo.25146629) list about two dozen other stars that changed in the same Roman images, none within 40 arcminutes. A lens brightens a star equally in every colour; most outbursts do not.

## Methods

We compared Roman images of three dates and measured the star in nine ways against steady neighbours. Artificial stars just as faint, added at 88 places, show the error: unseen stars shift the early brightness by 7 to 10%.

## Results

**It brightened almost equally at both wavelengths.**

| October 2026 | Wavelength | Times brighter |
|---|---|---|
| 7 and 8 | 1.8 and 2.1 µm | 1 (19.4 mag AB) |
| 12 | 1.1, 1.3 and 1.6 µm | about 1.7, inferred |
| 19, 22:36 UT | 2.1 µm | 14 ± 1 (16.5 mag AB) |
| 20, 00:34 UT | 1.8 µm | 13 ± 1 |

In magnitudes, the two changes have a ratio of 0.97 ± 0.02; the star became at most slightly redder (0.10 ± 0.06 mag). A lensed star just past its peak could fade that much in the two hours between the images.

**It is a real star.** It keeps its place within 0.013 arcseconds in seven images, is as round and sharp as its neighbours, and no bright star's spikes reach it. A single detector saw it bright, but the same pixels showed only sky just before: no afterglow.

**It was probably rising by 12 October.** Three filters agree on 0.6 ± 0.15 mag, if its colour had not changed.

**Neither dust nor clearly hot light explains it.** Clearing dust would change 1.8 µm by over 3.6 mag; we see 2.8. Hot light (10,000 K or more) would make the star 0.06 to 0.10 mag bluer; that speaks against a hot outburst. Cooler light (3,000 to 5,000 K) would fit equally well.

## Discussion

**Does a lens fit?** Yes, though three dates hardly test it. A simple lens would have peaked within about a day of 19/20 October, with a time scale of ten days or more. Roughly 0.3 to 4 lens events this strong are expected in the area searched (rate extrapolated from Mróz et al. 2019, ApJS 244, 29). The search finds three in ten, so catching one is plausible, not certain.

**What else could it be?** Flares last hours; pulsating stars change less, or more slowly. An ordinary dwarf nova rises within about a day and, behind this much dust, would probably look over ten times fainter. An X-ray binary, a young star's outburst, two merging stars or a nova still rising can take a week or more and remains possible.

**What star is it?** In the bulge it would normally be about two to three times brighter than the Sun in the infrared.

**Limits.** One telescope, three dates, and a single exposure per filter when bright. Its earlier level is unknown: it is too faint for VISTA. Of 41 changes above 1 mag found the same way, 26 are image faults; none of the others is larger at 2.1 µm.

From February 2027 infrared images would show whether it fades back to its old brightness, as a lens requires; a second outburst would rule out a simple lens.
