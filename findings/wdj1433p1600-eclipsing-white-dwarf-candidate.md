---
id: wdj1433p1600-eclipsing-white-dwarf-candidate
name: "WDJ143325.88+160007.98 (Gaia DR3 1234396484456256768), eclipses in ZTF and ATLAS"
short_description: "WITHDRAWN (2026-12-22): ZTF and ATLAS independently detected eclipses that were already listed in a 2026 ZTF catalogue"
claim: "WITHDRAWN (2026-12-22) as not a new discovery: the eclipses of the white dwarf candidate WDJ143325.88+160007.98 (G = 19.95) every 2.868468 h are already listed in a public ZTF catalogue of eclipsing white dwarfs (April 2026, doi:10.5281/zenodo.15007293), which has priority; ATLAS independently shows them at the period and phase ZTF predicts: 135 of 161 ATLAS exposures in eclipse fall below half its normal light, against 17% outside, and the mean depth is 105 ± 4%. The companion is a candidate small red dwarf or brown dwarf: the eclipse, 5.85 minutes wide, needs a radius of at least 0.08 to 0.10 solar radii, and no spectrum shows its type."
claim_type: new discovery
status: withdrawn
withdrawn: true
kind: eclipsing-white-dwarf
uat:
  - White dwarf stars
  - Eclipsing binary stars
  - Brown dwarfs
  - Compact binary stars
moving: false
discoverer: "Josh Ludan (@JMRLudan), with AI agents (Claude)"
discovered_date: "2026-12-22"
viewer: data-plot
images:
  cutout: null
  fov_arcsec: 36
  survey: auto
coords:
  ra_deg: 218.357777
  dec_deg: 16.001962
  epoch_mjd: null
identifiers:
  - "Gaia DR3 1234396484456256768"
  - "Gaia DR4 1234396484456256768"
  - "WDJ143325.88+160007.98"
  - "ZTF19aavrutl"
summary_rows:
  - label: Withdrawn (2026-12-22)
    value: "Already in a ZTF catalogue"
    dim: "April 2026, doi:10.5281/zenodo.15007293. It has priority for the eclipses and the period"
  - label: Period
    value: "2.868468 h"
    dim: "From ZTF alone. Mid-eclipse BJD_TDB 2459393.78688, ± 0.04 min"
  - label: Instruments
    value: "ZTF and ATLAS"
    dim: "ATLAS shows the eclipses at the times ZTF predicts"
  - label: ATLAS in eclipse
    value: "135 of 161 exposures below half light"
    dim: "Outside eclipse 17%, from noise. Mean depth 105 ± 4% against ATLAS's own normal level"
  - label: Eclipse width
    value: "5.85 min at half depth"
    dim: "95% range 5.65 to 6.09 min, ZTF"
  - label: Companion
    value: "at least 0.08 to 0.10 solar radii"
    dim: "From the eclipse length. A small red dwarf or a brown dwarf; no spectrum yet"
viewer_data:
  plot:
    mode: phase
    x_label: "Minutes from the mid-eclipse ZTF predicts"
    y_label: "Light (1 = normal)"
    series:
      - label: "ATLAS, averages over one minute"
        points: [[-12.35, 1.211, 0.207], [-11.5, 1.377, 0.163], [-10.11, 0.718, 0.219], [-9.62, 0.782, 0.276], [-8.49, 1.004, 0.257], [-2.42, 0.107, 0.081], [-1.45, -0.017, 0.091], [-0.51, -0.09, 0.079], [0.63, -0.092, 0.085], [1.43, -0.089, 0.1], [2.25, -0.189, 0.108], [7.43, 0.944, 0.135], [8.4, 1.055, 0.139], [9.46, 0.966, 0.17], [10.41, 0.979, 0.127], [11.33, 0.834, 0.125], [12.14, 1.117, 0.219]]
      - label: "ZTF g"
        points: [[-12.51, 1.086, 0.11], [-12.49, 0.946, 0.105], [-12.4, 1.067, 0.108], [-12.03, 0.929, 0.103], [-11.91, 0.991, 0.11], [-11.67, 0.929, 0.103], [-11.45, 1.0, 0.111], [-11.29, 1.019, 0.103], [-9.95, 0.887, 0.106], [-9.18, 1.0, 0.111], [-8.75, 1.057, 0.107], [-7.67, 0.832, 0.1], [-7.28, 0.809, 0.104], [-6.99, 1.294, 0.119], [-6.73, 1.009, 0.112], [-5.9, 0.982, 0.109], [-5.38, 1.086, 0.11], [-5.2, 1.086, 0.11], [-5.09, 1.009, 0.112], [-5.03, 1.047, 0.106], [-3.15, 0.724, 0.1], [-3.06, 0.597, 0.088], [-2.93, 0.525, 0.087], [2.54, 0.283, 0.06], [2.91, 0.479, 0.079], [3.44, 0.839, 0.101], [3.84, 0.955, 0.106], [4.04, 0.895, 0.107], [4.86, 0.964, 0.107], [4.99, 0.895, 0.107], [5.09, 1.047, 0.106], [5.58, 0.946, 0.105], [5.77, 1.028, 0.104], [5.98, 0.938, 0.104], [6.41, 0.964, 0.107], [6.74, 0.78, 0.101], [6.75, 0.895, 0.107], [7.16, 1.107, 0.112], [7.53, 0.946, 0.105], [8.03, 1.138, 0.115], [8.91, 0.92, 0.102], [9.65, 1.117, 0.113], [9.96, 1.107, 0.112], [11.26, 1.086, 0.11], [12.76, 1.202, 0.111]]
      - label: "ZTF r"
        points: [[-12.61, 1.117, 0.123], [-12.36, 0.887, 0.123], [-11.6, 0.912, 0.118], [-11.11, 1.057, 0.127], [-10.68, 1.247, 0.126], [-10.04, 0.938, 0.121], [-9.8, 0.824, 0.114], [-9.46, 0.946, 0.122], [-9.36, 1.213, 0.134], [-8.66, 1.019, 0.122], [-8.46, 1.138, 0.126], [-8.17, 0.955, 0.123], [-8.08, 0.955, 0.123], [-8.03, 1.271, 0.129], [-8.01, 0.904, 0.117], [-7.92, 1.086, 0.13], [-7.87, 1.019, 0.122], [-7.65, 0.982, 0.127], [-7.58, 1.138, 0.126], [-7.35, 0.802, 0.118], [-6.71, 1.18, 0.13], [-6.58, 1.18, 0.13], [-6.42, 1.127, 0.125], [-5.32, 0.955, 0.123], [-5.25, 0.982, 0.118], [-4.55, 0.92, 0.119], [-4.32, 1.148, 0.127], [-4.28, 0.904, 0.117], [-3.91, 1.009, 0.121], [-3.72, 1.169, 0.129], [-3.69, 1.019, 0.122], [-3.01, 0.625, 0.104], [-3.01, 0.637, 0.106], [-2.75, 0.433, 0.088], [2.95, 0.698, 0.109], [3.31, 0.904, 0.117], [3.45, 0.92, 0.119], [3.51, 0.887, 0.123], [3.69, 0.904, 0.117], [4.17, 1.117, 0.123], [4.35, 1.038, 0.124], [4.86, 0.982, 0.127], [5.52, 0.904, 0.117], [5.52, 0.973, 0.125], [6.13, 0.92, 0.119], [6.3, 0.929, 0.12], [6.76, 1.0, 0.12], [6.93, 1.086, 0.13], [7.14, 0.964, 0.124], [7.14, 1.191, 0.132], [7.18, 1.393, 0.128], [8.57, 0.955, 0.123], [9.15, 0.946, 0.122], [9.21, 0.991, 0.119], [10.88, 0.839, 0.116], [11.14, 1.138, 0.126], [11.45, 0.895, 0.115], [11.88, 1.0, 0.12], [11.89, 0.929, 0.12], [11.95, 1.009, 0.121], [12.05, 1.127, 0.125], [12.66, 0.92, 0.119]]
      - label: "ZTF i"
        points: [[-12.02, 1.271, 0.164], [-9.95, 0.855, 0.142], [-9.24, 0.938, 0.147], [-7.45, 0.929, 0.145], [-6.78, 1.067, 0.157], [-5.97, 1.0, 0.147], [4.84, 0.912, 0.143], [9.25, 1.213, 0.156], [11.82, 1.057, 0.156]]
      - label: "ZTF, not detected: fainter than this"
        points: [[-12.62, 0.347], [-2.91, 0.57], [-2.75, 0.497], [-2.39, 0.483], [-2.31, 0.258], [-2.19, 0.453], [-2.09, 0.251], [-1.67, 0.535], [-1.43, 0.37], [-1.38, 0.625], [-1.19, 0.565], [-0.95, 0.227], [-0.95, 0.325], [-0.83, 0.305], [-0.53, 0.394], [-0.31, 0.221], [-0.2, 0.313], [-0.09, 0.261], [0.62, 0.373], [1.64, 0.363], [1.66, 0.34], [1.83, 0.398], [1.86, 0.625], [2.33, 0.37], [2.45, 0.506], [2.56, 0.492], [2.7, 0.406], [6.5, 0.474], [9.96, 0.249], [11.31, 0.421], [11.35, 0.592]]
reproduce:
  command: "python3 findings/code/wdj1433p1600-eclipsing-white-dwarf-candidate/verify.py"
  files:
    - path: findings/code/wdj1433p1600-eclipsing-white-dwarf-candidate/verify.py
      label: "Recounts the ZTF, ATLAS and colour numbers quoted here, for the star and three comparison stars"
    - path: findings/code/wdj1433p1600-eclipsing-white-dwarf-candidate/numbers.csv
      label: "The quoted numbers and what each one is"
    - path: findings/code/wdj1433p1600-eclipsing-white-dwarf-candidate/star.csv
      label: "Position, period, mid-eclipse time and eclipse width"
    - path: findings/code/wdj1433p1600-eclipsing-white-dwarf-candidate/atlas_points.csv
      label: "Our measurements of the star on public ATLAS images"
    - path: findings/code/wdj1433p1600-eclipsing-white-dwarf-candidate/atlas_comparison_points.csv
      label: "Three nearby stars on the same ATLAS images"
    - path: findings/code/wdj1433p1600-eclipsing-white-dwarf-candidate/ztf_points.csv
      label: "ZTF detections and usable non-detections"
    - path: findings/code/wdj1433p1600-eclipsing-white-dwarf-candidate/ztf_image_points.csv
      label: "Our photometry on ZTF images, in eclipse and at the control time"
    - path: findings/code/wdj1433p1600-eclipsing-white-dwarf-candidate/ztf_alerts.csv
      label: "Every ZTF alert against the predicted eclipse times"
    - path: findings/code/wdj1433p1600-eclipsing-white-dwarf-candidate/colour_check.csv
      label: "Archival colours against a lone white dwarf"
    - path: findings/code/wdj1433p1600-eclipsing-white-dwarf-candidate/checks.csv
      label: "Checks on this star and their results"
    - path: findings/code/wdj1433p1600-eclipsing-white-dwarf-candidate/searches.json
      label: "Log of the catalogue and literature searches"
  data_inputs: "ZTF public data release 23 light curves and exposure tables; ZTF public alerts through ALeRCE; public ZTF images, and public ATLAS images from the NASA Planetary Data System Small Bodies Node, measured by us; archival catalogue magnitudes"
credit:
  observed_by: "ZTF; ATLAS"
  measured_by: "ZTF pipeline (ZTF light curves); Josh Ludan with AI agents (photometry on ATLAS and ZTF images)"
  found_by: "Eclipses and period: van Roestel (ZTF catalogue of eclipsing white dwarfs, 2026, doi:10.5281/zenodo.15007293). ATLAS detection and companion limits: Josh Ludan, with AI agents (Claude)"
data:
  survey: "ZTF; ATLAS"
  release: "ZTF DR23 and public ZTF images; ATLAS public image archive"
  usage_rules: "Public data"
known_check:
  date: "2026-12-22"
  sources: ["ZTF catalogue of eclipsing white dwarfs (Zenodo 15007293)", "Skydex", "VSX", "VizieR", "SIMBAD", "NASA ADS", "Gaia DR4", "Zenodo", "arXiv", "ALeRCE"]
  result: "2026-12-22. The eclipses and the period are already published: the ZTF catalogue of eclipsing white dwarfs (janvanroestel.github.io/eclipsingWD-explorer, online since 2026-03-31; doi:10.5281/zenodo.15007293, 2026-04-29) lists this star as ZTFJ1433+1600, period 0.1195195 d, eclipse time 2458888.09971, and has priority. The files with its companion masses are restricted and were not opened. VSX (copy of 2026-10-18), 37 VizieR catalogues of variable stars, white dwarfs and binaries, ADS full text, the text of 48 papers, and Gaia DR4's variability classes and its tables of eclipsing binaries and compact companions do not list them. SIMBAD lists a white dwarf candidate. Five catalogues list it as a quasar candidate, from its colours (VII/298, J/ApJS/180/67, J/ApJS/219/39, J/MNRAS/396/223, J/MNRAS/450/3893), which its Gaia proper motion of 59 milliarcseconds a year rules out. The ALeRCE broker's automatic classes are cataclysmic variable or nova (0.27) and other periodic variable (0.82), without a period. On Skydex (main and open submissions at 17:20 EST), no entry holds it by id, name or position, including the two large white dwarf searches merged that day, ztf-dr24-hats-30m-compact-stars-survey (PR 2972) and gaia-dr4-allsky-epoch-astrometry-photometry-survey (PR 2976). Not checked: the ZTF Variability Archive (arXiv:2611.16166), which needs a login and may list automatic periods. Full log: findings/code/wdj1433p1600-eclipsing-white-dwarf-candidate/searches.json."
reported_to: "not yet"
---

## Plain-language summary

Every 2.9 hours a faint star in Boötes, probably a white dwarf, drops out of sight for about six minutes, and two separate surveys see it. Something at least about the size of Jupiter, perhaps a brown dwarf or one of the smallest red dwarfs, passes in front of it once per orbit.

## Introduction

Eclipses measure the sizes of brown dwarfs and the smallest red dwarfs directly. **The eclipses and the period of this star are already published** in a public ZTF catalogue (van Roestel 2026, doi:10.5281/zenodo.15007293; janvanroestel.github.io/eclipsingWD-explorer, online since 31 March 2026), which has priority. We add the detection in ATLAS and limits on the companion from archival colours.

## Methods

Period, eclipse time and width come from our own fit of public ZTF light curves (2018 to 2024). We then measured the star on 1,175 public ATLAS images (2016 to 2026) to test whether it fades when predicted: every usable one in the core of predicted eclipses and a sample of the rest, chosen by time. We give no rate here for how often this ATLAS test confirms an ordinary white dwarf by mistake.

## Results

**ATLAS shows the eclipses** at the period and phase ZTF predicts; it did not find the period itself. In eclipse, 135 of 161 ATLAS exposures fall below half the star's normal light, on 126 nights. Outside, 17% do, from noise: one exposure has a typical error of 52%.

| Quantity | Value |
|---|---|
| Period | 2.86846761 ± 0.00000015 h |
| Mid-eclipse (BJD_TDB) | 2459393.78688, ± 0.04 min |
| Eclipse width at half depth | 5.85 min (95%: 5.65 to 6.09) |
| ATLAS mean depth in eclipse | 105 ± 4% (noise can push it past 100%) |
| ZTF light curve: faint or missing | 28 of 28 in eclipse, 46 of 965 outside |
| ZTF images, measured by us: faint | 32 of 33 in eclipse, 0 of 27 at a control time |

Three nearby stars on the same ATLAS images show no eclipse, nor does this star at 32 other orbital phases (mean loss at most 15%). Those leave out phases near half and quarter orbits; ZTF shows no eclipse there. The catalogue's period agrees with ours to about 0.001 s; its eclipse times are about 15 seconds earlier, as expected if they refer to the start of the exposure.

## Discussion

The eclipse length needs a companion of at least 0.08 to 0.10 solar radii, for a white dwarf of 0.46 to 0.60 solar masses. Brown dwarfs and the smallest red dwarfs are that size. A larger red dwarf passing off-centre would give the same length, but it would show in i and z, where archival colours have no extra light (1 ± 6% and 6 ± 8%).

The colours do not settle which of the two it is. WISE shows 273 ± 65% extra at 3.4 microns; the faintest red dwarfs (M9) would add about 320 to 640%, given the distance error. One weak y measurement is fainter than a lone white dwarf, which no companion can explain. The catalogue lists only brown and red dwarf companions; its masses are in restricted files, so we can't see which it names here. The white dwarf is a candidate too, from its colours and distance: we have no spectrum. Survey images show no other source within 8 arcseconds.

Fast g and z images of one eclipse on a 4-metre telescope would settle it: the shape limits both sizes, and a red dwarf still shines in z.

## Corrections

- **2026-12-22 (Withdrawn as a discovery):** the eclipses and the period were already listed in the public ZTF catalogue cited above, which has priority; the ATLAS measurements stand as independent confirmation.
