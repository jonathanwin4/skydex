# Four archival survey results

Run `python3 verify.py` from this directory. Python 3.9 or later needs no additional packages. The four catalog rows count studies. Sample sizes refer to different units and must never be added together. The script checks reduced tables. It cannot reproduce the initial reductions, fitted uncertainties, image grading or bibliographic review.

## December nova census

LASCO C3 clear-filter daily images cover December 8–31 where available. The minimum of ten usable days excluded December 1996. The 1998 and 2026 seasons are partial. For each season, the other 29 seasons supplied a median sky reference. Blind peaks had to exceed six local noise units, be brighter than C3 magnitude 9.5 and recur within 1.5 pixels on at least three days.

| Frozen validation | Outcome |
|---|---|
| At most one detection per season under reversed solar drift | Zero in every season |
| At least 80% recovery at V₃ ≤ 7.5 | 2,303/2,317, with 96.5% in the weakest season |
| At least 80% daily star recovery at V = 7–8 | 96.0% and 96.6% in the two half-magnitude bins |
| Repeat the development subset | 63/63 matched within 0.015 mag, plus one Jupiter residual |
| Recover both in-season benchmarks | V5558 Sgr on 11 days and V8056 Sgr on 9 days |

Of 7,200 raw-frame injections, 5,460 were in view for at least three days. The two brightness cuts are nested. The seasonal recovery columns are fractions rounded to 0.001. At V₃ ≤ 8.5 recovery was 3,264/3,308. With fractional coverage the direct 95% Poisson upper limit is below 0.11 uncatalogued bright novae per complete December season across these cuts. This limit applies to the searched footprint and visibility condition.

The census comprises 115 red variables, five bright red stars, one Be variable, eight Jupiter residuals and three known novae. Plate 1 projects detections from multiple years into a schematic field centered at ecliptic longitude 274°, latitude 0°. Orange rings mark known novae. The inset interpolates the 11 by 11 pixel difference image displayed at native sampling on Plate 2.

Use both the good and detected flags in the photometry. The detection flag uses unrounded values. The errors are statistical, with a separate typical zero-point scatter of 0.38 mag. V6345 Sgr and V5582 Sgr give mosaic peak signal-to-noise ratios of 36.7 and 19.7. Two of 2,268 control seasons gave at least two daily detections, both for the symbiotic Mira V5590 Sgr. Excluding Mira controls left 0/2,246. Primary discovery circulars and other solar archives remain unchecked for priority.

## Four telescopes during proton events

The events table gives UTC onset, TESS sector, peak GOES flux above 100 MeV in protons per square centimeter per second per steradian (pfu), peak TESS and VIS count ratios and first TESS sample in hours from onset. Blank VIS entries indicate no usable comparison. Each maximum covers the first 48 hours. Different cameras can peak at different times.

The pilot threefold benchmark was exceeded by TESS in 5/5 windows and VIS in 2/2. The analysis changed the pilot reference selection, including a quiet flux requirement above 10 MeV, and excluded interpolation across gaps longer than ten minutes. No formal lag test is claimed. The energy table gives point counts, minimum-scatter energies, near-minimum ranges and log correlations. The TESS e0, e100 and e500 cuts are lower bounds in electrons per second. Charge sums are separate. The primary grid stops at 100 MeV. Some near-minimum ranges overlap.

Two of 65 scored Hubble darks exceeded the 1.3 benchmark, both STIS exposures (1.303 and 1.514). The November 2025 UVIS sharp-cluster peak was 1.150 relative to 25 screened references. Webb NIRSpec occupancy or saturation warnings affected 5/5 early groups. TESS resumed 33.2 hours after onset. The exploratory GOES-18 fluence on Plate 4 uses trapezoidal integration of P100 across 576 consecutive five-minute intervals, including background. It measures the monitor record independently of telescope sensitivity.

## Galaxy profiles

Radii are exponential scale lengths in arcseconds and q is the fitted minor-to-major axis ratio. The aromatic map uses continuum-subtracted SPHEREx channels 62–63 with zero-based indexing. We fitted separate beams on 10 arcsec pixels. The parent sample required four consecutive annuli beginning at 25 arcsec with signal-to-noise of at least three in each band. The restricted sample applies activity, radio excess, profile, core and size or precision exclusions. The radio masking implementation also stopped at 1.35 optical radii and required an inward dip below half peak.

The intervals use 4,000 galaxy bootstrap samples. The median difference in q was +0.123 for the restricted sample (two-sided signed-rank p = 5.23 × 10⁻¹¹), +0.197 for its 25 flattened disks and −0.020 for 13 nearly round galaxies (p = 0.414). In 31 compact equal-shape simulations selected by fitted flattening the median bias reached +0.0531. Positive controls recovered +0.0983 for an input of +0.10. A slope estimator fell below published transport lengths in 12/13 external comparisons. The NGC 3556 inset shows the 3.3 µm map with relative radio contours.

## Galactic remnant fields

Only the six clear projections are identified. The anonymous paired grades use 0 for absent, 1 for ambiguous and 2 for a clear extended ridge at the marked peak. A single reader familiar with earlier work graded shuffled cards before disclosure of the key. The original field selection was not blind. Missing Spitzer coverage limits contaminant checks.

Peak coordinates are equatorial degrees. Both fitted lines must reach five times their errors, with S(11)/S(9) between 0.1 and 1.5, peak distance above 1.5 catalogued H II radii and map correlation at least 0.5. Individual fitted ratios to error are conditional on peak selection. They do not calibrate discovery significance. The figures use separately scaled, smoothed line maps and radio contours at field-specific percentiles for visual comparison. Dark gaps include masked pixels.

The real pair recovered 16/18 positive controls. The shifted pair at 4.808 and 4.112 µm used independent fitting and masking with the same eligibility criteria. Its observed rates passed the 0.5% control and 1% remnant cuts, but one-sided 95% upper bounds reached 0.84% and 1.31%. The matched real-pair sample includes known emitters. Its rates cannot estimate contamination among the six.

Injection brightness is mean S(9) in units of 10⁻⁶ erg cm⁻² s⁻¹ sr⁻¹. The tests kept fitted responses and masks fixed, including two hosts already positive. Filament recovery rose from 20/352 at 0.05 to 340/352 at 4. Partial shells rose from 9/352 to 337/352. This tests map recovery alone.

Literature screening included [UWISH2](https://arxiv.org/abs/1507.08182), [UKIRT imaging](https://arxiv.org/abs/1902.03847) and [spectroscopy](https://arxiv.org/abs/2011.07711). Eight of 21 historical full-text requests returned HTTP 403. The cause of access denial is uncertain. G59.5+0.1 has a previously described infrared arc of uncertain origin. No field has definitive novelty clearance.
