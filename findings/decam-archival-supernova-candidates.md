---
id: decam-archival-supernova-candidates
name: DGB01-001
batch_count: 100
short_description: "A possible superluminous supernova from 2014 and 99 more supernova candidates, found in old telescope photos"
claim: >-
  100 short-lived points of light from 2013 to 2019 in public DECam images are archival supernova candidates with no spectrum
  and no match in the transient lists we could check. The lead, DGB01-001 (DECam J040021.78-172434.7), peaked at r = 19.90 in
  October 2014 and is a superluminous supernova candidate if its neighbour galaxy, at a SPHEREx redshift of 0.37 (0.34 to 0.41), is its host.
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
  figure: findings/assets/decam-archival-supernova-candidates/wall_of_100.webp
  figure_caption: "The 100 candidates, each centred in its clearest DECam photo. Own brightness scale per tile, 8.4″ wide. Orange: the lead, 001."
  cutouts:
    - src: findings/assets/decam-archival-supernova-candidates/2014-09-04.webp
      label: "DGB01-001 · 4 Sep 2014 · DECam r · not there yet"
    - src: findings/assets/decam-archival-supernova-candidates/2014-09-24.webp
      label: "DGB01-001 · 24 Sep 2014 · DECam r · brightening"
    - src: findings/assets/decam-archival-supernova-candidates/2014-09-30.webp
      label: "DGB01-001 · 30 Sep 2014 · DECam r · bright"
    - src: findings/assets/decam-archival-supernova-candidates/2014-12-15.webp
      label: "DGB01-001 · 15 Dec 2014 · DECam r · fading"
    - src: findings/assets/decam-archival-supernova-candidates/2015-12-17.webp
      label: "DGB01-001 · 17 Dec 2015 · DECam r · gone"
    - src: findings/assets/decam-archival-supernova-candidates/2017-11-24.webp
      label: "DGB01-001 · 24 Nov 2017 · DECam r · gone"
  cutout_label: "Lead candidate, real photos, DECam r-band, one shared stretch (N up, E left) · Dark Energy Survey / NOIRLab, Legacy Surveys DR10"
  fov_arcsec: 8.4

coords:
  ra_deg: 60.090765
  dec_deg: -17.409656
  epoch_mjd: 56930.34

identifiers:
  - "DGB01-001"
  - "DECam J040021.78-172434.7"
  - "DECam J051339.61-372932.9"
  - "DECam J032533.80-502833.5"
  - "DECam J042724.55-191413.4"
  - "DECam J040848.59-385617.2"
  - "DECam J040029.22-180841.7"
  - "DECam J033328.20-225703.8"
  - "DECam J030847.82-181246.8"
  - "DECam J010230.38-493002.9"
  - "DECam J010331.20-495723.7"
  - "DECam J234810.74-432045.9"
  - "DECam J041050.69-192339.4"
  - "DECam J034344.70-200346.3"
  - "DECam J030722.66-172330.5"
  - "DECam J035944.93-171550.4"
  - "DECam J001808.07-330353.6"
  - "DECam J221118.35-554302.8"
  - "DECam J042845.87-521528.1"
  - "DECam J040041.54-164626.7"
  - "DECam J035939.49-171137.9"

summary_rows:
  - label: batch
    value: "100 candidates, first seen 2013 to 2019"
    dim: "median 3 nights over 29 days; brightest magnitude 19.05 to 23.22, median 21.71"
  - label: second telescope
    value: "26 of 100"
    dim: "18 of them in Gaia DR4; the others in Pan-STARRS, SkyMapper or VST"
  - label: not counted
    value: "126 more lights, in the catalogue with reasons"
    dim: "123 with too little data, 3 probably not supernovae"
  - label: false-alarm test
    value: "0 of 774"
    dim: "light-seasons with two nights above 5 sigma at the same places in other years"
  - label: lead candidate
    value: "19 nights, 125 days, r = 19.90 ± 0.04"
    dim: "DECam, VST, Pan-STARRS, Gaia; 1.85 arcsec from WISEA J040021.74-172432.7"
  - label: lead, distance and power
    value: "z = 0.37 (0.34 to 0.41), peak M_r about -21.3"
    dim: "redshift of the neighbour galaxy from SPHEREx images; 6 of 265 known superluminous supernovae match its curve and brightness"
  - label: galaxy distances
    value: "23 of 100, z = 0.04 to 0.57"
    dim: "SPHEREx redshifts of neighbour galaxies; 21 of 21 accepted test galaxies within 0.055(1+z)"
  - label: likely kinds
    value: "5 lean type Ia, 2 lean type II"
    dim: "from brightness curves only; 3 more are maybes, 13 of the 24 with a distance can't be told"

viewer_data: {}

reproduce:
  command: "python3 findings/code/decam-archival-supernova-candidates/analyze.py"
  files:
    - path: findings/code/decam-archival-supernova-candidates/analyze.py
      label: "Prints every measured number quoted here (standard library only)"
    - path: findings/code/decam-archival-supernova-candidates/catalog.csv
      label: "All 226 lights measured: position, dates, brightness, neighbour galaxy, and why each was counted or not"
    - path: findings/code/decam-archival-supernova-candidates/photometry.csv
      label: "Forced photometry of all 226 lights, other seasons included"
    - path: findings/code/decam-archival-supernova-candidates/camera_places.csv
      label: "Where on the camera each light was detected (faulty-pixel test)"
    - path: findings/code/decam-archival-supernova-candidates/lead_wise.csv
      label: "WISE infrared brightness of the lead and its galaxy, by half-year"
    - path: findings/code/decam-archival-supernova-candidates/lead_comparison.csv
      label: "How well each of 265 superluminous supernovae matches the lead"
    - path: findings/code/decam-archival-supernova-candidates/distance_and_kind.py
      label: "How distances and likely kinds were judged (reference)"
    - path: findings/code/decam-archival-supernova-candidates/grading.py
      label: "The selection rules (reference; needs intermediate files)"
    - path: findings/code/decam-archival-supernova-candidates/smp.py
      label: "Forced-photometry method for DECam exposures (reference; needs the archive images)"
    - path: findings/code/decam-archival-supernova-candidates/xtel.py
      label: "Same method for the other telescopes' images (reference)"
  data_inputs: >-
    Calibrated DECam exposures via Legacy Surveys DR10 and the NOIRLab archive; Pan-STARRS1 DR2 warps (MAST);
    SkyMapper DR4 cutouts; VST images from the ESO archive; Gaia DR4 epoch photometry; SPHEREx quick-release images (IRSA);
    superluminous supernova curves from Gomez et al. 2024 (github.com/gmzsebastian/SLSNe).

credit:
  observed_by: "DECam at the Blanco telescope (public programs, including the Dark Energy Survey); Pan-STARRS1; SkyMapper; ESO VST; ESA Gaia; NASA SPHEREx; NASA WISE"
  measured_by: "Claude (Anthropic), for Derek Gathright"
  found_by: "Derek Gathright (@derek), with Claude (Anthropic)"

data:
  survey: "NOIRLab Source Catalog DR2, Legacy Surveys DR10, Pan-STARRS1 DR2, SkyMapper DR4, ESO VST archive, Gaia DR4, SPHEREx, WISE (through Legacy Surveys DR10)"
  release: "Public releases"
  usage_rules: "Public archive data; cutouts made from public DECam images"

known_check:
  date: "2026-12-23"
  sources:
    - "Fink copy of the Transient Name Server list (2012 to 2020, 84,427 entries; thin before 2016): nothing within 30 arcsec of any of the 100"
    - "Rochester bright supernova list, Open Supernova Catalog, Gaia Alerts, OGLE-IV transients: nothing within 30 arcsec; the known AT 2018pl was found in the first two and in OGLE as a test"
    - "VSX and Milliquas: no match"
    - "Skydex: every text file up to commit 44fda58d, 5 arcsec, including the catalogue of gaia-dr4-unlisted-transients: no match"
    - "Dark Energy Survey supernova fields: none of the 100 is within 1.6 degrees of one"
    - "Transient Name Server website, searched by hand by Derek Gathright on 2026-12-22 (US Pacific), 10 arcsec, all report dates: no result for the lead (AT 2016iib was found as a test)"
    - "NED, 20 arcsec around the lead: only the neighbour galaxy and a faint infrared source 11 arcsec away"
    - "Gomez et al. 2024 catalogue of superluminous supernovae: nothing within 6 degrees of the lead"
    - "NOT CHECKED: the Transient Name Server website for the other 99 (it refuses automated access from here), SIMBAD (service down), NED for part of the sample, the Pan-STARRS transient survey's own list, and paper texts"
  result: "None of the 100 is on any list that could be checked"
reported_to: "not yet"
---

## Plain-language summary
One hundred points of light appeared in telescope photos between 2013 and 2019, changed the way exploding stars do, and are missing in photos from other years. We found none of them on the supernova lists we could check, but nobody took a spectrum, so they remain possible supernovae. The standout may be a superluminous supernova, a rare and extreme kind, if it is as far away as the galaxy beside it.

## Introduction
Wide surveys of those years took many images that were never searched for transients in real time. These lights turned up as a by-product of a search for slow Solar System objects in the NOIRLab Source Catalog. A [similar search of Gaia DR4](https://skydex.org/gaia-dr4-unlisted-transients) is already on Skydex; the two samples share no object. Names of the form DGB01-001 are our own labels: the lead is 001 and the rest follow in order of first sighting.

## Methods
We measured 226 short-lived lights at a fixed position in every usable DECam exposure, modelling the galaxy from other years together with the point source. We then looked for the same lights in Pan-STARRS, SkyMapper, VST and Gaia. A light was counted if it was seen in at least two filters, on three nights over ten days (or on two nights with a clear change in brightness), and was absent in other years. After the rules, four lights that passed were set aside by hand for the reasons in the catalogue. The lead passes the rules, although no standard supernova template fits it closely.

For 43 lights with a neighbour galaxy bright enough, we built a rough spectrum of the galaxy from SPHEREx images and fitted a redshift; 23 passed our quality rule. For these and one galaxy with a published redshift, we compared the light's curve with templates of known supernova kinds at that distance.

As a false-alarm test we applied the same measurement to other seasons. None of 774 light-seasons had two nights above 5 sigma, so chance and camera faults should account for less than 0.4% of such windows (95% limit). A faulty pixel would stay at one place on the camera; all 100 lights were found at two or more places, and the three with only one clear DECam night were also seen by another telescope.

## Results
The 100 counted lights were seen on 2 to 19 nights, and 26 were also seen by another telescope.

![Brightness of DGB01-001 above its galaxy, by filter, in days since 20 September 2014](assets/decam-archival-supernova-candidates/brightness.webp)

The lead was absent on 4 September 2014 (r > 23.5), was caught at r = 21.30 by VST on 20 September, and reached r = 19.90 on 13 October. Gaia saw it at G = 19.9 on 17 October and G = 20.9 on 22 December, and it had faded to i = 20.95 by 23 January 2015. Its neighbour galaxy has a SPHEREx redshift of 0.37 (0.34 to 0.41), which puts the peak near absolute magnitude -21.3 in r. Six of 265 catalogued superluminous supernovae match its curve and brightness; the closest is SN 2019gqi (z = 0.36). It cooled from about 20,000 K to 7,000 K and lies off its galaxy's centre, unlike a flare from a central black hole. WISE shows no significant infrared glow from 2015 to early 2018, but would only have shown one brighter than about 9e42 erg/s, so this does not decide the kind.

By curve shape and distance, five of the others lean type Ia and two lean type II. The furthest clear redshift is 0.57 (DGB01-069).

## Discussion
The false-alarm test does not cover real objects that mimic supernovae. Thirteen of the 100 sit at the centre of a faint galaxy, where a flare from the galaxy's core is possible, and a few could be stellar outbursts. Every distance assumes that the light belongs to its neighbour galaxy. The lead's galaxy is luminous, which is unusual for hydrogen-poor superluminous supernovae, so the hydrogen-rich kind is as possible. Our judgement, not a calculation, is that 5 to 15 of the 100 may be something other than a supernova. Some may also turn out to be known, because the Transient Name Server itself was searched for only one.

We left out 126 lights: 123 with too few nights, filters or comparison photos, and 3 that are probably not supernovae. The lights are long gone, so the decisive next step is a proper spectrum of each neighbouring galaxy, starting with the lead's, which would fix the distances and true brightness.
