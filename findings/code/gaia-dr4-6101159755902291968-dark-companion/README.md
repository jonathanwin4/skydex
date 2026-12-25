# Reproduce

Needs Python 3 with numpy and scipy. Inputs are public ESA Gaia DR4 DataLink files (no login):

```
mkdir -p in && cd in
for P in EPOCH_ASTROMETRY EPOCH_PARAMETERS_RVS_SINGLE; do
  curl -G https://gea.esac.esa.int/data-server/data --data-urlencode "ID=Gaia DR4 6101159755902291968" \
    -d RETRIEVAL_TYPE=$P -d "RELEASE=Gaia+DR4" -d DATA_STRUCTURE=DATAMODEL_STANDARD -d FORMAT=csv \
    -d USE_ZIP_ALWAYS=true -o $P.zip
  unzip -p $P.zip "*$P*.csv" > $P.csv
done
cd .. && python3 analyze.py in
```

`analyze.py` writes `results.json`, the source of every refit number in the entry. `orbit.py` filters
the CCD data following ESA's NSS conventions and fits orbits; `rv.py` compares RVs with the astrometric orbit.
Impostor tests use the 3-sigma-low mass function: `one_MS_star` and `equal_MS_pair` give the smallest ratio of
mass needed to mass available (above 1 = excluded); `WD_plus_dwarf` gives the dark mass needed beside each dwarf.
