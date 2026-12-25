---
parent: gaia-dr4-5620089711849774080-ellipsoidal-massgap-bh-candidate
id: wobble-too-small-for-dark-companion
title: "Gaia sees too small a wobble for one giant and a dark companion"
kind: follow-up
author: Avi Agola (@Phytonking)
date: 2026-12-23
summary: "A dark companion should move this giant by at least 0.060 mas. Gaia DR4 positions show 0.037 mas (p = 0.0005). Something else in the system probably gives off light: the companion, or a third star. The black hole reading is now less likely, but not excluded."
reproduce:
  command: python3 findings/followups/gaia-dr4-5620089711849774080-ellipsoidal-massgap-bh-candidate/code/wobble-too-small-for-dark-companion/reproduce.py data
  files:
    - path: findings/followups/gaia-dr4-5620089711849774080-ellipsoidal-massgap-bh-candidate/code/wobble-too-small-for-dark-companion/reproduce.py
      label: Downloads the public Gaia data and runs both tests (numpy, scipy)
    - path: findings/followups/gaia-dr4-5620089711849774080-ellipsoidal-massgap-bh-candidate/code/wobble-too-small-for-dark-companion/results.json
      label: All numbers for this star and Gaia BH4
    - path: findings/followups/gaia-dr4-5620089711849774080-ellipsoidal-massgap-bh-candidate/code/wobble-too-small-for-dark-companion/controls.csv
      label: Test A on 46 control stars
  data_inputs: "Gaia DR4 EPOCH_ASTROMETRY, EPOCH_PARAMETERS_RVS_SINGLE, nss_two_body_orbit and gaia_source"
images:
  figure: findings/followups/gaia-dr4-5620089711849774080-ellipsoidal-massgap-bh-candidate/assets/wobble-too-small-for-dark-companion/figure.webp
  figure_caption: "a: measured wobble divided by the smallest wobble a dark companion allows, for this star and the controls. b: how much worse the fit gets at each wobble size when the timing is taken from the velocities, for this star and Gaia BH4."
coords:
  ra_deg: 112.999020
  dec_deg: -21.097941
evidence:
  - label: Wobble needed if dark
    value: "at least 0.060 mas (K1 = 105.4 km/s, P = 8.262 d, parallax 0.745 mas)"
  - label: Wobble measured
    value: "0.037 mas from 104 Gaia transits, 62% of the minimum"
  - label: Chance for a dark companion
    value: "p = 0.0005 for this star; about 0.005 after allowing for 12 stars tested"
  - label: With velocity timing (added later)
    value: "wobble is 7-62% of the dark value (95%); dark is worse by delta chi2 = 20.0; 0 of 2,000 simulated dark orbits reach that"
  - label: Controls
    value: "35 of 35 testable two-star binaries flagged; 0 of 6 ESA top-confidence black holes flagged"
---

## Findings

**Idea.** The velocities fix how far the giant moves along our line of sight. If it is the only light source, its image must move by at least 0.060 mas. Light from another star in the same image shrinks that motion.

**Measured**
- **The wobble is there, but too small.** With the period fixed and the orientation free, it is 0.037 mas. Of 20,000 simulated dark orbits placed on this star's own transits, 0.045% look this small. The simulations assume an edge-on orbit, which favours the dark case.
- **The velocity timing agrees.** Taking the orbit's phase from the 44 velocities as well, the best wobble is 27% of the dark value (95%: 7-62%).
- **It does not hang on one visit.** Dropping any single transit leaves delta chi2 at 15 or more against dark. The two halves of the data give 4.5 and 9.3.
- **Distance does not fix it.** A parallax 20% smaller, far outside its 0.8% error, still leaves delta chi2 = 9.6.

**Inferred**
- **There is probably extra light in the system.** If it comes from the companion, it is roughly a quarter or more of the total.
- **This supports the earlier follow-up by Cătălin (@carpati360),** which found a hint of a second star in the spectra and said darkness was unproven. The amounts do not match well: light at 15% of the giant's would give a wobble near 83% of the dark value, which is disfavoured here (delta chi2 = 10.8).

**Caveats**
- **A dark companion is still possible** if the extra light comes from a third star that does not follow the 8.26-day orbit.
- This does not identify the light source. The parent's colour tests argue against a normal main-sequence companion.
- This star was one of 12 picked from this hunt because their wobble should be measurable. One other, 5345306191114022272, also came out too small in the velocity-timed test; its light had already been found by the parent author of that entry. One was unclear and nine were large enough.
- The pass rule for the first test was set before these 12 were run. The velocity-timed test was added after seeing the first results.
- The two-star controls have similar brightness, which is the easy case. Four more had bad fits and one had no power, so they are not counted.
- On wide, bright orbits the velocity-timed test gives errors that are too small. It is used here only for a short, near-circular orbit; Gaia BH4 (1.9 d) comes out at 104% (78-129%).

**Best next test.** High-resolution spectra near maximum velocity, separated into components, as the earlier follow-up proposed. They would show whether a second set of lines exists and whether it moves with the orbit.

**Credit.** Analysis by Claude (Anthropic), directed by Avi Agola. Data: ESA Gaia DPAC. Original candidate: Marce Coll (@MarceColl). Earlier follow-up: Cătălin (@carpati360).
