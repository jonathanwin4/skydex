# Companion of PSR J1036-8317: files

`verify.py` needs only Python 3 and runs from any folder; `tess_extract.py` also needs numpy, scipy and astropy.

| File | What it is |
|---|---|
| `verify.py` | Recomputes the quoted numbers from the tables here, in about 10 seconds. Exit code 0 if all agree |
| `gaia_points.csv` | Gaia DR4 G-band flux of the companion (79 passages) and of the neighbour 3.6 arcsec away (81), with the scan direction |
| `tess_points.csv` | TESS light at the companion's position, 30-minute averages, slow trends removed (extraction A) |
| `tess_sectors.csv` | Size of the waves in each TESS sector, in electrons per second, from two separate extractions |
| `tess_extract.py` | Makes `tess_points.csv` from public TESScut files |
| `results.json` | The quoted numbers, what is not recomputed here, and values taken from others |
| `searches.json` | Catalogue, archive and literature searches |

The SOAR velocities are not copied here. They are at https://ethandavidmagalei.com/research/pulsars/ and in https://github.com/edscott321/research-programs (commit fdbe722892), file `soar-pulsars/results/pulsars.json`. Saved next to `verify.py` as `pulsars.json`, that file lets it check the comparison with SOAR; without it that part is skipped.

The model numbers (tilt, mass, expected speed) assume a pulsar of 1.0 to 2.5 solar masses.

Conventions
- Times are MJD in barycentric dynamical time. Gaia's times (TCB) were converted, a shift of 19 seconds.
- Phase 0 is the moment the pulsar crosses the sky plane moving away from us: MJD 56644.8572527, period 0.33511972757 days (Fermi LAT third pulsar catalogue, arXiv 2307.11132). Nothing in this orbit was adjusted to the light.
- `cos2` is the part of the twice-per-orbit wave that peaks at phases 0 and 0.5, as a stretched star would; `sin2` is the part out of step. A negative `sin1` means brighter with the pulsar-facing side in view.
- Percentages are half of the full swing. For TESS, 6.69 electrons per second is 100 %; this scale is uncertain by about 20 %.
- TESS errors are the scatter of the same fit at other periods.
- Extraction A: 9 x 9 pixel cutouts, star image of 0.70 pixels, smooth trend with one knot per day. Extraction B: separate code, 15 x 15 pixel cutouts, star image of 0.75 pixels fitted together with a sloping sky, straight-line trend segments of one day.
