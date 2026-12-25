---
id: wasp-121b-tres-1b-period-change-clock-errors
name: "WASP-121 b is not measurably drifting outward: clock errors behind two published claims"
short_description: "Two claims that a hot Jupiter is drifting outward trace to transit times that look clock-corrected twice"
claim: "The published orbital period growth of WASP-121 b (+13.9 ± 3.3 and +15.1 ± 0.8 ms/yr) is not supported: Hubble, TESS and JWST transits from 2016 to October 2026 give -0.3 ± 1.9 ms/yr. Each claim depends on one or two transit times that are 67 s or 90 s later than the values first printed and than other teams' measurements of the same transits, the shift expected if a conversion from UTC to barycentric TDB was applied twice. A related missed correction in 21 early times shrinks the published orbital decay of TrES-1 b, which stays undecided."
claim_type: refutation
kind: transit-timing-audit
uat:
  - Transit timing variation method
  - Hot Jupiters
  - Orbital evolution
  - Ephemerides
moving: false
discoverer: "Wentao Li (@VictorLiwentao)"
discovered_date: "2026-12-22"
viewer: figure
images:
  cutout: null
  fov_arcsec: 120
  survey: auto
  figure: findings/assets/wasp-121b-tres-1b-period-change-clock-errors/figure.webp
  figure_caption: "Top: Hubble, TESS and JWST alone show no drift. Below: times behind three claims, as used (orange) and clock corrected (blue)."
coords:
  ra_deg: 107.60025
  dec_deg: -39.09738
  epoch_mjd: null
identifiers:
  - "WASP-121 b"
  - "TIC 22529346"
  - "TrES-1 b"
summary_rows:
  - label: WASP-121 b, Hubble, TESS and JWST
    value: "−0.3 ± 1.9 ms/yr"
    dim: "2016 to October 2026; no disputed time and no ground-based clock"
  - label: WASP-121 b, TESS only
    value: "−2.5 ± 3.0 ms/yr"
    dim: "7 sectors, 2019 to October 2026; ±3.8 after injection tests"
  - label: Adams et al. 2024
    value: "+13.9 ± 3.3 becomes +3.7 ± 3.1 ms/yr"
    dim: "first transit time put back to its 2016 printed value, 67 s earlier"
  - label: Kutluay et al. 2026
    value: "+18.3 ± 4.1 becomes +4.3 ± 1.6 ms/yr"
    dim: "refit of plotted points (15.1 ± 0.8 printed); two JWST times put back 89.7 s"
  - label: Same transits, other teams
    value: "match the printed times"
    dim: "2013-14: 1 ± 12 s from the printed epoch, 66 s from the database one; JWST: within 5 s (Wu et al. 2026)"
  - label: TrES-1 b
    value: "−16.5 ± 4.9 becomes −8.0 ± 4.5 ms/yr"
    dim: "21 early times moved from UTC to TDB; still undecided"
viewer_data: {}
reproduce:
  command: "python3 findings/code/wasp-121b-tres-1b-period-change-clock-errors/analyze.py"
  files:
    - path: findings/code/wasp-121b-tres-1b-period-change-clock-errors/analyze.py
      label: Every refit and clock correction quoted here
    - path: findings/code/wasp-121b-tres-1b-period-change-clock-errors/tess_transit_times.py
      label: Measures the TESS transit times from the public light curves, with an injection test
    - path: findings/code/wasp-121b-tres-1b-period-change-clock-errors/figure.py
      label: Draws the figure
    - path: findings/code/wasp-121b-tres-1b-period-change-clock-errors/results.json
      label: Output of analyze.py
    - path: findings/code/wasp-121b-tres-1b-period-change-clock-errors/tess_sector_times.csv
      label: New TESS transit time for each sector of WASP-121 b, from both codes
    - path: findings/code/wasp-121b-tres-1b-period-change-clock-errors/independent_checks.csv
      label: Hubble, JWST and 2013-14 transit times measured by other teams
    - path: findings/code/wasp-121b-tres-1b-period-change-clock-errors/notes.txt
      label: Data left out, error treatment and smaller disagreements
    - path: findings/code/wasp-121b-tres-1b-period-change-clock-errors/iw22_time_scale_audit.csv
      label: Database rows with a wrong time scale, with the wording in each source paper
    - path: findings/code/wasp-121b-tres-1b-period-change-clock-errors/adams2024_table5_rows.csv
      label: Published times, Adams et al. 2024 Table 5 (WASP-121 b and TrES-1 b)
    - path: findings/code/wasp-121b-tres-1b-period-change-clock-errors/kutluay2026_fig7_wasp121_digitised.csv
      label: Points read from Kutluay et al. 2026 Fig. 7
    - path: findings/code/wasp-121b-tres-1b-period-change-clock-errors/kutluay2026_wasp121_tess_times.csv
      label: Published TESS times, Kutluay et al. 2026 (WASP-121 b)
    - path: findings/code/wasp-121b-tres-1b-period-change-clock-errors/kutluay2026_tres1_times.csv
      label: Published times, Kutluay et al. 2026 (TrES-1 b)
  repo: null
  data_inputs: "TESS SPOC light curves of TIC 22529346 from MAST, sectors 7, 33, 34, 61, 87, 88 and 109; literature transit times from github.com/transit-timing/tt (Ivshina & Winn 2022); Hubble times from Edwards et al. 2023; re-fitted 2013-14 times from CDS J/AcA/72/1 (Maciejewski 2022); JWST times from github.com/bluecloud135/TTV_JWST_paper (Wu et al. 2026)."
credit:
  observed_by: "NASA TESS (SPOC), Hubble and JWST; original transit observers, including Delrez et al. 2016, Evans et al. 2018, Splinter et al. 2025, Charbonneau et al. 2005, Winn et al. 2007, Narita et al. 2007 and Alonso et al. 2004"
  measured_by: "Wentao Li, with Claude Opus 5.6 (Anthropic). Hubble, JWST and re-fitted 2013-14 times: Edwards et al. 2023, Splinter et al. 2025, Wu et al. 2026, Maciejewski 2022"
  found_by: "Wentao Li, with Claude Opus 5.6 (Anthropic). Earlier doubts about the WASP-121 b signal: Adams et al. 2024, Ma et al. 2025, Wu et al. 2026"
data:
  survey: "TESS; published transit times"
  release: "SPOC light curves, sectors 7 to 109"
  usage_rules: "Public NASA/MAST data; published times quoted with their sources"
known_check:
  date: "2026-12-22"
  sources:
    - "Skydex findings (no entry on the timing of WASP-121 b or TrES-1 b)"
    - "arXiv and web search for WASP-121 b and TrES-1 b timing papers"
    - "arXiv:2404.07339, 2602.01446, 2202.03401, 1506.02471, 2509.09760, 2610.19328, 2501.05704, 2202.11990, 2211.00649, 2202.09884, 1411.3093, 0909.1564"
  result: "Wu et al. 2026 (arXiv:2610.19328) already found the WASP-121 b claim inconsistent with their data and Ma et al. 2025 (arXiv:2501.05704) measured no change. No source found that names the clock errors behind the two claims."
reported_to: "not yet"
---

## Plain-language summary
Two papers reported that the 30.6-hour orbit of the hot Jupiter WASP-121 b is getting about 14 or 15 milliseconds longer every year, as if the planet were drifting away from its star. Transits seen by Hubble, TESS and JWST from 2016 to October 2026 show no such change, and each claim turns out to lean on one or two transit times that appear to have had the same clock correction applied twice.

## Introduction
Slow period changes show whether close-in planets spiral in or out, and one mistimed point far from the rest can fake such a signal. Adams et al. (2024) reported +13.9 ± 3.3 ms/yr for WASP-121 b and Kutluay et al. (2026) +15.1 ± 0.8, while Ma et al. (2025) and Wu et al. (2026) found no change.

## Methods
Transits in seven TESS sectors were timed twice with separate code, agreeing within 4.3 s in every sector. The literature times behind the two claims, and 3,752 rows of the Ivshina & Winn (2022) database, were compared with the values printed in the source papers that could be obtained (459). As a control, the refits first reproduce both published fits with no time changed; the quadratic term printed by Kutluay et al. implies 18.3 ms/yr, not the 15.1 they quote. A separate fit uses only Hubble/WFC3 (Edwards et al. 2023), TESS and JWST (Wu et al. 2026) times, with 5 s added in quadrature to the Hubble and JWST errors.

## Results
| Data | Rate as used (ms/yr) | Rate with the clock corrected | ΔBIC for a changing period |
| :--- | :--- | :--- | :--- |
| WASP-121 b, Hubble, TESS and JWST | | −0.3 ± 1.9 | −2.5 |
| Same, with the TESS times of Kutluay et al. | | −1.2 ± 2.3 | −4.2 |
| WASP-121 b, TESS only | | −2.5 ± 3.0 | −1.2 |
| WASP-121 b, Adams et al. | +13.9 ± 3.3 | +3.7 ± 3.1 | 37.6 → −1.5 |
| WASP-121 b, Kutluay et al. | +18.3 ± 4.1 | +4.3 ± 1.6 | 13.9 → 2.7 |
| TrES-1 b, Adams et al. | −16.5 ± 4.9 | −8.0 ± 4.5 | 69.2 → 12.7 |

- **Space telescopes only:** tied to the TESS times, growth of 13.9 ms/yr would make the February 2016 Hubble transit 78 s late; it is 1 ± 12 s late. Run back to December 2013 with the period free to change, the fit lands 14 ± 18 s from the epoch printed in 2016 and 80 ± 18 s from the one used by Adams et al.
- **Adams et al.:** the first time, a composite of 2013 and 2014 transits, came through the database as 2456635.70909. Delrez et al. (2016) print 2456635.70832 in HJD_TDB; reading that as HJD_UTC gives the database value to the last digit. The same nine transits, re-fitted by Maciejewski (2022), average 1 ± 12 s from the printed epoch and 66 s from the database one. Four HST times in the table appear never to have been converted; with those fixed too, a constant period fits all 93 times (χ² = 90.5, ΔBIC −0.1).
- **Kutluay et al.:** two JWST/NIRISS times are plotted 89.7 s later than Splinter et al. (2025) print them; converting the printed values from UTC to BJD_TDB would add 89.6 s. Wu et al. (2026) measured the same transit and land within 5 s of the printed times, which also fall within 4 s of the TESS line.
- **TrES-1 b:** 21 times from 2004 to 2007, printed as plain HJD, were listed as BJD_TDB with no conversion.
- **Database:** WASP-68 and WASP-72 also appear corrected twice, and one row each for HAT-P-16, 25, 29, 35 and 38 not corrected at all.

## Discussion
The space-telescope fit and the other teams' measurements show that the times used in both fits are late. That a repeated conversion caused it is inferred from the size of the shifts, and the authors have not been contacted. Adding three less precise HST/STIS transits gives +0.6 ± 1.8 ms/yr; notes.txt lists the data left out and the smaller disagreements. The Kutluay et al. points were read from their figure, and their list for TrES-1 b keeps a decay of −14.8 ± 4.1 ms/yr after correction, so that claim is reduced and not refuted. What remains is for the authors of the two fits to confirm how these times were converted.

## Corrections
2026-12-22: Added a fit to Hubble, TESS and JWST transits only, other teams' measurements of the disputed transits, and a new top panel in the figure. The conclusion is unchanged.
