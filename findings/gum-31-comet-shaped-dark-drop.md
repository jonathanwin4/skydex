---
id: gum-31-comet-shaped-dark-drop
name: "J103741.9-584520, a comet-shaped dark drop of dust in Gum 31 (NGC 3324), with a small sibling"
short_description: "Roman and DECam independently detected a dark drop of dust in the Cosmic Cliffs region; Roman shows its rim and tail."
claim: "Roman and DECam independently show an isolated dark drop of dust in the star-forming region Gum 31 (NGC 3324): 14 to 25% darker than its surroundings in three Roman filters, and a dark spot at 6 to 8 sigma in DECam's i and z images. Roman alone shows its bright rim and a tail that points roughly away from the hot stars HD 92206 (about 1 in 20 random tails would fit as well), so it may be a small globule that they are eroding. We found no earlier description, though NASA published a picture of this field on 7 December 2026; the mass (at least 2 to 6 Jupiter masses) and whether a star is forming inside aren't known."
claim_type: measurement
kind: dark globule in a star-forming region
uat:
  - Cometary globules
  - Evaporating gaseous globules
  - H II regions
moving: false
discoverer: "Josh Ludan (@JMRLudan), with AI agents (Claude)"
discovered_date: "2026-12-23"
viewer: figure
images:
  cutout: null
  fov_arcsec: 30
  survey: auto
  figure: "findings/assets/gum-31-comet-shaped-dark-drop/figure.webp"
  figure_caption: "North is up, east is left. Contrast is strongly enhanced: the drop is only 14 to 25% darker than its surroundings. Left: the drop in Roman's near-infrared and red light; red is F158, green F106, blue F087 and F062 together. The arrow points to the hot stars HD 92206, 8.4 arcmin away. The straight streaks are spikes of a bright star outside the picture. Top right: DECam (i band) shows the same drop as a dark spot (circle). Bottom right: the small sibling, 15 arcmin away, in the same Roman colours. Images: NASA/STScI/MAST (Roman), Legacy Surveys / D. Lang (Perimeter Institute), CC BY 4.0 (DECam), cropped and labelled."
coords:
  ra_deg: 159.42474
  dec_deg: -58.75570
  epoch_mjd: null
identifiers:
  - "J103741.9-584520"
  - "J103812.9-583035"
summary_rows:
  - label: Roman
    value: "14, 25 and 20% darker than its surroundings"
    dim: "F062, F087 and F106, programme 1059, 23 October 2026"
  - label: DECam
    value: "7.7 sigma in i, 6.6 in z, 4.9 in r"
    dim: "Same dark spot, too small for DECam to show its shape"
  - label: Size
    value: "4,800 x 7,400 au"
    dim: "Dark core, for a distance of 2.3 kpc"
  - label: Tail
    value: "8 degrees from straight away from HD 92206"
    dim: "About 1 in 20 random tails would fit as well"
  - label: Mass
    value: "at least 2 to 6 Jupiter masses"
    dim: "From the shadow; the full mass isn't known"
viewer_data:
  export_pill: "A comet-shaped dark drop in Gum 31, seen by Roman and DECam"
reproduce:
  command: "python3 findings/code/gum-31-comet-shaped-dark-drop/verify.py"
  files:
    - path: findings/code/gum-31-comet-shaped-dark-drop/verify.py
      label: "Recomputes the quoted numbers from the tables here (standard library, a second)"
    - path: findings/code/gum-31-comet-shaped-dark-drop/roman_depths.csv
      label: "How dark both objects are in five Roman filters"
    - path: findings/code/gum-31-comet-shaped-dark-drop/profiles.csv
      label: "Cuts through both objects in five Roman filters"
    - path: findings/code/gum-31-comet-shaped-dark-drop/shadow_pixels.csv
      label: "Pixels of the dark cores, for size and least mass"
    - path: findings/code/gum-31-comet-shaped-dark-drop/single_exposures.csv
      label: "The drop in six single Roman exposures"
    - path: findings/code/gum-31-comet-shaped-dark-drop/decam_controls.csv
      label: "DECam contrast of both objects and of 1,000 random spots per band"
    - path: findings/code/gum-31-comet-shaped-dark-drop/decam_second_measure.csv
      label: "The drop in DECam i and z, measured a second way"
    - path: findings/code/gum-31-comet-shaped-dark-drop/vst_controls.csv
      label: "The same for the VST hydrogen-light images"
    - path: findings/code/gum-31-comet-shaped-dark-drop/tail_edges.csv
      label: "Edges of the tail"
    - path: findings/code/gum-31-comet-shaped-dark-drop/rim.csv
      label: "Brightness of the rim by direction"
    - path: findings/code/gum-31-comet-shaped-dark-drop/red_stars.csv
      label: "Red sources in and around the drop"
    - path: findings/code/gum-31-comet-shaped-dark-drop/places.csv
      label: "Positions of the hot stars and nearby gas clumps"
    - path: findings/code/gum-31-comet-shaped-dark-drop/comparison_globules.csv
      label: "Sizes and masses of known globules"
    - path: findings/code/gum-31-comet-shaped-dark-drop/searches.json
      label: "Log of the catalogue and literature searches"
    - path: findings/code/gum-31-comet-shaped-dark-drop/README.md
      label: "Data, method, limits and full acknowledgements"
  data_inputs: "Roman WFI F062, F087, F106, F158 and F213 images of programme 1059 (MAST); DECaPS2 g, r, i, z, Y images; VPHAS+ DR4 hydrogen-light images"
credit:
  observed_by: "NASA Nancy Grace Roman Space Telescope, commissioning programme 1059; Dark Energy Camera (DECaPS2); ESO VST (VPHAS+)"
  measured_by: "Josh Ludan, with AI agents (Claude), from public data"
  found_by: "Josh Ludan, with AI agents (Claude), in public Roman images that NASA had already shown as a picture"
data:
  survey: "Roman programme 1059; DECaPS2; VPHAS+"
  release: "Roman images public at MAST since December 2026; DECaPS2; VPHAS+ DR4"
  usage_rules: "Roman: public at MAST without login; MAST lists NASA mission data as CC0. This work is based in part on observations made with the NASA Nancy Grace Roman Space Telescope, obtained from the Mikulski Archive for Space Telescopes at the Space Telescope Science Institute, PID 1059. DECam image: Legacy Surveys / D. Lang (Perimeter Institute), CC BY 4.0. VST: measured values only, programme 177.D-3023. Full acknowledgements in the README."
known_check:
  date: "2026-12-23"
  sources: ["SIMBAD", "VizieR (single catalogues)", "NASA ADS", "arXiv", "Zenodo", "Skydex", "NASA and ESO pictures", "web search"]
  result: "We found no earlier description of either object. SIMBAD has nothing within 20 arcsec of the drop. The 288 listed globulettes of the Carina Nebula (J/A+A/565/A107) all lie farther south. Papers on this region (arXiv:1506.08160, arXiv:2210.01101, arXiv:2612.34154) don't mention it. A Hubble search for small clouds in two other parts of NGC 3324 found none (arXiv:astro-ph/0602545). The drop is visible in NASA's Roman picture of 7 December 2026, without a caption or close-up. Neither Hubble nor JWST has imaged it. Not reached: amateur galleries (no search by position), social media, all VizieR catalogues at once, and VizieR's young-star, SPICY and Spitzer dark-cloud lists. Full log: findings/code/gum-31-comet-shaped-dark-drop/searches.json."
reported_to: "not yet"
---

## Plain-language summary

A dark drop of dust floats in the glowing gas of the Cosmic Cliffs region, shaped like a comet: a dark head, a bright rim and a pale tail. Hot young stars nearby may be wearing it away.

## Introduction

NASA's Roman picture of 7 December 2026 shows this drop, but no caption mentions it; ESO's 2012 picture (eso1207a) has at most a smudge there. Glowing nebulae hold many tiny dark clouds called globulettes, possible birthplaces of free-floating planets (Gahm et al. 2007, AJ 133, 1795). Hubble images showed 288 in the Carina Nebula (Grenman & Gahm 2014, A&A 565, A107), but none at two other places in its neighbour NGC 3324, the star cluster inside Gum 31 (De Marco et al. 2006, AJ 131, 2580).

## Methods

We looked for small dark spots in Roman images of programme 1059 (23 October 2026) and compared each with the glow around it. In DECam images (DECaPS2) we compared the same place with 1,000 random spots of equal size and similar glow. Six single Roman exposures, on two different parts of the detector, show the same shape, so it isn't an image flaw.

## Results

**DECam independently shows the dark drop** at 7.7σ in i and 6.6σ in z (about 6σ with a second measure). In either, at most 1 in 1,000 random spots is as dark, always beside bright stars. The rim and tail rest on Roman alone.

| | The drop | The sibling |
|---|---|---|
| RA, Dec (°) | 159.4247, −58.7557 | 159.5539, −58.5098 |
| Dark part, at 2.3 kpc | 2.1 × 3.2″, 4,800 × 7,400 au | 1.3 × 1.5″, 2,900 × 3,400 au |
| DECam | **7.7σ (i), 6.6σ (z)**, 4.9σ (r) | about 3σ (r), not seen in g, i, z, Y |
| VST hydrogen light | about 2.5σ | 3.1 to 3.5σ |
| Roman F062 (0.62 µm) | 14 ± 4% darker | 4.4 ± 0.8% darker |
| Roman F087 (0.87 µm) | 25 ± 8% darker | no difference (1 ± 3%) |
| Roman F106 (1.06 µm) | 20 ± 7% darker | 6 ± 4% brighter |
| Roman F158 (1.58 µm) | no clear difference (6 ± 6% brighter) | 26 ± 9% brighter |
| Roman F213 (2.13 µm) | 12 ± 3% brighter | 16 ± 6% brighter |
| Least mass, from the shadow | 2 (F062) to 6 (F087) Jupiters | 0.2 Jupiters (F062) |

**The tail** points to position angle 160 to 170°, depending on the method. Straight away from the hot stars HD 92206 A and B (8.4′) would be 162°. About 1 in 20 random tails would fit as well, and the dark core leans differently (198°). The rim is brightest in the west and northwest, towards the supergiant HD 92207 (2.3′), which may help to light it.

**The sibling,** 15′ to the north, is a tiny droplet: dark in one Roman filter only, a glowing shell in the infrared, brightest towards HD 92206. VST and DECam show it as a faint dark dot, so it is less certain.

## Discussion

**What it may be.** A gap in the glow would be dark at every wavelength; this spot is bright at 2.13 µm and has a bright rim, as a dust cloud would. The shape fits a small globule whose surface hot starlight is evaporating. Its mean radius, about 3,000 au, is above that of most Carina globulettes (under 1,000 au) but usual in other nebulae. The Tadpole in Carina is just as large; it holds about 1.9 Suns of gas and a young star (Reiter et al. 2020, MNRAS 496, 394).

**A star inside?** Not known. Three red points show at 1.6 and 2.1 µm, none at the darkest place; chance would put one or two there.

**Mass.** Light in front hides part of the shadow, so 2 to 6 Jupiter masses is a lower limit. If the red points are stars behind the drop, their colour hints at much more.

**Limits.** The distance is the cluster's (Göppl & Preibisch 2022, A&A 660, A11), not measured for the drop. The tail's tilt towards or away from us is unknown.

A carbon monoxide map with ALMA would give its mass and motion, and could reveal a hidden young star.
