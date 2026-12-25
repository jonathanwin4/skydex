# TIC 447960604: eleven versions of the fit

Errors are from the light curve only, for a fixed stellar radius of 0.771 R☉.

| Version | Rp/R* | Radius (R_Jup) | T14 (h) |
|---|---|---|---|
| **Adopted:** 1.0-px aperture | 0.1107 +0.0026 −0.0027 | 0.831 +0.019 −0.020 | 7.64 +0.12 −0.11 |
| 1.5-px aperture | 0.1088 +0.0027 −0.0028 | 0.817 +0.020 −0.021 | 7.64 +0.13 −0.12 |
| 2.0-px aperture | 0.1085 +0.0037 −0.0037 | 0.814 +0.028 −0.027 | 7.67 +0.15 −0.16 |
| PSF photometry, neighbours modelled | 0.1100 +0.0024 −0.0024 | 0.825 +0.018 −0.018 | 7.71 +0.11 −0.10 |
| Quadratic trend instead of a GP | 0.1098 +0.0023 −0.0024 | 0.824 +0.017 −0.018 | 7.63 +0.12 −0.11 |
| ±1.0 d window instead of ±1.5 d | 0.1105 +0.0028 −0.0028 | 0.829 +0.021 −0.021 | 7.64 +0.12 −0.11 |
| No Gaia prior on stellar density | 0.1109 +0.0028 −0.0027 | 0.832 +0.021 −0.020 | 7.62 +0.15 −0.14 |
| No prior on limb darkening | 0.1113 +0.0031 −0.0031 | 0.835 +0.023 −0.023 | 7.62 +0.13 −0.12 |
| Sector 8 alone | 0.1126 +0.0043 −0.0041 | 0.845 +0.032 −0.031 | 7.74 +0.19 −0.21 |
| Sector 36 alone | 0.1083 +0.0040 −0.0039 | 0.812 +0.030 −0.029 | 7.70 +0.18 −0.17 |
| Sector 110 alone | 0.1091 +0.0049 −0.0045 | 0.819 +0.037 −0.034 | 7.58 +0.14 −0.14 |

## Fake transits put into the same light curves (Rp/R* = 0.110)

| Sector | Number | Mean size error in Rp/R* | Scatter | Timing scatter | More than 30 min off |
|---|---|---|---|---|---|
| 8 | 40 | +0.0008 | 0.0032 | 6 min | 0 |
| 36 | 120 | −0.0005 | 0.0039 | 5 min | 0 |
| 110 | 40 | +0.0003 | 0.0025 | 4 min | 0 |

## Archive light curves, same model, single transit, no dilution correction

| Product | Mid-time (BTJD) | Rp/R* |
|---|---|---|
| QLP S8 | 1522.8603 | 0.1078 |
| TARS S8 | 1522.8624 | 0.1090 |
| ELEANOR S8 (corrected) | 1522.8625 | 0.1102 |
| TGLC S8 (PSF, aperture) | 1522.8567, 1522.8618 | 0.1140, 0.1184 |
| QLP S36 | 2286.0579 | 0.1052 |
| TARS S36 | 2286.0584 | 0.1068 |

TGLC removes the neighbours' light itself. No archive product covered Sector 110 on 2026-12-21.
