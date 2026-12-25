---
id: 2014-jr80-mutual-orbit
name: "2014 JR80: two icy worlds that circle each other every 103 days"
short_description: "Two icy worlds beyond Neptune that circle each other every 103 days"
claim: "The two components of the trans-Neptunian binary (556068) 2014 JR80, discovered by Proudfoot et al. (CBET 5739), orbit each other in 103.02 ± 0.02 days with a semi-major axis of 23,140 ± 120 km and an eccentricity of 0.293 ± 0.009, which gives a system mass of (9.25 ± 0.15) × 10^19 kg."
claim_type: mutual orbit
kind: trans-neptunian-object
uat:
  - Trans-Neptunian objects
  - Plutinos
moving: true
discoverer: "Gioele Cerati (@gioelecerati)"
discovered_date: "2026-12-24"
viewer: figure
identifiers:
  - "(556068) 2014 JR80"
images:
  fov_arcsec: 5
  scale_label: "5″ fields, north up, east left. Sums of 5 and 4 exposures of 205 s."
  figure: findings/assets/2014-jr80-mutual-orbit/orbit.webp
  figure_caption: "Position of the second body relative to the first (black dot). The blue curve is the orbit from the 2020 and 2021 CFHT nights only; the DECam and Hubble points were not used for it. In June and July 2021 I cannot tell which body is the brighter one, and the points are drawn on the side of the orbit."
  cutouts:
    - src: findings/assets/2014-jr80-mutual-orbit/cfht_2020-06-27.webp
      label: "CFHT MegaCam gri · 2020-06-27 · 0.99″ apart"
      crosshair: [0.5, 0.5]
    - src: findings/assets/2014-jr80-mutual-orbit/cfht_2020-07-22.webp
      label: "CFHT MegaCam gri · 2020-07-22 · 0.59″ apart"
      crosshair: [0.5, 0.5]
summary_rows:
  - label: period
    value: "103.02 ± 0.02 days"
    dim: "11 nights, 2020 to 2026"
  - label: mutual orbit
    value: "a 23,140 ± 120 km, e 0.293 ± 0.009"
    dim: "from 16,350 to 29,900 km apart"
  - label: system mass
    value: "(9.25 ± 0.15) × 10¹⁹ kg"
    dim: "no density: the size has not been measured"
  - label: test
    value: "2023 and 2026 predicted from 2020 and 2021"
    dim: "DECam within 0.8 sigma, Hubble within 0.03″"
  - label: discovery of the companion
    value: "Proudfoot et al., CBET 5739"
    dim: "Hubble, 2026 June 13"
credit:
  observed_by: "CFHT MegaCam: programmes 20AC33, 21AC36 and 21AD87 (E. Ashton) and 20AF20 (J.-M. Petit). DECam: programme 2014B-0404 (D. Schlegel). Hubble position: B. Proudfoot, W. Grundy, D. Ragozzine, B. Holler, F. L. Rommel, E. Fernández-Valenzuela and J. M. Gómez-Limón, CBET 5739"
  measured_by: "Gioele Cerati (CFHT and DECam)"
  found_by: "The companion was discovered by Proudfoot et al., who also saw the pair in CFHT and Blanco archive images. K Ly and Sam Deen pointed me to the object and had resolved the pair in archive images. Mine is only the orbit."
data:
  survey: "CFHT MegaCam, DECam"
  release: "Public archives: CADC, NOIRLab Astro Data Archive"
  usage_rules: "Public archival data. Based in part on observations obtained with MegaPrime/MegaCam at the Canada-France-Hawaii Telescope and on observations with DECam at CTIO."
known_check:
  date: "2026-12-24"
  sources:
    - "CBET 5739 (2026 September 14): discovery of the companion, one Hubble position, no orbit."
    - "Johnston's archive (page of 2026 September 18): binary listed, no measured mutual orbit."
    - "arXiv, EPSC 2026 and DPS 2026 abstracts and Skydex: no mutual orbit found."
  result: "I found no published mutual orbit. The discovery team may have one in preparation."
reproduce:
  command: null
  files: []
  repo: null
  data_inputs: "CFHT MegaCam exposures 2497047, 2497052, 2497057, 2497061, 2497066, 2497243, 2497247, 2497252, 2497257, 2497266, 2501620 to 2501623, 2616490, 2616740, 2616992, 2617339, 2617540 and 2622039 to 2622041 (CADC); DECam exposure c4d_230519_083052 (NOIRLab Astro Data Archive); Hubble position from CBET 5739"
reported_to: null
---

## Plain-language summary
2014 JR80 is an icy body beyond Neptune that turned out to be two bodies of nearly the same brightness. The second one was discovered this year by Benjamin Proudfoot and colleagues with the Hubble Space Telescope. The pair can also be seen in older images from the ground, and from those I worked out how the two move: they go around each other every 103 days, on average 23,000 km apart. That also gives their combined mass, about one eight-hundredth of the mass of the Moon.

## Introduction
2014 JR80 is a plutino: like Pluto, it goes around the Sun twice while Neptune goes around three times. Proudfoot et al. (CBET 5739) found the companion in four Hubble exposures of 2026 June 13, 0.846 arcsec away at position angle 16 degrees and 0.13 mag fainter. They also report that archive images from CFHT and the Blanco telescope show the pair at six epochs from 2019 to 2023, without giving the positions. K Ly and Sam Deen, who had resolved it in archive images too, drew my attention to it.

A mutual orbit is the direct way to weigh bodies this far away.

## Methods
I used CFHT MegaCam images of 2020 and 2021 from programmes that follow the irregular moons of the giant planets. On each night I fitted two copies of the star profile measured on the same detector, with the separation common to all exposures of the night. The errors come from artificial pairs added to the same images, or from the scatter between exposures when that is larger.

I wrote the rules before opening the images and gave them their final form after the first nights of 2020, before measuring the others. From then on a night counted only if artificial pairs like this one were recovered there at least 90 % of the time, and if no star lay under the object. I kept nine nights. I left out 2020 July 23 (a bleeding column next to the object), 2021 June 6 (a star under it) and 2022 May 26 (images not sharp enough).

For the orbit I tried periods from 5 days to 10 years and included the changing direction from which we see the pair.

## Results
| night (UT) | telescope | separation | position angle |
|---|---|---|---|
| 2020-06-27 | CFHT | 0.992 ± 0.003″ | 353.9 ± 0.2° |
| 2020-06-28 | CFHT | 0.983 ± 0.003″ | 355.0 ± 0.3° |
| 2020-07-22 | CFHT | 0.587 ± 0.006″ | 40.5 ± 0.8° |
| 2021-06-08 | CFHT | 0.492 ± 0.019″ | 99.7 ± 3.0° |
| 2021-06-09 | CFHT | 0.514 ± 0.021″ | 102.3 ± 3.5° |
| 2021-06-11 | CFHT | 0.481 ± 0.030″ | 114.7 ± 4.7° |
| 2021-06-13 | CFHT | 0.530 ± 0.009″ | 121.4 ± 1.6° |
| 2021-06-14 | CFHT | 0.534 ± 0.019″ | 125.8 ± 2.9° |
| 2021-07-08 | CFHT | 0.367 ± 0.013″ | 250.8 ± 4.0° |
| 2023-05-19 | DECam | 0.651 ± 0.032″ | 43.3 ± 4.3° |
| 2026-06-13 | Hubble (CBET 5739) | 0.846″ | 16° |

The angle goes from the brighter to the fainter body, north through east. In June and July 2021 and in the DECam image the difference in brightness is too small to tell the two bodies apart, so those angles could be off by 180 degrees; I give the ones that match the orbit. With every angle left free by 180 degrees the period does not change. The circular gives no error for the Hubble position, and I assumed 0.01 arcsec and 1 degree.

**Orbit.** All eleven nights fit one orbit, chi-square 10.2 for 15 degrees of freedom: period 103.02 ± 0.02 days, a = 23,140 ± 120 km, e = 0.293 ± 0.009. The orbit pole points to an inclination of 91.5 ± 0.8 degrees and a node of 264.1 ± 0.7 degrees with respect to the Earth's equator (J2000). The mass of the system is (9.25 ± 0.15) × 10¹⁹ kg.

**Test.** The CFHT nights alone give 103.0 ± 0.1 days, or, with a weight of 0.3 %, 152 days. The two periods predict different places for the other two dates, and I fixed the prediction for the DECam image before measuring it. The Hubble position I had already read, but I did not use it for this fit.

| date | measured | predicted, 103 days | predicted, 152 days |
|---|---|---|---|
| 2023-05-19, DECam | 0.651″ at 43° | 0.606″ at 47° | 1.145″ at 340° |
| 2026-06-13, Hubble | 0.846″ at 16° | 0.836″ at 18° | 0.465″ at 109° |

**Weak points.** On 2021 July 8 I could not check that the sky under the object is empty. Without that night the period is the same, and the next best one (94 days) has a chi-square of 48.7 against 10.2. The DECam check is a single exposure: on the other long exposures I tried, the object fell off the detectors or the image was not sharp enough.

## Discussion
I give no density, because nobody has measured the size of the two bodies. With this mass it would be about 0.8 g/cm³ if they reflect 4 % of the light, and about 4 g/cm³ if they reflect 12 %. A stellar occultation or a thermal measurement would settle it.

The pair is easiest to separate when it is widest. The orbit gives these separations for 2027, at 0h UT:

| 2027 | separation | position angle |
|---|---|---|
| April 3 | 0.97″ | 350° |
| June 12 | 0.46″ | 260° |
| July 12 | 1.01″ | 346° |
| August 1 | 0.84″ | 19° |
| August 21 | 0.58″ | 86° |
| September 20 | 0.42″ | 237° |
| October 20 | 0.98″ | 341° |

The orbit is a plain ellipse. I have not looked for the small deviations that would come from the shape of the bodies or from a third one.

The search, the measurements and the checks were run with AI agents (Claude and Gemini) under my direction.
