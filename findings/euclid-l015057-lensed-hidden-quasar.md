---
id: euclid-l015057-lensed-hidden-quasar
name: "Hidden quasar candidate at redshift 2.365 in the Euclid lens candidate EUCL-DR1-L015057"
short_description: "Euclid and WISE independently show an active black hole, likely a hidden quasar, in a ring around two galaxies."
claim: "Euclid spectra show narrow [O III] light at redshift 2.365 from two images of the published lens candidate EUCL-DR1-L015057 (graded B, probable), and WISE independently shows an active nucleus there by its infrared colours (W1-W2 = 1.03, images blended). We read the source as a hidden (type 2) quasar candidate: no broad H-beta is detected, and in DECam's visible light the images together are about 17 times fainter than an average open quasar as bright in WISE. The lens galaxies have no measured redshift, and the south-east image, 7 to 12 times too bright for our rough lens model, could be a second nucleus."
claim_type: candidate
kind: lensed-type-2-quasar-candidate
uat:
  - Strong gravitational lensing
  - Quasars
  - Active galactic nuclei
moving: false
discoverer: "Josh Ludan (@JMRLudan), with AI agents (Claude)"
discovered_date: "2026-12-23"
viewer: figure
images:
  cutout: null
  fov_arcsec: 24
  survey: legacy
  figure: "findings/assets/euclid-l015057-lensed-hidden-quasar/figure.webp"
  figure_caption: "North is up, east is left. Top: the ring in the sharp Euclid picture and blurred in the DECam picture. Bottom left: our line strengths in the Euclid spectrum of the south-east image. About half of the light in it comes from neighbours; the bars allow for that. Bottom right: DECam and WISE brightness of everything together. Euclid picture: Euclid Collaboration, ECLIPSE lens catalogue (doi:10.5281/zenodo.19654904), CC BY 4.0, cropped, enlarged and labelled. DECam picture: Legacy Surveys / D. Lang (Perimeter Institute), CC BY 4.0. Lines: measured from data of ESA Euclid/Euclid Consortium/NASA/DR1-2026."
coords:
  ra_deg: 38.71528
  dec_deg: -52.55036
  epoch_mjd: null
identifiers:
  - "EUCL-DR1-L015057"
  - "EUCLJ023451.667-523301.29"
  - "WISEA J023451.69-523301.6"
  - "CatWISE2020 J023451.68-523301.6"
  - "DES J023451.82-523302.4"
  - "DES J023451.62-523300.9"
  - "VHS J023451.63-523301.2"
  - "VHS J023451.81-523302.4"
  - "3eRASS J023451.4-523303"
  - "RACS-LOW3 J023451-52330"
summary_rows:
  - label: Euclid
    value: "z = 2.365 ± 0.001"
    dim: "Narrow [O III] pair, [Ne III] and H-beta; the lens catalogue grades the system B (probable)"
  - label: WISE
    value: "W1-W2 = 1.03"
    dim: "Active nucleus by the usual limit of 0.8; the images are blended"
  - label: DECam
    value: "17 times too faint"
    dim: "In visible light, against an average open quasar as bright in WISE"
  - label: Unexplained
    value: "south-east image 7 to 12 times too bright"
    dim: "In visible light, against a rough lens model"
  - label: Missing
    value: "redshift of the lens galaxies"
    dim: "And a separate spectrum of each image"
viewer_data:
  export_pill: "Hidden quasar candidate in a Euclid lens candidate"
reproduce:
  command: "python3 findings/code/euclid-l015057-lensed-hidden-quasar/verify.py"
  files:
    - path: findings/code/euclid-l015057-lensed-hidden-quasar/verify.py
      label: "Recomputes the quoted numbers from the tables here (standard library, a second)"
    - path: findings/code/euclid-l015057-lensed-hidden-quasar/fit_lines.py
      label: "Measures the lines in the public Euclid file (45 MB; needs numpy, scipy and astropy)"
    - path: findings/code/euclid-l015057-lensed-hidden-quasar/line_fits.csv
      label: "Our line measurements: strengths, wavelengths, limits, quality of the fits"
    - path: findings/code/euclid-l015057-lensed-hidden-quasar/images.csv
      label: "Places and relative brightness of the three images; places of the two lens galaxies"
    - path: findings/code/euclid-l015057-lensed-hidden-quasar/ring_ridge.csv
      label: "Shape and brightness of the ring in the H band"
    - path: findings/code/euclid-l015057-lensed-hidden-quasar/lens_model.csv
      label: "Lens model: two fits, predicted images, magnifications"
    - path: findings/code/euclid-l015057-lensed-hidden-quasar/catalogues.csv
      label: "WISE, DECam, eROSITA, ASKAP and Euclid catalogue values"
    - path: findings/code/euclid-l015057-lensed-hidden-quasar/wise_lightcurve.csv
      label: "WISE brightness at 22 visits, 2013 to 2024"
    - path: findings/code/euclid-l015057-lensed-hidden-quasar/wise_controls.csv
      label: "The same scatter test for 21 sources of similar brightness nearby"
    - path: findings/code/euclid-l015057-lensed-hidden-quasar/results.json
      label: "Quoted numbers"
    - path: findings/code/euclid-l015057-lensed-hidden-quasar/searches.json
      label: "Log of the catalogue and literature searches"
    - path: findings/code/euclid-l015057-lensed-hidden-quasar/README.md
      label: "Data, method, limits, licences and acknowledgements"
  data_inputs: "Euclid DR1 combined and single-exposure spectra of objects -387160416525506942 and -387152453525503481 and MER mosaics of tile 102017293 (IRSA; address of the file in fit_lines.py); NEOWISE single exposures (IRSA); Legacy Surveys DR10 images and catalogue"
credit:
  observed_by: "ESA Euclid; NASA WISE and NEOWISE; Dark Energy Camera (Legacy Surveys DR10)"
  measured_by: "Josh Ludan, with AI agents (Claude), from public data"
  found_by: "Lens candidate: Euclid Collaboration (arXiv:2611.15883). Nature of the source: Josh Ludan, with AI agents (Claude)"
data:
  survey: "Euclid Wide Survey; WISE and NEOWISE; Legacy Surveys"
  release: "Euclid DR1; AllWISE and NEOWISE; Legacy Surveys DR10"
  usage_rules: "Euclid DR1: CC BY-NC 3.0 IGO, credit 'Data from ESA Euclid/Euclid Consortium/NASA/DR1-2026', DOI 10.57780/esa-d079c51. No Euclid spectra are copied here, only our measurements. The Euclid picture comes from the ECLIPSE lens catalogue release (Euclid Collaboration, doi:10.5281/zenodo.19654904), CC BY 4.0. DECam image: Legacy Surveys / D. Lang (Perimeter Institute), CC BY 4.0. WISE and NEOWISE: public NASA data. Full acknowledgements are in the README."
known_check:
  date: "2026-12-23"
  sources: ["SIMBAD", "NED", "VizieR (all catalogues)", "NASA ADS", "arXiv", "Zenodo", "Skydex"]
  result: "The lens candidate is published (arXiv:2611.15883, graded B, probable). Euclid's public redshift table lists 2.364 and 2.366 for its two spectra, both classed as galaxies. The WISE source is in two lists of active-nucleus candidates (arXiv:1509.07289, arXiv:1706.09901), and the south-east image is a quasar candidate with a redshift of 2.30 from its colours (arXiv:2206.08989). The lens catalogue's lens redshift from colours, 1.05, is flagged as unreliable. We found no earlier report of a hidden quasar here. Not reached: the ALMA and MAST archives, and Euclid papers still in preparation. Full log: findings/code/euclid-l015057-lensed-hidden-quasar/searches.json."
reported_to: "not yet"
---

## Plain-language summary

Two galaxies seem to bend the light of a far more distant object into a ring with three bright points, and that object is probably a quasar hidden behind dust. Lenses like this magnify the surroundings of a hidden black hole, which are normally too small to see.

## Introduction

The lens isn't our find: the Euclid DR1 lens catalogue (arXiv:2611.15883) lists EUCL-DR1-L015057, graded B (probable). Euclid's public tables already give the redshift, and the south-east image was already a quasar candidate by its colours (arXiv:2206.08989). A few lensed hidden quasars are known, such as FSC 10214+4724 (arXiv:astro-ph/9505013) and MG 2016+112 (arXiv:astro-ph/0106575).

## Methods

Euclid's spectra have no slit, so light from neighbours overlaps. Its exposures spread the light in opposite directions, so a neighbour's line jumps while the image's own line stays put. We fitted the five exposures that cover [O III] with separate light from each image, then again without a line from the south-east image. We compared WISE and DECam (Legacy Surveys DR10) with an average open quasar (arXiv:astro-ph/0601558) and modelled the lens as two elliptical masses.

## Results

**WISE independently shows an active nucleus,** 0.4″ from the lens. Its colours pass the usual limits (arXiv:1205.0811, arXiv:1208.2530). The two lens galaxies alone would be much bluer or, beyond redshift 1.2, much fainter. It faded by 0.1 to 0.2 mag since 2013; only 1 of 21 similar sources nearby varies as much.

**Euclid shows narrow lines at redshift 2.365.** The [O III] line stays within about 0.2″ of the south-east image, and the north-west image shows it at the same redshift to within 100 km/s.

| | South-east image | Ring and centre (blended) |
|---|---|---|
| [O III] 4960, 5008 Å (pair) | 39σ | 23σ (north-west image) |
| [Ne III] 3870 Å | 5.5σ | 6.3σ |
| Narrow Hβ | 2.5σ, [O III]/Hβ about 14 | 3.9σ |
| Broad Hβ, equivalent width | 2 ± 4 Å; other fits up to 11 ± 5 Å | not usable |
| The same for an average open quasar as bright as this image (arXiv:astro-ph/0105231) | 12 to 22 Å | |
| Read as Hα and [N II] at z = 1.57 | excluded (χ² 1,318, not 723, for 453 values) | |
| WISE W1−W2, W2−W3 | 1.03, 3.55 (all images together) | |
| DECam g, r, i, z (mag) | 21.15, 21.40, 21.10, 20.56 | 22.26, 21.89, 21.10, 20.27 |

**DECam shows too little visible light for an open quasar.** An average one as bright in WISE would outshine all images together 17 times in the g band. One as bright as the blue south-east image would give only 4% of the WISE light.

A faint eROSITA X-ray source (2.8″ away, error 4.3″) and a faint ASKAP radio source (1.8″) also fit an active nucleus, open or hidden.

## Discussion

- **"Hidden" is our reading.** It rests on the missing visible light and on [O III], at least twice as strong as any broad Hβ (average open quasar: 0.3 times). Broad Hβ alone doesn't decide: with half of this spectrum's light from neighbours, it disfavours an average open quasar at 2 to 5σ, or less in other fits. A quasar reddened by dust could look similar.
- **The south-east image is too bright:** 7 to 12 times in visible light, for our lens model, and about 1 mag bluer than the north-west image. Dust may dim the others, or scattered quasar light, young stars or a foreground object may add to it. Stars in the lens magnifying the core (microlensing) fit less well: [O III] would look weak, but is 9 times stronger than average.
- **Or two nuclei?** The south-east point could be a second active nucleus. Our rough lens model, fitted without it, expects an image 0.20″ away, but misses the north-east image by 0.4″ and predicts a bright northern point that isn't seen.
- **Missing:** a measured redshift of the lens galaxies.

A sharp spectrum of every image (for example VLT/ERIS) would settle it: one lensed quasar must show the same line ratios in all.
