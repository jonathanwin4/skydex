---
id: three-wolf-rayet-stars-day-long-periods
name: "Three known Wolf-Rayet stars that vary on steady clocks of days (WR 48-8, WR 123-3, WR 124-2)"
batch_count: 3
short_description: "Gaia and TESS or ZTF independently detected steady periods of days in three Wolf-Rayet stars, perhaps close pairs."
claim: "Gaia and, independently, TESS and ASAS-SN show the known Wolf-Rayet star WR 48-8 dipping every 1.6444 days, in step from 2014 to 2026; Gaia and, independently, ZTF show the same kind of dips every 4.096 days in WR 123-3 and every 1.2002 days in WR 124-2, where ZTF alone can't rule out 0.545 days. Deep and shallow dips alternate, so the full cycles are probably twice as long: 3.29 and 8.19 days, and less certainly 2.40 days in WR 124-2. Two stars in a close orbit would explain this, but no velocities have been measured and a spinning star is not excluded."
claim_type: measurement
kind: Wolf-Rayet stars with steady periods
uat:
  - Wolf-Rayet stars
  - Close binary stars
  - Periodic variable stars
moving: false
discoverer: "Josh Ludan (@JMRLudan), with AI agents (Claude)"
discovered_date: "2026-12-23"
viewer: figure
images:
  cutout: null
  fov_arcsec: 120
  survey: dss2
  figure: "findings/assets/three-wolf-rayet-stars-day-long-periods/figure.webp"
  figure_caption: "Brightness over two full cycles, each with a deep and a shallow dip. Curves: fits to Gaia. In WR 48-8 the light of neighbours weakens the dips seen by TESS and ASAS-SN, so these are drawn 10 and 4 times larger to match Gaia. Only their timing and shape can be compared, not their depth."
coords:
  ra_deg: 198.118720
  dec_deg: -62.697496
  epoch_mjd: null
identifiers:
  - "WR 48-8"
  - "[DCT2012] D1-5"
  - "[MVM2011b] MDM7"
  - "Gaia DR4 5862502338987197312"
  - "Gaia DR3 5862502338987197312"
  - "TIC 442382302"
  - "2MASS J13122850-6241509"
  - "WR 123-3"
  - "[MVM2011b] MDM55"
  - "Gaia DR4 4309176976263877888"
  - "Gaia DR3 4309176976263877888"
  - "TIC 199807468"
  - "2MASS J19083809+0928210"
  - "WR 124-2"
  - "[SMG2009] 1671-5"
  - "[SFZ2012] 1671-32L"
  - "Gaia DR4 4319423252107433216"
  - "Gaia DR3 4319423252107433216"
  - "TIC 425013454"
  - "2MASS J19204038+1350352"
summary_rows:
  - label: WR 48-8
    value: "a dip every 1.6444 d, full cycle probably 3.29 d"
    dim: "Gaia, TESS and ASAS-SN, 2014 to 2026"
  - label: WR 123-3
    value: "a dip every 4.096 d, full cycle probably 8.19 d"
    dim: "Gaia 2014 to 2020, ZTF 2018 to 2025"
  - label: WR 124-2
    value: "a dip every 1.2002 d, full cycle perhaps 2.40 d"
    dim: "Gaia 2014 to 2020, ZTF April to October 2020"
  - label: Size of the change
    value: "about a third of the light"
    dim: "From brightest to faintest in Gaia. In WR 48-8 equal in blue and red light within the errors"
  - label: Cause
    value: "open"
    dim: "A close pair fits well. A spinning star with spots is not excluded"
viewer_data:
  export_pill: "Three Wolf-Rayet stars on steady clocks of days, from Gaia, TESS, ASAS-SN and ZTF"
reproduce:
  command: "python3 findings/code/three-wolf-rayet-stars-day-long-periods/verify.py"
  files:
    - path: findings/code/three-wolf-rayet-stars-day-long-periods/verify.py
      label: "Recomputes the quoted numbers from the tables here (standard library, seconds)"
    - path: findings/code/three-wolf-rayet-stars-day-long-periods/light_curves.csv
      label: "Brightness of the three stars in Gaia, ZTF, ASAS-SN and TESS"
    - path: findings/code/three-wolf-rayet-stars-day-long-periods/blind_search.csv
      label: "Best period found by each survey alone, with shuffled data for comparison"
    - path: findings/code/three-wolf-rayet-stars-day-long-periods/periods.csv
      label: "Periods from Gaia, from the other surveys and from all together"
    - path: findings/code/three-wolf-rayet-stars-day-long-periods/fits.csv
      label: "Strength and timing of the wave, in all and season by season"
    - path: findings/code/three-wolf-rayet-stars-day-long-periods/double_period.csv
      label: "Test for a cycle twice as long"
    - path: findings/code/three-wolf-rayet-stars-day-long-periods/tess_sectors.csv
      label: "WR 48-8 in six TESS sectors: period, strength, position of the signal"
    - path: findings/code/three-wolf-rayet-stars-day-long-periods/neighbours_wr48-8.csv
      label: "54 neighbours of WR 48-8 tested for the same period in Gaia"
    - path: findings/code/three-wolf-rayet-stars-day-long-periods/figure.py
      label: "Draws the figure"
    - path: findings/code/three-wolf-rayet-stars-day-long-periods/searches.json
      label: "Log of the catalogue and literature searches"
    - path: findings/code/three-wolf-rayet-stars-day-long-periods/README.md
      label: "Data, method, limits and credits in more detail"
  data_inputs: "Gaia DR4 epoch photometry; ZTF light curves (IRSA); ASAS-SN Sky Patrol; TESS full-frame images, sectors 11, 38, 64, 65, 99 and 101 (TESScut)"
credit:
  observed_by: "ESA Gaia; NASA TESS; ASAS-SN; ZTF"
  measured_by: "Josh Ludan, with AI agents (Claude), from public data"
  found_by: "Stars: Mauerhan et al. 2011 (WR 48-8, WR 123-3) and Shara et al. 2009 (WR 124-2). Shorter periods: listed without comment in Gaia DR4. Second surveys and double cycles: Josh Ludan, with AI agents (Claude)"
data:
  survey: "Gaia; TESS; ASAS-SN; ZTF"
  release: "Gaia DR4; TESS sectors 11, 38, 64, 65, 99 and 101; ASAS-SN Sky Patrol to September 2026; ZTF public data to October 2025"
  usage_rules: "Public data; credit ESA/Gaia/DPAC and the surveys (see README)"
known_check:
  date: "2026-12-23"
  sources: ["Gaia DR4", "Gaia DR3", "SIMBAD", "NASA ADS", "arXiv", "Galactic Wolf-Rayet Catalogue", "VSX", "VizieR", "Zenodo", "Skydex"]
  result: "The Gaia DR4 table vari_classifier_feature lists 1.6445, 4.0968 and 1.2002 d for the three stars, without comment; none is in Gaia's tables of eclipsing binaries or rotating stars. We found no other report of a period and none of the double cycles. X-ray studies already took WR 48-8 for a binary, as summarised in arXiv:2302.04008; its X-rays fell by a factor of almost 5 between two Chandra visits (arXiv:1907.13126). The Galactic Wolf-Rayet Catalogue gives no binary status for any of them. Gaia DR3 and VSX list WR 123-3 as a slow variable without a period. None of the three is in the ZTF catalogue of periodic variables (arXiv:2005.08662, with its table of suspected variables) or in the ASAS-SN catalogue of variable stars (VizieR II/366). A TESS search for short periods in 212 Galactic Wolf-Rayet stars is under way (2026AAS...24729002W); its star list is not public and may include WR 48-8. Not reached: the full text of Zhekov 2017 (MmSAI 88, 852) and a search of all VizieR catalogues for WR 48-8. Full log: findings/code/three-wolf-rayet-stars-day-long-periods/searches.json."
reported_to: "not yet"
---

## Plain-language summary

WR 48-8 and WR 123-3 (Mauerhan et al. 2011, AJ 142, 40) and WR 124-2 (Shara et al. 2009, AJ 138, 402) are known Wolf-Rayet stars: hot, massive stars that blow their outer layers into space. Each changes by about a third of its light on a steady clock of days, perhaps because two stars circle each other closely.

## Introduction

Close pairs with a Wolf-Rayet star may end as two black holes or neutron stars. Gaia DR4 lists the shorter periods below in a public table, without comment. X-ray studies already took WR 48-8, in the crowded cluster Danks 1, for a pair (see arXiv:2302.04008).

## Methods

We used Gaia DR4 light curves (2014 to 2020), ZTF for WR 123-3 (2018 to 2025) and WR 124-2 (April to October 2020), and ASAS-SN (2016 to 2026) and six TESS sectors (2019 to 2026) for WR 48-8. We searched each survey by itself and compared the result with shuffled data. We also tested 54 neighbours of WR 48-8 in Gaia.

## Results

**Each survey finds the period by itself,** far above all shuffled data. For WR 124-2, ZTF alone can hardly tell 1.200 days from 0.545, a false period caused by observing only at night. Gaia is not tied to nights and settles it.

**Deep and shallow dips alternate.** After removing the main wave, the strongest signal left in Gaia lies at twice the period in all three stars. It is clear in WR 48-8, where TESS independently shows the same, and in WR 123-3, where ZTF agrees (4 standard errors) but would not single it out unaided. In WR 124-2 it is less certain: other periods are almost as strong, and ZTF only hints at it (2.4).

**The clock is steady.** One period fits all surveys, with dips in step to 0.02 cycles.

**WR 48-8 is the source.** Gaia separates it from its neighbours, and none of the 54 shows the period, not even the brighter Wolf-Rayet star WR 48-9, 7 arcsec away.

| Star (type, Gaia G) | RA, Dec (°) | A dip every | Likely full cycle | Deep / shallow dip in Gaia, below the mean |
|---|---|---|---|---|
| WR 48-8 (WNLh, 14.0) | 198.1187, −62.6975 | 1.6444 d | 3.289 d | 18% / 12% |
| WR 123-3 (WN8, 18.2) | 287.1587, +9.4725 | 4.096 d | 8.19 d | 23% / 13% |
| WR 124-2 (WC8, 19.9) | 290.1683, +13.8431 | 1.2002 d | 2.40 d, less certain | 22% / 14% |

## Discussion

- **Pair or spin?** Two stars that hide or stretch each other show two unequal dips per cycle, steady for years. Known close pairs have similar periods: CQ Cep 1.64 days (arXiv:1411.4075), WR 20a 3.69 days (Bonanos et al. 2004, ApJ 611, L33). But the single star EZ CMa turns once in 3.75 days and shows bright spots (Moffat et al. 2026, ApJ 999, 45). These last only about five turns. The dips of WR 48-8 kept time for twelve years, which makes such spots unlikely; the other two kept time for eleven and six, with fewer data. Longer-lived spots stay possible.
- **WR 123-3** would be a wider pair, so its broad dips would need a large companion or dense wind.
- **Colour** doesn't decide: blue and red light change equally in WR 48-8, but spots on such a hot star would do the same.
- **The companion** is unknown. In CQ Cep and WR 20a it is another massive star. A neutron star or black hole is possible too, but nothing here points to one.

Spectra spread over one full cycle would settle it: in a pair, the lines swing back and forth once every 3.29, 8.19 or 2.40 days, and the size of the swing weighs the companion.
