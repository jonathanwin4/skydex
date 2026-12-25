#!/bin/bash
# Public TESS pixels (TESScut) and archive light curves. Run from an empty working folder. Only the sectors used here.
mkdir -p cuts
get(){ [ -s cuts/$1_s$4.zip ] || curl -sL -m 280 -o cuts/$1_s$4.zip "https://mast.stsci.edu/tesscut/api/v0.1/astrocut?ra=$2&dec=$3&y=15&x=15&sector=$4"; }
for s in 8 9 35 36 62 89 110; do get 447960604 136.071663 -42.974138 $s; done
for s in 6 33 87; do get 282901810 103.746539 -4.147602 $s; done
# archive light curves used by "injection_and_archive_checks.py prod"
mkdir -p hlsp; h(){ curl -sL -m 100 "https://mast.stsci.edu/api/v0.1/Download/file?uri=mast:HLSP/$1" -o hlsp/$2; }; p=0000/0004/4796/0604
h qlp/s0008/$p/hlsp_qlp_tess_ffi_s0008-0000000447960604_tess_v01_llc.fits qlp8
h qlp/s0036/$p/hlsp_qlp_tess_ffi_s0036-0000000447960604_tess_v01_llc.fits qlp36
h tglc/s0008/cam3-ccd1/0054/2803/3927/0179/hlsp_tglc_tess_ffi_gaiaid-5428033927017968512-s0008-cam3-ccd1_tess_v1_llc.fits tglc8
h tars/sec_8_cam_3_ccd_1/hlsp_tars_tess_ffi_s0008-0000000447960604_tess_v01_lc.fits tars8
h tars/sec_36_cam_3_ccd_2/hlsp_tars_tess_ffi_s0036-0000000447960604_tess_v01_lc.fits tars36
h gsfc-eleanor-lite/s0008/$p/hlsp_gsfc-eleanor-lite_tess_ffi_s0008-0000000447960604_tess_v1.0_lc.fits el8
