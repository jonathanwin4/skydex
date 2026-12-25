---
id: roman-j165702p341042-supernova-candidate
name: Roman J165702.27+341042.4
short_description: "New source that brightened two to four times in eight Roman filters in two weeks: a supernova candidate"
claim: A point source at RA 254.25948, Dec +34.17845 brightened by a factor of 2.0 to 4.3 in all eight Roman filters between 2026-10-15 and 2026-10-28 to 31, reaching 23.7 AB in F087. Legacy Survey images from 2016 to 2018 show nothing there. It is a supernova candidate; there is no spectrum and no firm host galaxy.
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
    - src: findings/assets/roman-j165702p341042-supernova-candidate/legacy_r.webp
      label: "2016 to 2018 · Legacy Survey r"
    - src: findings/assets/roman-j165702p341042-supernova-candidate/roman_oct15.webp
      label: "2026-10-15 · Roman F087, F129 and F146 combined"
    - src: findings/assets/roman-j165702p341042-supernova-candidate/roman_oct29.webp
      label: "2026-10-29 · Roman F087, F129 and F146 combined"
  cutout_label: "16 arcsec wide, N up, E left"
  fov_arcsec: 16
  scale_label: null
coords:
  ra_deg: 254.259478
  dec_deg: 34.178450
  epoch_mjd: 61342.41
identifiers:
  - Roman J165702.27+341042.4
summary_rows:
  - label: brightness
    value: "23.72 AB on Oct 29, 25.1 AB on Oct 15 (F087)"
    dim: "1179 ± 35 and 334 ± 63 nJy"
  - label: rise
    value: "2.0 to 4.3 times in eight filters in 14 days"
    dim: "19 to 29 comparison sources changed by 0 to 4% (median) in the four filters checked"
  - label: before
    value: "61 ± 153 (g), 20 ± 188 (r), 220 ± 347 (z) nJy"
    dim: "Legacy Surveys DR9, 2016 to 2018"
  - label: possible host
    value: "two galaxies 7.1 and 7.7 arcsec away, photometric redshift 0.41 and 0.40"
    dim: "a faint red source 0.8 arcsec away is also possible"
viewer_data:
  plot:
    mode: spectrum
    x_label: Wavelength (micron)
    y_label: Flux (nJy)
    y_ref: 0
    series:
      - label: "2026-10-15"
        style: points
        points:
          - [0.62, 279, 155]
          - [0.87, 334, 63]
          - [1.06, 497, 63]
          - [1.29, 330, 52]
          - [1.46, 174, 34]
          - [1.58, 242, 43]
          - [1.84, 205, 41]
          - [2.13, 106, 36]
      - label: "2026-10-28 to 31"
        style: points
        points:
          - [0.62, 708, 66]
          - [0.87, 1179, 35]
          - [1.06, 994, 33]
          - [1.29, 841, 43]
          - [1.46, 746, 20]
          - [1.58, 527, 26]
          - [1.84, 479, 21]
          - [2.13, 260, 33]
reproduce:
  command: "python3 findings/code/roman-j165702p341042-supernova-candidate/check_h1.py"
  files:
    - path: findings/code/roman-j165702p341042-supernova-candidate/check_h1.py
      label: Photometry on the two dates, with comparison sources
    - path: findings/code/roman-j165702p341042-supernova-candidate/visits.json
      label: Roman visits used by the script
    - path: findings/code/roman-j165702p341042-supernova-candidate/results.json
      label: Output of the script for four filters
  repo: null
  data_inputs: "Roman L3 visit mosaics of sky cell 253p34x48y68, programs 1093 and 1009 (public bucket stpubdata)"
credit:
  observed_by: "Nancy Grace Roman Space Telescope, programs 1093 and 1009; Legacy Surveys (BASS and MzLS)"
  measured_by: "Wentao Li, with Claude Opus 5.6 (Anthropic)"
  found_by: "Wentao Li, with Claude Opus 5.6 (Anthropic)"
data:
  survey: "Roman WFI commissioning, programs 1093 and 1009; Legacy Surveys DR9"
  release: "Roman public L3 products; DR9"
  usage_rules: "Public data"
known_check:
  date: "2026-12-22"
  sources: [Transient Name Server, Fink and ALeRCE (ZTF alerts), Legacy Surveys DR9, Skydex]
  result: "No transient within 60 arcsec on the Transient Name Server. The only ZTF alert within 10 arcsec is ZTF20ababnhj, one detection in 2020 at 2.9 arcsec with a deep-learning real/bogus score of 0.07, so an artifact. The nearest Roman transient is AT 2026aobm, 7.9 arcmin away. Not on Skydex."
reported_to: "not yet"
---

## Plain-language summary
A faint point of light grew two to four times brighter in two weeks, in every colour the Roman Space Telescope observed. Nothing was there in ground images from 2016 to 2018, so it is probably an exploding star caught while still brightening.

## Introduction
Roman observed one field in Hercules in eight filters on two dates two weeks apart. That makes it possible to find faint sources that change, and to check each change in several colours.

## Methods
Public visit mosaics from the two dates were subtracted in F106 and F158 to find changes, and the candidate was then measured in all eight filters on 12 and 10 images per filter. A second script, written separately, repeats the measurement in four filters and measures all other compact sources nearby in the same way.

## Results
The source rose by a factor of 2.0 to 4.3 in every filter, with a significance of about 14 sigma in F146 alone. The second script gives factors of 3.9, 2.2, 3.5 and 2.3 in F087, F129, F146 and F158, while 19 to 29 comparison sources changed by 0 to 4%. The flux peaks between about 0.9 and 1.1 micron on both dates. Template fits allow a supernova that was still brightening, at a redshift below about 1.1.

## Discussion
The type is not known. The faint light of Oct 15 and the added light of Oct 29 coincide to 0.01 ± 0.01 arcsec. That fits one source on the rise, but it also fits a flaring nucleus in a very faint galaxy, so an active galaxy is not excluded. A rise this large in two weeks would be unusual for one. If the source belongs to the galaxies at redshift 0.4, its absolute magnitude on Oct 29 was about -18. A later image or a spectrum of the possible hosts would settle its nature.
