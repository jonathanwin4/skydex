# Protocol: do Milky Way reddening maps contain the dust of the supernova hosts that calibrate H0?

Hunt: resolve-hubble-tension. Written and hashed on 2026-12-24, before any reddening map was read at a ladder supernova.

## Question

Type Ia supernova magnitudes are corrected for Milky Way dust with maps built from far-infrared emission. A nearby
spiral also emits in the far infrared. If its emission stays in the map, the foreground is overestimated, the supernova
is made too bright, and H0 comes out too low when this happens more to calibrators than to Hubble-flow supernovae.

## Prior work, and what is left open

- Schlegel, Finkbeiner & Davis 1998 (SFD) replaced galaxies above F60 = 0.6 Jy by the median of a surrounding annulus. LMC, SMC
  and M31 were left in, and so were fainter galaxies.
- Planck 2013 XI: the tau353 map keeps point sources. E(B-V)xgal is fitted after masking 15 arcmin around known sources.
- Chiang & Menard 2019 found an H0 bias below 0.1% from background galaxies, with the distance offset set to zero at
  z = 0.02. Calibrators (z < 0.02) are therefore outside that test.
- Chiang 2023 (CSFD) removes background structure but keeps the SFD treatment of bright galaxies.
- Brout & Riess 2023 varied only the global scale of the map (4%).
- Dhawan et al. 2026 (arXiv:2612.05932) replaced SF11 by a Planck map and found H0 lower by 0.39 km/s/Mpc, without a cause.
- None of the 13 Skydex entries of this hunt (2026-12-24) tests foreground dust maps.

## Data

- Ladder: Pantheon+SH0ES table and STAT+SYS covariance. 77 calibrator light curves of 42 supernovae in 37 hosts,
  277 Hubble-flow light curves. H0 by generalised least squares. Cepheid distances are held fixed.
- Maps: `sfd` (0.86 x SFD), `csfd` (0.86 x CSFD), `p13tau` (Planck 2013 tau353 x 1.49e4), `p13xgal` (Planck 2013 E(B-V)xgal as
  published, 1.26 times steeper than 0.86 x SFD), `gnilc` (Planck GNILC tau353 x 1.49e4).
- Host fluxes: IRAS Revised Bright Galaxy Sample, 1.2 Jy survey, Faint Source Catalog. Radii: RC3.

## Measurement

Leakage = map value at the supernova minus the local foreground. The foreground is the median over antipodal pair means in
a ring starting at max(15, 1.25 R25 + offset + 9) arcmin and 20 arcmin wide. Each supernova gets 1000 control positions
2-6 deg away, shared by supernovae of one host and clear of SFD-removed sources within 8 arcmin. The mean of the controls is
subtracted. An overestimate dE changes the standardised magnitude by -K dE. K = 0.74 (range 0.57-0.94), from refitting
noise-free SALT2 light curves with a wrong foreground (`code/response.py`).

## What was seen before the freeze

- Host fluxes, radii, offsets, and the SFD "source removed" mask bit at the supernovae.
- The maps on galaxies more than 1 deg from every ladder supernova, on random sky, and at displaced positions.
- The published MWEBV column at 1267 Pantheon+ supernovae outside the ladder: it equals 0.86 x SFD.
- The published -0.39 shift and its sign.

No map value and no MWEBV value at a ladder supernova was read or printed.

## Forecast

Leakage law: A x 1e-9 F60 c^(1+g) x P, with c = min(F100/F60, 4) and P an exponential disc of scale 0.14 R25 convolved with the
beam. g = 2 for `p13tau`, because colder dust gives more optical depth per flux, and 0 elsewhere. A was measured for each map on
up to 393 bright and 1241 faint galaxies that host no ladder supernova. The scatter from galaxy to galaxy is about a factor 1.7.

| map | calibrator hosts, mean (mmag) | Hubble flow, mean (mmag) | dH0 (km/s/Mpc) | largest host (mmag) |
|---|---|---|---|---|
| sfd | +0.58 | +0.47 | -0.000 | NGC 1365 +4.3 |
| csfd | +0.89 | +0.14 | -0.016 | NGC 1365 +6.6 |
| p13xgal | +4.00 | +0.50 | -0.076 | NGC 1365 +29.0 |
| p13tau | +28.67 | +1.45 | -0.642 | NGC 1365 +115.5 |
| gnilc | +1.97 | +0.26 | -0.037 | NGC 1365 +14.3 |

## Hypotheses and decision rules

- **H1, Planck tau353 leaks at the calibrators.** Accepted if the inverse-variance weighted mean leakage over the 37 hosts has a
  one-sided rank p < 0.01 against the controls, and the leakage follows the forecast from host to host (permutation p < 0.01).
  The forecast is called successful if the slope of measured on forecast leakage lies between 0.5 and 2.
- **H2, SFD is clean enough for SH0ES.** Reported as a bias if |dH0| exceeds 3 times the control scatter. Otherwise reported as
  a 95% interval. "Clean enough" means that the interval at K = 0.94 lies within +-0.2 km/s/Mpc.
- **H3, leakage explains the published shift.** Sample: 29 calibrators of Dhawan et al. (their 33 minus the four that their text says
  fail the cuts; they use 27), and a Hubble-flow proxy with their surveys, redshift ceilings and Milky Way cut. K = 1.15 for
  their colour law. Accepted only if, for `p13tau` minus `sfd`, the host part and the total (host + foreground part) both lie
  between -0.20 and -0.60 km/s/Mpc, the host part exceeds the foreground part in size, and the host part has rank p < 0.01
  against displaced positions. They do not state which Planck product they used, so acceptance means "sufficient", not "proven".
- `csfd`, `p13xgal` and `gnilc` are secondary. The five p-values of the weighted mean are Holm-corrected.

## Controls

1. Displaced blank positions (above), for the ladder and for the sample of H3.
2. Forecasts permuted among hosts.
3. M31, left in SFD by design, must show a large excess in SFD. M33 and NGC 253, removed from SFD, must show none there and a
   large one in tau353.
4. Synthetic hosts injected at blank positions must be recovered.
5. At the ladder supernovae the published MWEBV must equal 0.86 x SFD to within 0.002 mag for 95% of rows.

Controls 3 and 4 do not use ladder positions and were run before the freeze (`results/controls_*.json`).

## Fixed variations

Ring start +5 arcmin; ring width 30 arcmin; no M101; no NGC 1365 (largest forecast); calibrators at |b| > 25 deg only; K = 0.57
and 0.94.

## Reporting

All five maps and all variations are reported whatever the outcome. Any step added after the freeze is labelled as such.
