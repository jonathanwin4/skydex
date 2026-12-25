---
id: desi-dr1-new-lensed-quasars
name: "J0219+1451 lensed quasar"
batch_count: 3
short_description: "A quasar seen twice around a galaxy: three likely new gravitational lenses, both distances from one spectrum"
claim: "Three likely new gravitationally lensed quasars: J0219+1451, J1254-0345 and J0223+0651. In each, one public DESI DR1 spectrum contains both a quasar (z = 2.839, 1.304 and 2.365) and a massive old galaxy in front of it (z = 0.544, 0.459 and 0.597), and Legacy Surveys pictures show two blue points of matching colour about 2 arcsec apart on opposite sides of the galaxy. J0219+1451 and J0223+0651 were already listed as possible galaxy lenses; we found no earlier report that their sources are quasars, and no earlier report of J1254-0345 at all. None has separate spectra of the two images yet."
claim_type: candidate
kind: gravitational-lens
moving: false
known_host: false
uat:
  - Strong gravitational lensing
  - Quasars
  - Spectroscopy
discoverer: "Wentao Li (@VictorLiwentao)"
discovered_date: "2026-12-24"
viewer: figure
images:
  cutouts:
    - src: findings/assets/desi-dr1-new-lensed-quasars/film-j0219p1451.webp
      label: "Film of J0219+1451: a simulated quasar drifts behind the galaxy and splits in two, then the view turns into the real picture and the galaxy is taken away. Lens and image positions as measured; the spiral shape is artistic"
    - src: findings/assets/desi-dr1-new-lensed-quasars/film-j1254m0345.webp
      label: "Film of J1254-0345: simulation of the measured lens, then the real picture with and without the galaxy"
    - src: findings/assets/desi-dr1-new-lensed-quasars/film-j0223p0651.webp
      label: "Film of J0223+0651: simulation of the measured lens, then the real picture with and without the galaxy"
    - src: findings/assets/desi-dr1-new-lensed-quasars/j0219p1451-pair.webp
      label: "J0219+1451 with the galaxy subtracted: the z = 2.839 quasar appears twice, 2.06 arcsec apart. The orange spot on the left is a neighbour galaxy"
    - src: findings/assets/desi-dr1-new-lensed-quasars/j0219p1451-blend.webp
      label: "J0219+1451 as it looks in the Legacy Surveys: an orange galaxy at z = 0.544 between two bluish quasar images"
    - src: findings/assets/desi-dr1-new-lensed-quasars/j1254m0345-kids.webp
      label: "J1254-0345 in the sharper KiDS survey: the same two images, 0.5 arcsec sharpness, before and after subtracting the galaxy"
    - src: findings/assets/desi-dr1-new-lensed-quasars/j1254m0345-pair.webp
      label: "J1254-0345 with the galaxy subtracted: the z = 1.304 quasar appears twice, 1.87 arcsec apart"
    - src: findings/assets/desi-dr1-new-lensed-quasars/j0223p0651-pair.webp
      label: "J0223+0651 with the galaxy subtracted: the z = 2.365 quasar and its fainter second image, 1.92 arcsec apart"
  crosshair: false
  fov_arcsec: 6.2
  figure: findings/assets/desi-dr1-new-lensed-quasars/figure.svg
  figure_caption: "Animated. Left: colour pictures (Legacy Surveys DR10 g, r, z) of the three objects; the model galaxy is taken away and two blue images remain. Right: the DESI DR1 spectrum of each object separates into a quasar (blue) and an average old galaxy (orange), each at its own redshift; the strongest line is cut off at the top. Bottom: a sketch of how one quasar shows up twice. Light travel times for H0 = 70 km/s/Mpc and 30% matter."
coords:
  ra_deg: 34.949620
  dec_deg: 14.857120
  epoch_mjd: null
identifiers:
  - "J0219+1451"
  - "DESI-034.9496+14.8571"
  - "DESI 2790100551335936"
  - "J1254-0345"
  - "WISEA J125412.03-034556.6"
  - "DESI 39627697399268128"
  - "J0223+0651"
  - "DESI-035.7739+06.8505"
  - "WISEA J022305.75+065101.7"
  - "DESI 2789910570336256"
summary_rows:
  - label: "J0219+1451"
    value: "z = 0.544 and 2.839"
    dim: "galaxy and quasar; images 2.06 arcsec apart"
  - label: "J1254-0345"
    value: "z = 0.459 and 1.304"
    dim: "images 1.87 arcsec apart, also seen in KiDS and VIKING"
  - label: "J0223+0651"
    value: "z = 0.597 and 2.365"
    dim: "images 1.92 arcsec apart"
  - label: "colour match (near/far image, g r z)"
    value: "0.91 0.87 1.18"
    dim: "J0219+1451; J1254-0345: 0.98 1.13 1.19; J0223+0651: 0.34 0.35 0.38 (errors 0.02 to 0.16)"
  - label: "mass check"
    value: "232, 241, 233 km/s"
    dim: "velocity dispersion the lens needs; 280, 243, 242 km/s expected from the galaxies' brightness"
  - label: "ordinary galaxies"
    value: "0 of 84"
    dim: "random DESI galaxies show two matching blue points; of 921 strong detections 7 do, our 3 and 4 lenses already known"
  - label: "expected delay between images"
    value: "38, 35 and 56 days"
    dim: "simplest lens model, H0 = 70; not measured"
reproduce:
  command: "python3 findings/code/desi-dr1-new-lensed-quasars/check_new_lenses.py"
  files:
    - path: findings/code/desi-dr1-new-lensed-quasars/check_new_lenses.py
      label: Measures the galaxy redshifts and fits the two images from public data (about three minutes)
    - path: findings/code/desi-dr1-new-lensed-quasars/new_lensed_quasars.csv
      label: Positions, redshifts, image positions and brightnesses
    - path: findings/code/desi-dr1-new-lensed-quasars/old_galaxy_template.csv
      label: Average spectrum of old DESI galaxies used as the template
  data_inputs: "s3://desidata/dr1 (public); Legacy Surveys DR10 cutouts and star shapes from legacysurvey.org; quasar templates from github.com/desihub/redrock-templates 0.7.2; KiDS and VIKING pictures from the ESO archive"
credit:
  observed_by: "DESI Collaboration (DR1); DESI Legacy Surveys; ESO KiDS and VIKING teams. J0219+1451 and J0223+0651 were first listed as possible galaxy lenses by Storfer et al. 2022 in the DESI Legacy Surveys"
  measured_by: "Wentao Li (@VictorLiwentao), with Claude Opus 5.6 (Anthropic)"
  found_by: "Wentao Li (@VictorLiwentao), with Claude Opus 5.6 (Anthropic)"
data:
  survey: "DESI DR1 spectra; Legacy Surveys, KiDS and VIKING pictures"
  release: "DESI DR1 (iron); Legacy Surveys DR10"
  usage_rules: "All public. DESI DR1 is CC BY 4.0. KiDS and VIKING: based on data obtained from the ESO Science Archive Facility, programmes 177.A-3016 and 179.A-2004."
known_check:
  date: "2026-12-24"
  sources: [Gaia GraL X, Lemon lensed quasar database, "Dawes et al. 2023, He et al. 2023", "62 lensed quasars from DESI DR1 and their 1,724 input candidates (arXiv:2509.03858 v3, November 2026)", "DESI strong lens foundry papers I to IV", SuGOHI, "Euclid DR1 lensed quasar candidates (arXiv:2611.39459)", "DESI single fibre lens search (arXiv:2512.04275)", "about 200 lens catalogues in VizieR", NED, arXiv, Skydex]
  result: "In no lensed quasar list. J0219+1451 and J0223+0651 are probable galaxy lenses in Storfer et al. 2022, without spectroscopic redshifts. J1254-0345 is only an infrared source with no type or redshift in NED. SIMBAD could not be reached."
reported_to: "not yet"
---

## Plain-language summary
Gravity bends light, so a heavy galaxy exactly in front of a distant quasar makes us see that quasar twice. Such pairs are rare and useful: the two images flicker one after the other, and the delay measures how fast the universe expands. We found three that seem to have been missed. In ordinary pictures the galaxy's glow blends with the quasar. Take the galaxy away and two blue points of matching colour stand on either side of it. The spectrum of each object gives both distances at once.

## Introduction
Most lensed quasars were found because their images stand out as separate bright points. When the galaxy outshines the quasar this fails. The DESI survey took spectra of these three as quasar targets, and its fibre also caught the galaxy. For J0219+1451 the main DESI redshift is that of the galaxy; a separate DESI quasar finder gave the quasar.

## Methods
We searched 1.78 million DESI DR1 spectra classed as quasars for a second object: the quasar model was subtracted and the remainder compared with an average old galaxy at every redshift. For 921 strong detections we then fitted the Legacy Surveys pictures with a galaxy alone, a galaxy plus one point, and a galaxy plus two points with free positions. A lens needs two points on opposite sides with the same brightness ratio in every colour. We ran the same picture test on 84 ordinary DESI galaxies.

## Results
Seven objects pass: four lenses that were already known (J0124-0033, J0440-0905, J1353+1138, J1537+3014), which the search found without being told, and these three. None of the 84 ordinary galaxies passes. J0219+1451: galaxy at 0.544 (strength 14.0, next best redshift 4.9), quasar at 2.839, images 1.26 arcsec north and 0.83 arcsec south of the galaxy. J1254-0345: galaxy at 0.459 (10.3, next best 3.4), quasar at 1.304, images 0.72 arcsec east and 1.15 arcsec west. J0223+0651: galaxy at 0.597 (9.9, next best 3.4), quasar at 2.365, images 0.67 arcsec east and 1.25 arcsec west. Two points fit the pictures better than one in all three (chi-squared falls by 1059, 583 and 119). A mildly elongated lens, with an axis ratio near 0.83, reproduces the positions and brightness of each pair. Pictures from other telescopes confirm J1254-0345: KiDS in red light and VIKING in the near infrared both show light at the same two places.

## Discussion
One thing is not yet shown: a DESI fibre covers both images, so we cannot prove that each has the quasar's spectrum. A chance neighbour would have to match the colour of the quasar and sit where the galaxy's mass puts the second image. The brightness ratio in J1254-0345 differs between surveys (far to near 0.62 in KiDS in 2018, 0.89 in the Legacy Surveys, in red light), which flickering could explain. Its sharp KiDS picture also hints at a faint ring, which would be the quasar's own galaxy, stretched, but an uneven foreground galaxy fits almost as well. A spectrum with the two images separated would settle all three.
