---
id: planck-dust-map-supernova-host-leakage-h0
name: "Supernova-host dust in Planck's Milky Way dust maps"
short_description: "A Planck dust map counts supernova host galaxies as Milky Way dust, which would fake a lower Hubble constant"
claim: "At the 37 galaxies that calibrate H0 for SH0ES, the Planck 2013 tau353 reddening map still contains the galaxies' own dust, 0.028 mag on average and 0.133 mag at SN 2011fe. Used at the supernova positions it would lower H0 by 0.66 ± 0.09 km/s/Mpc, against 0.64 forecast from infrared fluxes before unblinding, while the SFD map that SH0ES uses is clean (+0.02 ± 0.06)."
claim_type: catalog audit
kind: "distance-ladder systematics test (Milky Way dust maps)"
uat:
  - Hubble constant
  - Interstellar dust extinction
  - Type Ia supernovae
moving: false
hunt: resolve-hubble-tension
discoverer: "Antoine Boubée (@Ekeichi)"
discovered_date: "2026-12-24"
viewer: data-plot
viewer_data:
  plot:
    mode: scatter
    x_label: "Excess forecast from the host's infrared flux, E(B-V) (mag)"
    y_label: "Excess found at the supernova, E(B-V) (mag)"
    y_ref: 0
    series:
      - label: "Planck 2013 tau353 map (33 hosts, 4 in bright cirrus left out)"
        points: [[0, 0.0068, 0.0067], [0, 0.0029, 0.0038], [0.0013, 0.0059, 0.0045], [0.0014, 0.0098, 0.0083], [0.0031, 0.0085, 0.0051], [0.0047, 0.0052, 0.018], [0.0059, 0.0227, 0.0046], [0.0068, 0.0016, 0.0044], [0.0082, 0.0215, 0.0039], [0.0107, -0.0024, 0.0047], [0.0108, 0.0179, 0.018], [0.0113, 0.0203, 0.0066], [0.0126, 0.0108, 0.0081], [0.0137, 0.0132, 0.0052], [0.0148, 0.0378, 0.0044], [0.0157, 0.0093, 0.0105], [0.018, 0.0191, 0.0053], [0.0194, 0.0341, 0.0086], [0.0211, 0.0081, 0.0298], [0.0215, 0.0248, 0.0058], [0.0227, 0.011, 0.0038], [0.0242, 0.053, 0.0044], [0.0251, -0.0006, 0.0258], [0.0261, 0.0336, 0.0209], [0.0263, 0.0191, 0.0046], [0.0269, 0.0107, 0.0102], [0.0334, 0.0288, 0.0039], [0.0546, 0.0436, 0.0109], [0.086, 0.0955, 0.0043], [0.0983, 0.1333, 0.0041], [0.1052, 0.0691, 0.0206], [0.1092, 0.0371, 0.0149], [0.1155, 0.1717, 0.0041]]
      - label: "SFD map, used by SH0ES (same hosts)"
        points: [[0, 0.0005, 0.0038], [0, 0.0011, 0.0016], [0.0013, 0.0004, 0.0031], [0.0014, 0.0034, 0.0052], [0.0031, 0.0007, 0.002], [0.0047, -0.0052, 0.0124], [0.0059, -0.0011, 0.0023], [0.0068, -0.0011, 0.0024], [0.0082, -0.0004, 0.0019], [0.0107, -0.0022, 0.0031], [0.0108, -0.0039, 0.0102], [0.0113, -0.0026, 0.0031], [0.0126, -0.0014, 0.0028], [0.0137, -0.0002, 0.0031], [0.0148, 0.0009, 0.0026], [0.0157, 0.0033, 0.0067], [0.018, -0.0008, 0.003], [0.0194, 0.0024, 0.0055], [0.0211, 0.0003, 0.0163], [0.0215, 0.0017, 0.0022], [0.0227, 0.0009, 0.0013], [0.0242, -0.0013, 0.0019], [0.0251, -0.0084, 0.0132], [0.0261, 0.0073, 0.0111], [0.0263, 0.0014, 0.0025], [0.0269, -0.0019, 0.0059], [0.0334, -0.0006, 0.0018], [0.0546, 0.0005, 0.007], [0.086, 0.0026, 0.0014], [0.0983, -0.0015, 0.002], [0.1052, -0.0054, 0.0142], [0.1092, -0.0202, 0.01], [0.1155, 0.0065, 0.0014]]
      - label: "Forecast frozen beforehand"
        points: [[0, 0], [0, 0], [0.0013, 0.0013], [0.0014, 0.0014], [0.0031, 0.0031], [0.0047, 0.0047], [0.0059, 0.0059], [0.0068, 0.0068], [0.0082, 0.0082], [0.0107, 0.0107], [0.0108, 0.0108], [0.0113, 0.0113], [0.0126, 0.0126], [0.0137, 0.0137], [0.0148, 0.0148], [0.0157, 0.0157], [0.018, 0.018], [0.0194, 0.0194], [0.0211, 0.0211], [0.0215, 0.0215], [0.0227, 0.0227], [0.0242, 0.0242], [0.0251, 0.0251], [0.0261, 0.0261], [0.0263, 0.0263], [0.0269, 0.0269], [0.0334, 0.0334], [0.0546, 0.0546], [0.086, 0.086], [0.0983, 0.0983], [0.1052, 0.1052], [0.1092, 0.1092], [0.1155, 0.1155]]
images:
  cutout: findings/assets/planck-dust-map-supernova-host-leakage-h0/maps.webp
  cutout_label: "Left SFD, right Planck tau353. 90 arcmin wide, N up, E left. Circles: supernovae"
  crosshair: false
  fov_arcsec: null
coords:
  ra_deg: null
  dec_deg: null
  epoch_mjd: null
identifiers: []
summary_rows:
  - label: "H0 shift, SFD (used by SH0ES)"
    value: "+0.02 km/s/Mpc"
    dim: "± 0.06"
  - label: "H0 shift, Planck tau353"
    value: "-0.66 km/s/Mpc"
    dim: "± 0.09, forecast -0.64"
  - label: "E(B-V) at SN 2011fe"
    value: "0.143 in Planck tau353"
    dim: "0.008 in SFD"
  - label: "Published shift of -0.39"
    value: "not explained"
    dim: "leak gives -1.3 ± 0.3 (tau353) or -0.13 ± 0.14 (xgal)"
reproduce:
  command: python3 findings/code/planck-dust-map-supernova-host-leakage-h0/code/check.py
  files:
    - path: findings/code/planck-dust-map-supernova-host-leakage-h0/README.md
      label: "How to check the numbers or rerun everything"
    - path: findings/code/planck-dust-map-supernova-host-leakage-h0/protocol.md
      label: "Decision rules and forecast, frozen before any map was read at a ladder supernova"
    - path: findings/code/planck-dust-map-supernova-host-leakage-h0/protocol.sha256
      label: "Hash of the protocol"
    - path: findings/code/planck-dust-map-supernova-host-leakage-h0/protocol.tsr
      label: "Third-party timestamp of that hash (RFC 3161)"
    - path: findings/code/planck-dust-map-supernova-host-leakage-h0/code/check.py
      label: "Recomputes the headline numbers and the three decisions, no download needed"
    - path: findings/code/planck-dust-map-supernova-host-leakage-h0/code/analysis.py
      label: "Excess at each supernova, blank-sky controls and effect on H0"
    - path: findings/code/planck-dust-map-supernova-host-leakage-h0/code/training.py
      label: "Leakage law measured on galaxies that host no ladder supernova"
    - path: findings/code/planck-dust-map-supernova-host-leakage-h0/code/dhawan.py
      label: "Test of the published 0.39 shift"
    - path: findings/code/planck-dust-map-supernova-host-leakage-h0/code/controls.py
      label: "Known galaxies and injected synthetic hosts"
    - path: findings/code/planck-dust-map-supernova-host-leakage-h0/code/hi_check.py
      label: "Milky Way hydrogen check, added after the freeze"
    - path: findings/code/planck-dust-map-supernova-host-leakage-h0/code/independent_check.py
      label: "Same Planck values read with dustmaps"
    - path: findings/code/planck-dust-map-supernova-host-leakage-h0/results/hosts_p13tau.csv
      label: "37 hosts: measured excess, error and forecast in Planck tau353"
    - path: findings/code/planck-dust-map-supernova-host-leakage-h0/results/leak_p13tau.csv
      label: "354 ladder light curves in Planck tau353, with their weight in H0"
    - path: findings/code/planck-dust-map-supernova-host-leakage-h0/results/leak_sfd.csv
      label: "The same rows in SFD"
    - path: findings/code/planck-dust-map-supernova-host-leakage-h0/results/dhawan_p13tau.csv
      label: "Calibrators of arXiv:2612.05932 in Planck tau353"
  repo: null
  data_inputs: "Planck 2013 thermal dust model R1.20 and GNILC R2.01 (IRSA), SFD 1998, CSFD (Zenodo 8207175), HI4PI (LAMBDA), Pantheon+SH0ES data release, IRAS RBGS, 1.2 Jy and Faint Source catalogues, RC3. Paths in README.md"
credit:
  observed_by: "ESA Planck; IRAS and COBE/DIRBE; the supernova surveys compiled by Pantheon+; the HST SH0ES team"
  measured_by: "Map, light-curve and Cepheid teams (maps, magnitudes, distances); excess and H0 shifts measured by Antoine Boubée, with AI-assisted code (Claude)"
  found_by: "Antoine Boubée"
data:
  survey: "Planck; SFD (IRAS and COBE/DIRBE); Pantheon+SH0ES"
  release: "Planck 2013 R1.20 and GNILC R2.01; SFD 1998; CSFD 2023; Pantheon+SH0ES 2022"
  usage_rules: "Public data; the attached tables are derived measurements"
known_check:
  date: "2026-12-24"
  sources: ["Skydex index and the 13 entries of this hunt", "arXiv", "OpenAlex", "Zenodo", "web search", "Schlegel et al. 1998", "Planck 2013 results XI", "Dalcanton et al. 2015 (arXiv:1509.06988)", "Chiang & Menard 2019 (arXiv:1808.03294)", "Brown & Walker 2021 (doi:10.3847/1538-3881/ac32cb)", "Brout & Riess 2023 (arXiv:2311.08253)", "Chiang 2023 (arXiv:2306.03926)", "Local Distance Network (arXiv:2510.23823)", "Dhawan et al. 2026 (arXiv:2612.05932)"]
  result: "The general problem was known. Brown & Walker (2021) list 95 galaxies that contaminate SFD, three of them hosts used here, and note by eye that Planck is worse. I found no published size for the effect at the H0 calibrators in the Planck maps, and no estimate of its effect on H0. ADS was not searched."
reported_to: "not yet"
---

## Plain-language summary
Before exploding stars are used to measure how fast the universe expands, their light is corrected for dust in our own galaxy, read off a map of the glowing sky. One Planck map also picks up the dust of the galaxies where the stars exploded, which would make the Hubble constant look smaller than it is, but the older map behind the leading measurement is clean enough for this not to matter.

## Introduction
If a map counts a host galaxy as Milky Way dust, the supernova is over-corrected and H0 comes out too low. [Brown & Walker (2021)](https://doi.org/10.3847/1538-3881/ac32cb) listed 95 galaxies that likely contaminate the standard SFD map and noted by eye that Planck is worse. [Dhawan et al. (2026)](https://arxiv.org/abs/2612.05932) saw H0 drop by 0.39 km/s/Mpc with a Planck map, without giving a cause.

## Methods
I compared five maps at the Pantheon+SH0ES supernovae with the sky just outside each host, and passed the excess through the published covariance to H0. The forecast for each host came from its infrared flux and a law measured on about 1,600 other galaxies. Forecast and decision rules were timestamped before any map was read at these supernovae. Controls were 1,000 blank positions per supernova, forecasts shuffled among hosts, and a second software package.

## Results

| Map | Excess at SN 2011fe (mag) | H0 shift (km/s/Mpc) |
|---|---|---|
| SFD (used by SH0ES) | -0.002 | +0.02 ± 0.06 |
| CSFD | +0.001 | -0.01 ± 0.06 |
| Planck GNILC | +0.068 | -0.03 ± 0.06 |
| Planck E(B-V)xgal | +0.107 | -0.06 ± 0.08 |
| Planck tau353 | +0.133 | -0.66 ± 0.09 |

In tau353 the excess follows the forecast from host to host (slope 1.10 ± 0.07, shuffled p = 0.0001). Its H0 shift runs from -0.51 to -0.83 depending on the filters used. For SFD the widest 95% interval is -0.12 to +0.17, about 3% of the tension at most. The other four maps also leak a little on a noise-weighted average (0.0008 mag in SFD, 0.009 in xgal), without a measurable effect on H0. Milky Way hydrogen shows no excess at M101, so the Planck signal belongs to that galaxy.

## Discussion
My third prediction, that this leak explains the shift of Dhawan et al., failed: for 29 of the 33 calibrators they list (they use 27), tau353 would lower H0 by 1.3 ± 0.3. A check made after unblinding suggests why. Their median colour change, -0.012, looks more like Planck's E(B-V)xgal map (-0.014 expected) than tau353 (-0.007), and that map would lower H0 by only 0.13 ± 0.14. Their E(B-V) for SN 2011fe would settle it: 0.01 without a leak, 0.08 in GNILC, 0.12 in xgal, 0.14 in tau353.

The response of the light-curve fit is simulated, but its brightness-to-colour ratio (3.8) agrees with their real light curves (3.75). Cepheid distances are held fixed. I found Brown & Walker after unblinding, so the frozen protocol does not cite them.
