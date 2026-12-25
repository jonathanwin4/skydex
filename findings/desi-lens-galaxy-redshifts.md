---
id: desi-lens-galaxy-redshifts
name: "J2124+1632 lens galaxy"
batch_count: 15
short_description: "Missing distances of 15 galaxies that split a quasar into several images, found inside the quasars' own spectra"
claim: "Public DESI DR1 spectra contain the redshift of the lens galaxy in 15 known gravitationally lensed quasars for which we found no published spectroscopic lens redshift, from z = 0.220 to 0.744. One of them, J2124+1632 (z = 0.341), has a time delay measured by Gaia, and the new redshift reproduces that delay. A 16th redshift, for J1515+3137, is probable. The lensed quasars themselves were already known."
claim_type: new measurement
kind: gravitational-lens
moving: false
known_host: true
uat:
  - Strong gravitational lensing
  - Quasars
  - Redshifted
  - Spectroscopy
discoverer: "Wentao Li (@VictorLiwentao)"
discovered_date: "2026-12-24"
viewer: figure
images:
  cutouts:
    - src: findings/assets/desi-lens-galaxy-redshifts/lens-j2124p1632.webp
      label: "J2124+1632, lens galaxy at z = 0.341, light left it 3.9 billion years ago. DESI Legacy Surveys"
    - src: findings/assets/desi-lens-galaxy-redshifts/lens-j0943p3532.webp
      label: "J0943+3532, lens galaxy at z = 0.220, light left it 2.7 billion years ago. DESI Legacy Surveys"
    - src: findings/assets/desi-lens-galaxy-redshifts/lens-j1524p4801.webp
      label: "J1524+4801, lens galaxy at z = 0.262, light left it 3.2 billion years ago. DESI Legacy Surveys"
    - src: findings/assets/desi-lens-galaxy-redshifts/lens-j1553p3149.webp
      label: "J1553+3149, lens galaxy at z = 0.398, light left it 4.4 billion years ago. DESI Legacy Surveys"
    - src: findings/assets/desi-lens-galaxy-redshifts/lens-j0904p3343.webp
      label: "J0904+3343, lens galaxy at z = 0.408, light left it 4.5 billion years ago. DESI Legacy Surveys"
    - src: findings/assets/desi-lens-galaxy-redshifts/lens-j1515p3137.webp
      label: "J1515+3137, lens galaxy at z = 0.416 (probable), light left it 4.5 billion years ago. DESI Legacy Surveys"
    - src: findings/assets/desi-lens-galaxy-redshifts/lens-j0440m0905.webp
      label: "J0440-0905, lens galaxy at z = 0.419, light left it 4.6 billion years ago. DESI Legacy Surveys"
    - src: findings/assets/desi-lens-galaxy-redshifts/lens-j0028p0631.webp
      label: "J0028+0631, lens galaxy at z = 0.453, light left it 4.8 billion years ago. DESI Legacy Surveys"
    - src: findings/assets/desi-lens-galaxy-redshifts/lens-sdssj1458m0202.webp
      label: "SDSSJ1458-0202, lens galaxy at z = 0.516, light left it 5.3 billion years ago. HSC SSP DR3"
    - src: findings/assets/desi-lens-galaxy-redshifts/lens-j0011m0845.webp
      label: "J0011-0845, lens galaxy at z = 0.521, light left it 5.4 billion years ago. DESI Legacy Surveys"
    - src: findings/assets/desi-lens-galaxy-redshifts/lens-j1709p3828.webp
      label: "J1709+3828, lens galaxy at z = 0.522, light left it 5.4 billion years ago. DESI Legacy Surveys"
    - src: findings/assets/desi-lens-galaxy-redshifts/lens-kids1042p0023.webp
      label: "KIDS1042+0023, lens galaxy at z = 0.656, light left it 6.2 billion years ago. HSC SSP DR3"
    - src: findings/assets/desi-lens-galaxy-redshifts/lens-j1550p0221.webp
      label: "J1550+0221, lens galaxy at z = 0.669, light left it 6.3 billion years ago. DESI Legacy Surveys"
    - src: findings/assets/desi-lens-galaxy-redshifts/lens-j2250p2117.webp
      label: "J2250+2117, lens galaxy at z = 0.708, light left it 6.5 billion years ago. DESI Legacy Surveys"
    - src: findings/assets/desi-lens-galaxy-redshifts/lens-j0642p5617.webp
      label: "J0642+5617, lens galaxy at z = 0.734, light left it 6.7 billion years ago. DESI Legacy Surveys"
    - src: findings/assets/desi-lens-galaxy-redshifts/lens-j1508p3844.webp
      label: "J1508+3844, lens galaxy at z = 0.744, light left it 6.7 billion years ago. DESI Legacy Surveys"
  crosshair: false
  fov_arcsec: 9.1
  figure: findings/assets/desi-lens-galaxy-redshifts/figure.svg
  figure_caption: "Animated. Top left: J2124+1632, one quasar seen twice around a red galaxy; the changing glow follows the measured brightness but is exaggerated. Top right: its DESI spectrum with the quasar model removed (white) against an average old galaxy at z = 0.341 (red). Middle right: Gaia DR4 brightness of the two images, then image B moved back by the 172 days measured by the Gaia team, with a slow linear trend removed. Bottom: all lenses in order of redshift. Images: DESI Legacy Surveys DR9; J1458-0202 and J1042+0023 from HSC SSP DR3."
coords:
  ra_deg: 321.070276
  dec_deg: 16.537996
  epoch_mjd: null
identifiers:
  - "J0943+3532"
  - "J1524+4801"
  - "J2124+1632"
  - "J1553+3149"
  - "J0904+3343"
  - "J1515+3137"
  - "J0440-0905"
  - "J0028+0631"
  - "SDSSJ1458-0202"
  - "J0011-0845"
  - "J1709+3828"
  - "KIDS1042+0023"
  - "J1550+0221"
  - "J2250+2117"
  - "J0642+5617"
  - "J1508+3844"
summary_rows:
  - label: "J2124+1632"
    value: "z = 0.341"
    dim: "strength 8.6; simplest lens model gives a 179 day delay for H0 = 70, Gaia measured 171.8 ± 5.5"
  - label: "nearest and farthest"
    value: "z = 0.220 and 0.744"
    dim: "J0943+3532 and J1508+3844; each redshift is good to about 0.001"
  - label: "check on known lenses"
    value: "13 of 13 correct"
    dim: "published lens redshifts recovered; typical difference 0.001"
  - label: "chance rate"
    value: "0.15%"
    dim: "of 491,000 DESI quasars pass the same cut (strength above 5.7 and 1.5 times any other redshift)"
  - label: "J1515+3137 (probable)"
    value: "z = 0.416"
    dim: "strength 4.3, too weak to count as measured"
reproduce:
  command: "python3 findings/code/desi-lens-galaxy-redshifts/measure_lens_redshifts.py"
  files:
    - path: findings/code/desi-lens-galaxy-redshifts/measure_lens_redshifts.py
      label: Reads the public DESI spectra, removes the quasar and measures all 29 lens redshifts (under a minute)
    - path: findings/code/desi-lens-galaxy-redshifts/lens_redshifts.csv
      label: Positions, redshifts, strengths and notes for the 16 lenses
    - path: findings/code/desi-lens-galaxy-redshifts/old_galaxy_template.csv
      label: Average spectrum of old DESI galaxies used as the template
  data_inputs: "s3://desidata/dr1 (public); quasar templates from github.com/desihub/redrock-templates 0.7.2; Gaia DR4 epoch photometry of 1783913498162557696 and 1783913498165937664"
credit:
  observed_by: "DESI Collaboration (DR1), Gaia DR4 (ESA/DPAC), SDSS. The lensed quasars were found by many teams, compiled in Gaia GraL X (Ducourant et al. 2026) and the lensed quasar database of C. Lemon"
  measured_by: "Wentao Li (@VictorLiwentao), with Claude Opus 5.6 (Anthropic)"
  found_by: "Wentao Li (@VictorLiwentao), with Claude Opus 5.6 (Anthropic)"
data:
  survey: "DESI DR1 spectra; Gaia DR4 epoch photometry; SDSS spectra; Legacy Surveys and HSC images"
  release: "DESI DR1 (iron); Gaia DR4; Legacy Surveys DR9; HSC SSP DR3"
  usage_rules: "All public. DESI DR1 is CC BY 4.0."
known_check:
  date: "2026-12-24"
  sources: [Gaia GraL VII and X, Lemon lensed quasar database, "Lemon et al. 2018, 2019, 2023", UNIONS lensed quasars, BOSS quasar lens survey, He et al. 2025, Gaia DR4 time delay paper (arXiv:2612.02659), Dux et al. 2025, TDCOSMO, NED, arXiv, Skydex]
  result: "No published spectroscopic lens redshift found for any of the 15. GraL X lists 0.549 for J0011-0845, from an automatic compilation; the DESI spectrum does not support it. DESI's own catalogue already holds the galaxy redshift of J1458-0202, J1524+4801 and J1709+3828, not linked to the lens. SIMBAD could not be reached."
reported_to: "not yet"
---

## Plain-language summary
When a galaxy sits exactly in front of a distant quasar, its gravity splits the quasar into two or more images, and the flickers of one image arrive days or months after the other. That delay can measure how fast the universe expands, but only if the distance of the galaxy in front is known. For 15 such systems we found that distance in public spectra, where the galaxy's faint starlight was hidden under the glare of the quasar.

## Introduction
Hundreds of lensed quasars are known and Gaia DR4 has started to deliver their time delays, but for most of them nobody has a spectrum of the lens galaxy, which is faint and one or two arcseconds from a bright quasar. A DESI fibre is 1.5 arcseconds wide, so it often collects both.

## Methods
We took the DESI DR1 spectra of 95 known lensed quasars, fitted and subtracted a quasar model, masked the quasar's emission lines, and compared the remainder with an average old galaxy at every redshift. The strength is the signal to noise of the best match. A second, separate method, a direct joint fit of quasar and galaxy templates, was run on every new lens for which DESI saw mainly the quasar, and it picked the same redshift each time.

## Results
All 13 lenses with a published lens redshift that pass our cut come out right. The 15 new redshifts run from 0.220 to 0.744 with strengths of 5.8 to 13.6. Second spectra confirm J1553+3149 (both quasar images), J2250+2117, J1458-0202 and J0440-0905. With the image separations they imply lens galaxies with velocity dispersions of about 140 to 310 km/s, normal for massive galaxies. For J2124+1632 the simplest lens model with z = 0.341 predicts a delay of 179 days for a Hubble constant of 70 km/s/Mpc, and the Gaia team measured 171.8 ± 5.5 days without having a lens redshift.

## Discussion
The agreement for J2124+1632 is a consistency check and not a measurement of the Hubble constant: the simplest model is uncertain by 10 to 20%. J0642+5617 rests on one spectrum and is the weakest of the 15. J0440-0905 is less than 1.5 times stronger than the best other redshift and counts because a second spectrum agrees. Three more candidates (J1640+1045, J0833+0331, J1800+5305) failed the second method and were dropped. In J1042+0023 the quasar is at z = 3.10, not the published 2.26. J1550+0221 (z = 0.669) and J1553+3149 (z = 0.398) already have time delay entries on Skydex that can now use a measured lens distance. A deep spectrum with the quasar images separated from the galaxy would confirm each value.
