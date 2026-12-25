# V2162 Cygni: files behind the entry

`python3 verify.py` recomputes every quoted number from these tables and compares it with `results.json` (standard library, a few seconds).

| File | Content |
|---|---|
| `nsns_rings.csv` | Median brightness in rings around the star, whole ring and eight 45-degree sectors: [O III] 5007, H-alpha, [S II], in rayleighs as published |
| `centre_resamples.csv` | Centre of the glow (first row) and 400 block resamples, arcmin from the star |
| `b_star_controls.csv` | The same rings around V2162 Cyg (first row) and 70 B stars of similar brightness |
| `lamost_fibres.csv` | Line fluxes of 761 LAMOST spectra, in the survey's units, with the NSNS brightness at each position |
| `lamost_test_positions.csv` | Two sets of 20 random positions plus V2162 Cyg |
| `lamost_stack.csv` | Mean LAMOST spectra inside 9 arcmin and 14 to 35 arcmin away, stars removed |
| `sdssv_fibres.csv` | [O III], H-alpha and [N II] 6585 in 190 SDSS-V BOSS spectra of 139 positions, in rayleighs, with the NSNS H-alpha brightness there |
| `star_photometry.csv`, `star_models.csv` | Ultraviolet and UBV brightness of the star, and model atmospheres seen through the best-fitting dust |
| `sulphur_hydrogen.csv` | [S II] and H-alpha by region |
| `results.json`, `searches.json` | The quoted numbers; catalogue and literature searches |

## Pictures and licences
No NSNS picture or pixel map is included. NSNS pictures are under CC BY-NC-SA 4.0, Skydex content is under CC BY 4.0, so the figure is drawn from our own measurements. The pictures can be seen at https://simg.de/nebulae3/dr0_2/ (Northern Sky Narrowband Survey, S. Ziegenbalg).

These public photographs of the Clamshell Nebula (Sh2-119) show the glow at their edge. All rights are reserved by the photographers, so they are linked, not copied:

- Jan Scheers, 2022-08-16: https://app.astrobin.com/i/qbifkv
- Reggie Jones, 2024-06-13: https://app.astrobin.com/i/bt8hbx
- Brian Diaz, 2025-10-09: https://app.astrobin.com/i/9res3b
- Jack OnJazz, 2026-05-23: https://app.astrobin.com/i/0765gz
- Rafał Szwejkowski, 2026-10-05: https://app.astrobin.com/i/wsnb0p

## NSNS
- Data release 0.2, linear files, brightness scale good to about 30% by the survey's own statement. Stars are already removed by the survey; the inner 1.25 arcmin around V2162 Cyg is not used.
- Values are quoted as published. The files hold faint [O III] and [S II] light against a floor near -0.92 rayleighs, which squeezes low values. The outer glow and the total are therefore lower limits. Undoing the squeeze with a simple curve gives 6.2 instead of 5.3 rayleighs at 2 to 3 arcmin and a half-brightness radius of 4.2 instead of 3.3 arcmin.
- Centre: exponential disc fitted to 45 arcsec cells, blue star masked. Centroids inside 6, 9 and 12 arcmin lie 0.3 to 0.6 arcmin from V2162 Cyg and 2.0 to 2.1 from the blue star.
- Two control stars are brighter in the 2 to 3 arcmin ring, HD 48691 and HD 190001. Both lie inside wider glowing regions.
- Inside about 4.5 arcmin the glow is stretched along position angle 122 to 125 degrees, like the infrared dust cloud (129 degrees).

## LAMOST
- DR12 v2.0 low resolution, one night (2014 October 18), spectrographs 11 and 16, a 90-minute and a 30-minute plate. The fibres sit on other stars; the line comes from gas in the same direction.
- `simple`: cubic continuum. `star_model`: mean plus 12 principal components of the stars farther than 9 arcmin. `lookalike`: mean of the 25 most similar spectra beyond 14 arcmin.
- Test: mean of the fibres near a position minus the mean 14 to 35 arcmin away on the same plates and spectrographs. Inside 5 arcmin V2162 Cyg has 4.4 sigma (simple) and 3.6 (star model), the best random position 2.1 and 2.5. Inside 9 arcmin it has 5.5 and 5.8; the best random positions, 4.2 and 3.5, lie at the edge of Sh2-119, where NSNS also shows oxygen.
- Without subtracting an outer ring, on the 90-minute plate alone, 0.3% of random positions do as well inside 5 arcmin and about 3% inside 9.
- **The two plates differ.** Inside 5 arcmin the 90-minute plate gives 246 +- 33 units, the 30-minute plate 54 +- 44. Nitrogen light from the surrounding nebula shows the short plate to be 0.56 (spectrograph 16) to 0.68 (both) times as sensitive to diffuse light, so 140 to 170 were expected.
- The partner line at 4959 has 0.19 of the strength of 5007 in the mean spectrum (0.34 expected), with an error of about 0.06.
- One factor puts LAMOST on the NSNS scale in the figure: 47 units per rayleigh, from the hydrogen line on spectrograph 16. The innermost point is one fibre 0.8 arcmin from the bright star.

## SDSS-V
One fibre 4.4 arcmin from the star (MJD 60532) shows 7.0 +- 1.4 rayleighs at 5007 (5.1 sigma) and 4.9 +- 1.4 at 4959. NSNS has 2.2 there as published. The nearest other fibre, 3.8 arcmin away on the other side, shows nothing (0.4 +- 2.3). No spectrum beyond 14 arcmin reaches 4 sigma. This is support from a single fibre, not a separate confirmation.

These spectra are calibrated for point sources, so their scale for diffuse light is uncertain by a factor of 2 to 3. That night the star fibres read the H-alpha light of the surrounding nebula 2.9 +- 0.5 times as bright as NSNS does, and its [N II] light 2.4 times as bright as the sky fibres do. Divided by these factors, the 7.0 rayleighs become 2.4 to 2.9.

## The star and the light it gives
- Ultraviolet: TD1 (VizieR II/59B) and ANS (II/97); UBV: II/168. Models: TLUSTY, extinction law of Cardelli et al. 1989. Models from 15,000 to 35,000 K. Chi-square for 12 bands: 30.8 at 17,000 K, 25.4 at 18,000 K, 23.2 at 19,000 K (the best), 23.4 at 20,000 K, 25.3 at 21,000 K, 28.6 at 22,000 K, 44.5 at 25,000 K, 90.7 at 32,500 K. The errors (5 to 6%) are too small even for the best model; widened until it fits, 25,000 K lies 2.9 sigma from it. A single temperature is a simplification for a spinning star with a disk, so the entry quotes only the limit, 25,000 K or cooler.
- Photons needed: only what replaces radiative recombination of O++ (Badnell 2006), for the [O III] light inside 12 arcmin as published, without dust correction and without the light that hydrogen and helium take. The true need is larger. For gas at 15,000 K the logarithm is 41.3 per second, at 10,000 K 41.8.
- Photons above 35 eV from the model star, logarithm per second: 36.3 at 19,000 K, 38.0 at 22,000 K, 39.7 at 25,000 K, 41.5 at 28,000 K, 43.1 at 32,500 K. Above roughly 28,000 K the visible star could therefore light the oxygen itself.
- Gaia DR4 lists 33,281 K (formal range 33,155 to 33,393, extinction 1.01 mag). It uses Gaia's visible-light spectrum and parallax only, where a hotter star behind more dust looks nearly the same. Gaia's A-star models give 19,992 K for the same star, but that value sits at the 20,000 K end of those models and Gaia rates its fit as worse, so it decides nothing.
- The star spins at about 320 km/s (v sin i, Klement et al. 2024), so its poles are hotter than the average. A rotating star (Espinosa Lara & Rieutord 2011; 10 solar masses, mean radius 4.6 solar radii) with a mean of 25,000 K emits more light above 35 eV: at 375, 489, 541 and 580 km/s at the equator (60, 80, 90 and 98% of the orbital speed there) it is 38, 13, 8 and 5 times too faint, for gas at 15,000 K and no dust. The same star without spin is 98 times too faint; the 44 quoted for one even temperature uses the lower gravity of the best-fitting models, which is kinder to the star. Masses of 7 to 12 solar masses change the last two numbers by less than 1. With a mean of 22,000 K and 541 km/s it is about 475 times too faint. Hot poles narrow the gap but do not close it.

## A hidden companion
A sphere of uniform gas lit by the visible star plus a hidden star reproduces the ring brightness for hidden stars of about 38,000 K or hotter and fails at 35,000 K. The gas temperature had to be fixed by hand and the model has neither the bar nor the sulphur rim, so this number depends on the model and is not a measurement. It is not recomputed by `verify.py`.

## Other possible sources
- **Blue star Gaia DR4 1970974274701893760**, G = 16.3, 2.4 arcmin south-south-west: 1,979 (+107, -97) pc, more than twice as far as V2162 Cyg; colours fit 22,000 to 30,000 K. No spectrum of it was found.
- **68 Cyg** (O7.5), 2.0 degrees west: may light part of the surrounding hydrogen, but gives no peak at V2162 Cyg.
- **Shock:** [S II]/H-alpha is 0.42 on the eastern rim and 0.54 in its sulphur-bright part, against 0.23 in the glow.
- **Faded lamp:** thin gas stays ionised for a long time after its source has faded, so an old planetary nebula could look like this. The data here cannot rule it out.

## Credit
Northern Sky Narrowband Survey (S. Ziegenbalg, CC BY-NC-SA 4.0). LAMOST (National Astronomical Observatories, Chinese Academy of Sciences). SDSS-V. ESA/Gaia/DPAC. TD1 and ANS catalogues and UBV means through VizieR (CDS).
