---
id: decam-archival-supernova-candidates-2
name: DGB02-009
batch_count: 264
short_description: "264 more supernova candidates in old telescope photos; the lead shone for two months on a galaxy's outer ring"
claim: >-
  264 short-lived points of light from 2013 to 2018 in public DECam images are archival supernova candidates with no spectrum
  and no match in the transient lists we could check. The lead, DGB02-009 (DECam J011531.62-440417.9), stood on the outer ring of
  a barred galaxy at redshift 0.147 from 3 October 2013, stayed bright for two months while it cooled, and was gone in later years.
claim_type: archival transient candidates
status: candidate
kind: supernova-candidate
uat:
  - Supernovae
  - Transient sources
  - Sky surveys
moving: false
discoverer: "Derek Gathright (@derek), with Claude (Anthropic)"
discovered_date: "2026-12-23"
viewer: figure

images:
  figure: findings/assets/decam-archival-supernova-candidates-2/wall_of_264.webp
  figure_caption: "The 264 candidates, each centred in a clear DECam photo. Own brightness scale per tile, 8.4″ wide. Orange: the lead, 009."
  cutouts:
    - src: findings/assets/decam-archival-supernova-candidates-2/lead_2013-10-11.webp
      label: "DGB02-009 · 11 Oct 2013 · DECam r · bright"
    - src: findings/assets/decam-archival-supernova-candidates-2/lead_2013-12-02.webp
      label: "DGB02-009 · 2 Dec 2013 · DECam r · still bright"
    - src: findings/assets/decam-archival-supernova-candidates-2/lead_fading_2013-12-29.webp
      label: "DGB02-009 · 29 Dec 2013 · DECam r · fading"
    - src: findings/assets/decam-archival-supernova-candidates-2/lead_gone_2016-08-29.webp
      label: "DGB02-009 · 29 Aug 2016 · DECam r · gone"
    - src: findings/assets/decam-archival-supernova-candidates-2/lead_gone_2017-12-12.webp
      label: "DGB02-009 · 12 Dec 2017 · DECam r · gone"
    - src: findings/assets/decam-archival-supernova-candidates-2/lead_gone_2018-11-30.webp
      label: "DGB02-009 · 30 Nov 2018 · DECam r · gone"
  cutout_label: "Lead candidate, real photos, DECam r-band, scaled to equal galaxy brightness (N up, E left) · NOIRLab, Legacy Surveys DR10"
  fov_arcsec: 16

coords:
  ra_deg: 18.88178
  dec_deg: -44.07166
  epoch_mjd: 56568.335

identifiers:
  - "DGB02-009"
  - "DECam J011531.62-440417.9"
  - "DECam J015048.34-262342.7"
  - "DECam J225001.33-471556.2"
  - "DECam J215625.16-525507.6"
  - "DECam J230932.15-552926.7"
  - "DECam J230011.36-552911.2"
  - "DECam J230039.97-580739.6"
  - "DECam J231000.02-585726.3"
  - "DECam J013358.83-525345.4"
  - "DECam J005449.06-525514.1"
  - "DECam J022104.06-441720.4"
  - "DECam J023602.34-500046.1"
  - "DECam J030953.71-441226.5"
  - "DECam J031105.60-440855.7"
  - "DECam J032943.46-451011.0"
  - "DECam J001846.06-540240.9"
  - "DECam J020647.53-572032.4"
  - "DECam J024133.59-480136.7"
  - "DECam J044210.19-564756.3"
  - "DECam J024357.37-483900.5"

summary_rows:
  - label: batch
    value: "264 candidates, first seen 2013 to 2018"
    dim: "median 3 nights over 30 days; brightest magnitude 19.06 to 23.15, median 21.88"
  - label: second telescope
    value: "29 of 264"
    dim: "21 in Gaia DR4 (dates and brightness in gaia_visits.csv), 5 in Pan-STARRS, 3 in VST photos; SkyMapper also saw two of the Gaia lights"
  - label: not counted
    value: "459 more lights, in the catalogue with reasons"
    dim: "333 new ones, 6 of them probably not supernovae; 126 already listed with DGB01"
  - label: false-alarm test
    value: "0 of 2,002"
    dim: "light-seasons with two nights above 5 sigma at the same places in other years"
  - label: lead candidate
    value: "10 nights, 103 days, g = 20.13 ± 0.01 at its brightest"
    dim: "DECam grz; no photo from before it appeared; absent on 12 nights from 2015 to 2018"
  - label: lead, home galaxy
    value: "LCRS B011318.3-442012, redshift 0.1469"
    dim: "published spectrum (Las Campanas Redshift Survey); the light is 2.9 arcsec, or 7.5 kpc, from its centre"
  - label: lead, true brightness
    value: "about -19 in absolute g magnitude"
    dim: "if that galaxy is home; our fits take -16.9 as typical for a type II"
  - label: lead, likely kind
    value: "open: closest to a very bright, short type II"
    dim: "no library curve fits at the galaxy's distance (best chi-squared 77 for 11 measurements)"
  - label: galaxy redshifts
    value: "54 of 264, z = 0.02 to 0.47"
    dim: "neighbour galaxies: 48 from SPHEREx images, 6 published (LCRS and others, through NED); 24 more measured without a clear answer"

viewer_data: {}

reproduce:
  command: "python3 findings/code/decam-archival-supernova-candidates-2/analyze.py"
  files:
    - path: findings/code/decam-archival-supernova-candidates-2/analyze.py
      label: "Prints every measured number quoted here (standard library only)"
    - path: findings/code/decam-archival-supernova-candidates-2/catalog.csv
      label: "All 723 lights: position, dates, brightness, neighbour galaxy, and why each was counted or not"
    - path: findings/code/decam-archival-supernova-candidates-2/photometry_counted.csv
      label: "Forced photometry of the 264 counted lights, other seasons included"
    - path: findings/code/decam-archival-supernova-candidates-2/photometry_not_counted.csv
      label: "The same for the 333 new lights that were not counted"
    - path: findings/code/decam-archival-supernova-candidates-2/camera_places.csv
      label: "Where on the camera each light was detected (faulty-pixel test)"
    - path: findings/code/decam-archival-supernova-candidates-2/lead_shapes.csv
      label: "How well each supernova kind fits the lead, at the galaxy's distance and with the distance free"
    - path: findings/code/decam-archival-supernova-candidates-2/galaxy_distances.csv
      label: "Redshifts of the neighbour galaxies, and each light's true brightness and likely kind there"
    - path: findings/code/decam-archival-supernova-candidates-2/gaia_visits.csv
      label: "Date and brightness of every Gaia DR4 measurement of 21 lights"
    - path: findings/code/decam-archival-supernova-candidates-2/other_telescope_photos.csv
      label: "SkyMapper and VST photos of eight lights: dates, brightness or significance, and which count as sightings"
    - path: findings/code/decam-archival-supernova-candidates-2/core_sources.csv
      label: "Faint sources under 28 lights: how much of each is the light itself"
    - path: findings/code/decam-archival-supernova-candidates-2/spherex_fetch.py
      label: "Cuts out the SPHEREx images (reference)"
    - path: findings/code/decam-archival-supernova-candidates-2/spherex_fit.py
      label: "SPHEREx spectrum and redshift of a galaxy (reference; needs the cutouts)"
    - path: findings/code/decam-archival-supernova-candidates-2/kinds_at_distance.py
      label: "Odds of each supernova kind at the galaxy's distance (reference)"
    - path: findings/code/decam-archival-supernova-candidates-2/grading.py
      label: "The selection rules (reference; needs intermediate files)"
    - path: findings/code/decam-archival-supernova-candidates-2/smp.py
      label: "Forced-photometry method for DECam exposures (reference; needs the archive images)"
  data_inputs: >-
    Calibrated DECam exposures via Legacy Surveys DR10; Pan-STARRS1 DR2 detections (MAST); Gaia DR3 and DR4 (ESA archive);
    galaxy positions and photometric redshifts from Legacy Surveys DR10; SPHEREx quick-release images (IRSA);
    galaxy template spectra of Brown et al. 2014; NED; NEOWISE single exposures (IRSA); SkyMapper DR4; VST ATLAS and KiDS photos (ESO archive); eROSITA eRASS1 catalogue.

credit:
  observed_by: "DECam at the Blanco telescope (public programs, including the Dark Energy Survey); Pan-STARRS1; ESA Gaia; SkyMapper; VST (ESO); NASA SPHEREx"
  measured_by: "Claude (Anthropic), for Derek Gathright"
  found_by: "Derek Gathright (@derek), with Claude (Anthropic)"

data:
  survey: "NOIRLab Source Catalog DR2, Legacy Surveys DR10, Pan-STARRS1 DR2, Gaia DR3 and DR4, SkyMapper DR4, VST ATLAS and KiDS, SPHEREx quick release"
  release: "Public releases"
  usage_rules: "Public archive data; cutouts made from public DECam images"

known_check:
  date: "2026-12-23"
  sources:
    - "Fink copy of the Transient Name Server list (thin before 2016), Rochester bright supernova list, Open Supernova Catalog, Gaia Alerts: nothing within 10 arcsec of any of the 264"
    - "Gaia supernova class: in DR4 only one of our lights has it; it was already on Skydex (in gaia-dr4-unlisted-transients), so it is not counted. DR3 also gives it to DGB02-182, with a low score of 0.27"
    - "NED, 10 arcsec around all 264: no transient (SN 2011fe was found as a test); around the lead: only its galaxy"
    - "VSX and Milliquas, 5 arcsec: no match (Mira and 3C 273 were found as tests)"
    - "SUMSS and NVSS radio catalogues, 8 arcsec: no match among the counted lights"
    - "Skydex: every text file up to commit befa6ce9, 5 arcsec: no match; the nearest DGB01 light is more than 20 arcmin away"
    - "Transient Name Server website: Derek Gathright searched it by hand on 2026-12-23 at DGB02-009 and DGB02-188 (10 arcsec, last 20 years): no results. The other 262 were not searched there"
    - "Star Hunter light check (Rochester, a TNS copy, Open Supernova Catalog, VSX, Gaia supernova class, CatWISE motion), 10 arcsec: no listed event at any of the 264 (AT 2018pl was found as a test). It flagged a moving infrared source near DGB02-208 (6.0 arcsec away) and DGB02-240 (1.6 arcsec, blended with its galaxy; the light itself faded in place and is absent in other years)"
    - "Known asteroids (SkyBoT, through the same check): 77 of 264 clear on the dates tested (often only the first and last), the lead among them; no answer for the rest. Every light stayed at one place for days to weeks, which an asteroid cannot do"
    - "eROSITA eRASS1 X-ray catalogue: a very weak source (4 counts) 4.8 arcsec from the lead, which may belong to its galaxy; weaker matches near DGB02-032 (5.6 arcsec) and DGB02-153 (7.9 arcsec)"
    - "NOT CHECKED: SIMBAD (service down), the Pan-STARRS transient survey's own list, and paper texts"
  result: "None of the 264 is on any list that could be checked"
reported_to: "not yet"
---

## Plain-language summary
Between 2013 and 2018, 264 points of light appeared in telescope photos, changed the way exploding stars do, and are missing in photos from other years. We found none of them on the supernova lists we could check, but nobody took a spectrum, so they remain possible supernovae. The lead shone on the outer ring of a galaxy for two months in late 2013, then faded away. It behaved like an exploding giant star, but an unusually bright one.

## Introduction
This is the second batch from the same search as [DGB01](https://skydex.org/decam-archival-supernova-candidates). The lights turned up as a by-product of hunts for slow Solar System objects and supernovae in the NOIRLab Source Catalog. No light is counted in both batches. Names of the form DGB02-009 are our own labels, mostly in order of first sighting.

## Methods
We used the DGB01 rules. Each of 597 new lights was measured at a fixed position in the usable DECam exposures, modelling the galaxy from other years together with the point source. A light was counted if it was seen in at least two filters, on three nights over ten days (or on two nights with a clear change in brightness), and was absent in other years. Eight counted lights come from a supernova hunt and rest on that hunt's own measurements; the rest were also compared with standard supernova curves. Every counted light was then looked at by eye. Seven that passed the rules were set aside by hand, one because it lies at a radio source and could be a flaring galaxy core.

As a false-alarm test we applied the same measurement to other seasons. None of 2,002 light-seasons had two nights above 5 sigma (95% limit 0.15%). A faulty pixel would stay at one place on the camera; all 264 lights were found at two or more places.

For 78 lights with a bright enough neighbour galaxy we built a rough spectrum of that galaxy from SPHEREx images and fitted its redshift, with rules set beforehand on galaxies of known distance. The six that also have a published redshift agree within 0.02. The true brightness then follows, if that galaxy is the light's home.

## Results
The 264 lights were seen on 2 to 12 nights, and 29 were also seen by another telescope.

![Brightness of DGB02-009 above its galaxy, by filter, in days since 3 October 2013](assets/decam-archival-supernova-candidates-2/brightness.webp)

The lead was already bright in our first photo, on 3 October 2013 (g = 20.13). Its green light faded first, a sign of cooling, while its red light held near r = 20.3 until 2 December. It then lost a magnitude in 27 days, was last seen on 14 January 2014, and was gone from 2015 on. Its galaxy has a published redshift of 0.1469, which puts the light near absolute magnitude -19 in g.

A long, cooling glow followed by a drop is how a type II supernova, the explosion of a giant star, behaves. This one would be about two magnitudes brighter than a typical type II, like the few [bright ones with short plateaus](https://arxiv.org/abs/2010.15566). It is unlikely to be the galaxy's own core flaring: it sits 7.5 kpc from the centre, it cooled, and the galaxy's infrared light has been steady since late 2013.

In all, 54 neighbour galaxies have a clear redshift, from 0.02 to 0.47. At those distances 20 lights look like type Ia (the odds are at least 90%) and 3 like type II; the others are open or untested.

![True brightness of the candidates against the redshift of the neighbour galaxy](assets/decam-archival-supernova-candidates-2/true_brightness.webp)

Four more stand out. DGB02-188 appeared within 12 days of an empty photo, and three telescopes saw it stay near magnitude 20 for more than two months; its distance is open. DGB02-215 and DGB02-251 would reach absolute magnitude -20.6 in r, about three times a normal type Ia, but 215 was photographed on only three nights and both distances are our own estimates. DGB02-055 stayed near its peak for about two months, and no standard curve fits it at its galaxy's redshift of 0.23.

![Photos and true brightness of DGB02-009 and DGB02-215](assets/decam-archival-supernova-candidates-2/standouts.webp)

## Discussion
The lead's kind is open. No curve in our library fits it at its galaxy's distance. An ordinary type II at redshift 0.02 fits far better, so it could be a nearer, fainter supernova in a dwarf galaxy too dim to see. The chance of lining up this closely with such a bright galaxy by accident is about 1 in 1,000. We also never saw it rise, and only one telescope recorded it.

The false-alarm test does not cover real objects that mimic supernovae. A redshift belongs to the neighbour galaxy, not to the light. Under 28 lights the survey lists a faint source, which could be a galaxy with a flaring core; but of 23 we could compare, 18 owe at least half of that source to the light itself, left in the stacked images. Some lights may turn out to be known, because only two were searched on the Transient Name Server itself.

The lights are long gone, so the next step is a proper spectrum of the galaxies beside the others that stand out, and deeper images to look for fainter homes.
