# A double substitution fits 17 declinations in the Hebrew star list for 1392

Joshua Wicoff · Independent Researcher · ORCID 0009-0004-8884-2305  
Open Inquiry · Research note and supporting calculations · Version 1.0 · 21 December 2026  
https://joshuawicoff.com/hebrew-stars-1392/

## Reproduce the results

Extract the ZIP into a writable folder. From that folder run the two commands below with Python 3.9 or newer. Windows users can substitute `py -3` for `python3`. Tested on CPython 3.12.16, standard library only. No installations, network, inputs from outside this folder or random numbers. Usually under one second with less than 10 MB of free disk space. Use a fresh copy for each audit.

```
python3 reproduce.py --check
python3 reproduce.py
```

The first command verifies the untouched archive contents against SHA256SUMS.txt. The second creates or overwrites the six CSV files in results/. Move that directory aside before the second command to retain a separate comparison copy. A read-only extraction will prevent output. The analysis uses full precision and only rounds CSV outputs for display. Across machines compare the unrounded counts exactly and the numerical output within 0.000001 in the stated units, as math libraries may differ in their last digits.

At ε = 1413 arcminutes (23°33′), median absolute error is 20.2620607011′ for ordinary conversion and 0.9480565100′ for the double substitution. Of 24 rows, 21 improve. The two-minute counts are 3 and 17. Rows 2, 10, 11, 12, 15, 19 and 21 miss the two-minute band under the substitution. Over all ordinary common tilts from 0° to 90°, the largest two-minute count is 4. The earlier inputs with the output filter give 9 improvements out of 11.

## Inputs and outputs

All text is UTF-8. Fields are comma separated. BH_key is a string made up of two catalogue indices, so preserve 1.10 as text. All angular fields are signed arcminutes except fields ending in _deg, which use decimal degrees. See SOURCES.md for provenance and every screening decision.

- positions.csv gives the row number, the 1392 longitude λ, latitude β and declination D, and the corresponding earlier identifier and coordinates. A positive latitude or declination is north. The printed row order is unchanged.
- variant_D.csv lists the numerical alternatives used in the D-only stress test. An empty D is an omission. Codes are Goldstein's sigla. Read the row 2 caveat in SOURCES.md.
- results/residuals.csv gives all predictions needed for the main table and the earlier-input comparison. Errors are computed minus printed. Add an error to D to recover its prediction. The last two indicators flag the restricted subset and improvement. No row is repaired.
- results/scores.csv gives median and mean absolute error, root mean square, largest absolute error, inclusive counts at 1′, 2′, 5′ and 10′, strictly closer counts against ordinary rotation at the same tilt, and the row IDs. Quadrants start at 0°, 90°, 180°, 270°. Omission tests remove only the named row or quadrant.
- results/intervals.csv gives all closed tilt intervals within tolerance by row. Empty endpoints mean no admissible tilt. A row can have multiple intervals. results/maxima.csv gives the largest overlap, one endpoint attaining it and participating rows. For the chart use those maxima (3, 4, 6, 10) and the printed double row at ε = 1413 (13, 17, 19, 20). Bar lengths use a linear scale from 0 to 24.
- results/choices.csv holds available D values, the smallest paired absolute-error advantage of D* over ordinary across these choices, the largest D* absolute error and the smallest ordinary error. Count strictly positive minimum gains in printed (16). Take the median of worst_double for the adverse stress test (16.60′). Count worst_double values no larger than 2 (7 rows). Different extrema can require different choices. These are bounds under the stated changes, never reconstructed copies.
- results/illustrations.csv tests single illustrative substitutions for rows 15 and 21. They leave all scored datasets unchanged.

## Models

The script uses radians internally. Inverse sine and tangent use principal values. Put u = asin(sin ε sin λ) and t = atan(tan ε sin λ). The ordinary rotation is asin(cos ε sin β + sin ε cos β sin λ). In F(x,y) = asin(cos ε sin(β+x) / cos y), the ordinary answer is F(t,t) and the double substitution is F(u,u). The two single changes are F(u,t) and F(t,u). Rounding u to the nearest minute before both uses gives rounded_first.

RA_argument rotates at A = atan2(cos ε sin λ, cos λ). This is the right ascension of the ecliptic point, generally different from the star’s. The code checks both exact identities to 10⁻⁸ arcminutes. The harmonics use q = tan²(ε/2) and change λ by −q sin(2λ) for one term and add q² sin(4λ)/2 for the second. They approximate A. Adding error_two_harmonics to D and rounding the result to the nearest arcminute gives the same 24 integers as rounding double_D. No particular table, motive or sequence of operations follows.

At fixed printed λ and β, set a = sin β, b = cos β sin λ, R = hypot(a,b), φ = atan2(b,a). Each band edge has R cos(ε−φ) = sin(D ± h). The code enumerates both signs of the inverse cosine and the adjacent full turns, clips to [0°,90°], checks interiors and endpoints, and counts distinct rows at every endpoint. Roundoff allowance at boundary membership is 10⁻⁸ arcminutes. The bound is for one common obliquity, unaltered inputs and ordinary rotation with no extra rounding. It makes no claim about variable tilts, individual corrections or every historical algorithm.

This is a retrospective comparison of an edited text. The angle, forms and tolerances were explored. The minute counts are descriptive. A fixed angle of 23°33′ was used throughout the main comparison. The other angle rows show sensitivity. The manuscript readings made during exploration supply none of the numerical inputs for this release.

Joshua Wicoff directed the investigation and set its publication scope. OpenAI ChatGPT agents proposed and tested explanations, retrieved and read sources, made exploratory manuscript readings, wrote and ran the code, drafted the text and figures, and performed independent internal checks. This research note has not undergone external peer review.

See LICENSE.txt for permissions. Cite the note at https://joshuawicoff.com/hebrew-stars-1392/
