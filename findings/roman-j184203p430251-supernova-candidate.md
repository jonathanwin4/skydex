---
id: roman-j184203p430251-supernova-candidate
name: Roman J184203.40+430251.4
short_description: "New point of light on a galaxy about 1.2 billion light-years away: a supernova candidate, no spectrum yet"
claim: A point source of 21.0 AB in F146 sat 3.9 arcsec from the nucleus of the galaxy 2MASX J18420309+4302529 on 2026-10-09, and is absent from Legacy Survey g, r and z images of 2016 to 2017. It is a supernova candidate; there is one Roman date, one filter and no spectrum.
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
    - src: findings/assets/roman-j184203p430251-supernova-candidate/legacy_z.webp
      label: "2016 to 2017 · Legacy Survey z"
    - src: findings/assets/roman-j184203p430251-supernova-candidate/roman_f146_blurred.webp
      label: "2026-10-09 · Roman F146, blurred to the Legacy z sharpness"
    - src: findings/assets/roman-j184203p430251-supernova-candidate/roman_f146.webp
      label: "2026-10-09 · Roman F146"
  cutout_label: "12 arcsec wide, N up, E left"
  fov_arcsec: 12
  scale_label: '1" (about 1.8 kpc at redshift 0.09)'
coords:
  ra_deg: 280.514174
  dec_deg: 43.047614
  epoch_mjd: 61322.559
identifiers:
  - Roman J184203.40+430251.4
summary_rows:
  - label: brightness
    value: "21.01 AB (F146)"
    dim: "14.3 microjansky, two exposures agree within 4%"
  - label: before
    value: "0.13 ± 0.79 (g), -0.65 ± 1.55 (r), -0.60 ± 2.00 (z) microjansky"
    dim: "Legacy Surveys DR9, May 2016 to August 2017"
  - label: host
    value: "2MASX J18420309+4302529, catalogue redshift 0.091 ± 0.015"
    dim: "3.9 arcsec from the nucleus, about 6.8 kpc"
  - label: absolute magnitude
    value: "about -17.2 (F146)"
    dim: "if it belongs to that galaxy; no dust or bandpass correction"
viewer_data:
  plot:
    mode: timeseries
    x_label: Year
    y_label: Flux of a point source at this position (microjansky)
    y_ref: 0
    series:
      - label: Legacy Surveys g
        style: points
        points:
          - [2016.96, 0.13, 0.79]
      - label: Legacy Surveys r
        style: points
        points:
          - [2016.96, -0.65, 1.55]
      - label: Legacy Surveys z
        style: points
        points:
          - [2016.96, -0.60, 2.00]
      - label: Roman F146
        style: points
        points:
          - [2026.77, 14.04, 0.34]
          - [2026.77, 14.55, 0.36]
reproduce:
  command: "python3 findings/code/roman-j184203p430251-supernova-candidate/check_p9.py"
  files:
    - path: findings/code/roman-j184203p430251-supernova-candidate/check_p9.py
      label: Roman photometry and the fit to the Legacy images
    - path: findings/code/roman-j184203p430251-supernova-candidate/results.json
      label: Output of the script
  repo: null
  data_inputs: "Roman L2 images r0108701001001001016_0001 and _0002, wfi18, F146 (public bucket stpubdata); Legacy Surveys DR9 g, r, z cutouts"
credit:
  observed_by: "Nancy Grace Roman Space Telescope, program 1087; Legacy Surveys (BASS and MzLS)"
  measured_by: "Wentao Li, with Claude Opus 5.6 (Anthropic)"
  found_by: "Wentao Li, with Claude Opus 5.6 (Anthropic)"
data:
  survey: "Roman WFI commissioning, program 1087; Legacy Surveys DR9"
  release: "Roman public L2 products; DR9"
  usage_rules: "Public data"
known_check:
  date: "2026-12-22"
  sources: [Transient Name Server, Fink (ZTF alerts), ALeRCE, NED, Gaia DR4, Pan-STARRS1, UKIRT Hemisphere Survey J, Skydex]
  result: "No transient within 60 arcsec on the Transient Name Server, no ZTF alert within 10 arcsec (the nearest is one 2024 detection 14.5 arcsec away with a deep-learning real/bogus score of 0.01, so an artifact), and no Gaia source other than the galaxy nucleus within 5 arcsec. Not on Skydex."
reported_to: "not yet"
---

## Plain-language summary
A new point of light appeared on the disk of a galaxy about 1.2 billion light-years away. Ground-based images from about ten years earlier show plain disk there, so this is probably an exploding star caught by the Roman Space Telescope.

## Introduction
Roman imaged a wide strip around the Kepler field in October 2026, mostly once and in one filter. A new source there can only be recognised by comparing with older images from the ground.

## Methods
The source was measured in two Roman exposures taken two minutes apart, on different parts of the detector. The Roman image, with the source removed, was blurred to the sharpness of the Legacy Survey images and scaled to the galaxy, and a point source was fitted at the same position. The same fit at 91 control spots on the galaxy gives the errors, and a fake source of the Roman brightness was added to check that it would be recovered.

## Results
The source has 21.0 AB in F146 and the same position in both exposures to 0.01 arcsec, which rules out an ordinary asteroid. The Legacy fluxes are consistent with zero in all three filters, at 1%, -5% and -4% of the Roman flux with errors of 6%, 11% and 14%. The fake source came back within 5% of its true flux in all three.

## Discussion
A flare or outburst of a faint star in our own galaxy, lined up with this disk by chance, is not excluded. The host redshift comes from the GLADE+ catalogue and is probably photometric, so the absolute magnitude is uncertain by about 0.4. A spectrum, or a new image showing it fading, would settle the question.
