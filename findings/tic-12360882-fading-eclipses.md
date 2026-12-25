---
id: tic-12360882-fading-eclipses
name: "TIC 12360882: the eclipses of a binary with a Gaia DR4 outer orbit are fading fast"
short_description: "Both eclipses of a 5-day pair with a 340-day Gaia orbit lost about two thirds of their depth in 2018-2025"
claim: "The primary eclipse of the 4.973-day eclipsing binary TIC 12360882 fell from 0.41-0.42 deep in 2018 to 0.11-0.13 in 2024 in ZTF, and the secondary from 0.23 to 0.09 by 2025, with TESS showing the same steady decline and a fixed eclipse spacing; together with its 340-day Gaia DR4 astrometric orbit this points to precession of the binary's orbit driven by a third star, and the primary eclipse should be under about 0.06 deep, possibly gone, by mid-2027."
claim_type: link
uat:
  - Eclipsing binary stars
  - Trinary stars
  - Orbital evolution
  - Light curves
kind: "eclipsing binary with changing eclipse depth (probable precession in a triple star)"
moving: false
discoverer: "Dimitrios Kapsoulis (@jimkaps), with Claude (Anthropic)"
discovered_date: "2026-12-20"
viewer: data-plot
viewer_data:
  plot:
    mode: scatter
    x_label: "Year"
    y_label: "Eclipse depth (fraction of light lost)"
    series:
      - label: "ZTF g and r, primary eclipse (2018-2024)"
        points: [[2018.69, 0.406], [2018.69, 0.42], [2019.7, 0.339], [2019.72, 0.355], [2020.75, 0.289], [2020.76, 0.309], [2021.53, 0.25], [2021.59, 0.354], [2024.46, 0.114], [2024.74, 0.126]]
      - label: "ZTF g and r, secondary eclipse (2018-2025)"
        points: [[2018.38, 0.228], [2018.41, 0.231], [2019.47, 0.212], [2020.42, 0.189], [2020.45, 0.201], [2021.47, 0.202], [2022.44, 0.154], [2022.49, 0.195], [2023.5, 0.137], [2024.49, 0.12], [2024.54, 0.119], [2025.57, 0.086], [2025.59, 0.088]]
      - label: "TESS QLP, primary eclipse (2019-2024)"
        points: [[2019.58, 0.345], [2019.64, 0.345], [2021.59, 0.262], [2022.63, 0.212], [2024.12, 0.159], [2024.57, 0.149], [2024.64, 0.145]]
      - label: "TESS QLP, secondary eclipse (2019-2024)"
        points: [[2019.58, 0.235], [2019.64, 0.237], [2021.59, 0.196], [2022.63, 0.171], [2024.12, 0.139], [2024.57, 0.132], [2024.64, 0.129]]
      - label: "Gaia DR4 G, primary eclipse (2018-2019)"
        points: [[2018.97, 0.373]]
images:
  cutout: null
  cutout_label: null
  fov_arcsec: 60
  survey: auto
  blink_surveys: []
  scale_label: null
  figure: null
  figure_caption: null
coords:
  ra_deg: 304.60927
  dec_deg: 41.84714
  epoch_mjd: null
identifiers: ["TIC 12360882", "Gaia DR4 2068619256656310144", "Gaia DR3 2068619256656310144"]
summary_rows:
  - label: "Eclipsing pair"
    value: "4.97319 d, G = 13.0, eccentric (secondary at phase 0.302)"
  - label: "Gaia DR4 outer orbit"
    value: "340.4 +/- 2.1 d, e = 0.44 +/- 0.15, i = 75 +/- 6 deg (astrometry)"
  - label: "Primary eclipse depth (ZTF)"
    value: "0.41-0.42 (2018) to 0.11-0.13 (2024); -0.046 +/- 0.005 per year"
  - label: "Prediction"
    value: "Primary under about 0.06 deep, possibly gone, in TESS sectors 120-121 (mid-2027)"
reproduce:
  command: cd findings/code/tic-12360882-fading-eclipses && python3 fade.py
  files:
    - path: findings/code/tic-12360882-fading-eclipses/fade.py
      label: "Measures every depth, fits the trends, predicts the 2027-2028 depths and draws the figures"
    - path: findings/code/tic-12360882-fading-eclipses/ztf_g.csv
      label: "ZTF g light curve (IRSA, downloaded 20 December 2026)"
    - path: findings/code/tic-12360882-fading-eclipses/ztf_r.csv
      label: "ZTF r light curve (IRSA, downloaded 20 December 2026)"
    - path: findings/code/tic-12360882-fading-eclipses/gaia_epoch_photometry.csv
      label: "Gaia DR4 G-band epoch photometry"
    - path: findings/code/tic-12360882-fading-eclipses/tess_sector_fits.csv
      label: "Two-eclipse fit of each TESS QLP sector (depths, widths, phases)"
  repo: "https://doi.org/10.5281/zenodo.25571914"
  data_inputs: "ZTF light curves (NASA/IPAC IRSA); TESS QLP light curves (MAST); Gaia DR4 epoch photometry (bulk files) and nss_two_body_orbit (ESA Gaia Archive)"
credit:
  observed_by: "ZTF; NASA TESS; ESA Gaia"
  measured_by: "Eclipse depths measured by Claude (Anthropic) for Dimitrios Kapsoulis; Gaia DPAC (orbit and photometry); QLP team (TESS light curves)"
  found_by: "Dimitrios Kapsoulis, with Claude (Anthropic), in a search of 310 Gaia DR4 triple candidates for changing eclipses. The eclipses, the Gaia orbit and a triple-candidate listing were published before; see Known check."
data:
  survey: "ZTF; TESS; Gaia"
  release: "ZTF public light curves; TESS QLP; Gaia DR4"
  usage_rules: "Public data; no proprietary pixels used"
known_check:
  date: "2026-12-23"
  sources: ["Zenodo: files of 2,313 records from December 2026 (5,823 files) and of 472 records posted 19-23 December (1,882 files), including zip and gzip contents and PDF text", "Skydex repository and pull requests, by identifier", "VSX and all VizieR catalogues within 3 arcsec", "GitHub code, issue and pull-request search", "OpenAlex and arXiv"]
  result: "No earlier report of the eclipse depth change found. VSX lists the star as an eclipsing binary from Gaia DR3 with a period of 3.316 d (wrong); it is in variable-star catalogues from ZTF, ATLAS, NSVS and KELT, a TESS ellipsoidal-candidate list and a table of odds for Gaia DR4 eclipsing binaries (Zenodo 25490817). Roberts 2026 (Zenodo 25456074) lists it among 520 triple candidates from TESS eclipse timing; Boubee 2026 (Zenodo 25456684) used it as a test case without cataloguing it. Neither mentions the depth. Zenodo files over 150 MB were not read."
reported_to: "Zenodo doi:10.5281/zenodo.25571914 (2026-12-23, not peer reviewed)"
---

## Evidence
- ZTF (sharp images; the only star within 10 arcsec is 6 magnitudes fainter, 0.4% of the light), depth per season with phase and width fixed from TESS. Primary: 0.406 +/- 0.015 (r, 2018.7) and 0.420 +/- 0.022 (g) down to 0.114 +/- 0.019 (r, 2024.5) and 0.126 +/- 0.012 (g, 2024.7). Secondary: 0.231 +/- 0.006 (r, 2018.4) down to 0.086 +/- 0.014 (r, 2025.6).
- Straight-line fits to ZTF: -0.046 +/- 0.005 per year (primary) and -0.019 +/- 0.001 per year (secondary). A constant depth gives chi2 410 (10 seasons) and 211 (13 seasons), against 36 and 11 for the lines.
- TESS QLP, seven sectors from 2019 to 2024: primary 0.345 to 0.145, secondary 0.235 to 0.129, declining smoothly; within about 0.03 of ZTF at the same dates.
- Gaia DR4 photometry: 0.37 +/- 0.02 near mid-primary in 2018-2019. In 2014-2017 Gaia caught only the eclipse sides, where the star was 7-13% fainter at four points, more than the 2019 eclipse shape predicts there (4-12%) and far more than the 2024 shape (1-3%).
- The secondary eclipse follows the primary by 0.3021-0.3032 of a cycle in every TESS sector. Apsidal motion would make one eclipse deeper as the other gets shallower; here both fade together.

## Measured
- Eclipse depths per ZTF season (g and r), per TESS sector and in Gaia DR4 photometry, 2014 to 2025.

## Inferred
- Precession of the eclipsing pair's orbit, tilting it out of eclipse, driven by the third star on the 340-day Gaia orbit. For similar masses the expected precession period is of order two centuries, allowing a few tenths of a degree per year; a tilt of a few degrees is enough to end the eclipses. Order-of-magnitude only.
- End of eclipses from empirical fits: primary about 2027.5 (linear decline) to 2030 (decline as (t_end - t)^1.5); secondary about 2031 to 2035.

## Confidence
Judgment call: the fading is secure; the cause is a well-founded inference.
Computed: see Evidence. The star was the clearest of 28 flagged in a search of 255 stars with enough TESS data; the depth change is measured independently in ZTF, TESS and Gaia. The end dates are rough extrapolations, not a physical model.

## Open questions
- Prediction to test: in TESS sectors 120-121 (July to September 2027) the primary eclipse should be under about 0.06 deep, possibly gone, and the secondary 0.05-0.08 deep. If both are still about as deep as in 2024, the extrapolation is wrong.
- No professional astronomer has checked this. The search, analysis and text were produced by Claude (Anthropic) at the author's direction.

## Reproduce
`cd findings/code/tic-12360882-fading-eclipses && python3 fade.py` (needs numpy, scipy, pandas and matplotlib; under a minute) recomputes every number above from the attached files. The TESS sector fits come from QLP light curves; the script that downloads the Gaia rows is in the Zenodo record.
