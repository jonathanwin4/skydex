---
id: 2007-ck66-recovery
name: "2007 CK66, a distant object last reported in 2007"
short_description: "A distant icy world followed for only two nights in 2007 is in public images from 2003 to 2025"
claim: "Fifty-three positions of 2007 CK66 measured on 25 nights in public CFHT, DECam and Subaru images from 2003 to 2025 fit one orbit (a = 62.89 au, e = 0.446, i = 2.09 deg, rms 0.07 arcsec) that reproduces the two discovery nights of 2007, and place the object in the 3:1 resonance with Neptune."
claim_type: recovery
kind: trans-neptunian-object
uat:
  - Trans-Neptunian objects
  - Kuiper belt
moving: true
discoverer: "Gioele Cerati (@gioelecerati)"
discovered_date: "2026-11-18"
viewer: solar-orbit
identifiers:
  - "2007 CK66"
  - "K07C66K"
images:
  fov_arcsec: 20
  scale_label: "20″ stamps, north up, east left, object at the centre"
  cutouts:
    - src: findings/assets/2007-ck66-recovery/2003-04-25_cfht_r.webp
      label: "CFHT MegaCam r · 2003-04-25 · 140 s · S/N 9"
      crosshair: [0.5, 0.5]
    - src: findings/assets/2007-ck66-recovery/2006-02-06_cfht_r.webp
      label: "CFHT MegaCam r · 2006-02-06 · 110 s · S/N 14"
      crosshair: [0.5, 0.5]
    - src: findings/assets/2007-ck66-recovery/2018-03-19_decam_r.webp
      label: "DECam r · 2018-03-19 · 46 s · S/N 11"
      crosshair: [0.5, 0.5]
    - src: findings/assets/2007-ck66-recovery/2020-01-20_hsc_r.webp
      label: "Subaru HSC r · 2020-01-20 · 150 s · S/N 67"
      crosshair: [0.5, 0.5]
    - src: findings/assets/2007-ck66-recovery/2025-05-17_decam_r.webp
      label: "DECam r · 2025-05-17 · 40 s · S/N 7"
      crosshair: [0.5, 0.5]
summary_rows:
  - label: new positions
    value: "53 on 25 nights"
    dim: "CFHT 20 (2003–2011) · DECam 9 (2016–2025) · Subaru 24 (2020)"
  - label: observed arc
    value: "22.2 years, was 1 day"
    dim: "2003-02-24 to 2025-05-17 · 12 oppositions with 2007"
  - label: orbit
    value: "a 62.894 au, e 0.4463, i 2.095°"
    dim: "barycentric · perihelion 34.82 au, passed in September 2021"
  - label: resonance
    value: "3:1 with Neptune"
    dim: "101 of 101 orbits stay in it for 10 million years"
  - label: test on 2007
    value: "0.05″"
    dim: "distance from the discovery images, not used in the fit, remeasured on Gaia DR3"
viewer_data:
  export_pill: "2007 CK66 · 3:1 resonance · 2003 to 2025"
  el:
    a: 63.1207886
    e: 0.4485392
    i: 2.0913115
    node: 328.2132461
    peri: 201.2539171
    M0: 3.1096723
    n: 0.0019653780
    epoch: 2461000.5
  obs_jd: [2452694.995241, 2452754.751869, 2452754.770109, 2452754.788352, 2453411.807328, 2453411.890312, 2453411.929881, 2453471.802084, 2453471.826773, 2453471.856519, 2453703.076047, 2453709.013009, 2453769.975459, 2453772.826114, 2453772.866850, 2453772.905400, 2455594.843217, 2455594.850722, 2455594.855418, 2455594.896529, 2457397.794710, 2457781.769450, 2458196.660929, 2458196.664454, 2458467.802971, 2458852.057602, 2458868.973100, 2458869.010432, 2458869.012744, 2458869.942621, 2458870.076240, 2458870.080114, 2458870.098133, 2458870.979538, 2458871.021493, 2458871.024328, 2458879.048854, 2458879.089643, 2458894.862579, 2458898.837451, 2458900.876699, 2458901.823882, 2458901.834439, 2458901.861825, 2458901.873478, 2458901.896753, 2458901.898848, 2458901.905932, 2458901.930012, 2458904.842324, 2459240.817732, 2460812.513562, 2460812.530951]
reproduce:
  command: null
  files: []
  repo: null
  data_inputs: "CFHT MegaCam images (CADC); DECam images (NOIRLab Astro Data Archive); HSC-SSP Wide exposures of January and February 2020 (NAOJ); Gaia DR3; MPC observations of 2007 CK66; MPC isolated tracklet file of 2026-12-23"
credit:
  observed_by: "2007 discovery images: CFHT Legacy Survey, Very Wide (P. Wiegert, MPC program 568/0J). New positions: CFHT programs 03AH55 (S. Sheppard), 03AC17 (B. Gladman), 05AL03, 05AL06 and 06AL03 (CFHT Legacy Survey, Very Wide), 05BC21 (C. Willott), 11AF06 (P.-A. Duc); DECam programs 2014B-0404, 2016B-0301, 2020A-0399, 2020B-0241, 2025A-898110; HSC-SSP Wide exposures of January and February 2020, observers per header Liang, Morokuma, Kokubo, Terai, Takagi, Uchiyama, Yamashita, Ito, Moriya, Ando, Isobe"
  measured_by: "Gioele Cerati"
  found_by: "Gioele Cerati, recovery only. The discovery belongs to the 2007 CFHT observers."
data:
  survey: "CFHT MegaCam, DECam, Subaru HSC"
  release: "Public archives: CADC, NOIRLab Astro Data Archive, NAOJ"
  usage_rules: "Public archival data. Based in part on observations obtained with MegaPrime/MegaCam at the Canada-France-Hawaii Telescope, with DECam at CTIO and with Hyper Suprime-Cam at the Subaru Telescope."
known_check:
  date: "2026-12-23"
  sources:
    - "MPC database: 4 observations of 2007 CK66, on 2007 February 14 and 15, station 568."
    - "MPC orbit files (MPCORB and distant objects) of 2026-12-23: no other designated object fits; the nearest is 1999 CG154, 0.58 degrees away on its own date."
    - "MPC isolated tracklet file of 2026-12-23: two unidentified tracklets lie on this orbit, H210063 (Subaru, 2020-01-21, 4 positions) and MA44 (Kitt Peak 695, 2004-02-22, 2 positions)."
    - "Skydex: no entry for 2007 CK66."
  result: "Known object, listed by the MPC with observations from 2007 only."
reported_to: "IAU Minor Planet Center, 2026-12-23, submission 2026-12-23T22:56:17.920_0000CRjc (51 positions, the two already in H210063 left out); no decision yet."
---

## Plain-language summary
2007 CK66 is an icy body far beyond Neptune. It was reported from two nights in February 2007 and never again, because a single day of data says very little about where such a slow object is going. It is in public images taken with telescopes in Hawaii and Chile for other purposes, the first of them four years before its discovery. With these the orbit is now well known: one turn around the Sun takes 498 years, the time in which Neptune completes three.

## Introduction
The Minor Planet Center lists four positions of 2007 CK66, all from CFHT images of 2007 February 14 and 15. I came across the object from the other side. A search for slow movers in Subaru catalogues of early 2020 gave a track that I could follow to other years, and its orbit led back to the 2007 positions.

## Methods
The orbit from the Subaru and DECam catalogues gave the places where the object should be in older and newer images. I measured it again on the images themselves, one exposure at a time, tying each one to Gaia DR3 stars on the same detector. A position is kept only if the object is seen in that exposure alone with a signal-to-noise ratio of at least 4. The Subaru positions come from my own reduction of the exposures; for 17 of the 24 I repeated the measurement on the image and the two agree within 0.04 arcsec.

Three positions of 2003 April 27, blended with a star, and one of 2023 April 17, beside a bright star, are left out. One DECam position that I had from a catalogue turned out to be false on the image and is out as well. Three more CFHT images are not used: 2005 February 15 (g, S/N 12), where the source coincides with a fixed object; one of 2011 February 2 (r, S/N 11), with only nine Gaia stars to tie it; and 2014 February 1 (z), where nothing is seen.

The orbit is fitted with Find_Orb (JPL DE440) to my 53 positions only. The 2007 positions are kept aside as a test. To check the resonance I integrated the best orbit and 100 others allowed by the errors for 10 million years with the giant planets.

## Results
| season | telescope | nights | positions | S/N |
|---|---|---|---|---|
| 2003 | CFHT, r | 2 | 4 | 7 to 9 |
| 2005 | CFHT, g and i | 2 | 6 | 7 to 10 |
| 2005–2006 | CFHT, r and z | 4 | 6 | 5 to 14 |
| 2011 | CFHT, r | 1 | 4 | 9 to 14 |
| 2016 to 2018 | DECam, g, r and i | 3 | 4 | 7 to 11 |
| 2019 (15 December 2018) | DECam, g | 1 | 1 | 5.5 |
| 2020 | Subaru, g, r, i, z and y | 9 | 24 | 9 to 74 |
| 2020 | DECam, i | 1 | 1 | 12 |
| 2021 | DECam, i | 1 | 1 | 10 |
| 2025 | DECam, r | 1 | 2 | 7 |

All 53 positions fit one orbit with an rms of 0.07 arcsec. Its barycentric elements are a = 62.894 ± 0.002 au, e = 0.44634 ± 0.00002, i = 2.0949 degrees, q = 34.822 au and Q = 90.97 au.

**Test on 2007.** The orbit gives the place of the object on the discovery images to 0.02 arcsec. I measured those four images on Gaia stars, and the mean of the four is 0.05 arcsec from the prediction (one of them is 0.15 arcsec off). The published positions are 0.6 arcsec away; they were reduced with the USNO-B1.0 catalogue, and the shift is the same in all four images.

**Test on other people's data.** Two unidentified tracklets in the MPC file belong to 2007 CK66. The Kitt Peak one of 2004 falls 0.2 and 0.5 arcsec from the orbit, in a year for which I had no data. The Subaru one of 2020 January 21 was reported before this work. Two of its four positions come from the same exposures I used, and all four are within 0.34 arcsec of the orbit fitted without that night. Since I have other Subaru nights just before and after, it checks the season and is not independent evidence like the 2004 one.

**Resonance.** All 101 orbits stay in the 3:1 resonance with Neptune for the whole integration. The resonant angle swings by about 164 degrees on either side of 180 in the typical orbit and by 169 in the best one, so the swing is very wide, and the perihelion never comes below 34.7 au.

The object is now 35.0 au from the Sun, just past perihelion, at about V 23.5. It should reach V 23.3 at opposition in March 2027. Its absolute magnitude is about 7.9.

## Discussion
The weakest point is the recent part of the arc. The positions of 2016 to 2025 alone miss the 2007 place by 1.2 arcsec, about three times the expected error, while the whole arc fits it to 0.05 arcsec. The position of 2016 January 10 lies 0.2 arcsec from the orbit, probably because of a faint neighbour, and I kept it.

Colours come from different cameras and years, so the absolute magnitude is uncertain by about 0.1.

The positions were sent to the Minor Planet Center on 2026 December 23, and there is no decision yet. The search, the measurements and the checks were run with AI agents (Claude and Gemini) under my direction. The agreement between two AI systems is not an independent confirmation; the 2004 Kitt Peak tracklet and the 2007 images are.

## Corrections
- 2026-12-24: the night of 2018 December 15 now has its own row in the table (it belongs to the 2019 season); three CFHT images left out of the fit are listed; the miss of the 2016 to 2025 orbit is 1.2 arcsec, not 1.1; the wording on the 2020 tracklet and on the resonance is more precise. Positions and orbit are unchanged.
