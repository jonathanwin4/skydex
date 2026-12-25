---
id: desi-source-redshifts-five-euclid-lenses
name: "Einstein spiral J1420+4241 (EUCL-DR1-L013516)"
batch_count: 5
short_description: "Distances to the hidden background galaxies in five Euclid gravitational lenses, including a spiral galaxy seen edge-on"
claim: "Public DESI DR1 fibre spectra contain the background-source redshift of five Euclid DR1 lens candidates, four confirmed and one probable: EUCL-DR1-L013516 (z = 0.306 to 1.150, an edge-on spiral lens), L014688 (0.522 to 0.993), L003470 (0.184 to 0.346), L001495 (0.290 to 0.753) and, probable, L020810 (0.226 to 0.915). A second instrument sees the source lines of the first two: Euclid NISP and SDSS/BOSS. The lenses themselves were found by the Euclid team."
claim_type: confirmation
kind: gravitational-lens
moving: false
known_host: true
hunt: einstein-spirals-multiply-lensed
uat:
  - Strong gravitational lensing
  - Spiral galaxies
  - Spectroscopy
discoverer: "Wentao Li (@VictorLiwentao)"
discovered_date: "2026-12-22"
viewer: figure
images:
  cutout: findings/assets/desi-source-redshifts-five-euclid-lenses/cutout.webp
  cutout_label: "EUCL-DR1-L013516, Euclid VIS (N up, E left); Data from ESA Euclid/Euclid Consortium/NASA/DR1-2026"
  fov_arcsec: 10.1
  figure: findings/assets/desi-source-redshifts-five-euclid-lenses/figure.webp
  figure_caption: "One lens per row. Left to right: Euclid VIS image with the 1.5 arcsec DESI fibre; the same with the lens galaxy's light subtracted; two source lines in the DESI spectrum after removing starlight (blue: expected wavelengths; H-gamma in the top row is only a 3 sigma line beside sky residuals); and a second instrument. Top right: Euclid's infrared spectra show the source's H-alpha shifted in opposite directions when the light is dispersed in opposite directions, as expected for light that comes from the arc and not from the galaxy's centre. Euclid images and spectra: Data from ESA Euclid/Euclid Consortium/NASA/DR1-2026."
coords:
  ra_deg: 215.189211
  dec_deg: 42.687022
  epoch_mjd: null
identifiers:
  - EUCL-DR1-L013516
  - EUCL-DR1-L014688
  - EUCL-DR1-L003470
  - EUCL-DR1-L001495
  - EUCL-DR1-L020810
  - DESI 39633127328450465
  - DESI 39627941755227801
  - DESI 39633478819512475
  - DESI 39633346430501515
  - DESI 39633501770745286
summary_rows:
  - label: "L013516 (edge-on spiral)"
    value: "z 0.306 to 1.150"
    dim: "[O II] 6.9 sigma, H-gamma 3.2; Euclid infrared H-alpha about 6"
  - label: "L014688"
    value: "z 0.522 to 0.993"
    dim: "[O II] 8.2 sigma, H-beta 5.8; again in a 2011 SDSS spectrum, 8.3"
  - label: "L003470"
    value: "z 0.184 to 0.346"
    dim: "H-alpha 11.6 sigma, [O III] 9.5, [O II] 7.6, H-beta 5.3; image grade was B"
  - label: "L001495"
    value: "z 0.290 to 0.753"
    dim: "H-beta 6.0 sigma, [O II] 5.4, [O III] 3.1"
  - label: "L020810 (probable)"
    value: "z 0.226 to 0.915"
    dim: "[O III] 5.7 sigma, [O II] 4.0; image grade was B"
reproduce:
  command: "python3 findings/code/desi-source-redshifts-five-euclid-lenses/check_lines.py"
  files:
    - path: findings/code/desi-source-redshifts-five-euclid-lenses/check_lines.py
      label: Reads the public DESI spectra and measures the source lines
    - path: findings/code/desi-source-redshifts-five-euclid-lenses/lenses.csv
      label: Positions, redshifts, line strengths and mass check
  data_inputs: "s3://desidata/dr1 (public); Euclid DR1 NISP spectra at IRSA; SDSS spec-4420-55883-0791"
credit:
  observed_by: "DESI Collaboration (DR1), Euclid Consortium / ESA (DR1), SDSS/BOSS. Lens candidates found and graded by the Euclid ECLIPSE team (arXiv:2611.15883); L013516 also listed in HOLISMOKES XVI (2025A&A...699A.350S)"
  measured_by: "Wentao Li (@VictorLiwentao), with Claude Opus 5.6 (Anthropic)"
  found_by: "Wentao Li (@VictorLiwentao), with Claude Opus 5.6 (Anthropic)"
data:
  survey: "DESI DR1 spectra; Euclid DR1 VIS images and NISP spectra; SDSS DR18"
  release: "DESI DR1 (iron); Euclid DR1; SDSS DR18"
  usage_rules: "Euclid DR1: CC BY-NC 3.0 IGO, Data from ESA Euclid/Euclid Consortium/NASA/DR1-2026, DOI 10.57780/esa-d079c51. DESI DR1 and SDSS DR18 are public."
known_check:
  date: "2026-12-22"
  sources: [ECLIPSE catalogue and papers A to D, Euclid NISP arcs paper, Karp+2026 DESI single-fibre lenses, DESI strong-lensing VAC, lenscat including the SDSS SILO and BELLS lists, about 170 VizieR lens tables, NED, arXiv, Skydex]
  result: "All five lenses are already in the Euclid catalogue. We found no published source redshift for any of them. The Euclid team states that a paper in preparation (Storfer et al.) has source and lens redshifts from DESI DR1 for 20 of its candidates without naming them, so some or all of these five may be in it. SIMBAD could not be reached."
reported_to: "not yet"
---

## Plain-language summary
Euclid photographs show thousands of galaxies that seem to bend the light of something behind them, but a picture alone cannot say how far away the background object is. For five of them we found the background galaxy's own light in public DESI spectra, which shows that it really is far behind the nearer galaxy and lets the lens be weighed.

## Introduction
A gravitational lens needs two distances, one to the lens and one to the source. The Euclid DR1 lens catalogue gives a DESI redshift for the lens in hundreds of cases but lists no source redshifts. One of the five here is a spiral galaxy seen edge-on, a type of lens that can separate the mass of a disc from that of its dark halo.

## Methods
We subtracted a galaxy template from the DESI DR1 spectra of 428 Euclid lens candidates and searched for a second set of emission lines at a higher redshift. Each set was measured again with separate code, checked on the raw detector images, and compared with 252 to 317 other galaxies observed on the same spectrograph. In our blind search of 321,000 DESI galaxies, 0.07% show such a second set, so about 0.3 chance cases are expected among 428.

## Results
None of the comparison galaxies matches any of the five line sets at the same redshift. For L013516, Euclid's infrared spectra show H-alpha at 14116 Angstrom (14111 predicted), displaced by 41 Angstrom in opposite directions in the two dispersion directions, which is where the brighter arc should put it; helium emission from the nearer galaxy at 14152 Angstrom does not fit. For the other four, the Euclid team's Einstein radii (0.77 to 1.01 arcsec) with these redshifts give 1.3 to 2.3 x 10^11 solar masses inside the ring and need velocity dispersions of 223 to 262 km/s; the measured values are 200 to 237 km/s, about 10% lower on average.

## Discussion
L020810 is only probable: its lines are the weakest, and 1 of 317 comparison galaxies has an equally strong set at some other redshift. Each DESI spectrum is a single exposure, and the fibre covers the galaxy and part of the ring together, so only L013516 has evidence that the lines come from the arcs. We give no mass for L013516 because the Euclid team's model of it is marked as failed. Two more candidates, L016575 (0.291 to 0.830) and L026835 (0.331 to 0.765), show clear second redshifts but no convincing mass check, and are left out. A resolved spectrum of [O II] around each ring would settle the rest.
