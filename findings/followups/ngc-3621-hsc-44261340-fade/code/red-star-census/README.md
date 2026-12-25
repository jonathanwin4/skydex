# Red-star census of NGC 3621

`python3 check.py` recounts the census and averages the 1994–95 measurements from the two tables. It needs only the Python standard library.

## Tables

- `census.csv`: 2,161 red stars (V−I > 1.8 AB, 0.8–8 μJy in F814W in 2003) plus HSC 81318511 (`in_sample` = 0). `rejected_as` is filled only for stars that seemed to fade by more than 1 mag. `moved` means a star of similar brightness appeared nearby in the later image. `artefact` means a diffraction spike, saturated star or blend, judged by eye.
- `second_star.csv`: HSC 81318511 in each image. Two 1994–95 F814W frames did not calibrate and are marked unused.

The fade "at least" value uses the later flux plus three times its uncertainty.

## Method

1. Detect stars in the drizzled ACS F814W images from 3 February 2003 (GO 9492). Measure F814W and F555W in 0.1″ apertures.
2. Align each later F814W image to 2003 (about 0.005″ rms), measure at the 2003 positions and scale to the 2003 fluxes using steady stars.
3. Remove stars that moved, using a search within 2.6″ for a new source of similar brightness.
4. For HSC 81318511, align the 1994–95 WFPC2 images (GO 5397) the same way. The uncertainty is the scatter of steady stars of similar brightness.

## Checks

- Steady stars that the motion test wrongly calls moved: 18% at 0.8–2 μJy, 5% at 2–4 μJy, 3% above 4 μJy.
- HSC 81318511 has no moving counterpart: no new source of similar brightness within 25″ appears in both December 2023 visits.
- Artificial 0.78 μJy stars added to the 2004 red images came back at 0.75 ± 0.16 μJy. Artificial 2.5, 3.9 and 6 μJy stars in the Gemini stack came back at 2.64, 3.70 and 5.82 μJy.

## Scripts

Run from one working folder, with NumPy, SciPy, Astropy, Photutils and Matplotlib. They are the analysis scripts as used, not a packaged pipeline, and they download several GB.

- Census: `hbase.py`, `hlate.py`, `hana.py`, `hmove2.py`, `hstat.py`, `hcount.py`, `hfig.py`, `export.py`
- HSC 81318511: `s2find.py`, `s2get.py`, `s2wf.py`, `s2night.py`, `s2col.py`, `s2pm.py`, `s2pm2.py`, `s2mphot.py`, `s2f560.py`, `s2fig.py`
- Red light, 2004 and 2008: `emmi_get.py`, `emmi_get2.py`, `emmi_prep.py`, `wfi_flat.py`, `wfi_prep.py`, `scene.py`, `r2.py`, `r3.py`, `r4.py`
- Gemini Kₛ: `f2_get.py`, `f2_red.py`, `k1.py`, `k2.py`, `k3.py`
