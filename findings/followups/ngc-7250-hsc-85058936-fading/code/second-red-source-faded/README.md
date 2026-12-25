# HSC 66221429: code and tables

Quick check, standard library only: `python3 check.py` rebuilds the quoted numbers from `photometry.csv` and `field_control.csv`.

Full run, from this folder, with numpy, scipy, astropy and pandas:

1. `while read p n h; do python3 fetch.py $p $n $h; done < products.txt` reads cutouts of the public Hubble products into `dl/`.
2. `python3 source_photometry.py i1 i2 i3 a23 a24 a25 a26` measures the source. The `w` names are F350LP and the `v` names F555W.
3. Save the HSC v3 table as `hsc.csv`:
   `curl -G https://catalogs.mast.stsci.edu/api/v0.1/hsc/v3/summary/magaper2.csv -d ra=334.5785 -d dec=40.5520 -d radius=0.03 -d pagesize=50000 -o hsc.csv`
4. `python3 field_control.py` measures the comparison sources (about one minute).

Fluxes use nominal aperture corrections (0.78 for WFC3/UVIS, 0.82 for ACS/WFC) and could be off by about 15%. The 2023/2013 ratios are scaled to the field median in each image.
