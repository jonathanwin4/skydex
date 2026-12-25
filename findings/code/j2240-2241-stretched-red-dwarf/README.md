# 2MASS J22400676+2241074: data, method and limits

`verify.py` (standard library, a few seconds) recomputes the quoted numbers from the tables here and writes `season_phase.csv`. `verify.py --blind` also repeats the blind search in the WISE data (a minute). `stretch_model.py` needs numpy.

## Tables

| File | Content |
|---|---|
| `light_curves.csv` | ZTF g, r and i (six series, 4,843 points, May 2018 to October 2025) and WISE 3.4 and 4.6 µm (W1, W2; 643 points, June 2010 to June 2024). `level` is the median of the ZTF series or of the WISE visit of about a day; the fits use the difference |
| `season_phase.csv` | Size and top of the once-per-lap wave per season, written by `verify.py` |
| `wise_comparison_stars.csv` | The same WISE data for nine stars of similar brightness at 3.4 µm within 9 arcmin |
| `ztf_comparison_stars.csv` | The same fit for the ten stars within one arcminute that have a ZTF series of 400 or more points (results only) |
| `colours.csv`, `ordinary_red_dwarfs.csv` | Brightness from the ultraviolet to 12 µm, and the colours of ordinary red dwarfs with the same r-i |
| `searches.json` | Log of the catalogue and literature searches |

## Method

- Times are MJD in TDB at the barycentre of the solar system, for the middle of the exposure. The SNAD database already gives ZTF times at the Sun (UTC; the same as `hjd` at IRSA), so only the change to TDB and from the Sun to the barycentre was applied. The WISE times are those of the frames at the spacecraft and got the full correction. Orbit 0.14763802 ± 0.00000008 d from ZTF g, r, i and WISE 3.4 µm together (ZTF alone 0.14763806 ± 0.00000008, 3.4 µm alone 0.14763769 ± 0.00000020), a top of the double hump at 58500.01870.
- **Fit.** Every band by itself, in percent of the light: a constant, a double hump at exactly twice the orbital frequency, and one wave per lap at the orbital frequency plus df. The errors of the points are scaled up so that the scatter fits (by 1.1 to 1.6).
- **Blind search,** 1 to 30 cycles per day, one sine wave: ZTF r and i peak at 13.5466 per day (the double hump), ZTF g at 6.7736, WISE 3.4 µm at 6.7736 (both the once-per-lap wave). None of 40 shuffled sets in g and r and of 200 in i and WISE comes near (WISE: power 0.167, best shuffle 0.105). At 4.6 µm the strongest peak is a wrong one, at 13.79.
- **Double hump at 3.4 µm:** with the orbit known, none of 20,000 sets shuffled within the visits reaches its height. Its top comes 0.032 ± 0.015 laps (7 ± 3 minutes) after that in ZTF r, a difference of about 2 standard errors. The hump at 0.5 laps is lower than the one at 0 by 3.2 ± 1.3% of the light; in ZTF r the two are equal (0.1 ± 0.4%). In the folded points the hump at 0.5 laps is barely visible. At the times of the red humps the double hump at 3.4 µm is 3.3 ± 0.7% high.
- **Second wave:** df = (2.6 ± 0.15) x 10^-4 laps per day in ZTF g and r (g alone 2.7 ± 0.25, r alone 2.5 ± 0.2), (3.2 ± 0.1) x 10^-4 in WISE. A wave locked to the orbit fits worse by 216 and 81 in chi square. One common rate for both surveys fits worse by 12 in chi square; for the years since 2018 alone, where WISE gives (4.0 ± 0.3) x 10^-4, by 17. So this is not one strictly steady clock. In ZTF i the wave is weak (0.8%; 1.0% if fitted in step) and stays in step with the orbit; a part that slides like g and r is 0.2 ± 0.2%.
- **Is it only a wave in step whose size changes?** No. With a free size in every season but a fixed place on the orbit, the fit is worse than with one steady slide and a fixed size, although it has six more free numbers in g and r and five more in WISE 3.4 µm: by 13 in chi square in g, 79 in r and 38 at 3.4 µm. In g a smaller part that stays in step (4.0 ± 0.7%) comes on top of the sliding wave; we do not interpret it.
- **Blue-green against 3.4 µm:** the top at 3.4 µm comes 0.46 ± 0.06 laps after the blue-green one in 2018-19, 0.58 ± 0.03 in 2020, 0.41 ± 0.05 in 2021-22 and 0.32 ± 0.04 in 2023-24.
- **The double hump keeps time:** in ZTF r its top stays within 0.007 laps of the orbit in each season from 2020 to 2023 (errors 0.004 to 0.008). The thin first season, 2018, is off by 0.027 ± 0.013.
- **The size of the wave changes:** in g it was 14.4 ± 1.4% in 2021 and 2.6 ± 2.2% in 2024. In r it changed less: 3.0 ± 0.4 and 2.6 ± 0.6%.

## Why 3.54 and not 1.77 hours

The second wave lies within 0.005% of half the frequency of the double hump, which would be a strange accident if the double hump were the whole orbit. And the star, about 0.24 Sun radii, would not fit into a 1.77-hour orbit: its room there is 0.20. Gaia DR4 lists 13.546646 per day as strongest frequency (`vari_classifier_feature`), which is half of 0.1476380 d, exactly the orbit found here, the label solar-like with 93% (15% for a stretched star, both from `vari_classifier_result`, whose numbers are not shares of one whole), and a rotation period of 0.63 d (`vari_rotation_modulation`), which neither ZTF nor WISE shows. The same Gaia table of features gives 0.048 ± 0.002 mag for the double hump and 0.010 ± 0.002 mag for one wave per 3.54 hours.

## The star

- Gaia DR4 parallax 4.022 ± 0.107 mas (plus 0.045 for the listed bias): 246 ± 6 pc, about 800 light-years. Clean position fit (RUWE 0.98).
- Brightness at 2.2 µm (2MASS) and the relations of Mann et al. 2015 (ApJ 804, 64) and 2019 (ApJ 871, 63): 0.21 ± 0.01 Sun masses, 0.24 ± 0.01 Sun radii (error of the brightness only).
- Beside a companion of 0.6 Sun masses its Roche lobe has a radius of 0.32: 75% filled. The 4.1% of ZTF i fit 74 to 80%, the 5.0% of ZTF r 78 to 85%. For the latter the star must be about 4 to 14% larger than standard (78 to 85% filled) if seen 60 to 90 degrees from pole-on, more at lower tilt (`stretch_model.py`). Red dwarfs in close pairs are often somewhat larger than standard. Limb and gravity darkening are assumed values.

## Rival readings

- **One spotted, fast-spinning star.** A dark spot 400 K cooler loses about two thirds of its contrast between red light and 3.4 µm, so 5.0% in red would become about 1.8%; measured is 3.7 ± 0.7%, or 3.3 ± 0.7% at the times of the red humps: 2 to 3 standard errors more, so the infrared alone does not rule spots out. A stretched star should show about 70 to 75% of the red humps at 3.4 µm (`stretch_model.py` with weaker limb darkening, 0.2 to 0.3, and weaker gravity darkening, 0.12 to 0.14; assumed values); measured is 74 ± 14%. The stronger argument is the red light: the two humps are equal and kept their timing over seven years in ZTF, so spots would have to be two equal patches on opposite sides that never drift. Dark spots cannot make a once-per-lap wave that is 9% in g, 3% in r, 1% in i and again 5 to 6% at 3.4 µm, in opposite sense.
- **Two red dwarfs sharing the light.** Each would have about 0.15 Sun masses and fill 60% of its room; humps at most 1.6%, or 1.3% without eclipses. A pair large enough to touch at 3.54 hours (about 0.41 Sun masses each) would be about eight times brighter. A lower tilt makes the humps smaller still. A single red dwarf plus a much fainter one or a brown dwarf would need the main star to be 25% or more too large and an edge-on view, with eclipses that are not seen.
- **A white dwarf that lights up one side.** Such a glow stays in step with the orbit; this one slides. The extra near-ultraviolet light limits a 0.6-Sun white dwarf to below about 8,000 K (glowing-sphere estimate). The red star could catch at most about 0.8 x 10^-5 of the Sun's light from it, while the swing in the g band alone is about 2 x 10^-5.
- **Starspots that drift around the red star, for the second wave.** Known from many close pairs, and a changing size and an uneven pace would suit them. One patch would brighten or dim all colours together, but here blue-green and 3.4 µm swing in roughly opposite ways. A dark patch (2,800 K on a star of 3,200 K, glowing-surface estimate) that makes 5.5% at 3.4 µm would make about 16% in red light, against 2.6% measured, and that in the opposite sense. A hot active patch could make the waves in g and r (ratio 3.5; a patch of 8,000 K gives about 4), but not the one at 3.4 and 4.6 µm. So spots alone do not explain the second wave; a hot patch together with another source of infrared light is not excluded.
- **A magnetic white dwarf turning almost in step.** Fits a wave that slides, the blue light (the ratio of the swings in g and r is that of a glow of about 8,000 K or hotter), the opposite sense in the infrared and at least part of the infrared excess. The different rates in ZTF and WISE do not follow from it by themselves; the glowing places would have to wander. Not proven: no polarisation, no spectrum, no X-rays.
- **A neutron star** would stretch the star as well. No Fermi source of the 4FGL catalogue lies within 15 arcmin.

## Ultraviolet and infrared light

- SDSS u in two scans: 21.69 ± 0.15 and 21.89 ± 0.19, 3.3 times the light of ordinary red dwarfs of the same r-i (228 MoVeRS stars within 5 degrees).
- GALEX near-ultraviolet: 23.0 ± 0.3 AB from three images added at the star's position (3.6 standard errors; singly 2.1, 1.6 and 2.6), all near the edge of the field. An active red dwarf alone could give as much, so the u light carries the argument. No far-ultraviolet detection. No Swift observation is listed.
- 4.6 µm: 1.4 times ordinary; 12 µm: 8 times, from one AllWISE value of 5.8 standard errors. The unWISE positions at 3.4 and 4.6 µm agree with the star within 0.1 arcsec. At 12 µm the centre of the light lies 2.4 arcsec from the star (expected error about 0.5 to 1), and SDSS shows a galaxy of r = 22 at 7 arcsec, which may add light.
- 4.6 µm by itself: 13.71 ± 0.02 mag in 2014-17, 13.44 ± 0.02 in 2019-21, 13.60 ± 0.03 in 2022-24. The largest change of a comparison star between the first two is 0.06.

## Limits

- No spectrum: neither the star's velocity nor the companion's kind or mass is measured.
- No pointed X-ray observation (XMM-Newton, Chandra, Swift) is listed, the ROSAT survey has no source, and the public half of the eROSITA sky does not cover this position.
- WISE takes about 13 points per visit, so single visits do not show the waves; they appear only in the sum.
