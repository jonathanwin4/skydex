# Radio, CO and dust checks of HSC 44261340

Run order. Only the first step is needed to check the reported numbers.

1. `python3 verify.py` recomputes the results from the attached tables. It needs numpy.
2. `python3 measure.py cutouts` downloads about 9 MB of public cutouts and repeats the VLASS measurements for both NGC 3621 and NGC 7250, the CO intensity and the 1.3 mm flux. It needs numpy, scipy, astropy and requests.
3. `python3 cpapir_j.py cutouts` downloads one 52 MB image and repeats the J-band limit.
4. `python3 figure.py cutouts` draws the figure. It also needs matplotlib and Pillow.

## Method

- **Radio flux.** Cubic interpolation at the fixed ICRS position, divided by the response to a unit beam at the same pixel phase. The target responses are 0.96, 0.95 and 0.94.
- **Noise.** Standard deviation at a 5″ grid of positions inside the RC3 optical ellipse, after up to five rounds of 3σ clipping. The grid skips the inner 10″ around the star and 8″ around the nucleus. The stack noise is recomputed on the stacked controls.
- **Fake sources.** Beam-shaped sources of five times the stack noise, added to the images at 100 control positions. This does not test imaging losses or calibration errors.
- **Supernova curves.** `models.py` holds the published 5 GHz fits, scaled to 3 GHz. The SN 1993J curve steepens after 3,100 days ([Weiler et al.](https://arxiv.org/abs/0709.1136)). The faint II-P curve starts from the [early luminosity of SN 2004dj](https://doi.org/10.1086/430049) with an assumed 1/t decline.
- **CO.** Nearest pixel in the PHANGS broad-mask intensity and error maps. A_V = 2 N(H₂) / 1.87 × 10²¹ cm⁻², with N(H₂) = 2 × 10²⁰ × I(2–1) / 0.65. The error map depends on the velocity mask.
- **CO spectrum.** Nearest pixel of the public PHANGS combined cube, with the median at 50–300 km/s from 698.93 km/s subtracted. The wing search slides a 20 km/s window through that range and repeats the search at 116 control positions. In `wing_scan.csv` and `line_windows.csv`, `co21` is this cube, `cohi` the 12 m CO(2–1) data and `co10` the 12 m CO(1–0) data. The spectral cubes are not downloaded by `measure.py`.
- **Dust shell.** One temperature, optically thin or gray emission proportional to a Planck function times frequency to the power β, evaluated at 7.7 and 21 μm. It leaves out filter curves, silicate features and temperature gradients.

## Tables

- `photometry.csv`: flux at the star, control median and RMS for each VLASS visit and ALMA image, in μJy/beam.
- `vlass_controls.csv`: control positions and their flux in each visit.
- `positive_control.csv`: VLASS1QLCIR J111814.50−325129.1, published and measured flux.
- `co21_spectrum.csv`: brightness in K against velocity.
- `asas3_february_2008.csv`: V in the five ASAS-3 apertures. A value of 29.999 means not measured.
- `products.csv`: public image addresses.
