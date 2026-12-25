---
id: euclid-desi-j174417-lens-candidate
name: J174417.13+622629.3
short_description: "Possible gravitational lens: an arc beside a galaxy 2 billion light-years away, and a farther galaxy's light mixed in"
claim: "J174417.13+622629.3 (z = 0.1577) is a strong gravitational lens candidate: its public DESI DR1 spectrum also contains [O II], H-beta and [O III] emission at z = 0.6812, and Euclid DR1 imaging shows an arc about 0.8 arcsec east and a fainter feature 0.4 arcsec west that a lens model with an Einstein radius of about 0.6 arcsec reproduces."
claim_type: new candidate
kind: gravitational-lens
moving: false
known_host: true
uat:
  - Strong gravitational lensing
  - Elliptical galaxies
  - Spectroscopy
discoverer: "Wentao Li (@VictorLiwentao)"
discovered_date: "2026-12-21"
viewer: figure
images:
  cutout: findings/assets/euclid-desi-j174417-lens-candidate/cutout.webp
  cutout_label: "Euclid VIS (N up, E left); Data from ESA Euclid/Euclid Consortium/NASA/DR1-2026"
  fov_arcsec: 10.1
  figure: findings/assets/euclid-desi-j174417-lens-candidate/figure.webp
  figure_caption: "Top: Euclid VIS image, the same with the galaxy's light subtracted, the lens model, and what is left over. Bottom: DESI spectrum minus starlight around the z = 0.6812 lines, and around the place where star formation in the nearer galaxy would show. Euclid images: Data from ESA Euclid/Euclid Consortium/NASA/DR1-2026."
coords:
  ra_deg: 266.071384
  dec_deg: 62.441461
  epoch_mjd: null
identifiers:
  - DESI 39633416936753831
  - WISEA J174417.14+622629.3
summary_rows:
  - label: lens redshift
    value: "0.1577"
  - label: background redshift
    value: "0.6812"
    dim: "[O II] 7.5 sigma, H-beta 5.3, [O III] 3.2; seen on two nights"
  - label: Einstein radius
    value: '0.53 to 0.67"'
    dim: 'range between models; one model gives 0.60 +/- 0.02'
  - label: velocity dispersion
    value: "183 km/s measured"
    dim: "+/-22; the lens model needs 168"
  - label: status
    value: "candidate"
    dim: "an inner disc in the nearer galaxy is not excluded"
reproduce:
  command: "python3 findings/code/euclid-desi-j174417-lens-candidate/check_lines.py"
  files:
    - path: findings/code/euclid-desi-j174417-lens-candidate/check_lines.py
      label: Reads the public DESI spectrum and measures the background lines
    - path: findings/code/euclid-desi-j174417-lens-candidate/image_tests.csv
      label: Lens against non-lens scores on the Euclid image
  data_inputs: "s3://desidata/dr1 (public); Euclid DR1 VIS mosaic tile at IRSA"
credit:
  observed_by: "DESI Collaboration (DR1) and Euclid Consortium / ESA (DR1)"
  measured_by: "Wentao Li (@VictorLiwentao), with Claude Opus 5.6 (Anthropic)"
  found_by: "Wentao Li (@VictorLiwentao), with Claude Opus 5.6 (Anthropic)"
data:
  survey: "DESI DR1 spectra (sv3 bright, tile 556); Euclid DR1 VIS and NISP mosaics"
  release: "DESI DR1 (iron); Euclid DR1"
  usage_rules: "Euclid DR1: CC BY-NC 3.0 IGO, Data from ESA Euclid/Euclid Consortium/NASA/DR1-2026, DOI 10.57780/esa-d079c51. DESI DR1 is public."
known_check:
  date: "2026-12-22"
  sources: [faint Euclid DR1 lens list arXiv:2612.10219, ECLIPSE object and cutout catalogues, Euclid Q1 lens lists, Euclid DR1 double-source-plane list, DESI strong-lensing VAC, Karp+2026, lenscat, GLUE, arXiv, about 170 VizieR catalogues, NED, Skydex]
  result: "No published lens match found. Euclid's neural networks flagged this galaxy (0.976) but Space Warps volunteers scored it 1.8e-6, so no expert graded it. It is also not in the list of 4,432 fainter Euclid DR1 lens candidates (arXiv:2612.10219); the nearest entry is 6.6 arcmin away. NOT checked: SIMBAD (down), ADS full text."
reported_to: "not yet"
---

## Plain-language summary
A galaxy about 2 billion light-years away has the light of a second, much more distant galaxy mixed into its spectrum, and a sharp space image shows an arc beside its centre. The simplest reading is that the nearer galaxy's gravity is bending the farther one's light, but this is a candidate and not yet proven.

## Introduction
Small lenses hidden in the glare of bright galaxies are easy to miss by eye, and Euclid's own search reports that many real lenses were dropped at the volunteer-screening step. A spectrum that contains a second redshift is a way to find them that does not depend on image shape.

## Methods
We subtracted a galaxy template from public DESI DR1 spectra of galaxies in the Euclid DR1 footprint, searched blindly for a second set of emission lines, and inspected the Euclid VIS images of the hits. For this galaxy we fitted lens and non-lens models to the image and ran the same test on 36 ordinary galaxies that have a similar one-sided feature.

## Results
The z = 0.6812 lines appear in both exposures, taken on two nights, and none of 253 other galaxies observed on the same spectrograph shows a comparable set. Lens fits give an Einstein radius between 0.53 and 0.67 arcsec, which needs about 168 km/s; the galaxy's spectrum gives 183 +/- 22 km/s, and with that mass a source seen at the arc's position should have a second image. The arc's colour differs from the nearer galaxy's and is consistent with that of the western feature, and the arc's light predicts about the line strengths that DESI sees.

## Discussion
The image does not prove lensing. With a two-part source the lens model beat every arc, ring and blob model on four scores, as only 1 of 36 ordinary galaxies does, but with a one-part source it does not, and once an inner disc in the nearer galaxy was allowed, one of the four scores went against the lens (table attached). A dusty ring of stars 16 to 160 million years old in the nearer galaxy is also possible. A resolved spectrum showing [O II] at 6269 Angstrom on both sides of the galaxy would settle it.
