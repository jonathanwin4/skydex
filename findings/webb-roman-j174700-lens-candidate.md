---
id: webb-roman-j174700-lens-candidate
name: "J174700.31-283400.8, a gravitational lens candidate near the Galactic Centre seen by Webb and Roman"
short_description: "Webb saw a star faint, Roman 25 days later seven times brighter, no colour change seen: a gravitational lens candidate."
claim: "Webb saw the star J174700.31-283400.8, near the Galactic Centre, at magnitude 17.9 (2.1 µm) on 13 September 2026; Roman saw it about seven times brighter (2.1 ± 0.1 mag) on 8 October, with no colour change seen (within about 0.1 mag, from different filter pairs). A Roman image at 1.6 µm suggests that it was already fading on 12 October. It is a gravitational microlensing candidate: there are only three dates, the fading rests on a colour conversion, and an outburst is not excluded."
claim_type: measurement
status: candidate
kind: gravitational microlensing candidate
uat:
  - Gravitational microlensing
  - Galactic center
  - Transient sources
moving: false
discoverer: "Josh Ludan (@JMRLudan), with AI agents (Claude)"
discovered_date: "2026-12-23"
viewer: data-plot
images:
  cutout: null
  fov_arcsec: 30
  survey: auto
  figure: "findings/assets/webb-roman-j174700-lens-candidate/figure.webp"
  figure_caption: "Top: the same patch of sky at 2.1 µm, north up, east left, circle on the star. Both pictures are scaled so that the neighbouring stars give the same total light; Webb's picture is sharper. Below: brightness in 2026. The open circle is inferred from an image at 1.6 µm; the grey band is the weak VLT value of 2017."
coords:
  ra_deg: 266.75128
  dec_deg: -28.56690
  epoch_mjd: null
identifiers:
  - "J174700.31-283400.8"
summary_rows:
  - label: Webb, 2.1 µm
    value: "magnitude 17.9 on 13 September 2026"
    dim: "two visits 20 hours apart, equal within 0.02 mag"
  - label: Roman, 2.1 µm
    value: "magnitude 15.8 on 8 October 2026"
    dim: "about 7 times brighter (2.1 ± 0.1 mag), on three detectors"
  - label: Colour
    value: "no change seen, within about 0.1 mag"
    dim: "Webb 2.1 and 4.8 µm, Roman 1.8 and 2.1 µm, linked by steady stars that are as red"
  - label: Roman, 1.6 µm
    value: "probably fading on 12 October 2026"
    dim: "0.6 mag fainter than expected from 8 October"
  - label: Not known
    value: "peak, duration, cause"
    dim: "no public infrared image after 12 October 2026"
viewer_data:
  export_pill: "J174700.31-283400.8: seven times brighter between Webb and Roman"
  plot:
    mode: timeseries
    title: "Brightness in September and October 2026"
    x_label: "Days after 13 September 2026"
    y_label: "Magnitudes brighter than on 13 September"
    x_min: -2
    x_max: 32
    y_min: -0.5
    y_max: 2.6
    legend_pos: top-left
    series:
      - label: "Webb 2.1 µm"
        color: "#257de0"
        style: points
        points: [[0.18, 0, 0.05], [1.0, 0, 0.05]]
      - label: "Roman 2.1 µm"
        color: "#f47230"
        style: points
        points: [[25.08, 2.13, 0.1]]
      - label: "Roman, inferred from 1.6 µm"
        color: "#00a37f"
        style: points
        points: [[29.31, 1.5, 0.12]]
reproduce:
  command: "python3 findings/code/webb-roman-j174700-lens-candidate/verify.py"
  files:
    - path: findings/code/webb-roman-j174700-lens-candidate/verify.py
      label: "Recomputes the quoted numbers from the tables here (standard library, seconds)"
    - path: findings/code/webb-roman-j174700-lens-candidate/brightness.csv
      label: "The star's brightness on each date"
    - path: findings/code/webb-roman-j174700-lens-candidate/stars.csv
      label: "The star and 1,822 other stars in the Webb, Roman and VLT catalogues"
    - path: findings/code/webb-roman-j174700-lens-candidate/circle_photometry.csv
      label: "The change measured in simple circles, without a star-image model"
    - path: findings/code/webb-roman-j174700-lens-candidate/position_check.csv
      label: "The star's place in ten images"
    - path: findings/code/webb-roman-j174700-lens-candidate/close_neighbours.csv
      label: "Webb stars within 2.6 arcseconds"
    - path: findings/code/webb-roman-j174700-lens-candidate/roman_exposures.csv
      label: "The nine single Roman exposures and their detectors"
    - path: findings/code/webb-roman-j174700-lens-candidate/vlt_similar_stars.csv
      label: "The star and 99 similar stars in the VLT image of 2017"
    - path: findings/code/webb-roman-j174700-lens-candidate/vlt_empty_places.csv
      label: "The same VLT measurement at 500 empty places"
    - path: findings/code/webb-roman-j174700-lens-candidate/searches.json
      label: "Log of the catalogue, alert and literature searches"
    - path: findings/code/webb-roman-j174700-lens-candidate/README.md
      label: "Data, method, limits and acknowledgements in more detail"
  data_inputs: "JWST programme 10678, observations 116 and 109 (NIRCam F212N and F480M); Roman programme 1054, level 3 images and level 4 catalogues, sky cell 267m27x47y35; GALACTICNUCLEUS Ks image and catalogue (ESO programme 195.B-0283, J/A+A/653/A133); VIRAC2 source table (ESO archive)"
credit:
  observed_by: "NASA/ESA/CSA James Webb Space Telescope (programme 10678, Galactic Center Treasury Survey); NASA Nancy Grace Roman Space Telescope (programme 1054); ESO VLT with HAWK-I (GALACTICNUCLEUS survey); ESO VISTA (VVV and VVVX surveys)"
  measured_by: "Josh Ludan, with AI agents (Claude), from public data"
  found_by: "Josh Ludan, with AI agents (Claude)"
data:
  survey: "JWST; Roman; GALACTICNUCLEUS; VVV and VVVX"
  release: "JWST and Roman public data in MAST, December 2026; GALACTICNUCLEUS DR1; VIRAC2"
  usage_rules: "Public data. Credit NASA, ESA, CSA and STScI (JWST programme 10678), NASA Roman (commissioning programme CAR-910 Early GBTDS observations, PID 1054), MAST and ESO; full wording in the README"
known_check:
  date: "2026-12-23"
  sources: ["Zenodo", "Skydex", "OGLE EWS", "KMTNet", "VSX", "VizieR", "arXiv", "MAST", "ESO archive"]
  result: "We found no report of this star or its brightening. It is not among the twelve lens candidates of doi:10.5281/zenodo.25547245 (nearest 29 arcminutes away) or the stars of doi:10.5281/zenodo.25146629 (nearest 15), both from the same Roman images. Skydex entry roman-j174700-285411-microlensing-candidate has a similar name but is another star, 20 arcminutes away. The Webb team mentions 37 strongly variable stars without naming them (arXiv:2611.24110); this one could be among them. Nearest 2026 events: OGLE 55 arcminutes, KMTNet 34; both observe at red-optical wavelengths, where dust hides this field. Not in VSX or the VISTA list of variable stars (VIVACE); no Chandra or XMM source within 3 arcseconds. Not reached: SIMBAD (three servers, no answer), MOA and PRIME alerts; PRIME observes this region in the infrared. Not opened: the star catalogue made from the Roman commissioning images (arXiv:2612.19240). NASA ADS full text (23 December 2026): no earlier report of this result under any of its names. Astronomer's Telegrams and the Transient Name Server were not searched. Full log: findings/code/webb-roman-j174700-lens-candidate/searches.json."
reported_to: "not yet"
---

## Plain-language summary

A faint star near the centre of the Milky Way became about seven times brighter within 25 days in autumn 2026, showed no clear colour change, and was probably fading four days later. This fits another object passing in front of it, whose gravity acts like a lens. Three dates are too few to prove it.

## Introduction

We found no earlier report of this star. Cao et al. (2026, Skydex roman-j175114-290014-bulge-brightening-candidates) and Mutch (2026, doi:10.5281/zenodo.25547245) list about two dozen other stars that changed in the same Roman images. This one stands out only next to Webb's September images, because Roman's images of 19/20 October miss it. A lens brightens a star equally in every colour; most outbursts do not.

## Methods

We compared public Webb (Schödel et al. 2026, arXiv:2611.24110) and Roman images at 2.1 µm, with about 1,300 steady stars nearby as the scale. Webb's filter is much narrower, but for stars this red that matters by less than 0.05 mag. A VLT image of 2017 comes from the GALACTICNUCLEUS survey (Nogueras-Lara et al. 2021, A&A 653, A133).

## Results

**Webb saw the star faint, Roman saw it bright; neither shows the rise alone.** It gained 2.1 ± 0.1 mag, a factor of about 7.

| Date | Telescope | Wavelength | Brightness (8 October = 1) |
|---|---|---|---|
| 2010-2018 | VISTA | 2.1 µm | no star listed in 218 images |
| June-August 2017 | VLT | 2.1 µm | 0.09 ± 0.03, weak |
| 13 September 2026 | Webb | 2.1 µm | 0.14 ± 0.01 (17.9 mag) |
| 8 October 2026 | Roman | 2.1 µm | 1 (15.8 ± 0.1 mag) |
| 12 October 2026 | Roman | 1.6 µm | about 0.56 ± 0.06, inferred |

**It is one real star.** Its position agrees within 0.014 arcseconds in ten images, and three Roman detectors show it, ruling out a detector fault, an afterglow or an asteroid. Neighbours seen by Webb add at most about 4% to Roman's light.

**No colour change is seen.** In Roman's colour (1.8 and 2.1 µm) the star was as red, within about 0.1 mag, as about 30 steady stars of its Webb colour (2.1 and 4.8 µm). This rules out clearing dust (a change of 0.5 to 0.8 mag), not an outburst.

**It was probably fading by 12 October.** At 1.6 µm it was 0.6 mag fainter than its brightness and colour of 7/8 October predict. None of 79 red steady stars is over 0.2 mag too faint.

## Discussion

**Does a lens fit?** Yes. Roughly, a simple lens magnified the star about 7 times on 8 October and 4 times on 12 October (more if the rise had begun by 13 September) and peaked between about 5 and 10 October.

**What else could it be?** Flares last hours; pulsating giants change more slowly. A dwarf nova near the Galactic Centre would be over 100 times too faint; in front of the dust it would look much bluer. An outburst of a young star or X-ray binary, or a nova past its peak, remains possible: extra heat would make the star only about 0.1 mag bluer here, no more than our error.

**What star is it?** Its September brightness and colour fit a red giant near the Galactic Centre, dimmed by about 4 magnitudes of dust at 2.1 µm.

**Limits.** The fading rests on another filter; a colour change after 8 October would look the same. Among about 40,000 stars compared, a lens this strong would be lucky; a rare outburst is conceivable. Roman was still in commissioning.

New 2.1 µm images, possible before dawn from February 2027, would help most: a second outburst would rule out a simple lens; a star that stays at its old brightness would support one.
