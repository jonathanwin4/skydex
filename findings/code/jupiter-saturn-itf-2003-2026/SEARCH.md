# How four candidate satellite orbits emerged from the Isolated Tracklet File

*Anton Sibilev · Search and analysis, 20–22 December 2026*

Eight positions from four nights gave me a remarkably good fit for J-B6419F. The root mean square (RMS) residual was just 0.103″. I took that orbit and asked where the object should have been at the times of the other eight ITF observations I eventually linked to it. The prediction missed by nearly 48″ RMS. A second orbit with a slightly poorer fit to its own eight positions predicted the rest about nine times better.

That is the difficulty of linking short arcs. Several orbits can describe what a telescope saw over a few nights. Years later they put the object in different places. An old image taken years **before** those nights can help decide between them.

## Starting with the planet

A tracklet is a short series of timed positions of a moving source. Two positions can tell us which way a point moved among the stars. They usually tell us very little about its distance or its speed along the line of sight. For a possible satellite there is a useful starting point. We know where the planet was, how fast it moved and where the telescope was when the shutter opened.

I screened the moving fields around Jupiter, Saturn, Uranus and Neptune using a snapshot of the Minor Planet Center’s Isolated Tracklet File (ITF) and a separate set of comparison records that already had provisional designations. The observing dates in the wide selection ran from June 1996 to December 2026. I used the planet’s instantaneous Hill radius as a scale for the search. It depends on the planet’s distance from the Sun and the planet-to-Sun mass ratio. Its apparent size also changes with the observer’s distance from the planet.

The wide search covered roughly **two projected Hill radii**. I expanded the initial query to allow for the length and duration of each tracklet, then checked individual lines of sight with a 0.04° angular margin and an allowance for positional error. I kept the whole tracklet when a measurement qualified. For the closer search I calculated how far each ray from the observatory passed from the planet’s system barycentre. I retained groups whose closest approach in projection was at most 1.15 Hill radii. A distant asteroid can pass this test too.

| Planet | Wide selection | Within 1.15 | ITF groups within 1.15 | ITF matches | Matched ITF positions | Known moons represented |
|---|---:|---:|---:|---:|---:|---:|
| Jupiter | 66,067 | 21,886 | 21,283 | 148 | 515 | 38 |
| Saturn | 31,501 | 11,194 | 10,963 | 256 | 852 | 36 |
| Uranus | 13,777 | 4,568 | 4,399 | 59 | 169 | 4 |
| Neptune | 20,620 | 8,775 | 8,695 | 81 | 208 | 3 |
| **Total** | **131,965** | **46,423** | **45,340** | **544** | **1,744** | **81** |

The first two numerical columns include the designated comparisons. Each field counts a group once, so a group near two planets appears twice. The wide selection contains 129,587 distinct groups. The closer selection contains 45,940, of which **44,859** are distinct ITF tracklets. One of the tracklets in S-D9FEAB fell in both the Jupiter and Saturn fields.

## Recovering the known moons first

For each available JPL or MPC satellite solution, I compared the apparent directions at the actual station and times with the full tracklet. A close approach at the first exposure could be accidental. The change in the residual vector between the first and last exposures helped distinguish tracks crossing the same place at different speeds or angles.

I counted a match for a tracklet spanning at least 60 seconds if its radial RMS error was at most 1.5″, the largest error was at most 3″, and the residual vector changed by at most 3″ from start to finish. The next best **different** moon had to be farther away in RMS than both 10″ and five times the best RMS. Two solutions for one moon counted as one identity.

This recovered **544 distinct ITF tracklets consistent with 81 known moons**. For example, 75 matched Triton, 63 Hyperion, 35 Oberon and 15 Pasiphae. Two further groups matching Iapetus carried a provisional designation. They explain why the combined index gives 546 matches for the four planets. The [breakdown by moon](known-matches.csv) keeps the two sources separate.

I set these associations aside in the search for unknown objects and used known tracks to test the orbit search. These are local comparisons. The MPC records retain their original identities. An old ephemeris can be inaccurate, an object can be absent from a catalogue, and another observer may already have linked some of the same tracks. I revisited all three possibilities before selecting cases for this report.

A separate check compared the index with 8,917,159 active ITF observations in the MPC replica. Only the selected fields went through the detailed search for new satellites. I also tested whether extra observations could improve predictions for known moons. For the 67 moons with suitable MPC inputs, 204 matched series entered that study. I compared orbits with and without additional data by leaving out whole nights. Twenty local solutions passed the checks, incorporating 254 extra positions, including one isolated measurement. Twelve of the twenty gained a longer observed arc. The official solutions remained available throughout.

## Testing motion before fitting an orbit

For each tracklet I projected the lines of sight onto a plane through the planet’s system barycentre and estimated the motion relative to the planet. Moving the object towards or away from us changes the transverse speed inferred from the same angular motion. It also changes the local escape speed. I tried 81 depths spanning one Hill radius on either side of the plane, plus the depth giving the lowest transverse speed within that range.

For the initial orbit search I required usable observer geometry, a baseline longer than a minute, scatter no larger than 1.8″ and a projected distance at most 1.06 Hill radii. I allowed for uncertainty in the angular rate. At some trial depth the excess of transverse speed over escape speed had to be below 4.5 times the estimated speed error. An unknown radial velocity can still make the true speed too high for a bound orbit.

Consider the two S-D9FEAB positions reported under `Sz145312` on 28 June 2020, nearly 58 minutes apart. In projection they passed within 1.068 Hill radii of Jupiter and 0.286 of Saturn. Even the most favourable depth for Jupiter left the measured transverse speed about 11 estimated errors above escape speed. Around Saturn there were plausible depths for a bound orbit. This was one way to decide which planet to try first.

The motion tests retained 2,463 tracks for Jupiter, 924 for Saturn, 129 for Uranus and 127 for Neptune, including controls. I concentrated the detailed linkage search on Jupiter and Saturn. A separate sample of 437 individual Rubin detections near Neptune contributed no starting orbits. I allowed isolated observations to extend a proposed orbit only after several measurements already supported it.

## Two ways across the gaps

**Three tracks in a season.** I looked for pairs whose relative positions and rates could be joined by a curved orbit over gaps of 0.55 to 130 days. For three tracks to enter this search, all three pairs had to be compatible. I tried several line-of-sight distances and compared the predicted curvature with the middle track. For unlabelled triples I also required each track to have a best known-moon RMS above 10″. I used approximate dynamics to decide which trials merited a full orbit fit.

Of 10,083 unlabelled triples, 574 reached the full solver and 247 yielded at least one viable orbit. Of 200 selected triples associated with known moons, 196 reached the solver and 177 yielded a viable orbit. Tracks recur in different triples. The controls show how many selected examples survived this particular search. They cannot measure completeness over the sky.

**Two nights in each of two seasons.** A third track was often missing. When only two nights were available, I tried a range of distances and radial velocities on the earlier arc and propagated to the later one. A fast approximation using the planet’s gravity and the Sun’s tidal acceleration ranked the starting states. I also allowed different observer labels to refer to the same object. One pass tested 13,305 combinations and sent 1,644 to the full solver. Later searches explored longer gaps, in some trials up to 25 years.

The difference between the two searches matters here. Five viable triples used only tracks now in MLJ03. **None** of the viable triples consisted entirely of the tracks now in J-B6419F, S-1567BD or S-D9FEAB. The second route recovered short arcs that could be joined across seasons. I kept alternative solutions when they shared observations, then tested how they predicted the observations outside each fit.

Across the searches I grouped solutions by the actual observations they used. The combined list contained 833 Jupiter sets and 504 Saturn sets before review. Many overlapped. I checked for previous linkages, compared alternative starts and gave weight to returns over multiple nights and seasons. I also considered whether archival images could test a prediction. MLJ03 already had archival evidence by the time I ranked the wider list. The four cases here are a selection from that work.

## What a full fit means

I fitted six components of a heliocentric state using PyRoOrb 0.9.4 with ASSIST and JPL DE440. I calculated the apparent direction from each observatory with light travel time, then evaluated the orbit relative to the planet’s system barycentre. The dynamical model included planetary perturbations and relativity. It treated each planet and its moons as one mass at their barycentre. Individual moons and asteroid perturbers were unresolved.

For the main review I required negative planet-relative orbital energy and a distance within the instantaneous Hill radius at the fit epoch, osculating periapsis above 0.0006 au, radial RMS below 0.85″ and no residual above 1.8″. Some starting searches imposed tighter limits. A bound state at one epoch cannot establish long-term stability.

For a fixed set of observations I fitted all of them without clipping. In the ITF search I used a 0.20″ uncertainty floor per coordinate and 0.35″ where no uncertainty was available. To limit the influence of a dense night I multiplied uncertainties by the square root of the number of points divided by three when a night had more than three points. The final [observation table](observations.csv) gives the inputs, including image measurement errors and the catalogue correction used for five early MLJ03 positions. All RMS values quoted here are unweighted radial errors on the sky.

## How the four cases grew

### J-B6419F · Five plausible starting orbits

The observations carry four labels. `K705622` comes from 2022, `j1c143a` and `j2c046c` from the same two nights in December 2024, and `j1152c8` from January 2026. Each contributes four positions. Here are five saved fits using only two labels at a time.

| Labels used in the fit | RMS on the eight fitted positions | RMS on the other eight positions |
|---|---:|---:|
| j2c046c + j1152c8 | 0.103″ | 47.751″ |
| j1c143a + j1152c8 | 0.124″ | 5.320″ |
| K705622 + j1c143a | 0.144″ | 14.471″ |
| K705622 + j2c046c | 0.148″ | 14.216″ |
| K705622 + j1152c8 | 0.183″ | 130.522″ |

The last column gives the radial RMS over all eight positions left out of each fit. The calculations use the saved partial orbits. I made this comparison after assembling the larger set. It illustrates how far a good short fit can drift when extrapolated. Rejecting every link that missed the next short arc by a few arcseconds would have lost promising combinations.

One orbit through all 16 ITF positions gave 0.163″ RMS. It predicted 17 additional positions in images from **2009 to 2018** with **0.236″ RMS**. All those images predate the earliest ITF observation in this linkage.

I first added five CFHT MegaCam measurements from 2011 and three Blanco DECam measurements from 2018. A fit with the ITF and those five CFHT positions predicted the three DECam positions to 0.154″ RMS. Reversing the test gave 0.262″ on the five CFHT points. I then included nine measurements from 2009 and 2010. The earlier 24-position solution predicted those nine to 0.191″ RMS. Background subtraction was less conclusive in these sequences, especially in 2009. The crosshairs in the four September 2009 images on SkyDex mark the ITF prediction. The accompanying plot shows observed minus calculated positions after each joint fit.

### MLJ03 · A second night on the same camera

One search path joined twelve positions from September 2021 and the 2025–26 season. Adding another four from 2021 and five from September 2011 gave the 21-position ITF orbit. In the NOIRLab Source Catalog I found a source 0.486″ from the original prediction on 12 April 2018. Could I find it on the next night too?

I retrieved both DECam exposures, 734569 and 734877. I built a point-spread model from field stars, included the predicted motion during each exposure and allowed the centre to move within three pixels per axis around the prediction. The catalogue position and the 12 April image centroid are two reductions of the same pixels. Only the image centroid entered the joint fit.

Over 23 hours and 25 minutes the measured displacement was 367.421″. The predicted displacement was 367.409″. The two displacement **vectors** differed by 0.028″, well below the uncertainties of the individual centroids. Varying the background, fitting window and source model gave differences of 0.035–0.095″. This is a consistency check on the motion.

I used the 23-position orbit to guide the deeper CFHT search. Five measurements in February 2003 and three in July 2010 extended the arc to 22.9 years. The fourth July frame showed little signal at the expected location and supplied no position. For the published comparison I went back to the ITF-only orbit and evaluated it on all ten archive measurements. Its 0.326″ RMS measures agreement with that orbit. The search itself was guided by earlier results.

### S-1567BD · Two measurements from one night

One fit joined ten positions from 2020 and 2023. Another joined nine from 2006 and 2007. Together with two positions labelled `S64576` they gave 21 ITF measurements. The ten-position orbit missed the other eleven by 11.26″ RMS. The nine-position orbit extrapolated in the opposite direction with an error of 1,373″ RMS. The joint ITF fit reached 0.329″.

I aligned 17 CFHT images from 17 August 2023 at the predicted motion. Alternating images gave two disjoint stacks of nine and eight exposures. I measured an offset independently in each stack. Both yielded a signal, but they share the same night and background. When I divided the sequence chronologically, 71 of 276 displaced control positions scored at least as highly as the late half. I kept that weak result visible and counted one additional night.

The ITF orbit predicts the two stack positions to 0.097″ RMS. Remove the entire 2023 season, including the ITF observations that bracket 17 August, and the prediction error for those eight positions rises to **3.701″ RMS**. This candidate has the clearest need for a new observing season.

### S-D9FEAB · One position from seventeen exposures

The initial eight-position orbit linked `Sz145312` in 2020 with `Sl246422` in 2023. Its predictions for four more positions from 2007 and 2021 missed by 7.54″ RMS. Fitting all twelve gave a trajectory to test on the archive.

On 18 September 2023 the forecast motion was 12.3″ in just over an hour. I measured one position on a stack of 17 CFHT images, at their effective observing time. The fitted centre lay about 0.32″ east and 0.09″ south of the prediction. A separate reduction using 2022 images for the background recovered a nearby peak. It reused the science images, so I counted the position once. I left the July 2019 peaks out because their strength depended on the background subtraction.

Both Saturn cases add dates from a facility already present in the ITF data. Independent observations from another telescope would be particularly valuable.

## What could still be wrong?

There are **70 original ITF positions in 34 tracklets** and **30 additional positions measured from 61 science exposures**. The two Jupiter cases use 27 individual archive frames. The two Saturn cases use 34 frames for three stack positions. The [membership table](membership.csv) identifies the exposures behind each position. Measurements of the same source with another background or another fitting window are checks on the reduction.

I used predictions to choose the fields, search windows and, for stacks, the relative offsets between frames. I allowed the source centre to move within the search window and used the measured coordinates in the fit. A patch of noise near an expected position can still be selected this way. Motion on successive frames, changes of background, displaced controls and predictions for a different telescope probe different aspects of that risk.

I also checked the identifications in both directions.

* **Known moons at the candidate positions.** The closest available nominal MPC or JPL satellite prediction at any of the 100 measurement times and sites was 56.89″ away.
* **Candidates at known-moon positions.** I propagated the orbits to the dates and sites of 23,416 assigned Jupiter observations and 11,392 assigned Saturn observations. On 5 February 2016 the joint J-B6419F orbit came within 0.49″ and 0.79″ of two measurements assigned to Taygete. I excluded both. Adding them to the original 16 positions in a separate trial worsened the forecast for the 17 archive measurements from 0.236″ to 1.826″ RMS. The coincidence deserves review.

For each candidate I removed one whole season at a time, refitted the rest starting from the joint solution, then predicted the omitted measurements. I separated nights at gaps over 12 hours and seasons at gaps over 140 days. In a second test I deliberately displaced the first or last season and tried to recover a comparably good bound solution. None of the 61 completed trials succeeded. Three trials for S-D9FEAB reached the iteration limit and remain unresolved. These are local tests of a fitted orbit. They do not give a false alarm probability for the original search through many combinations.

The evidence supports four candidate linkages. Prior work overlaps the Jovian cases, and I make no claim to discovery priority. The [identity and attribution notes](NOTES.md#identity-and-attribution) document the earlier work. The test I would most like to see next is an observation at another opposition, with a prediction recorded before looking at the images.

## Repeat the numerical checks

The [measurement notes](NOTES.md) give the software versions, force model, inputs and image checks. With the same environment, run these commands from the directory containing the files.

```sh
python3 audit.py
python3 subsets.py
python3 replay.py --seasons --shifts
```

[The eight partial solutions](subsets.csv) store the original fitted states, the labels included in each fit and the two RMS values. [The calculation](subsets.py) propagates each saved state to all the ITF times for that object and evaluates the fitted and remaining positions separately. J-B6419F contributes five trials, S-1567BD two and S-D9FEAB one. For MLJ03 the earlier solution already contained all 21 ITF positions. Its comparison with the ten archive measurements is part of `replay.py`.

The field counts and the [81-moon comparison](known-matches.csv) describe a historical snapshot on 20 December 2026. The last column in that file is the median of the individual ITF tracklet RMS values for each moon. The attached data support replay of the selected orbits and prediction tests. Rebuilding the entire initial search would also require the original index, ephemeris snapshots and search grids.
