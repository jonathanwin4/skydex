# A comet-shaped dark drop in Gum 31 (NGC 3324), with a small sibling

`python3 verify.py` recomputes the quoted numbers from the tables in this folder (standard library only). Offsets are in arcsec east and north of the centre of the dark core. Position angles run from north through east. Lengths and masses use a distance of 2.3 kpc; the Gaia distance of the cluster NGC 3324 agrees with that of the Carina Nebula, about 2.35 kpc (Göppl & Preibisch 2022, A&A 660, A11).

## Data

- **Roman:** WFI level 3 images of commissioning programme 1059, taken 23 October 2026 from 06:38 UT, one filter after another, public at MAST without login (the `access` field reads PUBLIC for all 120 products that cover the two places). Drop: file sets `r01059_p_v01001001001002_160m57x54y28_f062`, `r01059_p_v01001001002002_160m57x54y28_f087`, `r01059_p_v01001001003002_160m57x54y28_f106`, `r01059_p_v01001001005002_160m57x54y28_f158`, `r01059_p_v01001001007002_160m57x54y28_f213` (six exposures each). Sibling: the same visits, sky cell `160m57x53y32`.
- **DECam:** DECaPS2 images (Saydjari et al. 2023, ApJS 264, 28) in g, r, i, z and Y from the Legacy Surveys viewer, 0.25 arcsec pixels.
- **VST:** VPHAS+ DR4 hydrogen (H-alpha) images. Only measured values are given here.

## Method

- **Shadow:** stars were removed with a small minimum-then-maximum filter (0.5 arcsec) and the image was smoothed slightly. The dark core is the connected area in F062 that is darker than half way between the darkest point and the glow around it. `depth` compares the median of the darkest quarter of the core with a ring 1.5 to 2.6 core radii out. The quoted error is the scatter of the glow in that ring. It is larger than the noise and allows for the patchy nebula. Axes are four times the spread of the core's pixels.
- **Mass:** each pixel's darkness was turned into extinction (A/A_V = 0.86, 0.55 and 0.39 for F062, F087 and F106; Cardelli et al. 1989, R_V = 3.1) and then into gas (1.87e21 hydrogen atoms per square cm per magnitude, 1.4 for helium): 2.7 Jupiter masses per square arcsec per magnitude. No light in front of the drop was subtracted. Such light hides mass, so these are lower limits.
- **DECam and VST:** median brightness of a ring minus median of the core, for the object and for random spots of the same size with similar glow (DECam 1,000, VST 200). The significance is the object's contrast against the scatter of the spots. Over every position with similar glow in the 2.5 arcmin field, a share of 0.0005 (i), 0.0004 (z) and 0.005 (r) is as dark as the drop; in i and z all of these lie within about 5 arcsec of a bright star. A second measure for the drop (means instead of medians, stars masked, core radius 1 arcsec, ring 2.2 to 4.5 arcsec, all positions in the field) gives 5.9 sigma in i and 5.8 in z (`decam_second_measure.csv`), and only about 2 in r. With other choices of spots VST gives 2.4 to 2.8 for the drop and 3.1 to 3.5 for the sibling. In DECam r an edge between two images runs beside the drop; i and z don't have it.
- **Single exposures:** two of the six exposures in each of F062, F087 and F106 were opened. The drop falls on detector positions 2,200 pixels apart and has the same shape and depth in all six (`single_exposures.csv`; ring 2.4 to 4 arcsec).
- **Tail:** the steepest edges of the lit envelope were found in cuts 1 to 4 arcsec south of the core; farther south a star spike crosses it. The line through the mid-points gives position angle 170 degrees in both F087 and F106, with a fit error of 2 degrees. The east edge blends into the nebula, so the true uncertainty is larger: the line about which the whole outline is most nearly a mirror image runs at 160 to 165 degrees. The dark core is longest at 18/198 degrees.
- **Hot stars:** positions from SIMBAD. HD 92206 A and B are both O6V, HD 92206 C (CD-57 3378) is O8V + O9.7V. The directions away from them are 162, 163 and 158 degrees.
- **Star spikes:** the straight streaks in the picture run at position angle 306 to 308 degrees; HD 92207 lies at 305 degrees, 2.35 arcmin away.

## What red stars say about the mass

Three red sources show inside the dark core in F158 and F213. About 1.6 field stars as bright as the faintest are expected there by chance. A fourth peak in `red_stars.csv`, 1.19 arcsec west, lies in the halo of the brightest one and isn't counted; peaks within 0.45 arcsec of a source at least 4 times brighter are left out everywhere. Compared with the median colour of stars nearby the three are redder by 0.76 to 0.87 mag in F158-F213. If all of that came from dust in the drop, it would hold roughly 140 to 220 Jupiter masses. They may be naturally red, lie in front, or be reddened by other clouds, so this is an estimate and not a measurement. None of them lies at the darkest place; the nearest is 0.9 arcsec (2,000 au) from it.

## Dust or a gap?

A gap in the glow would be dark in every filter. The drop is dark in F062, F087 and F106, about level in F158 and brighter than its surroundings in F213, and it has a bright rim. Dust blocks short wavelengths most; that the drop is least dark in F062 fits glowing hydrogen in front of it, which is strongest in that filter.

## Limits

- Each number rests on early Roman images taken during commissioning; calibration can change.
- At 2.1 microns the core is brighter than its surroundings. Starlight scattered by dust and glowing hydrogen molecules could both do this, and the images can't separate them.
- The nearest listed gas clump (number 37 of Duronea et al. 2015, A&A 582, A2; 64 x 60 arcsec) has its centre 45 arcsec from the drop. The sibling lies 19 arcsec from the centre of clump 47 (90 x 81 arcsec), so it is seen in front of or inside that clump.
- The comparison with other globulettes mixes methods and distances; see `comparison_globules.csv`.

## Files

- `roman_depths.csv`: brightness of core and surroundings in five Roman filters.
- `profiles.csv`: cuts through both objects, relative to the surroundings.
- `shadow_pixels.csv`: the pixels of the dark cores, relative to the surroundings.
- `single_exposures.csv`: the drop in six single Roman exposures.
- `decam_controls.csv`, `vst_controls.csv`: contrast of the objects and of the random spots.
- `decam_second_measure.csv`: the drop in i and z measured a second way.
- `tail_edges.csv`, `rim.csv`: edges of the lit envelope; peak brightness of the rim relative to a point 2.3 arcsec out, by direction.
- `red_stars.csv`: sources in F213 with F158 flux.
- `places.csv`, `comparison_globules.csv`: positions of stars and clumps; sizes and masses of known globules.
- `searches.json`: search log. `verify.py`: recomputes the quoted numbers.

## Picture credits and licences

- Roman images: NASA/STScI/MAST. MAST lists NASA mission data as CC0.
- DECam image: CC BY 4.0, credit "Legacy Surveys / D. Lang (Perimeter Institute)" (https://www.legacysurvey.org/acknowledgment/, which names the DECaPS layer).
- The colour pictures use one brightness scaling (arcsinh) for all filters. The DECam picture is shown on a linear scale with a mild brightening.

## Acknowledgements

**Roman.** This work is based in part on observations made with the NASA Nancy Grace Roman Space Telescope. Roman is supported by NASA's Science Mission Directorate. The data were obtained from the Mikulski Archive for Space Telescopes at the Space Telescope Science Institute, which is operated by the Association of Universities for Research in Astronomy, Inc., under NASA contract NAS5-26555 for Roman. These observations are associated with the commissioning programme "CAR 169.1: Mosaics and Dithers", PID 1059.

**DECam.** This project used data obtained with the Dark Energy Camera (DECam), which was constructed by the Dark Energy Survey (DES) collaboration. Funding for the DES Projects has been provided by the U.S. Department of Energy, the U.S. National Science Foundation, the Ministry of Science and Education of Spain, the Science and Technology Facilities Council of the United Kingdom, the Higher Education Funding Council for England, the National Center for Supercomputing Applications at the University of Illinois at Urbana-Champaign, the Kavli Institute of Cosmological Physics at the University of Chicago, Center for Cosmology and Astro-Particle Physics at the Ohio State University, the Mitchell Institute for Fundamental Physics and Astronomy at Texas A&M University, Financiadora de Estudos e Projetos, Fundacao Carlos Chagas Filho de Amparo, Financiadora de Estudos e Projetos, Fundacao Carlos Chagas Filho de Amparo a Pesquisa do Estado do Rio de Janeiro, Conselho Nacional de Desenvolvimento Cientifico e Tecnologico and the Ministerio da Ciencia, Tecnologia e Inovacao, the Deutsche Forschungsgemeinschaft and the Collaborating Institutions in the Dark Energy Survey. The Collaborating Institutions are Argonne National Laboratory, the University of California at Santa Cruz, the University of Cambridge, Centro de Investigaciones Energeticas, Medioambientales y Tecnologicas-Madrid, the University of Chicago, University College London, the DES-Brazil Consortium, the University of Edinburgh, the Eidgenossische Technische Hochschule (ETH) Zurich, Fermi National Accelerator Laboratory, the University of Illinois at Urbana-Champaign, the Institut de Ciencies de l’Espai (IEEC/CSIC), the Institut de Fisica d’Altes Energies, Lawrence Berkeley National Laboratory, the Ludwig Maximilians Universitat Munchen and the associated Excellence Cluster Universe, the University of Michigan, NSF’s NOIRLab, the University of Nottingham, the Ohio State University, the University of Pennsylvania, the University of Portsmouth, SLAC National Accelerator Laboratory, Stanford University, the University of Sussex, and Texas A&M University.

**VST.** Based on data products from observations made with ESO Telescopes at the La Silla Paranal Observatory under programme ID 177.D-3023, as part of the VST Photometric H-alpha Survey of the Southern Galactic Plane and Bulge (VPHAS+, www.vphas.eu).

This work used the VizieR and SIMBAD services of the CDS, Strasbourg, NASA's Astrophysics Data System, and arXiv.
