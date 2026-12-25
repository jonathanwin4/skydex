# Hidden quasar candidate in EUCL-DR1-L015057

`python3 verify.py` recomputes the quoted numbers from the tables in this folder (standard library only). `python3 fit_lines.py <file> --scan` repeats the line measurements from the public Euclid file (numpy, scipy and astropy; the address is in the script). Offsets are in arcsec east and north of RA 38.71528, Dec -52.550359.

## Data

- **Euclid DR1:** spectra of objects -387160416525506942 (south-east image, "SE image") and -387152453525503481 ("ring centre"), combined and in single exposures of 550 s, and the VIS, Y, J and H mosaics of tile 102017293, from IRSA.
- **WISE:** AllWISE catalogue and NEOWISE single exposures (22 visits, 2013 to 2024), from IRSA.
- **DECam:** Legacy Surveys DR10 source catalogue and picture.
- **Other catalogues:** eROSITA DR2 (arXiv:2607.27772), RACS-low3 (arXiv:2605.16917), DES DR2 quasar candidates (arXiv:2206.08989), all through VizieR.

## Where the lines come from (`line_fits.csv`, `fit_lines.py`)

Euclid's spectra have no slit. Light sitting off the extracted object, along the direction in which the spectrum is spread, lands at a wavelength shifted by 44.7 Angstrom per arcsec. The two grism settings spread the light in opposite directions, so the shift changes sign. Euclid took eight exposures; we use the five with at least 25 good values near [O III].

- **Direction:** position angle 141 degrees, one edge direction of the detectors on the sky. With the direction left free, the fit prefers 100 to 150 degrees.
- **South-east image:** with a line pair at each of the three points, chi2 is 723 for 453 values. Without a line from the south-east image it's 1,843. Moving the emitter by more than about 0.2 arcsec along that direction makes the fit clearly worse.
- **North-west image:** its line shows up shifted in both spectra, on opposite sides in the two grism settings. Its redshift agrees with the south-east image to 45 km/s, and to better than 100 km/s for other directions or with one exposure left out.
- **North-east image:** a weak line at the same redshift, but its strength trades off with the south-east image when the direction changes, so the entry doesn't use it.
- **Other readings:** one line instead of the pair gives chi2 1,335; H-alpha with free [N II] at redshift 1.57 gives 1,318.
- **Line strengths:** in the ring centre spectrum the north-west image is 1.7 times as strong in [O III] as the south-east image, and up to 3.3 times for other directions that fit about as well. That is not corrected for light lost in the extraction, so the entry doesn't use it. The lens model predicts 2.2 to 3.5. If the true ratio is in that range, the extra light of the south-east image is in its continuum, not in the line.

The errors are scaled up to the scatter of the data, which is larger than the listed noise.

## Open or hidden (`line_fits.csv`, `catalogues.csv`)

Euclid's own catalogue lists [O III] at 49 sigma and H-beta at 5.5 sigma in the south-east image (35 and 12 in the ring centre). Our H-beta is weaker because the errors follow the scatter. [O II] is seen in the ring at 5.6 sigma, but that depends on how the continuum is drawn. In the south-east image it's 1.9 sigma.

- **Broad H-beta:** a line 5,000 km/s wide added to the narrow lines gives 2 +- 4 Angstrom (rest frame). Nine fits with different widths and backgrounds give -1 to 11, each +- 4 to 9.
- **What an open quasar would show:** the average quasar has 46 Angstrom (arXiv:astro-ph/0105231), but this spectrum holds 72 microjansky near H-beta, and only part is the image: 34.7 in Euclid's H-band catalogue, or 18 for an average quasar of its g brightness. That leaves 12 to 22 Angstrom, 2 to 5 sigma above the fit. Against the highest fit, 11 +- 5, it's 0 to 2 sigma. So broad H-beta alone doesn't decide.
- **[O III] against broad H-beta** is a ratio that neighbours' light doesn't change: above 3.9 at 3 sigma, or above 2.3 with the highest fit. The average open quasar has 0.29.
- **[O III] against the image's own light:** 123 Angstrom for the image alone, 9 times the average (13). Microlensing of an open core would lower it.
- **Visible against infrared light:** scaled to WISE W3, the average open quasar (arXiv:astro-ph/0601558, Table 3) is 17 times as bright in g as the south-east image and the ring together, and 23 times when scaled to W4. The same paper's averages for blue, red, bright and faint quasars give 14 to 28. A lens magnifies both about alike if they come from the same small region. WISE also holds the lens galaxies and the stars of the ring, mostly in W1 and W2. An open quasar with the g brightness of the south-east image would give 3 to 4% of the W3 and W4 light.
- **Blue light of the south-east image:** g-r = -0.28 and g-z = 0.53 without the Milky Way's dust. The average quasar would have about 0.0 and 0.2 at this redshift, a young galaxy about 0.0 in both. Some light of the ring is probably mixed into r, i and z, so the colours don't tell quasar light, scattered light and young stars apart.
- **Ring centre spectrum:** the images overlap in it, and any broad line there depends on the fit, so the entry doesn't use it.

The south-east image's [O III] luminosity is 10^10.2 Suns as seen and 10^9.7 after dividing by the model's magnification of 3.7. Samples of hidden quasars usually start at 10^8.3 (arXiv:0801.1115).

## Images and lens model (`images.csv`, `ring_ridge.csv`, `lens_model.csv`)

- **Points:** three, at the south-east, north-west and north-east. The south-east one is as compact as a star in VIS. Relative to it, the north-west image is 1.0 mag redder in VIS-H and the north-east image 1.7 mag redder.
- **Model:** two elliptical masses (singular isothermal ellipsoids) fixed at the light centres of the two galaxies, plus outside shear and a smooth source, fitted to the VIS pixels. Fit A ties all three points to one source; in fit B the south-east point is left free. Both leave a reduced chi2 above 4, so the model gives the rough shape only.
- **What works:** fit B traces the south-east image back to within 0.08 arcsec of the source, and puts an image 0.20 arcsec from it.
- **What doesn't:** the north-east image is missed by 0.4 arcsec, the north-west image appears only for a source at the south-east image's position, and a bright point expected in the north isn't seen.
- **Brightness:** the model wants the north-west image 2.2 to 3.5 times brighter than the south-east one. In VIS it's 0.28 to 0.33 times as bright, so the south-east image is 7 to 12 times too bright. In H the factor is 3 to 5.

## WISE (`catalogues.csv`, `wise_lightcurve.csv`, `wise_controls.csv`)

W1-W2 = 1.03 and W2-W3 = 3.55 pass the simple limit of 0.8 (arXiv:1205.0811) and the three-colour wedge (arXiv:1208.2530). WISE is about 6 arcsec sharp, so images, ring and lens galaxies are one source. Galaxies without an active nucleus reach such a red W1-W2 only beyond redshift 1.2 or so, and then they are far fainter than this source (arXiv:1205.0811).

Between the first and last five visits the source faded by 0.13 mag in W1 and 0.17 in W2. Of 21 sources of similar brightness within 8 arcmin, one varies more in W1 and none in W2.

## DECam

DR10 lists a source 0.02 arcsec from the south-east image and another on the ring near the north-west image and lens galaxy 1. The blurred ring is split among several DR10 sources, so its magnitudes are only a guide. The south-east image isn't flagged as variable in 40 DECam detections of the NOIRLab Source Catalog DR2.

## X-ray and radio

The eROSITA source has a flux of 2.8 times its error. Both sources are too rare on the sky for a chance match within a few arcsec to be likely, but neither can be tied to one image, and neither tells an open quasar from a hidden one.

## Licences

- **Euclid DR1 data:** CC BY-NC 3.0 IGO (https://www.cosmos.esa.int/web/euclid/dr1-data-credits). The spectra themselves are not copied here. `line_fits.csv`, `images.csv` and `ring_ridge.csv` hold our own measurements, and `catalogues.csv` a few catalogue values. Credit: ESA Euclid/Euclid Consortium/NASA/DR1-2026.
- **Euclid picture in the figure:** from `colour_images.zip` of the ECLIPSE lens catalogue release (Euclid Collaboration, https://doi.org/10.5281/zenodo.19654904), published under CC BY 4.0; cropped, enlarged and labelled.
- **DECam picture:** CC BY 4.0, credit "Legacy Surveys / D. Lang (Perimeter Institute)" (https://www.legacysurvey.org/acknowledgment/).

## Acknowledgements

**Euclid.** This work has made use of the Euclid DR1 data from the Euclid mission of the European Space Agency (ESA), 2026, https://doi.org/10.57780/esa-d079c51. The lens catalogue is described in arXiv:2611.15883.

**WISE.** This publication makes use of data products from the Wide-field Infrared Survey Explorer, a joint project of the University of California, Los Angeles, and the Jet Propulsion Laboratory/California Institute of Technology, and from NEOWISE, a project of the Jet Propulsion Laboratory/California Institute of Technology, both funded by the National Aeronautics and Space Administration. This research has made use of the NASA/IPAC Infrared Science Archive.

**Legacy Surveys, DECam and NOIRLab.** The Legacy Surveys consist of three individual and complementary projects: the Dark Energy Camera Legacy Survey (DECaLS; Proposal ID #2014B-0404; PIs: David Schlegel and Arjun Dey), the Beijing-Arizona Sky Survey (BASS; NOAO Prop. ID #2015A-0801; PIs: Zhou Xu and Xiaohui Fan), and the Mayall z-band Legacy Survey (MzLS; Prop. ID #2016A-0453; PI: Arjun Dey). DECaLS, BASS and MzLS together include data obtained, respectively, at the Blanco telescope, Cerro Tololo Inter-American Observatory, NSF’s NOIRLab; the Bok telescope, Steward Observatory, University of Arizona; and the Mayall telescope, Kitt Peak National Observatory, NOIRLab. Pipeline processing and analyses of the data were supported by NOIRLab and the Lawrence Berkeley National Laboratory (LBNL). The Legacy Surveys project is honored to be permitted to conduct astronomical research on I’oligam Du’ag (Kitt Peak), a mountain with particular significance to the Tohono O’odham Nation . NOIRLab is operated by the Association of Universities for Research in Astronomy (AURA) under a cooperative agreement with the National Science Foundation. LBNL is managed by the Regents of the University of California under contract to the U.S. Department of Energy. This project used data obtained with the Dark Energy Camera (DECam), which was constructed by the Dark Energy Survey (DES) collaboration. Funding for the DES Projects has been provided by the U.S. Department of Energy, the U.S. National Science Foundation, the Ministry of Science and Education of Spain, the Science and Technology Facilities Council of the United Kingdom, the Higher Education Funding Council for England, the National Center for Supercomputing Applications at the University of Illinois at Urbana-Champaign, the Kavli Institute of Cosmological Physics at the University of Chicago, Center for Cosmology and Astro-Particle Physics at the Ohio State University, the Mitchell Institute for Fundamental Physics and Astronomy at Texas A&M University, Financiadora de Estudos e Projetos, Fundacao Carlos Chagas Filho de Amparo, Financiadora de Estudos e Projetos, Fundacao Carlos Chagas Filho de Amparo a Pesquisa do Estado do Rio de Janeiro, Conselho Nacional de Desenvolvimento Cientifico e Tecnologico and the Ministerio da Ciencia, Tecnologia e Inovacao, the Deutsche Forschungsgemeinschaft and the Collaborating Institutions in the Dark Energy Survey. The Collaborating Institutions are Argonne National Laboratory, the University of California at Santa Cruz, the University of Cambridge, Centro de Investigaciones Energeticas, Medioambientales y Tecnologicas-Madrid, the University of Chicago, University College London, the DES-Brazil Consortium, the University of Edinburgh, the Eidgenossische Technische Hochschule (ETH) Zurich, Fermi National Accelerator Laboratory, the University of Illinois at Urbana-Champaign, the Institut de Ciencies de l’Espai (IEEC/CSIC), the Institut de Fisica d’Altes Energies, Lawrence Berkeley National Laboratory, the Ludwig Maximilians Universitat Munchen and the associated Excellence Cluster Universe, the University of Michigan, NSF’s NOIRLab, the University of Nottingham, the Ohio State University, the University of Pennsylvania, the University of Portsmouth, SLAC National Accelerator Laboratory, Stanford University, the University of Sussex, and Texas A&M University. BASS is a key project of the Telescope Access Program (TAP), which has been funded by the National Astronomical Observatories of China, the Chinese Academy of Sciences (the Strategic Priority Research Program “The Emergence of Cosmological Structures” Grant # XDB09000000), and the Special Fund for Astronomy from the Ministry of Finance. The BASS is also supported by the External Cooperation Program of Chinese Academy of Sciences (Grant # 114A11KYSB20160057), and Chinese National Natural Science Foundation (Grant # 12120101003, # 11433005). The Legacy Survey team makes use of data products from the Near-Earth Object Wide-field Infrared Survey Explorer (NEOWISE), which is a project of the Jet Propulsion Laboratory/California Institute of Technology. NEOWISE is funded by the National Aeronautics and Space Administration. The Legacy Surveys imaging of the DESI footprint is supported by the Director, Office of Science, Office of High Energy Physics of the U.S. Department of Energy under Contract No. DE-AC02-05CH11231, by the National Energy Research Scientific Computing Center, a DOE Office of Science User Facility under the same contract; and by the U.S. National Science Foundation, Division of Astronomical Sciences under Contract No. AST-0950945 to NOAO.

**Catalogues.** SRG/eROSITA, the Rapid ASKAP Continuum Survey (CSIRO, Australian Square Kilometre Array Pathfinder) and the Dark Energy Survey, through the VizieR service. This work also used the SIMBAD service of the CDS, Strasbourg, the NASA/IPAC Extragalactic Database, NASA's Astrophysics Data System, the Astro Data Lab at NSF NOIRLab, and arXiv.
