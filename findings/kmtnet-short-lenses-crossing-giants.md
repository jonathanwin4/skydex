---
id: kmtnet-short-lenses-crossing-giants
name: "KMT-2025-BLG-3184 (MOA-2025-BLG-352)"
batch_count: 5
short_description: "Five small dark lenses, some maybe planet-mass, that crossed the faces of giant stars"
claim: "Five candidate low-mass lenses toward the Galactic bulge, found by fitting 1,129 KMTNet microlensing events (2016 to 2025) that were short or had giant source stars. In each the light curve shows the finite size of the giant, which gives angular Einstein radii of 33 to 68 microarcseconds. The three smallest (about 34 microarcseconds, crossing times 1.4 to 1.6 days) would be about 1 to 10 Jupiter masses, depending on the unknown lens distance. No published finite-source analysis of any of the five was found. A host star far from the lens is not ruled out."
claim_type: "candidates: new measurements of catalogued events"
kind: finite-source-microlensing-candidates
uat:
  - "Gravitational microlensing"
  - "Free floating planets"
  - "Galactic bulge"
moving: false
discoverer: "Derek Gathright (@derek), with Claude (Anthropic)"
discovered_date: "2026-12-24"
viewer: data-plot
images:
  cutout: "findings/assets/kmtnet-short-lenses-crossing-giants/cutout.webp"
  cutout_label: "VISTA VVV J band (N up, E left)"
  fov_arcsec: 30
  survey: auto
  blink_surveys: ["dss2"]
  scale_label: null
  figure: null
  figure_caption: null
coords:
  ra_deg: 268.296113
  dec_deg: -31.805675
  epoch_mjd: null
identifiers:
  - "Gaia DR4 4043633132843435904"
  - "KMT-2025-BLG-3184"
  - "MOA-2025-BLG-352"
  - "KMT-2021-BLG-2019"
  - "Gaia DR4 4060960061718319104"
  - "KMT-2025-BLG-1134"
  - "Gaia DR4 4057456708423474048"
  - "KMT-2022-BLG-2009"
  - "Gaia DR4 4056114097357130752"
  - "OGLE-2022-BLG-0152"
  - "MOA-2022-BLG-468"
  - "KMT-2025-BLG-1322"
  - "Gaia DR4 4056307100470109312"
  - "OGLE-2025-BLG-0932"
summary_rows:
  - label: events fitted
    value: "1,129"
    dim: "of 1,320 selected; 191 had no light curve file or no usable fit"
  - label: lead event
    value: "1.62 +/- 0.03 days"
    dim: "Einstein crossing time, peak 1 October 2025"
  - label: star-size curve vs point-star curve
    value: "delta chi2 953"
    dim: "at most 3 in 16 made-up point-star events"
  - label: lens size, lead event
    value: "35 +/- 6 microarcsec"
    dim: "published range with few lenses: 9 to 26"
  - label: possible lens mass, lead event
    value: "about 1 to 10 Jupiters"
    dim: "lens at 4 kpc, or inside the bulge"
  - label: published lenses measured again
    value: "4 of 4 agree"
    dim: "within 1.1 sigma; their stars also helped set the star-size scale"
  - label: not settled
    value: "alone or not"
    dim: "small host stars ruled out within 3 to 10 au, not farther out"
viewer_data:
  plot:
    mode: timeseries
    x_label: "Days from peak"
    y_label: "Brightness (1 = normal)"
    invert_y: false
    series:
      - label: "KMTNet I, Australia (72-minute means)"
        color: "#0072B2"
        style: points
        points: [[-7.975, 1.008], [-7.922, 0.992], [-7.027, 1.018], [-6.983, 1.02], [-6.918, 1.001], [-6.055, 1.04], [-6.026, 1.021], [-5.972, 1.029], [-5.93, 1.022], [-5.052, 1.014], [-5.024, 1.027], [-4.974, 1.018], [-4.926, 1.019], [-4.033, 1.027], [-3.974, 1.034], [-3.926, 1.035], [-3.053, 1.079], [-3.021, 1.082], [-2.978, 1.086], [-2.931, 1.082], [-1.053, 1.836], [-1.023, 1.867], [-0.986, 1.937], [-0.05, 3.852], [-0.027, 3.84], [0.049, 3.826], [0.062, 3.886], [0.975, 1.929], [1.064, 1.805], [1.976, 1.224], [2.022, 1.209], [2.06, 1.214], [2.975, 1.097], [3.017, 1.093], [3.055, 1.068], [3.948, 1.044], [3.985, 1.03], [4.023, 1.031], [4.058, 1.033], [5.005, 0.999]]
      - label: "KMTNet I, Chile (72-minute means)"
        color: "#009E73"
        style: points
        points: [[-7.402, 1.008], [-7.371, 1.034], [-7.325, 1.019], [-7.294, 1.021], [-6.425, 1.016], [-6.382, 1.014], [-6.313, 1.015], [-6.295, 1.023], [-5.424, 1.02], [-5.396, 1.01], [-4.401, 1.029], [-4.337, 1.018], [-3.409, 1.091], [-3.365, 1.085], [-3.318, 1.063], [-2.415, 1.158], [-2.37, 1.159], [-2.321, 1.145], [-1.424, 1.469], [-1.375, 1.496], [-1.343, 1.518], [-0.432, 3.465], [-0.368, 3.637], [-0.332, 3.663], [0.569, 3.211], [0.64, 2.998], [0.653, 2.897], [1.568, 1.385], [1.639, 1.349], [1.67, 1.345], [2.579, 1.114], [2.621, 1.11], [2.659, 1.107], [3.588, 1.038], [3.633, 1.048], [3.664, 1.043], [4.59, 1.015], [4.633, 1.013], [5.573, 1.011], [5.637, 1.015], [5.662, 1.021], [6.58, 1.025], [6.639, 1.019], [6.664, 1.016], [7.57, 1.008], [7.627, 0.998], [7.657, 1.007]]
      - label: "KMTNet I, South Africa (72-minute means)"
        color: "#D55E00"
        style: points
        points: [[-7.694, 1.012], [-6.669, 1.023], [-6.631, 1.012], [-6.58, 1.012], [-5.678, 1.011], [-5.625, 1.018], [-5.578, 1.016], [-4.667, 1.013], [-4.62, 1.006], [-2.686, 1.099], [-2.607, 1.158], [-2.589, 1.134], [-1.662, 1.317], [-1.629, 1.391], [-1.582, 1.38], [-0.68, 2.817], [-0.633, 3.022], [-0.575, 3.146], [0.323, 3.775], [1.414, 1.423], [2.341, 1.142], [2.359, 1.147], [2.42, 1.167], [3.331, 1.059], [3.372, 1.057], [3.406, 1.045], [4.327, 1.025], [4.371, 1.024], [4.411, 1.025], [5.347, 1.014], [5.375, 1.016], [5.412, 1.001], [6.337, 1.03], [6.384, 1.011], [6.408, 1.013], [7.343, 1.006], [7.379, 1.002], [7.405, 0.988]]
      - label: "Lens crossing a star with a real width"
        color: "#333333"
        style: line
        points: [[-8.0, 1.003], [-7.5, 1.004], [-7.0, 1.005], [-6.5, 1.006], [-6.0, 1.008], [-5.5, 1.011], [-5.0, 1.016], [-4.5, 1.022], [-4.0, 1.033], [-3.5, 1.05], [-3.0, 1.078], [-2.5, 1.129], [-2.0, 1.223], [-1.9, 1.251], [-1.85, 1.267], [-1.8, 1.283], [-1.75, 1.302], [-1.7, 1.321], [-1.65, 1.342], [-1.6, 1.365], [-1.55, 1.39], [-1.5, 1.417], [-1.45, 1.446], [-1.4, 1.478], [-1.35, 1.513], [-1.3, 1.552], [-1.25, 1.594], [-1.2, 1.641], [-1.15, 1.693], [-1.1, 1.751], [-1.05, 1.816], [-1.0, 1.89], [-0.95, 1.973], [-0.9, 2.07], [-0.85, 2.185], [-0.8, 2.324], [-0.75, 2.516], [-0.7, 2.762], [-0.65, 2.945], [-0.6, 3.101], [-0.55, 3.237], [-0.5, 3.357], [-0.45, 3.465], [-0.4, 3.557], [-0.35, 3.64], [-0.3, 3.707], [-0.25, 3.765], [-0.2, 3.815], [-0.15, 3.851], [-0.1, 3.876], [-0.05, 3.891], [0.0, 3.896], [0.05, 3.891], [0.1, 3.876], [0.15, 3.851], [0.2, 3.815], [0.25, 3.765], [0.3, 3.707], [0.35, 3.64], [0.4, 3.557], [0.45, 3.465], [0.5, 3.357], [0.55, 3.237], [0.6, 3.101], [0.65, 2.945], [0.7, 2.762], [0.75, 2.516], [0.8, 2.324], [0.85, 2.185], [0.9, 2.07], [0.95, 1.973], [1.0, 1.89], [1.05, 1.816], [1.1, 1.751], [1.15, 1.693], [1.2, 1.641], [1.25, 1.594], [1.3, 1.552], [1.35, 1.513], [1.4, 1.478], [1.45, 1.446], [1.5, 1.417], [1.55, 1.39], [1.6, 1.365], [1.65, 1.342], [1.7, 1.321], [1.75, 1.302], [1.8, 1.283], [1.85, 1.267], [1.9, 1.251], [2.0, 1.223], [2.5, 1.129], [3.0, 1.078], [3.5, 1.05], [4.0, 1.033], [4.5, 1.022], [5.0, 1.016], [5.5, 1.011], [6.0, 1.008], [6.5, 1.006], [7.0, 1.005], [7.5, 1.004], [8.0, 1.003]]
reproduce:
  command: "cd findings/code/kmtnet-short-lenses-crossing-giants && python3 download_kmt.py starts.csv && python3 vet.py && python3 star_sizes.py"
  files:
    - path: findings/code/kmtnet-short-lenses-crossing-giants/download_kmt.py
      label: "Downloads the KMTNet light curves"
    - path: findings/code/kmtnet-short-lenses-crossing-giants/vet.py
      label: "Fits the five events and four published ones, and runs the tests"
    - path: findings/code/kmtnet-short-lenses-crossing-giants/shortlens.py
      label: "The lens curves used by the fits"
    - path: findings/code/kmtnet-short-lenses-crossing-giants/star_sizes.py
      label: "Star sizes, lens sizes and masses"
    - path: findings/code/kmtnet-short-lenses-crossing-giants/host_search.py
      label: "Searches for a host star around the three smallest lenses"
    - path: findings/code/kmtnet-short-lenses-crossing-giants/host_noise.py
      label: "Tests whether hints of a host star are noise"
    - path: findings/code/kmtnet-short-lenses-crossing-giants/lens_masses.py
      label: "Weighs the lenses with a Milky Way model"
    - path: findings/code/kmtnet-short-lenses-crossing-giants/screen_short.py
      label: "The first pass over all the events"
    - path: findings/code/kmtnet-short-lenses-crossing-giants/starts.csv
      label: "Starting values for the fits"
    - path: findings/code/kmtnet-short-lenses-crossing-giants/five_lenses.csv
      label: "The five events with all measurements and cautions"
    - path: findings/code/kmtnet-short-lenses-crossing-giants/checked_events.csv
      label: "Every event looked at, with its outcome"
  repo: null
  data_inputs: "KMTNet event lists and pySIS light curves; VVV DR4.2 and 2MASS (VizieR); Gaia DR4"
links:
  - label: "Zenodo archive of data, code, figures and videos (DOI: 10.5281/zenodo.25594328)"
    url: "https://doi.org/10.5281/zenodo.25594328"
credit:
  observed_by: "KMTNet (KASI: CTIO, SAAO and SSO); VISTA (ESO, VVV survey); 2MASS; Gaia (ESA, DPAC)"
  measured_by: "KMTNet pySIS photometry; Derek Gathright with Claude (fits)"
  found_by: "The events were found by KMTNet, MOA and OGLE. Derek Gathright (@derek), with Claude (Anthropic), measured the lens sizes in a Star Hunter darklens hunt"
data:
  survey: "KMTNet, VVV, 2MASS, Gaia"
  release: "KMTNet event pages as of 24 December 2026, events of 2016 to 2025 only; Gaia DR4"
  usage_rules: "KMTNet events are public from 1 July of the year after discovery; 2026 events are left out. This research has made use of publicly available data (https://kmtnet.kasi.re.kr/ulens/) from the KMTNet system operated by the Korea Astronomy and Space Science Institute (KASI) at three host sites of CTIO in Chile, SAAO in South Africa, and SSO in Australia. Data transfer from the host site to KASI was supported by the Korea Research Environment Open NETwork (KREONET). Reference: Kim et al. 2016, JKAS 49, 37"
known_check:
  date: "2026-12-24"
  sources:
    - "Skydex: every finding searched for the event names; none appears"
    - "Qian et al. 2026 (arXiv 2611.00754) and Gould et al. 2022 (arXiv 2204.03269): none of the five is listed"
    - "Web searches for the event names: no paper found"
    - "NASA Exoplanet Archive microlensing hosts: none of the five"
    - "VSX: none of the five stars is listed"
    - "Couldn't check: SIMBAD, MOA light curves, unpublished work by the survey teams"
  result: "All five events are catalogued. No published lens-size measurement was found for any of them."
reported_to: "Star Hunter; Zenodo doi:10.5281/zenodo.25594328 (2026-12-24); no astronomical authority yet"
---

## Plain-language summary
When a dark object passes in front of a far star, its gravity makes the star look brighter for a while. If the object is small and the star is a giant, the top of the bump is rounded, and that shows how small the object is. We found five such bumps. The smallest three may be as light as a few Jupiters.

## Introduction
Few lenses have sizes between 9 and 26 microarcseconds, a gap thought to separate free-floating planets from brown dwarfs. [Qian et al.](https://arxiv.org/abs/2611.00754) note that events with giant stars in the 2020 to 2026 KMTNet data were found "through sporadic publications rather than through a complete search". This is a first pass, not a complete search either.

## Methods
We chose KMTNet events with crossing times under 2.5 days, or up to 8 days for bright giants, and compared a lens crossing a point with a lens crossing a disc. Star sizes come from infrared colour and brightness relative to the field's red clump, scaled to 15 stars with published sizes.

## Results
| Event | Peak | tE (days) | rho | Lens size (microarcsec) | Mass (Jupiters) |
| --- | --- | --- | --- | --- | --- |
| KMT-2025-BLG-3184 | 2025-10-01 | 1.6 | 0.524 | 35 +/- 6 | 1 to 10 |
| KMT-2021-BLG-2019 | 2021-08-03 | 1.4 | 1.573 | 35 +/- 7 | 1 to 10 |
| KMT-2025-BLG-1134 | 2025-05-29 | 1.6 | 0.517 | 33 +/- 7 | 1 to 9 |
| KMT-2022-BLG-2009 | 2022-08-28 | 2.4 | 0.099 | 50 +/- 5 | 3 to 20 |
| KMT-2025-BLG-1322 | 2025-06-23 | 6.9 | 0.092 | 68 +/- 7 | 5 to 37 |

The low mass is for a lens at 4 kpc, the high one for a lens inside the bulge.

All five curves are symmetric to 3 percent or better, which argues against flares.

## Discussion
No lens is inside the gap; all five lie above it. In KMT-2021-BLG-2019 and KMT-2025-BLG-1134 the share of unlensed light is uncertain, and the first star is so red that its size is the least certain. KMT-2022-BLG-2042 looked like a sixth, but its signal vanished in the careful fit. The 68 weaker cases were refitted with the same tests: none is new, and the two that passed (KMT-2019-BLG-1820, KMT-2019-BLG-0703) are in Kim et al. 2021 (arXiv:2007.06870), with matching values. For the three smallest, we also fitted a host star 30 to 300 times heavier than the lens. For a star of 0.1 to 0.7 Suns, nearly every direction is ruled out within about 5 to 10 au (3184) or 3 to 6 au (the others), as seen on the sky. Weak preferences for a wider host (delta chi2 34 to 57) look like camera or star variations. A Milky Way model puts the chance of a mass under 13 Jupiters at 48 to 90 percent for 3184, 68 to 97 for 2019 and 74 to 98 for 1134, depending on how common light objects are. High-resolution images could look for host stars once lens and star are about 80 mas apart: around 2031 for 2019 and 2036 for the other two.
