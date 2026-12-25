# How to check the four proposed satellite linkages

The test starts with four sets of measured directions. It asks how well each ITF orbit predicts other exposures, then whether a single orbit can describe the combined measurements. All four names are local labels. The analysis date refers to completion of this comparison. I make no claim to discovery priority.

## Reproduce the astrometry checks

Run from the directory containing this file.

```sh
python3 audit.py
python3 replay.py --seasons --shifts
```

The first command uses the Python 3.10+ standard library. It checks the MPC80 lines, observation identities, group membership, exposure and stack accounting, residual norms and trial counts. The MPC80 files preserve ITF lines and include extra positions under local labels. Use `observations.csv` for full precision. The times in `itf-groups.json` are MPC Identifications receipt times from the server in UTC. The 34 station, date and label groups cover 70 ITF positions. Only these groups were submitted through that channel.

The second command needs [PyRoOrb 0.9.4](https://github.com/petervanwylen/PyRoOrb/tree/cc19d30ce5e7cce0bc4ce243d0c3b4d9c73b23af) with its numerical dependencies, SciPy and the [JPL DE440 planetary file](https://ssd.jpl.nasa.gov/ftp/eph/planets/Linux/de440/linux_p1550p2650.440). Set `PYROORB_EPHEM_DIR` to the directory containing `linux_p1550p2650.440` before starting Python. This run used ASSIST 1.2.3, REBOUND 4.6.0, NumPy 2.5.4 and Astropy 8.0.2 with astropy-iers-data 0.2026.11.2.0.34.55. Astropy uses the installed Earth orientation tables with downloads disabled. Keep the data version fixed for sub-milliarcsecond comparisons.

* The two states in `orbits.json` are heliocentric equatorial Cartesian coordinates at the listed JD TDB. The osculating elements use the parent system barycentre and ecliptic J2000 axes. Each covariance is conditional on the chosen branch, weights and force model. Planetary perturbations use DE440 with no individual asteroid perturbers. The replay computes topocentric directions at UTC shutter midpoints or effective stack times, including light time.
* `RA_deg` and `Dec_deg` are the reported or measured directions. The fit uses `fit_RA_deg` and `fit_Dec_deg`. MLJ03 uses the EFCC18 catalogue correction, which changes five station 304 positions from September 2011. The replay also fits the uncorrected directions on the same branch. Its archive forecast and joint radial RMS are 0.355″ and 0.248″, respectively. All other candidates use native directions throughout.
* The solver adjusts six coordinates by weighted least squares without clipping. Use the listed per-axis sigmas. For each group of n observations separated from others by gaps over 12 hours, multiply sigmas by sqrt(max(1, n/3)). Fit weights represent modelling choices. The reported RMS is the unweighted square root of the mean of east squared plus north squared. Residuals are observed minus calculated in arcseconds.
* `replay.py` checks both saved states and refits the joint solution from the ITF state. The ITF-only forecast uses all the ITF dates and none of the additional positions. Source selection used that forecast. An earlier exposure can therefore test an extrapolation without constituting a blind search.
* `--seasons` removes a whole group delimited by gaps over 140 days and refits on the other dates from the joint state. `seasons.csv` reports the errors on the omitted points. These tests measure local sensitivity to data removal. They do not establish uniqueness of the orbit.
* `--shifts` rotates the first or last season as a unit, with four axial shifts of 60″ and four diagonal shifts of 120″ on each axis. A comparable solution must be bound, have radial RMS within 0.1″ above the original and a peak residual no larger than max(1″, original peak + 0.2″). None of 61 completed trials passed. Three trials for S-D9FEAB reached the iteration limit. This tests local flexibility only and gives no population false-positive rate.

## Inspect the images

`frames.csv` supplies public cutout URLs, exposure times, detectors, programmes and file hashes. `membership.csv` maps each of the 30 positions to its contributing science frames, effective time weights and applicable comparison frames. The 61 science exposures are distinct. Some also serve as references. A reference never creates an extra astrometric position.

For the displayed sequence, download the four CFHT cutouts for 1118255p through 1118258p from `frames.csv` to a directory called `fits`. Use the frame ID plus `.fits` as the filename. With Astropy, NumPy, SciPy and Pillow installed, run

```sh
python3 blink.py fits stamps
```

The program verifies the science files and camera times, applies the field-star registration in `plates.csv` and checks the stored centroids. It uses a Gaussian smoothing width of 1.35 detector pixels, common sky orientation and a common stretch in units of local noise. Each 9″ square stays fixed on the sky, north up and east left. The output marker coordinates trace the **ITF prediction**, independently of the measured centroids. This reproduces the display from the original cutouts using the supplied plate solutions. The original field-star and source extraction work is documented separately on the [individual image pages](https://sso.fullnode.pro/n-sats/).

Each Jovian archive row is an individual exposure. For Saturn we aligned frames at the predicted motion and measured a free offset on the combined image. S-1567BD uses disjoint odd and even subsets of 9 and 8 frames from 17 August 2023. They share a night and possible systematics. The late half of a different split is weak, with 71 of 276 displaced controls at least as strong. The full, early and late stacks are diagnostics only. S-D9FEAB uses one 17-frame stack from 18 September 2023. See `stack-tests.csv`. Treat local scores as diagnostics, especially after searching several offsets. Magnitudes have heterogeneous passbands and calibration. See the uncertainty, proxy and low-signal columns before using them.

## Identity and attribution

The forward screen in `nearest.csv` records the closest available nominal JPL and MPC satellite predictions at each actual measurement. It covered 115 JPL and 107 MPC solutions for Jupiter and 292 and 268 for Saturn. The nearest separation was 56.89″. Ephemeris errors and missing catalogue entries can limit this test.

The reverse screen in `reverse.csv` projects the two solutions per object onto the times and stations of 23,416 assigned Jupiter and 11,392 assigned Saturn measurements in the 20 December 2026 snapshots. Two observations on 5 February 2016 assigned to Taygete (J020S) fall within 0.8″ of J-B6419F. Both remain excluded. This coincidence deserves separate review. Neither observation was reassigned.

The four cases share no ITF astrometry with [Mifflin’s four published Jupiter linkages](https://skydex.org/jupiter-itf-2011-2026) or [Singh’s JMRD258](https://skydex.org/jmrd258). A positive control recovered all 17 ITF positions of Mifflin’s as09c2b, also called MLJ01 in my work. That object has its own follow-up and is excluded here.

[Singh’s control trials](https://github.com/adonis-singh/jovian-candidate/blob/6a97daa0bfe4c1f4b19a18ff3c1d071b1dfd1c74/orbit/controls.json) pair j1152c8 with j1c143a and j2c046c separately and point to K705622. These labels cover J-B6419F. A different trial shares j1152c3 with MLJ03. Sam Deen reports prior identifications of both Jovian linkages by James Mifflin and Aditya Singh between them. The exact division of credit and overlap with the archival measurements remain unresolved. The comparison is limited to the material available for inspection.

The SkyDex proximity check flags [Astral-1](https://skydex.org/astral-1) and a [Roman radio-source catalogue](https://skydex.org/roman-radio-ifrs-and-multicore-agn) near the representative 2009 direction. Propagating J-B6419F to their respective reference epochs puts it 133.90° and 172.40° from their listed directions as seen from the geocentre. The same angular separations are obtained to 0.01° with the ITF-only state.
