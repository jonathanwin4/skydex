# Radio, Subaru and outburst checks of HSC 85058936

`python3 verify.py` recomputes the results from the attached tables. It needs numpy.

The VLASS code is shared with the companion follow-up on NGC 3621, in `findings/followups/ngc-3621-hsc-44261340-fade/code/vlass-radio-alma-co-and-2008-limits/`. Its `measure.py` repeats the radio measurement for both galaxies, and its README gives the method. `python3 figure.py cutouts` draws the figure and imports that code.

## Subaru/FOCAS

`focas_edges.csv` lists the fits to the R and I preview images. Each chip was fitted on its own, with a linear transformation from Pan-STARRS1 positions to preview pixels. The last three columns are distances outside the chip edge in arcseconds. The range for the right chip comes from repeating the fit with only the stars near the gap.

## Outburst limits

- `ps1_limits.csv` has one row per Pan-STARRS1 warp. `masked` means the target pixels are unusable. `zp_minus_header` compares star-based and header zero points, and `n_zp_stars` is 0 where only the header value was available.
- `lco_limits.csv` has one row per LCOGT frame. Zero points come from 17 to 22 Pan-STARRS1 stars.
- In both, the bright star's radial profile is removed, and `snr` compares the target with other positions at the same distance from the star. `mag_90pct_injection_recovery` is the faintest fake star recovered above 3σ in at least 90% of trials. The fakes were stepped by 0.25 mag.
- The two frames with S/N above 20, from 16 June 2014, are a diffraction spike and are left out of the limits.
- Absolute magnitudes use μ = 31.48 and Milky Way E(B−V) = 0.153.

The image measurements for these two tables used frames from the public [Pan-STARRS1](https://ps1images.stsci.edu/) and [LCOGT](https://archive.lco.global/) archives. The LCOGT file names are in the table.
