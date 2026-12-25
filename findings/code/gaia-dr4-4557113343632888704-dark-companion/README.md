# Reproduce

Needs Python 3 with numpy and scipy. Input is the public ESA Gaia DR4 epoch astrometry (no login):

```
mkdir -p in && cd in
curl -G https://gea.esac.esa.int/data-server/data --data-urlencode "ID=Gaia DR4 4557113343632888704" \
  -d RETRIEVAL_TYPE=EPOCH_ASTROMETRY -d "RELEASE=Gaia+DR4" -d DATA_STRUCTURE=DATAMODEL_STANDARD \
  -d FORMAT=csv -d USE_ZIP_ALWAYS=true -o e.zip
unzip -p e.zip "*EPOCH_ASTROMETRY*.csv" > EPOCH_ASTROMETRY.csv
cd .. && python3 analyze.py in
```

The same rows are in ESA's bulk `EpochAstrometryGoldenSample` files, which is where we read them.
`analyze.py` writes `results.json`. `floor()` explores orbits with P < 300 yr and e < 0.99 by MCMC and takes the lightest
dark companion within delta chi2 = 1, 4 and 9. `ordinary_companions` gives the smallest ratio of mass needed to mass
available for one star or a pair, at the 3-sigma-low mass function: above 1 means excluded.
