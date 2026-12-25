---
id: kepler-sunlike-superflares-double-cosmic-ray-hits
name: "Superflares on Sun-like stars: most of the 2,889 listed are double cosmic-ray hits"
short_description: "The 'one superflare per century' on stars like the Sun is mostly particles hitting one camera pixel twice"
claim: "About five in six of the 2,889 Kepler superflares behind the rate of one per century on Sun-like stars (Vasilyev et al. 2024) are two cosmic rays striking the same detector pixel in consecutive half-hour readings. For 5500 to 6000 K stars with low variability, 1e34 to 1e35 erg flares counted the same way fall from 9.3 to 1.06 ± 0.18 per 1,000 years. Allowing for real flares that the search misses, the rate is about 2.7 (1.8 to 4.8) per 1,000 years, or one per 200 to 600 years."
claim_type: refutation
kind: superflare-rate-audit
uat:
  - Stellar flares
  - Solar analogs
  - Cosmic rays
  - Astronomy data analysis
moving: false
discoverer: "Wentao Li (@VictorLiwentao)"
discovered_date: "2026-12-25"
viewer: figure
images:
  cutout: findings/assets/kepler-sunlike-superflares-double-cosmic-ray-hits/flare_or_hit.webp
  cutout_label: "Animation: a listed superflare (top) and a real flare (bottom), pixel by pixel"
  crosshair: false
  figure: findings/assets/kepler-sunlike-superflares-double-cosmic-ray-hits/solar_storms.webp
  figure_caption: "Days with many particle hits (blue) are the days with many candidate flares (orange), and they follow eruptions on our own Sun. Bottom left: the flares per day in the published list and on the 11 days the study dropped, against particle hits. The line is not a fit; it assumes 16% real flares and double hits for the rest."
coords:
  ra_deg: null
  dec_deg: null
  epoch_mjd: null
identifiers:
  - "KIC 1849398"
  - "KIC 3525734"
summary_rows:
  - label: Real flares in the list
    value: "16 ± 2%, about 470 of 2,889"
    dim: "14 ± 1% if planted flares set the scale; repeats with other code: 10 to 25%"
  - label: Rate, 5500 to 6000 K, quiet
    value: "9.3 becomes 1.06 ± 0.18 per 1,000 yr"
    dim: "1e34 to 1e35 erg, counted as in the paper"
  - label: Same, with missed flares added
    value: "about 2.7 (1.8 to 4.8) per 1,000 yr"
    dim: "one per 200 to 600 yr; the search finds about 4 in 10 realistic flares"
  - label: Same, no companion in Gaia DR4
    value: "about 1.9 (1.2 to 3.3) per 1,000 yr"
    dim: "one per 300 to 800 yr; no binary solution, RUWE below 1.4"
  - label: Stars that Gaia DR4 lists as double
    value: "24 ± 3% with real flares"
    dim: "10.1 ± 0.8% with only false flares, 9.9 ± 0.1% with none"
  - label: 46 kept days with 1.25 to 2.5 times normal hits
    value: "177 listed flares"
    dim: "96 expected"
viewer_data: {}
reproduce:
  command: "python3 findings/code/kepler-sunlike-superflares-double-cosmic-ray-hits/analyze.py"
  files:
    - path: findings/code/kepler-sunlike-superflares-double-cosmic-ray-hits/analyze.py
      label: Recomputes every share, rate and fit quoted here
    - path: findings/code/kepler-sunlike-superflares-double-cosmic-ray-hits/flares.csv
      label: Verdict for each flare, by its row in Data S2 of the paper
    - path: findings/code/kepler-sunlike-superflares-double-cosmic-ray-hits/days.csv
      label: Particle hits, candidates, listed and dropped flares per day
    - path: findings/code/kepler-sunlike-superflares-double-cosmic-ray-hits/inputs.json
      label: Templates, histograms and star counts
    - path: findings/code/kepler-sunlike-superflares-double-cosmic-ray-hits/planted_flares.csv
      label: Share of planted flares that the search finds
    - path: findings/code/kepler-sunlike-superflares-double-cosmic-ray-hits/planted_flares.go
      label: Plants flares in real light curves and searches them
    - path: findings/code/kepler-sunlike-superflares-double-cosmic-ray-hits/results.json
      label: Output of analyze.py
    - path: findings/code/kepler-sunlike-superflares-double-cosmic-ray-hits/notes.md
      label: Methods in detail, limits, changes to the plan
    - path: findings/code/kepler-sunlike-superflares-double-cosmic-ray-hits/plan.md
      label: Plan for the companion test, written before it was run
    - path: findings/code/kepler-sunlike-superflares-double-cosmic-ray-hits/star_shape_fit.py
      label: Star image against one lit pixel, with planted flares
    - path: findings/code/kepler-sunlike-superflares-double-cosmic-ray-hits/star_image_model.py
      label: Kepler star image and cutout reader
    - path: findings/code/kepler-sunlike-superflares-double-cosmic-ray-hits/two_template_share.py
      label: Share of real flares from the pixel test
    - path: findings/code/kepler-sunlike-superflares-double-cosmic-ray-hits/rates.py
      label: Shares and rates for each group of stars
    - path: findings/code/kepler-sunlike-superflares-double-cosmic-ray-hits/est.py
      label: Reads the pixel-test results
    - path: findings/code/kepler-sunlike-superflares-double-cosmic-ray-hits/event_classes.py
      label: Sorts single events by shape
    - path: findings/code/kepler-sunlike-superflares-double-cosmic-ray-hits/position_step_copy.py
      label: Copy of the paper's position step, after LOSE v1.0.2 (CC BY)
    - path: findings/code/kepler-sunlike-superflares-double-cosmic-ray-hits/evio.py
      label: Reads the search output
    - path: findings/code/kepler-sunlike-superflares-double-cosmic-ray-hits/flare_search.go
      label: Copy of the published light-curve search
    - path: findings/code/kepler-sunlike-superflares-double-cosmic-ray-hits/double_hit_forecast.go
      label: Pairs measured cosmic-ray hits to predict double hits
    - path: findings/code/kepler-sunlike-superflares-double-cosmic-ray-hits/daily_hits.go
      label: Counts hits reading by reading
    - path: findings/code/kepler-sunlike-superflares-double-cosmic-ray-hits/gaia_binaries.py
      label: Gaia DR4 binaries among the stars
    - path: findings/code/kepler-sunlike-superflares-double-cosmic-ray-hits/companion_forecast.py
      label: Flares expected from hidden small companions
    - path: findings/code/kepler-sunlike-superflares-double-cosmic-ray-hits/animation.py
      label: Draws the animation
    - path: findings/code/kepler-sunlike-superflares-double-cosmic-ray-hits/storm_figure.py
      label: Draws the storm figure
  repo: null
  data_inputs: "Kepler DR25 light curves and target pixel files (MAST); Data S1 and S2 of Vasilyev et al. 2024; Gaia DR4 nss_two_body_orbit, nss_acceleration_astro, gaia_source; Berger et al. 2020; CDAW list of solar energetic particle events."
credit:
  observed_by: "NASA Kepler; ESA Gaia"
  measured_by: "Wentao Li, with Claude Opus 5.6 (Anthropic). Flare and star lists: Vasilyev et al. 2024"
  found_by: "Wentao Li, with Claude Opus 5.6 (Anthropic)"
data:
  survey: "Kepler, Gaia"
  release: "Kepler DR25, Gaia DR4"
  usage_rules: "Public NASA/MAST and ESA data. The star numbers, times and energies of the published list are not repeated here"
known_check:
  date: "2026-12-25"
  sources:
    - "Skydex findings"
    - "Works citing doi:10.1126/science.adl5441 in OpenAlex and Semantic Scholar; arXiv, DataCite and web search"
    - "arXiv:2412.12265, 2209.13903, 2602.10243, 1308.1480, 1804.02621, 1903.01056, 2507.08911; Okamoto et al. 2021 (doi:10.3847/1538-4357/abc8f5); Zenodo 10.5281/zenodo.25599353"
  result: "No earlier test of these flares against double cosmic-ray hits found. Yang et al. 2018 already found only 141 of 332 two-reading Kepler candidates to be true flares. A Zenodo record of 24 Dec 2026 compares the same stars with Gaia DR4 binaries and stays undecided. The journal's online comments could not be opened."
reported_to: "not yet"
---

## Plain-language summary
In 2024 a study of 56,450 stars found that stars like the Sun let off a giant flare about once a century, which would be alarming news for us. About five in six of those flares turn out to be cosmic rays that happened to hit the same spot of the Kepler telescope's camera twice in a row. Real ones still happen, but more likely once in 200 to 600 years, and many of those may come from small companion stars.

## Introduction
Kepler's software removes a cosmic ray by comparing each reading with its neighbours, so a pixel hit twice in a row keeps most of the false light. NASA's early software description called such pairs "extremely unlikely". The study asked for at least two bright readings in a row, which is what those pairs look like. It did fit the position of the light in both images, and warned that contamination "might strongly affect the flare statistics", but it did not test whether the light has the shape of a star. Earlier work had found far rarer flares (Okamoto et al. 2021: about one per 3,000 years at 7e33 erg).

## Methods
For all 2,889 listed flares we compared the extra light with the star's own image in Kepler's raw pixels, and measured whether the light fades afterwards. Listed flares with a third bright reading and chance pairs of real cosmic-ray hits calibrate the pixel test; its clear cases calibrate the fading test, so the two are not independent. We planted realistic flares in 3,187 light curves to see how many the search finds. Gaia DR4 shows which stars have a companion. Four AI-run repeats and one blind attempt to disprove the result used separate code.

## Results
- **Shape (animation):** a listed flare typically lights one pixel for two readings and then stops. A real one brightens the whole star image and fades over hours. We find 16 ± 2% real flares; the blind test also gives 16% (range 13 to 21%).
- **The paper's own average flare** (its Figure S5) is two equal readings, 1.00 and 0.97, followed by 0.02. Most real flares fade over several readings.
- **Solar storms (figure):** the study dropped its 11 busiest days as instrument trouble. All 11 follow eruptions on our own Sun. On 46 days it kept, with 1.25 to 2.5 times the normal particle hits, it lists 177 flares where 96 are expected. Double hits predict about 210, since pairs grow with the square of the hits.
- **Numbers fit:** pairing measured hits at random predicts 1,300 to 3,900 double hits in the list, depending on the method; about 2,400 are needed.
- **Companions:** Gaia DR4 lists 24 ± 3% of the stars with real flares as double, against 10% of all others, including those with only false flares.
- **Missed flares:** the search finds only 4 in 10 realistic flares of 1e34 to 1e35 erg. The study measured this with its own average profile, which is easier to find.

| Flares per 1,000 years | Published | Real, counted the same way | Real, with missed flares added |
| :--- | :--- | :--- | :--- |
| 5500 to 6000 K, low variability, 1e34 to 1e35 erg | 9.3 | 1.06 ± 0.18 | 2.7 (1.8 to 4.8) |
| Same, no companion in Gaia DR4 | not given | 0.73 ± 0.13 | 1.9 (1.2 to 3.3) |
| Stars of the first row, 3e34 to 1e35 erg | 3.3 | 0.34 ± 0.09 | 0.5 (0.3 to 1.1) |
| All 56,450 stars, 1e34 to 1e35 erg | 8.6 | 1.43 ± 0.16 | 3.3 (2.2 to 5.7) |
| 5500 to 6000 K, low variability, rotation 20 to 30 days | 7.7 | 1.9 ± 0.5 | |

## Discussion
The share of false flares is firm; the corrected rate is not. It leans on the assumed length of real flares and on how their number falls with energy, and correcting flare by flare gives up to twice as many. Between 3e34 and 1e35 erg, where the search finds most flares, the correction is small. Sixty-one stars with three or more listed flares supply about two thirds of the real ones. Hidden red dwarf companions could account for most of the real flares. The verdict on a single flare is only "likely", above all for faint ones. The authors have not been contacted. The same search on a telescope with short exposures would settle the rate.
