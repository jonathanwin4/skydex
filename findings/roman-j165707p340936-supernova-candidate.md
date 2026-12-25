---
id: roman-j165707p340936-supernova-candidate
name: Roman J165707.93+340936.7
short_description: "Point of blue light that appeared beside the centre of a faint galaxy within two weeks: a supernova candidate"
claim: A point source at RA 254.28304, Dec +34.16018 appeared in a faint galaxy between 2026-10-15 and 2026-10-28 to 31. The added light is 294 ± 68 nJy in F087 (25.2 AB) and 7.1 sigma over eight Roman filters, and it lies 0.10 to 0.15 arcsec from the galaxy's centre, depending on the filter. It is a supernova candidate; there is no spectrum and the galaxy's distance is not known.
claim_type: new discovery
kind: supernova-candidate
uat:
  - Supernovae
  - Transient sources
moving: false
discoverer: "Wentao Li (@VictorLiwentao)"
discovered_date: "2026-12-22"
viewer: data-plot
images:
  cutouts:
    - src: findings/assets/roman-j165707p340936-supernova-candidate/roman_oct15.webp
      label: "2026-10-15 · Roman F087 to F146 combined"
    - src: findings/assets/roman-j165707p340936-supernova-candidate/roman_oct29.webp
      label: "2026-10-28 to 31 · Roman F087 to F146 combined"
    - src: findings/assets/roman-j165707p340936-supernova-candidate/difference.webp
      label: "Difference · the plus marks the galaxy's centre"
  cutout_label: "4 arcsec wide, N up, E left"
  fov_arcsec: 4
  scale_label: null
coords:
  ra_deg: 254.283038
  dec_deg: 34.160183
  epoch_mjd: 61342.9
identifiers:
  - Roman J165707.93+340936.7
summary_rows:
  - label: added light
    value: "25.2 AB (F087), 26.0 AB (F146)"
    dim: "294 ± 68 and 139 ± 34 nJy; 7.1 sigma over eight filters"
  - label: position in galaxy
    value: "0.10 to 0.15 arcsec from the centre"
    dim: "0.10 with the centre from F106 and F129, 0.15 from F158 to F213; error 0.01 per axis"
  - label: galaxy
    value: "23.8 AB in F213, not detected in F062"
    dim: "0.18 arcsec aperture, Oct 15; no redshift"
  - label: images
    value: "12 on Oct 15 and 8 on Oct 28 to 31 in each filter"
    dim: "160 single-visit mosaics"
viewer_data:
  plot:
    mode: spectrum
    x_label: Wavelength (micron)
    y_label: Added flux (nJy)
    y_ref: 0
    series:
      - label: "Oct 28 to 31 minus Oct 15"
        style: points
        points:
          - [0.62, 136, 170]
          - [0.87, 294, 68]
          - [1.06, 188, 63]
          - [1.29, 131, 58]
          - [1.46, 139, 34]
          - [1.58, 142, 44]
          - [1.84, 82, 28]
          - [2.13, 19, 34]
reproduce:
  command: "python3 findings/code/roman-j165707p340936-supernova-candidate/check_h2.py"
  files:
    - path: findings/code/roman-j165707p340936-supernova-candidate/check_h2.py
      label: Difference photometry and position in eight filters
    - path: findings/code/roman-j165707p340936-supernova-candidate/visits.json
      label: Roman visits used by the script
    - path: findings/code/roman-j165707p340936-supernova-candidate/results.json
      label: Output of the script
  repo: null
  data_inputs: "Roman L3 visit mosaics of sky cell 253p34x48y68, programs 1093 and 1009 (public bucket stpubdata)"
credit:
  observed_by: "Nancy Grace Roman Space Telescope, programs 1093 and 1009"
  measured_by: "Wentao Li, with Claude Opus 5.6 (Anthropic)"
  found_by: "Wentao Li, with Claude Opus 5.6 (Anthropic)"
data:
  survey: "Roman WFI commissioning, programs 1093 and 1009"
  release: "Roman public L3 products"
  usage_rules: "Public data"
known_check:
  date: "2026-12-22"
  sources: [Transient Name Server, ALeRCE (ZTF alerts), Skydex]
  result: "No transient within 120 arcsec on the Transient Name Server and none here on Skydex. The only ZTF alert within 30 arcsec is ZTF21abhgdnr, one detection in 2021, 15 arcsec away. The candidate Roman J165702.27+341042.4 is 1.6 arcmin away in the same images."
reported_to: "not yet"
---

## Plain-language summary
A new point of light appeared in a faint, distant galaxy within two weeks. It is blue and sits slightly to one side of the galaxy's centre, as an exploding star would. It is very faint, so this is a candidate and not a confirmed supernova.

## Introduction
Roman observed one field in Hercules in eight filters on two dates two weeks apart. A source that changes in several filters at once can be told apart from detector artifacts, even when it is faint.

## Methods
Public visit mosaics from the two dates were subtracted in F087, F106 and F146 to find changes. The candidate was then measured in the difference image of each of the eight filters, with errors from the same aperture on 500 blank spots. The position of the added light was compared with the centre of the galaxy on the first date.

## Results
The flux rose in all eight filters, by 4.3 sigma in F087, 4.0 in F146 and 7.1 combined. The added light is bluer than the galaxy and as compact as the brighter point source Roman J165702.27+341042.4 in the same images. It lies 0.10 arcsec from the galaxy's centre in F106 and F129, 0.12 in F146 and 0.15 in F158 to F213, with an error of 0.01 arcsec per axis. In F213, where the galaxy is brightest, the change is only 19 ± 34 nJy, so a poor subtraction of the galaxy is not the cause. The same search over all 92 sky tiles, after cuts on shape, gave six brightening sources and no fading ones. Three are this source, Roman J165702.27+341042.4 and AT 2026aobm. The other three each appear in only one visit per filter, so they are detector artifacts.

## Discussion
The type is not known: templates of type Ia, Ib/c, II-P and IIn all fit the eight points, over a wide range of redshifts. The offset argues against a flaring nucleus in an undisturbed galaxy, but an off-centre active nucleus is not excluded. The first date may already hold some light from the source, which would make the added flux a lower limit. A later image in the same filters would show whether it has faded.
