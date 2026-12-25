# TIC 467261978 • Does the eastern peak fade?

This is an exploratory localization check of a timing prediction made with other telescopes. The timing was already known when the cuts were chosen. Each visit contributes once. These detector samples measure relative peak strengths, not calibrated component magnitudes.

## Rebuild

Run from this folder with Python 3.12, NumPy, pandas and SciPy. Versions 2.3.5, 2.2.3 and 1.17.0 of those libraries were used.

```sh
python3 gaia_pairs.py --fetch --data gaia_data --out regenerated
```

The optional fetch switch requests only missing files from ESA. For an offline rerun save the five linked ECSV responses under the listed filenames in a folder named `gaia_data` and omit `--fetch`. These are Gaia DR4 DataLink products with DATA_STRUCTURE=DATAMODEL_GAIA. The public analysis was tested on these ECSV inputs. Service availability and exact serialization can change.

| Input | Gaia DR4 source | Product |
| --- | --- | --- |
| [gaiaBIMAGE.ecsv](https://gea.esac.esa.int/data-server/data?RETRIEVAL_TYPE=EPOCH_IMAGE&ID=2194724616067294848&RELEASE=Gaia+DR4&LINKING_PARAMETER=SOURCE_ID&FORMAT=ECSV&DATA_STRUCTURE=DATAMODEL_GAIA) | 2194724616067294848 | Epoch image |
| [gaiaBASTROMETRY.ecsv](https://gea.esac.esa.int/data-server/data?RETRIEVAL_TYPE=EPOCH_ASTROMETRY&ID=2194724616067294848&RELEASE=Gaia+DR4&LINKING_PARAMETER=SOURCE_ID&FORMAT=ECSV&DATA_STRUCTURE=DATAMODEL_GAIA) | 2194724616067294848 | Epoch astrometry |
| [gaiaKIMAGE.ecsv](https://gea.esac.esa.int/data-server/data?RETRIEVAL_TYPE=EPOCH_IMAGE&ID=2194724581705501824&RELEASE=Gaia+DR4&LINKING_PARAMETER=SOURCE_ID&FORMAT=ECSV&DATA_STRUCTURE=DATAMODEL_GAIA) | 2194724581705501824 | Comparison image |
| [gaiaLIMAGE.ecsv](https://gea.esac.esa.int/data-server/data?RETRIEVAL_TYPE=EPOCH_IMAGE&ID=2194724611765518336&RELEASE=Gaia+DR4&LINKING_PARAMETER=SOURCE_ID&FORMAT=ECSV&DATA_STRUCTURE=DATAMODEL_GAIA) | 2194724611765518336 | Comparison image |
| [gaiaMIMAGE.ecsv](https://gea.esac.esa.int/data-server/data?RETRIEVAL_TYPE=EPOCH_IMAGE&ID=2194724375547074048&RELEASE=Gaia+DR4&LINKING_PARAMETER=SOURCE_ID&FORMAT=ECSV&DATA_STRUCTURE=DATAMODEL_GAIA) | 2194724375547074048 | Comparison image |

Read IDs as integers or strings. `gaia_visits.csv` and `gaia_pairs.csv` hold the derived values. The script also prints the controls and sensitivity checks. Run the following ADQL in the [Gaia archive](https://gea.esac.esa.int/archive/) to check the reference coordinates. The script includes those coordinates as constants.

```sql
SELECT source_id, ra, dec, phot_g_mean_mag
FROM gaiadr4.gaia_source
WHERE source_id IN (2194724616067294848,2194724616067294720)
```

## Counting and timing

Use the brighter source's windows only. Both catalog IDs can refer to the same detector samples. Of 106 windows, 98 have a direct time correction. Average the available AF1–9 TCB times, add the barycentric correction, apply the linear TCB to TDB correction and subtract the applicable TT minus UTC. The output column t is a barycentric UTC proxy in modified Julian days. Neglect the small TDB minus TT term and the displacement of the Sun from the solar system barycenter. This approximation is for phase selection, not precision timing.

The dip epoch is HMJD UTC 59000.19413089 and the spacing is 0.4199259637661 day. The digits preserve the fitted timing prediction. The two optical spacings in the script give the same dip assignments when substituted at the fixed epoch. Parity counts consecutive dips from this epoch. It does not assign an orbital period.

## Which samples enter the test?

- Keep full class 3 windows with shape code 11, AF2–9, no gate, acquisition low byte 64, twelve finite samples, a range of at least 500 counts and sample scale between 58 and 60 milliarcseconds. Estimate the bright center quadratically from the local maximum and both neighbors. Early scans have a displaced absolute window origin. This local measurement avoids using that origin.
- Project the Gaia source separation (+333.56 mas east, −47.55 mas north) onto each scan. Require at least 3.5 samples of projected separation. Permit a center up to 0.25 sample beyond the first or last sample center. After subtracting the window minimum, sum the two samples bracketing each position, clipping the pair to available indices. The ratio is the faint sum divided by the bright sum.
- Require a usable comparison on the same CCD and row in the same field of view. Match the nearest transit ID of each comparison source within two billion ID units, roughly three seconds. Place two translated copies of the comparison profile at the measured geometry, using cubic interpolation and zero beyond the samples. Test brightness weights (1, 0.47), (1, 0.32), (0.85, 0.47) and (1, 0). The two dimming tests remove the same total light on opposite sides. The weights are illustrative. The synthetic tests probe direction and sampling bias. They share the estimated bright center and omit color dependence and a full detector noise model.
- Take medians across available comparisons and then medians across at least four CCDs per visit. The residual column takes the observed minus constant ratio before the median. A median ratio can differ from a ratio of medians. Early marks the observing burst before MJD 56900. A dip has absolute phase below 0.05 cycle. The baseline for individual visits is 0.15–0.40 cycle.

## Matched scans and limits

Pair field 1 with field 2 between 100 and 110 minutes later, requiring a change of scan angle below 0.5°. For this paired test, an outside visit has absolute phase at least 0.12 cycle. This wider gate keeps the immediate comparison scans. No visit repeats in the paired table. For dip1 and dip2, changes are in dip minus outside. For the other pairs they are second minus first. The two percentage columns compare the medians of the two-sample sums.

Eight of 16 pairs span a dip. All eight ratios fall by 0.119–0.193. The seven outside pairs have absolute changes up to 0.065. The remaining shoulder pair has a change of −0.084. Four dip pairs occur on just two dates in August 2014, including the only two with the dip in field 1. All four later paired dips are in field 2. The later drops remain larger than the outside changes. Separate comparisons within one field use minimum-cost matching by projected separation and edge margin without replacement in each epoch group. All nine dip visits have smaller ratios than their matched baselines.

The eastern side is favored. A further unresolved source near that position cannot be ruled out. This analysis does not measure the physical origin of the dips, infer an orbit or establish a triple. The tests share data and no survey-wide false-alarm probability is inferred.

Data from ESA Gaia and DPAC. See the [image data model](https://gea.esac.esa.int/archive/documentation/GDR4/Gaia_archive/chap_datamodel/sec_dm_astrometry/ssec_dm_epoch_image.html), [astrometry data model](https://gea.esac.esa.int/archive/documentation/GDR4/Gaia_archive/chap_datamodel/sec_dm_astrometry/ssec_dm_epoch_astrometry.html) and [IAU 2006 Resolution B3](https://www.iau.org/static/resolutions/IAU2006_Resol3.pdf).
