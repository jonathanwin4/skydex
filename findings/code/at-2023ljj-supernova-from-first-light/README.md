# AT 2023ljj: what each file is

Times: BTJD = barycentric Julian date minus 2,457,000 (15.0 June 2023 = 3110.5). ATLAS times are UTC at mid-exposure (MJD).
TESS brightness: electrons per second; magnitude = 20.51 - 2.5 log10(flux), about 0.1 mag uncertain as a whole.

| File | Content |
|---|---|
| tess_halfday.csv | TESS sector 66 in half days: flux, error, magnitude, brightest of 181 empty places, stray light, and nine other ways to take off the background |
| tess_2hour.csv | the same light curve in two-hour steps |
| empty_places.csv | the same measurement at 181 places without a source: gives the errors and how they hang together in time |
| tess_sector67.csv | the fading in sector 67 |
| atlas_exposures.csv, atlas_nights.csv | ATLAS brightness, single exposures and nightly means (microjansky, AB) |
| bump_test.csv | how often a planted early bump was found (5 % false alarms) |
| template_fits.csv | fits of 69 supernova templates: all data, without the level part, and up to 11 July |
| template_curves.csv | the normal Type Ia curves in the figure |
| results.json, searches.json | quoted numbers; log of the searches |
| verify.py | recomputes the quoted numbers (standard library) |
| extract_tess.py, extract_tess67.py, extract_atlas.py | from the public images to the tables |
| first_light.py, fit_types.py, make_figure.py | first light and bump test; type; figure |

## Limits
- Stray light from BTJD 3104.7 to 3111.9 makes the errors about three times larger just when the light starts. The place of the supernova lies on its galaxy, so 0.4 e-/s are added to every error for structure the empty places do not have.
- First light rests on the usual steepness of Type Ia rises (exponent 1.93 +/- 0.57, arXiv:2307.11815). That paper measured it with a rise that bends over towards the peak. A straight power law gives BTJD 3106.9 (+1.2, -1.3), the bent one 3107.8 (+0.7, -0.7); the quoted 3107.5 (+0.9, -1.2) is the mean of both. In quiet sky the range would have been about +/- 0.5 days.
- The stray light came back on 24 June, so the days around the peak are less certain than the rise (day of the peak: +/- 0.4 days).
- Sector 67 has no image without the supernova from the same pointing. Its zero level is uncertain by 12 e-/s, a fifth of the peak; `flux_joined_e_s` is shifted so that it joins sector 66. The fall, the level part and their dates do not depend on this. From 11 to 15 July stray light spoils the sector.
- ATLAS cyan: the three nights before the supernova average -17 +/- 4 microjansky instead of zero, so the later difference fluxes in cyan are probably too low by about that much (0.04 mag in mid-July, a third of the light in mid-September). ATLAS magnitudes as a whole are uncertain by about 0.05 mag.
- Type: only the shape of the light curves is compared, with one template each for the normal, 1991T-like and 1991bg-like kinds of Type Ia. Rarer kinds (such as 2002cx-like) were not tested.
