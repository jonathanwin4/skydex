---
id: wasp-80b-wasp-17b-hats-6b-period-change-claims
name: "WASP-80 b, WASP-17 b and HATS-6 b: three reported orbit changes that do not hold up"
short_description: "A planet seemed to spiral in because four old transit times were on the wrong clock"
claim: "The reported orbital decay of WASP-80 b (−23 ± 5 ms/yr) disappears when four listed discovery-era transit times, given in UTC but used as TDB, are converted: a refit of the same kind of list goes from −30 ± 5 to +7 ± 5 ms/yr. HATS-6 b's reported period growth (+230 ± 47 ms/yr) predicts 2025-26 transits 257 ± 18 s later than TESS observes them, and WASP-17 b's (+78 ± 8 ms/yr) rests on one 2008 time whose offset is consistent with a light travel time added twice (inferred)."
claim_type: refutation
kind: transit-timing-audit
uat:
  - Transit timing variation method
  - Hot Jupiters
  - Orbital evolution
  - Ephemerides
moving: false
discoverer: "Wentao Li (@VictorLiwentao)"
discovered_date: "2026-12-24"
viewer: figure
images:
  cutout: null
  fov_arcsec: 120
  survey: auto
  figure: findings/assets/wasp-80b-wasp-17b-hats-6b-period-change-claims/wasp80_clock.webp
  figure_caption: "Animation. WASP-80 b transit times against a steady orbit. Moving four early times from UTC to TDB (+67 s) removes the decay in our refit. The orbit on the left is schematic."
coords:
  ra_deg: 303.16680
  dec_deg: -2.14444
  epoch_mjd: null
identifiers:
  - "WASP-80 b"
  - "TIC 243921117"
  - "WASP-17 b"
  - "HATS-6 b"
summary_rows:
  - label: WASP-80 b
    value: "−30 ± 5 becomes +7 ± 5 ms/yr"
    dim: "four times moved from UTC to TDB; published −23 ± 5 (Wang et al. 2024)"
  - label: Same three transits, refitted elsewhere
    value: "74 ± 14 s later than listed"
    dim: "Wang et al. 2021; UTC to TDB is 67.2 s"
  - label: HATS-6 b
    value: "+230 ± 47 published, −7 ± 25 ms/yr measured"
    dim: "TESS and JWST, 2018 to October 2026"
  - label: WASP-17 b
    value: "+99 ± 9 becomes +7 ± 9 ms/yr"
    dim: "one 2008 time moved by 314 s; cause inferred"
  - label: All claims checked
    value: "67 claims: 11 more contradicted"
    dim: "9 planets, some already doubted; 2 further claims concern WASP-121 b"
viewer_data: {}
reproduce:
  command: "python3 findings/code/wasp-80b-wasp-17b-hats-6b-period-change-claims/analyze.py"
  files:
    - path: findings/code/wasp-80b-wasp-17b-hats-6b-period-change-claims/analyze.py
      label: Every refit and clock correction quoted here
    - path: findings/code/wasp-80b-wasp-17b-hats-6b-period-change-claims/figures.py
      label: Draws the figure and both animations
    - path: findings/code/wasp-80b-wasp-17b-hats-6b-period-change-claims/tess_transit_times.py
      label: Measures the transit times from the public light curves
    - path: findings/code/wasp-80b-wasp-17b-hats-6b-period-change-claims/second_timing_code.py
      label: Second timing code, with the recovery test
    - path: findings/code/wasp-80b-wasp-17b-hats-6b-period-change-claims/plan.md
      label: Test plan and verdict rules, written before the light curves were fitted
    - path: findings/code/wasp-80b-wasp-17b-hats-6b-period-change-claims/notes.txt
      label: Changes to the plan, limits of each result, database rows
    - path: findings/code/wasp-80b-wasp-17b-hats-6b-period-change-claims/claims.csv
      label: The 67 published claims
    - path: findings/code/wasp-80b-wasp-17b-hats-6b-period-change-claims/verdicts.csv
      label: Verdict for each claim
    - path: findings/code/wasp-80b-wasp-17b-hats-6b-period-change-claims/results.json
      label: Output of analyze.py
    - path: findings/code/wasp-80b-wasp-17b-hats-6b-period-change-claims/space_times.csv
      label: Transit times from space telescopes, both codes
    - path: findings/code/wasp-80b-wasp-17b-hats-6b-period-change-claims/literature_times.csv
      label: Literature times as listed by Ivshina & Winn 2022
    - path: findings/code/wasp-80b-wasp-17b-hats-6b-period-change-claims/hats6_single_transits.csv
      label: HATS-6 b, each TESS transit
    - path: findings/code/wasp-80b-wasp-17b-hats-6b-period-change-claims/planet_parameters.csv
      label: Starting parameters, NASA Exoplanet Archive
  repo: null
  data_inputs: "TESS SPOC and TESS-SPOC light curves, Kepler and K2 short-cadence light curves from MAST; literature times from github.com/transit-timing/tt (Ivshina & Winn 2022); Hubble times from Edwards et al. 2023; JWST times from Wu et al. 2026."
credit:
  observed_by: "NASA TESS (SPOC), Kepler, Hubble and JWST; original transit observers, including Triaud et al. 2013, Mancini et al. 2014, Fukui et al. 2014, Sedaghati et al. 2017, Bento et al. 2014 and Anderson et al. 2010, 2011"
  measured_by: "Wentao Li, with Claude Opus 5.6 (Anthropic). Hubble and JWST times: Edwards et al. 2023, Wu et al. 2026"
  found_by: "Wentao Li, with Claude Opus 5.6 (Anthropic). Wang et al. 2024 and Ma et al. 2025 first showed that single points drive the WASP-80 b and WASP-17 b trends"
data:
  survey: "TESS, Kepler; published transit times"
  release: "Public light curves to October 2026"
  usage_rules: "Public NASA/MAST data; published times quoted with their sources"
known_check:
  date: "2026-12-24"
  sources:
    - "Skydex findings, including hot-jupiter-16yr-transit-timing-gaia-dr4-romer-toi905 and wasp-121b-tres-1b-period-change-clock-errors"
    - "arXiv and web search for timing papers on WASP-80 b, WASP-17 b and HATS-6 b"
    - "arXiv:2310.17225, 2501.05704, 2610.19328, 2202.03401, 2508.18355, 2209.10752, 2404.07339, 1303.0254, 1312.4982, 1703.02630, 1310.3893"
  result: "Wang et al. 2024 (arXiv:2310.17225) and Ma et al. 2025 (arXiv:2501.05704) already called the WASP-80 b and WASP-17 b trends weak because one point drives each, suggesting underestimated errors. No source found that names the clock as the cause, or that tests the HATS-6 b claim."
reported_to: "not yet"
---

## Plain-language summary
Astronomers look for planets slowly spiralling into their stars by checking whether their transits come early or late, second by second, over many years. For WASP-80 b the "spiral" came from four old times recorded on a clock that ran 67 seconds behind the one used for all the others, and for HATS-6 b new transits show up more than four minutes before the reported trend says they should.

## Introduction
Orbital decay is firmly established for very few planets, so each new claim matters. Published lists combine times from many papers, and a mix of time standards (UTC and barycentric TDB) can look like a changing orbit.

## Methods
We listed 67 claims of period change at about 3σ or more from eleven papers and fixed the test in advance: does a fit to space-telescope times alone agree? TESS transits were timed with two separate codes; published rates put into the raw data were recovered, WASP-18 b came out constant, and our times match those of Ivshina & Winn (2022) to 0.4 s over 925 transits. That test could not decide WASP-80 b or WASP-17 b, so for those we traced each time that drives the trend back to its source paper.

## Results
| Planet | Published (ms/yr) | Our refit of the listed times | After the change |
| :--- | :--- | :--- | :--- |
| WASP-80 b | −23.0 ± 5.2 | −30.0 ± 5.2 | +6.7 ± 5.2 |
| WASP-17 b | +77.6 ± 8.2 | +99.2 ± 9.4 | +7.1 ± 9.4 |
| HATS-6 b | +230.5 ± 46.8 | | −7 ± 25 (space telescopes) |

- **WASP-80 b (shown):** Triaud et al. (2013) state that they "used the UTC time standard". Those times were later listed as BJD(TDB) or plain BJD with no conversion. An independent refit of the same three transits (Wang et al. 2021) lands 74 ± 14 s later; the conversion is 67.2 s. Correcting it lowers χ² from 336 to 83 for a constant period (28 times).
- **HATS-6 b (shown):** 25 TESS transits from late 2025 to October 2026 arrive 257 ± 18 s before the published quadratic ephemeris (measurement error only); the rates differ by 4.5σ. No clock error is involved; the claim rested on a short baseline.
- **WASP-17 b (inferred):** the trend needs one 2008 time that is 408 ± 24 s later than another team's epoch five orbits on. The light travel time that night was 314 s, so it may have been added twice, but the source paper does not name its time scale.
- **Other claims:** space data also contradict published rates for TrES-2 b, KELT-1 b, TOI-1181 b, WASP-161 b, WASP-19 b, WASP-45 b, WASP-46 b and XO-3 b. The last four are less secure, and several were already doubted. Fifty claims could not be decided or tested.

![Animation. HATS-6 b: the published growing-orbit ephemeris (orange) against transits measured later by TESS (blue)](assets/wasp-80b-wasp-17b-hats-6b-period-change-claims/hats6_forecast.webp)

![All three planets. Orange: times and trends as published or listed (our refits for the top two). Blue: corrected times, or new TESS transits for HATS-6 b](assets/wasp-80b-wasp-17b-hats-6b-period-change-claims/figure.webp)

## Discussion
The refits use the published error bars, as the claims did; scaled to the real scatter, the WASP-80 b signal was only −30 ± 18 ms/yr to begin with. The four corrected times still sit about 20 s early, and the authors have not been contacted. A constant period for HATS-6 b also agrees with an independent TESS survey (Jordan 2026, on Skydex: +35 ± 41 ms/yr). The next test is for the authors of the WASP-17 b light curve to confirm its time stamps.
