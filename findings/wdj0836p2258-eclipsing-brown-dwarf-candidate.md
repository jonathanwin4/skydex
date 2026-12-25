---
id: wdj0836p2258-eclipsing-brown-dwarf-candidate
name: "WDJ083605.04+225818.10 (Gaia DR3 666075283592407040): white dwarf eclipsed by a brown dwarf candidate"
short_description: "ZTF and ATLAS independently detected a dark body eclipsing a white dwarf every 67 min; Keck data suggest a brown dwarf."
claim: "ZTF finds that a dark companion hides about a third of the white dwarf WDJ083605.04+225818.10 (G = 19.29) for 1.4 minutes every 66.6444 minutes, and ATLAS independently shows these eclipses at the period and phase ZTF predicts: over 65 exposures in eclipse the mean loss is 31 ± 3%, against at most 13 ± 5% at 32 other phases. Public Keck spectra show the white dwarf moving in step with these eclipses by about 45 km/s, uncertain by about 4 (statistical) and 5 (systematic), which gives the companion about 0.05 solar masses (95%: 0.032 to 0.071) and makes it a brown dwarf candidate: the velocities alone leave 1 to 2% for a star at the hydrogen limit (0.072 solar masses or more), and the missing red and infrared light excludes types M7 to L3."
claim_type: candidate detection
status: candidate
kind: brown-dwarf-candidate
uat:
  - White dwarf stars
  - Eclipsing binary stars
  - Brown dwarfs
  - Compact binary stars
moving: false
discoverer: "Josh Ludan (@JMRLudan), with AI agents (Claude)"
discovered_date: "2026-12-22"
viewer: data-plot
images:
  cutout: null
  fov_arcsec: 36
  survey: auto
coords:
  ra_deg: 129.020956
  dec_deg: 22.971542
  epoch_mjd: null
identifiers:
  - "Gaia DR3 666075283592407040"
  - "Gaia DR4 666075283592407040"
  - "Gaia DR2 666075279294825856"
  - "WDJ083605.04+225818.10"
  - "ZTF18aaffgry"
  - "EPIC 212147141"
  - "DESI 39628328415533256"
summary_rows:
  - label: Period
    value: "66.6444 minutes"
    dim: "From ZTF alone. Mid-eclipse BJD_TDB 2459229.38733, ± 0.1 min"
  - label: Instruments
    value: "ZTF and ATLAS"
    dim: "ZTF found the eclipses; ATLAS shows them at the predicted times. One Gaia DR4 transit in eclipse fits"
  - label: ATLAS in eclipse
    value: "mean loss 31 ± 3%"
    dim: "Over 65 exposures; single ones are too noisy. At 32 other phases at most 13 ± 5%"
  - label: Motion of the white dwarf
    value: "about 45 km/s"
    dim: "Uncertain by about 4 (statistical) and 5 (systematic). 22 pairs of public Keck spectra of one night, programme C274, reduced twice"
  - label: Companion
    value: "about 0.05 solar masses, candidate brown dwarf"
    dim: "95% range 0.032 to 0.071, about 50 Jupiter masses. No light of it detected; types M7 to L3 excluded at 3.3 sigma or more"
  - label: White dwarf
    value: "10,860 or 10,980 K, 0.39 or 0.51 solar masses"
    dim: "arXiv 2606.25377 and 2609.04314, from the DESI DR1 spectrum (types DA and DAZ). Our fit to the Keck spectra: 10,610 K, 0.52 ± 0.04"
viewer_data:
  plot:
    mode: phase
    x_label: "Minutes from the mid-eclipse ZTF predicts"
    y_label: "Light (1 = normal)"
    series:
      - label: "ATLAS, averages over 0.4 minutes"
        points: [[-3.05, 1.065, 0.125], [-2.54, 0.988, 0.073], [-0.88, 0.691, 0.113], [-0.58, 0.621, 0.075], [-0.17, 0.672, 0.046], [0.19, 0.667, 0.057], [0.57, 0.806, 0.07], [0.96, 0.752, 0.175], [2.08, 1.01, 0.102], [2.64, 1.031, 0.054], [3.02, 1.0, 0.089]]
      - label: "ZTF g"
        points: [[-2.88, 0.982, 0.072], [-2.88, 1.18, 0.076], [-2.59, 1.019, 0.075], [-2.42, 1.0, 0.074], [-2.11, 0.991, 0.073], [-1.85, 0.982, 0.072], [-1.84, 1.086, 0.07], [-1.76, 0.964, 0.062], [-1.74, 0.964, 0.071], [-1.34, 0.938, 0.069], [-1.27, 0.991, 0.073], [-1.12, 1.019, 0.075], [-1.08, 0.839, 0.062], [-0.96, 0.879, 0.073], [-0.95, 0.964, 0.062], [-0.74, 0.766, 0.063], [-0.29, 0.78, 0.065], [-0.1, 0.745, 0.062], [0.08, 0.661, 0.061], [0.29, 0.643, 0.059], [0.29, 0.649, 0.06], [0.58, 0.879, 0.073], [0.79, 0.904, 0.067], [0.81, 0.863, 0.072], [0.87, 0.946, 0.07], [0.91, 0.938, 0.069], [0.95, 0.929, 0.068], [1.3, 1.067, 0.079], [1.6, 1.086, 0.07], [2.21, 1.009, 0.074], [2.62, 0.964, 0.071], [2.77, 1.019, 0.075], [2.78, 0.991, 0.073]]
      - label: "ZTF r"
        points: [[-2.84, 0.938, 0.06], [-2.72, 1.0, 0.064], [-2.71, 1.047, 0.087], [-2.71, 1.067, 0.088], [-2.6, 1.0, 0.092], [-2.56, 1.107, 0.061], [-2.48, 1.038, 0.086], [-2.37, 0.863, 0.087], [-2.35, 0.964, 0.089], [-2.32, 1.038, 0.086], [-2.3, 0.912, 0.084], [-2.18, 0.946, 0.061], [-2.17, 0.817, 0.053], [-2.03, 1.086, 0.09], [-1.94, 0.929, 0.086], [-1.89, 0.929, 0.06], [-1.7, 0.871, 0.088], [-1.56, 0.92, 0.085], [-1.35, 1.086, 0.09], [-1.32, 0.955, 0.088], [-1.29, 0.912, 0.084], [-1.29, 0.982, 0.063], [-1.24, 0.955, 0.088], [-1.01, 0.912, 0.084], [-0.8, 0.855, 0.087], [-0.78, 0.705, 0.078], [-0.77, 0.832, 0.084], [-0.7, 1.0, 0.092], [-0.58, 0.809, 0.052], [-0.57, 1.0, 0.092], [-0.45, 0.839, 0.085], [-0.35, 0.724, 0.08], [-0.28, 0.673, 0.081], [-0.05, 0.631, 0.076], [0.15, 0.673, 0.081], [0.24, 0.824, 0.053], [0.27, 0.649, 0.078], [0.29, 0.619, 0.08], [0.32, 0.679, 0.081], [0.37, 0.731, 0.081], [0.42, 0.731, 0.081], [0.44, 0.752, 0.055], [0.7, 1.148, 0.063], [0.73, 0.904, 0.083], [0.86, 0.871, 0.088], [0.9, 0.973, 0.09], [0.94, 0.871, 0.08], [1.05, 0.92, 0.085], [1.29, 0.991, 0.091], [1.41, 0.92, 0.085], [1.51, 1.076, 0.089], [1.73, 1.009, 0.093], [1.76, 1.019, 0.084], [2.19, 0.92, 0.059], [2.26, 1.148, 0.095], [2.39, 0.964, 0.089], [2.45, 0.955, 0.088], [2.58, 1.18, 0.098], [2.67, 1.159, 0.096], [2.85, 1.009, 0.093], [3.0, 1.067, 0.088]]
      - label: "ZTF i"
        points: [[-2.32, 0.955, 0.106], [0.27, 0.991, 0.11], [1.48, 1.0, 0.111]]
      - label: "ZTF images, measured by us"
        points: [[-3.14, 0.744, 0.228], [-1.01, 0.765, 0.126], [-0.96, 0.894, 0.035], [-0.74, 0.802, 0.051], [-0.7, 0.952, 0.134], [-0.58, 0.745, 0.058], [-0.57, 0.935, 0.161], [-0.46, 0.751, 0.084], [-0.41, 0.779, 0.295], [-0.35, 0.598, 0.054], [-0.35, 0.706, 0.066], [-0.28, 0.617, 0.036], [-0.28, 0.728, 0.058], [-0.21, 0.681, 0.096], [-0.19, 0.886, 0.112], [-0.07, 0.604, 0.061], [-0.05, 0.588, 0.102], [0.04, 0.499, 0.13], [0.07, 0.644, 0.054], [0.14, 0.638, 0.049], [0.26, 1.038, 0.118], [0.27, 0.587, 0.041], [0.28, 0.653, 0.041], [0.29, 0.605, 0.038], [0.29, 0.664, 0.064], [0.31, 0.683, 0.043], [0.37, 0.697, 0.045], [0.39, 0.698, 0.094], [0.42, 0.855, 0.121], [0.58, 0.879, 0.031], [0.76, 0.884, 0.04], [0.82, 0.595, 0.215]]
      - label: "Gaia DR4 transits"
        points: [[-3.11, 0.95, 0.024], [-2.81, 0.999, 0.009], [0.36, 0.717, 0.018], [1.24, 0.953, 0.034], [1.99, 0.952, 0.018], [2.2, 1.011, 0.01]]
reproduce:
  command: "python3 findings/code/wdj0836p2258-eclipsing-brown-dwarf-candidate/verify.py"
  files:
    - path: findings/code/wdj0836p2258-eclipsing-brown-dwarf-candidate/verify.py
      label: "Recounts the numbers quoted here from the files below"
    - path: findings/code/wdj0836p2258-eclipsing-brown-dwarf-candidate/numbers.csv
      label: "The quoted numbers and what each one is"
    - path: findings/code/wdj0836p2258-eclipsing-brown-dwarf-candidate/star.csv
      label: "Position, period, mid-eclipse time, eclipse width, Gaia DR4 parallax"
    - path: findings/code/wdj0836p2258-eclipsing-brown-dwarf-candidate/atlas_points.csv
      label: "Our measurements of the star on public ATLAS images"
    - path: findings/code/wdj0836p2258-eclipsing-brown-dwarf-candidate/atlas_comparison_points.csv
      label: "Three nearby stars on the same ATLAS images"
    - path: findings/code/wdj0836p2258-eclipsing-brown-dwarf-candidate/atlas_false_alarm_test.csv
      label: "The ATLAS test on 1,000 ordinary white dwarfs"
    - path: findings/code/wdj0836p2258-eclipsing-brown-dwarf-candidate/ztf_points.csv
      label: "ZTF detections and usable non-detections"
    - path: findings/code/wdj0836p2258-eclipsing-brown-dwarf-candidate/ztf_image_points.csv
      label: "Our photometry on ZTF images, in eclipse and at the control time"
    - path: findings/code/wdj0836p2258-eclipsing-brown-dwarf-candidate/ztf_alerts.csv
      label: "Every ZTF alert, with its time and place"
    - path: findings/code/wdj0836p2258-eclipsing-brown-dwarf-candidate/gaia_transits.csv
      label: "Gaia DR4 epoch photometry, G band"
    - path: findings/code/wdj0836p2258-eclipsing-brown-dwarf-candidate/ptf_images.csv
      label: "The star on PTF images, in and out of predicted eclipses"
    - path: findings/code/wdj0836p2258-eclipsing-brown-dwarf-candidate/ptf_ordinary_stars.csv
      label: "Ordinary stars on the same PTF images"
    - path: findings/code/wdj0836p2258-eclipsing-brown-dwarf-candidate/companion_light.csv
      label: "The star in y, J, H, K and at 3.4 microns, against a lone white dwarf"
    - path: findings/code/wdj0836p2258-eclipsing-brown-dwarf-candidate/companion_types.csv
      label: "Brightness of field dwarfs of types M7 to L8, and the red end of the DESI spectrum"
    - path: findings/code/wdj0836p2258-eclipsing-brown-dwarf-candidate/companion_models.py
      label: "Fits brown dwarfs, small stars and white dwarfs to the eclipse (needs numpy)"
    - path: findings/code/wdj0836p2258-eclipsing-brown-dwarf-candidate/keck_velocities.csv
      label: "Velocities of the white dwarf in 22 pairs of Keck exposures"
    - path: findings/code/wdj0836p2258-eclipsing-brown-dwarf-candidate/keck_velocities_second.csv
      label: "The same, from a second, independent reduction (blue arm)"
    - path: findings/code/wdj0836p2258-eclipsing-brown-dwarf-candidate/keck_versions.csv
      label: "The velocity amplitude measured in other ways"
    - path: findings/code/wdj0836p2258-eclipsing-brown-dwarf-candidate/desi_velocities.csv
      label: "Velocities of the two DESI exposures"
    - path: findings/code/wdj0836p2258-eclipsing-brown-dwarf-candidate/neighbours.csv
      label: "Faint sources near the star and the light each could take away"
    - path: findings/code/wdj0836p2258-eclipsing-brown-dwarf-candidate/checks.csv
      label: "Checks on this star and their results"
    - path: findings/code/wdj0836p2258-eclipsing-brown-dwarf-candidate/searches.json
      label: "Log of the catalogue and literature searches"
  data_inputs: "ZTF public data release 23 light curves and exposure tables; ZTF public alerts through ALeRCE; public ZTF and PTF images, and public ATLAS images from the NASA Planetary Data System Small Bodies Node, measured by us; Gaia DR4 epoch photometry; public Keck LRIS spectra of 2023-01-15 UTC from the Keck Observatory Archive (programme C274, PI Vanderbosch), reduced by us; DESI DR1 spectra; UKIRT Hemisphere Survey images; Legacy Surveys DR10 and Pan-STARRS catalogues; field dwarfs from VizieR J/ApJS/234/1"
credit:
  observed_by: "ZTF; ATLAS; Gaia; Keck I with LRIS (programme C274, PI Vanderbosch, observers Vanderbosch and Rodriguez); DESI; UKIRT Hemisphere Survey; PTF"
  measured_by: "ZTF pipeline (ZTF light curves); Gaia pipeline (Gaia photometry); Josh Ludan with AI agents (photometry on ATLAS, ZTF, PTF and UKIRT images, velocities from Keck and DESI spectra)"
  found_by: "Josh Ludan, with AI agents (Claude)"
data:
  survey: "ZTF; ATLAS; Gaia; Keck LRIS (programme C274, PI Vanderbosch); DESI; UKIRT Hemisphere Survey; PTF"
  release: "ZTF DR23 and public ZTF images; ATLAS public image archive; Gaia DR4; Keck Observatory Archive (public frames); DESI DR1; UHS DR3; PTF images from IRSA"
  usage_rules: "Public data. This research has made use of the Keck Observatory Archive (KOA), which is operated by the W. M. Keck Observatory and the NASA Exoplanet Science Institute (NExScI), under contract with the National Aeronautics and Space Administration. The Keck spectra were obtained by programme C274, PI Vanderbosch."
known_check:
  date: "2026-12-22"
  sources: ["Skydex", "VSX", "VizieR", "SIMBAD by name", "NASA ADS", "Gaia DR4", "DESI DR1 white dwarf catalogue", "ZTF eclipsing white dwarf list (Zenodo 15007293, web version)", "ZTF Source Classification Project (Zenodo 20057104)", "Keck Observatory Archive", "ESO, Gemini, MAST, ING and Las Cumbres archives", "SDSS DR20", "Zenodo", "Figshare", "arXiv", "ALeRCE", "ANTARES"]
  result: "2026-12-22. We found no publication that reports eclipses, a period or a companion of this star. Another team has observed it: the Keck Observatory Archive holds 22 consecutive LRIS spectra of 2023-01-15 (11:01 to 13:04 UT, 1.8 of our orbits) under the name ZTFJ0836+2258, from programme C274 on transiting planetary debris around white dwarfs. We have not found them published; the velocities here are our own measurement on these public spectra. The star itself is known: a DA white dwarf in arXiv 2606.25377, a DAZ in the DESI DR1 white dwarf catalogue (arXiv 2609.04314), a candidate in J/MNRAS/508/3877, and a variable white dwarf without a period in Gaia DR4. No list we could read gives this period. The ZTF Source Classification Project (Zenodo 20057104) has the star with three automatic periods, 0.738, 0.737 and 2.142 hours in g, r and i, none of them ours (1.111 hours) or a simple multiple; in i one of its two classifiers calls it eclipsing (0.78, the other 0.05). Asked: VSX (live index), 61 VizieR catalogues of variable stars, white dwarfs and binaries, the public list of 1,349 eclipsing white dwarfs from ZTF that goes with Zenodo 15007293 (version of 2026-04-02), ADS full text (which leaves out most tables), the text of 342 papers and of several theses, Zenodo, Figshare, ALeRCE, ANTARES, Gaia DR4's tables of eclipsing binaries and compact companions, SDSS DR20, and the archives of Keck, ESO, Gemini, MAST, La Palma (ING) and Las Cumbres. On Skydex (main and open submissions at 21:49 EST) no entry holds it by id, name or position. Not reached: the position search of SIMBAD (offline; its copy by name says white dwarf candidate), NED, the files of Zenodo 15007293 (restricted), the ZTF Variability Archive (arXiv 2611.16166), which needs a login and may list an automatic period, the tables of four papers, and observatory archives without an open search, such as Palomar and GTC. Full log: findings/code/wdj0836p2258-eclipsing-brown-dwarf-candidate/searches.json."
reported_to: "not yet"
---

## Plain-language summary

Every 67 minutes something small and dark slides partly in front of a white dwarf, hiding a third of its light. The white dwarf's motion gives this object about the mass of a brown dwarf.

## Introduction

Its DESI DR1 spectrum makes this star a white dwarf of 10,860 K and 0.39 solar masses (arXiv 2606.25377) or 10,980 K and 0.51 (arXiv 2609.04314). Neither paper mentions a companion. On 15 January 2023 another team took 22 consecutive Keck spectra of it (ZTFJ0836+2258) for its own programme, C274. We found no publication of them; they are public in the Keck Observatory Archive, and we thank the team.

## Methods

We searched public ZTF light curves of white dwarf candidates for short repeating dips; period, mid-eclipse and width come from ZTF alone (March 2018 to October 2024). We then measured the star on 882 public ATLAS images (January 2016 to November 2026): all usable ones in the core of predicted eclipses, others chosen by time.

ATLAS confirms this star only by a rule for search windows up to 3 minutes: all eclipses combined must reach 4.0 times the noise; they reach 7.9. None of 248 ordinary white dwarfs with such windows was confirmed: below 1.2% false detections per star (95%).

From the Keck spectra (LRIS, 1.8 orbits) we measured velocities of the hydrogen lines in two independent reductions and fitted an orbit at the ZTF period and phase.

## Results

**ATLAS shows the eclipses** when ZTF predicts them; it did not find the period itself. Over 65 exposures in eclipse, on 63 nights, the star loses 31 ± 3% of its light. Only the average shows it: 19 of the 65 fall below half light, against 8% outside. At 32 other orbital phases (none near quarter or half orbits) the mean loss is at most 13 ± 5%.

Three nearby stars, measured on 19, 19 and 17 of those 19 exposures, show no dip.

**Keck shows the white dwarf moving** in step with the eclipses, by about 45 km/s, uncertain by about 4 (statistical) and 5 (systematic). The two reductions agree (46 and 43 km/s); sharing the same light, they confirm the method, not the star twice.

| Quantity | Value |
|---|---|
| Period | 66.644390 ± 0.000004 min |
| Mid-eclipse (BJD_TDB) | 2459229.38733, ± 0.1 min (± 0.05 from the light curve alone, but with our ZTF images it comes 0.10 min earlier) |
| Eclipse width at half depth | 1.44 min (95%: 1.19 to 1.75) |
| ATLAS mean loss in eclipse | 31 ± 3%; over the 61 exposures with all three comparison stars 31 ± 3% |
| ZTF light curve: at least 0.2 mag fainter or missing | 13 of 23 in eclipse, 20 of 1,062 outside |
| ZTF images, measured by us: mean light | 72 ± 3% in eclipse, 97 ± 2% at a control time |
| Gaia DR4: the one transit in eclipse | 72 ± 3% of normal light; none of the other 59 below 95% |
| Velocity amplitude of the white dwarf, Keck, two reductions | 45.8 ± 4.1 (statistical) ± 4.3 (systematic) and 42.9 ± 4.5 ± 5.3 km/s |
| Tests of the Keck orbit | 10,000 random orders of the exposures give at most 34 km/s; with free phase the orbit agrees with the eclipses to 1 ± 1 minute |
| Companion mass from each, for a white dwarf of 0.50 ± 0.06 solar masses | 0.053 (95%: 0.037 to 0.071) and 0.050 (0.032 to 0.069) solar masses |
| Light in J | 25.7 ± 3.9 microjansky; a lone white dwarf has 28.6, an M9 dwarf would add 32 |

## Discussion

**The mass points to a brown dwarf:** about 0.05 solar masses (95%: 0.032 to 0.071). The velocities alone don't exclude a star at the hydrogen limit (0.072 or more: 1 to 2%). The missing red and infrared light does the rest, excluding types M7 to L3 at 3.3 sigma or more; only an object right at the limit could be cooler. A second white dwarf would cause about 110 km/s or more, and blended lines of two stars don't explain the difference; a light helium donor, as in AM CVn stars, at most about 14.

**What speaks against it:** one night, one instrument, and Balmer lines that disagree: the short-wavelength ones give 63 ± 8 km/s, which alone would mean a star of 0.075 solar masses, the long ones 38 ± 5. We found no cause. At a normal size, about 0.09 solar radii, the companion nearly fills its Roche lobe, so this may be a resting cataclysmic variable like SDSS J1507+52 (arXiv 0708.0097), though no spectrum shows emission lines.

Two more hours of higher-resolution spectra would test this.
