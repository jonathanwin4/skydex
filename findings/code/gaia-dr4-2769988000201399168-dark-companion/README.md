# Reproduce

Needs Python 3 with numpy and scipy. Input is the public Gaia DR4 epoch astrometry for one star (no login):

```
mkdir -p in && cd in
curl -G https://gea.esac.esa.int/data-server/data --data-urlencode "ID=Gaia DR4 2769988000201399168" \
  -d RETRIEVAL_TYPE=EPOCH_ASTROMETRY -d "RELEASE=Gaia+DR4" -d DATA_STRUCTURE=DATAMODEL_STANDARD \
  -d FORMAT=csv -d USE_ZIP_ALWAYS=true -o e.zip
unzip -p e.zip "*EPOCH_ASTROMETRY*.csv" > EPOCH_ASTROMETRY.csv
cd .. && python3 analyze.py in && python3 photometry.py
```

We read the same rows from Gaia@AIP's Data Delivery Service, because ESA's per-source service was dropping connections.
For a control star, Gaia DR4 4557113343632888704, the filtered data from the two archives were identical.

- `analyze.py` writes `results.json`: mass floors, split tests, ordinary-companion tests and the orbit posterior (about 3 minutes).
- `photometry.py` writes `photometry.json`: GALEX depth and the SDSS u-g comparison. SkyServer was unreachable on the last run,
  so the twin-star values are recorded from the same query earlier that day, as the file notes.
- White dwarf temperature limits use a blackbody at 2315 A, not model atmospheres. Treat them as rough.
