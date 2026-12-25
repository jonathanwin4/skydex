# Supernova-host dust in Milky Way reddening maps, and H0

`python3 code/check.py` recomputes the headline numbers and the three pre-registered decisions from the tables in `results/`.
It needs no download and only the standard library.

## Files

- `protocol.md`: question, forecast, decision rules and controls, frozen before any map was read at a ladder supernova.
  `protocol.sha256` is its hash and `protocol.tsr` a third-party timestamp of that hash (freeTSA, 2026-12-24 11:02:56 UTC).
  Check: `openssl ts -reply -in protocol.tsr -text`.
- `results/leak_<map>.csv`: one row per ladder light curve, with the map value, the excess and the weight of that row in H0.
- `results/hosts_<map>.csv`: excess, control scatter and forecast for the 37 calibrator hosts.
- `results/dhawan_<map>.*`: the same measurement for the calibrators of arXiv:2612.05932.

## Changes after the freeze

- `analysis.py` writes two more outputs (row weights, host table). Its summaries are byte-identical to the first run.
- Added: `hi_check.py`, `independent_check.py`, `figure.py`, `check.py`.
- The end of `check.py` compares the median changes published in arXiv:2612.05932 with each Planck map. This was not pre-registered.
- Brown & Walker 2021 (AJ 163, 14) was found after unblinding, so the frozen protocol does not cite it. They list galaxies that
  contaminate SFD, including three hosts used here, and note by eye that Planck is worse.

## Full rerun

Needs numpy, scipy, pandas, astropy, astropy-healpix, sncosmo, iminuit, matplotlib and dustmaps, plus about 2.5 GB in `data/`:

| Path in `data/` | Source |
|---|---|
| `planck13/` | IRSA Planck release 1, `HFI_CompMap_ThermalDustModel_2048_R1.20.fits` (`fetch_planck13.sh 0 192`, then join the parts) |
| `gnilc/` | IRSA Planck release 2, `COM_CompMap_Dust-GNILC-Model-Opacity_2048_R2.01.fits` |
| `sfd/` | `SFD_dust_4096_*.fits` and `SFD_mask_4096_*.fits`, github.com/kbarbary/sfddata |
| `csfd/` | zenodo.org/records/8207175 |
| `lenz/` | LAMBDA, `ebv_2017/mom0_-90_90_1024.hpx.fits` |
| `pantheon/` | github.com/PantheonPlusSH0ES/DataRelease, table as `PantheonSH0ES.dat`, STAT+SYS covariance as `STATSYS.cov` |
| `iras/rbgs.tsv`, `iras/rc3.tsv` | VizieR J/AJ/126/1607/table1 and VII/155/rc3 |
| `iras/jy12.csv`, `iras/fsc_faint.csv` | IRSA: IRAS 1.2 Jy survey and Faint Source Catalog (0.3 < F60 < 0.6 Jy) |

Order: `response.py`, `fluxes.py`, `hf_fluxes.py`, `training.py shape`, `training.py <map> <bright|faint>`, `controls.py <map>`,
`analysis.py <forecast|rehearse|unblind> <map>`, `dhawan.py <rehearse|unblind> <map>`, `hi_check.py`, `independent_check.py`.
Maps are `sfd`, `csfd`, `p13tau`, `p13xgal` and `gnilc`. Each command takes about a minute.
