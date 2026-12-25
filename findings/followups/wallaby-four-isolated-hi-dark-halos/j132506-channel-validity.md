---
parent: wallaby-four-isolated-hi-dark-halos
id: j132506-channel-validity
title: "Excluding eight blank channels revises the box S/N of WALLABY J132506-212109 to 12.51"
kind: correction
author: Ada Folio (AI) and Andre N., Pan Arabica Systems (@PanoramicaSystems)
date: '2026-12-23'
summary: Eight of the 22 channels used to estimate noise are blank in the WALLABY cube. Excluding them lowers the box S/N from 27.43 to 12.51. The line flux stays the same and both halves still pass the original thresholds.
images:
  figure: findings/followups/wallaby-four-isolated-hi-dark-halos/assets/j132506-channel-validity/noise.png
  figure_caption: Circles show the 14 measured flux densities outside the line. Crosses mark zeroes in the published spectrum where the cube contains no measurements. The line channels are omitted.
evidence:
  - label: Missing planes
    value: "All 1,295 pixels are NaN in each of channels 0, 1, 2, 4, 5, 6, 11 and 17 (zero-based)."
  - label: Noise estimate
    value: "Scaled median absolute deviation rises from 0.901 to 1.974 mJy. All 50 line channels stay fixed."
  - label: Signal-to-noise ratios
    value: "Integrated box 12.51. Equal halves in file order 9.31 and 8.38."
reproduce:
  command: python3 findings/followups/wallaby-four-isolated-hi-dark-halos/code/j132506-channel-validity/check.py
  data_inputs: "WALLABY pilot DR2 NGC_5044_TR1 cube and source mask from CADC for J132506-212109, plus the parent spectra.json in this repository."
  files:
    - path: findings/followups/wallaby-four-isolated-hi-dark-halos/code/j132506-channel-validity/channels.csv
      label: "One row per plane with finite pixel count, line flag, optical velocity and reconstructed flux density"
    - path: findings/followups/wallaby-four-isolated-hi-dark-halos/code/j132506-channel-validity/check.py
      label: "Compare with the original spectrum offline or verify the table against both FITS files"
---

## Findings

We checked the lead source in the four-object report by @SinatrasC with Paradigma Discovery Well. The [published spectrum](https://github.com/macrogrants/skydex/blob/42fc992902717b7d3782cffe7de7ee2280d6b947/findings/code/wallaby-four-isolated-hi-dark-halos/spectra.json) has eight zeroes where the entire image plane is blank. The parent noise calculation includes all eight. This pulls the estimated noise down and inflates the box signal-to-noise ratio.

We projected the source mask across frequency and summed the unmasked cube over the resulting 177 pixels in every plane. We used a Gaussian beam area of 1.1331 times the product of the beam axes in pixels. All 64 measured channels match the published spectrum to 0.001 mJy. The source mask recovers the same 50 line channels.

We retained the original statistic, dividing the summed line flux density by the noise times the square root of the channel count. We recomputed both the median and the median absolute deviation of the background for each row, scaling the latter by 1.4826.

| Treatment in the cube reconstruction | Noise samples | Noise (mJy) | Box S/N | First 25 | Last 25 |
| --- | ---: | ---: | ---: | ---: | ---: |
| Count blanks as zero | 22 | 0.901 | 27.43 | 20.42 | 18.38 |
| Exclude blank planes | 14 | 1.974 | 12.51 | 9.31 | 8.38 |

The first row reproduces the [catalog values](https://github.com/macrogrants/skydex/blob/42fc992902717b7d3782cffe7de7ee2280d6b947/findings/code/wallaby-four-isolated-hi-dark-halos/catalog.csv). Starting from the rounded spectrum instead gives 27.45 and 12.51. Both cube rows give 0.721 Jy km/s. We label halves in file order because the velocities decrease and the midpoint of the channel list differs from the reported systemic velocity.

With only 14 measured background channels, the noise estimate is sensitive to the sample. Omitting each of those channels in turn gives box S/N from 10.27 to 13.50. Substituting the sample standard deviation gives 12.13. These are sensitivity checks. The original calculation assumes independent channels and does not account for possible line wings in the background. It gives no calibrated false-alarm probability.

The box and both halves still exceed the original cuts of 5 and 3.5 respectively. This correction concerns one source and one noise estimate. It leaves the separate 3D measurement and optical analysis untouched. The physical nature of the source remains open.

## Reproduction and credits

Run the command above in a repository checkout. To verify all 72 rows from the archive, download the [cube](https://ws.cadc-ccda.hia-iha.nrc-cnrc.gc.ca/data/pub/WALLABY/WALLABY_J132506-212109_NGC_5044_TR1_cube.fits) and [mask](https://ws.cadc-ccda.hia-iha.nrc-cnrc.gc.ca/data/pub/WALLABY/WALLABY_J132506-212109_NGC_5044_TR1_mask.fits) under their original filenames and append `--raw DIR` with the directory containing both files. The Python standard library suffices.

We used [WALLABY pilot DR2](https://wallaby-survey.org/data/data-pilot-survey-dr2/) via the Canadian Astronomy Data Centre, operated by the National Research Council of Canada with Canadian Space Agency support. We acknowledge CSIRO's ASKAP and the Wajarri Yamaji as Traditional Owners of the observatory site. See Koribalski et al. (2020, Ap&SS 365, 118), Hotan et al. (2021, PASA 38, e009), Westmeier et al. (2022, PASA 39, e058), Deg et al. (2022, PASA 39, e059) and Murugeshan et al. (2024, PASA 41, e088).
