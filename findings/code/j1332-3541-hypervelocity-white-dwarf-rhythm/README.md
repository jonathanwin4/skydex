# J1332-3541: files

`verify.py` needs only Python 3 and runs from any folder; `tess_extract.py` also needs numpy, scipy and astropy.

| File | What it is |
|---|---|
| `verify.py` | Recomputes the quoted numbers from the tables here, in a few seconds. Exit code 0 if all agree |
| `gaia_points.csv` | Gaia DR4 G-band flux of the star, 75 visits; `used` = 0 marks four with large errors (8 to 69 %) |
| `gaia_comparison.csv` | The same wave fitted to 59 stars of G 19.2 to 19.7 within 0.5 degrees and to 17 neighbours |
| `tess_points.csv` | TESS light at the star's place, one-hour averages, slow trend and sky removed; `part` is before (1) or after (2) the mid-sector gap |
| `tess_sectors.csv` | Size of the wave in each sector from a second method with separate code |
| `tess_places.csv` | Strength of the wave at the star and at 188 other places in the same pictures |
| `tess_false_periods.csv` | The 200 other frequencies whose scatter gives the TESS errors |
| `ground_points.csv` | Dark Energy Camera magnitudes (NOIRLab Source Catalog DR2) and SkyMapper DR4 light, relative to the mean of each filter |
| `tess_extract.py` | Makes the three TESS tables of the first method from public MAST files |
| `results.json` | The quoted numbers, what is not recomputed here, and values taken from others |
| `searches.json` | Catalogue, archive and literature searches |

Conventions
- Times are MJD in barycentric dynamical time. Gaia's times (TCB) were converted.
- Phase 0 is the moment of greatest light in Gaia: MJD 58069.17421 (error 0.0050 days), frequency 1.1411545 per day (error 0.0000096).
- Percentages are half of the full swing. "In phase" is the part that peaks when Gaia's wave peaks; "a quarter turn off" is the rest.
- For TESS, 1.883 electrons per second is 100 %. This is the light expected from the star's Gaia brightness (G 19.456) for a white dwarf of 66,000 K. The star is too faint for its average light to be measured in TESS, so the TESS percentages carry an extra uncertainty of the scale, roughly 10 to 20 %. The significance does not depend on it.
- First TESS method: 21 x 21 pixel cutouts, the TESS mission's own star images, a spline trend. Second method: 25 x 25 pixel cutouts, a Gaussian star image with a sloping sky, polynomial trends and pointing terms, 1.5-hour averages.
- The other places in the TESS pictures lie on a one-pixel grid, 3.5 pixels or more from the star. Neighbouring places share light, so they are fewer than 188 independent tests. Some hold faint stars.
