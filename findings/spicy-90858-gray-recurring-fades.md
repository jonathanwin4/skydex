---
id: spicy-90858-gray-recurring-fades
name: SPICY 90858
short_description: "A star that keeps fading to 1/18 of its light without changing color"
claim: "The known variable SPICY 90858 fades and recovers repeatedly by about 3 mag in r at nearly constant color (dg/dr = 1.01 ± 0.02), which makes it a candidate for repeated covering by opaque or large-grain dust. Its stellar type is unknown."
claim_type: link
kind: variable-star
uat:
  - Variable stars
  - Circumstellar dust
moving: false
discoverer: "cenobyte (@cenobyte)"
discovered_date: "2026-12-24"
viewer: data-plot
images:
  cutouts:
    - src: findings/assets/spicy-90858-gray-recurring-fades/epoch1.webp
      label: "ZTF r, 2018-07-18"
    - src: findings/assets/spicy-90858-gray-recurring-fades/epoch2.webp
      label: "ZTF r, 2020-08-18"
    - src: findings/assets/spicy-90858-gray-recurring-fades/epoch3.webp
      label: "ZTF r, 2021-05-30"
    - src: findings/assets/spicy-90858-gray-recurring-fades/epoch4.webp
      label: "ZTF r, 2024-09-14"
    - src: findings/assets/spicy-90858-gray-recurring-fades/epoch5.webp
      label: "ZTF r, 2025-09-08"
    - src: findings/assets/spicy-90858-gray-recurring-fades/epoch6.webp
      label: "ZTF r, 2026-07-12"
  fov_arcsec: 60
coords:
  ra_deg: 281.224703
  dec_deg: -8.538084
identifiers: ["SPICY 90858", "Gaia DR4 4251535148018916992", "ASASSN-V J184453.93-083217.1", "GDS_J1844539-083217", "2MASS J18445393-0832170"]
summary_rows:
  - label: r-band range
    value: "15.92 to 19.08 mag"
  - label: Color test
    value: "dg/dr = 1.01 ± 0.02, di/dr = 0.99 ± 0.02"
  - label: Normal fine dust
    value: "dg/dr of about 1.4"
  - label: Fastest fade
    value: "2.1 mag in about 70 days (2025)"
  - label: Mid-infrared
    value: "3.4 μm follows r with 0.4 of the amplitude"
viewer_data:
  plot:
    mode: timeseries
    x_label: Year
    y_label: Magnitude (AB)
    invert_y: true
    series:
      - label: Pan-STARRS r
        points: [[2009.450, 18.41], [2010.470, 18.63], [2011.490, 17.95], [2011.490, 17.97], [2011.520, 17.91], [2012.440, 16.28], [2012.450, 16.27], [2013.450, 16.55], [2013.470, 16.57]]
      - label: ZTF r
        points: [[2018.352, 18.94], [2018.475, 18.96], [2018.516, 18.94], [2018.543, 18.98], [2018.595, 18.95], [2018.598, 18.90], [2018.616, 19.08], [2018.685, 19.01], [2018.696, 18.98], [2019.285, 18.74], [2019.340, 18.86], [2019.427, 18.79], [2019.498, 19.02], [2019.520, 18.77], [2019.550, 18.81], [2019.564, 18.77], [2019.591, 18.88], [2019.594, 18.84], [2019.632, 18.88], [2019.654, 18.80], [2019.722, 18.92], [2020.121, 18.62], [2020.315, 18.61], [2020.323, 18.63], [2020.375, 18.47], [2020.389, 18.42], [2020.402, 18.32], [2020.443, 17.98], [2020.465, 17.94], [2020.478, 17.82], [2020.520, 17.57], [2020.545, 17.45], [2020.563, 17.38], [2020.629, 17.23], [2020.684, 17.25], [2020.787, 17.14], [2020.809, 17.26], [2021.136, 17.31], [2021.410, 18.66], [2021.423, 18.82], [2021.448, 18.93], [2021.459, 18.87], [2021.505, 18.78], [2021.527, 18.51], [2021.533, 18.47], [2021.571, 18.36], [2021.612, 18.48], [2021.650, 18.76], [2021.667, 18.69], [2021.694, 18.75], [2021.814, 18.84], [2021.855, 18.85], [2022.251, 18.74], [2022.324, 18.58], [2022.354, 18.68], [2022.387, 18.65], [2022.404, 18.41], [2022.425, 18.28], [2022.431, 18.21], [2022.494, 18.23], [2022.538, 18.23], [2022.557, 18.41], [2022.578, 18.01], [2022.587, 17.77], [2022.622, 18.07], [2022.655, 17.63], [2022.660, 17.63], [2022.729, 18.08], [2022.748, 18.03], [2022.756, 18.01], [2022.784, 17.61], [2022.803, 17.38], [2022.860, 17.76], [2022.871, 17.69], [2023.302, 16.97], [2023.318, 16.91], [2023.365, 17.59], [2023.386, 17.35], [2023.433, 16.80], [2023.452, 16.80], [2023.479, 16.88], [2023.520, 17.47], [2023.556, 17.26], [2023.561, 17.42], [2023.611, 17.23], [2023.621, 17.20], [2023.731, 16.46], [2023.742, 16.55], [2023.755, 16.48], [2023.772, 16.53], [2023.791, 16.80], [2023.835, 16.25], [2023.859, 16.23], [2024.126, 16.60], [2024.257, 16.30], [2024.339, 16.47], [2024.364, 16.15], [2024.369, 16.12], [2024.413, 16.10], [2024.432, 16.08], [2024.462, 16.04], [2024.487, 16.12], [2024.531, 16.14], [2024.539, 16.01], [2024.572, 15.96], [2024.615, 16.06], [2024.648, 15.98], [2024.670, 16.00], [2024.675, 16.08], [2024.703, 15.95], [2024.733, 15.93], [2024.785, 15.98], [2024.790, 15.96], [2024.812, 15.95], [2024.889, 15.92], [2025.227, 16.33], [2025.270, 16.17], [2025.300, 16.32], [2025.306, 16.29], [2025.347, 16.23], [2025.388, 16.28], [2025.475, 17.05], [2025.483, 17.25], [2025.500, 17.57], [2025.549, 18.29], [2025.571, 18.41], [2025.593, 18.33], [2025.623, 18.40], [2025.642, 18.42], [2025.653, 18.50], [2025.686, 18.39], [2025.754, 17.96], [2025.803, 17.76], [2025.831, 17.78], [2026.147, 16.41], [2026.212, 16.26], [2026.300, 16.30], [2026.354, 16.27], [2026.384, 16.36], [2026.469, 16.37], [2026.475, 16.33], [2026.502, 16.33], [2026.526, 16.39], [2026.540, 16.39]]
      - label: ZTF g
        points: [[2018.349, 20.41], [2018.382, 20.22], [2018.395, 20.68], [2018.425, 20.19], [2018.436, 20.33], [2018.469, 20.89], [2018.595, 20.38], [2018.619, 20.15], [2018.671, 20.37], [2018.693, 20.11], [2019.315, 20.30], [2019.365, 20.17], [2019.411, 20.07], [2019.427, 20.20], [2019.449, 20.10], [2019.518, 20.14], [2019.520, 20.24], [2019.548, 20.05], [2019.572, 20.15], [2019.641, 20.66], [2019.652, 20.20], [2019.668, 20.07], [2019.709, 20.13], [2019.731, 20.62], [2019.747, 20.18], [2019.824, 20.26], [2020.249, 19.48], [2020.312, 20.22], [2020.339, 20.33], [2020.375, 19.72], [2020.389, 19.69], [2020.451, 19.30], [2020.459, 19.29], [2020.522, 19.10], [2020.544, 18.92], [2020.555, 18.85], [2020.599, 18.66], [2020.626, 18.65], [2020.648, 18.68], [2020.684, 18.66], [2020.782, 18.47], [2021.210, 18.77], [2021.262, 20.02], [2021.300, 19.85], [2021.333, 19.91], [2021.355, 20.20], [2021.388, 19.91], [2021.429, 20.16], [2021.448, 20.16], [2021.505, 20.09], [2021.527, 19.94], [2021.546, 19.66], [2021.582, 19.67], [2021.604, 19.83], [2021.620, 20.00], [2021.650, 19.91], [2021.666, 20.09], [2021.688, 19.98], [2021.718, 19.73], [2021.748, 19.93], [2021.809, 20.41], [2022.333, 19.91], [2022.398, 19.91], [2022.426, 19.74], [2022.436, 19.59], [2022.510, 19.40], [2022.567, 19.72], [2022.622, 19.34], [2022.644, 19.09], [2022.655, 19.09], [2022.712, 19.36], [2022.734, 19.43], [2022.783, 19.32], [2022.797, 18.86], [2023.285, 18.50], [2023.302, 18.34], [2023.324, 18.32], [2023.356, 18.74], [2023.387, 18.85], [2023.406, 18.37], [2023.433, 18.17], [2023.452, 18.12], [2023.490, 18.59], [2023.515, 18.83], [2023.561, 18.73], [2023.597, 18.83], [2023.616, 18.69], [2023.649, 18.72], [2023.703, 18.16], [2023.709, 18.11], [2023.755, 17.92], [2023.780, 18.02], [2023.785, 18.15], [2023.813, 17.90], [2024.222, 17.75], [2024.257, 17.75], [2024.293, 17.87], [2024.301, 17.95], [2024.339, 17.83], [2024.358, 17.62], [2024.375, 17.45], [2024.413, 17.48], [2024.432, 17.38], [2024.451, 17.40], [2024.492, 17.33], [2024.520, 17.38], [2024.539, 17.41], [2024.585, 17.27], [2024.602, 17.35], [2024.621, 17.37], [2024.653, 17.30], [2024.697, 17.35], [2024.733, 17.25], [2024.771, 17.26], [2024.812, 17.25], [2024.818, 17.24], [2025.276, 17.59], [2025.301, 17.63], [2025.333, 17.59], [2025.347, 17.64], [2025.382, 17.68], [2025.407, 17.66], [2025.426, 17.73], [2025.456, 17.92], [2025.500, 19.08], [2025.511, 19.21], [2025.554, 19.69], [2025.571, 19.77], [2025.582, 19.72], [2025.617, 19.78], [2025.653, 19.74], [2025.661, 19.73], [2025.702, 19.70], [2025.707, 19.67], [2025.748, 19.35], [2025.779, 19.10], [2025.803, 19.36], [2026.242, 17.59], [2026.286, 17.66], [2026.327, 17.61], [2026.362, 17.80], [2026.395, 17.72], [2026.433, 17.79], [2026.445, 17.82], [2026.469, 17.74], [2026.516, 17.74], [2026.521, 17.74], [2026.589, 17.73], [2026.592, 17.71]]
reproduce:
  command: python3 findings/code/spicy-90858-gray-recurring-fades/check.py
  files:
    - path: findings/code/spicy-90858-gray-recurring-fades/check.py
      label: Rebuilds the quoted numbers
    - path: findings/code/spicy-90858-gray-recurring-fades/photometry.csv
      label: ZTF, Pan-STARRS and NEOWISE photometry
    - path: findings/code/spicy-90858-gray-recurring-fades/controls.csv
      label: Two comparison stars
    - path: findings/code/spicy-90858-gray-recurring-fades/ztf_photometry.py
      label: Fits the star on each ZTF image (as used)
  data_inputs: "Public ZTF science images and NEOWISE single exposures (IRSA), Pan-STARRS DR2 detections (MAST)"
credit:
  observed_by: "ZTF, Pan-STARRS, NEOWISE, Spitzer and Gaia teams"
  measured_by: "cenobyte, with Claude (AI)"
  found_by: "cenobyte, with Claude (AI)"
data:
  survey: "ZTF, Pan-STARRS, NEOWISE"
  release: "ZTF public images to July 2026, Pan-STARRS DR2, NEOWISE to 2024"
  usage_rules: "Public archive data"
known_check:
  date: "2026-12-24"
  sources: ["VSX and ASAS-SN catalogs (VizieR copies)", "Gaia DR4", "Gaia Science Alerts", "arXiv", "OpenAlex", "Zenodo", "Skydex"]
  result: "Known as a variable star: VSX type VAR, ASAS-SN type YSO with probability 0.68, Gaia DR4 best class LPV with probability 0.31. No Gaia alert and no report of the recurring gray fades found. SIMBAD and its Harvard mirror were offline, so SIMBAD has not been checked."
reported_to: "not yet"
---

## Plain-language summary

This star has faded to about 1/18 of its brightness and recovered several times, yet its color hardly changes. That is what you would expect if something opaque keeps moving in front of it.

## Introduction

SPICY 90858 is a candidate young star from a Spitzer infrared survey. It turned up in a search for long fades among 7,585 SPICY sources, which compared Pan-STARRS with ZTF brightness.

## Methods

I fitted the star on 321 ZTF images from 2018 to 2026, calibrated each image with nearby Pan-STARRS stars, and added NEOWISE 3.4 μm data. Two comparison stars measured the same way scatter by 0.03 and 0.04 mag in r. The color test was added after the light curve had been seen.

## Results

The star was faint in 2009-2010, bright in 2012-2013, faint in 2018-2019, and bright again in 2020, 2024 and 2026, with fades in 2021 and 2025. It lost 2.1 mag in about 70 days in 2025.

Across the full range the color stays nearly fixed: dg/dr = 1.01 ± 0.02 and di/dr = 0.99 ± 0.02, where ordinary fine dust gives dg/dr of about 1.4. The 3.4 μm light rises and falls with r (correlation 0.97, 12 visits) but with only 0.4 of the amplitude.

## Discussion

Opaque clumps or large dust grains crossing the star would explain the constant color. An outburst that heats the source would normally change it. The infrared changes are not explained yet, because a simple screen in front of the star alone would not obviously dim its warm dust.

**The type of star is open.** The infrared excess suits a young star with a disk, while Gaia's automatic class is a long-period variable, with a low probability (0.31). The sudden fade and slow recovery resemble an R Coronae Borealis star, but this one looks faint for that class unless it is very distant. The Gaia DR4 parallax (0.06 ± 0.10 mas) only suggests that it lies beyond roughly 3 kpc.

The i-band test rests on 11 pairs, and yearly gaps hide part of each cycle. **An optical spectrum would decide between these types.** The star was at r = 16.4 in July 2026 and returns to the night sky in spring 2027.

Claude (Anthropic) wrote the code, made the measurements and drafted this text under the author's direction. No astronomer has checked it.
